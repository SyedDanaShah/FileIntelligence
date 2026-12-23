import os
import tempfile
import unittest
from pathlib import Path
from threading import Event
from unittest.mock import Mock, patch

import duplicate_cleaner
import recycling
import storage


class DesktopTest(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.base = Path(folder.name).resolve()
        self.a = self.base / "A.txt"
        self.b = self.base / "drive" / "B.txt"
        self.b.parent.mkdir()
        self.a.write_bytes(b"abc")
        self.b.write_bytes(b"abc")
        (self.base / "C.txt").write_bytes(b"xyz")
        for module, name in [(storage, "DB"), (recycling, "LOG"), (recycling, "LOG3")]:
            override = patch.object(module, name, self.base / name)
            override.start()
            self.addCleanup(override.stop)
        self.stop = Event()
        self.trash = Mock()
        self.roots = [str(self.base), str(self.b.parent)]

    def scan(self):
        return duplicate_cleaner.scan(self.roots, self.stop, Mock())

    def plan(self):
        groups, errors = self.scan()
        self.assertEqual(errors, [])
        self.assertEqual(len(groups), 1)
        self.assertEqual({p for p, *_ in groups[0]}, {str(self.a), str(self.b)})
        return groups[0]

    def review(self, group, protected=False, both=False):
        marked = {str(self.b)}
        if both:
            marked.add(str(self.a))
        return recycling.recycle(
            [(group, marked)],
            marked,
            marked if protected else set(),
            self.stop,
            Mock(),
            self.trash,
        )

    def test_overlap_and_cached_rescan(self):
        self.plan()
        with patch.object(duplicate_cleaner, "digest", side_effect=AssertionError):
            self.plan()

    def test_multiple_roots_and_large_files(self):
        self.a.write_bytes(b"x" * 1100000)
        other = self.base / "other"
        other.mkdir()
        self.a = self.a.rename(other / "A.txt")
        self.b.write_bytes(self.a.read_bytes())
        self.roots = [str(other), str(self.b.parent)]
        self.plan()

    def test_empty_and_missing(self):
        self.b.unlink()
        self.roots = [str(self.b.parent)]
        self.assertEqual(self.scan(), ([], []))
        self.b.parent.rmdir()
        self.assertTrue(self.scan()[1])

    def test_stop(self):
        self.stop.set()
        self.assertIsNone(self.scan()[0])

    def test_success_calls_adapter_once(self):
        result = self.review(self.plan())
        self.trash.assert_called_once_with(str(self.b))
        self.assertEqual(result[1:3], ([str(self.b)], []))

    def test_disconnected_keeper(self):
        group = self.plan()
        self.a.unlink()
        self.assertTrue(self.review(group)[2])
        self.trash.assert_not_called()

    def test_target_changed(self):
        group = self.plan()
        self.b.write_bytes(b"new contents")
        self.assertTrue(self.review(group)[2])
        self.trash.assert_not_called()

    def test_protected_and_no_keeper(self):
        group = self.plan()
        self.assertTrue(self.review(group, protected=True)[2])
        self.assertTrue(self.review(group, both=True)[2])
        self.trash.assert_not_called()

    def test_recycle_failure_never_falls_back_to_unlink(self):
        self.trash.side_effect = PermissionError("unavailable")
        self.assertTrue(self.review(self.plan())[2])
        self.assertTrue(self.b.exists())

    def test_conflicting_bytes_even_if_digest_matches(self):
        group = self.plan()
        different = str(self.base / "C.txt")
        fake_keeper = (different, duplicate_cleaner.signature(different), group[0][2])
        target = next(item for item in group if item[0] == str(self.b))
        self.assertTrue(self.review([target, fake_keeper])[2])
        self.trash.assert_not_called()

    def test_hard_link(self):
        group = self.plan()
        os.link(self.b, self.base / "alias")
        self.assertTrue(self.review(group)[2])
        self.trash.assert_not_called()


if __name__ == "__main__":
    unittest.main()
