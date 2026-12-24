"""Tkinter UI for the Windows desktop application."""

import json
import re
import os
import queue
import subprocess
import threading
import time
import tkinter as tk
from tkinter import ttk, filedialog, messagebox, simpledialog

from duplicate_cleaner import scan
from storage import BASE, LOG, LOG3, connect


def drive_id(value):
    match = re.fullmatch(
        r"(?:https://drive\.google\.com/drive/(?:u/\d+/)?folders/([A-Za-z0-9_-]{1,200})/?(?:[?#].*)?|([A-Za-z0-9_-]{1,200}))",
        value.strip(),
    )
    if not match:
        raise ValueError("Enter a Google Drive folder link or ID.")
    return match[1] or match[2]


class App:
    def __init__(self, root):
        self.root = root
        self.roots = []
        self.groups = []
        self.index = 0
        self.stop = threading.Event()
        self.q = queue.Queue()
        self.busy = False
        self.filter = tk.StringVar()
        self.mode = tk.StringVar(value="All")
        self.operation = ""
        root.title("File Intelligence")
        root.geometry("1100x650")
        root.minsize(600, 510)
        ttk.Label(root, text="File Intelligence", font=("Segoe UI", 14, "bold")).pack(anchor="w", padx=10, pady=6)
        top = ttk.Frame(root, padding=(10, 0))
        top.pack(fill="x")
        buttons = ttk.Frame(top)
        buttons.pack(side="left", padx=(0, 8))
        self.controls = []
        for label, fn in [("Add folder", self.add), ("Remove folder", self.remove), ("Scan", self.start)]:
            button = ttk.Button(buttons, text=label, command=fn)
            button.pack(fill="x")
            self.controls.append(button)
        self.cancel = ttk.Button(buttons, text="Stop", command=self.stop.set, state="disabled")
        self.cancel.pack(fill="x")
        self.folders = tk.Listbox(top, height=4, exportselection=False)
        self.folders.pack(side="right", fill="both", expand=True)
        self.status = tk.StringVar(value="Scan compares all listed folders.")
        ttk.Label(root, textvariable=self.status, wraplength=560).pack(fill="x", padx=10, pady=4)
        self.progress = ttk.Progressbar(root, maximum=100)
        self.progress.pack(fill="x", padx=10)
        actions = ttk.Frame(root, padding=(8, 6))
        actions.pack(fill="x")
        for label, fn in [
            ("Select recommended", self.recommend),
            ("Refresh recommendations", self.show),
            ("View deletion log", self.view_log),
            ("Bin", self.recycle_bin),
        ]:
            button = ttk.Button(actions, text=label, width=-1, command=fn)
            button.pack(side="left", padx=2)
            self.controls.append(button)

        bar = ttk.Frame(root, padding=(10, 0))
        bar.pack(fill="x")
        self.group_label = ttk.Label(bar)
        self.group_label.pack(side="left")
        self.priority = tk.StringVar(value="Latest modified")
        ttk.Combobox(bar, textvariable=self.priority, state="readonly", width=19,
                     values=["Latest modified", "Oldest modified", "Prefer selected folder"]).pack(side="right")
        self.priority.trace_add("write", lambda *_: self.show())
        self.folders.bind("<<ListboxSelect>>", lambda _: self.show() if self.priority.get() == "Prefer selected folder" else None)
        self.search = ttk.Frame(root, padding=(10, 5))
        self.query = ttk.Entry(self.search, textvariable=self.filter)
        self.query.pack(side="left", fill="x", expand=True)
        ttk.Combobox(self.search, textvariable=self.mode, state="readonly", width=18,
                     values=["All", "Recommended", "Duplicates"]).pack(side="right")
        for var in (self.filter, self.mode):
            var.trace_add("write", lambda *_: self.show())
        icon = tk.Canvas(bar, width=30, height=24, cursor="hand2", highlightthickness=1, takefocus=True)
        icon.create_oval(6, 3, 18, 15, width=2)
        icon.create_line(17, 14, 24, 21, width=2)
        icon.pack(side="right", padx=6)
        for event in ("<Button-1>", "<Return>", "<space>"):
            icon.bind(event, self.toggle_search)

        bottom = ttk.Frame(root, padding=10)
        bottom.pack(side="bottom", fill="x")
        self.open_button = ttk.Button(bottom, text="Open File", command=self.open_file, state="disabled")
        self.open_button.pack(side="left")
        ttk.Button(bottom, text="Close", command=self.close).pack(side="left", padx=6)
        self.total = ttk.Label(bottom)
        self.total.pack(side="right")
        self.panel = ttk.Frame(root, padding=(10, 5))
        self.panel.pack(fill="both", expand=True)
        self.tree = ttk.Treeview(self.panel, columns=("check","group","role","name","size","date","path"),
                                 show="headings", selectmode="extended")
        for key, title, width in [("check","☐",42),("group","Group",60),("role","Recommendation",145),
                                  ("name","File",182),("size","Size",87),("date","Modified (local)",155),
                                  ("path","Full file path",380)]:
            self.tree.heading(key, text=title)
            self.tree.column(key, width=width, stretch=key=="path", minwidth=width)
        self.tree.heading("check", command=self.toggle_all)
        self.tree.tag_configure("keeper", foreground="#14573f", background="#e6f2ed")
        self.tree.bind("<<TreeviewSelect>>", self.update_total)
        self.tree.bind("<Button-1>", self.check_row)
        self.tree.bind("<Control-a>", lambda _: self.tree.selection_set(self.tree.get_children()))
        y = ttk.Scrollbar(self.panel, orient="vertical", command=self.tree.yview)
        x = ttk.Scrollbar(self.panel, orient="horizontal", command=self.tree.xview)
        y.pack(side="right", fill="y")
        x.pack(side="bottom", fill="x")
        self.tree.configure(yscrollcommand=y.set, xscrollcommand=x.set)
        self.tree.pack(fill="both", expand=True)
        self.checked = set()
        self.rows = {}
        self.show()
        self.local_roots = self.roots
        self.drive_roots = []
        with connect() as c:
            for key, folders in [("roots", self.local_roots), ("drive_roots", self.drive_roots)]:
                row = c.execute("SELECT value FROM settings WHERE key=?", (key,)).fetchone()
                if row:
                    folders.extend(json.loads(row[0]))
            last = c.execute("SELECT value FROM settings WHERE key='source'").fetchone()
        self.source = tk.StringVar(value=last[0] if last else "This Computer")
        source = ttk.Combobox(bar, textvariable=self.source, width=15, state="readonly",
                              values=["This Computer", "Google Drive"])
        source.pack(side="left", padx=4)
        source.bind("<<ComboboxSelected>>", lambda _: self.refresh_roots())
        self.source_picker = source
        self.refresh_roots()
        root.after(100, self.poll)
        root.protocol("WM_DELETE_WINDOW", self.close)

    def refresh_roots(self):
        cloud = self.source.get() == "Google Drive"
        self.roots = self.drive_roots if cloud else self.local_roots
        self.groups = []
        self.progress["value"] = 0
        self.show()
        self.folders.delete(0, "end")
        for path in self.roots:
            self.folders.insert("end", path)
        self.controls[2].config(state="disabled" if cloud or not self.roots else "normal")
        self.status.set("Drive IDs saved only. Use This Computer for Drive for desktop."
                        if cloud else "Scan compares all listed folders.")
        with connect() as c:
            c.executemany("INSERT OR REPLACE INTO settings VALUES (?,?)", [
                ("roots", json.dumps(self.local_roots)),
                ("drive_roots", json.dumps(self.drive_roots)),
                ("source", self.source.get()),
            ])

    def add(self):
        if self.busy:
            return
        dialog = tk.Toplevel(self.root)
        dialog.title("Add folder")
        dialog.transient(self.root)
        dialog.grab_set()
        panel = ttk.Frame(dialog, padding=14)
        panel.pack(fill="both", expand=True)
        ttk.Label(panel, text="Choose a source").pack(anchor="w", pady=5)

        def choose(cloud):
            if cloud:
                value = simpledialog.askstring("Google Drive", "Folder link or ID (saved for later scanning)", parent=dialog)
                if not value:
                    return
                try:
                    path = drive_id(value)
                except ValueError as error:
                    messagebox.showerror("Invalid folder", str(error), parent=dialog)
                    return
                roots = self.drive_roots
            else:
                value = filedialog.askdirectory(parent=dialog, mustexist=True,
                                                title="Select a folder or drive")
                if not value:
                    return
                path = os.path.normpath(value)
                roots = self.local_roots
            keys = roots if cloud else [os.path.normcase(os.path.normpath(p)) for p in roots]
            key = path if cloud else os.path.normcase(path)
            exists = key in keys
            if not exists:
                roots.append(path)
            index = keys.index(key) if exists else len(roots) - 1
            dialog.destroy()
            self.source.set("Google Drive" if cloud else "This Computer")
            self.refresh_roots()
            self.folders.selection_set(index)
            self.folders.see(index)
            if exists:
                self.status.set("Folder already listed.")

        for label, command in [("This Computer", lambda: choose(False)),
                               ("Google Drive", lambda: choose(True)),
                               ("OneDrive (coming later)", None),
                               ("Dropbox (coming later)", None),
                               ("Cancel", dialog.destroy)]:
            ttk.Button(panel, text=label, command=command,
                       state="normal" if command else "disabled").pack(fill="x", pady=2)
        ttk.Label(panel, text="For Drive for desktop, choose This Computer.").pack(pady=5)
        dialog.bind("<Escape>", lambda _: dialog.destroy())

    def remove(self):
        if self.busy:
            return
        for i in reversed(self.folders.curselection()):
            del self.roots[i]
        self.refresh_roots()

    def start(self):
        if self.busy or not self.roots or self.source.get() != "This Computer":
            return
        if any(not os.path.isdir(p) for p in self.roots):
            messagebox.showerror(
                "Unavailable",
                "Reconnect all selected drives or remove unavailable folders.",
            )
            return
        self.source_picker.config(state="disabled")
        self.busy = True
        self.operation = "scan"
        self.cancel.config(state="normal")
        self.stop.clear()
        self.groups = []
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
                kind, *data = self.q.get_nowait()
                if kind == "progress":
                    self.status.set(data[0])
                    self.progress["value"] = data[1]
                    continue
                self.source_picker.config(state="readonly")
                self.busy = False
                self.cancel.config(state="disabled")
                for button in self.controls:
                    button.config(state="normal")
                if kind == "error":
                    self.status.set("Scan failed: " + data[0])
                    continue
                groups, errors = data[0]
                self.groups = groups or []
                self.progress["value"] = 0 if groups is None else 100
                self.show()
                label = "Stopped." if groups is None else f"Found {len(self.groups)} duplicate groups."
                self.status.set(f"{label} Skipped/errors: {len(errors)}")
                if errors:
                    (BASE / "scan_errors.txt").write_text("\n".join(errors), encoding="utf-8")
        except queue.Empty:
            pass
        self.root.after(100, self.poll)

    def toggle_search(self, event=None):
        if self.search.winfo_manager():
            self.search.pack_forget()
            self.filter.set("")
            self.mode.set("All")
        else:
            self.search.pack(fill="x", before=self.panel)
            self.query.focus_set()

    def preferred(self, g):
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
        previous = {self.rows[i] for i in self.tree.selection()}
        self.tree.delete(*self.tree.get_children())
        self.rows = {}
        self.checked.clear()
        self.recommended = []
        selected = []
        for number, group in enumerate(self.groups, 1):
            keeper = self.preferred(group)
            for file in [keeper] + [item for item in group if item != keeper]:
                path, sig, _ = file
                first = file == keeper
                if self.filter.get().casefold() not in path.casefold():
                    continue
                if self.mode.get() not in ("All", "Recommended" if first else "Duplicates"):
                    continue
                iid = self.tree.insert("", "end", values=(
                    "☐", number, "Recommended" if first else "Duplicate", os.path.basename(path),
                    f"{sig[0]:,} B", time.strftime("%Y-%m-%d %H:%M:%S", time.localtime(sig[1]/1e9)), path
                ), tags=("keeper",) if first else ())
                self.rows[iid] = path
                if first:
                    self.recommended.append(iid)
                if path in previous:
                    selected.append(iid)
        self.tree.selection_set(selected)
        self.group_label.config(text=f"{len(self.groups)} {'group' if len(self.groups) == 1 else 'groups'} · {len(self.rows)} files shown")
        self.update_total()

    def update_total(self, event=None):
        selected = set(self.tree.selection())
        for iid in self.checked ^ selected:
            self.tree.set(iid, "check", "☑" if iid in selected else "☐")
        self.checked = selected
        symbol = "☐" if not selected else "☑" if len(selected) == len(self.rows) else "−"
        self.tree.heading("check", text=symbol)
        self.total.config(text=f"{len(selected)} selected")
        self.open_button.config(state="normal" if len(selected) == 1 else "disabled")

    def toggle_all(self):
        all_selected = len(self.tree.selection()) == len(self.rows)
        self.tree.selection_set([] if all_selected else self.tree.get_children())

    def check_row(self, event):
        iid = self.tree.identify_row(event.y)
        if iid and self.tree.identify_column(event.x) == "#1":
            self.tree.selection_toggle(iid)
            return "break"

    def recommend(self):
        self.tree.selection_set(self.recommended)

    def open_file(self):
        ids = self.tree.selection()
        if len(ids) == 1:
            try:
                os.startfile(self.rows[ids[0]])
            except (OSError, AttributeError) as error:
                messagebox.showerror("Open failed", str(error))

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

    def close(self):
        if self.busy:
            self.stop.set()
            messagebox.showinfo(
                "Working", "Wait until the current operation stops or finishes."
            )
            return
        self.root.destroy()
