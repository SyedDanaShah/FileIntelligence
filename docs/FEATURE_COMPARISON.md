# Feature comparison

[Project status](../PROJECT_STATUS.md) · [Workflow comparison](WORKFLOW_COMPARISON.md)

The two applications answer the same question. Which files appear to be copies, and what evidence supports that conclusion? Each application runs independently. Neither needs to sync files with the other.

## Prototype comparison · 23 December 2026

| Capability | Python desktop | Laravel web |
|---|---|---|
| Source | [Desktop code](../desktop/python) | [Web code](../web/laravel) |
| Folders | Local and removable paths | Demo folders or Google Drive folder links and IDs |
| Matching | Non-empty sizes, then cached or computed SHA-256 | Non-empty sizes and Drive SHA-256 when available |
| Review | Group, path, size, date, search, recommendations | Same layout and review actions with browser controls |
| Protection | Controls removed | Controls removed |
| Progress | Cancellable worker, reusable hash cache | Bounded synchronous requests, no persistent jobs |
| Removal | No delete action, existing log and Bin available | No delete action, Drive Bin link when connected |
| Evidence | Automated checks and simulated recycling | Demo browser checks and fake Drive pages. Live Google test pending |

See [project status](../PROJECT_STATUS.md) for evidence and [setup](RUN_PROTOTYPES.md) for the acceptance test.

## Folder selection

Both pickers separate local folders from Drive API references. Each stores its own lists. Local web entries and desktop Drive API entries can be saved but cannot yet be scanned. [Acceptance checks](RUN_PROTOTYPES.md#add-folder-and-restore-lists)

## Scope

Google Drive is the first web integration. OneDrive and Dropbox are possible later additions. Hosting, web database, production authentication and background worker setup remain open. The first exercise needs no file uploads, PDF editor, desktop agent or cross-device sync.

When a feature changes, record the application, commit, test case, result and limitations in [project status](../PROJECT_STATUS.md). Link the corresponding source files in the workflow comparison once they exist. Keep planned behavior distinct from verified results.
