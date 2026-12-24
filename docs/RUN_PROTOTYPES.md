# Run the two prototypes

Start with disposable data. The desktop application can send files to the operating system's trash after confirmation. The web application has no write or trash endpoint. Each runs independently.

Both apps display **File Intelligence**. **Review marked** opens a preview. Desktop offers a separate confirmation for recycling. Web remains read-only.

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
3. Use **Protect folder** to choose Backup. Click **Select recommended**. Only A should be marked. Review the full paths, including any rows hidden by filters. Choose **Clear marks** to finish without changing files.
4. For a separate Windows recovery test, use only disposable copies on the intended drive. Confirm the retained copy before recycling, check the log and restore the discarded copy from the Recycle Bin. Stop if the drive has no working recovery path. Do not empty the bin for this test.

The app skips hard-linked targets and rechecks the file signature, digest and contents against a distinct retained file. It does not fall back to permanent deletion. Windows requires the modern Send2Trash adapter with pywin32. Recycle behavior depends on the volume. Keep intentional backups even when bytes match.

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
2. Select **Select recommended**, then **Review marked**. The older B.txt appears. Close the dialog.
3. Highlight Backup, protect it and select the recommendations again. A.txt now appears instead. The review dialog is a preview only. Web protection and marks last for the page lifetime.
4. Remove Backup from the list and scan again. Expect zero groups. Add Backup again to repeat the exercise.

## Optional live Drive test

Use a Google Cloud test project with the Drive API enabled. Configure an OAuth web client for a test account with the exact redirect URI `http://127.0.0.1:8000/oauth/callback`. Put the client ID and secret in the local `.env` fields `GOOGLE_CLIENT_ID` and `GOOGLE_CLIENT_SECRET`. Never commit the file. Keep APP_URL consistent with the registered origin.

Restart Laravel. Connect Google Drive and add two distinct, non-overlapping folder links or IDs. The requested [metadata scope](https://developers.google.com/workspace/drive/api/guides/api-specific-auth) permits reading metadata across accessible Drive files. The app queries the listed folder trees. It does not request file contents or write access. Disconnect clears the local session. Reconnect when the token expires. Remove the app's authorization in the Google account to revoke access.

Use small folders first. The synchronous scan limits selection to eight roots, 100 list pages and an 18-second request-start budget. A final HTTP call can take longer. Failed or incomplete listings stop the scan. Only visible items can be reported. Native Google files, shortcuts, zero-byte files and items without SHA-256 are skipped. Repeated Drive IDs count once. For overlapping selections a file belongs to its first discovered root. Compare by ID in the review dialog when paths look identical.

This is a local development application. Do not expose the development server publicly. Production authentication, deployment, long-running scans and cloud trash or recovery are outside this build.
