# Run the two prototypes

Selection is for review only. Neither interface offers deletion. The first row of each group is the recommended keeper. The header checkbox selects or clears all visible rows. Click the magnifier to show search and filters. Open File requires exactly one selection. Close exits the desktop window or closes the web view without stopping PHP.

## Add folder and restore lists

1. Choose Add folder → This Computer. Select a disposable folder on a local or external drive. For Google Drive for desktop choose its mounted path here too. Python opens the system picker. Laravel offers Browse in supporting browsers or a full Windows path field. Paste a full path such as `G:\My Drive\Test` for the closest comparison. Browser-selected handles show a name, not an absolute path. Typed paths are not checked for existence in the browser.
2. Try a drive root such as `E:\`. Use the path field when the browser blocks root selection. Test duplicate handling with the same input method. Browser handles and typed paths are separate identifiers. Python skips common Windows system folders when walking a whole volume and reports access errors. Local web scans are pending.
3. Add a Google Drive folder URL or ID. This saves a reference without checking permissions. Use the source dropdown to switch back. Python direct Drive scans are pending. Laravel requires an authorized account. OneDrive and Dropbox are placeholders.
4. Reopen both apps and verify each list. SQLite and browser site data are independent. Use the same browser profile, host and port. Paths and IDs remain on this browser even on disconnect. Clear site data on a shared device. Permissions may need renewal. No source lists sync between apps.
5. Remove a sample entry and reopen to confirm it stays removed. In the web demo, switch back to Demo before following the sample exercise.

## Python desktop on Windows

From the repository root in Command Prompt, with Python 3 and Tkinter installed, run the following.

```cmd
cd desktop\python
python -m venv .venv
.venv\Scripts\python -m pip install -r requirements.txt
.venv\Scripts\python -m unittest discover -s tests
.venv\Scripts\python main.py
```

V3 keeps the existing inventory, saved folders, protected roots and logs in `%LOCALAPPDATA%\PersonalDuplicateCleaner`. Close other copies of the cleaner. Check the folder list on startup. Remove old entries from the list before the sample run. Removing a folder from the list leaves the folder on disk.

1. Create two new test folders, Work and Backup. Put A.txt and C.txt under Work, and B.txt under Backup/Archive. Use the [sample contents](WORKFLOW_COMPARISON.md#first-repeatable-comparison).
2. Add Work and Backup. Click **Scan**. All listed folders participate in a single scan. Expect A and B together, with C excluded. Scanning again reuses matching cached hashes.
3. Choose Select recommended. Change the priority and refresh recommendations. Check the preferred file appears first. Use the header checkbox twice to select then clear all rows. Existing protected folder settings remain stored but are inactive in this interface.

## Laravel web on Windows

Use PHP 8.4 and Composer 2. Open a new Command Prompt at the repository root. The following setup keeps existing local settings on future runs.

```cmd
cd web\laravel
if not exist .env copy .env.example .env
composer install
php artisan key:generate
php tests/run.php
php artisan serve --no-reload
```

Generate the key only on first setup. For later runs start the server from the same directory. Open [the local application](http://127.0.0.1:8000). Keep it on loopback for testing. No database, Node build, Google credentials or hosting subscription is needed for demo mode.

1. Leave Work and Backup listed. Click **Scan**. The expected pair is Work/A.txt and Backup/Archive/B.txt.
2. Select recommended and open the sample A.txt. Switch to Oldest modified and verify B.txt appears first.
3. Filter to Duplicates. Check the header checkbox only selects visible files.
4. Remove Backup from the list and scan again. Expect zero groups. Add Backup again to repeat the exercise.

## Optional live Drive test

Use a Google Cloud test project with the Drive API enabled. Configure an OAuth web client for a test account with the exact redirect URI `http://127.0.0.1:8000/oauth/callback`. Put the client ID and secret in the local `.env` fields `GOOGLE_CLIENT_ID` and `GOOGLE_CLIENT_SECRET`. Never commit the file. Keep APP_URL consistent with the registered origin.

Restart Laravel. Connect Google Drive and add two distinct, non-overlapping folder links or IDs. The requested [metadata scope](https://developers.google.com/workspace/drive/api/guides/api-specific-auth) permits reading metadata across accessible Drive files. The app queries the listed folder trees. It does not request file contents or write access. Disconnect clears the local session. Reconnect when the token expires. Remove the app's authorization in the Google account to revoke access.

Use small folders first. The synchronous scan limits selection to eight roots, 100 list pages and an 18-second request-start budget. A final HTTP call can take longer. Failed or incomplete listings stop the scan. Only visible items can be reported. Native Google files, shortcuts, zero-byte files and items without SHA-256 are skipped. Repeated Drive IDs count once.  Hover over the path to compare by ID when paths look identical.

This is a local development application. Do not expose the development server publicly. Production authentication, deployment, long-running scans and cloud trash or recovery are outside this build.
