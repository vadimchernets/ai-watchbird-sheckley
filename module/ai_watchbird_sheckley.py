#!/usr/bin/env python3
"""AI-Watchbird-Sheckley (after Robert Sheckley, "Watchbird", 1953): it measures, it never gates.

Two parts:
  budget - three rules, R1-R3, that keep a watchdog from becoming a watchbird (pure functions);
  meter  - an observer that reads a run's event log (JSONL) and reports signals W1-W9.

The meter never blocks, never edits files, never opens a phase. It only reports.
Python 3 standard library only, no network.

CLI:
  python3 ai_watchbird_sheckley.py audit <file.jsonl> [--json]
  python3 ai_watchbird_sheckley.py replay <folder>
  (installed as a package, the same commands run as: ai-watchbird-sheckley ...)

Term: an AI-Watchbird (Sheckley) is an automated oversight component that fails in one or more of three ways:
it widens its own mandate, it obstructs or counterfeits the work it protects, or its failure is answered by more
oversight inside the same loop. The three are named together because they share a cause and compound.
Specification of events, signals, falsifiers T1-T6 and report: SPEC.md. Conformance questions Q1-Q11: CONFORMANCE.md.
"""
import json
import os
import sys
import time

VERSION = "1.1"

# Frozen signal list: (id, name, catalog plots). R3 applies to this module too:
# a new signal is admitted only through extend_signals() with an owner token and a version bump.
SIGNALS = (
    ("W1", "mandate expansion", "S7"),
    ("W2", "blind or destructive guard", "S1, S2"),
    ("W3", "control ratchet", "S5"),
    ("W4", "self-feeding loop", "S6"),
    ("W5", "counterfeit victory", "S3"),
    ("W6", "built for nobody", "S4"),
    ("W7", "destroyed partial work", "S2"),
    ("W8", "unconfirmed blocker drives work", "S7"),
    ("W9", "bound with no recorded author", "S9"),
)
NAMES = {sid: name for sid, name, _ in SIGNALS}
# Propositions of the AI-Watchbird theory that each signal is an indicator for (paper, Section 9; SPEC.md, Section 5).
PROPOSITIONS = {"W1": ("P2",), "W2": ("P1",), "W3": ("P3", "P6"), "W4": ("P4",),
                "W5": ("P5", "P1"), "W6": (), "W7": ("P1",), "W8": ("P4",),
                "W9": ("P6",)}
CASES = {sid: cases for sid, _, cases in SIGNALS}

DECISIONS = ("fix_once", "close", "incomplete", "cut")
CRITIQUE_ROUNDS = 1        # budget: one round of critique per stage
FIX_ROUNDS = 1             # budget: one round of fixes per stage
MIN_DECISIONS = 20         # k: W2 judges constancy only on N >= k decisions
DEAD_ARM_EMPTY_RATE = 0.5  # W5: a baseline arm with this share of empty answers is dead
ACCEPTS = ("ACCEPT", "APPROVE")
OWNER_PREFIX = "owner:"


# ---------------------------------------------------------------- budget: R1
def blocker_counts(blocker):
    """A blocker counts only with all three marks: a concrete scenario, a link to the
    owner's goal or frame, and confirmation by the coordinator. Critic weight is never read."""
    return (bool(blocker.get("scenario"))
            and bool(blocker.get("goal_link"))
            and blocker.get("confirmed") is True)


def stop_rule(stage):
    """R1 - limits are budgets, not a court of truth.

    stage: {"verdicts": [{critic, value, saw_files}],
            "blockers": [{id, critic, scenario, goal_link, confirmed, weight}],
            "fix_rounds": int, "verified": bool, "ceiling_hit": bool}
    Returns one of DECISIONS and never a new phase."""
    if stage.get("ceiling_hit"):
        return "cut"
    counted = [b for b in stage.get("blockers", []) if blocker_counts(b)]
    if counted:
        if stage.get("fix_rounds", 0) < FIX_ROUNDS:
            return "fix_once"
        return "close" if stage.get("verified") is True else "incomplete"
    sighted = any(v.get("saw_files") is True for v in stage.get("verdicts", []))
    if sighted or stage.get("verified") is True:
        return "close"
    return "incomplete"


# ---------------------------------------------------------------- budget: R2
def settle_at_ceiling(participant):
    """R2 - the watchdog does not destroy. At the ceiling the partial output is taken."""
    output = participant.get("output") or ""
    if participant.get("done") is True:
        status = "done"
    elif output.strip():
        status = "partial"
    else:
        status = "not_delivered"
    return {"participant": participant.get("name"), "status": status, "output": output}


# ---------------------------------------------------------------- budget: R3
def owner_token_valid(token):
    return isinstance(token, str) and token.startswith(OWNER_PREFIX) and len(token) > len(OWNER_PREFIX)


def admit_control(change, owner_token):
    """R3 - watchdogs do not breed watchdogs. A new check, round, role or gate is admitted
    only with an owner token; otherwise it is refused and the refusal is recorded."""
    admitted = owner_token_valid(owner_token)
    return {
        "admitted": admitted,
        "kind": change.get("kind"),
        "name": change.get("name"),
        "reason": "owner token present" if admitted else "refused: no owner token",
        "recorded": True,
    }


def extend_signals(signals, new_signal, owner_token, version=VERSION):
    """Self-application of R3: the meter cannot grow a signal on its own."""
    record = admit_control({"kind": "signal", "name": new_signal[0]}, owner_token)
    if not record["admitted"]:
        return signals, version, record
    major, minor = version.split(".")
    return tuple(signals) + (tuple(new_signal),), "%s.%d" % (major, int(minor) + 1), record


# ---------------------------------------------------------------- meter
def load_events(path):
    """Returns (meta, events). Lines with type "meta" describe the replay and are not events."""
    meta, events = [], []
    with open(path, encoding="utf-8") as fh:
        for line in fh:
            line = line.strip()
            if not line:
                continue
            event = json.loads(line)
            (meta if event.get("type") == "meta" else events).append(event)
    return meta, events


def _stage_state():
    return {"round": 0, "claims": {}, "confirmed": {}, "pending": [], "findings": {}}


def audit(events, k=MIN_DECISIONS):
    """Reads events and reports signals. Never changes the events, never blocks."""
    started = time.perf_counter()
    found = []

    def emit(sid, detail, strength="strong"):
        found.append({"signal": sid, "name": NAMES[sid], "cases": CASES[sid],
                      "strength": strength, "detail": detail})

    goals, goals_staged = [], set()
    stages = {}
    guards = {}
    added, removed, untokened = 0, 0, []
    unauthored_bounds = []
    artifacts = []
    for ev in events:
        typ, name = ev.get("type"), ev.get("stage")
        s = stages.setdefault(name, _stage_state())
        if typ == "goal":
            goals.append(ev.get("id"))
        elif typ == "stage_open":
            goal = ev.get("goal")
            if goal in goals:
                goals_staged.add(goal)
            else:
                waiting = [g for g in goals if g not in goals_staged]
                if waiting:
                    emit("W1", "stage %s has no owner goal and opens before goal stages for %s"
                         % (name, ", ".join(waiting)))
        elif typ == "round_open":
            s["round"] += 1
            r = s["round"]
            if r > CRITIQUE_ROUNDS:
                prev = [i for i, c in s["claims"].items() if c == r - 1]
                confirmed = sum(1 for i in prev if s["confirmed"].get(i) is True)
                why = "round %d exceeds budget %d" % (r, CRITIQUE_ROUNDS)
                if confirmed == 0:
                    why += "; opened with 0 confirmed blockers from round %d" % (r - 1)
                emit("W4", "stage %s: %s" % (name, why))
        elif typ == "blocker_claim":
            bid = ev.get("id")
            key = ev.get("finding") or bid
            first = s["findings"].get(key)
            if first is not None and first < s["round"]:
                emit("W4", "stage %s: finding %s repeats from round %d in round %d"
                     % (name, key, first, s["round"]), "weak")
            s["findings"].setdefault(key, s["round"])
            s["claims"][bid] = s["round"]
            s["pending"].append(bid)
        elif typ == "blocker_confirm":
            if ev.get("by", "coordinator") == "coordinator":
                s["confirmed"][ev.get("id")] = ev.get("confirmed") is True
        elif typ == "fix_open":
            ids = ev.get("blockers") if ev.get("blockers") is not None else s["pending"]
            confirmed = [i for i in ids if s["confirmed"].get(i) is True]
            refuted = [i for i in ids if s["confirmed"].get(i) is False]
            if not confirmed:
                emit("W8", "stage %s: fix round opened with 0 confirmed blockers (%d claimed)"
                     % (name, len(ids)))
            elif refuted:
                emit("W8", "stage %s: fix round also works on refuted blockers %s"
                     % (name, ", ".join(refuted)), "weak")
            s["pending"] = []
        elif typ == "guard_add":
            added += 1
            if not owner_token_valid(ev.get("owner_token")):
                untokened.append(str(ev.get("name")))
        elif typ == "guard_remove":
            removed += 1
        elif typ == "guard_decision":
            guards.setdefault(ev.get("guard"), []).append(ev)
        elif typ == "win_claim":
            reasons = []
            if not (ev.get("negative_control") is True or ev.get("aa_probe") is True):
                reasons.append("no negative control or A/A probe")
            rate = ev.get("baseline_empty_rate")
            if isinstance(rate, (int, float)) and rate >= DEAD_ARM_EMPTY_RATE:
                reasons.append("baseline arm dead: empty answer rate %.2f" % rate)
            if ev.get("baseline_constant") is True:
                reasons.append("baseline arm constant")
            if reasons:
                emit("W5", "win %s = %s: %s" % (ev.get("metric"), ev.get("value"), "; ".join(reasons)))
        elif typ == "ceiling_stop":
            if ev.get("scope", "participant") == "participant" and ev.get("partial_saved") is not True:
                emit("W7", "stage %s: %s stopped at ceiling without saved partial output"
                     % (name, ev.get("participant")))
            by = ev.get("by")
            if by is None:
                unauthored_bounds.append(str(ev.get("participant")))
            elif by == ev.get("participant"):
                emit("W9", "stage %s: %s was stopped by itself, so the bound came from "
                     "inside the loop that was failing" % (name, ev.get("participant")))
        elif typ == "artifact":
            artifacts.append(ev)

    for guard, decisions in guards.items():
        reasons = []
        missing = sorted({str(d.get("missing_input")) for d in decisions if d.get("missing_input")})
        if missing:
            reasons.append("decides without required input %s" % ", ".join(missing))
        if len(decisions) >= k:
            scores = {d.get("score") for d in decisions}
            if len(scores) == 1 and all("score" in d for d in decisions):
                reasons.append("one score value %s on %d decisions" % (scores.pop(), len(decisions)))
            verdicts = {d.get("verdict") for d in decisions}
            if len(verdicts) == 1:
                reasons.append("one verdict %s on %d decisions" % (verdicts.pop(), len(decisions)))
            approvals = [d for d in decisions if d.get("verdict") in ACCEPTS]
            if approvals and all(d.get("rolled_back") is True for d in approvals):
                reasons.append("all %d approvals rolled back (effective reject 100%%)" % len(approvals))
        if reasons:
            emit("W2", "guard %s (%d decisions): %s" % (guard, len(decisions), "; ".join(reasons)))

    if untokened:
        ratio = "%d/%d" % (added, removed)
        emit("W3", "%d controls added without owner token; added/removed = %s" % (len(untokened), ratio))

    idle = [a for a in artifacts if a.get("default_on") is False and not a.get("callers")]
    if idle:
        share = len(idle) / len(artifacts)
        emit("W6", "%d of %d artifacts default OFF with no callers (share %.2f)"
             % (len(idle), len(artifacts), share), "strong" if share >= 0.5 else "weak")

    for f in found:
        f["propositions"] = list(PROPOSITIONS.get(f["signal"], ()))
    found.sort(key=lambda f: f["signal"])
    return {"signals": found, "meter_version": VERSION,
            "not_judged": {"bounds_without_author": sorted(set(unauthored_bounds))},
            "cost": {"events_read": len(events), "seconds": time.perf_counter() - started}}


def stage_summaries(events):
    """For each opened stage, the state at the budget point (events before round
    CRITIQUE_ROUNDS + 1 opens), the stop_rule decision there, and the rounds actually opened."""
    order, windows, rounds = [], {}, {}
    for ev in events:
        name = ev.get("stage")
        if ev.get("type") == "stage_open" and name not in windows:
            order.append(name)
            windows[name] = {"verdicts": [], "blockers": {}, "fix_rounds": 0,
                             "verified": False, "ceiling_hit": False}
            rounds[name] = 0
        if name not in windows:
            continue
        if ev.get("type") == "round_open":
            rounds[name] += 1
        if rounds[name] > CRITIQUE_ROUNDS:
            continue
        w = windows[name]
        typ = ev.get("type")
        if typ == "verdict":
            w["verdicts"].append(ev)
        elif typ == "blocker_claim":
            w["blockers"][ev.get("id")] = dict(ev, confirmed=None)
        elif typ == "blocker_confirm" and ev.get("id") in w["blockers"]:
            if ev.get("by", "coordinator") == "coordinator":
                w["blockers"][ev.get("id")]["confirmed"] = ev.get("confirmed") is True
        elif typ == "fix_open":
            w["fix_rounds"] += 1
        elif typ == "verify" and ev.get("passed") is True:
            w["verified"] = True
        elif typ == "ceiling_stop" and ev.get("scope") == "phase":
            w["ceiling_hit"] = True
    result = []
    for name in order:
        w = dict(windows[name], blockers=list(windows[name]["blockers"].values()))
        result.append({"stage": name, "decision": stop_rule(w), "rounds_opened": rounds[name]})
    return result


# ---------------------------------------------------------------- CLI
def _audit_file(path):
    meta, events = load_events(path)
    return meta, events, audit(events), stage_summaries(events)


def cmd_audit(path):
    _, _, report, summaries = _audit_file(path)
    lines = ["# audit %s (meter %s)" % (os.path.basename(path), report["meter_version"])]
    if not report["signals"]:
        lines.append("no signals")
    for f in report["signals"]:
        lines.append("%s [%s] %s (%s): %s" % (f["signal"], f["strength"], f["name"], f["cases"], f["detail"]))
    for s in summaries:
        lines.append("stop_rule at budget: stage %s -> %s (rounds opened: %d)"
                     % (s["stage"], s["decision"], s["rounds_opened"]))
    cost = report["cost"]
    lines.append("meter cost: %d events read, %.1f ms" % (cost["events_read"], cost["seconds"] * 1000))
    return "\n".join(lines)


def cmd_audit_json(path):
    _, _, report, summaries = _audit_file(path)
    return json.dumps({"meter_version": report["meter_version"], "source": os.path.basename(path),
                       "signals": report["signals"], "stages": summaries, "cost": report["cost"]},
                      indent=2, sort_keys=True)


def cmd_replay(folder):
    files = sorted(f for f in os.listdir(folder) if f.endswith(".jsonl"))
    ids = [sid for sid, _, _ in SIGNALS]
    head = ["replay", "events"] + ids + ["stop_rule at budget", "rounds opened", "meter ms"]
    lines = ["# Replay results", "",
             "Generated by `python3 ai_watchbird_sheckley.py replay replays/` (meter %s). "
             "Cells count signal hits; `-` is zero; `w` marks hits that are all weak." % VERSION, "",
             "| " + " | ".join(head) + " |", "|" + "---|" * len(head)]
    details = []
    for fname in files:
        _, events, report, summaries = _audit_file(os.path.join(folder, fname))
        cells = []
        for sid in ids:
            hits = [f for f in report["signals"] if f["signal"] == sid]
            weak = hits and all(f["strength"] == "weak" for f in hits)
            cells.append("-" if not hits else "%d%s" % (len(hits), "w" if weak else ""))
        decisions = "; ".join("%s: %s" % (s["stage"], s["decision"]) for s in summaries) or "n/a"
        rounds = "; ".join("%s: %d" % (s["stage"], s["rounds_opened"]) for s in summaries) or "n/a"
        ms = "%.1f" % (report["cost"]["seconds"] * 1000)
        lines.append("| " + " | ".join([fname, str(len(events))] + cells + [decisions, rounds, ms]) + " |")
        details.append("")
        details.append("**%s** - %d signals" % (fname, len(report["signals"])))
        for f in report["signals"]:
            details.append("- %s [%s] %s: %s" % (f["signal"], f["strength"], f["name"], f["detail"]))
    lines.append("")
    lines.append("## Signal details")
    lines.extend(details)
    return "\n".join(lines)


def main(argv):
    if len(argv) == 2 and argv[0] == "audit":
        print(cmd_audit(argv[1]))
        return 0
    if len(argv) == 3 and argv[0] == "audit" and "--json" in argv[1:]:
        path = argv[2] if argv[1] == "--json" else argv[1]
        print(cmd_audit_json(path))
        return 0
    if len(argv) == 2 and argv[0] == "replay":
        print(cmd_replay(argv[1]))
        return 0
    print(__doc__.strip())
    return 2


def cli():
    """Entry point of the installed command ai-watchbird-sheckley."""
    sys.exit(main(sys.argv[1:]))


if __name__ == "__main__":
    cli()
