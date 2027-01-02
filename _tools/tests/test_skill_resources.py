"""Installation contracts for executable specialist skill resource bundles."""
import json
from pathlib import Path
import sys
import tempfile
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import install_codex as installer


class SkillResources(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.src = self.root / "vault"
        self.home = self.root / "codex"
        manifest = self.src / ".codex-plugin" / "plugin.json"
        manifest.parent.mkdir(parents=True)
        manifest.write_text(json.dumps({"version": "1.0.0", "license": "MIT"}))
        self.skill = self.src / "skills" / "example"
        self.skill.mkdir(parents=True)
        (self.skill / "SKILL.md").write_text("# Example\n")
        for name, value in (("scripts/check.py", 'print("proof")'), ("references/example.md", "contract"), ("assets/fixture.json", '{}'), ("examples/Editor/Recipe.cs", "class Recipe {}"), ("scripts/__pycache__/bad.pyc", "discard"), ("scripts/.hidden", "discard")):
            path = self.skill / name
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(value)
        self.installed = self.home / "local-marketplace" / "plugins" / installer.PLUGIN_NAME

    def test_resource_parity_and_cache(self):
        files = installer._source_plugin_files(self.src)
        self.assertEqual(len(files), 6)
        installer._copy_plugin_tree(self.src, self.installed)
        cache = installer._sync_plugin_cache(self.src, self.home, "1.0.0")
        self.assertEqual(installer.verify_install(self.home, "1.0.0", ["example"], True, files), [])
        path = cache / "skills/example/scripts/check.py"
        path.write_text("changed")
        self.assertTrue(any("resource-mismatch" in issue for issue in installer.verify_install(self.home, "1.0.0", ["example"], True, files)))
        path.unlink()
        self.assertTrue(any("missing-resource" in issue for issue in installer.verify_install(self.home, "1.0.0", ["example"], True, files)))
        self.assertFalse((self.installed / "skills/example/scripts/__pycache__").exists())

    def test_reject_symlink_before_replacing_install(self):
        installer._copy_plugin_tree(self.src, self.installed)
        outside = self.root / "outside.txt"
        outside.write_text("not a plugin resource")
        (self.skill / "scripts" / "external.txt").symlink_to(outside)
        with self.assertRaises(ValueError):
            installer._copy_plugin_tree(self.src, self.installed)
        self.assertEqual((self.installed / "skills/example/scripts/check.py").read_text(), 'print("proof")')


if __name__ == "__main__":
    unittest.main()
