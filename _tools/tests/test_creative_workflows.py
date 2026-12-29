"""Integration checks against the actual local creative guides, without optional libraries."""
import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "_tools"))
import vault


class CreativeWorkflowTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.index = vault.build_search_index(ROOT, None, None, False)

    def test_player_control_and_pacing(self):
        for query, prefix in [
            ("кнопки лифта вместо катсцены", "Player Agency"),
            ("elevator buttons", "Player Agency"),
            ("ИИ спамит катсценами", "Gameplay Pacing"),
            ("cutscene pacing", "Gameplay Pacing"),
            ("скучная поездка на самокате до 14 школы", "Meaningful Traversal"),
            ("boring scooter ride", "Meaningful Traversal"),
            ("переключатель не работает", "Interaction Depth"),
            ("компьютер с рабочей ОС", "Diegetic Computers"),
            ("открыть программу на компе", "Diegetic Computers"),
        ]:
            with self.subTest(query=query):
                self.assert_top(query, prefix)

    def assert_top(self, query, prefix):
        doc = vault.search(self.index, query, k=1)[0]
        self.assertEqual(doc["source"], "native")
        self.assertTrue(doc["title"].startswith(prefix), doc["title"])

    def test_visual_workflows(self):
        for query, prefix in [
            ("визуальные референсы", "Visual Research"),
            ("интерфейс в стиле Voices of the Void", "UI Art Direction"),
            ("сделай интерфейс в стиле игры по фото", "UI Art Direction"),
            ("лист ассетов для школьного кабинета", "Concept Art"),
            ("asset sheet", "Concept Art"),
            ("кубы вместо моделей", "From Blockout"),
            ("скачать бесплатные 3D модели с текстурами и ригом", "From Blockout"),
            ("itch.io free rigged characters", "From Blockout"),
            ("сравнить скриншот с референсом", "Visual Fidelity"),
            ("ИИ всё упрощает", "AI Agent Execution"),
        ]:
            with self.subTest(query=query):
                self.assert_top(query, prefix)

    def test_scene_benchmark_cases(self):
        title = "Blender Scene Benchmarks and Visual Decisions"
        self.assert_top("36 бенчмарков Blender", title)
        self.assert_top("VHS workshop window overpowers CRT", title)
        self.assertIn(title, vault.matching_symptoms(
            self.index, "PSX пропала дорожка и калитка в тенях")[0])
        first = vault.read_section(self.index, title, "First frame")
        images = ROOT / "benchmarks" / "images"
        styles = ["realistic", "party_toon", "vhs_domestic", "psx", "cozy_lowpoly", "block_voxel"]
        for key, scene in [("C", "01_cellar"), ("B", "02_field_barn"), ("W", "03_workshop")]:
            for number, style in enumerate(styles, 1):
                code = f"{key}{number:02d}"
                with self.subTest(case=code):
                    self.assertIn(code, first)
                    case = vault.read_section(self.index, title, code)
                    filename = f"{scene}__{number:02d}_{style}.jpg"
                    self.assertTrue((images / filename).is_file())
                    self.assertIn(f"../benchmarks/images/{filename}", case)
                    self.assertEqual(case.count("!["), 1)
                    for item in ("A без Vault", "B с Vault", "Правка", "Проверка"):
                        self.assertIn(f"**{item}.**", case)

    def test_review_section_is_available(self):
        review = vault.read_section(self.index, "AI Agent Execution Discipline", "Final review")
        for label in ("Agency", "Pacing", "Interactivity", "Immersion", "Art direction",
                      "References", "Asset quality", "Creative effort", "Verification"):
            self.assertIn(f"| {label} |", review)

    def test_guide_discovery(self):
        home = (ROOT / "000 Home.md").read_text()
        skills = "\n".join(f.read_text() for f in (ROOT / "skills").glob("*/SKILL.md"))
        docs = [d for d in self.index["docs"]
                if d["source"] == "native" and d["status"] == "local-guidance"]
        self.assertGreaterEqual(len(docs), 11)
        for doc in docs:
            with self.subTest(title=doc["title"]):
                link = "[[" + doc["title"] + "]]"
                self.assertIn(link, home)
                self.assertIn(link, skills)
                self.assertTrue(doc["sym"])
                self.assertGreaterEqual(len(vault.list_sections(self.index, doc["title"])), 3)

    def test_skill_metadata(self):
        for path in (ROOT / "skills").glob("*/SKILL.md"):
            with self.subTest(skill=path.parent.name):
                fields = path.read_text().split("---", 2)[1].strip().splitlines()
                self.assertEqual(fields[0], "name: " + path.parent.name)
                description = json.loads(fields[1].removeprefix("description: "))
                self.assertTrue(0 < len(description) <= 1024)
