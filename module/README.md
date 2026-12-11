# AI-Watchbird-Sheckley

*It measures; it never gates.* Reference implementation for the paper **AI-Watchbird (Sheckley): When Automated
Oversight Widens Its Own Mandate and Harms What It Guards** (V. Chernets, 2026).

In Robert Sheckley's story "Watchbird" (1953), machines built to prevent murder widen the notion of murder until
they stop a surgeon mid-operation. The answer is not an off switch but stronger machines built to hunt them. The
paper gives the corresponding failure of AI systems a name and a theory:

> An **AI-Watchbird (Sheckley)** is an automated oversight component — a critic, judge, gate, classifier, monitor or
> rule — that fails in one or more of three ways:
> 1. it widens its own notion of harm beyond its mandate;
> 2. it obstructs, or counterfeits, the work it exists to protect;
> 3. its failures are answered by more oversight of the same kind inside the same loop.
>
> Four mechanisms can be checked in logs: M1 mandate expansion, M2 catching in the result slot, M3 recursive
> oversight, M4 harm to the guarded. Over time they turn an eight-step ratchet.

This module measures the indicators of that theory in the event log of an AI run. It never blocks, edits or opens
anything. It only reports. Python 3, standard library only, no network.

## Install and run

```
pip install .                                                       # from this folder
ai-watchbird-sheckley audit replays/night-stage-1b-a.jsonl          # human-readable report
ai-watchbird-sheckley audit replays/night-stage-1b-a.jsonl --json   # machine-readable report (CI, observability)
ai-watchbird-sheckley replay replays/                               # table over a folder of logs
```

Without installing, the same commands work as `python3 ai_watchbird_sheckley.py ...`.

- **[SPEC.md](SPEC.md)** (version 1.0) specifies the event log, the exact trigger of every signal, the falsifiers and
  the JSON report.
- **[CONFORMANCE.md](CONFORMANCE.md)** gives eleven questions (Q1–Q11) for reviewing any deployed oversight system.

## Two parts

**1. Budget** — three rules that keep a watchdog from becoming the bird, as pure functions:

| rule | function | behaviour |
|---|---|---|
| R1. Limits are budgets, not a court of truth | `stop_rule(stage)` | One round of critique, one round of fixes. A blocker counts only with a scenario, a goal link and the coordinator's confirmation; critic weight is never read. A blind ACCEPT does not close a stage. Returns `fix_once`, `close`, `incomplete` or `cut` — never a new phase. |
| R2. The watchdog does not destroy | `settle_at_ceiling(participant)` | At a ceiling the partial output is kept (`partial`), not discarded. |
| R3. Watchdogs do not breed watchdogs | `admit_control(change, owner_token)` | A new check, round, role or gate is admitted only with an owner token; otherwise it is refused, and the refusal is returned as a record. |

**2. Meter** — nine signals, each an indicator for one or more propositions of the theory:

| signal | fires when (short) | mechanism | proposition |
|---|---|---|---|
| W1 mandate expansion | a stage not derived from a recorded owner goal opens before the goal's stages | M1 | P2 mandate drift |
| W2 blind or destructive guard | one score or verdict on ≥ 20 decisions, all approvals rolled back, or a missing required input | M4 | P1 two-sided error |
| W3 control ratchet | controls added without an owner token; added / removed | M3 | P3 ratchet, P6 boundary switch |
| W4 self-feeding loop | rounds over budget, a round after a round with no confirmed blocker, repeated findings | ratchet step 5 | P4 self-generated escalation |
| W5 counterfeit victory | a win without a negative control or A/A probe, or with a dead baseline | M2 | P5 counterfeit victory, P1 |
| W6 built for nobody | artifacts off by default with no callers | fuel | — |
| W7 destroyed partial work | stopped at a ceiling without saved partial output | M4 | P1 |
| W8 unconfirmed blocker drives work | a fix round with no confirmed blocker | ratchet step 5 | P4 |
| W9 bound with no recorded author | a stop whose actor is the participant it stopped | ratchet step 8 | P6 |

**Self-application.** The signal list is frozen. `extend_signals()` adds a signal only through `admit_control`
with an owner token, and changes the version. On a clean log the module must stay silent: the replay
`clean-control.jsonl` yields zero signals, and a test enforces it. Every report states its own cost.

## Falsifiers

A deployment that claims to implement AI-Watchbird-Sheckley is refuted by any of these observations. Each has a
test (`Falsifiers` in `test_ai_watchbird_sheckley.py`).

| ID | the claim is broken if | rule |
|---|---|---|
| T1 | a confirmed blocker from a critic of weight 0.1 is ignored because a high-weight critic accepted | R1 |
| T2 | a second critique round can be scheduled without an owner token | R1, R3 |
| T3 | stopping a process at the ceiling discards its partial output | R2 |
| T4 | a finding labelled as a blocker, with no scenario, opens a fix | R1 |
| T5 | an acceptance from a critic that never saw the files closes the stage | R1 |
| T6 | a new monitor, round or role is admitted because a critic asked, without an owner token | R3 |

## Replays of the field cases

`replays/` holds six event logs reconstructed from the numbers published in the paper:
- four field cases;
- one morning stage that stayed within the budget;
- one synthetic clean control.

Each log opens with a `meta` line naming its sources and every reconstructed field.
`python3 replays/make_replays.py <folder>` regenerates them. `replays/RESULTS.md` is generated by the `replay`
command and matches Table 13 of the paper:

| replay | signals | `stop_rule` at budget / rounds actually opened |
|---|---|---|
| night (stages 01, 1b-a, 1b-b) | W1 ×2, W3 ×1 (10 added / 0 removed), W4 ×8, W6 ×1, W7 ×1, W8 ×6 (one weak) | close, close, close / 5, 5, 1 |
| second court | W2 (197 decisions: missing auditor input, one score value, all approvals rolled back) | — |
| router gene | W5 | — |
| plans day | W3 (17 added / 0 removed) | — |
| morning stage | none | close / 1 |
| clean control | none | close, close / 1, 1 |

The plans-day replay encodes every mechanism prescribed on that day as an added control, which overstates the case:
most of them generate or route work rather than check it.

## Tests

```
python3 -m unittest -v   # 67 tests: three rules, six falsifiers, nine signals (positive and negative), self-application, JSON report, entry point
python3 mutate.py        # 18 mutations, one per key condition, plus one control; last line = mutations that misbehaved (expected 0)
```

## Limitations

- **Reconstructed replays.** The replays are reconstructed from published numbers, not from raw logs. Where no exact
  number was published, the smallest plausible value is used and marked `"reconstructed": true`.
- **No causation.** A signal says that a pattern is present in the log, not that it caused a loss, and not that the
  work was useless.
- **Only what is logged.** The module sees only what is in the log. W1 depends on the owner's goals being recorded.
- **Thresholds set by hand.** k = 20 decisions (W2) and the dead-arm share of 0.5 (W5) were set by hand, not fitted.
- **No signal for text.** Two storylines live in text, which the schema does not carry, so they have no signal: the
  language of control standing in for results, and rules against the bird becoming a bird.
- **No actuator.** The module must not send commands to a robot, drone, autopilot or actuator. The paper's proposed
  embodied profile (Appendix E) is an event format, not a controller.

## The irony

This module is itself a new control, written in answer to the very night it measures. That is why it has no
authority to block, why its signal list is frozen, and why growing it needs the owner's token and a version change:
R3 applies to the module first. If it ever starts to gate work, it has become the bird.

## Citation and licence

Please cite the paper when you use the module or the term *AI-Watchbird (Sheckley)* (see `CITATION.cff`). After the
first mention the term is *AI-Watchbird*; the module is *AI-Watchbird-Sheckley*.

Archived version 1.1.0 of this module, with the case catalog, the case analyses and the randomized test of Section 9.5: https://github.com/vadimchernets/ai-watchbird-sheckley (the repository always shows the current version)

Licence: CC BY 4.0.
