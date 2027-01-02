"""Regression tests for bilingual intent and explicit design exclusions."""
import contextlib
import io
import json
import sys
import unittest
from unittest.mock import patch
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "_tools"))
import vault


class QueryIntentTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.index = vault.build_search_index(ROOT, None, None, False)

    def test_risk_reward_retrieval_handles_inflections(self):
        for phrase in ("риск и награда", "механика риска и награды"):
            with self.subTest(phrase=phrase):
                hit = vault.search(self.index, phrase, 1, "native")[0]
                self.assertIn("Risk-Reward", hit["title"])

    def test_accessible_practice_does_not_promote_excluded_combat(self):
        phrase = "accessible rhythmic training without combat"
        hit = vault.search(self.index, phrase, 1, "native")[0]
        self.assertIn("Accessibility", hit["title"])
        self.assertNotIn("combat", vault.expand_query_tokens(phrase))

    def test_exclusion_is_phrase_local_and_never_erases_bug_symptoms(self):
        tokens = vault.expand_query_tokens
        self.assertNotIn("enemy", tokens("sandbox without a timer or enemies"))
        self.assertNotIn("таймер", tokens("песочница без боя и таймера"))
        self.assertIn("combat", tokens("travel without enemies, then combat"))
        self.assertIn("shader", tokens("mesh without shader"))
        self.assertIn("combat", tokens("combat with a timer"))

    def test_multi_focus_preserves_each_independent_ranking(self):
        queries = ["wet asphalt puddle shader", "game accessibility"]
        with patch.object(vault, "load_or_build_index", return_value=self.index):
            buffer = io.StringIO()
            args = ["--source", "native", "--json", "-k", "2"]
            for q in queries:
                args.extend(["--focus", q])
            with contextlib.redirect_stdout(buffer):
                self.assertEqual(vault.main(args), 0)
            reports = json.loads(buffer.getvalue())["focus"]
            self.assertEqual([r["query"] for r in reports], queries)
            for report in reports:
                expected = vault.search(self.index, report["query"], 2, "native")
                self.assertEqual(report["results"], expected)
                self.assertEqual(len(expected), 2)
            # Old positional mode must retain the existing ungrouped schema.
            buffer = io.StringIO()
            with contextlib.redirect_stdout(buffer):
                self.assertEqual(vault.main(["--source", "native", "--json", queries[0]]), 0)
            self.assertIn("results", json.loads(buffer.getvalue()))

    def test_multi_focus_rejects_ambiguous_mixed_modes(self):
        for args in (["--focus", "interaction", "shader"], ["--focus", "  "],
                     ["--focus", "shader", "--sections", "UI"]):
            with self.subTest(args=args), contextlib.redirect_stderr(io.StringIO()):
                with self.assertRaises(SystemExit) as exc:
                    vault.main(args)
                self.assertEqual(exc.exception.code, 2)

    def test_russian_technical_vocabulary_without_english_keywords(self):
        for phrase, prefix in (
            ("профайлинг в редакторе", "Unity 6 CPU GPU Profiling"),
            ("тестирование сборки под виндовс", "Unity 6 Automated Testing"),
            ("после отмены асинхронный колбэк", "Unity 6 CSharp Architecture"),
        ):
            with self.subTest(phrase=phrase):
                hit = vault.search(self.index, phrase, 1, "native")[0]
                self.assertTrue(hit["title"].startswith(prefix), hit["title"])

    def test_specialist_workflow_retrieval_bilingual(self):
        cases = (
            ("blender profile mesh bevel gap", "Measured Blender Modeling"),
            ("измерить геометрию модели blender", "Measured Blender Modeling"),
            ("occlusion matte silhouette reference", "Visual Fidelity and Reference Comparison"),
            ("разбор кадра окклюзия силуэт пропал", "Visual Fidelity and Reference Comparison"),
            ("проверить префаб undo redo", "Unity Editor Scene and Prefab Authoring"),
            ("game design choice path dead end", "Meaningful Choices and Consequences"),
            ("повторить проверенный рецепт проекта", "Persistent Project Memory"),
        )
        for query, prefix in cases:
            with self.subTest(query=query):
                titles = [h["title"] for h in vault.search(self.index, query, 3, "native")]
                self.assertTrue(any(t.startswith(prefix) for t in titles), titles)

    def test_batch_reads_share_one_index_and_preserve_complete_sections(self):
        requests = [
            ("AI Agent Execution Discipline", "Five-minute contract rehearsal"),
            ("Core Loops Systems and Risk-Reward Tuning", vault.list_sections(self.index, "Core Loops Systems and Risk-Reward Tuning")[0]),
        ]
        args = []
        for title, heading in requests:
            args.extend(["--read", title, heading])
        with patch.object(vault, "load_or_build_index", return_value=self.index) as build:
            output = io.StringIO()
            with contextlib.redirect_stdout(output):
                self.assertEqual(vault.main(args), 0)
            build.assert_called_once()
            for title, heading in requests:
                body = vault.read_section(self.index, title, heading)
                self.assertNotIn("not found in", body)
                self.assertIn(body, output.getvalue())
            output = io.StringIO()
            with contextlib.redirect_stdout(output):
                self.assertEqual(vault.main(args[:3]), 0)
            self.assertEqual(output.getvalue(), vault.read_section(self.index, *requests[0]) + "\n")

    def test_batch_heading_inventory_preserves_single_heading_mode(self):
        titles = ["Core Loops Systems and Risk-Reward Tuning", "UI Game Feel and Interaction Feedback"]
        with patch.object(vault, "load_or_build_index", return_value=self.index):
            output = io.StringIO()
            with contextlib.redirect_stdout(output):
                self.assertEqual(vault.main(["--sections", titles[0], "--sections", titles[1]]), 0)
            for title in titles:
                self.assertIn("## " + title, output.getvalue())
                self.assertIn("\n".join(vault.list_sections(self.index, title)), output.getvalue())
            output = io.StringIO()
            with contextlib.redirect_stdout(output):
                self.assertEqual(vault.main(["--sections", titles[0]]), 0)
            self.assertEqual(output.getvalue(), "\n".join(vault.list_sections(self.index, titles[0])) + "\n")

    def test_end_of_clause_no_is_an_exclusion_not_a_spawn_bug(self):
        tokens = vault.expand_query_tokens
        self.assertNotIn("enemy", tokens("garden exploration no enemies"))
        self.assertNotIn("timer", tokens("garden no timers and no enemies"))
        self.assertIn("combat", tokens("no enemies, then combat"))
        self.assertIn("enemy", tokens("no enemies spawn after reload"))
        self.assertIn("spawn", tokens("no enemies spawn after reload"))

    def test_russian_world_guidance_and_rest_vocabulary(self):
        for phrase, prefix in (
            ("прогулочная игра ориентиры", "Meaningful Traversal"),
            ("передышка между сложными сценами", "Boredom Breakers"),
        ):
            with self.subTest(phrase=phrase):
                hit = vault.search(self.index, phrase, 1, "native")[0]
                self.assertTrue(hit["title"].startswith(prefix), hit["title"])
