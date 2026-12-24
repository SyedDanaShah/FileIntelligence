# Local feature comparison

| Function | Python | Laravel |
|---|---|---|
| Folder selection | Windows picker and full paths | Chrome picker, read permission and relative paths |
| Inventory | Local worker | Browser traverses selected handles |
| Matching | SHA-256 with SQLite cache | PHP SHA-256 over loopback, recomputed per scan |
| Review | Open local file, log and Bin | Limited text preview, log and Bin disabled |

Both compare all listed local folders without deleting files. [Test procedure](RUN_PROTOTYPES.md). Cloud providers are deferred.
