# The 144-run randomized test

This folder holds everything needed to check, or to repeat, the experiment that prices the paper's
own recommendations. It is the part of the work that does not depend on trusting anyone's logs.

## The question

Oversight loops add controls. Do the controls pay for themselves? And when a loop is offered the
choice between adding a control and removing one, which does it ask for?

## The design in one paragraph

144 runs of a small pipeline: one worker and two model critics, on six small deterministic coding
tasks with eighteen defects planted in advance, so that a missed defect is a count and not a
judgment. Three candidate remedies were assigned at random across eight cells, three replicates
each: an authority-token requirement for admitting a new control, a budget of one critique round,
and a mandatory negative control before a victory is recorded. Run on 2026-09-20 with
`claude-haiku-4-5-20251001`, extended thinking off. 968 model calls, 0 parse failures, $3.47.

## The result people quote, and its limit

Offered the two options in the same sentence of the same prompt, the critics asked to **add** a
control 68 times and to **remove** one once. The single removal named a control admitted moments
earlier that the harness failed to match.

That number is shaped by a prompt that named both moves. It is not a rate of ratcheting in the
field, and nobody should cite it as one. What it establishes is narrower and still worth having:
when the two moves are equally available and equally cheap to say, a critique loop does not reach
for removal.

## What each remedy cost

| remedy | what it bought | what it cost |
|---|---|---|
| Authority token for new controls | 68 requests refused | no measured cost in defects (0.13 missed per run against 0.18, 95% CI [-0.16, +0.05]) — an interval that includes a small increase, so this is not proof of no cost |
| One-round budget | rounds 2.86 → 1.00 by definition; refuted claims fell 3.7× | 0.11 more missed defects per run, 95% CI [0.005, 0.204], permutation p = 0.07, all of it on a single defect in one task |
| Mandatory negative control | nothing measurable: reversed victories 14.7% against 11.6%, Fisher p = 0.74 | refused ten victories, **all ten of which were correct work** |

The third rule of the module, keeping a stopped participant's partial output, was on in every cell.
Its cost is therefore zero by construction and unmeasured in fact. It remains advice.

## Files

| file | what it is |
|---|---|
| `PREREGISTRATION.md` | written 2026-09-20T23:38:55Z, before the first run. Names two decisions taken on pilot data, including one that works against the paper's own hypothesis |
| `RESULTS.md` | the analysis, with the departures that would have been tempting named in its section 7 |
| `SEEDS.md` | the seeds, so the assignment can be reproduced |
| `analysis.json`, `pooled_audit.json` | machine-readable results |
| `runs.tar.gz` | the event log of all 144 runs |
| `harness/` | the experiment itself: `run_experiment.py`, `loop.py`, the six tasks, the sandbox, the analysis script, and `verify_seeds.py` |

## Repeating it

```
export ANTHROPIC_API_KEY=...
python3 harness/run_experiment.py --out runs/
python3 harness/analyze.py runs/ > analysis.json
```

The harness finds the auditor module at `../module` by default. Set `AI_WATCHBIRD_MODULE_DIR` if you
keep it elsewhere. Expect a cost near $3.47 at the prices of September 2026.

## If you repeat it, change something

The design's value is that it is cheap enough to run against a system that is not this one. The
questions it leaves open are named in the paper: it used one model, one stage, six small tasks, and
a loop that repaired 94.9% of the planted defects, which left too few counterfeit victories for the
negative control to have anything to catch. A system with weaker critics, harder tasks or a higher
base rate of false victories would test that rule properly. So would a fourth arm that varies the
partial-work rule instead of leaving it on.
