# Comparing one scan in Python and Laravel

## First repeatable comparison

Save A.txt containing abc and C.txt containing xyz in Work. Copy A.txt to Backup/Archive/B.txt. Use identical encoding for all files. Select both folders in each app. Only A and B should match. Compare elapsed times as whole workflows including browser transfer and Python caching.

## Trace the same action

| Action | Python | Laravel |
|---|---|---|
| Start | [App.start](../desktop/python/ui/main_window.py) starts a worker thread. | [review.js](../web/laravel/public/review.js) sends POST /scan through [web.php](../web/laravel/routes/web.php) to [ReviewController::scan](../web/laravel/app/ReviewController.php). |
| Find candidates | [scan and digest](../desktop/python/duplicate_cleaner.py) read local files and reuse SQLite hashes. | Chrome walks directories. PHP selects repeated sizes at /candidates and hashes chunks at /digest. [DuplicateScanner::group](../web/laravel/app/DuplicateScanner.php) groups matching sizes and checksums. |
| Display | App.poll receives the result and App.show fills the Tk table. | [Blade](../web/laravel/resources/views/review.blade.php) defines controls. JavaScript fills rows from the JSON response. |
| Review | Open a single local file | Preview the first 64 KiB of text |

Try the Oldest modified preference. In Python trace App.preferred. In JavaScript trace preferred. In both cases the selected keeper changes without recalculating a file hash.
