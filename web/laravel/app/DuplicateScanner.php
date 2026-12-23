<?php

namespace App;

class DuplicateScanner
{
    public function group(array $files): array
    {
        $buckets = [];
        $skipped = 0;
        $seen = [];
        foreach ($files as $file) {
            if (isset($seen[$file['id']])) {
                continue;
            }
            $seen[$file['id']] = true;
            $hash = strtolower($file['sha256Checksum'] ?? '');
            $size = (int) ($file['size'] ?? 0);
            if ($size < 1 || !preg_match('/^[a-f0-9]{64}$/D', $hash)
                || str_starts_with($file['mimeType'], 'application/vnd.google-apps.')) {
                $skipped++;
                continue;
            }
            $buckets[$size.':'.$hash][] = [
                'id' => $file['id'], 'root' => $file['root'], 'path' => $file['path'],
                'size' => $size, 'time' => strtotime($file['modifiedTime'] ?? '1970-01-01 UTC'),
            ];
        }

        $groups = array_values(array_filter($buckets, fn ($g) => count($g) > 1));
        foreach ($groups as &$group) {
            usort($group, fn ($a, $b) => $b['time'] <=> $a['time'] ?: strcmp($a['id'], $b['id']));
        }
        unset($group);
        $bytes = fn ($g) => $g[0]['size'] * (count($g) - 1);
        usort($groups, fn ($a, $b) => $bytes($b) <=> $bytes($a));

        return ['groups' => $groups, 'skipped' => $skipped, 'count' => count($seen)];
    }
}
