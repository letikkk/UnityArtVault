"""Run with python3 -B test_choice_probe.py. Tests operate on in-memory copies."""
import contextlib
import copy
import io
import unittest
from pathlib import Path
from choice_probe import ModelError, compare, play, read_model, survey


class ProbeChecks(unittest.TestCase):
    def setUp(self):
        self.model = read_model(Path(__file__).with_name("last_ferry.json"))

    def test_base_model_and_endings(self):
        report = survey(self.model)
        self.assertEqual((8, 10), (report["reachable_scenes"], report["transitions"]))
        self.assertEqual([], report["trapped_scenes"])
        self.assertEqual([], report["missing_endings"])
        self.assertEqual([], report["unreachable_scenes"])
        self.assertEqual([], report["same_successor"])
        self.assertEqual({"passengers_met": ["bell", "lash", "ring"],
                          "seedlings_delivered": ["tow", "lash", "hand"]}, report["ending_traces"])

    def test_preview_cancel_change_and_replay(self):
        capture = io.StringIO()
        with contextlib.redirect_stdout(capture):
            play(self.model, ["ask", "back", "bell", "back", "tow", "lash", "hand"])
        self.assertTrue(capture.getvalue().strip().endswith("Result: seedlings_delivered"))

    def test_labels_without_consequences(self):
        self.model["scenes"]["quay"]["moves"]["tow"][1] = "at_bell"
        report = survey(self.model)
        self.assertEqual(["seedlings_delivered"], report["missing_endings"])
        self.assertEqual(["bell", "tow"], report["same_successor"][0]["actions"])

    def test_closed_cycle_with_no_dead_end(self):
        root = self.model["scenes"]
        root["at_skiff"]["moves"] = {"tighten": ["Take up slack.", "knotted"]}
        root["knotted"] = {"read": "The line is still tight.", "moves": {"loosen": ["Loosen it.", "at_skiff"]}}
        report = survey(self.model)
        self.assertEqual({"at_skiff", "knotted"}, set(report["trapped_scenes"]))
        self.assertEqual({"scene": "at_skiff", "inputs": ["tow"]}, report["first_trap"])

    def test_optional_expression_is_only_a_diagnostic(self):
        moves = self.model["scenes"]["briefing"]["moves"]
        moves["nod"] = ["Nod goodbye instead.", "quay"]
        report = survey(self.model)
        self.assertEqual([], report["missing_endings"])
        self.assertEqual([], report["trapped_scenes"])
        self.assertEqual(1, len(report["same_successor"]))

    def test_invalid_target_or_missing_terminal(self):
        broken = copy.deepcopy(self.model)
        broken["scenes"]["quay"]["moves"]["tow"][1] = "typo"
        with self.assertRaises(ModelError):
            survey(broken)
        with self.assertRaises(ModelError):
            survey({"start": "loop", "scenes": {"loop": {"read": "Wait", "moves": {"wait": ["Wait", "loop"]}}}})

    def test_shortest_delayed_choice_difference(self):
        diff = compare(self.model, "at_bell", "at_skiff")
        self.assertEqual(["lash"], diff["shared_inputs"])
        self.assertEqual((["ring"], ["hand"]), (diff["left"]["actions"], diff["right"]["actions"]))
        self.assertEqual([], compare(self.model, "bell_arrival", "tow_arrival")["shared_inputs"])

    def test_independent_states_with_same_future_choices(self):
        scenes = self.model["scenes"]
        scenes["other"] = copy.deepcopy(scenes["briefing"])
        scenes["other"]["read"] = "Different expressive response."
        scenes["other"]["moves"]["back"][0] = "Leave quietly."
        self.assertFalse(compare(self.model, "other", "briefing")["distinguishable"])

    def test_pair_cap_is_inconclusive_not_a_pass(self):
        with self.assertRaises(ModelError):
            compare(self.model, "at_bell", "at_skiff", cap=1)

    def test_replay_rejects_illegal_and_post_ending_inputs(self):
        for seq in (["hand"], ["bell", "lash", "ring", "back"]):
            with self.subTest(seq=seq), contextlib.redirect_stdout(io.StringIO()), self.assertRaises(ModelError):
                play(self.model, seq)

    def test_nonterminal_without_exits_and_start_witness(self):
        self.model["scenes"]["quay"]["moves"] = {}
        report = survey(self.model)
        self.assertEqual({"scene": "quay", "inputs": []}, report["first_trap"])
        with contextlib.redirect_stdout(io.StringIO()), self.assertRaises(ModelError):
            play(self.model, [])


if __name__ == "__main__":
    unittest.main()
