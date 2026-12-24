# Run the two prototypes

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
rem Only if APP_KEY is empty on first setup
php artisan key:generate
php tests/run.php
php artisan serve --no-reload
```

Generate the key only on first setup. For later runs start the server from the same directory. Open [the local application](http://127.0.0.1:8000). Keep it on loopback for testing. No database, Node build, Google credentials or hosting subscription is needed.

## Add folder and restore lists

1. Use Chrome at 127.0.0.1 with APP_ENV=local. Reload with Ctrl+F5. Add folder → This Computer opens the browser picker directly. Choose the same two test directories used above. Grant read access. Choose ordinary subfolders if Chrome blocks a root. Reselect any previously typed paths.
2. Reload and confirm the folder list returns. Click Scan and allow access if prompted. Compare the same pair in both apps. Open File in Laravel previews text only. Remove Backup and rescan for zero groups. Verify the files still exist.
3. Try Stop during a longer scan. Compare repeat runs separately because Python caches hashes. PHP receives candidate file bytes on loopback in blocks up to 1 MiB. Keep the server local and use small test folders first.

### Windows picker check

Cancel should leave the list unchanged. After selecting a folder, accept Chrome’s read prompt if shown. Confirm its name is listed and Scan is enabled. Chrome omits the Windows parent path. If the picker closes without granting access, drag one folder from File Explorer onto the web folder list. Check the list after reload.
