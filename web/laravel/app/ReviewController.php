<?php

namespace App;

use Illuminate\Http\Request;
use Illuminate\Support\Facades\Crypt;
use Illuminate\Contracts\Encryption\DecryptException;

class ReviewController
{
    private function localOnly(Request $request): void
    {
        abort_unless(app()->environment('local')
            && $request->getHost() === '127.0.0.1'
            && $request->server('REMOTE_ADDR') === '127.0.0.1', 403);
    }

    public function index(Request $request)
    {
        $this->localOnly($request);
        return response()->view('review')->header('Cache-Control', 'no-store');
    }

    // Browser handles stay in Chrome. PHP only needs sizes to select candidates.
    public function candidates(Request $request)
    {
        $this->localOnly($request);
        $sizes = $request->json()->all();
        abort_unless(array_is_list($sizes), 422);
        $counts = [];
        foreach ($sizes as $size) {
            abort_unless(is_int($size) && $size >= 0, 422);
            if ($size) {
                $counts[$size] = ($counts[$size] ?? 0) + 1;
            }
        }
        return response()->json(array_keys(array_filter($counts, fn ($n) => $n > 1)));
    }

    // Round-trip authenticated hash state so no scan data is saved in the session.
    public function digest(Request $request)
    {
        $this->localOnly($request);
        $chunk = $request->getContent();
        abort_unless(strlen($chunk) > 0 && strlen($chunk) <= 1048576, 422);
        $token = $request->header('X-Hash-State');
        try {
            $context = $token ? Crypt::decrypt($token) : hash_init('sha256');
        } catch (DecryptException) {
            abort(422);
        }
        abort_unless($context instanceof \HashContext, 422);
        hash_update($context, $chunk);
        return response()->json($request->header('X-Final') === '1'
            ? ['digest' => hash_final($context)]
            : ['state' => Crypt::encrypt($context)])->header('Cache-Control', 'no-store');
    }

    public function scan(Request $request, DuplicateScanner $scanner)
    {
        $this->localOnly($request);
        $files = [];
        foreach ($request->json()->all() as $row) {
            abort_unless(is_array($row) && count($row) === 4 && array_is_list($row), 422);
            [$id, $size, $hash, $date] = $row;
            abort_unless(is_int($id) && is_int($size) && is_string($hash)
                && is_string($date) && strlen($date) <= 32, 422);
            $files[] = [
                'id' => $id, 'size' => $size, 'sha256Checksum' => $hash,
                'modifiedTime' => $date, 'mimeType' => 'application/octet-stream',
                'root' => '', 'path' => '',
            ];
        }
        return response()->json($scanner->group($files));
    }
}
