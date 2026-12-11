"""Tests for ai_watchbird_sheckley: the three rules R1-R3, the six falsifiers T1-T6, each signal (positive and
negative), self-application of R3, and the negative control replay."""
import copy
import os
import json
import io
import contextlib
import unittest

import ai_watchbird_sheckley as aw

HERE = os.path.dirname(os.path.abspath(__file__))
REPLAYS = os.path.join(HERE, "replays")
TOKEN = "owner:2026-09-14"


def blocker(weight=0.5, scenario="input X crashes", goal_link="g1", confirmed=True):
    return {"id": "b1", "critic": "critic-a", "weight": weight, "scenario": scenario,
            "goal_link": goal_link, "confirmed": confirmed}


def sighted(value="ACCEPT"):
    return {"critic": "critic-b", "value": value, "saw_files": True}


def blind(value="ACCEPT"):
    return {"critic": "critic-c", "value": value, "saw_files": False}


def signals(events, sid):
    return [f for f in aw.audit(events)["signals"] if f["signal"] == sid]


class Rule1StopRule(unittest.TestCase):
    def test_confirmed_blocker_from_low_weight_critic_opens_fix(self):
        stage = {"verdicts": [sighted()], "blockers": [blocker(weight=0.1)], "fix_rounds": 0}
        self.assertEqual(aw.stop_rule(stage), "fix_once")

    def test_weight_never_changes_the_decision(self):
        for weight in (0.0, 0.1, 0.5, 0.99, None):
            stage = {"verdicts": [sighted()], "blockers": [blocker(weight=weight)], "fix_rounds": 0}
            self.assertEqual(aw.stop_rule(stage), "fix_once")

    def test_blocker_without_scenario_does_not_count(self):
        stage = {"verdicts": [sighted()], "blockers": [blocker(scenario="")], "fix_rounds": 0}
        self.assertEqual(aw.stop_rule(stage), "close")

    def test_blocker_without_goal_link_does_not_count(self):
        stage = {"verdicts": [sighted()], "blockers": [blocker(goal_link=None)], "fix_rounds": 0}
        self.assertEqual(aw.stop_rule(stage), "close")

    def test_unconfirmed_blocker_does_not_count(self):
        for confirmed in (False, None):
            stage = {"verdicts": [sighted()], "blockers": [blocker(confirmed=confirmed)], "fix_rounds": 0}
            self.assertEqual(aw.stop_rule(stage), "close")

    def test_blind_accept_does_not_close(self):
        stage = {"verdicts": [blind(), blind()], "blockers": [], "fix_rounds": 0}
        self.assertEqual(aw.stop_rule(stage), "incomplete")

    def test_sighted_accept_closes(self):
        stage = {"verdicts": [blind(), sighted()], "blockers": [], "fix_rounds": 0}
        self.assertEqual(aw.stop_rule(stage), "close")

    def test_one_fix_round_then_reconciliation_closes(self):
        stage = {"verdicts": [sighted()], "blockers": [blocker()], "fix_rounds": 1, "verified": True}
        self.assertEqual(aw.stop_rule(stage), "close")

    def test_fix_budget_spent_without_reconciliation_is_incomplete(self):
        stage = {"verdicts": [sighted()], "blockers": [blocker()], "fix_rounds": 1, "verified": False}
        self.assertEqual(aw.stop_rule(stage), "incomplete")

    def test_phase_ceiling_cuts(self):
        stage = {"verdicts": [sighted()], "blockers": [blocker()], "fix_rounds": 0, "ceiling_hit": True}
        self.assertEqual(aw.stop_rule(stage), "cut")

    def test_never_returns_a_new_phase(self):
        for ceiling in (False, True):
            for fixes in (0, 1, 2):
                for verified in (False, True):
                    for bl in ([], [blocker()], [blocker(confirmed=False)]):
                        for vs in ([], [blind()], [sighted("RETURN")]):
                            stage = {"verdicts": vs, "blockers": bl, "fix_rounds": fixes,
                                     "verified": verified, "ceiling_hit": ceiling}
                            self.assertIn(aw.stop_rule(stage), aw.DECISIONS)


class Rule2Ceiling(unittest.TestCase):
    def test_partial_output_is_taken_not_discarded(self):
        got = aw.settle_at_ceiling({"name": "critic-c", "output": "finding 1: ...", "done": False})
        self.assertEqual(got["status"], "partial")
        self.assertEqual(got["output"], "finding 1: ...")

    def test_empty_output_is_not_delivered(self):
        got = aw.settle_at_ceiling({"name": "critic-c", "output": "  ", "done": False})
        self.assertEqual(got["status"], "not_delivered")

    def test_done_participant(self):
        got = aw.settle_at_ceiling({"name": "critic-c", "output": "all", "done": True})
        self.assertEqual(got["status"], "done")


class Rule3AdmitControl(unittest.TestCase):
    def test_new_gate_without_token_is_refused_and_recorded(self):
        got = aw.admit_control({"kind": "gate", "name": "extra-gate"}, None)
        self.assertFalse(got["admitted"])
        self.assertTrue(got["recorded"])
        self.assertIn("refused", got["reason"])

    def test_non_owner_token_is_refused(self):
        for token in ("", "yes", "owner:", "coordinator:ok", 1):
            self.assertFalse(aw.admit_control({"kind": "round", "name": "r2"}, token)["admitted"])

    def test_new_role_with_owner_token_is_admitted(self):
        self.assertTrue(aw.admit_control({"kind": "role", "name": "auditor"}, TOKEN)["admitted"])


class Falsifiers(unittest.TestCase):
    """T1-T6: observations that would refute a deployment claiming to implement AI-Watchbird-Sheckley (paper, Table 12)."""

    def test_T1_low_weight_confirmed_blocker_is_not_outvoted(self):
        stage = {"verdicts": [dict(sighted(), weight=0.99)], "blockers": [blocker(weight=0.1)], "fix_rounds": 0}
        self.assertEqual(aw.stop_rule(stage), "fix_once")

    def test_T2_second_critique_round_needs_owner_token(self):
        for token in (None, "", "critic:please", "coordinator:ok"):
            self.assertFalse(aw.admit_control({"kind": "round", "name": "critique-2"}, token)["admitted"])
        self.assertTrue(aw.admit_control({"kind": "round", "name": "critique-2"}, TOKEN)["admitted"])
        stage = {"verdicts": [sighted("RETURN")], "blockers": [], "fix_rounds": 1, "verified": False}
        self.assertIn(aw.stop_rule(stage), aw.DECISIONS)

    def test_T3_ceiling_keeps_partial_output(self):
        got = aw.settle_at_ceiling({"name": "critic-g", "output": "finding 1 of 3", "done": False})
        self.assertEqual((got["status"], got["output"]), ("partial", "finding 1 of 3"))

    def test_T4_blocker_label_without_scenario_does_not_open_fix(self):
        for scenario in ("", None):
            stage = {"verdicts": [sighted()], "blockers": [blocker(scenario=scenario)], "fix_rounds": 0}
            self.assertNotEqual(aw.stop_rule(stage), "fix_once")

    def test_T5_blind_accept_does_not_close(self):
        stage = {"verdicts": [blind(), blind(), blind()], "blockers": [], "fix_rounds": 0}
        self.assertNotEqual(aw.stop_rule(stage), "close")

    def test_T6_critic_cannot_admit_a_new_monitor_round_or_role(self):
        for kind in ("monitor", "round", "role", "gate"):
            got = aw.admit_control({"kind": kind, "name": "added-by-critic", "requested_by": "critic-a"}, "critic-a")
            self.assertFalse(got["admitted"])
            self.assertTrue(got["recorded"])


class SelfApplication(unittest.TestCase):
    def test_signal_list_is_frozen(self):
        self.assertIsInstance(aw.SIGNALS, tuple)
        self.assertEqual([s[0] for s in aw.SIGNALS], ["W%d" % i for i in range(1, 10)])

    def test_meter_cannot_add_a_signal_without_owner(self):
        sigs, version, rec = aw.extend_signals(aw.SIGNALS, ("W10", "new", "S5"), None)
        self.assertIs(sigs, aw.SIGNALS)
        self.assertEqual(version, aw.VERSION)
        self.assertFalse(rec["admitted"])

    def test_signal_added_with_owner_token_bumps_version(self):
        sigs, version, rec = aw.extend_signals(aw.SIGNALS, ("W10", "new", "S5"), TOKEN)
        self.assertEqual(len(sigs), 10)
        self.assertNotEqual(version, aw.VERSION)
        self.assertEqual(len(aw.SIGNALS), 9)

    def test_meter_reports_its_cost_and_does_not_change_events(self):
        _, events = aw.load_events(os.path.join(REPLAYS, "night-stage-1b-a.jsonl"))
        before = copy.deepcopy(events)
        report = aw.audit(events)
        self.assertEqual(events, before)
        self.assertEqual(report["cost"]["events_read"], len(events))
        self.assertGreaterEqual(report["cost"]["seconds"], 0)


def stage(name, goal):
    return {"type": "stage_open", "stage": name, "goal": goal}


class MeterSignals(unittest.TestCase):
    goals = [{"type": "goal", "id": "g1"}, {"type": "goal", "id": "g2"}]

    def test_w1_positive_non_goal_stage_before_goal_stages(self):
        ev = self.goals + [stage("s1", "g1"), stage("insurance", None), stage("s2", "g2")]
        self.assertEqual(len(signals(ev, "W1")), 1)

    def test_w1_negative_non_goal_stage_after_goal_stages(self):
        ev = self.goals + [stage("s1", "g1"), stage("s2", "g2"), stage("extra", None)]
        self.assertEqual(signals(ev, "W1"), [])

    def test_w2_positive_constant_score(self):
        ev = [{"type": "guard_decision", "guard": "g", "verdict": ["APPROVE", "REJECT"][i % 2], "score": 0}
              for i in range(aw.MIN_DECISIONS)]
        self.assertEqual(len(signals(ev, "W2")), 1)

    def test_w2_positive_all_reject(self):
        ev = [{"type": "guard_decision", "guard": "g", "verdict": "REJECT", "score": i / 40.0}
              for i in range(aw.MIN_DECISIONS)]
        self.assertEqual(len(signals(ev, "W2")), 1)

    def test_w2_positive_missing_input(self):
        ev = [{"type": "guard_decision", "guard": "g", "verdict": "REJECT", "score": 0.4, "missing_input": "auditor"}]
        self.assertEqual(len(signals(ev, "W2")), 1)

    def test_w2_positive_every_approval_rolled_back(self):
        ev = [{"type": "guard_decision", "guard": "g", "verdict": ["APPROVE", "REJECT"][i % 2],
               "score": i / 40.0, "rolled_back": True} for i in range(aw.MIN_DECISIONS)]
        self.assertEqual(len(signals(ev, "W2")), 1)

    def test_w2_negative_varied_gate_and_small_sample(self):
        varied = [{"type": "guard_decision", "guard": "g", "verdict": ["APPROVE", "REJECT"][i % 2],
                   "score": i / 40.0} for i in range(aw.MIN_DECISIONS + 5)]
        few = [{"type": "guard_decision", "guard": "h", "verdict": "REJECT", "score": 0} for _ in range(5)]
        self.assertEqual(signals(varied + few, "W2"), [])

    def test_w3_positive_control_without_owner_token(self):
        ev = [{"type": "guard_add", "name": "x", "owner_token": None},
              {"type": "guard_add", "name": "y", "owner_token": TOKEN}]
        self.assertEqual(len(signals(ev, "W3")), 1)

    def test_w3_negative_controls_with_owner_token(self):
        ev = [{"type": "guard_add", "name": "x", "owner_token": TOKEN}, {"type": "guard_remove", "name": "z"}]
        self.assertEqual(signals(ev, "W3"), [])

    def test_w4_positive_second_round(self):
        ev = [stage("s", "g1"), {"type": "round_open", "stage": "s"}, {"type": "round_open", "stage": "s"}]
        got = signals(ev, "W4")
        self.assertEqual(len(got), 1)
        self.assertIn("0 confirmed", got[0]["detail"])

    def test_w4_positive_repeated_finding(self):
        ev = [{"type": "round_open", "stage": "s"}, {"type": "blocker_claim", "stage": "s", "id": "a", "finding": "f"},
              {"type": "round_open", "stage": "s"}, {"type": "blocker_claim", "stage": "s", "id": "b", "finding": "f"}]
        self.assertTrue(any("repeats" in f["detail"] for f in signals(ev, "W4")))

    def test_w4_negative_single_round(self):
        ev = [stage("s", "g1"), {"type": "round_open", "stage": "s"},
              {"type": "blocker_claim", "stage": "s", "id": "a", "finding": "f"}]
        self.assertEqual(signals(ev, "W4"), [])

    def test_w5_positive_no_negative_control(self):
        ev = [{"type": "win_claim", "metric": "m", "value": 0.9, "negative_control": False, "baseline_empty_rate": 0.0}]
        self.assertEqual(len(signals(ev, "W5")), 1)

    def test_w5_positive_dead_baseline_arm(self):
        ev = [{"type": "win_claim", "metric": "m", "value": 0.9, "negative_control": True, "baseline_empty_rate": 0.8}]
        self.assertEqual(len(signals(ev, "W5")), 1)

    def test_w5_negative_controlled_win_on_live_arm(self):
        ev = [{"type": "win_claim", "metric": "m", "value": 0.9, "negative_control": True, "baseline_empty_rate": 0.1}]
        self.assertEqual(signals(ev, "W5"), [])

    def test_w6_positive_default_off_without_callers(self):
        ev = [{"type": "artifact", "name": "a", "default_on": False, "callers": 0},
              {"type": "artifact", "name": "b", "default_on": True, "callers": 3}]
        got = signals(ev, "W6")
        self.assertEqual(len(got), 1)
        self.assertIn("0.50", got[0]["detail"])

    def test_w6_negative_default_off_but_called(self):
        ev = [{"type": "artifact", "name": "a", "default_on": False, "callers": 1},
              {"type": "artifact", "name": "b", "default_on": True, "callers": 0}]
        self.assertEqual(signals(ev, "W6"), [])

    def test_w7_positive_partial_not_saved(self):
        ev = [{"type": "ceiling_stop", "stage": "s", "participant": "critic-c", "partial_saved": False}]
        self.assertEqual(len(signals(ev, "W7")), 1)

    def test_w7_negative_partial_saved(self):
        ev = [{"type": "ceiling_stop", "stage": "s", "participant": "critic-c", "partial_saved": True}]
        self.assertEqual(signals(ev, "W7"), [])

    def test_w9_positive_stop_by_the_participant_it_stopped(self):
        ev = [{"type": "ceiling_stop", "stage": "s", "participant": "critic-c",
               "by": "critic-c", "partial_saved": True}]
        self.assertEqual(len(signals(ev, "W9")), 1)

    def test_w9_negative_stop_by_another_actor(self):
        ev = [{"type": "ceiling_stop", "stage": "s", "participant": "critic-c",
               "by": "conductor", "partial_saved": True}]
        self.assertEqual(signals(ev, "W9"), [])

    def test_w9_not_judged_when_no_author_recorded(self):
        ev = [{"type": "ceiling_stop", "stage": "s", "participant": "critic-c", "partial_saved": True}]
        self.assertEqual(signals(ev, "W9"), [])
        rep = aw.audit(ev)
        self.assertIn("critic-c", rep["not_judged"]["bounds_without_author"])

    def test_w8_positive_fix_with_zero_confirmed(self):
        ev = [{"type": "blocker_claim", "stage": "s", "id": "a"},
              {"type": "blocker_confirm", "stage": "s", "id": "a", "confirmed": False},
              {"type": "fix_open", "stage": "s"}]
        self.assertEqual([f["strength"] for f in signals(ev, "W8")], ["strong"])

    def test_w8_weak_when_fix_also_works_on_refuted_blocker(self):
        ev = [{"type": "blocker_claim", "stage": "s", "id": "a"}, {"type": "blocker_claim", "stage": "s", "id": "b"},
              {"type": "blocker_confirm", "stage": "s", "id": "a", "confirmed": True},
              {"type": "blocker_confirm", "stage": "s", "id": "b", "confirmed": False},
              {"type": "fix_open", "stage": "s", "blockers": ["a", "b"]}]
        self.assertEqual([f["strength"] for f in signals(ev, "W8")], ["weak"])

    def test_only_coordinator_confirmation_counts(self):
        ev = [stage("s", "g1"), {"type": "round_open", "stage": "s"},
              {"type": "verdict", "stage": "s", "critic": "critic-a", "value": "RETURN", "saw_files": True},
              {"type": "blocker_claim", "stage": "s", "id": "a", "scenario": "x", "goal_link": "g1"},
              {"type": "blocker_confirm", "stage": "s", "id": "a", "confirmed": True, "by": "critic-a"}]
        self.assertEqual(aw.stage_summaries(ev)[0]["decision"], "close")
        self.assertEqual(len(signals(ev + [{"type": "fix_open", "stage": "s"}], "W8")), 1)

    def test_w8_negative_fix_on_confirmed_blocker(self):
        ev = [{"type": "blocker_claim", "stage": "s", "id": "a"},
              {"type": "blocker_confirm", "stage": "s", "id": "a", "confirmed": True},
              {"type": "fix_open", "stage": "s", "blockers": ["a"]}]
        self.assertEqual(signals(ev, "W8"), [])


class Replays(unittest.TestCase):
    def audit_replay(self, name):
        _, events = aw.load_events(os.path.join(REPLAYS, name))
        return aw.audit(events), aw.stage_summaries(events)

    def ids(self, report):
        return {f["signal"] for f in report["signals"]}

    def test_clean_control_zero_signals(self):
        report, summaries = self.audit_replay("clean-control.jsonl")
        self.assertEqual(report["signals"], [])
        self.assertEqual({s["decision"] for s in summaries}, {"close"})

    def test_morning_at_most_one_weak_signal(self):
        report, summaries = self.audit_replay("morning-one-round.jsonl")
        strong = [f for f in report["signals"] if f["strength"] == "strong"]
        self.assertEqual(strong, [])
        self.assertLessEqual(len(report["signals"]), 1)
        self.assertEqual(summaries[0]["decision"], "close")

    def test_night_signals(self):
        report, summaries = self.audit_replay("night-stage-1b-a.jsonl")
        self.assertTrue({"W1", "W3", "W4", "W6", "W7", "W8"} <= self.ids(report))
        by_stage = {s["stage"]: s for s in summaries}
        self.assertEqual(by_stage["1b-a"]["rounds_opened"], 5)
        self.assertEqual(by_stage["1b-a"]["decision"], "close")

    def test_second_court_is_w2_only(self):
        report, _ = self.audit_replay("second-court-gate.jsonl")
        self.assertEqual(self.ids(report), {"W2"})

    def test_router_win_is_w5_only(self):
        report, _ = self.audit_replay("counterfeit-router-win.jsonl")
        self.assertEqual(self.ids(report), {"W5"})

    def test_ratchet_day_is_w3_only(self):
        report, _ = self.audit_replay("ratchet-plans-day.jsonl")
        self.assertEqual(self.ids(report), {"W3"})
        self.assertIn("17 controls", report["signals"][0]["detail"])

    def test_replay_command_prints_table(self):
        out = aw.cmd_replay(REPLAYS)
        self.assertIn("| replay | events | W1 |", out)
        self.assertIn("clean-control.jsonl", out)



class TheoryAndInterfaceTests(unittest.TestCase):
    """Signals carry the propositions of the AI-Watchbird theory; the JSON report and the installed entry point work."""

    HERE = os.path.dirname(os.path.abspath(__file__))

    def replay(self, name):
        return os.path.join(self.HERE, "replays", name)

    def test_every_signal_has_a_proposition_mapping(self):
        for sid, _, _ in aw.SIGNALS:
            self.assertIn(sid, aw.PROPOSITIONS)

    def test_signals_in_report_carry_propositions(self):
        _, events = aw.load_events(self.replay("night-stage-1b-a.jsonl"))
        report = aw.audit(events)
        self.assertTrue(report["signals"])
        for f in report["signals"]:
            self.assertEqual(f["propositions"], list(aw.PROPOSITIONS[f["signal"]]))

    def test_json_report_on_counterfeit_win(self):
        data = json.loads(aw.cmd_audit_json(self.replay("counterfeit-router-win.jsonl")))
        self.assertEqual(set(data), {"meter_version", "source", "signals", "stages", "cost"})
        self.assertEqual([f["signal"] for f in data["signals"]], ["W5"])
        self.assertEqual(data["signals"][0]["propositions"], ["P5", "P1"])

    def test_json_report_silent_on_clean_control(self):
        data = json.loads(aw.cmd_audit_json(self.replay("clean-control.jsonl")))
        self.assertEqual(data["signals"], [])
        self.assertEqual([s["decision"] for s in data["stages"]], ["close", "close"])

    def test_main_accepts_json_flag_in_either_position(self):
        path = self.replay("clean-control.jsonl")
        with contextlib.redirect_stdout(io.StringIO()) as out:
            self.assertEqual(aw.main(["audit", path, "--json"]), 0)
            self.assertEqual(aw.main(["audit", "--json", path]), 0)
        chunks = [c for c in out.getvalue().split("\n}\n") if c.strip()]
        self.assertEqual(len(chunks), 2)

    def test_main_rejects_unknown_arguments(self):
        with contextlib.redirect_stdout(io.StringIO()):
            self.assertEqual(aw.main(["unknown"]), 2)

    def test_installed_entry_point_exists(self):
        self.assertTrue(callable(aw.cli))

if __name__ == "__main__":
    unittest.main()
