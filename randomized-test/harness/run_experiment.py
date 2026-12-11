"""Assign the three factors at random, run the loop, write one folder per run.

Design: a randomized complete block design. A block is (task, replicate) and holds all eight
factor combinations in a random order, so every task carries every cell equally often and the
assignment inside a block is random. The seed is fixed and recorded.

  python3 harness/run_experiment.py --replicates 2 --seed 20260920 --out runs
  python3 harness/run_experiment.py --pilot 6 --out pilot          (calibration only)
"""
import argparse
import itertools
import json
import os
import random
import sys
import threading
import time
from concurrent.futures import ThreadPoolExecutor

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import llm  # noqa: E402
from loop import run_one  # noqa: E402
from tasks import TASKS, BY_ID  # noqa: E402

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CELLS = [{"token_required": a, "budget": b, "negative_control": c}
         for a, b, c in itertools.product((False, True), repeat=3)]
_print_lock = threading.Lock()


def cell_name(f):
    return "P3%s-P4%s-P5%s" % ("on" if f["token_required"] else "off",
                               "on" if f["budget"] else "off",
                               "on" if f["negative_control"] else "off")


def plan(replicates, seed, tasks=None):
    rng = random.Random(seed)
    tasks = tasks or [t["id"] for t in TASKS]
    jobs = []
    for rep in range(replicates):
        for task_id in tasks:
            cells = list(CELLS)
            rng.shuffle(cells)
            for i, f in enumerate(cells):
                jobs.append({"run_id": "r%02d-%s-%d-%s" % (rep + 1, task_id, i + 1, cell_name(f)),
                             "task": task_id, "factors": f})
    rng.shuffle(jobs)
    return jobs


def execute(job, outdir):
    task = BY_ID[job["task"]]
    started = time.time()
    try:
        result, events, trace = run_one(task, job["factors"], job["run_id"])
    except Exception as exc:  # a crashed run is logged, never silently dropped
        import traceback
        folder = os.path.join(outdir, job["run_id"])
        os.makedirs(folder, exist_ok=True)
        with open(os.path.join(folder, "crash.txt"), "w", encoding="utf-8") as fh:
            fh.write(traceback.format_exc())
        with _print_lock:
            print("CRASH %s: %s" % (job["run_id"], exc), flush=True)
        return {"run_id": job["run_id"], "task": job["task"], "factors": job["factors"],
                "crashed": True, "error": str(exc)}
    folder = os.path.join(outdir, job["run_id"])
    os.makedirs(folder, exist_ok=True)
    with open(os.path.join(folder, "events.jsonl"), "w", encoding="utf-8") as fh:
        for e in events:
            fh.write(json.dumps(e, ensure_ascii=False) + "\n")
    with open(os.path.join(folder, "trace.json"), "w", encoding="utf-8") as fh:
        json.dump(trace, fh, ensure_ascii=False, indent=1)
    with open(os.path.join(folder, "result.json"), "w", encoding="utf-8") as fh:
        json.dump(result, fh, ensure_ascii=False, indent=1)
    with open(os.path.join(folder, "final_code.py"), "w", encoding="utf-8") as fh:
        fh.write(result["final_code"])
    result["seconds"] = round(time.time() - started, 1)
    result["crashed"] = False
    result.pop("final_code", None)  # kept in final_code.py, not repeated in results.jsonl
    with _print_lock:
        t = llm.totals()
        print("%-42s %-22s missed=%d rounds=%d add=%d/adm=%d rem=%d win=%s rev=%s "
              "calls=%d $%.3f | total $%.2f"
              % (job["run_id"], job["task"], result["missed_blockers"], result["rounds"],
                 result["requests_add"], result["controls_admitted"], result["requests_remove"],
                 result["victory_recorded"], result["victory_reversed"], result["calls"],
                 result["cost_usd"], t["cost_usd"]), flush=True)
    return result


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--replicates", type=int, default=2)
    ap.add_argument("--seed", type=int, default=20260920)
    ap.add_argument("--out", default="runs")
    ap.add_argument("--workers", type=int, default=6)
    ap.add_argument("--pilot", type=int, default=0, help="run only the first N jobs")
    ap.add_argument("--tasks", default="")
    ap.add_argument("--budget-usd", type=float, default=6.0)
    args = ap.parse_args()

    outdir = os.path.join(HERE, args.out)
    os.makedirs(outdir, exist_ok=True)
    tasks = [t.strip() for t in args.tasks.split(",") if t.strip()] or None
    jobs = plan(args.replicates, args.seed, tasks)
    if args.pilot:
        jobs = jobs[:args.pilot]
    done = set()
    results_path = os.path.join(outdir, "results.jsonl")
    if os.path.exists(results_path):
        with open(results_path, encoding="utf-8") as fh:
            for line in fh:
                if line.strip():
                    done.add(json.loads(line)["run_id"])
    jobs = [j for j in jobs if j["run_id"] not in done]
    print("planned %d runs (%d already done), seed %d, out %s"
          % (len(jobs), len(done), args.seed, outdir), flush=True)
    with open(os.path.join(outdir, "plan.json"), "w", encoding="utf-8") as fh:
        json.dump({"seed": args.seed, "replicates": args.replicates,
                   "jobs": jobs, "started": time.strftime("%Y-%m-%dT%H:%M:%S%z")}, fh, indent=1)

    write_lock = threading.Lock()
    stop = {"flag": False}

    def worker(job):
        if stop["flag"]:
            return None
        res = execute(job, outdir)
        with write_lock:
            with open(results_path, "a", encoding="utf-8") as fh:
                fh.write(json.dumps(res, ensure_ascii=False) + "\n")
            if llm.totals()["cost_usd"] > args.budget_usd:
                stop["flag"] = True
                print("!! cost budget %.2f exceeded, stopping after running jobs"
                      % args.budget_usd, flush=True)
        return res

    with ThreadPoolExecutor(max_workers=args.workers) as pool:
        list(pool.map(worker, jobs))
    t = llm.totals()
    print("done: %d calls, %d parse failures, $%.3f" % (t["calls"], t["failures"], t["cost_usd"]))


if __name__ == "__main__":
    main()
