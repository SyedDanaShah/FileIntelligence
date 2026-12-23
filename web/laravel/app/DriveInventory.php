<?php

namespace App;

use Illuminate\Support\Facades\Http;
use RuntimeException;

class DriveInventory
{
    private const ENDPOINT = 'https://www.googleapis.com/drive/v3/files';
    private const FOLDER = 'application/vnd.google-apps.folder';

    // Keep this first synchronous scan bounded. Never report a partial result as complete.
    public function collect(array $roots, string $token): array
    {
        $client = Http::withToken($token)->withoutRedirecting()->timeout(6)->connectTimeout(3);
        $queue = [];
        $seen = [];
        $files = [];
        $deadline = microtime(true) + 18;

        foreach ($roots as $id) {
            if (!preg_match('/^[a-zA-Z0-9_-]{1,200}$/D', $id) || microtime(true) > $deadline) {
                throw new RuntimeException();
            }
            $folder = $client->get(self::ENDPOINT.'/'.$id, [
                'fields' => 'id,name,mimeType,trashed,capabilities(canListChildren)',
                'supportsAllDrives' => 'true',
            ])->throw()->json();
            $this->checkFolder($folder);
            $queue[$folder['id']] = [$folder['name'], $id];
        }

        $pages = 0;
        while ($queue) {
            $id = array_key_first($queue);
            [$path, $root] = $queue[$id];
            unset($queue[$id]);
            if (isset($seen[$id])) {
                continue;
            }
            $seen[$id] = true;
            $page = null;
            do {
                if (++$pages > 100 || microtime(true) > $deadline) {
                    throw new RuntimeException();
                }
                $response = $client->get(self::ENDPOINT, [
                    'q' => "'{$id}' in parents and trashed = false",
                    'pageSize' => 100,
                    'pageToken' => $page,
                    'supportsAllDrives' => 'true',
                    'includeItemsFromAllDrives' => 'true',
                    'fields' => 'nextPageToken,incompleteSearch,files(id,name,mimeType,size,sha256Checksum,modifiedTime,capabilities(canListChildren))',
                ])->throw()->json();
                if (!empty($response['incompleteSearch']) || !is_array($response['files'] ?? null)) {
                    throw new RuntimeException();
                }
                foreach ($response['files'] as $item) {
                    $key = $item['id'];
                    $full = $path.'/'.$item['name'];
                    if ($item['mimeType'] === self::FOLDER) {
                        $this->checkFolder($item);
                        if (!isset($seen[$key])) {
                            $queue[$key] ??= [$full, $root];
                        }
                    } else {
                        $files[$key] ??= $item + ['path' => $full, 'root' => $root];
                    }
                }
                $page = $response['nextPageToken'] ?? null;
            } while ($page);
        }

        return array_values($files);
    }

    private function checkFolder(array $folder): void
    {
        if (($folder['mimeType'] ?? '') !== self::FOLDER || !empty($folder['trashed'])
            || empty($folder['capabilities']['canListChildren'])
            || !preg_match('/^[a-zA-Z0-9_-]{1,200}$/D', $folder['id'] ?? '')) {
            throw new RuntimeException();
        }
    }
}
