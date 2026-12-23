<?php

namespace App;

use Illuminate\Http\Request;

class ReviewController
{
    private function connected(Request $request): bool
    {
        return $request->session()->has('drive_token') && $request->session()->get('expires', 0) > time();
    }

    public function index(Request $request)
    {
        $connected = $this->connected($request);
        $configured = config('drive.id') && config('drive.secret');

        return response()->view('review', compact('connected', 'configured'))
            ->header('Cache-Control', 'no-store, private');
    }

    public function scan(Request $request, DriveInventory $drive, DuplicateScanner $scanner)
    {
        $input = $request->validate([
            'source' => ['required', 'in:demo,drive'],
            'roots' => ['required', 'array', 'min:1', 'max:8'],
            'roots.*' => ['required', 'string', 'distinct:strict', 'regex:/^[a-zA-Z0-9_-]{1,200}$/D'],
        ]);
        $roots = array_values($input['roots']);
        abort_if(($input['source'] === 'drive') !== $this->connected($request), 401);
        if ($this->connected($request)) {
            try {
                $files = $drive->collect($roots, $request->session()->get('drive_token'));
            } catch (\Exception) {
                return response()->json(['message' => 'Scan incomplete. Check folder access, reconnect or try a smaller folder.'], 422);
            }
        } else {
            abort_if(array_diff($roots, ['Work', 'Backup']), 401);
            $files = $this->samples($roots);
        }

        return response()->json($scanner->group($files))->header('Cache-Control', 'no-store, private');
    }

    private function samples(array $roots): array
    {
        $files = [];
        foreach ([
            ['Work', 'A.txt', 'abc', '2026-12-21'],
            ['Backup', 'Archive/B.txt', 'abc', '2026-12-20'],
            ['Work', 'C.txt', 'xyz', '2026-12-22'],
        ] as [$root, $name, $content, $date]) {
            if (in_array($root, $roots, true)) {
                $files[] = [
                    'root' => $root, 'id' => $name, 'path' => $root.'/'.$name,
                    'mimeType' => 'text/plain', 'size' => strlen($content),
                    'sha256Checksum' => hash('sha256', $content), 'modifiedTime' => $date.'T12:00:00Z',
                ];
            }
        }

        return $files;
    }
}
