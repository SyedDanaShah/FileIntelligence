# Feature comparison

[Project status](../PROJECT_STATUS.md) · [Workflow comparison](WORKFLOW_COMPARISON.md)

The two applications answer the same question. Which files appear to be copies, and what evidence supports that conclusion? Each application runs independently. Neither needs to sync files with the other.

## Baseline on 23 December 2026

The prototype column records earlier experiments described in [project background](../PROJECT_STATUS.md#3-project-background). No row has been verified in either application on the reviewed main branch. The last two columns describe targets.

| Capability | Earlier Python prototype | Python desktop target | Laravel web target |
|---|---|---|---|
| File discovery | Scanned directories and external drives | Walk a selected folder, reporting unreadable paths | List a selected Google Drive folder across all pages |
| Access | Local operating system permissions | Remain usable offline | Ask the user for Google authorization and explain the accessible scope |
| Duplicate detection | Explored duplicate grouping | Compare contents of equal-size candidates | Compare compatible checksums and flag missing evidence |
| Storage analysis | No verified totals | Estimate redundant logical bytes | Show candidate bytes separately from any provider quota estimate |
| Results | Tkinter interface and selection | Desktop groups with paths and progress | Browser groups with Drive identities and progress |
| Recovery | SQLite explored | Resume interrupted scans | Decide how much scan state to retain after the first read-only trial |
| Removal | External-drive recycle issues reported | Verify recoverability on each storage type | Defer trash and restore until the review workflow is tested |

## Scope

Google Drive is the first planned web integration. OneDrive and Dropbox are possible later additions. Hosting, web database, authentication design and background worker setup remain open. The first exercise needs no file uploads, PDF editor, desktop agent or cross-device sync.

When a feature changes, record the application, commit, test case, result and limitations in [project status](../PROJECT_STATUS.md). Link the corresponding source files in the workflow comparison once they exist. Keep planned behavior distinct from verified results.
