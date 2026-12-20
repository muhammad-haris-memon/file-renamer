import os
import tempfile
import unittest
from file_renamer import slugify, plan_renames, rename_files


class TestFileRenamer(unittest.TestCase):
    def test_slugify(self):
        self.assertEqual(slugify("My Photo (Final)!!"), "my-photo-final")
        self.assertEqual(slugify("already-clean"), "already-clean")
        self.assertEqual(slugify("!!!"), "file")

    def _folder_with(self, names):
        tmp = tempfile.TemporaryDirectory()
        for name in names:
            with open(os.path.join(tmp.name, name), "w") as fh:
                fh.write("x")
        return tmp

    def test_dry_run_changes_nothing(self):
        with self._folder_with(["My File.TXT"]) as folder:
            plan = rename_files(folder, apply=False)
            self.assertEqual(plan, [("My File.TXT", "my-file.txt")])
            self.assertTrue(os.path.exists(os.path.join(folder, "My File.TXT")))

    def test_apply_renames(self):
        with self._folder_with(["Hello World.png"]) as folder:
            rename_files(folder, apply=True)
            self.assertEqual(os.listdir(folder), ["hello-world.png"])

    def test_collisions_get_suffix(self):
        with self._folder_with(["A B.txt", "a-b.txt"]) as folder:
            plan = dict(plan_renames(folder))
            self.assertEqual(plan.get("A B.txt"), "a-b-2.txt")

    def test_clean_names_untouched(self):
        with self._folder_with(["clean-name.txt"]) as folder:
            self.assertEqual(plan_renames(folder), [])


if __name__ == "__main__":
    unittest.main()
