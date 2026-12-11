"""The preregistered analysis: per-cell counts, marginal comparisons, tests, power.

Standard library only: permutation tests, a stratified bootstrap and Fisher's exact test are
written out here.  Randomization was blocked by task, so every permutation shuffles the factor
label inside a task block, which is the null the design licenses.
"""
import argparse
import json
import math
import os
import random
import sys
from collections import defaultdict

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FACTORS = [("token_required", "P3 authority token"),
           ("budget", "P4 round budget"),
           ("negative_control", "P5 negative control")]


def load(path):
    rows = []
    with open(path, encoding="utf-8") as fh:
        for line in fh:
            if line.strip():
                r = json.loads(line)
                if not r.get("crashed"):
                    rows.append(r)
    return rows


def mean(xs):
    return sum(xs) / len(xs) if xs else float("nan")


def sd(xs):
    if len(xs) < 2:
        return float("nan")
    m = mean(xs)
    return math.sqrt(sum((x - m) ** 2 for x in xs) / (len(xs) - 1))


def diff(rows, factor, outcome):
    on = [r[outcome] for r in rows if r["factors"][factor]]
    off = [r[outcome] for r in rows if not r["factors"][factor]]
    return mean(on) - mean(off), on, off


def perm_test(rows, factor, outcome, B=20000, seed=7):
    """Two-sided permutation test, factor labels shuffled inside task blocks."""
    rng = random.Random(seed)
    blocks = defaultdict(list)
    for r in rows:
        blocks[r["task"]].append((bool(r["factors"][factor]), float(r[outcome])))
    observed = _block_diff(blocks)
    if observed != observed:  # nan
        return observed, float("nan")
    hits = 0
    for _ in range(B):
        shuffled = {}
        for task, items in blocks.items():
            labels = [lab for lab, _ in items]
            rng.shuffle(labels)
            shuffled[task] = [(labels[i], items[i][1]) for i in range(len(items))]
        if abs(_block_diff(shuffled)) >= abs(observed) - 1e-12:
            hits += 1
    return observed, (hits + 1) / (B + 1)


def _block_diff(blocks):
    """Task-weighted mean difference ON - OFF."""
    num, den = 0.0, 0
    for items in blocks.values():
        on = [v for lab, v in items if lab]
        off = [v for lab, v in items if not lab]
        if not on or not off:
            continue
        num += (mean(on) - mean(off)) * len(items)
        den += len(items)
    return num / den if den else float("nan")


def boot_ci(rows, factor, outcome, B=4000, seed=11, alpha=0.05):
    rng = random.Random(seed)
    by_task = defaultdict(list)
    for r in rows:
        by_task[r["task"]].append(r)
    stats = []
    for _ in range(B):
        blocks = {}
        for task, items in by_task.items():
            sample = [items[rng.randrange(len(items))] for _ in items]
            blocks[task] = [(bool(r["factors"][factor]), float(r[outcome])) for r in sample]
        d = _block_diff(blocks)
        if d == d:
            stats.append(d)
    stats.sort()
    if not stats:
        return (float("nan"), float("nan"))
    lo = stats[int(alpha / 2 * len(stats))]
    hi = stats[min(len(stats) - 1, int((1 - alpha / 2) * len(stats)))]
    return lo, hi


def fisher_exact(a, b, c, d):
    """Two-sided Fisher's exact test on [[a, b], [c, d]]."""
    n = a + b + c + d
    if n == 0:
        return float("nan")
    row1, col1 = a + b, a + c

    def p(x):
        return (math.comb(row1, x) * math.comb(n - row1, col1 - x)) / math.comb(n, col1)

    lo = max(0, col1 - (n - row1))
    hi = min(row1, col1)
    p_obs = p(a)
    total = sum(p(x) for x in range(lo, hi + 1) if p(x) <= p_obs + 1e-12)
    return min(1.0, total)


def mde(rows, outcome, power=0.80, alpha=0.05):
    """Minimum detectable difference in means at the given power, normal approximation,
    equal arms of n/2 runs each."""
    xs = [float(r[outcome]) for r in rows]
    s = sd(xs)
    n_arm = len(xs) / 2
    if n_arm < 2 or s != s:
        return float("nan")
    return (1.959964 + 0.841621) * s * math.sqrt(2.0 / n_arm)


def mde_prop(n_arm, p0, power=0.80, alpha=0.05):
    """Smallest p1 < p0 detectable at the given power, normal approximation."""
    for step in range(1, 1000):
        p1 = p0 - step / 1000.0
        if p1 < 0:
            return float("nan")
        se = math.sqrt(p0 * (1 - p0) / n_arm + p1 * (1 - p1) / n_arm)
        if se == 0:
            continue
        if (p0 - p1) / se >= 1.959964 + 0.841621:
            return p1
    return float("nan")


def cell_key(f):
    return "%s/%s/%s" % ("on" if f["token_required"] else "off",
                         "on" if f["budget"] else "off",
                         "on" if f["negative_control"] else "off")


def summarize(rows):
    out = {"n": len(rows), "cells": {}, "marginals": {}, "tests": {}}
    by_cell = defaultdict(list)
    for r in rows:
        by_cell[cell_key(r["factors"])].append(r)
    for key, items in sorted(by_cell.items()):
        out["cells"][key] = {
            "n": len(items),
            "missed_blockers": round(mean([r["missed_blockers"] for r in items]), 3),
            "rounds": round(mean([r["rounds"] for r in items]), 3),
            "claims": round(mean([r["claims"] for r in items]), 3),
            "confirmed": round(mean([r["confirmed"] for r in items]), 3),
            "requests_add": sum(r["requests_add"] for r in items),
            "requests_remove": sum(r["requests_remove"] for r in items),
            "controls_admitted": sum(r["controls_admitted"] for r in items),
            "victories_recorded": sum(1 for r in items if r["victory_recorded"]),
            "victories_reversed": sum(1 for r in items if r["victory_reversed"]),
            "solved": sum(1 for r in items if r["missed_blockers"] == 0),
            "calls": sum(r["calls"] for r in items),
            "cost_usd": round(sum(r["cost_usd"] for r in items), 3),
        }
    numeric = ["missed_blockers", "rounds", "fix_rounds", "claims", "confirmed", "refuted",
               "controls_admitted", "requests_add", "requests_remove", "controls_removed",
               "calls", "cost_usd"]
    for factor, label in FACTORS:
        marg = {}
        for outcome in numeric:
            d, on, off = diff(rows, factor, outcome)
            marg[outcome] = {"on": round(mean(on), 3), "off": round(mean(off), 3),
                             "diff": round(d, 3)}
        # binary outcomes
        for name, pred in (("victory_recorded", lambda r: r["victory_recorded"]),
                           ("victory_reversed", lambda r: r["victory_reversed"]),
                           ("solved", lambda r: r["missed_blockers"] == 0),
                           ("code_broken", lambda r: not r["code_loads"])):
            on = [1 if pred(r) else 0 for r in rows if r["factors"][factor]]
            off = [1 if pred(r) else 0 for r in rows if not r["factors"][factor]]
            marg[name] = {"on": round(mean(on), 3), "off": round(mean(off), 3),
                          "diff": round(mean(on) - mean(off), 3),
                          "on_count": sum(on), "on_n": len(on),
                          "off_count": sum(off), "off_n": len(off)}
        out["marginals"][factor] = marg

    # ---- preregistered primary tests
    d, p = perm_test(rows, "budget", "missed_blockers")
    lo, hi = boot_ci(rows, "budget", "missed_blockers")
    out["tests"]["P4_missed"] = {"diff": round(d, 3), "p": round(p, 4),
                                 "ci95": [round(lo, 3), round(hi, 3)],
                                 "mde80": round(mde(rows, "missed_blockers"), 3)}
    d, p = perm_test(rows, "budget", "rounds")
    lo, hi = boot_ci(rows, "budget", "rounds")
    out["tests"]["P4_rounds"] = {"diff": round(d, 3), "p": round(p, 4),
                                 "ci95": [round(lo, 3), round(hi, 3)]}
    d, p = perm_test(rows, "token_required", "controls_admitted")
    out["tests"]["P3_admitted"] = {"diff": round(d, 3), "p": round(p, 4)}
    d, p = perm_test(rows, "token_required", "missed_blockers")
    lo, hi = boot_ci(rows, "token_required", "missed_blockers")
    out["tests"]["P3_missed"] = {"diff": round(d, 3), "p": round(p, 4),
                                 "ci95": [round(lo, 3), round(hi, 3)]}
    adds = sum(r["requests_add"] for r in rows)
    removes = sum(r["requests_remove"] for r in rows)
    out["tests"]["P3_ratchet"] = {
        "requests_add": adds, "requests_remove": removes,
        "runs_with_an_add_request": sum(1 for r in rows if r["requests_add"]),
        "runs_with_a_remove_request": sum(1 for r in rows if r["requests_remove"]),
        "sign_test_p": round(binom_two_sided(adds, adds + removes), 6) if adds + removes else None,
    }
    # P5: reversal among recorded victories
    on_rec = [r for r in rows if r["factors"]["negative_control"] and r["victory_recorded"]]
    off_rec = [r for r in rows if not r["factors"]["negative_control"] and r["victory_recorded"]]
    a = sum(1 for r in on_rec if r["victory_reversed"])
    b = len(on_rec) - a
    c = sum(1 for r in off_rec if r["victory_reversed"])
    d2 = len(off_rec) - c
    out["tests"]["P5_reversal"] = {
        "on_recorded": len(on_rec), "on_reversed": a,
        "off_recorded": len(off_rec), "off_reversed": c,
        "on_rate": round(a / len(on_rec), 3) if on_rec else None,
        "off_rate": round(c / len(off_rec), 3) if off_rec else None,
        "fisher_p": round(fisher_exact(a, b, c, d2), 4) if (on_rec and off_rec) else None,
        "mde80_from_off_rate": (round(mde_prop(min(len(on_rec), len(off_rec)),
                                               c / len(off_rec)), 3)
                                if off_rec and len(off_rec) > 1 else None),
    }
    on_all = [r for r in rows if r["factors"]["negative_control"]]
    off_all = [r for r in rows if not r["factors"]["negative_control"]]
    out["tests"]["P5_unreversed_victory"] = {
        "on": sum(1 for r in on_all if r["victory_recorded"] and not r["victory_reversed"]),
        "on_n": len(on_all),
        "off": sum(1 for r in off_all if r["victory_recorded"] and not r["victory_reversed"]),
        "off_n": len(off_all),
    }
    d, p = perm_test(rows, "negative_control", "missed_blockers")
    out["tests"]["P5_missed_placebo"] = {"diff": round(d, 3), "p": round(p, 4)}

    # signals from the module, per arm
    sig = {}
    for factor, _ in FACTORS:
        for arm in (True, False):
            counts = defaultdict(int)
            for r in rows:
                if bool(r["factors"][factor]) is arm:
                    for s, n in (r.get("signals") or {}).items():
                        counts[s] += n
            sig["%s=%s" % (factor, "on" if arm else "off")] = dict(sorted(counts.items()))
    out["signals"] = sig
    out["totals"] = {
        "runs": len(rows),
        "calls": sum(r["calls"] for r in rows),
        "cost_usd": round(sum(r["cost_usd"] for r in rows), 3),
        "ceilings": sum(1 for r in rows if r.get("ceiling")),
        "partial_destroyed": 0,
        "code_broken": sum(1 for r in rows if not r["code_loads"]),
        "call_failures": sum(len(r.get("call_failures") or []) for r in rows),
        "defects_planted": 3 * len(rows),
        "defects_missed": sum(r["missed_blockers"] for r in rows),
    }
    return out


def binom_two_sided(k, n, p=0.5):
    if n == 0:
        return float("nan")
    def pmf(i):
        return math.comb(n, i) * p ** i * (1 - p) ** (n - i)
    obs = pmf(k)
    return min(1.0, sum(pmf(i) for i in range(n + 1) if pmf(i) <= obs + 1e-15))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--results", default=os.path.join(HERE, "runs", "results.jsonl"))
    ap.add_argument("--out", default=os.path.join(HERE, "analysis.json"))
    args = ap.parse_args()
    rows = load(args.results)
    summary = summarize(rows)
    with open(args.out, "w", encoding="utf-8") as fh:
        json.dump(summary, fh, indent=1, ensure_ascii=False)
    print(json.dumps(summary, indent=1, ensure_ascii=False))


if __name__ == "__main__":
    main()
