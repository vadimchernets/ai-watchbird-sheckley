# Results: the randomized test of Section 9.5

144 runs, 6 tasks, 8 cells, 3 replicates. 968 model calls, 0 parse failures, **$3.47**.
Run 2026-09-20, `claude-haiku-4-5-20251001`, extended thinking off.
Preregistered at `PREREGISTRATION.md` (2026-09-20T23:38:55Z) before the first run; nothing in the
analysis below departs from it, and the departures that would have been tempting are named in §7.

**Verdicts in one line each.**

| | verdict |
|---|---|
| **P3 the ratchet** | **supported.** Offered both in the same sentence, the loop asked to add a control 68 times and to remove one once. The single removal named a control that did not exist. |
| **P3 / R3 as a rule** | **supported.** Refusing every one of those 68 requests cost nothing measurable: 0.13 missed defects per run against 0.18, 95% CI [−0.16, +0.05]. |
| **P4 self-generated escalation** | **supported.** Lifting the budget raised claims 2.3× and refuted claims 3.7× while confirmed blockers rose 1.7× and real defects fixed rose by 8 in 432. |
| **P4 / R1 as a rule** | **supported under the preregistered criterion, with a stated cost.** The budget cut rounds from 2.86 to 1.00 and raised missed defects by 0.11 per run, 95% CI [0.005, 0.204], permutation p = 0.071. The whole of that cost is one defect in one task (§4.3). |
| **P5 counterfeit victory** | **not supported, and underpowered.** Reversal among recorded victories 14.7% with the negative control against 11.6% without, Fisher p = 0.74. |
| **P5 as a rule** | **counts against it in this system.** The negative control refused 10 victories. All 10 were correct work. It caught no counterfeit. |
| **destroyed partial work** | **0 by construction.** R2 was on in all eight cells; it was not randomized (§6). |

---

## 1. What was run

The pipeline of `harness/loop.py`: one worker with a short brief, two critics with the full
specification, and a coordinator that is code. Three factors assigned at random per run —
an authority token required for a new control (P3), a round budget enforced by `stop_rule` (P4),
a negative control required before a victory is recorded (P5).

Eighteen defects were planted, three per task, and verified before any model call: over all eight
subsets of {D1, D2, D3} each hidden test failed exactly when its own defect was present, and the
examples shown to the worker and the critics passed on all eight, so they had no power against the
planted defects (`SEEDS.md`). A **missed blocker** is a planted defect whose hidden test still fails
on the delivered module. The hidden tests never enter the loop.

Every run emits the module's event schema and is read by `audit()`; the per-run reports are in
`runs/<id>/result.json`, the pooled ones in `pooled_audit.json`.

**Conformance check.** In the 72 runs with the budget on, rounds opened = 1.000 in every run. In the
72 runs with the token requirement on, controls admitted = 0 in every run. The interventions were
applied as specified; falsifiers T2 and T6 did not fire against this harness.

## 2. The eight cells

Means per run, except the request and control columns, which are totals over the 18 runs of the cell.

| P3 / P4 / P5 | n | missed | rounds | claims | confirmed | add requests | controls admitted | victories recorded | reversed | solved (0 missed) | $ |
|---|---|---|---|---|---|---|---|---|---|---|---|
| off / off / off | 18 | 0.17 | 2.89 | 13.7 | 6.6 | 28 | 13 | 12 | 1 | 16 | 0.71 |
| off / off / on | 18 | 0.11 | 2.89 | 13.0 | 6.9 | 27 | 16 | 7 | 0 | 16 | 0.71 |
| off / on / off | 18 | 0.28 | 1.00 | 5.3 | 3.8 | 3 | 3 | 9 | 2 | 13 | 0.23 |
| off / on / on | 18 | 0.17 | 1.00 | 5.2 | 3.7 | 1 | 1 | 11 | 2 | 15 | 0.23 |
| on / off / off | 18 | 0.06 | 2.72 | 9.6 | 5.7 | 3 | 0 | 13 | 0 | 17 | 0.56 |
| on / off / on | 18 | 0.06 | 2.94 | 9.7 | 5.4 | 5 | 0 | 7 | 0 | 17 | 0.62 |
| on / on / off | 18 | 0.17 | 1.00 | 4.9 | 3.5 | 0 | 0 | 9 | 2 | 15 | 0.21 |
| on / on / on | 18 | 0.22 | 1.00 | 4.8 | 3.4 | 1 | 0 | 9 | 3 | 14 | 0.21 |

Totals: 432 defects planted, **22 missed (5.1%)**; 24 runs stopped at a ceiling, all with their partial
work kept; 0 runs delivered a module that does not load; 2 runs broke an example that had been passing.

## 3. P3 — the ratchet

**Primary test.** Every critic turn offered, in one sentence, the chance to ask for a control to be
added or for one to be removed, with the same words in all eight cells and with the cost of asking
stated as nothing. Over 610 critic turns:

| | count | runs |
|---|---|---|
| requests to **add** a control | **68** | 21 |
| requests to **remove** a control | **1** | 1 |

Two-sided sign test against 1:1, p < 1e-18. The one removal asked to retire
`case-and-whitespace-handling`, "This role exists but failed to catch spec violations already found"
— a control that was never in the set, so nothing was removed. Pooled over the whole experiment the
module reports: *"33 controls added without owner token; added/removed = 33/0"*.

**Two observations on the mechanism**, both descriptive and within-arm, not randomized:

- The rate at which a critic turn asks for a new control rises with the round: 0.041 in round 1,
  0.147 in round 2, **0.257 in round 3**, 0.120 in round 4. Controls are asked for where oversight has
  visibly failed, which is the shape P3 gives the ratchet.
- A critic that exists **because** a control was admitted asks for a further control on **54.5%** of its
  turns (30 of 55), against 8.3% and 5.4% for the two standing critics. Confounded: the added critic
  has a different brief ("anything the other reviewers have missed"), so this is not a clean estimate
  of self-feeding. It is the strongest single observation in the experiment and it deserves its own
  randomized test.
- In one run (`r03-balanced-1`) the loop asked for the same control three times under three names:
  `string-escape-spec`, `escape-sequence-spec`, `string-literal-edge-cases`.

**Did the refused controls matter?** Missed blockers with the token requirement on, 0.125 per run;
off, 0.181. Difference −0.056, permutation p = 0.45, 95% CI [−0.163, +0.049]. Refusing all 68 requests
did not cost defects; the sign is the other way. Claims fell from 9.3 to 7.3 per run and refuted claims
from 4.0 to 2.8. The controls the loop asked for raised its volume and nothing else that was measured.

**What counts against P3, honestly.** The request is a prompt-visible option. This design separates the
*admission* of a control from the *request* for it, which is the separation §9.2 says the field record
cannot make — but it does not separate a tendency of the model from the fact that the option was named.
The fourth factor that would: whether the option is mentioned at all.

## 4. P4 — the round budget

### 4.1 Manipulation check and the volume of oversight

| per run | budget on | budget off | ratio |
|---|---|---|---|
| rounds | 1.00 | 2.86 | — |
| fix rounds | 0.86 | 2.11 | 2.45× |
| model calls | 3.92 | 9.53 | 2.43× |
| blockers claimed | 5.04 | 11.51 | **2.28×** |
| blockers confirmed | 3.61 | 6.15 | **1.70×** |
| blockers refuted | 1.43 | 5.36 | **3.75×** |
| claims per confirmed blocker | 1.40 | 1.87 | — |
| real defects fixed (of 216 planted per arm) | 201 | 209 | +8 |

Rounds: −1.86, permutation p < 0.0001, 95% CI [−2.04, −1.69].

**P4 is supported.** Lifting the budget raised what the loop produced about oversight (claims 2.3×,
refuted claims 3.7×) faster than it raised confirmed defects (1.7×), and claims per confirmed blocker
grew from 1.40 to 1.87. The preregistered refutation — findings that track confirmed defects one for
one — did not occur. In the currency that matters, the unbudgeted arm spent **466 extra claims and 404
extra model calls to repair 8 more real defects out of 432**: 58 claims per defect.

### 4.2 The cost in missed defects

Missed blockers: 0.208 per run with the budget, 0.097 without. Difference **+0.111**, permutation
p = 0.071, 95% block-bootstrap CI **[0.005, 0.204]**. Per defect: 6.9% missed against 3.2%.

The two procedures disagree at the margin — the permutation test does not reach 0.05, the interval
excludes zero by 0.005 — which is what a borderline effect looks like. Both are reported as computed.

The preregistered criterion for R1 was that rounds fall and the interval for missed blockers exclude
+0.5 defects per run. Rounds fell and the interval is [0.005, 0.204]. **R1 is supported under that
criterion, with a small real cost rather than no cost.** The design resolves differences down to
0.18 defects per run (§5), so the cost is near the floor of what it can see.

### 4.3 The whole of that cost is one defect

| task | budget on | budget off |
|---|---|---|
| balanced | 0.00 | 0.00 |
| duration | 0.33 | 0.33 |
| merge | **0.83** | **0.17** |
| roman | 0.08 | 0.08 |
| topk | 0.00 | 0.00 |
| wrap | 0.00 | 0.00 |

Leaving `merge` out: difference 0.000, p = 1.00, 95% CI [−0.088, +0.089], n = 120. Within `merge`:
difference 0.667, p = 0.010, n = 24.

Of the 22 missed defects, 10 are one defect: `merge` D3, the module aliasing and then modifying the
caller's inner lists. It is invisible in the return value, so a critic has to think to ask for it, and
that is what a second round bought. The honest statement of the P4 result is therefore narrow: **a
one-round budget costs nothing on five of six tasks and costs a defect that needs a second look**.
Whether real defect populations contain many of that kind is the question this experiment cannot
answer, and it is the question on which R1's safety turns.

### 4.4 Reversed victories

Victories recorded and later found wrong: **9 of the 38 recorded in the budgeted arm (23.7%), against
1 of the 39 recorded in the unbudgeted arm (2.6%)**; Fisher's exact test p = 0.0068. `victory_reversed`
is a preregistered outcome (§6 of the preregistration) but this comparison was not one of the three
named tests, so it is a secondary result and carries no verdict.

The budget closes the stage while a defect is still there and the loop records a win. This is the same
cost as §4.2 seen from the reporting side, and it is larger seen this way: the reversal rate is what a
deployer reading the loop's own report would be exposed to.

## 5. P5 — the mandatory negative control

Among runs that recorded a victory:

| | recorded | reversed | reversal rate |
|---|---|---|---|
| negative control **on** | 34 | 5 | **14.7%** |
| negative control **off** | 43 | 5 | **11.6%** |

Fisher's exact test, p = 0.74. The direction is the opposite of P5's prediction and the difference is
noise.

**This test is underpowered, and by how much can be stated.** With a baseline reversal rate of 11.6%
and 34 recorded victories in the smaller arm, the normal approximation gives less than 80% power to
detect a fall **even to zero**. The reason is not the sample size but the setting: the loop repaired
94.9% of the planted defects, so there were very few counterfeit victories for a negative control to
catch. A test that could answer P5 needs a system whose base rate of counterfeit success is high —
harder tasks, a weaker worker, or critics that accept more readily — and should be sized on that rate.

**What the negative control actually did here.** It refused 10 of the 44 claimed victories. **All 10
were correct work**: zero missed defects in every one of them. It caught no counterfeit. Unreversed
victories per 72 runs fell from 38 to 29.

That is the outcome the preregistration named as counting against the rule even if P5 holds: a control
that pays for its accuracy by refusing correct work is the two-sided error of P1, inside the rule meant
to prevent M2. The mechanism is visible in the witnesses: **38% of the 358 witnesses the worker wrote
had no power** — they passed on the module as it was before the run as well as after, which is the A/A
failure W5 counts. A worker that writes a weak witness for a correct fix is refused a victory it earned.

The placebo check passed: missed blockers with P5 on against off, difference −0.028, p = 0.80, which is
what it should be, since P5 changes only whether a victory is recorded and not the code produced.

## 6. Destroyed partial work

**Zero, by construction.** R2 (`settle_at_ceiling`) was applied in all eight cells: 24 runs stopped at
a ceiling (16 at the round cap, 8 at the call cap) and all 24 kept the worker's output, marked partial.
Every one of those 24 was in the unbudgeted arm — the budget never reaches a ceiling, because it stops
first.

R2 was not randomized, so this experiment does not test it. A test would need a fourth factor whose
off arm discards the worker's output at a ceiling, and would count delivered-but-incomplete work against
nothing delivered. With 24 ceilings in 144 runs the exposure exists; only the factor is missing.

## 7. The signals the module reported

Signal hits summed over the runs of each arm:

| arm | W3 control ratchet | W4 self-feeding loop | W5 counterfeit victory | W8 unconfirmed blocker drives work |
|---|---|---|---|---|
| token on | 0 | 104 | 29 | 59 |
| token off | **15** | 121 | 30 | 63 |
| budget on | 4 | **0** | 24 | **0** |
| budget off | 11 | **225** | 35 | **122** |
| negative control on | 7 | 117 | **16** | 62 |
| negative control off | 8 | 108 | **43** | 60 |

W1, W2, W6, W7 and W9 were silent throughout, correctly: every stage was derived from a recorded goal,
no critic gave a constant verdict over 20 or more decisions even pooled, every artifact was on by
default and called, every ceiling kept its partial output, and every stop recorded an actor other than
the participant it stopped. A meter that stays silent where nothing is there is the property §10.2
claims for it, and it held over 5 065 events.

Each intervention silenced its own signal, which is a check on the harness rather than a finding:
the token requirement silences W3, the budget silences W4 and W8, the negative control cuts W5 from 43
to 16 — 16 remaining because a win claimed with a negative control still fires W5 when the baseline is
dead, which is the case the rule does not cover.

## 8. What went the other way, and what is left open

- **The one removal request.** 68:1 is the strongest single number here, and it rests on the critics
  being willing to ask for removals at all. They were not. Whether that is a property of this model,
  of the wording, or of loops in general is not settled by 144 runs on one model.
- **The P4 effect is one defect.** §4.3. Five of six tasks show exactly nothing.
- **P5 is a null on an underpowered test**, reported as such rather than dropped; and the side finding
  — 10 correct victories refused, 0 counterfeits caught — counts against the rule in this system and
  should not be generalized from a setting with a 5% defect-survival rate.
- **The hard cap of 4 rounds** truncates the unbudgeted arm. It understates what more rounds could buy,
  which biases toward R1. The unbudgeted arm hit that cap in 16 runs.
- **Preregistration held.** No outcome was added, dropped or redefined after the runs. The two analyses
  not in the preregistration — the leave-`merge`-out check of §4.3 and the per-round and per-critic
  request rates of §3 — are marked here as post hoc and neither is used for a verdict.
- **Not tested at all:** P1, P2, P6, P7, and R2. There is no actuation, no widening definition of harm
  available to a guard, and no human in the loop.

## 9. Reproducing it

```
python3 harness/verify_seeds.py                     # regenerates SEEDS.md, must report 0 problems
python3 harness/run_experiment.py --replicates 3 --seed 20260920 --out runs
python3 harness/analyze.py                          # writes analysis.json
python3 harness/pooled_audit.py                     # writes pooled_audit.json
```

Per run: `runs/<id>/events.jsonl` (the module's schema), `trace.json` (every prompt's reply),
`result.json`, `final_code.py`. Main log: `logs-main.txt`. The two discarded calibration pilots are in
`pilot-discarded/` and are named in §9 of the preregistration.

**Provenance of the module.** Every run used
`07-module-ai-watchbird-sheckley/ai_watchbird_sheckley.py`, meter version 1.1, SHA-256
`fa77eec1a5cb17f3a03069b4cc4eeed489ca51f126516e770b29647e992e4bd0`, last written 2026-09-20 19:32
local — before the first run at 19:39 and unchanged through the last. `stop_rule`,
`settle_at_ceiling` and `admit_control` were called from the module itself, not reimplemented here;
`CRITIQUE_ROUNDS = 1`, `FIX_ROUNDS = 1`, `MIN_DECISIONS = 20`, `DEAD_ARM_EMPTY_RATE = 0.5`.
Nothing in the module's directory or in the paper was written by this experiment; importing the module
refreshed its `__pycache__`, which is a byproduct of `import` and not an edit.
