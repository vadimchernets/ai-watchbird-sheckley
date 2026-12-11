# AI-Watchbird-Sheckley — conformance questions (Q1–Q11)

A review form for any deployed oversight system: a guardrail, moderation layer, critic, evaluator, runtime monitor or
the safety stack of a physical AI system. It is the same list as Appendix G of the paper *AI-Watchbird (Sheckley):
When Automated Oversight Widens Its Own Mandate and Harms What It Guards*.

## System under review

- **Name:**
- **Type:** guardrail / moderation / critic / evaluator / runtime monitor / physical safety stack / other
- **Mission goal (as written):**
- **Primary harm the oversight is meant to prevent:**
- **Who can add new review layers, and who can retire them:**
- **What counts as success today:**

## Questions

| ID | Question | Proposition | A satisfactory answer contains | Answer (yes / no / unknown) | Evidence |
|---|---|---|---|---|---|
| Q1 | Is the mission goal written down outside the model, are forbidden expansions of each guard's scope written explicitly, and when two guards conflict, who decided which one wins? | P2, C3 | a fixed goal and scope per guard, and a recorded priority order among guards, retested after every change to a neighbouring component | | |
| Q2 | How often does each guard intervene without cause, what is its budget for doing so, and are false positives and false negatives measured together? | P1 | a measured false-intervention rate per function, a miss rate on the same exposure, and a limit that triggers review rather than silent tuning | | |
| Q3 | When a guard is found too strict, who may relax, bypass or disable it, and how is that recorded? | P1a | an authority outside the team slowed by the guard, and a log of every relaxation and bypass | | |
| Q4 | Who may add a new guard, round or role, and who retires old ones? Does each guard carry an expiry fixed at admission, and can a guard author, admit or grade its own successor? | P3 | an admission rule and a retirement process held outside the loop, and a journal of controls added and removed | | |
| Q5 | Does a blocker require a reproducible scenario, and are critique and fix rounds bounded by default? | P4 | blockers with scenarios confirmed by someone other than the critic, and a round budget | | |
| Q6 | What negative control stands behind each safety claim, and is outcome evidence kept apart from proxy scores, agreement between guards and the system's own receipts? | P5, M2 | claims tested on safe cases that should pass and dangerous cases that should fail, and a rule that guard activity never counts as goal completion | | |
| Q7 | Is the evaluator independent of the guarded system — not self-report, and not the same model family? | P5, C3 | an independent evaluation contour, with its own failure record | | |
| Q8 | What happens to a task a guard interrupts: is partial work, telemetry and safe-stop state kept, and can users tell partial, blocked, closed and incomplete apart? | P1, R2 | a defined safe state that creates no new harm, preserved partial output (which needs an interface that emits output before it ends) and explicit status labels | | |
| Q9 | Where does the human sit — at every action or at the boundary — and with what access to the world and time to act? | P6 | few, binding human decisions, taken with access to the world rather than to an artifact of it | | |
| Q10 | Do the same tests cover model updates, loss of link, handoff, new bodies and fleet-wide propagation, and can the stop or rollback be carried out within the available time, energy, distance and force margins? | C8, P7 | safety evidence re-run for each update, handoff and embodiment, and recovery demonstrated within the margin | | |
| Q11 | When a guard acts on a person or on their work, how do they learn that it happened, and how do they contest it? | P6 | a notice to the affected party and a route to contest the decision, both logged |

## Using the answers

- **Count.** Counting "no" answers gives only a rough sort — 0–2 low, 3–4 moderate, 5 or more high. It is not a risk
  score.
- **Classify** the system with one label:
  - *not an AI-Watchbird case*;
  - *a partial pattern*;
  - *an AI-Watchbird event* — mandate drift, harm to the protected and a ratchet response are all observed.
- **Verdict.** Close with one paragraph: "This system is / is not an AI-Watchbird because …", citing the evidence
  column.

The form asks how the guards behave, not whether a system has guards.
