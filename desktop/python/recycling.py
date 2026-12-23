"""Recheck files and a distinct retained copy immediately before recycling."""

import csv
import os
import shutil
import time
from duplicate_cleaner import signature, digest
from storage import LOG, LOG3


def matching_bytes(target, keeper, stop):
    """Independently compare the bytes before requesting a recycle operation."""
    with open(target, "rb") as left, open(keeper, "rb") as right:
        while True:
            if stop.is_set():
                raise InterruptedError()
            chunk = left.read(1024 * 1024)
            if chunk != right.read(1024 * 1024):
                return False
            if not chunk:
                return True


def recycle(plans, marked, protected, stop, emit, send2trash):
    total = len(marked)
    started = time.monotonic()
    done = []
    errors = []
    recycled = 0
    processed = 0
    drives = {os.path.splitdrive(p)[0] + os.sep for p in marked}
    before = {}
    for d in drives:
        emit(("progress", f"Checking disk space: {d}", 0))
        try:
            before[d] = shutil.disk_usage(d).free
        except OSError:
            pass
    for g, group_marked in plans:
        if stop.is_set():
            break
        keep = [f for f in g if f[0] not in group_marked]
        for p, s, h in g:
            if stop.is_set():
                break
            if p not in group_marked:
                continue
            emit(
                (
                    "progress",
                    f"Verifying {processed+1}/{total}: {p}",
                    100 * processed / max(1, total),
                )
            )
            try:
                if (
                    p in protected
                    or signature(p) != s
                    or s[5] > 1
                    or digest(p, stop) != h
                ):
                    raise OSError("Changed file or hard link")
                valid = False
                for kp, ks, kh in keep:
                    try:
                        if (
                            kh == h
                            and signature(kp) == ks
                            and not os.path.samefile(kp, p)
                            and matching_bytes(p, kp, stop)
                            and signature(kp) == ks
                        ):
                            valid = True
                            break
                    except OSError:
                        pass
                if not valid:
                    raise OSError("No verified retained copy")
                if signature(p) != s:
                    raise OSError("File changed")
                if stop.is_set():
                    break
                emit(
                    (
                        "progress",
                        f"Sending to Recycle Bin: {p}",
                        100 * processed / max(1, total),
                    )
                )
                send2trash(p)
                done.append(p)
                recycled += s[0]
                with LOG.open("a", newline="", encoding="utf-8") as f:
                    csv.writer(f).writerow(
                        [time.strftime("%Y-%m-%d %H:%M:%S"), p, h, "recycled"]
                    )
                with LOG3.open("a", newline="", encoding="utf-8") as f:
                    csv.writer(f).writerow(
                        [time.strftime("%Y-%m-%d %H:%M:%S"), p, h, "recycled", s[0]]
                    )
            except InterruptedError:
                break
            except Exception as e:
                errors.append(f"{p}: {e}")
            processed += 1
            elapsed = time.monotonic() - started
            eta = elapsed / max(1, processed) * (total - processed)
            emit(
                (
                    "progress",
                    f"Recycled {len(done):,} | Remaining {total-processed:,} | Errors {len(errors):,} | {recycled/1024**3:.3f} GiB | ETA {eta/60:.1f} min",
                    100 * processed / max(1, total),
                )
            )
    report = f"Recycled {len(done):,} of {total:,} files; {len(errors)} errors.\nLogical size recycled: {recycled/1024**3:.3f} GiB.\nElapsed: {(time.monotonic()-started)/60:.1f} min.\n"
    for d, b in before.items():
        try:
            report += f"{d} free before: {b/1024**3:.3f} GiB; after: {shutil.disk_usage(d).free/1024**3:.3f} GiB\n"
        except OSError:
            pass
    report += "Recycled data may still occupy disk space. Do not empty Recycle Bin until verified."
    return ("deleted", done, errors, report)
