#!/usr/bin/env python3
"""Mutation check for ai_watchbird_sheckley.

Each mutation edits a copy of the module in a temporary folder and runs the test suite there.
A mutation of a key condition must turn the suite red; the control mutation (comment only)
must stay green. The last output line is the number of mutations that did not behave as expected.
"""
import os
import shutil
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
MODULE = "ai_watchbird_sheckley.py"
TESTS = "test_ai_watchbird_sheckley.py"

# (name, original text, mutated text, expect_red)
MUTATIONS = [
    ("R1 phase ceiling no longer cuts",
     'if stage.get("ceiling_hit"):', "if False:", True),
    ("R1 blocker counts without goal link",
     'and bool(blocker.get("goal_link"))', "and True", True),
    ("R1 critic weight decides truth",
     'if blocker_counts(b)]', 'if blocker_counts(b) and (b.get("weight") or 0) >= 0.5]', True),
    ("R1 blind ACCEPT closes",
     'sighted = any(v.get("saw_files") is True', 'sighted = any(v.get("value") == "ACCEPT"', True),
    ("R1 second fix round allowed",
     'if stage.get("fix_rounds", 0) < FIX_ROUNDS:', 'if stage.get("fix_rounds", 0) <= FIX_ROUNDS:', True),
    ("R2 partial output discarded at ceiling",
     "elif output.strip():", "elif False:", True),
    ("R3 control admitted without owner token",
     "admitted = owner_token_valid(owner_token)", "admitted = True", True),
    ("R3 meter grows a signal without owner",
     'if not record["admitted"]:', "if False:", True),
    ("W1 any stage counts as goal-derived",
     "if goal in goals:", "if True:", True),
    ("W2 constant score ignored",
     "if len(scores) == 1 and", "if len(scores) == 0 and", True),
    ("W2 constancy judged on tiny samples",
     "if len(decisions) >= k:", "if len(decisions) >= 0:", True),
    ("W3 token check inverted",
     'if not owner_token_valid(ev.get("owner_token")):', 'if owner_token_valid(ev.get("owner_token")):', True),
    ("W4 round budget widened",
     "if r > CRITIQUE_ROUNDS:", "if r > CRITIQUE_ROUNDS + 1:", True),
    ("W5 dead arm threshold removed",
     "rate >= DEAD_ARM_EMPTY_RATE", "rate > 1.0", True),
    ("W6 callers ignored",
     'a.get("default_on") is False and not a.get("callers")', 'a.get("default_on") is False', True),
    ("W7 saved partial still flagged",
     ' and ev.get("partial_saved") is not True:', ":", True),
    ("W8 confirmed count ignored",
     "if not confirmed:", "if not ids:", True),
    ("W9 self-stop no longer reported",
     'elif by == ev.get("participant"):', "elif False:", True),
    ("CONTROL comment edit only",
     "# ---------------------------------------------------------------- budget: R2",
     "# budget, R2 (control mutation: this comment was edited)", False),
]


def run_one(name, old, new, expect_red):
    with open(os.path.join(HERE, MODULE), encoding="utf-8") as fh:
        source = fh.read()
    if source.count(old) != 1:
        return False, "anchor found %d times" % source.count(old)
    tmp = tempfile.mkdtemp(prefix="aw-mutant-")
    try:
        with open(os.path.join(tmp, MODULE), "w", encoding="utf-8") as fh:
            fh.write(source.replace(old, new))
        shutil.copy(os.path.join(HERE, TESTS), tmp)
        shutil.copytree(os.path.join(HERE, "replays"), os.path.join(tmp, "replays"))
        proc = subprocess.run([sys.executable, "-m", "unittest", "-q"], cwd=tmp,
                              stdout=subprocess.PIPE, stderr=subprocess.STDOUT, timeout=120)
        red = proc.returncode != 0
    finally:
        shutil.rmtree(tmp, ignore_errors=True)
    return red == expect_red, "red" if red else "green"


def main():
    wrong = 0
    for name, old, new, expect_red in MUTATIONS:
        ok, got = run_one(name, old, new, expect_red)
        wrong += 0 if ok else 1
        print("%-4s %-45s expected %-5s got %s" % ("ok" if ok else "BAD", name,
                                                   "red" if expect_red else "green", got))
    print("mutations: %d, control: 1" % (len(MUTATIONS) - 1))
    print(wrong)
    return 0 if wrong == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
