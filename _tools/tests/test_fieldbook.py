"""Contract tests for the project-local fieldbook. Runner is simulated only in this suite."""
import argparse
from contextlib import redirect_stdout
from datetime import datetime, timezone, timedelta
import io
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch
from xml.etree import ElementTree as ET

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import fieldbook as fb


class FieldbookTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        for folder in ("Assets", "ProjectSettings", "Packages"):
            (self.root / folder).mkdir()
        (self.root / fb.AUTO[0]).write_text("m_EditorVersion: 6000.6.12f1")
        (self.root / "Assets/Lamp.cs").write_text("state A")
        self.editor = self.root / "Unity"
        self.editor.touch()
        self.args = argparse.Namespace(project=str(self.root), editor=str(self.editor), key="lamp-focus",
            when="lamp focus and лампа", step=["Verify observed Lamp state"], case=["Lights.LampTests.Toggle"],
            input=["Assets/Lamp.cs"], mode="EditMode", graphics=False, timeout=60)

    def xml(self, **kw):
        stamp = datetime.now(timezone.utc).isoformat()
        top = ET.Element("test-run", {"result": "Passed", "total": "1", "passed": "1", "failed": "0",
            "skipped": "0", "inconclusive": "0", "start-time": stamp, "end-time": stamp, **kw})
        s = ET.SubElement(top, "test-suite", {"result": "Passed"})
        ET.SubElement(ET.SubElement(s, "properties"), "property", {"name": "platform", "value": "EditMode"})
        ET.SubElement(s, "test-case", {"fullname": "Lights.LampTests.Toggle", "result": "Passed"})
        return top

    def execute(self, edit=None, rc=0):
        def fake(cmd, **kwargs):
            self.assertIsInstance(cmd, list)
            self.assertNotIn("-quit", cmd)
            self.assertNotIn("shell", kwargs)
            xml_path = Path(cmd[cmd.index("-testResults") + 1])
            self.assertFalse(xml_path.exists())
            x = self.xml()
            if edit:
                edit(x)
            xml_path.write_bytes(ET.tostring(x))
            return subprocess.CompletedProcess(cmd, rc)
        with patch.object(fb.subprocess, "run", fake), redirect_stdout(io.StringIO()):
            return fb.run(self.args)

    def recall(self, query="lamp"):
        out = io.StringIO()
        with redirect_stdout(out):
            self.assertEqual(fb.recall(argparse.Namespace(project=self.root, query=query)), 0)
        return out.getvalue()

    def test_reads_without_writing(self):
        self.assertIn("No fieldbook", self.recall())
        self.assertFalse((self.root / "UserSettings").exists())

    def test_archive_has_local_ignore_and_short_matched_recall(self):
        self.assertEqual(self.execute(), 0)
        self.assertIn("PRIOR PASS", self.recall("лампы"))
        self.assertIn("No matching", self.recall("and the"))
        self.assertIn(self.args.step[0], self.recall())
        self.assertIn("No matching", self.recall("unrelated"))
        self.assertEqual((self.root / fb.STORE / ".gitignore").read_text().strip(), "*")
        plan = next((self.root / fb.STORE).glob("*/plan.json")).read_text()
        self.assertNotIn(str(self.root), plan)
        self.assertNotIn("state A", plan)

    def test_changed_source_and_new_dependency_lock_invalidate(self):
        self.assertEqual(self.execute(), 0)
        (self.root / fb.AUTO[2]).write_text("{}")
        self.assertIn("STALE", self.recall())
        (self.root / fb.AUTO[2]).unlink()
        (self.root / "Assets/Lamp.cs").write_text("state B")
        self.assertIn("STALE", self.recall())
        self.assertNotIn(self.args.step[0], self.recall())

    def test_modified_procedure_or_missing_evidence_invalidate(self):
        self.assertEqual(self.execute(), 0)
        plan = next((self.root / fb.STORE).glob("*/plan.json"))
        contents = plan.read_text()
        item = json.loads(contents)
        item["steps"] = ["Not the originally tested procedure"]
        plan.write_text(json.dumps(item))
        self.assertIn("STALE", self.recall())
        plan.write_text(contents)
        (plan.parent / "result.xml").unlink()
        self.assertIn("STALE", self.recall())

    def test_equal_counts_wrong_name_wrong_mode_and_skips_fail(self):
        for edit in [
            lambda e: e.find(".//test-case").set("fullname", "Another.Passing.Case"),
            lambda e: e.find(".//property").set("value", "PlayMode"),
            lambda e: e.find(".//test-case").set("result", "Skipped"),
            lambda e: e.find("./test-suite").set("result", "Failed"),
            lambda e: e.remove(e.find("./test-suite")),
            lambda e: e.set("total", "5"),
            lambda e: ET.SubElement(e.find("./test-suite"), "test-case", e.find(".//test-case").attrib),
        ]:
            with self.subTest(edit=edit):
                self.assertEqual(self.execute(edit), 1)
                self.assertIn("UNVERIFIED", self.recall())

    def test_old_report_or_nonzero_exit_cannot_verify(self):
        old = (datetime.now(timezone.utc) - timedelta(hours=2)).isoformat()
        self.assertEqual(self.execute(lambda e: e.set("start-time", old)), 1)
        self.assertEqual(self.execute(rc=2), 1)

    def test_subsequent_failed_attempt_suppresses_previous_success(self):
        self.assertEqual(self.execute(), 0)
        self.assertEqual(self.execute(rc=2), 1)
        self.assertNotIn("PRIOR PASS", self.recall())
        self.assertIn("UNVERIFIED", self.recall())

    def test_aborted_attempt_does_not_inherit_previous_success(self):
        self.assertEqual(self.execute(), 0)
        with patch.object(fb.subprocess, "run", side_effect=KeyboardInterrupt), redirect_stdout(io.StringIO()):
            with self.assertRaises(KeyboardInterrupt):
                fb.run(self.args)
        self.assertIn("INCOMPLETE", self.recall())

    def test_changed_input_during_run_fails(self):
        self.assertEqual(self.execute(lambda _: (self.root / "Assets/Lamp.cs").write_text("changed")), 1)

    def test_rejects_outside_paths_symlinks_nonprojects_and_conflicting_ignore(self):
        for rel in ("/etc/passwd", "../x", "Assets//foo", "C:\\example", ".hidden/no", "Assets/../p"):
            with self.subTest(rel=rel), self.assertRaises(ValueError):
                fb.fingerprints(self.root, [rel])
        (self.root / "Assets/Alias.cs").symlink_to(self.root / "Assets/Lamp.cs")
        with self.assertRaises(ValueError):
            fb.fingerprints(self.root, ["Assets/Alias.cs"])
        with self.assertRaises(ValueError):
            fb.root_of(self.root / "Assets")
        store = fb.store_dir(self.root, True)
        (store / ".gitignore").write_text("different")
        with self.assertRaises(ValueError):
            fb.store_dir(self.root, True)

    def test_does_not_follow_symlinked_archive(self):
        (self.root / "UserSettings").symlink_to(self.root / "Assets", target_is_directory=True)
        with self.assertRaises(ValueError):
            fb.store_dir(self.root, True)

    def test_recall_bounds_output(self):
        for i in range(5):
            self.args.key = "lamp-" + str(i)
            self.assertEqual(self.execute(), 0)
        self.assertEqual(self.recall().count("PRIOR PASS"), 3)

    def images(self, w=2, h=2, color=70):
        import struct
        import zlib
        def chunk(name, body):
            return struct.pack(">I", len(body)) + name + body + struct.pack(">I", zlib.crc32(name + body))
        return (b"\x89PNG\r\n\x1a\n"
                + chunk(b"IHDR", struct.pack(">IIBBBBB", w, h, 8, 0, 0, 0, 0))
                + chunk(b"IDAT", zlib.compress((b"\0" + bytes([color]) * w) * h)) + chunk(b"IEND", b""))

    def compare_args(self):
        for name, value in (("before", 14), ("after", 17)):
            (self.root / (name + ".png")).write_bytes(self.images(color=value))
        return argparse.Namespace(project=self.root, key="bench", when="bench supports", step=["Widen its support"],
            input=["Assets/Lamp.cs"], before="before.png", after="after.png", view="Fixed camera A",
            observation="Support now meets ground", remaining="Rear not observed", decision="keep")

    def test_matched_visual_recipe_is_not_a_test_pass(self):
        a = self.compare_args()
        with redirect_stdout(io.StringIO()):
            self.assertEqual(fb.compare(a), 0)
        out = self.recall("bench")
        self.assertIn("OBSERVER COMPARISON", out)
        self.assertIn("before.png -> after.png", out)
        self.assertIn("Rear not observed", out)
        self.assertNotIn("PRIOR PASS", out)
        (self.root / "before.png").write_bytes(self.images(color=15))
        self.assertIn("STALE", self.recall("bench"))
        self.assertNotIn(a.step[0], self.recall("bench"))

    def test_rejected_recipe_is_not_a_recommendation(self):
        a = self.compare_args()
        a.decision = "reject"
        with redirect_stdout(io.StringIO()):
            self.assertEqual(fb.compare(a), 0)
        self.assertIn("Tried (do not repeat)", self.recall("bench"))

    def test_identical_dimensions_are_necessary_but_not_sufficient(self):
        a = self.compare_args()
        for bad in [self.images(color=14), self.images(w=3), b"not a PNG", self.images()[:-1]]:
            (self.root / "after.png").write_bytes(bad)
            with self.subTest(length=len(bad)), self.assertRaises(ValueError):
                fb.compare(a)
        self.assertFalse((self.root / fb.STORE).exists())

    def test_damaged_png_is_not_accepted(self):
        a = self.compare_args()
        data = bytearray(self.images())
        data[19] ^= 1
        (self.root / "after.png").write_bytes(data)
        with self.assertRaisesRegex(ValueError, "checksum mismatch"):
            fb.compare(a)
