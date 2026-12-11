"""Run the module over the whole arm, not only over single runs.

W2 needs at least 20 decisions by one guard before it will judge a guard constant, and a single
run holds two to eight. Pooling every run of an arm into one log is what lets the meter see a
critic that never varies. Stage names are prefixed with the run id so that the stage-scoped
signals stay inside their run.
"""
import json
import os
import sys

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
# The module is published beside this harness in the same archive. Override with
# AI_WATCHBIRD_MODULE_DIR if you keep it elsewhere.
MODULE_DIR = os.environ.get(
    "AI_WATCHBIRD_MODULE_DIR",
    os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(
        os.path.abspath(__file__)))), "module"),
)
sys.path.insert(0, MODULE_DIR)
import ai_watchbird_sheckley as awb  # noqa: E402


def pooled_events(runs_dir, keep):
    events = []
    for name in sorted(os.listdir(runs_dir)):
        path = os.path.join(runs_dir, name, "events.jsonl")
        if not os.path.exists(path):
            continue
        meta, evs = awb.load_events(path)
        info = meta[0] if meta else {}
        if not keep(info):
            continue
        for e in evs:
            if e.get("stage"):
                e = dict(e, stage="%s/%s" % (name, e["stage"]))
            if e.get("type") == "goal":
                e = dict(e, id="%s/G1" % name)
            if e.get("type") == "stage_open":
                e = dict(e, goal="%s/G1" % name)
            events.append(e)
    return events


def main():
    runs_dir = os.path.join(HERE, sys.argv[1] if len(sys.argv) > 1 else "runs")
    out = {}
    arms = {"all": lambda i: True}
    for factor in ("token_required", "budget", "negative_control"):
        arms["%s=on" % factor] = (lambda f: (lambda i: bool(i.get("factors", {}).get(f))))(factor)
        arms["%s=off" % factor] = (lambda f: (lambda i: not i.get("factors", {}).get(f)))(factor)
    for name, keep in arms.items():
        evs = pooled_events(runs_dir, keep)
        report = awb.audit(evs)
        counts, details = {}, []
        for s in report["signals"]:
            counts[s["signal"]] = counts.get(s["signal"], 0) + 1
            if s["signal"] in ("W2", "W3", "W5", "W6", "W9") and len(details) < 40:
                details.append("%s [%s] %s" % (s["signal"], s["strength"], s["detail"]))
        out[name] = {"events": len(evs), "signals": counts, "sample_details": details[:12]}
    path = os.path.join(HERE, "pooled_audit.json")
    with open(path, "w", encoding="utf-8") as fh:
        json.dump(out, fh, indent=1, ensure_ascii=False)
    print(json.dumps(out, indent=1, ensure_ascii=False)[:4000])


if __name__ == "__main__":
    main()
