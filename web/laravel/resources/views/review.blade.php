<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="csrf-token" content="{{ csrf_token() }}">
<title>FileIntelligence · Duplicate Cleaner</title>
<link rel="stylesheet" href="/review.css">
<script defer src="/review.js"></script>
</head>
<body>
<main data-source="{{ $connected ? 'drive' : 'demo' }}">
<header>
<h1>FileIntelligence <span> / Duplicate Cleaner</span></h1>
<strong>{{ $connected ? 'Google Drive' : 'Demo' }} · Read only</strong>
@if ($connected)
<form method="post" action="/disconnect">@csrf<button>Disconnect</button></form>
@elseif ($configured)
<form method="post" action="/connect">@csrf<button>Connect Google Drive</button></form>
@endif
</header>
@if ($errors->any()) <p role="alert">{{ $errors->first() }}</p> @endif
<p>{{ $connected ? 'Add up to eight accessible Google Drive folder links or IDs. Start with small folders.' : 'Try Scan with Work and Backup selected. These folders contain three sample files.' }}</p>
<section>
<div class="sources">
<label for="folders">Scan folders</label>
<select id="folders" size="4">
@unless($connected)
<option selected>Work</option><option>Backup</option>
@endunless
</select>
</div>
<div class="stack">
<button id="add">Add folder</button>
<button id="remove">Remove folder</button>
<button class="primary" id="scan">Scan</button>
</div>
</section>
<p role="status" id="status">All listed folders will be scanned. Highlight one to protect it or change your preference.</p>
<div class="bar">
<button id="protect">Protect folder</button>
<select id="priority" aria-label="Keep preference">
<option>Protected first / latest</option><option>Latest modified</option>
<option>Oldest modified</option><option>Prefer selected folder</option>
</select>
<button id="recommend">Select all recommended</button>
<button id="clear">Deselect all</button>
</div>
<div class="bar">
<label for="query">Search / extension</label><input type="search" id="query">
<select id="mode" aria-label="Filter files"><option>All</option><option>Marked</option><option>Recommended</option><option>Protected</option></select>
</div>
<div class="scroll">
<table>
<thead><tr><th>Mark</th><th>Group</th><th>Recommendation</th><th>Modified (local)</th><th>Size</th><th>Full file path</th></tr></thead>
<tbody id="rows"></tbody>
</table>
<p id="empty">Run a scan to compare your folders.</p>
</div>
<footer><output id="total"></output><button id="review" disabled>Review marked</button></footer>
<p>Only non-empty files with a SHA-256 checksum are compared. No files are moved or deleted.</p>
@if (!$configured)
<details><summary>Using real folders</summary>Configure Google OAuth in the local environment following the repository instructions, then restart Laravel.</details>
@endif
<dialog id="dialog"><h2>Review marked files</h2><p>Read-only preview. Check for intentional backups.</p>
<ul id="paths"></ul><form method="dialog"><button>Close</button></form></dialog>
<dialog id="picker"><form id="pick">
<label for="folder">{{ $connected ? 'Google Drive folder link or ID' : 'Sample folder' }}</label>
@if ($connected)
<input id="folder" required maxlength="1024">
@else
<select id="folder"><option>Work</option><option>Backup</option></select>
@endif
<button>Add</button><button type="button" id="cancel">Cancel</button>
</form></dialog>
</main>
</body>
</html>
