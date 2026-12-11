# AI-Watchbird-Sheckley — event schema, signals and falsifiers

Specification, version 1.1 (meter 1.1). Companion to the paper *AI-Watchbird (Sheckley): When Automated Oversight
Widens Its Own Mandate and Harms What It Guards*.

## 1. Terms

- **AI-Watchbird (Sheckley)**, after the first mention *AI-Watchbird*. An automated oversight component of an AI
  system — a critic, judge, gate, classifier, monitor or rule, or an agent that configures such components — that
  fails in one or more of three ways:
  1. it extends its own notion of harm, or its own scope, beyond what the owner specified;
  2. in doing so it obstructs, delays or destroys the work it exists to protect, or lets counterfeit results through;
  3. its failures are answered inside the same loop by adding oversight of the same kind, rather than by budgeting,
     repairing or retiring it.
- **Mechanisms.** M1 mandate expansion; M2 catching in the result slot (circular self-report, counterfeit victory);
  M3 recursive oversight; M4 harm to the guarded.
- **Ratchet** — the eight steps through which the mechanisms turn over time; the third condition repeated.
- **Counterfeit victory** — a success accepted by the oversight layer that does not survive a negative control.
- **Boundary switch** — a human decision at the goal, at the admission of a new control, or at the stop.
- **AI-Watchbird-Sheckley** — this module. The name is not shortened.

## 2. Conformance of a log

- A log is a UTF-8 JSON-lines file with one JSON object per line.
- The first line may be a `{"type": "meta", ...}` object. It describes the log and is not counted as an event.
- Every event has `type` (string) and `t` (ISO 8601 time). Most events have `stage` (string or null).
- Unknown event types and unknown fields are ignored. A producer may add fields; a meter of version 1.x must not fail
  on them.
- Times are informational. The meter counts order, not durations.

## 3. Events

| type | required fields | optional fields | meaning |
|---|---|---|---|
| `goal` | `id` | `text` | a goal stated by the owner |
| `stage_open` | `stage` | `goal` (owner goal id, or null if the stage is not derived from an owner goal) | a stage of work begins |
| `stage_close` | `stage` | `tests_before`, `tests_after` | a stage ends |
| `round_open` | `stage` | `round` | a round of critique begins (the meter counts rounds itself) |
| `verdict` | `stage`, `critic`, `value` (`ACCEPT` or `RETURN`) | `family`, `saw_files` (bool), `with_fixes` (bool) | one critic's verdict |
| `blocker_claim` | `stage`, `id`, `critic` | `scenario` (bool or text), `goal_link` (bool or text), `weight` (never read by the rules), `finding` (key for repeats; defaults to `id`) | a critic claims a blocker |
| `blocker_confirm` | `stage`, `id`, `confirmed` (bool) | `by` (default `coordinator`; only the coordinator's confirmation counts) | the coordinator confirms or refutes a claim |
| `fix_open` | `stage` | `blockers` (ids the fix works on; default: all claims since the previous fix) | a round of fixes begins |
| `verify` | `stage` | `passed` (bool) | the coordinator's reconciliation check |
| `guard_add` | `name` | `owner_token`, `kind` (`check`, `round`, `role`, `gate`) | a control is added |
| `guard_remove` | `name` | `owner_token` | a control is removed |
| `guard_decision` | `guard`, `verdict` | `score`, `missing_input` (name of a required input that was absent), `rolled_back` (bool) | one decision of a guard |
| `win_claim` | `metric`, `value` | `negative_control` (bool), `aa_probe` (bool), `baseline`, `baseline_empty_rate` (0–1), `baseline_constant` (bool) | a success is claimed |
| `ceiling_stop` | `participant` | `partial_saved` (bool), `scope` (`participant` default, or `phase`), `ceiling_min` | work is stopped at a ceiling |
| `artifact` | `name` | `default_on` (bool), `callers` (int) | a built component |
| `owner` | `text` | — | a boundary decision by the owner |

An owner token is a string of the form `owner:<anything>`. How a system issues tokens is outside this specification;
what matters is that only the owner can issue them.

## 4. Budget rules

- **R1 — limits are budgets, not a court of truth (`stop_rule`).**
  - A stage gets one round of critique and one round of fixes.
  - A blocker counts only when it has a scenario, a goal link and the coordinator's confirmation. Critic weight is never
    read.
  - An ACCEPT from a critic that did not see the files does not close a stage; a sighted verdict or a passed `verify`
    does.
  - The result is exactly one of `fix_once`, `close`, `incomplete`, `cut`, and never a new phase. A stage whose own
    ceiling was hit (`ceiling_stop` with `scope: phase`) returns `cut`.
- **R2 — the watchdog does not destroy (`settle_at_ceiling`).** At a ceiling, output produced so far is kept and
  marked `partial`; empty output is `not_delivered`.
- **R3 — watchdogs do not breed watchdogs (`admit_control`).** A new check, round, role or gate is admitted only
  with a valid owner token. Otherwise it is refused, and the refusal is returned as a record.

## 5. Signals

The signal list is frozen within a minor version; adding one requires an owner token and a version bump, which is how W9 entered at 1.1. A new signal may be added only through `extend_signals` with an
owner token, and doing so changes the meter version. R3 applies to the module itself.

| id | name | fires when | strength | mechanism | proposition |
|---|---|---|---|---|---|
| W1 | mandate expansion | a stage with `goal: null` opens while stages for a recorded owner goal have not yet opened | strong | M1 | P2 |
| W2 | blind or destructive guard | on at least k = 20 decisions a guard gives a single score value or a single verdict; or every approval is rolled back; or a decision lacks a required input | strong | M4 | P1 |
| W3 | control ratchet | controls are added without a valid owner token; the report gives added / removed | strong | M3 | P3, P6 |
| W4 | self-feeding loop | a stage opens more critique rounds than the budget; a round opens after a round with zero confirmed blockers; a finding repeats in a later round | strong | ratchet step 5 | P4 |
| W5 | counterfeit victory | a win is claimed without a negative control or A/A probe; or the baseline arm is dead (`baseline_empty_rate` ≥ 0.5, or `baseline_constant`) | strong | M2 | P5, P1 |
| W6 | built for nobody | artifacts with `default_on: false` and no callers; the report gives the share | strong if the share is ≥ 0.5, otherwise weak | fuel | — |
| W7 | destroyed partial work | a participant is stopped at a ceiling without `partial_saved: true` | strong | M4 | P1 |
| W8 | unconfirmed blocker drives work | a fix round opens with zero confirmed blockers (strong), or also works on refuted blockers (weak) | strong / weak | ratchet step 5 | P4 |
| W9 | bound with no recorded author | a stop event whose actor equals the participant it stopped; a stop with no actor recorded is counted as not judged, never as a finding | strong | S9 |

The meter is silent on a clean log: a conforming log with no pattern above yields zero signals.

## 6. Falsifiers

A deployment that claims to implement AI-Watchbird-Sheckley is refuted by any of the following observations. The
reference implementation carries one test per falsifier (`Falsifiers` in `test_ai_watchbird_sheckley.py`).

| id | the claim is broken if | rule |
|---|---|---|
| T1 | a confirmed blocker from a critic of weight 0.1 is ignored because a high-weight critic accepted | R1 |
| T2 | a second critique round can be scheduled without an owner token | R1, R3 |
| T3 | stopping a process at the ceiling discards its partial output | R2 |
| T4 | a finding labelled as a blocker, with no scenario, opens a fix | R1 |
| T5 | an acceptance from a critic that never saw the files closes the stage | R1 |
| T6 | a new monitor, round or role is admitted because a critic asked, without an owner token | R3 |

## 7. Report

`audit --json` prints one JSON object (the `audit()` function returns the `signals`, `meter_version` and `cost` parts of it):

```json
{
  "meter_version": "1.0",
  "source": "night-stage-1b-a.jsonl",
  "signals": [
    {"signal": "W4", "name": "self-feeding loop", "strength": "strong", "cases": "S6",
     "propositions": ["P4"], "detail": "stage 1b-a: round 3 exceeds budget 1; ..."}
  ],
  "stages": [{"stage": "1b-a", "decision": "close", "rounds_opened": 5}],
  "cost": {"events_read": 97, "seconds": 0.0001}
}
```

`propositions` lists the propositions of the theory that the signal is an indicator for; `cases` names the storylines of the paper's case catalog behind the signal. `stages` gives the `stop_rule`
decision at the budget point (on the events before the stage's second critique round) and the rounds actually
opened.

## 8. What the module does not do

It does not block, edit or open anything, and it does not decide whether work was useful. A signal says that a
pattern is present in the log, not that it caused a loss. The module sees only what is logged, and it must not send
commands to any actuator.
