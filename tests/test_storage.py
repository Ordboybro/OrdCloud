import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from modules.storage import StorageManager


class StorageManagerTests(unittest.TestCase):
    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.root = Path(self.temp_dir.name) / "storage"
        self.storage = StorageManager(self.root, 1024)

    def tearDown(self):
        self.temp_dir.cleanup()

    def test_resolve_stays_inside_storage(self):
        self.assertEqual(self.storage.resolve("docs"), self.root.resolve() / "docs")
        with self.assertRaises(ValueError):
            self.storage.resolve("../outside")
        with self.assertRaises(ValueError):
            self.storage.resolve(self.root)

    def test_create_folder_and_rename(self):
        folder = self.storage.create_folder("", "Documents")
        self.assertTrue(folder.is_dir())
        renamed = self.storage.rename("Documents", "Files")
        self.assertTrue(renamed.is_dir())
        self.assertFalse(folder.exists())

    def test_storage_limit(self):
        file = self.root / "a.bin"
        file.write_bytes(b"x" * 1024)
        self.assertFalse(self.storage.can_add(1))
        self.assertEqual(self.storage.get_size(), 1024)
        self.assertEqual(self.storage.get_free(), 0)
        self.assertEqual(self.storage.get_usage_percent(), 100.0)

    def test_shared_snapshot_contains_totals_and_categories(self):
        (self.root / "Documents").mkdir()
        (self.root / "Documents" / "readme.txt").write_bytes(b"abc")
        (self.root / "photo.png").write_bytes(b"12345")
        snapshot = self.storage.get_snapshot(force=True)
        self.assertEqual(snapshot["size"], 8)
        self.assertEqual(snapshot["files"], 2)
        self.assertEqual(snapshot["directories"], 1)
        self.assertEqual(snapshot["categories"]["Документы"], 3)
        self.assertEqual(snapshot["categories"]["Изображения"], 5)

    def test_snapshot_is_invalidated_after_mutation(self):
        self.storage.get_snapshot(force=True)
        self.storage.create_folder("", "New")
        self.assertEqual(self.storage.get_snapshot()["directories"], 1)
        self.storage.rename("New", "Renamed")
        self.assertEqual(self.storage.get_snapshot()["directories"], 1)
        self.storage.delete("Renamed")
        self.assertEqual(self.storage.get_snapshot()["directories"], 0)

    def test_cannot_delete_root(self):
        with self.assertRaises(ValueError):
            self.storage.delete("")

    def test_copy_file_rejects_existing_destination(self):
        source = self.root / "source.txt"
        source.write_text("hello", encoding="utf-8")
        destination = self.root / "copy.txt"
        destination.write_text("existing", encoding="utf-8")
        with self.assertRaises(FileExistsError):
            self.storage.copy_file(source, "copy.txt")

    def test_copy_file_is_written_atomically_and_preserves_metadata(self):
        source = self.root / "source.txt"
        source.write_text("hello", encoding="utf-8")
        copied = self.storage.copy_file(source, "nested/copy.txt")
        self.assertEqual(copied.read_text(encoding="utf-8"), "hello")
        self.assertFalse((copied.parent / ".copy.txt.ordcloud.tmp").exists())

    def test_failed_copy_does_not_leave_temporary_file(self):
        source = self.root / "source.txt"
        source.write_text("hello", encoding="utf-8")
        temporary = self.root / ".copy.txt.ordcloud.tmp"

        with patch("modules.storage.shutil.copy2", side_effect=OSError("copy failed")):
            with self.assertRaises(OSError):
                self.storage.copy_file(source, "copy.txt")

        self.assertFalse((self.root / "copy.txt").exists())
        self.assertFalse(temporary.exists())

    def test_replacing_file_uses_net_storage_growth(self):
        target = self.root / "existing.txt"
        target.write_bytes(b"x" * 800)
        source = Path(self.temp_dir.name) / "replacement.txt"
        source.write_bytes(b"y" * 900)
        self.storage.get_snapshot()
        self.storage.copy_file(source, "existing.txt", replace_existing=True)
        self.assertEqual(target.read_bytes(), b"y" * 900)
        self.assertEqual(self.storage.get_size(), 900)

    def test_replacement_quota_failure_preserves_existing_file(self):
        target = self.root / "existing.txt"
        target.write_bytes(b"original")
        source = Path(self.temp_dir.name) / "replacement.txt"
        source.write_bytes(b"x" * 1025)
        with self.assertRaises(OSError):
            self.storage.copy_file(source, "existing.txt", replace_existing=True)
        self.assertEqual(target.read_bytes(), b"original")

    def test_replacement_copy_failure_preserves_existing_file(self):
        target = self.root / "existing.txt"
        target.write_bytes(b"original")
        source = Path(self.temp_dir.name) / "replacement.txt"
        source.write_bytes(b"replacement")
        with patch("modules.storage.shutil.copy2", side_effect=OSError("copy failed")):
            with self.assertRaises(OSError):
                self.storage.copy_file(source, "existing.txt", replace_existing=True)
        self.assertEqual(target.read_bytes(), b"original")
        self.assertFalse((self.root / ".existing.txt.ordcloud.tmp").exists())

    def test_replacement_never_removes_directory(self):
        target = self.root / "existing.txt"
        target.mkdir()
        (target / "important.txt").write_bytes(b"original")
        source = Path(self.temp_dir.name) / "replacement.txt"
        source.write_bytes(b"replacement")
        with self.assertRaises((IsADirectoryError, FileExistsError)):
            self.storage.copy_file(source, "existing.txt", replace_existing=True)
        self.assertEqual((target / "important.txt").read_bytes(), b"original")

    def test_move_inside_storage_does_not_require_extra_capacity(self):
        source = self.root / "source.txt"
        source.write_bytes(b"x" * 1024)
        destination = self.root / "folder" / "moved.txt"
        destination.parent.mkdir()
        moved = self.storage.move_file(source, destination)
        self.assertEqual(moved, destination.resolve())
        self.assertFalse(source.exists())
        self.assertTrue(destination.exists())
        self.assertEqual(self.storage.get_size(), 1024)

    def test_invalid_names_are_rejected(self):
        with self.assertRaises(ValueError):
            self.storage.create_folder("", "../bad")
        self.storage.create_folder("", "Good")
        with self.assertRaises(ValueError):
            self.storage.rename("Good", "../bad")
        with self.assertRaises(ValueError):
            self.storage.create_folder("", "   ")
        with self.assertRaises(ValueError):
            self.storage.rename("Good", "..")

    def test_temporary_destination_collision_is_rejected(self):
        source = self.root / "source.txt"
        source.write_text("hello", encoding="utf-8")
        temporary = self.root / ".copy.txt.ordcloud.tmp"
        temporary.write_text("busy", encoding="utf-8")
        with self.assertRaises(FileExistsError):
            self.storage.copy_file(source, "copy.txt")

    def test_symlinks_are_never_followed_by_mutations(self):
        target = Path(self.temp_dir.name) / "outside.txt"
        target.write_text("outside", encoding="utf-8")
        link = self.root / "link.txt"
        try:
            link.symlink_to(target)
        except (OSError, NotImplementedError):
            self.skipTest("Symlink creation is not available on this system")

        with self.assertRaises(ValueError):
            self.storage.delete("link.txt")
        with self.assertRaises(ValueError):
            self.storage.rename("link.txt", "renamed.txt")
        with self.assertRaises(ValueError):
            self.storage.copy_file(link, "copy.txt")
        self.assertTrue(target.exists())
        self.assertEqual(self.storage.get_snapshot(force=True)["size"], 0)


if __name__ == "__main__":
    unittest.main()
