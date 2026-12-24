<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="csrf-token" content="{{ csrf_token() }}">
<title>File Intelligence</title>
<link rel="stylesheet" href="/review.css">
<script defer src="/review.js"></script>
</head>
<body>
<main data-source="{{ $connected ? 'drive' : 'demo' }}">
<header>
<h1>File Intelligence</h1>
<strong id="sourceLabel">{{ $connected ? 'Google Drive' : 'Demo' }} · Read only</strong>
@if ($connected)
<form method="post" action="/disconnect">@csrf<button>Disconnect</button></form>
@elseif ($configured)
<form method="post" action="/connect">@csrf<button>Connect Google Drive</button></form>
@endif
</header>
@if ($errors->any()) <p role="alert">{{ $errors->first() }}</p> @endif
<section>
<div class="stack">
<button id="add">Add folder</button>
<button id="remove">Remove folder</button>
<button class="primary" id="scan">Scan</button>
<button id="stop" disabled>Stop</button>
</div>
<select class="sources" id="folders" size="4" aria-label="Scan folders">

</select>
</section>
<p role="status" id="status">Scan compares all listed folders.</p>
<progress id="progress" value="0" max="100" aria-label="Scan progress"></progress>
<div class="bar">
<button id="recommend">Select recommended</button>
<button id="refresh">Refresh recommendations</button>
<button disabled title="Cloud history is unavailable in this read-only build">View deletion log</button>
<button id="bin" disabled>Bin</button>
</div>
<div class="bar">
<span id="counts"></span>
<select id="source" aria-label="Folder source">
<option value="local">This Computer</option><option value="drive">Google Drive</option>
@unless($connected)
<option value="demo">Demo</option>
@endunless
</select>
<button id="search" aria-label="Search and filter" aria-expanded="false" aria-controls="filters">
<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><circle cx="10" cy="10" r="7"/><path d="M15 15L22 22"/></svg>
</button>
<select id="priority" aria-label="Keep preference">
<option>Latest modified</option><option>Oldest modified</option><option>Prefer selected folder</option>
</select>
</div>
<div id="filters" hidden>
<input type="search" id="query" placeholder="Search path or extension" aria-label="Search files">
<select id="mode" aria-label="Filter files"><option>All</option><option>Recommended</option><option>Duplicates</option></select>
</div>
<div class="scroll">
<table>
<thead><tr><th><input type="checkbox" id="all" aria-label="Select all visible files"></th><th>Group</th><th>Recommendation</th><th>File</th><th>Size</th><th>Modified (local)</th><th>Full file path</th></tr></thead>
<tbody id="rows"></tbody>
</table>
<p id="empty">Run a scan to compare your folders.</p>
</div>
<footer><button id="open" disabled>Open File</button><button id="close">Close</button><output id="total"></output></footer>
<dialog id="preview"><h2 id="filename"></h2><pre>abc</pre><form method="dialog"><button>Close</button></form></dialog>
<dialog id="picker"><form id="pick">
<h2>Add folder</h2>
<div class="stack">
<button type="button" data-pick="local">This Computer</button>
<button type="button" data-pick="drive">Google Drive</button>
<button type="button" disabled>OneDrive (coming later)</button>
<button type="button" disabled>Dropbox (coming later)</button>
@unless($connected)
<button type="button" data-pick="demo">Demo</button>
@endunless
</div>
<div id="entry" hidden>
<p id="hint"></p>
<button id="browse" type="button" hidden>Browse…</button>
<input id="folder" aria-labelledby="hint" maxlength="1024">
<select id="sample" aria-labelledby="hint"><option>Work</option><option>Backup</option></select>
<button>Add</button>
</div>
<button type="button" id="cancel">Cancel</button></form></dialog>
</main>
<p id="closed" hidden>File Intelligence closed. <a href="/">Reopen</a></p>
</body>
</html>
