"""Preserve V3's local inventory, preferences and logs across the move."""

import os
import sqlite3
from pathlib import Path

BASE = (
    Path(os.environ.get("LOCALAPPDATA", str(Path.home()))) / "PersonalDuplicateCleaner"
)

DB = BASE / "inventory.db"
LOG = BASE / "cleanup_log.csv"
LOG3 = BASE / "cleanup_log_v3.csv"


def connect():
    BASE.mkdir(parents=True, exist_ok=True)
    c = sqlite3.connect(DB)
    c.execute(
        "CREATE TABLE IF NOT EXISTS hashes (path TEXT PRIMARY KEY, signature TEXT, digest TEXT)"
    )
    c.execute("CREATE TABLE IF NOT EXISTS settings (key TEXT PRIMARY KEY, value TEXT)")
    return c
