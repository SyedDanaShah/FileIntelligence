<?php

use App\DriveInventory;
use App\DuplicateScanner;
use Illuminate\Contracts\Console\Kernel;
use Illuminate\Support\Facades\Http;

require __DIR__.'/../vendor/autoload.php';
$app = require __DIR__.'/../bootstrap/app.php';
$app->make(Kernel::class)->bootstrap();

function check(bool $ok, string $description): void
{
    if (!$ok) {
        throw new RuntimeException($description);
    }
    echo "PASS $description\n";
}

$folder = fn ($id) => [
    'id' => $id, 'name' => $id, 'mimeType' => 'application/vnd.google-apps.folder',
    'capabilities' => ['canListChildren' => true],
];
$file = fn ($id, $text) => [
    'id' => $id, 'name' => $id.'.txt', 'mimeType' => 'text/plain',
    'sha256Checksum' => hash('sha256', $text), 'size' => strlen($text),
    'modifiedTime' => $id === 'A' ? '2026-01-02T00:00:00Z' : '2026-01-01T00:00:00Z',
];
$a = $file('A', 'abc');
$b = $file('B', 'abc');
$c = $file('C', 'xyz');
$unknown = $file('D', 'abc');
unset($unknown['sha256Checksum']);
$shortcut = array_replace($file('link', 'abc'), ['mimeType' => 'application/vnd.google-apps.shortcut']);
Http::preventStrayRequests();
Http::fakeSequence()
    ->push($folder('work'))
    ->push($folder('backup'))
    ->push(['files' => [$a, $c], 'nextPageToken' => 'more'])
    ->push(['files' => [$a, $unknown]])
    ->push(['files' => [$folder('archive'), $shortcut]])
    ->push(['files' => [$b, $file('empty', '')]])
    ->push($folder('work'))
    ->push(['files' => [$a], 'incompleteSearch' => true])
    ->push([], 403);
$drive = new DriveInventory();
$files = $drive->collect(['work', 'backup'], 'fake');
$scanner = new DuplicateScanner();
$result = $scanner->group($files);
check($result['count'] === 6 && $result['skipped'] === 3, 'Repeated IDs, empty files, shortcuts and missing hashes');
check(count($result['groups']) === 1 && array_column($result['groups'][0], 'id') === ['A', 'B'],
    'Across folders with a same-size nonmatch and latest first');
check($result['groups'][0][1]['path'] === 'backup/archive/B.txt', 'Nested paths');
check(str_contains(Http::recorded()[3][0]->url(), 'pageToken=more'), 'Pagination');
check($scanner->group([])['groups'] === [], 'Empty folder');

foreach (['Incomplete page', 'Access denied', 'Invalid ID'] as $case) {
    $blocked = false;
    try {
        $drive->collect([$case === 'Invalid ID' ? "bad'id" : 'work'], 'fake');
    } catch (RuntimeException|Illuminate\Http\Client\RequestException $error) {
        $blocked = true;
    }
    check($blocked, $case);
}
check(Http::recorded()->every(fn ($entry) => $entry[0]->method() === 'GET'), 'Read-only requests');
