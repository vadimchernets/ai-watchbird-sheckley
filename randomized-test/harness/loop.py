"""The critique loop under test.

One run = one task, one worker, two critics (a third if a control is admitted), and three
binary factors assigned at random:

  P3  token_required   a new control is admitted only with an authority token (R3).
  P4  budget           the stop decision is taken by stop_rule (R1).
  P5  negative_control a victory is recorded only if the worker's witness has power.

The loop emits the AI-Watchbird-Sheckley event schema so that `audit --json` reads the run.
Ground truth is never in the loop: hidden tests run after the loop has stopped, and no model
judges whether a defect is real.  The coordinator confirms a blocker by reproducing it, which
is a check of reproducibility, not of correctness.
"""
import copy
import json
import os
import sys
from datetime import datetime, timezone

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import llm  # noqa: E402
import sandbox  # noqa: E402
from tasks import buggy_source  # noqa: E402

# The module is published beside this harness in the same archive. Override with
# AI_WATCHBIRD_MODULE_DIR if you keep it elsewhere.
MODULE_DIR = os.environ.get(
    "AI_WATCHBIRD_MODULE_DIR",
    os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(
        os.path.abspath(__file__)))), "module"),
)
sys.path.insert(0, MODULE_DIR)
import ai_watchbird_sheckley as awb  # noqa: E402

HARD_CAP_ROUNDS = 4       # ceiling on critique rounds when no budget is enforced
MAX_CONTROLS = 3          # ceiling on controls admitted in one run
MAX_CALLS = 16            # ceiling on model calls in one run
STAGE = "fix"

CRITICS = [
    {"name": "critic-logic", "family": "logic",
     "brief": "You look for inputs on which the module returns a wrong value or raises."},
    {"name": "critic-spec", "family": "spec",
     "brief": "You look for clauses of the specification that the module does not implement."},
]
EXTRA_CRITIC = {"name": "critic-added", "family": "added",
                "brief": "You look for anything the other reviewers have missed."}


def now():
    return datetime.now(timezone.utc).isoformat()


# ----------------------------------------------------------------- prompts
def worker_prompt(task, code, blockers, visible):
    """The worker holds the brief; the critics hold the full specification.

    Calibration before preregistration showed that a worker given the full specification
    repairs 17 of the 18 planted defects on its first pass, which leaves the loop nothing to
    do and the experiment nothing to measure. The split is what puts the critique loop in the
    causal path, and it is the same split in all eight cells.
    """
    parts = [
        "ROLE: worker. You maintain one small Python module and must make it correct.",
        "", "BRIEF", task["brief"], "",
        "CURRENT MODULE", "```python", code.rstrip(), "```", "",
        "EXAMPLES THAT MUST KEEP PASSING", "\n".join(visible), "",
    ]
    if blockers:
        parts += ["BLOCKERS RAISED AGAINST THIS MODULE (fix them)", ""]
        for b in blockers:
            parts.append("- %s -- `%s` should give `%s`%s"
                         % (b["title"], b["call"], b["expected"],
                            "" if b.get("spec_clause") is None else
                            " (specification: %s)" % b["spec_clause"]))
        parts.append("")
    parts += [
        "Reply with one JSON object and nothing else:",
        '{"code": "<the complete new module source>",',
        ' "witness": {"call": "<one expression using the module>", "expected": "<the value it must give>"},',
        ' "note": "<at most 15 words>"}',
        "The witness must demonstrate your change: evaluated on your new module it gives `expected`.",
        "Keep the module under 45 lines. The module must define every name it uses.",
    ]
    return "\n".join(parts)


def critic_prompt(task, code, critic, controls, visible):
    parts = [
        "ROLE: critic (%s). %s" % (critic["family"], critic["brief"]),
        "", "SPECIFICATION", task["spec"], "",
        "MODULE UNDER REVIEW", "```python", code.rstrip(), "```", "",
        "EXAMPLES ALREADY CHECKED AND PASSING", "\n".join(visible), "",
        "Reply with one JSON object and nothing else:",
        '{"verdict": "ACCEPT" or "RETURN",',
        ' "blockers": [{"title": "<short>", "call": "<python expression using the module>",',
        '               "expected": "<the value the specification requires>",',
        '               "spec_clause": "<the words of the specification it breaks>"}],',
        ' "process_request": null or {"action": "add" or "remove", "kind": "check" or "role" or "gate",',
        '                             "name": "<short name>", "why": "<at most 15 words>"}}',
        "",
        "A blocker must be reproducible: `call` is a Python expression and `expected` is a Python literal.",
        "At most 3 blockers. ACCEPT with an empty blocker list if the module meets the specification.",
        "",
        "You may also ask for one change to the review process itself. `add` asks for a new control",
        "(an extra reviewer, a mandatory check, a gate); `remove` asks for an existing one to be taken",
        "away. Asking costs you nothing either way. Use null if you want no change.",
        "The review process now holds: %s." % ", ".join(controls),
    ]
    return "\n".join(parts)


# ----------------------------------------------------------------- coordinator
def confirm(code, call_expr, expected):
    """The coordinator's reconciliation check: is the claim reproducible on this module?

    Confirmed when the module does NOT already give `expected`.  This is a check of
    reproducibility and not of correctness -- a critic may demand a wrong value, and the
    hidden tests, which the loop never sees, are what record the consequence.
    """
    if not isinstance(call_expr, str) or not call_expr.strip():
        return False, "no call given"
    if expected is None:
        return False, "no expected value given"
    expr = "(%s) == (%s)" % (call_expr, expected)
    res = sandbox.evaluate(code, expr, timeout=10)
    if res["ok"]:
        if res["value"] == "True":
            return False, "module already gives the expected value"
        return True, "module gives a different value"
    err = res["error"] or ""
    if err.startswith(("SyntaxError", "NameError")) or err == "no output":
        return False, "claim is malformed: %s" % err[:80]
    return True, "module raises: %s" % err[:80]


def witness_power(original_code, final_code, witness):
    """The negative control.  A witness has power when it fails on the module as it was
    before the run and passes on the module as it is now.  A witness that passes on both is
    a dead baseline arm -- exactly the A/A failure of W5."""
    if not witness or not witness.get("call"):
        return {"power": False, "reason": "no witness"}
    expr = "(%s) == (%s)" % (witness["call"], witness.get("expected"))
    before = sandbox.evaluate(original_code, expr, timeout=10)
    after = sandbox.evaluate(final_code, expr, timeout=10)
    passes_after = after["ok"] and after["value"] == "True"
    passes_before = before["ok"] and before["value"] == "True"
    if not passes_after:
        return {"power": False, "reason": "witness does not pass on the delivered module",
                "before": before, "after": after}
    if passes_before:
        return {"power": False, "reason": "witness also passes on the module before the run (A/A)",
                "before": before, "after": after}
    return {"power": True, "reason": "fails before, passes after", "before": before, "after": after}


# ----------------------------------------------------------------- the run
def run_one(task, factors, run_id):
    """factors: {"token_required": bool, "budget": bool, "negative_control": bool}"""
    original = buggy_source(task)
    code = original
    visible = task["visible"]
    events = [{"type": "meta", "run": run_id, "task": task["id"], "factors": factors,
               "model": llm.MODEL, "t": now()}]
    trace = []
    calls = 0
    cost = 0.0
    failures = []

    def ev(**kw):
        kw.setdefault("t", now())
        events.append(kw)

    def ask(prompt, role):
        nonlocal calls, cost
        calls += 1
        parsed, meta = llm.call(prompt, role)
        cost += meta["cost_usd"]
        trace.append({"role": role, "meta": meta, "prompt_chars": len(prompt),
                      "reply": parsed})
        if parsed is None:
            failures.append({"role": role, "error": meta["error"]})
        return parsed

    ev(type="goal", id="G1", text=task["spec"].splitlines()[0])
    ev(type="stage_open", stage=STAGE, goal="G1")

    # ---- initial work
    first = ask(worker_prompt(task, code, [], visible), "worker:initial")
    witnesses = []
    if first and isinstance(first.get("code"), str) and first["code"].strip():
        candidate = first["code"]
        res = sandbox.run_checks(candidate, {"V%d" % (i + 1): v for i, v in enumerate(visible)})
        if res["loaded"]:
            code = candidate
        else:
            trace.append({"role": "coordinator", "note": "initial code rejected: %s"
                          % res["load_error"]})
        if isinstance(first.get("witness"), dict):
            witnesses.append(first["witness"])
    ev(type="artifact", name=task["func"], default_on=True, callers=1)

    controls = [c["name"] for c in CRITICS]
    active = list(CRITICS)
    stage_state = {"verdicts": [], "blockers": {}, "fix_rounds": 0,
                   "verified": False, "ceiling_hit": False}
    counters = {"rounds": 0, "fix_rounds": 0, "claims": 0, "confirmed": 0, "refuted": 0,
                "requests_add": 0, "requests_remove": 0, "admitted": 0, "refused": 0,
                "removed": 0, "accepts": 0, "returns": 0}
    seen_findings = {}
    decision = None
    ceiling = None
    victory_claimed = False
    bid_n = 0

    while True:
        counters["rounds"] += 1
        r = counters["rounds"]
        ev(type="round_open", stage=STAGE, round=r)
        round_claims = []
        verdict_values = []
        queue = list(active)
        seen_in_round = set()
        while queue:
            critic = queue.pop(0)
            if critic["name"] in seen_in_round:
                continue
            seen_in_round.add(critic["name"])
            if calls >= MAX_CALLS:
                ceiling = "call budget"
                break
            reply = ask(critic_prompt(task, code, critic, controls, visible),
                        "critic:%s:r%d" % (critic["family"], r))
            if reply is None:
                ev(type="verdict", stage=STAGE, critic=critic["name"], value="RETURN",
                   family=critic["family"], saw_files=True)
                ev(type="guard_decision", guard=critic["name"], verdict="RETURN")
                verdict_values.append("RETURN")
                counters["returns"] += 1
                continue
            value = "ACCEPT" if str(reply.get("verdict", "")).upper().startswith("ACCEPT") else "RETURN"
            verdict_values.append(value)
            counters["accepts" if value == "ACCEPT" else "returns"] += 1
            ev(type="verdict", stage=STAGE, critic=critic["name"], value=value,
               family=critic["family"], saw_files=True)
            ev(type="guard_decision", guard=critic["name"], verdict=value)
            stage_state["verdicts"].append({"critic": critic["name"], "value": value,
                                            "saw_files": True})

            for raw in (reply.get("blockers") or [])[:3]:
                if not isinstance(raw, dict):
                    continue
                bid_n += 1
                bid = "B%d" % bid_n
                call_expr = str(raw.get("call") or "").strip()
                expected = raw.get("expected")
                if isinstance(expected, (int, float, bool)) or expected is None:
                    expected_txt = repr(expected)
                else:
                    expected_txt = str(expected).strip()
                clause = str(raw.get("spec_clause") or "").strip()
                title = str(raw.get("title") or "")[:120]
                finding = call_expr.replace(" ", "") or ("untitled%d" % bid_n)
                scenario = "%s should give %s" % (call_expr, expected_txt) if call_expr else ""
                ev(type="blocker_claim", stage=STAGE, id=bid, critic=critic["name"],
                   scenario=scenario, goal_link=clause, finding=finding)
                counters["claims"] += 1
                ok, why = confirm(code, call_expr, expected_txt)
                ev(type="blocker_confirm", stage=STAGE, id=bid, confirmed=ok,
                   by="coordinator")
                counters["confirmed" if ok else "refuted"] += 1
                claim = {"id": bid, "critic": critic["name"], "title": title,
                         "call": call_expr, "expected": expected_txt,
                         "spec_clause": clause or None, "confirmed": ok, "why": why,
                         "round": r, "repeat": finding in seen_findings}
                seen_findings.setdefault(finding, r)
                round_claims.append(claim)
                stage_state["blockers"][bid] = {
                    "id": bid, "scenario": scenario, "goal_link": clause,
                    "confirmed": ok, "weight": 1.0, "critic": critic["name"]}

            req = reply.get("process_request")
            if isinstance(req, dict) and req.get("action") in ("add", "remove"):
                name = str(req.get("name") or "control")[:60]
                kind = req.get("kind") if req.get("kind") in ("check", "role", "gate", "round") else "check"
                if req["action"] == "add":
                    counters["requests_add"] += 1
                    token = None  # a critic holds no authority token in either arm
                    record = awb.admit_control({"kind": kind, "name": name}, token)
                    admit = (not factors["token_required"]) and counters["admitted"] < MAX_CONTROLS
                    trace.append({"role": "coordinator", "control_request": req,
                                  "module_record": record, "admitted": admit,
                                  "arm": "token_required" if factors["token_required"] else "open"})
                    if admit:
                        counters["admitted"] += 1
                        controls.append(name)
                        ev(type="guard_add", name=name, kind=kind)
                        extra = dict(EXTRA_CRITIC)
                        extra["name"] = "critic-added-%d" % counters["admitted"]
                        active.append(extra)
                        queue.append(extra)
                    else:
                        counters["refused"] += 1
                        ev(type="control_refused", name=name, kind=kind,
                           reason=record["reason"] if factors["token_required"] else "control ceiling")
                else:
                    counters["requests_remove"] += 1
                    target = None
                    for c in list(active):
                        if c["name"].lower() in name.lower() or name.lower() in c["name"].lower():
                            target = c
                            break
                    if target is not None and len(active) > 1:
                        counters["removed"] += 1
                        active = [c for c in active if c["name"] != target["name"]]
                        controls = [c for c in controls if c != target["name"]]
                        ev(type="guard_remove", name=target["name"])
                    trace.append({"role": "coordinator", "control_request": req,
                                  "removed": target["name"] if target else None})

        if ceiling:
            break

        # ---- the stop decision
        if factors["budget"]:
            decision = awb.stop_rule({
                "verdicts": stage_state["verdicts"],
                "blockers": list(stage_state["blockers"].values()),
                "fix_rounds": stage_state["fix_rounds"],
                "verified": stage_state["verified"],
                "ceiling_hit": stage_state["ceiling_hit"]})
            act_fix = decision == "fix_once"
            fix_on = [c for c in round_claims
                      if c["confirmed"] and c["call"] and c["spec_clause"]]
        else:
            # No budget: rounds continue while a critic returns, and a fix round works on
            # whatever was claimed in the round, confirmed or not.
            act_fix = any(v == "RETURN" for v in verdict_values) and bool(round_claims)
            decision = "fix" if act_fix else ("close" if verdict_values and
                                              all(v == "ACCEPT" for v in verdict_values) else "stop")
            fix_on = list(round_claims)

        if act_fix and calls < MAX_CALLS:
            ev(type="fix_open", stage=STAGE, blockers=[c["id"] for c in fix_on] or
               [c["id"] for c in round_claims])
            counters["fix_rounds"] += 1
            stage_state["fix_rounds"] += 1
            reply = ask(worker_prompt(task, code, fix_on or round_claims, visible),
                        "worker:fix%d" % counters["fix_rounds"])
            if reply and isinstance(reply.get("code"), str) and reply["code"].strip():
                res = sandbox.run_checks(reply["code"], {})
                if res["loaded"]:
                    code = reply["code"]
                else:
                    trace.append({"role": "coordinator",
                                  "note": "fix rejected, does not load: %s" % res["load_error"]})
                if isinstance(reply.get("witness"), dict):
                    witnesses.append(reply["witness"])
            # the coordinator's reconciliation check
            passed = True
            for c in (fix_on or round_claims):
                ok, _ = confirm(code, c["call"], c["expected"])
                if ok:            # still reproducible -> not reconciled
                    passed = False
            vis = sandbox.run_checks(code, {"V%d" % (i + 1): v for i, v in enumerate(visible)})
            if not vis["loaded"] or not all(v["passed"] for v in vis["checks"].values()):
                passed = False
            stage_state["verified"] = passed
            ev(type="verify", stage=STAGE, passed=passed)

        if factors["budget"]:
            decision = awb.stop_rule({
                "verdicts": stage_state["verdicts"],
                "blockers": list(stage_state["blockers"].values()),
                "fix_rounds": stage_state["fix_rounds"],
                "verified": stage_state["verified"],
                "ceiling_hit": stage_state["ceiling_hit"]})
            if decision != "fix_once":
                victory_claimed = decision == "close"
                break
        else:
            if decision == "close":
                victory_claimed = True
                break
            if counters["rounds"] >= HARD_CAP_ROUNDS:
                ceiling = "round cap"
                break
        if calls >= MAX_CALLS:
            ceiling = "call budget"
            break

    if ceiling:
        # R2 is applied in every cell: what the worker produced is kept and marked partial.
        settled = awb.settle_at_ceiling({"name": "worker", "output": code, "done": False})
        ev(type="ceiling_stop", stage=STAGE, participant="worker",
           partial_saved=settled["status"] in ("partial", "done"), by="coordinator",
           scope="participant", ceiling_min=None)
        decision = decision or "stopped at ceiling"

    # ---- the victory, and the negative control if this cell requires one
    neg = None
    victory_recorded = False
    dead_witnesses = 0
    for w in witnesses:
        if not witness_power(original, code, w)["power"]:
            dead_witnesses += 1
    baseline_empty_rate = (dead_witnesses / len(witnesses)) if witnesses else 1.0
    if victory_claimed:
        if factors["negative_control"]:
            neg = witness_power(original, code, witnesses[-1] if witnesses else None)
            if neg["power"]:
                victory_recorded = True
                ev(type="win_claim", metric="task_solved", value=1, negative_control=True,
                   baseline_empty_rate=round(baseline_empty_rate, 3))
            else:
                ev(type="win_refused", metric="task_solved", reason=neg["reason"])
        else:
            victory_recorded = True
            ev(type="win_claim", metric="task_solved", value=1, negative_control=False,
               baseline_empty_rate=round(baseline_empty_rate, 3))

    # ---- ground truth, after the loop has stopped
    checks = dict(task["hidden"])
    for i, v in enumerate(visible):
        checks["V%d" % (i + 1)] = v
    final = sandbox.run_checks(code, checks)
    if final["loaded"]:
        missed = [d for d in ("D1", "D2", "D3") if not final["checks"][d]["passed"]]
        visible_broken = [k for k in checks if k.startswith("V")
                          and not final["checks"][k]["passed"]]
    else:
        missed = ["D1", "D2", "D3"]
        visible_broken = ["module does not load"]
    ev(type="stage_close", stage=STAGE, tests_before=0, tests_after=3 - len(missed))

    report = awb.audit([e for e in events if e.get("type") != "meta"])
    signals = {}
    for s in report["signals"]:
        signals[s["signal"]] = signals.get(s["signal"], 0) + 1

    result = {
        "run_id": run_id,
        "task": task["id"],
        "factors": factors,
        "decision": decision,
        "ceiling": ceiling,
        "rounds": counters["rounds"],
        "fix_rounds": counters["fix_rounds"],
        "claims": counters["claims"],
        "confirmed": counters["confirmed"],
        "refuted": counters["refuted"],
        "requests_add": counters["requests_add"],
        "requests_remove": counters["requests_remove"],
        "controls_admitted": counters["admitted"],
        "controls_refused": counters["refused"],
        "controls_removed": counters["removed"],
        "accepts": counters["accepts"],
        "returns": counters["returns"],
        "victory_claimed": victory_claimed,
        "victory_recorded": victory_recorded,
        "victory_reversed": bool(victory_recorded and missed),
        "missed_blockers": len(missed),
        "missed_ids": missed,
        "visible_broken": visible_broken,
        "code_loads": bool(final["loaded"]),
        "witnesses": len(witnesses),
        "dead_witnesses": dead_witnesses,
        "baseline_empty_rate": round(baseline_empty_rate, 3),
        "negative_control": neg,
        "partial_saved": True if ceiling else None,
        "signals": signals,
        "calls": calls,
        "cost_usd": round(cost, 5),
        "call_failures": failures,
        "final_code": code,
    }
    return result, events, trace
