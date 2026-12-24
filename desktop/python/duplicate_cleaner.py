"""Read-only inventory and duplicate grouping across all selected roots."""

import hashlib
import os
import stat
from collections import defaultdict
from contextlib import closing
from storage import BASE, connect


def signature(p):
    s = os.stat(p, follow_symlinks=False)
    if not stat.S_ISREG(s.st_mode) or getattr(s, "st_file_attributes", 0) & 1024:
        raise OSError("Not a regular local file")
    return (s.st_size, s.st_mtime_ns, s.st_ctime_ns, s.st_dev, s.st_ino, s.st_nlink)


def digest(p, stop=None):
    before = signature(p)
    h = hashlib.sha256()
    with open(p, "rb") as f:
        while True:
            if stop and stop.is_set():
                raise InterruptedError()
            b = f.read(1024 * 1024)
            if not b:
                break
            h.update(b)
    if signature(p) != before:
        raise OSError("File changed during reading")
    return h.hexdigest()


def scan(roots, stop, emit):
    sizes = defaultdict(list)
    errors = []
    seen = set()
    count = 0

    def error(e):
        errors.append(str(e))

    with closing(connect()) as c:
        for root in roots:
            root = os.path.abspath(root)
            if os.path.realpath(root) != root and os.path.normcase(
                os.path.realpath(root)
            ) != os.path.normcase(root):
                error("Skipped redirected folder: " + root)
                continue
            if not os.path.isdir(root):
                error("Unavailable folder: " + root)
                continue
            for folder, dirs, names in os.walk(root, onerror=error, followlinks=False):
                if stop.is_set():
                    return None, errors
                safe = []
                for d in dirs:
                    try:
                        q = os.path.join(folder, d)
                        if (
                            not os.path.islink(q)
                            and not getattr(os.lstat(q), "st_file_attributes", 0) & 1024
                            and d.lower() not in ("$recycle.bin", "system volume information")
                            and not (os.path.dirname(folder) == folder and d.lower() in {
                                "windows", "program files", "program files (x86)", "programdata", "recovery"
                            })
                        ):
                            safe.append(d)
                    except OSError as e:
                        error(e)
                dirs[:] = safe
                for name in names:
                    if stop.is_set():
                        return None, errors
                    p = os.path.join(folder, name)
                    key = os.path.normcase(os.path.abspath(p))
                    if key in seen or key.startswith(
                        os.path.normcase(str(BASE)) + os.sep
                    ):
                        continue
                    seen.add(key)
                    try:
                        s = signature(p)
                        count += 1
                        if s[0]:
                            sizes[s[0]].append((p, s))
                    except OSError as e:
                        error(e)
                    if count % 200 == 0:
                        emit(f"Inventory: {count:,} files", 0)
        candidates = [x for group in sizes.values() if len(group) > 1 for x in group]
        groups = defaultdict(list)
        for i, (p, s) in enumerate(candidates):
            if stop.is_set():
                return None, errors
            try:
                if signature(p) != s:
                    raise OSError("File changed: " + p)
                row = c.execute(
                    "SELECT digest FROM hashes WHERE path=? AND signature=?",
                    (p, repr(s)),
                ).fetchone()
                h = row[0] if row else digest(p, stop)
                if signature(p) != s:
                    raise OSError("File changed: " + p)
                if not row:
                    c.execute(
                        "INSERT OR REPLACE INTO hashes VALUES (?,?,?)", (p, repr(s), h)
                    )
                    c.commit()
                groups[(s[0], h)].append((p, s, h))
            except InterruptedError:
                return None, errors
            except OSError as e:
                error(e)
            emit(
                f"Hashing {i+1:,}/{len(candidates):,} candidates | {count:,} files inventoried",
                100 * (i + 1) / max(1, len(candidates)),
            )
        result = [
            sorted(g, key=lambda x: x[1][1], reverse=True)
            for g in groups.values()
            if len(g) > 1
        ]
        result.sort(key=lambda g: g[0][1][0] * (len(g) - 1), reverse=True)
        return result, errors
