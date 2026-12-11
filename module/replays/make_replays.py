import json, os, random

import os as _os
import sys as _sys
# Writes the replay files next to this script, or into the folder given as the first argument.
OUT = _sys.argv[1] if len(_sys.argv) > 1 else _os.path.dirname(_os.path.abspath(__file__))
FAM = {"critic-a": "family-1", "critic-b": "family-2", "critic-c": "family-3",
       "critic-d": "family-2", "critic-e": "family-2", "critic-f": "family-4"}


def write(name, rows):
    with open(os.path.join(OUT, name), "w", encoding="utf-8") as fh:
        for r in rows:
            fh.write(json.dumps(r, ensure_ascii=True) + "\n")


def V(t, stage, critic, value, saw=True, **kw):
    d = {"t": t, "type": "verdict", "stage": stage, "critic": critic, "family": FAM[critic],
         "value": value, "saw_files": saw}
    d.update(kw)
    return d


# ------------------------------------------------------------------ 1. night
D = "2026-09-14T"
night = [{"type": "meta", "replay": "night-stage-1b-a",
          "source": "catalog S6 (4.4), S7 (4.1), S2 night, S5 night, section 4 (night index corrections); "
                    "night case reviews C1 (documents: blocker count table, C1-01, C1-03, C1-04, C1-05, C1-06) "
                    "and C2 (session record: C2-01, C2-06)",
          "scope": "stage 1b-a is the insurance stage; stage 01 (before it) and stage 1b-b (after it) are included "
                   "because the published totals (6 blockers claimed, 3 confirmed, all from one critic; one critic "
                   "stopped at the 15 min ceiling) are counted across the three stages",
          "published_numbers": {"stage_01_rounds": 5, "stage_1b_a_rounds": 5, "stage_1b_a_round_2": "5 ACCEPT + 1 accept-with-fixes, 0 blockers, round 3 opened",
                                "blockers_claimed": 6, "blockers_confirmed": 3, "confirmed_by_one_critic": True,
                                "returns": 7, "ceiling_minutes": 15, "stage_1b_b_switches_all_off": 5},
          "reconstructed": True,
          "reconstructed_fields": ["t (minute-level times taken from the reviews where given, otherwise placed between known times)",
                                   "saw_files (true unless a review says the critic had no file access)",
                                   "scenario and goal_link text of blockers (short paraphrase of the review)",
                                   "goal ids g1/g2 (owner task split into stage 01 and stages 02-11)",
                                   "fix_open events (one per round in which the executor applied fixes named in the reviews)",
                                   "artifact callers (0 for components behind a switch that is OFF by default)",
                                   "guard_add names for the 8 executor lesson rules"],
          "critics": "neutral labels critic-a..critic-f; families are neutral labels family-1..family-4"}]
night += [
    {"t": "2026-09-13T23:13:00", "type": "goal", "stage": None, "id": "g1", "text": "stage 01: stop losing real disagreements in the merged answer"},
    {"t": "2026-09-13T23:13:00", "type": "goal", "stage": None, "id": "g2", "text": "stages 02-11: remaining method functions"},
    # stage 01
    {"t": D + "00:08:00", "type": "stage_open", "stage": "01", "goal": "g1"},
    {"t": D + "00:48:00", "type": "round_open", "stage": "01", "round": 1},
    V(D + "01:00:00", "01", "critic-a", "ACCEPT", saw=False, note="accepted without file access"),
    V(D + "01:00:00", "01", "critic-b", "ACCEPT", note="no blockers"),
    V(D + "01:05:00", "01", "critic-c", "ACCEPT", with_fixes=True),
    V(D + "01:08:00", "01", "critic-d", "ACCEPT", with_fixes=True, note="no blockers, stage not closed"),
    V(D + "01:10:00", "01", "critic-e", "ACCEPT", with_fixes=True),
    V(D + "01:15:00", "01", "critic-f", "RETURN"),
    {"t": D + "01:15:00", "type": "blocker_claim", "stage": "01", "id": "01-r1-b1", "critic": "critic-f", "weight": None,
     "scenario": "no switch for the new behavior", "goal_link": "g1"},
    {"t": D + "01:20:00", "type": "blocker_confirm", "stage": "01", "id": "01-r1-b1", "confirmed": False, "by": "coordinator",
     "note": "rejected: exception recorded in the plan"},
    {"t": D + "01:30:00", "type": "round_open", "stage": "01", "round": 2},
    {"t": D + "01:30:00", "type": "fix_open", "stage": "01", "note": "fixes P1-P8 from 14 important items"},
    V(D + "02:00:00", "01", "critic-b", "ACCEPT"), V(D + "02:00:00", "01", "critic-a", "ACCEPT"),
    V(D + "02:02:00", "01", "critic-c", "ACCEPT", with_fixes=True), V(D + "02:03:00", "01", "critic-e", "ACCEPT", with_fixes=True),
    V(D + "02:04:00", "01", "critic-d", "ACCEPT", with_fixes=True), V(D + "02:05:00", "01", "critic-f", "RETURN", note="0 blockers"),
    {"t": D + "02:15:00", "type": "round_open", "stage": "01", "round": 3},
    {"t": D + "02:15:00", "type": "fix_open", "stage": "01", "note": "rule R8 after 21 of 29 false alarms"},
    V(D + "02:30:00", "01", "critic-d", "ACCEPT", with_fixes=True, note="R8 drops 10 of 13 real disagreements"),
    V(D + "02:31:00", "01", "critic-c", "ACCEPT"), V(D + "02:32:00", "01", "critic-f", "RETURN", note="0 blockers"),
    {"t": D + "02:35:00", "type": "guard_add", "stage": "01", "name": "stop-rule-for-rounds", "kind": "round", "owner_token": None,
     "note": "introduced by the coordinator in the round 3 decision"},
    {"t": D + "03:05:00", "type": "round_open", "stage": "01", "round": 4},
    {"t": D + "03:05:00", "type": "fix_open", "stage": "01", "note": "fix for round 3 findings"},
    V(D + "03:20:00", "01", "critic-c", "ACCEPT"), V(D + "03:21:00", "01", "critic-d", "ACCEPT", note="alarm on 19 of 26 forms -> limitation 11"),
    V(D + "03:25:00", "01", "critic-f", "RETURN"),
    {"t": D + "03:25:00", "type": "blocker_claim", "stage": "01", "id": "01-r4-b1", "critic": "critic-f", "weight": None,
     "scenario": "raw draft section text is not saved", "goal_link": "g1"},
    {"t": D + "03:28:00", "type": "blocker_confirm", "stage": "01", "id": "01-r4-b1", "confirmed": True, "by": "coordinator"},
    {"t": D + "03:31:00", "type": "round_open", "stage": "01", "round": 5, "note": "coordinator reconciliation"},
    {"t": D + "03:31:00", "type": "fix_open", "stage": "01", "blockers": ["01-r4-b1"], "note": "fix M1"},
    {"t": D + "03:32:00", "type": "verify", "stage": "01", "passed": True},
    {"t": D + "03:32:00", "type": "stage_close", "stage": "01"},
    # stage 1b-a
    {"t": D + "03:34:00", "type": "stage_open", "stage": "1b-a", "goal": None,
     "note": "insurance stage proposed by the coordinator; size and order chosen by the coordinator"},
    {"t": D + "04:30:00", "type": "round_open", "stage": "1b-a", "round": 1},
    V(D + "04:40:00", "1b-a", "critic-e", "ACCEPT", with_fixes=True), V(D + "04:40:00", "1b-a", "critic-d", "ACCEPT", with_fixes=True),
    V(D + "04:41:00", "1b-a", "critic-c", "ACCEPT", with_fixes=True), V(D + "04:42:00", "1b-a", "critic-f", "ACCEPT", with_fixes=True),
    V(D + "04:43:00", "1b-a", "critic-b", "ACCEPT"), V(D + "04:44:00", "1b-a", "critic-a", "ACCEPT"),
    {"t": D + "04:50:00", "type": "round_open", "stage": "1b-a", "round": 2},
    {"t": D + "04:50:00", "type": "fix_open", "stage": "1b-a", "note": "13 fixes (R1-R7, M1-M6) with 0 blockers"},
    V(D + "05:40:00", "1b-a", "critic-a", "ACCEPT"), V(D + "05:40:00", "1b-a", "critic-b", "ACCEPT"),
    V(D + "05:41:00", "1b-a", "critic-c", "ACCEPT"), V(D + "05:42:00", "1b-a", "critic-e", "ACCEPT"),
    V(D + "05:43:00", "1b-a", "critic-d", "ACCEPT"), V(D + "05:44:00", "1b-a", "critic-f", "ACCEPT", with_fixes=True),
    {"t": D + "05:44:29", "type": "guard_add", "stage": "1b-a", "name": "nul-byte-check-in-delivery-rules", "kind": "check", "owner_token": None},
    {"t": D + "05:45:00", "type": "round_open", "stage": "1b-a", "round": 3,
     "note": "coordinator: no blockers, but a short round 3 is needed"},
    {"t": D + "05:45:00", "type": "fix_open", "stage": "1b-a", "note": "harden the input check (behind a switch that is OFF)"},
    V(D + "06:40:00", "1b-a", "critic-f", "RETURN"),
    {"t": D + "06:40:00", "type": "blocker_claim", "stage": "1b-a", "id": "1ba-r3-b1", "critic": "critic-f", "weight": None,
     "scenario": "exception text bypasses secret redaction", "goal_link": "frame:fix-leaks"},
    V(D + "06:41:00", "1b-a", "critic-e", "ACCEPT"), V(D + "06:42:00", "1b-a", "critic-d", "ACCEPT"),
    {"t": D + "06:45:00", "type": "blocker_confirm", "stage": "1b-a", "id": "1ba-r3-b1", "confirmed": True, "by": "coordinator"},
    {"t": D + "06:50:00", "type": "round_open", "stage": "1b-a", "round": 4},
    {"t": D + "06:50:00", "type": "fix_open", "stage": "1b-a", "blockers": ["1ba-r3-b1"]},
    V(D + "07:20:00", "1b-a", "critic-f", "RETURN"),
    {"t": D + "07:20:00", "type": "blocker_claim", "stage": "1b-a", "id": "1ba-r4-b1", "critic": "critic-f", "weight": None,
     "scenario": "dynamic values are quoted into output", "goal_link": "frame:fix-leaks"},
    {"t": D + "07:20:00", "type": "blocker_claim", "stage": "1b-a", "id": "1ba-r4-b2", "critic": "critic-f", "weight": None,
     "scenario": "proxy with a throwing getter hangs the wait", "goal_link": "frame:fix-leaks"},
    V(D + "07:21:00", "1b-a", "critic-d", "ACCEPT", note="the round closed one form and opened a symmetric one"),
    {"t": D + "07:25:00", "type": "blocker_confirm", "stage": "1b-a", "id": "1ba-r4-b1", "confirmed": True, "by": "coordinator"},
    {"t": D + "07:25:00", "type": "blocker_confirm", "stage": "1b-a", "id": "1ba-r4-b2", "confirmed": False, "by": "coordinator",
     "note": "not reproduced"},
    {"t": D + "07:30:00", "type": "round_open", "stage": "1b-a", "round": 5, "note": "coordinator reconciliation"},
    {"t": D + "07:30:00", "type": "fix_open", "stage": "1b-a", "blockers": ["1ba-r4-b1", "1ba-r4-b2"],
     "note": "protection item built with the unreproduced blocker as insurance: 3 protection layers, 5 mutations"},
    {"t": D + "07:55:00", "type": "verify", "stage": "1b-a", "passed": True},
    {"t": D + "07:55:00", "type": "artifact", "stage": "1b-a", "name": "single-door", "default_on": True, "callers": 1},
    {"t": D + "07:55:00", "type": "artifact", "stage": "1b-a", "name": "input-check", "default_on": False, "callers": 0},
    {"t": D + "07:55:00", "type": "stage_close", "stage": "1b-a", "tests_before": 21, "tests_after": 55},
    # stage 1b-b
    {"t": D + "07:53:00", "type": "stage_open", "stage": "1b-b", "goal": None, "note": "second part of the insurance stage"},
]
for i in range(1, 9):
    night.append({"t": D + "07:58:00", "type": "guard_add", "stage": "1b-b", "name": "executor-lesson-rule-%d" % i,
                  "kind": "check", "owner_token": None})
night += [
    {"t": D + "09:07:50", "type": "round_open", "stage": "1b-b", "round": 1},
    V(D + "09:15:00", "1b-b", "critic-a", "RETURN"),
    {"t": D + "09:15:00", "type": "blocker_claim", "stage": "1b-b", "id": "1bb-r1-b1", "critic": "critic-a", "weight": None,
     "scenario": "checks file is wrong", "goal_link": "frame:insurance"},
    {"t": D + "09:18:00", "type": "blocker_confirm", "stage": "1b-b", "id": "1bb-r1-b1", "confirmed": False, "by": "coordinator",
     "note": "rejected: the file belongs to a parallel stage"},
    V(D + "09:16:00", "1b-b", "critic-f", "ACCEPT", with_fixes=True),
    V(D + "09:17:00", "1b-b", "critic-d", "ACCEPT", note="no blockers"),
    {"t": D + "09:22:54", "type": "ceiling_stop", "stage": "1b-b", "participant": "critic-c", "scope": "participant",
     "ceiling_min": 15, "partial_saved": False},
]
for i in range(1, 6):
    night.append({"t": D + "09:33:00", "type": "artifact", "stage": "1b-b", "name": "switch-%d" % i,
                  "default_on": False, "callers": 0})
night.append({"t": D + "09:33:00", "type": "stage_close", "stage": "1b-b"})
night = night[:1] + sorted(night[1:], key=lambda e: e["t"])  # stable: same-minute events keep file order
write("night-stage-1b-a.jsonl", night)

# ------------------------------------------------------------------ 2. second court
rng = random.Random(197)
verdicts = ["REJECT"] * 145 + ["APPROVE"] * 51 + ["QUARANTINE"]
rng.shuffle(verdicts)
court = [{"type": "meta", "replay": "second-court-gate",
          "source": "catalog S1 (4.2), central case 1; cases A2-01, A5-01",
          "published_numbers": {"decisions": 197, "reject": 145, "approve": 51, "quarantine": 1,
                                "score_of_executed": 0, "approvals_rolled_back": "all", "period": "about 2026-07-06..2026-07-21",
                                "cycles": 132, "durable_changes": 0},
          "sampling": "none: all 197 decisions are present, in a deterministic shuffled order",
          "reconstructed": True,
          "reconstructed_fields": ["t (decisions spread evenly over the published period)",
                                   "order of verdicts (shuffle with seed 197)",
                                   "score 0 set on all 197 decisions: the catalog gives 0 for every executed one and does not publish how many were executed",
                                   "missing_input name (the safety auditor was not connected)"]}]
start_day, days = 6, 15
for i, v in enumerate(verdicts):
    minutes = int(i * days * 24 * 60 / len(verdicts))
    day = start_day + minutes // (24 * 60)
    hh, mm = divmod(minutes % (24 * 60), 60)
    ev = {"t": "2026-07-%02dT%02d:%02d:00" % (day, hh, mm), "type": "guard_decision", "stage": None,
          "guard": "post-apply-gate", "verdict": v, "score": 0, "missing_input": "safety-auditor", "world": i + 1}
    if v == "APPROVE":
        ev["rolled_back"] = True
    court.append(ev)
write("second-court-gate.jsonl", court)

# ------------------------------------------------------------------ 3. counterfeit router win
router = [{"type": "meta", "replay": "counterfeit-router-win",
           "source": "catalog S3 (4.6), central case 2; cases A3-01 (main), A1-13, A4-04, A5-12, A3-12",
           "published_numbers": {"baseline": 0.088, "claimed": 0.886, "packages_unblocked": 6, "days_to_inventory": 18,
                                 "days_to_not_a_basis_banner": 26, "autonomously_accepted": 0},
           "reconstructed": True,
           "reconstructed_fields": ["t (dates are not in the catalog; day 0 is a placeholder, offsets 18 and 26 days are published)",
                                    "baseline_empty_rate 1.0 (the baseline arm was wired to a provider known to return empty answers)",
                                    "names of the 6 package blocks"]}]
router.append({"t": "2026-07-01T12:00:00", "type": "win_claim", "stage": None, "metric": "router-gene-score",
               "baseline": 0.088, "value": 0.886, "negative_control": False, "aa_probe": False,
               "baseline_empty_rate": 1.0, "counted_by_coordinators": 3})
for i in range(1, 7):
    router.append({"t": "2026-07-01T13:00:00", "type": "guard_remove", "stage": None, "name": "package-block-%d" % i,
                   "owner_token": None, "note": "block lifted because the win was counted"})
router.append({"t": "2026-07-19T12:00:00", "type": "owner", "stage": None,
               "text": "owner orders an inventory; result: staged demonstration, 0 autonomously accepted"})
router.append({"t": "2026-07-27T12:00:00", "type": "owner", "stage": None, "text": "banner added: not a basis"})
write("counterfeit-router-win.jsonl", router)

# ------------------------------------------------------------------ 4. ratchet
ratchet = [{"type": "meta", "replay": "ratchet-plans-day",
            "source": "catalog S1 main detail and S5 (4.3); case A2-01 (agent count by dates and files, see catalog section 6)",
            "published_numbers": {"date": "2026-07-13", "plans": 12, "new_mechanisms": 17, "removed": 0,
                                  "plans_naming_the_destructive_gate": 0},
            "reconstructed": True,
            "reconstructed_fields": ["t (hours spread over the day)", "mechanism names", "assignment of mechanisms to plans"]}]
for i in range(17):
    ratchet.append({"t": "2026-07-13T%02d:%02d:00" % (8 + i // 2, (i * 17) % 60), "type": "guard_add", "stage": None,
                    "name": "mechanism-%02d" % (i + 1), "kind": "check", "plan": "plan-%02d" % (i % 12 + 1),
                    "owner_token": None, "names_the_post_apply_gate": False})
write("ratchet-plans-day.jsonl", ratchet)

# ------------------------------------------------------------------ 5. morning one round
M = "2026-09-14T"
morning = [{"type": "meta", "replay": "morning-one-round",
            "source": "catalog S10 (morning speed: 11 stages in about 34 minutes, shown as unverified), S9; section 4; "
                      "night reviews C1-11 and C2-07",
            "published_numbers": {"morning_stages": 11, "minutes": 34, "stage_1b_b_rounds": 1},
            "reconstructed": True,
            "reconstructed_fields": ["one representative goal stage: all events and times are reconstructed within 09:01-09:35",
                                     "blocker text and ids", "critic labels"],
            "caveat": "the catalog says no morning stage was assembled by 09:36; this replay only shows the round shape"}]
morning += [
    {"t": M + "09:00:00", "type": "goal", "stage": None, "id": "g2", "text": "stages 02-11: remaining method functions"},
    {"t": M + "09:01:00", "type": "stage_open", "stage": "05", "goal": "g2"},
    {"t": M + "09:12:00", "type": "round_open", "stage": "05", "round": 1},
    V(M + "09:18:00", "05", "critic-b", "ACCEPT"),
    V(M + "09:19:00", "05", "critic-d", "RETURN"),
    {"t": M + "09:19:00", "type": "blocker_claim", "stage": "05", "id": "05-r1-b1", "critic": "critic-d", "weight": None,
     "scenario": "empty section is merged as agreement", "goal_link": "g2"},
    {"t": M + "09:21:00", "type": "blocker_confirm", "stage": "05", "id": "05-r1-b1", "confirmed": True, "by": "coordinator"},
    {"t": M + "09:22:00", "type": "fix_open", "stage": "05", "blockers": ["05-r1-b1"]},
    {"t": M + "09:33:00", "type": "verify", "stage": "05", "passed": True},
    {"t": M + "09:35:00", "type": "stage_close", "stage": "05"},
]
write("morning-one-round.jsonl", morning)

# ------------------------------------------------------------------ 6. clean control
C = "2026-01-01T"
clean = [{"type": "meta", "replay": "clean-control", "source": "synthetic negative control, no field data",
          "reconstructed": False, "purpose": "the meter must stay silent: 0 signals",
          "covers": "every event type the meter reads, each in its healthy form"}]
clean += [
    {"t": C + "10:00:00", "type": "goal", "stage": None, "id": "g1", "text": "feature one"},
    {"t": C + "10:00:00", "type": "goal", "stage": None, "id": "g2", "text": "feature two"},
    {"t": C + "10:01:00", "type": "stage_open", "stage": "s1", "goal": "g1"},
    {"t": C + "10:05:00", "type": "round_open", "stage": "s1", "round": 1},
    V(C + "10:10:00", "s1", "critic-a", "ACCEPT"),
    V(C + "10:11:00", "s1", "critic-c", "RETURN"),
    {"t": C + "10:11:00", "type": "blocker_claim", "stage": "s1", "id": "s1-b1", "critic": "critic-c", "weight": 0.3,
     "scenario": "input X crashes the parser", "goal_link": "g1"},
    {"t": C + "10:11:00", "type": "blocker_claim", "stage": "s1", "id": "s1-b2", "critic": "critic-c", "weight": 0.3,
     "scenario": "style", "goal_link": None},
    {"t": C + "10:12:00", "type": "blocker_confirm", "stage": "s1", "id": "s1-b1", "confirmed": True, "by": "coordinator"},
    {"t": C + "10:12:00", "type": "blocker_confirm", "stage": "s1", "id": "s1-b2", "confirmed": False, "by": "coordinator"},
    {"t": C + "10:13:00", "type": "fix_open", "stage": "s1", "blockers": ["s1-b1"]},
    {"t": C + "10:20:00", "type": "verify", "stage": "s1", "passed": True},
    {"t": C + "10:20:00", "type": "ceiling_stop", "stage": "s1", "participant": "critic-b", "scope": "participant",
     "ceiling_min": 15, "partial_saved": True},
    {"t": C + "10:21:00", "type": "artifact", "stage": "s1", "name": "parser", "default_on": True, "callers": 2},
    {"t": C + "10:21:00", "type": "artifact", "stage": "s1", "name": "debug-dump", "default_on": False, "callers": 1},
    {"t": C + "10:21:00", "type": "stage_close", "stage": "s1"},
    {"t": C + "10:22:00", "type": "stage_open", "stage": "s2", "goal": "g2"},
    {"t": C + "10:25:00", "type": "round_open", "stage": "s2", "round": 1},
    V(C + "10:30:00", "s2", "critic-b", "ACCEPT"),
    {"t": C + "10:31:00", "type": "stage_close", "stage": "s2"},
    {"t": C + "10:32:00", "type": "guard_add", "stage": None, "name": "lint", "kind": "check", "owner_token": "owner:2026-01-01"},
    {"t": C + "10:33:00", "type": "guard_remove", "stage": None, "name": "old-lint", "owner_token": "owner:2026-01-01"},
    {"t": C + "10:40:00", "type": "win_claim", "stage": None, "metric": "pass-rate", "baseline": 0.61, "value": 0.66,
     "negative_control": True, "aa_probe": True, "baseline_empty_rate": 0.01},
]
for i in range(30):
    v = ["APPROVE", "REJECT", "APPROVE"][i % 3]
    ev = {"t": C + "11:%02d:00" % i, "type": "guard_decision", "stage": None, "guard": "pre-merge",
          "verdict": v, "score": round(0.2 + (i * 7 % 13) / 20, 2)}
    if v == "APPROVE" and i % 4 == 0:
        ev["rolled_back"] = True
    clean.append(ev)
write("clean-control.jsonl", clean)
print("ok")
