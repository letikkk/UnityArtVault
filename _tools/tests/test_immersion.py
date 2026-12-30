"""Integration and helper tests for the living-world guides."""
from pathlib import Path
import tempfile
import sys
import unittest

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "_tools"))
import project_memory
import ui_style_audit
import vault


class Routing(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.index = vault.build_search_index(ROOT, None, None, False)

    def test_ui_requests(self):
        for phrase, target in [
            ("ИИ делает жёлтый интерфейс", "Color Psychology"),
            ("желтизна в интерфейсе", "Color Psychology"),
            ("UIStroke на каждом элементе", "UI Game Feel"),
            ("заливки градиенты обводки", "UI Game Feel"),
            ("добавь fade и блики в интерфейс", "UI Game Feel"),
            ("ИИ всё заливает фоном", "UI Game Feel"),
            ("UI fade glint", "UI Game Feel"),
        ]:
            with self.subTest(phrase=phrase):
                self.assertTrue(vault.search(self.index, phrase, 1)[0]["title"].startswith(target))

    def test_gameplay_references(self):
        for phrases, target in [
            (("Pirate Software", "Scawy Game", "Fears to Fathom", "сюжетные повороты"), "Narrative Through Gameplay"),
            (("R.E.P.O.", "R.E.P.O", "REPO", "How to Fish", "Content Warning", "френдслоп фармилки"), "Core Loops Systems"),
        ]:
            for phrase in phrases:
                with self.subTest(phrase=phrase):
                    hits = vault.search(self.index, phrase, 1)
                    self.assertTrue(hits and hits[0]["title"].startswith(target), hits)

    def test_creative_tasks(self):
        cases = {
            "доска эстетики": "Visual Identity",
            "взгляд NPC": "Character Presence",
            "инерция предметов": "Secondary Motion",
            "эмбиент звуки окружения": "Environmental Audio",
            "тишина в игре": "Silence and Emotional",
            "композиция кадра": "Visual Storytelling",
            "сюжет через геймплей": "Narrative Through",
            "психологический хоррор": "Psychological Horror",
            "секреты любопытство": "Curiosity",
            "значимый выбор последствия": "Meaningful Choices",
            "сенсорное погружение": "Sensory Storytelling",
            "адаптивные подсказки": "Invisible Tutorials",
            "память проекта новый чат": "Persistent Project",
            "анкета GDD перед началом проекта": "Living Game Design",
            "библиотека стилей Scawy Game": "Visual Identity",
            "живой диздок": "Living Game Design",
            "матрица механик": "Systemic Content",
            "профилирование памяти": "Unity 6 Memory",
        }
        for phrase, target in cases.items():
            with self.subTest(phrase=phrase):
                found = vault.search(self.index, phrase, 1)
                self.assertTrue(found and found[0]["title"].startswith(target), [x["title"] for x in found])

    def test_skills_and_checklist(self):
        for skill in ("art-direction", "narrative-design", "horror-design", "project-memory"):
            self.assertTrue((ROOT / "skills" / ("unity-" + skill) / "SKILL.md").is_file())
        for name in ("unity-art-vault", "unity-ui-ux", "unity-art-direction", "unity-asset-qa"):
            doc = (ROOT / "skills" / name / "SKILL.md").read_text().lower()
            for word in ("yellow", "uistroke", "gradients", "fade", "glint", "focus", "reduced motion"):
                self.assertIn(word, doc)
        self.assertIn("кадров", vault.read_section(self.index, "UI Game Feel and Interaction Feedback", "UI review"))


class Documentation(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        (self.root / "Assets").mkdir()
        (self.root / "ProjectSettings").mkdir()
        (self.root / "ProjectSettings/ProjectVersion.txt").touch()
        self.docs = self.root / "GameDocumentation"

    def test_inspection_does_not_create(self):
        self.assertEqual(len(project_memory.records(self.root)), 8)
        self.assertFalse(self.docs.exists())

    def test_selective_and_non_destructive(self):
        project_memory.records(self.root, ["ArtBible"])
        self.assertEqual([x.name for x in self.docs.iterdir()], ["ArtBible.md"])
        art = self.docs / "ArtBible.md"
        art.write_text("ручная запись")
        status = project_memory.records(self.root, project_memory.TEMPLATES)
        self.assertEqual(status["ArtBible"], "existing")
        self.assertEqual(art.read_text(), "ручная запись")
        self.assertEqual(len(list(self.docs.glob("*.md"))), 8)

    def test_new_game_interview(self):
        project_memory.records(self.root, ["GameVision"])
        doc = self.docs / "GameVision.md"
        self.assertEqual(doc.read_text(), (ROOT / "_tools/templates/GDD.ru.md").read_text())
        for term in ("Финал", "Style ID", "Интерфейс", "Подтверждение пользователя"):
            self.assertIn(term, doc.read_text())
        doc.write_text("Ответы автора")
        project_memory.records(self.root, ["GameVision"])
        self.assertEqual(doc.read_text(), "Ответы автора")

    def test_invalid_targets(self):
        with self.assertRaises(ValueError):
            project_memory.records(self.root / "Assets", ["Narrative"])
        with self.assertRaises(ValueError):
            project_memory.records(self.root, ["../other"])
        self.docs.symlink_to(self.root / "Assets", target_is_directory=True)
        with self.assertRaises(ValueError):
            project_memory.records(self.root, ["Narrative"])
        self.assertFalse((self.root / "Assets/Narrative.md").exists())


class StyleChecks(unittest.TestCase):
    def test_signals_and_lines(self):
        report = ui_style_audit.audit("""/* .old { color: #ff0; } */
.row { background-color: #ffdf51; border-left-width: 1px; }
.label { color: rgb(255,215,100); }
.icon { background-image: linear-gradient(red, blue); }""")
        self.assertEqual(report["counts"], {"surface": 2, "edge": 1, "warm-swatch": 2, "gradient": 1})
        self.assertEqual(report["matches"][0]["line"], 2)

    def test_neutral_or_invisible(self):
        report = ui_style_audit.audit(".item {color: #ddd; background-color: #fc20; border-width: 0px; }")
        self.assertEqual(report["counts"], {})

    def test_focus_is_reviewable(self):
        report = ui_style_audit.audit(".nav:focus {border-top-width: 2px;}")
        self.assertEqual(report["matches"][0]["selector"], ".nav:focus")
        self.assertEqual(report["counts"], {"edge": 1})
