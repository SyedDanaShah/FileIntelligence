# Comparing one scan in Python and Laravel

[Feature comparison](FEATURE_COMPARISON.md) · [Roadmap](../ROADMAP.md)

Start with a read-only exercise. Put the same synthetic test files in a local folder and an isolated Google Drive folder. Run each application independently. Compare what the user sees and then trace the code that produced each result.

| Step | Python desktop | Laravel web |
|---|---|---|
| Start | A folder picker passes a path to a scan task. | A browser request reaches a route. A controller checks access and passes the selected folder ID to a scan service. |
| Discover | Walk subfolders and record file paths. | A Drive client follows every page token and traverses the selected folders. Identify items by ID because names can repeat. |
| Narrow the search | Group readable files by byte size. | Group ordinary files with known sizes. Track shortcuts and native Google documents separately. |
| Compare | Hash same-size candidates and verify bytes before any future removal. | Compare checksums only when the algorithm and representation match. Report missing checksums as unresolved. |
| Display | A background task reports groups to the desktop window. | Laravel returns results to a browser view. Show incomplete scans and skipped items. |
| Review | Open the containing folder. | Review marked paths and IDs. The web app cannot modify Drive files. |

The browser sends a folder selection. Laravel coordinates the scan and prepares the result. Google Drive holds the files. A web deployment has no general access to the user's laptop.

## First repeatable comparison

1. Create three plain text files with no trailing newline. Put `A.txt` containing `abc` at the root and `B.txt` containing `abc` in a subfolder. Add `C.txt` containing `xyz` at the root.
2. Copy those files into the test Drive folder without converting them to Google Docs.
3. Expect one candidate group containing A and B, with three redundant logical bytes if one copy is retained. C has the same size but different contents. No file should change.
4. Repeat with a forced small page size on Drive and an unreadable file locally. Compare reported gaps. A failed page must not appear as a complete scan.
5. Record the commit, environment, file counts, groups, skipped items and observed errors for each run. Compare group membership before timing the scans.

## Trace the same action

| Action | Python | Laravel |
|---|---|---|
| Start | [App.start](../desktop/python/ui/main_window.py) starts a worker thread. | [review.js](../web/laravel/public/review.js) sends POST /scan through [web.php](../web/laravel/routes/web.php) to [ReviewController::scan](../web/laravel/app/ReviewController.php). |
| Find candidates | [scan and digest](../desktop/python/duplicate_cleaner.py) read local files and reuse SQLite hashes. | [DriveInventory::collect](../web/laravel/app/DriveInventory.php) reads metadata across pages. [DuplicateScanner::group](../web/laravel/app/DuplicateScanner.php) groups matching sizes and checksums. |
| Display | App.poll receives the result and App.show fills the Tk table. | [Blade](../web/laravel/resources/views/review.blade.php) defines controls. JavaScript fills rows from the JSON response. |
| Review | [recycle](../desktop/python/recycling.py) checks the marked file and a separate keeper after confirmation. | Review lists marked paths and IDs locally. There is no cloud recycle operation. |

Try protecting the older copy. In Python trace App.preferred. In JavaScript trace preferred. In both cases the selected keeper changes without recalculating a file hash.
