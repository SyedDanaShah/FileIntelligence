"""Tkinter UI for the Windows desktop application."""

import json
import os
import queue
import subprocess
import threading
import time
import tkinter as tk
from tkinter import ttk, filedialog, messagebox

from duplicate_cleaner import scan
from recycling import recycle
from storage import BASE, LOG, LOG3, connect


class App:
    def __init__(self, root):
        self.root = root
        self.roots = []
        self.groups = []
        self.marked = set()
        self.index = 0
        self.stop = threading.Event()
        self.q = queue.Queue()
        self.busy = False
        self.protected = []
        self.filter = tk.StringVar()
        self.mode = tk.StringVar(value="All")
        self.operation = ""
        root.title("File Intelligence")
        root.geometry("1100x650")
        root.minsize(600, 510)
        top = ttk.Frame(root, padding=10)
        top.pack(fill="x")
        self.folders = tk.Listbox(top, height=4, exportselection=False)
        self.folders.pack(side="left", fill="x", expand=True)
        buttons = ttk.Frame(top)
        buttons.pack(side="right")
        self.controls = []
        for label, fn in [
            ("Add folder", self.add),
            ("Remove folder", self.remove),
            ("Scan", self.start),
        ]:
            b = ttk.Button(buttons, text=label, command=fn)
            b.pack(fill="x")
            self.controls.append(b)
        ttk.Button(buttons, text="Stop", command=self.stop.set).pack(
            fill="x"
        )
        self.status = tk.StringVar(value="Scan compares all listed folders and reuses saved hashes.")
        ttk.Label(root, textvariable=self.status, wraplength=560).pack(
            fill="x", padx=10
        )
        self.progress = ttk.Progressbar(root, maximum=100)
        self.progress.pack(fill="x", padx=10, pady=5)
        bar = ttk.Frame(root, padding=8)
        bar.pack(fill="x")
        self.group_label = ttk.Label(bar, text="0 groups · 0 files")
        self.group_label.pack(side="left", padx=5)
        self.priority = tk.StringVar(value="Protected first / latest")
        ttk.Combobox(
            bar,
            textvariable=self.priority,
            state="readonly",
            values=[
                "Protected first / latest",
                "Latest modified",
                "Oldest modified",
                "Prefer selected folder",
            ],
            width=24,
        ).pack(side="right")
        self.priority.trace_add("write", lambda *_: self.clear_marks())
        bulk = ttk.Frame(root, padding=5)
        bulk.pack(fill="x")
        for label, fn in [
            ("Select recommended", self.recommend),
            ("Clear marks", self.clear_marks),
            ("Refresh recommendations", self.show),
        ]:
            ttk.Button(bulk, text=label, command=fn).pack(side="left", padx=3)
        extra = ttk.Frame(root, padding=5)
        extra.pack(fill="x")
        for label, fn in [
            ("Protect folder", self.protect),
            ("Manage protected", self.manage_protected),
            ("View deletion log", self.view_log),
            ("Recycle Bin", self.recycle_bin),
        ]:
            b = ttk.Button(extra, text=label, command=fn)
            b.pack(side="left", padx=2)
            self.controls.append(b)
        filters = ttk.Frame(root, padding=5)
        filters.pack(fill="x")
        ttk.Label(filters, text="Search / extension").pack(side="left", padx=4)
        ttk.Entry(filters, textvariable=self.filter, width=20).pack(side="left")
        ttk.Combobox(
            filters,
            textvariable=self.mode,
            values=["All", "Marked", "Recommended", "Protected"],
            state="readonly",
            width=13,
        ).pack(side="left")
        self.filter.trace_add(
            "write", lambda *_: self.show() if not self.busy else None
        )
        self.mode.trace_add("write", lambda *_: self.show() if not self.busy else None)
        frame = ttk.Frame(root)
        frame.pack(fill="both", expand=True, padx=10)
        # Reserve space for actions even when the table needs to shrink.
        self.tree = ttk.Treeview(
            frame,
            columns=("check", "group", "recommend", "date", "size", "path"),
            show="headings",
            selectmode="extended",
        )
        for col, title, width in [
            ("check", "Mark", 65),
            ("group", "Group", 65),
            ("recommend", "Recommendation", 130),
            ("date", "Modified (local)", 150),
            ("size", "Size", 90),
            ("path", "Full file path", 650),
        ]:
            self.tree.heading(col, text=title)
            self.tree.column(col, width=width, minwidth=45, stretch=col == "path")
        self.tree.tag_configure("keep", foreground="#17633a")
        self.tree.tag_configure("marked", foreground="#a12626")
        self.tree.bind("<Button-1>", self.click_check)
        self.tree.bind("<space>", self.toggle_selected)
        self.tree.bind("<Double-1>", self.double_open)
        self.tree.bind("<Button-3>", self.context)
        self.folders.bind(
            "<<ListboxSelect>>",
            lambda e: (
                self.show()
                if not self.busy and self.priority.get() == "Prefer selected folder"
                else None
            ),
        )
        y = ttk.Scrollbar(frame, orient="vertical", command=self.tree.yview)
        y.pack(side="right", fill="y")
        x = ttk.Scrollbar(frame, orient="horizontal", command=self.tree.xview)
        x.pack(side="bottom", fill="x")
        self.tree.configure(yscrollcommand=y.set, xscrollcommand=x.set)
        self.tree.pack(fill="both", expand=True)
        bottom = ttk.Frame(root, padding=10)
        bottom.pack(fill="x", before=frame, side="bottom")
        for label, fn in [
            ("Open file", lambda: self.open(False)),
            ("Open folder", lambda: self.open(True)),
            ("Mark", lambda: self.mark(True)),
            ("Keep / unmark", lambda: self.mark(False)),
            ("Review marked", self.delete),
        ]:
            ttk.Button(bottom, text=label, command=fn, width=-1).pack(side="left", padx=3)
        self.total = ttk.Label(root, wraplength=560)
        self.total.pack(fill="x", padx=10, pady=5, before=bottom, side="bottom")
        with connect() as c:
            row = c.execute("SELECT value FROM settings WHERE key='roots'").fetchone()
        with connect() as c:
            pr = c.execute(
                "SELECT value FROM settings WHERE key='protected'"
            ).fetchone()
        if pr:
            self.protected = json.loads(pr[0])
        if row:
            self.roots = json.loads(row[0])
            self.refresh_roots()
        root.after(100, self.poll)
        root.protocol("WM_DELETE_WINDOW", self.close)

    def refresh_roots(self):
        self.groups = []
        self.marked.clear()
        self.show()
        self.folders.delete(0, "end")
        for p in self.roots:
            self.folders.insert("end", p)
        with connect() as c:
            c.execute(
                "INSERT OR REPLACE INTO settings VALUES (?,?)",
                ("roots", json.dumps(self.roots)),
            )

    def add(self):
        p = filedialog.askdirectory()
        if p and os.path.normcase(os.path.normpath(p)) not in [
            os.path.normcase(x) for x in self.roots
        ]:
            self.roots.append(os.path.normpath(p))
            self.refresh_roots()

    def remove(self):
        if self.busy:
            return
        for i in reversed(self.folders.curselection()):
            del self.roots[i]
        self.refresh_roots()

    def start(self):
        if self.busy or not self.roots:
            return
        if any(not os.path.isdir(p) for p in self.roots):
            messagebox.showerror(
                "Unavailable",
                "Reconnect all selected drives or remove unavailable folders.",
            )
            return
        self.busy = True
        self.operation = "scan"
        self.stop.clear()
        self.groups = []
        self.marked.clear()
        self.show()
        for b in self.controls:
            b.config(state="disabled")
        self.status.set("Scanning inventory...")
        self.progress["value"] = 0

        def worker():
            try:
                self.q.put(
                    (
                        "done",
                        scan(
                            self.roots[:],
                            self.stop,
                            lambda s, p: self.q.put(("progress", s, p)),
                        ),
                    )
                )
            except Exception as e:
                self.q.put(("error", str(e)))

        threading.Thread(target=worker, daemon=True).start()

    def poll(self):
        try:
            for _ in range(300):
                m = self.q.get_nowait()
                if m[0] == "delete_failed":
                    self.busy = False
                    for b in self.controls:
                        b.config(state="normal")
                    self.groups = []
                    self.marked.clear()
                    self.show()
                    self.status.set(
                        "Recycling failed: " + m[1] + "; rescan before retrying."
                    )
                    messagebox.showerror(
                        "Recycling failed", m[1] + "\nRescan before retrying."
                    )
                elif m[0] == "deleted":
                    self.busy = False
                    for b in self.controls:
                        b.config(state="normal")
                    done = set(m[1])
                    self.marked.difference_update(done)
                    self.groups = [
                        [f for f in g if f[0] not in done] for g in self.groups
                    ]
                    self.groups = [g for g in self.groups if len(g) > 1]
                    self.index = 0
                    self.show()
                    if m[2]:
                        (BASE / "deletion_errors.txt").write_text(
                            "\n".join(m[2]), encoding="utf-8"
                        )
                    self.marked.intersection_update(self.group_by_path)
                    self.show()
                    self.status.set(m[3])
                    messagebox.showinfo("Recycling summary", m[3])
                else:
                    # Process scan events here, without scheduling extra callbacks.
                    if m[0] == "progress":
                        self.status.set(m[1])
                        self.progress["value"] = m[2]
                    else:
                        self.busy = False
                        for b in self.controls:
                            b.config(state="normal")
                        if m[0] == "error":
                            self.status.set("Scan failed: " + m[1])
                            continue
                        groups, errors = m[1]
                        self.groups = groups or []
                        self.index = 0
                        self.show()
                        self.status.set(
                            (
                                "Stopped. Completed hashes saved."
                                if groups is None
                                else f"Found {len(groups):,} duplicate groups."
                            )
                            + f" Skipped/errors: {len(errors)}"
                        )
                        if errors:
                            (BASE / "scan_errors.txt").write_text(
                                "\n".join(errors), encoding="utf-8"
                            )
        except queue.Empty:
            pass
        self.root.after(100, self.poll)

    def preferred(self, g):
        protected = [f for f in g if self.is_protected(f[0])]
        if protected:
            return protected[0]
        if self.priority.get() == "Oldest modified":
            return g[-1]
        if self.priority.get() == "Prefer selected folder":
            sel = self.folders.curselection()
            if sel:
                r = os.path.normcase(self.roots[sel[0]]).rstrip(os.sep) + os.sep
                matches = [f for f in g if os.path.normcase(f[0]).startswith(r)]
                if matches:
                    return matches[0]
        return g[0]

    def show(self):
        self.tree.delete(*self.tree.get_children())
        self.rows = {}
        self.group_by_path = {}
        self.recommended = set()
        for gi, g in enumerate(self.groups, 1):
            keep = self.preferred(g)[0]
            for fi, (p, s, h) in enumerate(g):
                iid = f"{gi}:{fi}"
                self.rows[iid] = (p, s, h)
                self.group_by_path[p] = g
                if p != keep and s[5] == 1 and not self.is_protected(p):
                    self.recommended.add(p)
                rec = (
                    "Protected"
                    if self.is_protected(p)
                    else (
                        "Keep"
                        if p == keep
                        else ("Hard link: skip" if s[5] > 1 else "Review")
                    )
                )
                if (
                    self.filter.get().lower() not in p.lower()
                    or (self.mode.get() == "Marked" and p not in self.marked)
                    or (self.mode.get() == "Recommended" and p not in self.recommended)
                    or (self.mode.get() == "Protected" and not self.is_protected(p))
                ):
                    continue
                self.tree.insert(
                    "",
                    "end",
                    iid=iid,
                    values=(
                        "☑" if p in self.marked else "☐",
                        gi,
                        rec,
                        time.strftime("%Y-%m-%d %H:%M:%S", time.localtime(s[1] / 1e9)),
                        f"{s[0]/1024**2:,.2f} MB",
                        p,
                    ),
                    tags=(
                        "marked" if p in self.marked else "keep" if p == keep else "",
                    ),
                )
        self.group_label.config(
            text=f"{len(self.groups):,} {'group' if len(self.groups) == 1 else 'groups'} · {len(self.rows):,} files"
        )
        self.update_total()

    def update_total(self):
        n = sum(s[0] for p, s, h in self.rows.values() if p in self.marked)
        potential = sum(s[0] for p, s, h in self.rows.values() if p in self.recommended)
        self.total.config(
            text=f"Potential: {potential/1024**3:.3f} GiB | Marked: {len(self.marked):,} files | {n/1024**3:.3f} GiB logical size | Review intentional backups and project copies."
        )

    def selected(self):
        return [self.rows[i] for i in self.tree.selection() if i in self.rows]

    def open(self, folder):
        for p, s, h in self.selected()[:1]:
            try:
                os.startfile(os.path.dirname(p) if folder else p)
            except (OSError, AttributeError) as e:
                messagebox.showerror("Open failed", str(e))

    def recommend(self):
        if self.busy or not self.groups:
            return
        if (
            self.priority.get() == "Prefer selected folder"
            and not self.folders.curselection()
        ):
            messagebox.showinfo(
                "Select folder", "Highlight a preferred folder in the top list first."
            )
            return
        self.marked = set(self.recommended)
        self.show()

    def clear_marks(self):
        if not self.busy:
            self.marked.clear()
            self.show()

    def apply_marks(self, ids, yes):
        if self.busy:
            return
        skipped = 0
        for iid in ids:
            if iid not in self.rows:
                continue
            p, s, h = self.rows[iid]
            g = self.group_by_path[p]
            if yes:
                if p in self.marked:
                    continue
                if (
                    self.is_protected(p)
                    or s[5] > 1
                    or not any(f[0] != p and f[0] not in self.marked for f in g)
                ):
                    skipped += 1
                    continue
                self.marked.add(p)
            else:
                self.marked.discard(p)
            self.tree.set(iid, "check", "☑" if p in self.marked else "☐")
            self.tree.item(
                iid,
                tags=(
                    (
                        "marked"
                        if p in self.marked
                        else "keep" if self.tree.set(iid, "recommend") == "Keep" else ""
                    ),
                ),
            )
        self.update_total()
        if skipped:
            messagebox.showinfo(
                "Protected files",
                f"{skipped} files skipped to preserve a copy or protect hard links.",
            )

    def click_check(self, event):
        if (
            self.tree.identify_region(event.x, event.y) == "cell"
            and self.tree.identify_column(event.x) == "#1"
        ):
            iid = self.tree.identify_row(event.y)
            if iid in self.rows:
                self.apply_marks([iid], self.rows[iid][0] not in self.marked)
            return "break"

    def toggle_selected(self, event):
        ids = self.tree.selection()
        self.apply_marks(ids, any(self.rows[i][0] not in self.marked for i in ids))
        return "break"

    def mark(self, yes):
        self.apply_marks(self.tree.selection(), yes)

    def is_protected(self, p):
        p = os.path.normcase(os.path.abspath(p))
        for r in self.protected:
            try:
                if os.path.commonpath(
                    [p, os.path.normcase(os.path.abspath(r))]
                ) == os.path.normcase(os.path.abspath(r)):
                    return True
            except ValueError:
                pass
        return False

    def save_protected(self):
        with connect() as c:
            c.execute(
                "INSERT OR REPLACE INTO settings VALUES (?,?)",
                ("protected", json.dumps(self.protected)),
            )
        self.clear_marks()

    def protect(self):
        if self.busy:
            return
        p = filedialog.askdirectory()
        if p and p not in self.protected:
            self.protected.append(p)
            self.save_protected()

    def manage_protected(self):
        if self.busy:
            return
        w = tk.Toplevel(self.root)
        w.title("Protected folders")
        w.geometry("700x300")
        w.grab_set()
        l = tk.Listbox(w)
        l.pack(fill="both", expand=True)
        for p in self.protected:
            l.insert("end", p)

        def remove():
            for i in reversed(l.curselection()):
                del self.protected[i]
                l.delete(i)
            self.save_protected()

        ttk.Button(w, text="Remove protection from selected", command=remove).pack()

    def double_open(self, e):
        if self.tree.identify_column(e.x) != "#1":
            self.open(False)

    def context(self, e):
        i = self.tree.identify_row(e.y)
        if not i:
            return
        self.tree.selection_set(i)
        m = tk.Menu(self.root, tearoff=False)
        for label, fn in [
            ("Open file", lambda: self.open(False)),
            ("Open folder", lambda: self.open(True)),
            (
                "Copy path",
                lambda: (
                    self.root.clipboard_clear(),
                    self.root.clipboard_append(self.rows[i][0]),
                ),
            ),
            ("Mark", lambda: self.mark(True)),
            ("Unmark", lambda: self.mark(False)),
        ]:
            m.add_command(label=label, command=fn)
        m.tk_popup(e.x_root, e.y_root)

    def recycle_bin(self):
        try:
            subprocess.Popen(["explorer.exe", "shell:RecycleBinFolder"])
        except (OSError, AttributeError) as e:
            messagebox.showerror("Open failed", str(e))

    def view_log(self):
        w = tk.Toplevel(self.root)
        w.title("Deletion history")
        w.geometry("1000x500")
        t = tk.Text(w, wrap="none")
        y = ttk.Scrollbar(w, command=t.yview)
        y.pack(side="right", fill="y")
        t.configure(yscrollcommand=y.set)
        t.pack(fill="both", expand=True)
        for p in (LOG, LOG3):
            t.insert("end", str(p) + "\n")
            try:
                t.insert("end", p.read_text(encoding="utf-8"))
            except OSError as e:
                t.insert("end", str(e))
            t.insert("end", "\n\n")
        t.config(state="disabled")

    def delete(self):
        if self.busy or not self.marked:
            return
        if os.name == "nt" and any(p.startswith(chr(92) * 2) for p in self.marked):
            messagebox.showerror(
                "Unavailable", "Network paths are excluded from recycling."
            )
            return
        try:
            if os.name == "nt":
                from send2trash.win.modern import send2trash
            else:
                from send2trash import send2trash
        except ImportError:
            messagebox.showerror(
                "Dependency", "Run: python -m pip install -r requirements.txt"
            )
            return
        marked = frozenset(self.marked)
        win = tk.Toplevel(self.root)
        win.title("Review exact paths before recycling")
        win.geometry("1000x500")
        win.transient(self.root)
        win.grab_set()
        t = tk.Text(win, wrap="word")
        scroll = ttk.Scrollbar(win, command=t.yview)
        scroll.pack(side="right", fill="y")
        t.configure(yscrollcommand=scroll.set)
        t.pack(fill="both", expand=True)
        for p in sorted(marked):
            t.insert("end", p + "\n")
        t.config(state="disabled")

        def execute():
            if not messagebox.askyesno(
                "Confirm",
                "Send listed files to Recycle Bin? Files that cannot be recycled will be skipped. Keep intentional backups.",
                parent=win,
            ):
                return
            win.destroy()
            self.busy = True
            self.operation = "delete"
            self.stop.clear()
            self.progress["value"] = 0
            self.status.set("Starting recycling...")
            for b in self.controls:
                b.config(state="disabled")
            plans = [
                (g[:], marked) for g in self.groups if any(p in marked for p, s, h in g)
            ]
            protected = {p for g, _ in plans for p, s, h in g if self.is_protected(p)}

            def guarded_worker():
                try:
                    self.q.put(
                        recycle(
                            plans, marked, protected, self.stop, self.q.put, send2trash
                        )
                    )
                except Exception as e:
                    self.q.put(("delete_failed", str(e)))

            threading.Thread(target=guarded_worker, daemon=True).start()

        ttk.Button(win, text="Confirm recycling", command=execute).pack(pady=8)

    def close(self):
        if self.busy:
            self.stop.set()
            messagebox.showinfo(
                "Working", "Wait until the current operation stops or finishes."
            )
            return
        self.root.destroy()
