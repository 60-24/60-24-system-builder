import json
import tempfile
import unittest
from pathlib import Path

from src.system_builder.core import build_plan, generate, load_intent


class BuilderCoreTests(unittest.TestCase):
    def make_intent(self, files=None):
        return {"version": 1, "files": files or [{"path": "a.txt", "content": "A"}]}

    def test_load_valid_intent(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "intent.json"
            path.write_text(json.dumps(self.make_intent()), encoding="utf-8")
            self.assertEqual(load_intent(path)["version"], 1)

    def test_reject_wrong_version(self):
        with self.assertRaises(ValueError):
            build_plan({"version": 2, "files": [{"path": "a", "content": "x"}]})

    def test_reject_absolute_path(self):
        with self.assertRaises(ValueError):
            build_plan(self.make_intent([{"path": "/tmp/a", "content": "x"}]))

    def test_reject_parent_traversal(self):
        with self.assertRaises(ValueError):
            build_plan(self.make_intent([{"path": "../escape", "content": "x"}]))

    def test_plan_is_sorted(self):
        plan = build_plan(self.make_intent([
            {"path": "z.txt", "content": "z"}, {"path": "a.txt", "content": "a"}]))
        self.assertEqual([item["path"] for item in plan], ["a.txt", "z.txt"])

    def test_generate_manifest_hash(self):
        with tempfile.TemporaryDirectory() as tmp:
            manifest = generate(self.make_intent(), Path(tmp) / "out")
            self.assertEqual(len(manifest["files"][0]["sha256"]), 64)
            self.assertTrue((Path(tmp) / "out" / "manifest.json").exists())

    def test_refuse_overwrite(self):
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp) / "out"
            generate(self.make_intent(), out)
            with self.assertRaises(FileExistsError):
                generate(self.make_intent(), out)

    def test_build_plan_rejects_non_object_entry(self):
        with self.assertRaisesRegex(ValueError, "each file requires string path and content"):
            build_plan(self.make_intent(["not-an-object"]))

    def test_build_plan_rejects_non_string_path(self):
        with self.assertRaisesRegex(ValueError, "each file requires string path and content"):
            build_plan(self.make_intent([{"path": 123, "content": "x"}]))

    def test_build_plan_rejects_non_string_content(self):
        with self.assertRaisesRegex(ValueError, "each file requires string path and content"):
            build_plan(self.make_intent([{"path": "a.txt", "content": 123}]))

    def test_build_plan_rejects_duplicate_paths(self):
        with self.assertRaisesRegex(ValueError, "duplicate or reserved output path"):
            build_plan(self.make_intent([
                {"path": "a.txt", "content": "first"},
                {"path": "a.txt", "content": "second"},
            ]))

    def test_build_plan_rejects_reserved_manifest_path(self):
        with self.assertRaisesRegex(ValueError, "duplicate or reserved output path"):
            build_plan(self.make_intent([{"path": "manifest.json", "content": "user data"}]))

    def test_generate_rejects_duplicate_paths_before_writing(self):
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp) / "out"
            intent = self.make_intent([
                {"path": "same.txt", "content": "first"},
                {"path": "same.txt", "content": "second"},
            ])
            with self.assertRaises(ValueError):
                generate(intent, out)
            self.assertFalse(out.exists())

    def test_generate_rejects_reserved_manifest_before_writing(self):
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp) / "out"
            intent = self.make_intent([{"path": "manifest.json", "content": "user data"}])
            with self.assertRaises(ValueError):
                generate(intent, out)
            self.assertFalse(out.exists())

    def test_generate_rejects_file_directory_prefix_collision_before_writing(self):
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp) / "out"
            intent = self.make_intent([
                {"path": "a", "content": "file"},
                {"path": "a/b.txt", "content": "child"},
            ])
            with self.assertRaises(ValueError):
                generate(intent, out)
            self.assertFalse(out.exists())

    def test_generate_rejects_dangling_manifest_symlink(self):
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp) / "out"
            out.mkdir()
            outside = Path(tmp) / "outside-manifest.json"
            (out / "manifest.json").symlink_to(outside)
            with self.assertRaises(FileExistsError):
                generate(self.make_intent(), out)
            self.assertFalse(outside.exists())
            self.assertTrue((out / "manifest.json").is_symlink())



    def test_build_plan_rejects_dot_only_paths(self):
        for path in (".", "./"):
            with self.subTest(path=path):
                with self.assertRaises(ValueError):
                    build_plan(self.make_intent([{"path": path, "content": "x"}]))

    def test_build_plan_requires_integer_version_not_bool_or_float(self):
        for version in (True, 1.0):
            with self.subTest(version=version):
                intent = self.make_intent()
                intent["version"] = version
                with self.assertRaises(ValueError):
                    build_plan(intent)

    def test_build_plan_rejects_nul_in_path(self):
        with self.assertRaises(ValueError):
            build_plan(self.make_intent([{"path": "bad\x00name.txt", "content": "x"}]))

    def test_build_plan_rejects_non_utf8_encodable_content(self):
        with self.assertRaises(ValueError):
            build_plan(self.make_intent([{"path": "a.txt", "content": "\ud800"}]))

    def test_generate_rejects_non_utf8_content_before_creating_output(self):
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp) / "out"
            intent = self.make_intent([{"path": "a.txt", "content": "\ud800"}])
            with self.assertRaises(ValueError):
                generate(intent, out)
            self.assertFalse(out.exists())


    def test_load_intent_rejects_nul_path(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "intent.json"
            intent = self.make_intent([{"path": "bad\x00name.txt", "content": "x"}])
            path.write_text(json.dumps(intent), encoding="utf-8")
            with self.assertRaises(ValueError):
                load_intent(path)

    def test_load_intent_rejects_non_utf8_encodable_content(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "intent.json"
            intent = self.make_intent([{"path": "a.txt", "content": "\ud800"}])
            path.write_text(json.dumps(intent), encoding="utf-8")
            with self.assertRaises(ValueError):
                load_intent(path)


    def test_build_plan_rejects_windows_reserved_device_names(self):
        for path in ("CON", "con.txt", "PRN", "AUX", "NUL", "COM1.log", "LPT9.txt"):
            with self.subTest(path=path):
                with self.assertRaises(ValueError):
                    build_plan(self.make_intent([{"path": path, "content": "x"}]))

    def test_build_plan_rejects_windows_invalid_characters_and_trailing_dot_or_space(self):
        for path in ("dir/bad:name.txt", "dir/bad?.txt", "trailing./file.txt", "trailing /file.txt"):
            with self.subTest(path=path):
                with self.assertRaises(ValueError):
                    build_plan(self.make_intent([{"path": path, "content": "x"}]))

    def test_build_plan_rejects_manifest_alias_case_insensitively(self):
        for path in ("Manifest.json", "MANIFEST.JSON"):
            with self.subTest(path=path):
                with self.assertRaises(ValueError):
                    build_plan(self.make_intent([{"path": path, "content": "x"}]))

    def test_build_plan_rejects_case_insensitive_duplicate_paths(self):
        intent = self.make_intent([
            {"path": "A.txt", "content": "first"},
            {"path": "a.TXT", "content": "second"},
        ])
        with self.assertRaises(ValueError):
            build_plan(intent)


if __name__ == "__main__":
    unittest.main()
