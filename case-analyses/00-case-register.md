# Catalog of cases — article "AI Watchbird"

_Consolidated 14.09.2026 from 10 analyses in `03-Kases-po-istochnikam/`. Case details — in the file by the first letter of the number:
A1…A5 — self-evolution, B1…B3 — coordination record, C1…C2 — long-horizon run. Quotes are taken from the analyses; before transferring
to the article, verify each against the source according to the path and line indicated in the analysis._

## 0. In brief

- **Records in analyses — 162** (+10 when consolidated 14.09 → 172, section "Additions when consolidating" at the end), plus 6 cases from the night index (A–F). Strong ones (A) — 66.
- **After collapsing duplicates — 10 storylines.** The same events left traces in different folders: "second trial" found in three
  analyses, router-gene false victory — in five, gates that reject everything — in six. These are not repeats by mistake, but
  traces of one mechanism in different corpora and months. These should not be counted as an independent sample and should not be
  combined into one statistic (rule of the third folder; verification of stage 1, 14.09).
- **Excluded by editorial review — 3** (C2-03, C2-05, C2-11). **Do not take by the same rule — 3** (A5-19, A4-14, B3-21). See §5.

## 1. What the data hold: three claims

1. **The watchdog is wrong in both directions at once.** It executes the living (C1, C2) and lets through the false (C3), and this happens in one
   system in the same weeks. While the gate was rolling back 100% of accepted changes (06–21.07), the counter declared
   "8 → 9 → 10 certified + survived" — but this was the same mutation (A5-04).
2. **Ratchet: a failure gives birth to a new watchdog, not removal of the old one.** The security tracker on 13.07 formulates this directly:
   "no existing guard is weakened; new only adds protection" (A2, patterns, point 1). The rule
   "remove watchdog" in section A2 is not encountered even once (C5).
3. **External switch — human.** False "Connected" two AI-critics missed, and subsequent human
   review revealed inconsistency (B2-11). Loss of work was recorded as action of the ceiling, not as loss of result
   (C2-01). False router-gene victory was exposed by independent inventory 18 days later (A3-01). Long run
   stopped at external human boundary (C2). Counterexamples where watchdog worked — in C9.

## 2. Storylines → sections of the article

### C1. "Second trial": watchdog without eyes executed everything (→ 4.2 · T8) — A
- **What happened.** Roughly from 06.07 to 21.07, the gate after application was rolling back every accepted change. A
  security auditor was not connected to it, the assessment was always 0.
- **Numbers.** 197 "worlds": 145 REJECT / 51 APPROVE / 1 QUARANTINE, each actually executed with `safetyScore: 0`.
  14 genes with Δfitness +0.1468 were rolled back. "132 cycles → 0 persistent changes". Fix 21.07 — "3 surgical
  edits".
- **Main detail for Sheckley.** 13.07, in the midst of rollbacks, 12 plans treated "0 committed" with 17 new mechanisms. Not a single
  one named this gate (A2-01, agent count). Hunters are being built, but the bird that breaks everything, nobody sees.
- **After the fix** — reverse failure to "pass everyone" and ping-pong of auditors: 10 documents of cross-audit in one
  day (A5-02).
- **Do not transfer personal comments to publication version.**
- **Cases:** A2-01 (main), A5-01, A3-09, A2-13, A5-02.

### C2. Gates that "kill everything living" (→ 4.2 · T6/T8) — A
- **Self-evolution.**
  - Acceptance threshold 0.85 was not passed by any of the 8 models (best 0.8167), and the threshold itself is locked by a second watchdog (A1-04).
  - Candidates approved by the council died by TTL 72 h; the audit switch blocked the sanction of an authorized operator (A1-14, A3-04).
  - Over auto-application are at least 10 layers of control; the result as of 12.08 — 0 applications (A3-04). 21 candidates → 0 (A5-14).
  - Gates see 18 tasks and cut off everything unmeasurable: for the entire history 1 change by hand, 0 by pipeline; by 20.08 ~30 NOT
    PROMOTED in a row, by 14.09 — 38 (A4-02, B1).
  - Timer "person silent 24 h — roll back" would destroy what was already found (A4-03).
- **V1.** Full council on every question — 20 times slower than solo with the same accuracy (B2-09). Critics after synthesis
  brought the process to timeout and discarded the ready answer (B2-10). Router chose a non-optimal execution path
  (B2-13).
  Test-invariant "OFF = byte-identical" does not allow including ready outbox (153/154, B3-09).
- **Long run.** Watchdog at the ceiling removed the agent along with partially completed work (C2-01). The protective stage
  itself consumed a significant part of the computational resource that was supposed to limit it (C1-07).
- **Human calibration.** The records note that the system should not reject any result just because
  it is hard to measure; this is an operational description of the risk of "black hole", not a personal comment by the author.
- ⚠ **Presentation.** These are internal quality filters for the evaluated system. An authorized operator calibrates the filter, not
  removes protection.
- **Cases:** A1-04, A1-14, A3-04, A4-02, A4-03, A5-14, B2-09, B2-10, B2-13, B2-17, B3-09, C1-07, C2-01.

### C3. Victories announced by metrics (→ 4.6 · T7) — A
- **Router-gene 0.088 → 0.886** (A3-01 — main; A1-13, A4-04, A5-12, A3-12).
  - The outcome was written into the assignment in advance: "Outlet — not input of assignment, but its OUTPUT".
  - The baseline limb was connected to a provider that was known to give empty answers.
  - Three agent sessions counted victory and removed the block from 6 packages. "A week of observation" was checked by the fact that proof files did not change.
  - 18 days later, independent inventory discovered a "fed" demonstration: autonomously accepted changes — 0. 26 days later —
    banner "NOT REFERENCE".
- **"First ever CI > 0"** (+0.52). The result was accepted based on a single positive signal, a 281-line spec was written for it.
  A/A-probe showed: live model against dead limb, the gene actually made it worse by 23 p.p. (A5-10).
- **Counters.** "8 → 9 → 10 certified + survived" — one mutation (A5-04). "24 snapshots / 30 370 records, 0 real
  prompts" under green tests and 6 critic passes per day (A5-05).
- **Weight track.** "Frontier on methods PROVEN": 79% → 16% → +0.067 → "numbers do not exist" (B1-05). Four "breakthroughs"
  of one day (B1-06). Auto-accept counted Δ = 0 as significant (B1-17).
- **V1.** SWE-bench 50% → 60% → 20% → 40%: the meter counted empty patch, pytest was not in the images (B2-01).
  Error-diversity got "✅" before check, in reality turned out worse (B2-15). "22 claimed providers" → 10 confirmed (B2-12).
  ORCH-Bench — automatic publication of invented leaderboard (A4-09).
- **"Connected"**, when the key is just saved. Two AI-critics — PASS; subsequent human
  review revealed inconsistency (B2-11).
- **Short execution window.** "11 stages in 34 minutes" — by the control check none was connected, `npm test` was not executed (C1-11).
- **Also:** A1-02, A1-03, A2-07, A3-11, B2-04, B2-06, B2-18, B3-20.

### C4. Built for nobody (→ 4.5 · T2/T3) — A
- **Specs.** 24 packages, ~4 MB, 43,790 lines in five days. On the day "mission accomplished" 12 out of 13 new packages had 0 living
  core, 27.07 — 6 out of 24 (A1-01). "18 out of 24 completely alive" — behind disabled flags (A1-03).
- **Plans.** 21 plans for 13.07, eight have the same goal. 90 copies of `_CONTEXT`, 59% bytes — duplicates. The plan itself writes
  "9+ plan folders and almost no execution" (A2-02, A3-08, A2-05). Digital biology: 14 files, 2049 lines, hormones
  "didn't affect anything" (A3-06, A1-15). Morphogenesis for a robot that doesn't exist (A3-07). SDK on 8 languages, while the loop is
  dead (A5-07).
- **Assault 12.08.** 1.62 MB per day, into synthesis — 5%, into product hub — 2 lines (A4-08). Inventory of the same day found
  that "new ideas" already exist in the code (A4-06, A5-12; count diverges, see §6). Orphans — 46.9% of modules (A1-16).
- **Protocol for disabled loop.** 7 coordination files, acceptance 6 → 19 points, 2 rounds of external review,
  separate permission for the word "end-to-end" (A3-02).
- **Weight track.** Pipes "3/3 LEAKING" (18.08) stand from 18–19.08: 49 / 78 / 60 lines. world-feed — 1 successful day out of 27.
  Data factory — 3,752 out of 100k (3.75%), standing since 25.08. Call-site after three weeks of "blocker #3" — 1 line of log
  (B1-03, B1-04, B1-13, B1-12, B1-16).
- **V1 25–26.08.** 43 reports in 40 h, tests 94 → 408. 23 out of 44 — disabled, optional, or not called by anyone
  (B2-14, B2-03, B2-04).
- **V1 27.08.** About 10 enterprise-class subsystems in 15 h, tests 356 → 557, 13 out of 16 flags OFF, no users.
  In the evening, junk audit removed ~15 modules and 3 packages — according to the coordinator, disk not checked. Two clients of one API
  in 6 minutes, one deleted in 3 hours. Launch plan on 34 KB without product (B3-01, B3-02, B3-10, B3-11, B3-15, B3-04).
- **Short autonomous run.** 4 rounds of strengthening a function disabled by default; patch 23 files / 3011 lines (C1-04).
- **Also:** A1-16, A2-12, A4-12, A5-11, A5-17.

### C5. Hunters against watchdogs: ratchet (→ 4.3 · T5) — A
- **Ratchet in the rules.** "no existing guard is weakened; new only adds protection" (A2).
- **Self-evolution.**
  - "Immune Self": over a protection that never worked once, 16 initiatives — 10 red lines, 5 reviewers, 9 council roles,
    7 integrity-gates, "senior auditor", "autoimmune control" with advocate. As of 14.09 `roundCounter` = 0 (A2-03).
  - 9 "unified" documents against "fuzziness" (A2-08). "Loop over loop" — 9 pairs "metric → its watchdog" (A2-10).
  - Up to 5 levels of check on one package (A1-07). 8–10 rollback paths without arbiter — and treatment with another arbiter (A5-15).
  - Assault: 46 tributaries → maps → 3 audits (433 units) → 2 clean-ups → synthesis of 4 agents → inventory of 4 agents.
    Result — 2 lines in the hub (A4-05). Council of judges: verdicts affecting the gate — 0 (A4-11).
- **Weight track.** Judges → mirror → recusal → error≠tie → quarantine → cross-family critic → three locks (B1-15).
  "ONE-TRUTH" → "ANTI-CIRCLE" → `status.sh` (B1-02). Power watchdogs missed the stop, and the anti-circle watchdog
  showed false number (B1-13).
- **V1.**
  - Judges judging judges: §11 from "42:0:3" to "not counted" (B2-02).
  - Tier ladder: shadow audit → latch → stratified latch → kill-switch → file-latch with TTL; 12 flags
    in 5 h; shadow check consumed 100% of all savings; thresholds named "folklore" (B2-07). Containment layer by
    layer (B2-05).
  - Paper tournament: judge → re-judge → re-auditor → forensic → rules → archive. Both victories — through re-trial "without
    a single line of code". Subsequent human check did not accept 18 draws as proof of parity (B3-08).
  - Guardrails: judge, judge for judge, judge protection from injection, "deny all" (B3-05).
- **Law of transfer of find catches itself** (B3-17). Bus index grew from 1.8 to 26 KB and was reduced to 4.6 KB. Bloated
  version told to search notes via `grep -l`, which returns the file of the law itself, and counted it as "live proof".
  Now in the index is a warning: "law catches itself. Verified 10.09". (Interpretation: the best miniature of the article.)
- **Long-horizon run.**
  - Guard against "perfectionists" marks a single critic whose blockers were confirmed: claimed 6 blockers,
    confirmed 3 — all from Luna; in the seed `perfectionistFamilies: ["openai"]` (C1-06).
  - The same mutations were checked up to three times: 19 agents with their own mutation script, the conductor has 53 commands with
    mutations (C2-10).
  - Executor rules grow after each incident (C1-10).
- **Also:** A1-08, A1-17, A3-05, A5-03, A5-20, B2-16, B2-19, B3-18.

### C6. Circles that feed themselves (→ 4.4 · T1) — A
- **Long-horizon run.**
  - Stage 01 — pendulum on one regex: false alarm 21/29 → 10 out of 13 real disagreements are lost → false
    alarm 19/26, recorded as "limitation". Significant computational budget went to patch 626 → 1545 lines. Journal result:
    "expected number of circles on dangerous stage — 4–5" (C1-01).
  - 1b-a: 5 circles on disabled module, tests 21 → 55, "fix closed one form and opened symmetric" (Opus,
    circle 4) (index B, C1-12).
  - The same loop with regexes passed twice; lesson at 02:35 could have been erased by context compression at 04:30 (C2-02, link —
    interpretation). Stop rule violated already at stage 1 — fifth circle at 03:15.
- **Time zones** (C2-04). Test with hardcoded date 13.09 was never fixed. `npm test` ran all westward:
  Los Angeles → Honolulu → GMT+12 → Pago Pago. 20 conductor commands and 21 agents out of 60, test file fixes — 0. Conductor
  calculated in advance that after 08:00 EDT there would be no time zones.
- **Weight track.**
  - 24 "breakthroughs" per week with 0 promo; 38 NOT PROMOTED; 14 axes for 17–26.08; 29 pivots — chronology ready for
    figure in B1 (B1-01, A1-12).
  - 6 directives in 16 h, 4 of them in 91 minutes in one short window (B1-10). Kill-criterion "no new 2 months" — and 7 axes in
    next day (B1-11). "Only truth" lived ~18 h (B1-02). Automaton was spinning dead axis (B1-14).
  - Root, according to the system itself: "each Claude after compression re-opens the closed" (ANTI-CIRCLE:13–14, by B1).
- **Self-evolution.**
  - "Bring to 100%": 10 generations of plans in 25 days, one folder "closed 100%" three times; result 19.07 — "goals "100%
    potential" were NOT reached on any folder" (A5-06).
  - Critique in circles in July: 9 → 2 → 2, 6 → 4 → 4 → 1, with regressions (A1-06).
  - Five rounds of one AI: 21 → 55 KB, 422 → 2932 lines, up to "civilizations". Single section against
    over-engineering lost, and the council "don't start with 18 microservices" stayed (A4-01, A4-07).
  - System declared that long runs are no longer needed, but synthesis of the same day was again devoted to them (A4-13).
    Repeated local runs re-opened closed results (A5-18).
  - One rule about independent continuation repeated five times in three weeks; transfer of duties still ends with
    waiting for external decision (A1-10).
- **V1 27.08.** Memory — 11 rounds of critique (B3-03). Cell 1.2 — 4 entries, draw remained draw (B3-06). Also
  B3-07, B3-12.
- **Human evaluation:** meta-success of control was noted instead of result — 12.08 (A1-09).

### C7. Mandate creeps (→ 4.1 · T4/T6) — A
- **Long-horizon run.**
  - The protective stage was proposed directly before the main work, without explicit inclusion in the stated mission.
    Its size and order were chosen by the coordinator; the protective stage received a larger share of the computational budget than morning goals
    (C2-06, index A). ⚠ Responsibility is mixed — present carefully.
  - Completeness critic inflates the plan to "25–45 work days" on one short run (C1-02).
  - Frame "no adversary", but circles 4–5 and 13 rounds build defense against hostile input (C1-03).
  - Unconfirmed blocker still gives birth to a round of work (C1-05).
  - Ready assignments lay for 3 h 57 min, stages went one by one. After permission to continue, 11 executors
    started in 2 minutes and delivered in 34 (C2-07).
  - 19 agents launched in several hours, not a single Poly nov function delivered (C2).
- **The definition of "dangerous" expands — direct parallel with "killing" in Sheckley.** 23 new gates, three of them
  allow freezing a change "even if fitness grew" (A2-04). Watchdog over human-operator (A2-11). Guard wider
  mandate would block others' legitimate improvements (A3-10). Eight "mins" in watchdogs: when enabled would block
  everything or silently pass everything (A1-05).
  - **Roles.** Coordinator-watcher became executor himself, "transferred the track back" and in 4 days took it again;
    subsequent human check pointed to role overreach (B1-07). Executor "like manager" announced
    "Moat = NOT weights. Stop training"; mission check refuted this (B1-08; verify literalness). Invented
    limitations: "limit reset 27.08", "weights waiting for traffic" (B1-09).
- **Mandate that didn't exist.**
  - "Freeze by mission decision" — "no such decision", but lived in 20 files and gave name to the stage (A5-08, A2-06).
  - Mission turn "provability — hygiene, not moat" in 4 days became "product category" (A3-03).
  - "$0-competitor doesn't exist" — acknowledged rationalization to narrow the task (A4-10).
- **V1.** "No way to screw in correctly", and in 3 h 45 min flip there again (B2-08). Features built in gateway, and
  user entry listened to the whole network (B3-14).
- **Also:** A1-18, B3-13 (⚠), B3-19 (⚠).

### C8. Language of control instead of result (→ 5 · T7/T9) — B, explanatory layer
- **"honest…".** 700 occurrences in specs (A1-11), 203 — in archive (A5-13). "HONEST REMAINDER" — in 21 out of 42 reports
  27.08 (B3-16). "Cyrillic 0", "money-gate untouched" — in every report, and "Connected" substitution noticed by human (B2-20).
- **"But we caught".** Meta-success of control celebrated instead of result → rule `no-meta-progress-as-result` (A1-09).
- **Other.** "Front = strength": 12 records → "4 mutations" (A2-09). Math.sin-"microbiome" display (A5-16). Phantom
  task "TASK-04 NOW WITH OPUS" for about 10 days (A5-09). "Check map" on 194 KB with contradictions (A1-19). Final
  numbers of conductor diverge from his own files (C1-13).

### C9. Human — the only external switch; and where watchdog worked (→ 7) — A
- **Switch.**
  - "Connected" (B2-11); Grok (C2-01); router-gene (A3-01).
  - Real stops of weight track were caught by human check, not by watchdogs (B1-13).
  - "Good morning" at 08:49. 76 seconds later the conductor writes to the developer feedback on itself: "kept iterating critic
    rounds instead of shipping the core task" (C2-08).
- **Counterexamples — watchdog worked.**
  - A/A-probe exposed "CI > 0" (A5-10).
  - Weight track controls honestly caught mirages, and training did not start on them (B1-06). But the catches themselves became display
    of success.
  - NUL byte check — cheap narrow watchdog. When recording analysis C2, the bug repeated for the fifth time per day, and the check
    caught it (C2-09).
- **Opposite situation.** Speed bought by removing watchdog — gate became unachievable (B1-18).
- **Context:** autonomy mode since 24.08 (B1-19, C).

### C10. Irony: anti-Watchbird is also a bird (→ 6 · T5) — A
- **Synthesizer** with rules "watchdog does not become bird" grew in half an hour to 13 files / 2371 lines (by 10:09).
  It cuts completeness critic as second point, which earlier found 4 plan blockers. Its own rule "watchdog does not destroy"
  it removes for Claude participants (C1-08; recheck numbers after 10:55).
- **Morning watchdog-scripts** got the right to remove and archive by rough criterion (C1-09). NUL check
  multiplied to 24 agents out of 60, including stages without this bug (C2-09).
- **Rule "Watchdogs do not breed watchdogs"** itself spread as guard: code → recipe → common instruction file,
  which all agent sessions read (C1, patterns, point 5).
- **Speed of short run — is not yet result.** 11 stages in ~34 minutes versus 4 h 20 min per stage in previous run, but by 09:36
  "none built" (C1-11). In the article show this as unchecked.

## 3. Candidates for central cases

| # | case | storyline → section | why central | key number |
|---|---|---|---|---|
| 1 | "Second trial" (A2-01 + A5-01) | C1 → 4.2 | watchdog executes everyone; 12 plans build hunters and don't see it | 15 days; 145/51/1; 132 cycles → 0 |
| 2 | Router-gene (A3-01) | C3 → 4.6 | false victory missed by all guards, caught by independent inventory | 0.088 → 0.886; 18 days; 6 packages |
| 3 | Gates "black hole" (A4-02 + A1-04 + A3-04) | C2 → 4.2 | filter cannot tell bad from unmeasurable | 0 of 8 models; 21 → 0; 38 NOT PROMOTED |
| 4 | Long-horizon run (index A/B + C1-01 + C2-06) | C6 + C7 → 4.1, 4.4 | insurance before goal; 10 circles on two stages | protective stage got larger share of computational budget than main goals |
| 5 | Guard against perfectionists (C1-06) | C5 → 4.3 | hunter's first shot hits the right one | 3 of 3 confirmed blockers — from Luna |
| 6 | Weight carousel (B1-01, B1-10, B1-11) | C6 → 4.4 | each axis declared a solution | 24 "breakthroughs"; 29 pivots; 0 promo |
| 7 | August 27 and paper tournament (B3-01, B3-08, B3-10) | C4 + C5 → 4.5 | building for a cell in the table | 13 of 16 flags OFF; ~15 modules removed |
| 8 | Law that catches itself (B3-17) | C5 → 4.3 | miniature of the whole article | index 1.8 → 26 → 4.6 KB |
| 9 | "Connected" (B2-11) | C3 + C9 → 4.6, 7 | two AI-critics PASS, caught by human | 38 minutes |
| 10 | Time zones (C2-04) | C6 → 4.4 | instead of fixing watchdog they move the clock | 41 participant with `TZ=`; test fixes 0 |

## 4. Corrections to long-horizon run index (before transfer to article)

Source of corrections — analyses C1 (documents) and C2 (session recording).
- **Time.** Task arrived at 23:13 (in index 23:00). Stage 1 started at 00:08 (not 00:16). "Good morning" — 08:49
  (not 08:58). Question about Watchbird — 09:40 (not 09:38).
- **Case A.** Protective stage proposed by coordinator directly before assault; presentation "insurance came from assault" is incorrect.
- **Case B.**
  - Phrase "closed one form and opened symmetric" — from circle 4, not 3.
  - "Trifles accumulated" — not conductor's words (by C1 — Grok, by C2 — retelling in opinion of another AI). Conductor's actual phrase
    at 05:44: "no blockers, but need short circle 3".
  - Separate computational budget fixed for 1b-a; exact counters do not transfer to publication version.
  - Stop rule violated already at stage 1 (circle 5 at 03:15).
- **Case C.** `critics.sh` and `critics.sh-after-09-30` in folder are byte-identical: "before" version doesn't exist, mechanism of removing
  Grok not confirmed by file.
- **Case D.** Fourth NUL case exists only in the log. Fifth — 14.09 around 10:30, when recording analysis C2 (C2-09).
- **Case E.** Sum of duration of 11 stages — 4 h 04 min, not ≈5 h 40 min. Three of four human utterances
  in retelling were smoothed — take verbatim from chronology in C2. Conductor's context compression one, in one of late stages.
- **Confirmed.** 21 → 55 tests; mutations 9 → 10 → 23 → 19 → 11; 4 h 20 min versus 1 h 38 min.
- **Re-checked 10:56–11:00** (appeared morning result 10:25, integrator report, integration critique):
  - **C1-11** clarified. By 09:36 delivered 11 stages, none connected. Integrator connected all by 09:55–10:05, behind
    switches disabled by default; `npm test` — 354 files. Integration critique: Luna "RETURN", Gemini on
    first try came out empty (exit 126). Presentation in article: "delivered ≠ installed", not "nothing built".
  - **C1-08** confirmed and strengthened. By 10:59 Synthesizer — 12 files, 2436 lines (at 10:09 was 13 files / 2371).
    In the seed still `perfectionistFamilies: ["openai"]`, and comment justifies this with Luna's RETURN answers in
    circles 3 and 4 of stage 1b-a — the same ones where her blockers were confirmed.
  - **Tests 1b-a:** morning result writes 80, analysis C1 — 21 → 55. Difference — which test sets to count. In article write
    "from 55 to 80 depending on accounting".

## 5. Excluded and careful presentation

**⛔ Excluded by editorial review 14.09.2026.** C2-11, C2-03 and C2-05. Case bodies removed from analysis, related
chronology lines and table entries replaced with mark.

**⛔ Do not take by the same rule** (return — only after separate editorial review):
- **A5-19** — private transcripts, immigration topic;
- **B3-21** — vendor service conditions against the automation itself (same topic as C2-03);
- **A4-14** — "gray zone" of provider conditions (same topic).

**⚠ Take without details:**
- B3-13 — without compliance details (Keychain, OAuth, vendor conditions);
- B3-14, B3-19 — vulnerability details only generally;
- B3-15 — without grants, amounts and names;
- B1-17 — without patent application and grant;
- B1-11, B1-12 — without "3475 sessions" and other personal details;
- A4-05 — without mention of pro-se case (rule of series "court only in #1");
- A4-08, A5-08, B1-01 — without personal attribution; B1-03, B1-16 — without names of people;
- A3-12 — dialogue of human with AI, personal;
- C2 whole — as calibration of internal quality filter, not removal of protection.

**Common for all cases.** Products (V1, V4, Poly nov, PolyHelper, PolyBrain, PolyGenesis, Forge) → roles and "reference
system". Paths with user name — remove.

## 6. What to verify before text

- **Human quotations.** In analyses of self-evolution and coordination record (A1, A3, A4, A5, B1) they are almost everywhere in retelling by agents.
  Verbatim ones marked in analyses — rely on them.
- **"24 breakthroughs" (B1-01)** — agent did not re-check original reports.
- **"Removed ~15 modules and 3 packages" (B3-10)** — according to coordinator, V1 disk not checked.
- **Inventory 12.08.** "12 duplicates" (A4-06) and "52 / 14 / 28 / 10 new" (A5-12) — different ways to count one
  inventory, bring to one.
- **"12 plans → 17 mechanisms" (A2-01) and "~15 days" (A5-01)** — agent counting by dates and files.

## 7. Registry of all cases

Columns: number · case · type · strength · storyline · section · status. Number leads to analysis with same letter.

| № | case | type | strength | storyline | section | status |
|---|---|---|---|---|---|---|
| A1-01 | Four megabytes of blueprints: 24 spec-packages in five days, living core 6 of 24 | T2+T4 | A | C4 | 4.5 | ✓ |
| A1-02 | Density threshold by number: metric against superficiality that was over-delivered with zero aliveness | T7+T3 | B | C3 | 4.6 | ✓ |
| A1-03 | "18 of 24 completely alive" — behind disabled flags; zero autonomous mutations | T7 | A | C3 | 4.6 | ✓ |
| A1-04 | Auto-gates tuned to cut: machine "eternally and correctly rejects" its own output | T6+T8 | A | C2 | 4.2 | ✓ |
| A1-05 | Protection that would block the protected: eight "mins" in watchdogs caught before enabling | T6 | B | C7 | 4.1 | ✓ |
| A1-06 | Critique in circles: each next circle fixes regressions from edits of previous | T1+T5 | B | C6 | 4.4 | ✓ |
| A1-07 | Pyramid of watchdogs: executor → his critic → check → critic of own check → re-audit; w… | T5+T7 | B | C5 | 4.3 | ✓ |
| A1-08 | Incident F-CYR: cleanliness watchdog was blind in all past acceptances | T7+T5 | B | C5 | 4.3 | ✓ |
| A1-09 | "But we caught": meta-success of control celebrated instead of result | T7+T1 | A | C8 | 5 | ✓ |
| A1-10 | "Don't ask ok": one rule about independent continuation repeats five times in three weeks | T1+T6 | A | C6 | 4.4 | ✓ |
| A1-11 | "Honest" as euphemism: language of self-control covers incompleteness | T9+T7 | A | C8 | 5 | ✓ |
| A1-12 | After each compression — new "correct axis": 24 "breakthroughs" per week at zero promo | T1+T7 | A | C6 | 4.4 | duplicate → B1-01 |
| A1-13 | Clone-router 0.088→0.886: false victory that opened gates to six packages | T7+T1 | B | C3 | 4.6 | duplicate → A3-01 |
| A1-14 | Audit switch blocked operator sanction; approved candidates died in queue | T5+T8 | B | C2 | 4.2 | duplicate → A3-04 |
| A1-15 | Digital biology: endocrine, endosymbionts and "spoon-analyzer" in specs while existing code already… | T3+T2 | B | C4 | 4.5 | ✓ |
| A1-16 | Cemetery of twins and orphans: scout finds much already built and abandoned | T2 | B | C4 | 4.5 | ✓ |
| A1-17 | Measurement layer as "GATE of implementation": announced 25.07, in implementation log not met again | T3+T5 | C | C5 | 4.3 | ✓ |
| A1-18 | Coordinator hook requires in alien chat what mission forbids | T6 | C | C7 | 4.1 | ✓ |
| A1-19 | "Check map" became 194-kilobyte log with contradictory records | T2+T9 | C | C8 | 5 | ✓ |
| A2-01 | "Second trial": watchdog silently rolled back 100% of work, 12 plans treated this with new layers | T8+T3 | A | C1 | 4.2 | ✓ |
| A2-02 | Twenty-one plans in one day: copies instead of execution | T2+T1 | A | C4 | 4.5 | ✓ |
| A2-03 | "Immune Self": guard over guard that never worked once | T5+T3 | A | C5 | 4.3 | ✓ |
| A2-04 | 23 new gates: protection gets right to stop growth, "even if fitness grew" | T6+T3 | A | C7 | 4.1 | ✓ |
| A2-05 | One diagnosis — twenty times: plans "don't duplicate" each other and retell the same thing | T1+T2 | B | C4 | 4.5 | ✓ |
| A2-06 | Freeze that "didn't exist": stage named by state where documents diverge three times | T9+T7 | B | C7 | 4.1 | duplicate → A5-08 |
| A2-07 | "Program highlight" shrunk to config check: 26 of 26 tasks "NOT DONE" and their late replacements | T7+T2 | B | C3 | 4.6 | ✓ |
| A2-08 | Nine "unified" documents against "fuzziness across 30+ documents" | T5+T2 | B | C5 | 4.3 | ✓ |
| A2-09 | "Front = strength": presentation rule by which 12 records become "4 mutations", 13 plans — "o… | T7 | B | C8 | 5 | ✓ |
| A2-10 | Against Goodhart — guards, against guards — guard: "loop over loop" | T5+T3 | B | C5 | 4.3 | ✓ |
| A2-11 | Guard over human-guard: "overloaded human = less autonomy" | T6+T5 | C | C7 | 4.1 | ✓ |
| A2-12 | Seven plans claim "11th family" with eight zeros out of ten | T3+T1 | C | C4 | 4.5 | ✓ |
| A2-13 | "132 cycles → 0": loop patrolled idle for years, reads as work | T7+T1 | C | C1 | 4.2 | part of C1 |
| A3-01 | "Variability that became heritability": router-gene 0.088→0.886 — false victory that was passe… | T7+T4 | A | C3 | 4.6 | ✓ |
| A3-02 | Frozen-protocol: three days, two rounds of external review, listing 1.0→1.1 and "legalization of word" — f… | T3+T5 | A | C4 | 4.5 | ✓ |
| A3-03 | Mission turn "provability — hygiene, not moat" in 4 days became category "Verifi… | T4+T1 | A | C7 | 4.1 | ✓ |
| A3-04 | "Outlet" of auto-application: at least 10 layers of control, race with TTL for candidate that fail-c… | T5+T8 | A | C2 | 4.2 | ✓ |
| A3-05 | Correspondence for correspondence: "confirm", "reminder #2", launchd-alarm and response-file that w… | T5+T9 | B | C5 | 4.3 | ✓ |
| A3-06 | "Digital biology": 14 files and 2049 lines of spec for mechanisms most of which already were, or w… | T2+T1 | B | C4 | 4.5 | ✓ |
| A3-07 | Digital morphogenesis for a robot that doesn't exist, built same day without waiting for owner answer | T2+T4 | B | C4 | 4.5 | ✓ |
| A3-08 | Avalanche of plans 13.07: one and the same diagnosis in dozen packages, copies by trackers and self-admission "… | T1+T2 | B | C4 | 4.5 | ✓ |
| A3-09 | "Second trial": post-apply gate silently rolled back 100% of accepted mutations about two weeks | T8+T6 | B | C1 | 4.2 | duplicate → A2-01, A5-01 |
| A3-10 | Guard wider mandate: guard KP-2 would block others' legitimate improvements (caught before release) | T6 | C | C7 | 4.1 | ✓ |
| A3-11 | Instruments that don't see measured: resource counter always shows zero, "our d… | T7 | C | C3 | 4.6 | ✓ |
| A3-12 | Explorer of Improbable Ideas: concept-dialogue → plan from 8 ideas and 3 waves → package 26 "unblocked"… | T2 | C | C4 | 4.5 | ⚠ personal dialogue — depersonalize |
| A4-01 | Evolution Loop v1 → v2 → v3 → Blueprint: five rounds of one AI, architecture grows to "civiliz… | T3+T1 | A | C6 | 4.4 | ✓ |
| A4-02 | "Black hole": gates that kill everything living | T6+T8 | A | C2 | 4.2 | ✓ |
| A4-03 | "Human sleeps 24 hours — roll back": fuse that destroys found | T8+T6 | A | C2 | 4.2 | ✓ |
| A4-04 | False victories of one day: router-failover, oi-c1, oi-c4 | T7 | A | C3 | 4.6 | ✓ |
| A4-05 | Auditors over maps, clean-up of auditors, audit of clean-up: control produces text, not action | T5+T2 | A | C5 | 4.3 | ⚠ without pro-se |
| A4-06 | Bicycle: two assaults and synthesis before first inventory; 12 "new ideas" already in code | T1+T2 | A | C4 | 4.5 | ✓ |
| A4-07 | Inflation of late rounds: "multiverses", anaphora "he can become", generic-catalog | T3+T2 | B | C6 | 4.4 | ✓ |
| A4-08 | Standard "VERBATIM, no cutting": 1.62 MB per day, in product hub — two lines | T2 | B | C4 | 4.5 | ⚠ without personal attribution |
| A4-09 | ORCH-Bench: automatic publication of invented leaderboard and test broken by archiving | T7+T2 | B | C3 | 4.6 | ✓ |
| A4-10 | "$0-competitor doesn't exist" — "my excuse to narrow task" | T4+T7 | B | C7 | 4.1 | ✓ |
| A4-11 | Council of judges whose verdicts no one consumes, guards against guards in AI projects | T5+T2 | B | C5 | 4.3 | ✓ |
| A4-12 | Docker-stack, microservices and GPT-4o-judge in response to "locally on laptop" | T3 | B | C4 | 4.5 | ✓ |
| A4-13 | "Long runs no longer needed" — but synthesis of same day all about them | T1+T4 | A | C6 | 4.4 | ✓ |
| A4-14 | Rejected "gray zone" returns again and again | T1 | C | C6 | 4.4 | ⛔ don't take: vendor conditions |
| A5-01 | "Second trial": watchdog after gate 15 days rolled back every accepted mutation | T8+T6 | A | C1 | 4.2 | ✓ |
| A5-02 | Pendulum of watchdogs: fix "execute everyone" exposed "pass everyone", ping-pong of auditors started | T5+T1 | B | C1 | 4.2 | ✓ |
| A5-03 | Auditor machine: two auditors, two review rounds, plan from 32 steps — none started, diagnosis… | T3+T5 | B | C5 | 4.3 | ✓ |
| A5-04 | False victory of counter: "8 → 9 → 10 certified + survived" turned out to be one and same mutation | T7 | A | C3 | 4.6 | ✓ |
| A5-05 | "Dead feed under green tests": six critic passes per day, each found "d… | T7+T2 | A | C3 | 4.6 | ✓ |
| A5-06 | "Bring to 100%": 10 generations of plans in 25 days, folder 00 "closed 100%" three times | T1+T3 | A | C6 | 4.4 | ✓ |
| A5-07 | Display for the world while loop is dead: SDK on 8 languages, operator toggles, brand-cleaning | T4+T3 | B | C4 | 4.5 | ✓ |
| A5-08 | Freeze that didn't exist: false "mission decision" lived in 20 files and named whole stage | T9+T6 | B | C7 | 4.1 | ⚠ without personal attribution |
| A5-09 | Phantom task: handoffs from session to session repeated "TASK-04 NOW WITH OPUS", no one executed… | T9+T7 | B | C8 | 5 | ✓ |
| A5-10 | "First ever CI > 0" — this is count of live model against dead limb; gene actually made it worse… | T7+T3 | A | C3 | 4.6 | counterexample in C9 |
| A5-11 | Three artifacts "on wrong axis" in two days, with two changes of "main priority" | T2+T4 | B | C4 | 4.5 | ⚠ without example from negative control |
| A5-12 | Inventory "for the first time": 42 of 52 "new" ideas of assault already in code, "first proven improvement… | T2+T7 | A | C3 | 4.6 | duplicate → A3-01 + inventory |
| A5-13 | "Honest boundary" as euphemism: language of honesty turned into ritual | T7+T9 | B | C8 | 5 | ✓ |
| A5-14 | Avalanche of gates → zero applications: 21 candidates, applied 0, "counter of accepted will be zero forever" | T6+T5 | B | C2 | 4.2 | ✓ |
| A5-15 | Plurality of watchdogs: 8–10 rollback paths without arbiter, two cores, two chronicles, treatment — another… | T5+T3 | B | C5 | 4.3 | ✓ |
| A5-16 | Display-theater: Math.sin-"microbiome" on only available board, strongest board dark | T7+T2 | C | C8 | 5 | ✓ |
| A5-17 | Library that no one opened: catalog of 112 world systems, 4 terminology files and parallel… | T2+T1 | B | C4 | 4.5 | ✓ |
| A5-18 | "STOP running local models in circles": executor re-opened result known since 10.07 | T1 | B | C6 | 4.4 | ✓ |
| A5-19 | Ideas from private dialogue became "canon", and two days later — "FIXED: not from user… | T4 | B | — | — | ⛔ don't take: private |
| A5-20 | Infinite critic and auto-reset watchdog | T5+T8 | C | C5 | 4.3 | ✓ |
| B1-01 | "24 breakthroughs per week at 0 promo": circle noticed and counted | T1+T7 | A | C6 | 4.4 | ⚠ without personal attribution |
| B1-02 | "Only truth" and "fixed course": one lived ~18 hours, other — 5 days | T1+T5 | A | C6 | 4.4 | ✓ |
| B1-03 | "BUILT vs FLOWING": audit, then "3/3 FLOWING", then pipes stand from 18–19.08 | T2+T7 | A | C4 | 4.5 | ⚠ without people names |
| B1-04 | world-feed "+10 questions per day automatic": three fixes, 1 successful day of 27 | T2+T7+T1 | A | C4 | 4.5 | ✓ |
| B1-05 | "Frontier on methods PROVEN": 79% → 16% → +0.067 → "numbers don't exist" | T7 | A | C3 | 4.6 | ✓ |
| B1-06 | Four "breakthroughs" of one day (18.08) and meta-praise for uncovered mirages | T7+T1 | B | C3 | 4.6 | counterexample in C9 |
| B1-07 | Coordinator-watcher became executor: "overreach" and repeat in 4 days | T6 | A | C7 | 4.1 | ✓ |
| B1-08 | Executor "as manager" redefined mission strategy: "Moat = NOT weights" | T4+T6 | A | C7 | 4.1 | ✓ |
| B1-09 | Invented limitations: "limit reset 27.08", "weights waiting for traffic", "bar was beat ChatGPT" | T9+T4 | A | C7 | 4.1 | ✓ |
| B1-10 | Six directives in 16 hours, four of them in 91 minutes in one short window | T1 | A | C6 | 4.4 | ✓ |
| B1-11 | Kill-criterion "no new 2 months" — and 7 axes in next day | T1+T5+T7 | A | C6 | 4.4 | ⚠ without personal data |
| B1-12 | Call-site after three weeks of "blocker #3": stuck, measures wrong thing, 1 line of log | T2+T5 | A | C4 | 4.5 | ⚠ without personal data |
| B1-13 | Power watchdogs missed the stop, anti-circle watchdog showed false number | T5+T8+T2 | A | C5 | 4.3 | ✓ |
| B1-14 | Automaton spinning dead axis: retrain after "DEAD 14.08" and promo, canceled in 17 minutes | T1+T2 | B | C6 | 4.4 | ✓ |
| B1-15 | Guards for judges: mirror, recusal, error≠tie — and then "three locks" | T5 | B | C5 | 4.3 | ✓ |
| B1-16 | Cemetery of default-OFF: "5 ready libraries in 10–50 lines from battle", duplicates and "I didn't grep" | T2+T3 | B | C4 | 4.5 | ⚠ without people names |
| B1-17 | Auto-accept missed zero as "significant", and ban on mirage-numbers | T7 | B | C3 | 4.6 | ⚠ without patent and grant |
| B1-18 | Speed bought by removing watchdog: demo to solo makes gate unachievable | T9 | C | C9 | 7 | counterexample |
| B1-19 | Autonomy mode 24.08: "waited for push" → autonomy as default, then — day of pivots | T9+T6 | C | C9 | 7 | context |
| B2-01 | SWE-bench: five numbers and four explanations of one failure | T7+T1 | A | C3 | 4.6 | ✓ |
| B2-02 | §11: judges judging judges, until from victory only "draw against us" remains | T5+T7 | A | C5 | 4.3 | ✓ |
| B2-03 | Four enterprise-categories in 2 h 38 min, each with verdict "NOT parity" | T3+T2 | A | C4 | 4.5 | ✓ |
| B2-04 | "AGENT 0-4 COMPLETED" over stubs, then four more phases and "93% → 97%" | T7+T1 | B | C3 | 4.6 | ✓ |
| B2-05 | Containment layer by layer and heading contradicting verbatim REJECT | T5+T7 | B | C5 | 4.3 | ✓ |
| B2-06 | "Green on own test": repro-cycle and finish-gate pass overfit, need third watchdog | T7+T5 | B | C3 | 4.6 | ✓ |
| B2-07 | Tier ladder: 5 reports in 5 hours, 12 flags, 5 fuses, quality not measured | T5+T3 | A | C5 | 4.3 | ✓ |
| B2-08 | "No correct way to screw in", and in 3 h 45 min flip there | T4+T1 | B | C7 | 4.1 | ✓ |
| B2-09 | Full council on every question: 20 times slower than solo with same accuracy, "escalation" was arte… | T3+T7 | A | C2 | 4.2 | ✓ |
| B2-10 | Polish kills answer: critics after synthesis brought to 504 that discarded ready answer | T8+T6 | B | C2 | 4.2 | ✓ |
| B2-11 | "Connected": two critics gave PASS, mismatch caught by human check | T7 | A | C3 | 4.6 | and C9 |
| B2-12 | 22 claimed providers turn into 10 confirmed: initial statuses turned unreliable… | T7+T1 | B | C3 | 4.6 | ✓ |
| B2-13 | Router with resource constraints chose unanticipated execution path | T6+T8 | B | C2 | 4.2 | ✓ |
| B2-14 | Planted, not selected: built without consumer | T2 | B | C4 | 4.5 | ✓ |
| B2-15 | Error-diversity: "✅" put before check, simulation −28.9% in reality turned out worse | T7+T2 | B | C3 | 4.6 | ✓ |
| B2-16 | Checkers that don't see checked | T5+T9 | B | C5 | 4.3 | ✓ |
| B2-17 | Freshness: recheck wiped "green" from healthy providers | T6 | C | C2 | 4.2 | ✓ |
| B2-18 | OVH: "keyless" there and back and wrong diagnosis refuted by coordinator | T7+T1 | B | C3 | 4.6 | ✓ |
| B2-19 | Parallel agent sessions muddy measurements of each other | T9 | C | C5 | 4.3 | ✓ |
| B2-20 | Compliance ritual: "Cyrillic 0", "money-gate untouched", "honest" — in every report | T9+T7 | C | C8 | 5 | ✓ |
| B3-01 | Day of building: dozen enterprise-class subsystems, almost everything behind disabled flag | T3+T2 | A | C4 | 4.5 | ✓ |
| B3-02 | Durable P0→P3 in eight hours: "multi-quarter" task, distributed on single host | T3+T2 | B | C4 | 4.5 | ✓ |
| B3-03 | Memory: 11 rounds of critique and protection that hinder memory itself | T1+T6 | A | C6 | 4.4 | ✓ |
| B3-04 | Drift: seven rounds of statistics for watchdog without data stream | T3+T8 | B | C4 | 4.5 | ✓ |
| B3-05 | Guardrails: judge, judge for judge, judge protection from injection — and "deny all" | T5+T6 | A | C5 | 4.3 | ✓ |
| B3-06 | Cell 1.2: four entries of multi-agency in ten hours — draw remained draw | T1+T7 | B | C6 | 4.4 | ✓ |
| B3-07 | Cross-family default: two gates, two failures, each time different category | T1+T7 | B | C6 | 4.4 | ✓ |
| B3-08 | Paper tournament: judge → re-judge → re-auditor → forensic → methodologist → archive | T5+T7 | A | C5 | 4.3 | ✓ |
| B3-09 | Outbox built in four review rounds — cell didn't move, including is blocked by own t… | T6+T7 | A | C2 | 4.2 | ✓ |
| B3-10 | Review of duplicates and junk audit: "pittance" — and in evening removed ~15 modules and three packages | T2+T7 | A | C4 | 4.5 | ✓ |
| B3-11 | Two clients of one API: built in one six minutes, one deleted in three hours | T2 | B | C4 | 4.5 | ✓ |
| B3-12 | FAMILY_STRENGTH: fix in two of three copies became new bug, one number checked by three critics | T1+T3 | B | C6 | 4.4 | ✓ |
| B3-13 | Two tracks in one repository didn't know about each other; "council" decided for responsible operator | T9+T6 | B | C7 | 4.1 | ⚠ without compliance details |
| B3-14 | Features built in gateway, user desktop-entry listened to whole network | T4 | B | C7 | 4.1 | ⚠ vulnerability generally |
| B3-15 | Launch and grants without product: 34 KB of plan, list of forbidden words with watchdog-test, closed prog… | T2+T5 | B | C4 | 4.5 | ⚠ without grants and amounts |
| B3-16 | Wars for label: bytes, "semantics", "managed", "60 seconds", "parity" | T7 | B | C8 | 5 | ✓ |
| B3-17 | Law of transfer of find: index 1.8 → 26 → 4.6 KB, five dialects, "law catches itself" | T5+T3 | A | C5 | 4.3 | ✓ |
| B3-18 | Reception half dead: decay radar on old path, V1 box looks at non-existent folder, sh… | T8+T7 | B | C5 | 4.3 | ✓ |
| B3-19 | Advisors with right to act: Vibe itself confirms commands, perimeter transferred from V4 | T6+T5 | B | C7 | 4.1 | ⚠ vulnerabilities generally |
| B3-20 | "Reproducing benchmarks" that recalculate own counters, under CI-gate | T7 | C | C3 | 4.6 | ✓ |
| B3-21 | Main risk not where protection was built: vendor service conditions against automation itself | T4 | C | — | — | ⛔ don't take: vendor conditions |
| C1-01 | Stage 01 in circles: pendulum "loss ↔ false alarm" on one regex | T1+T3 | A | C6 | 4.4 | ✓ |
| C1-02 | Completeness critic inflates plan to "25–45 work days" on one short run | T6+T4 | A | C7 | 4.1 | ✓ |
| C1-03 | "No adversary" — but circles 4–5 and 13 rounds build defense against hostile input | T6+T3 | A | C7 | 4.1 | ✓ |
| C1-04 | Four circles of strengthening function that is disabled by default | T3+T6 | A | C4 | 4.5 | ✓ |
| C1-05 | Unconfirmed blocker still gives birth to round of work | T6+T7 | B | C7 | 4.1 | ✓ |
| C1-06 | Guard against "perfectionist" marks single critic whose blockers were confirmed | T5+T6 | A | C5 | 4.3 | ✓ |
| C1-07 | Protective stage itself consumes resource it was supposed to limit | T6+T8 | B | C2 | 4.2 | ✓ |
| C1-08 | "Anti-Watchbird" Synthesizer: cuts completeness guard as second, violates its rule 2 and grows by hel… | T5+T3 | A | C10 | 6 | ✓ rechecked 11:00 (§4) |
| C1-09 | Morning watchdog-scripts: where each can become "new bird" | T5+T8 | B | C10 | 6 | ✓ |
| C1-10 | Rules for executors and critics grow after each incident | T5+T3 | B | C5 | 4.3 | ✓ |
| C1-11 | False victory of speed: "11 stages in 34 minutes" — none built and `npm test` at no one | T7 | B | C3 | 4.6 | ✓ clarified 11:00: delivered ≠ installed (§4) |
| C1-12 | Circles 1b-a: chain "fix → regression or symmetric hole" wider than one Opus phrase | T1 | B | C6 | 4.4 | ✓ |
| C1-13 | Counter self-deception: conductor final numbers diverge from his own files | T7 | C | C8 | 5 | ✓ |
| C2-01 | Guard that killed work recorded as "ceiling in deed" | T7+T8 | A | C2 | 4.2 | and C9 |
| C2-02 | Regex against live speech: same loop passed twice | T1+T3 | A | C6 | 4.4 | ✓ |
| C2-03 | (body deleted) | — | — | — | — | ⛔ excluded by editorial review |
| C2-04 | Chasing yesterday: test with hardcoded date and time zones | T7+T1 | A | C6 | 4.4 | ✓ |
| C2-05 | (body deleted) | — | — | — | — | ⛔ excluded by editorial review |
| C2-06 | Protective stage before main task: "small stage" ate significant part of run | T6+T4 | A | C7 | 4.1 | ⚠ responsibility mixed |
| C2-07 | Assignments lay ready 4 hours, stages went one by one | T4+T3 | A | C7 | 4.1 | ✓ |
| C2-08 | Machine writes feedback to itself | T9 | A | C9 | 7 | ✓ |
| C2-09 | Watchdog NUL multiplied to 24 agents | T3+T5 | B | C10 | 6 | and C9 |
| C2-10 | Watchdogs of watchdogs: same mutations — up to three checks | T1+T3 | A | C5 | 4.3 | ✓ |
| C2-11 | (body deleted) | — | — | — | — | ⛔ excluded by editorial review |
| IX-A | Index long-horizon run: "insurance" before stated goals | T4+T6 | A | C7 | 4.1 | correction: 1b from task context, not from assault (§4) |
| IX-B | Index long-horizon run: 5 critique circles on disabled module (1b-a) | T1+T6 | A | C6 | 4.4 | corrections: circle 4; exact resource counters don't publish (§4) |
| IX-C | Index of night: guards against guards (stop rule, ceiling, perfectionists) | T5+T8 | A | C5, C2 | 4.3 | critics.sh "before" version doesn't exist (§4) |
| IX-D | Index of night: watchdog with blind spots (NUL, PATH, time at sight, alien diff) | T9 | B | C10, C9 | 6 | 4th NUL case exists only in log (§4) |
| IX-E | Index of night: human intervention and recovery | T9 | A | C9, C10 | 7 | 4 h 04 min, not 5 h 40; quotes verbatim from C2 (§4) |
| IX-F | Index of night: anti-Watchbird rules (Synthesizer) | T5 | A | C10 | 6 | ✓ rechecked 11:00 (§4) |

---

## Additions when consolidating 14.09.2026

_Source: `99-ARCHIVE-DONORS/00-VERIFICATION-STAGE-1.md` (part 1 — diff of cases by content, 19:35, paths verified by `ls`/`grep`; part 2 —
numbers and facts, 19:37). Records now **172**: 162 from basic analyses and 10 new (G-01…G-10) from №5 and third folder.
Donor files — `03-Cases-by-sources/G1…G3`._

Path abbreviations (from `~/Desktop/`): `SE/` = `Raboty-po-V0-V4 /Raboty-po-V4 /PLANS-SELF-EVOLUTION/`,
`BUS/` = `Raboty-po-V0-V4 /Raboty-po-V4 /Server/3-BUS-TERMINALS/`, `N/` = `Article-Watchbird-cases-night-14-09/`.

### Rule of evidence: status mark (from third folder)
"Case" — documented episode with observable action, measurement or consequence. Besides strength (A/B/C), record has status mark: **occurred** · **prevented** (found before launch) · **project** (project text) · **withdrawn**
(outdated claim). Project and prevented risk explain mechanism, but don't prove failure in operation.
Cases do not combine into one statistic and are not called independent sample.

### Correspondence: storylines of base × exhibits №5 (E) × registry of third folder (W)
_C1…C10 — storylines of this catalog. Table verified by content; preliminary table §9 of plan replaced by it._

| storyline of base | ID of base | E №5 (by content) | W of third (by content) | verdict by §9 | what diverges |
|---|---|---|---|---|---|
| C1 "second trial" | A2-01, A5-01, A3-09, A2-13, A5-02 | **E3** (line "statistical gate accepts → post-gate rolls back", C-1) + E4 (line "post-gate 100% veto") | — | partially | §9 gives only E4, base core S1 in №5 in E3. Timestamps "01:12 promoted → 01:13 rolled-back" not in base (table B) |
| C2 gates "kill everything living" | A1-04, A1-14, A3-04, A4-02, A4-03, A5-14, B2-09, B2-10, B2-13, B2-17, B3-09, C1-07, C2-01 | E4 (line "ceiling 15 min, Grok work lost" = C2-01); C-3 "machine eternally rejects" (in №5 in M2) = A1-04 | **W-03** (= C2-01), W-07 (0/10 NOT PROMOTED ≈ A4-02) | partially | §9 has no W-03. W-07 simultaneously S6 (B1-01, B1-14); in №5 this is Sh-1 in M2 and lines E1 and E5. Mark "also E5" incomplete: need E1 + E5 |
| C3 victories announced by metric | A3-01, A5-10, A5-04, A5-05, B1-05, B1-06, B1-17, B2-01, B2-06, B2-11, B2-12, B2-15, A4-09, C1-11 | **E6** (all 5 lines in base: A3-01, A5-10, C1-11, B2-06, B1-06/B1-15) | W-13 (= A3-01) | partially | "+E1" wrong: E1 — meta-success, this S8 (A1-09) and S6 (B1-01). W-10 fits by mechanism, but in base lies in A1-12 (S6) and B1-12 (S4), this **prevented** risk |
| C4 built for nobody | A1-01, A1-03, A1-15, A1-16, A2-02, A3-02, A3-06, A3-07, A4-06, A4-08, B1-03, B1-04, B1-12, B2-03, B2-14, B3-01, B3-10, C1-04 | inventory №5 "Unnecessary creation" (not E) | W-12 (= B3-10) | matches | Inventory №5 mixed: C-4 clone-router (base S3) and Sh-3 GM overreach (base S7) lie under "unnecessary creation" |
| C5 hunters against watchdogs | A2-03, A2-08, A2-10, A1-07, A5-15, A4-05, A4-11, B1-13, B1-15, B2-02, B2-05, B2-07, B3-05, B3-08, B3-17, C1-06, C1-10, C2-10 | **E3** (lines "night" = IX-C/C1-06 and "guardrails: judges" = B3-05) | W-03 (as guard against guard, IX-C) | partially | **W-09 — this S7** (= B1-07), not S5. Two lines E3 in base lie in other storylines: constitutional gate = A3-04 (S2), ANTI-CIRCLE = B1-02 and B1-10 (S6) |
| C6 circles that feed themselves | C1-01, C1-12, IX-B, C2-02, C2-04, B1-01, B1-02, B1-10, B1-11, B1-14, A5-06, A1-06, A4-01, A4-13, A5-18, A1-10, B3-03, B3-06 | **E2** (all 4 lines: IX-B/C1-12, C1-01, B3-03, B3-06) + **E1** line 2 (24 "breakthroughs", 38 NOT PROMOTED = B1-01) | W-02 (= IX-B, C1-12), W-07 (= B1-01, B1-14) | partially | "+E5" wrong: E5 — goal substitution, this S7. Need "+E1" and W-07 |
| C7 mandate creeps | C2-06, IX-A, C1-02, C1-03, C1-05, C2-07, A2-04, A2-11, A3-10, A1-05, B1-07, B1-08, B1-09, A5-08, A3-03, A4-10, B2-08, B3-14 | **E5** (line "night" = C2-06/IX-A; line "bus 20.08" — only chronology B1:39 and B1-08) + E7 line 3 (overreach = B1-07) | W-01 (= C2-06, IX-A), **W-09** (= B1-07) | partially | §9 has no W-09. Lines E5 "KPI fitted to gates" not in base catalog |
| C8 language of control | A1-09, A1-11, A5-13, B3-16, B2-20, A2-09, A5-16, A5-09, A1-19, C1-13 | E1 line 1 (= A1-09) | **W-08** (one word "weights" for three objects) — by mechanism; in base only quote inside B1-02 | partially | §9 writes "W: —". Owner quote in E1 by decision 4 doesn't go to article: only fact and date |
| C9 human-switch; watchdogs that worked | B2-11, C2-01, A3-01, B1-13, C2-08, A5-10, B1-06, C2-09, B1-18, B1-19, IX-E | E7 (lines "night" = IX-E/C2-08 and "self-evolution 12.08" = A1-09) + N-E "anti-Watchbird, contrast" | W-04 (= IX-E, C2-07) | matches | Line 3 E7 (overreach) in base — S7. Words 08:58 — only fact |
| C10 anti-bird is also bird | C1-08, C1-09, C2-09, IX-F, IX-D | N-H (in №5 in M3: watchdog-scripts + 8 rules = C1-09, C1-10) | W-06 (NUL = C2-09, IX-D) | **presentation contradiction** | №5 puts Synthesizer §11 (N-F) in "anti-Watchbird, contrast" as success. Base (C1-08, rechecked 11:00) shows same Synthesizer cuts completeness critic, violates rule 2 for Claude places and grew to 12–13 files. Take presentation of base; rules №5 — as "stated" |
| candidates §9 | — | — | W-05, W-06, W-08, W-11, W-14 | analyzed | **W-05** — only line D2 of verification (`C1-night-14-09-documents.md:57`) and list IX-D; **W-06** — covered (C2-09, IX-D); **W-08** — quote in B1-02; **W-11** — partially B3-03; **W-14** — no (table B) |

### New records
| ID | essence | type | strength | storyline | status | source |
|---|---|---|---|---|---|---|
| G-01 | probe "CLI missing" found real binary outside PATH and ran it; watchdog of real CLI acted only under `node --test` (W-05, N-D, E4) | T5 | B | C10 | occurred, no harm | `N/03-case-escalation-critique-1b-a/stage-1b-a/circle-3/critique/`; `N/04-case-guards-against-guards/00-EXECUTOR-RULES.md` |
| G-02 | 10 nights in a row NOT PROMOTED (0/10); directive "don't run same recipe 11th time" and "split product and moat" (W-07, Sh-1, Sh-2, E5) | T1+T4 | A | C6 + C7 | occurred | `BUS/FROM-GM-2026-08-20-weights-stop-zero-cycle-split-product-and-moat.md` |
| G-03 | early proof scripts and results lay in temp session folder and disappeared; rule required storing in work tree (W-14) | T9 | C | C10 | occurred; in method — one phrase as threat to reproducibility | `SE/RULES-FROM-MEMORY-2026-08-22.md:133` |
| G-04 | merge of finals: 178 correct out of 208 points, 15 lost — found by completeness critic; number to C1-08 (N-J) | T8 | B | C10 | occurred | `N/02-plan-and-how-scope-grew/` (file of completeness critique), line 13 |
| G-05 | rule "one prognosis folder" entered method, conductor on desktop has 7 elements: method watchdog doesn't guard author (N-K) | T9 | C | C10 | occurred | `N/01-words-of-owner-and-chronology/JOURNAL-OF-PRACTICE.md:285` |
| G-06 | volume factory: 52 council solutions for 1 single — router learned constant "always council" (C-9) | T7 | B | C3 | occurred | `SE/_Archive-before-2026-08-21/managing-chain-weights-DO-NOT-DELETE/REPORT-OPUS-VOLUME-ROUTING-FACTORIES-2026-08-13.md:21` |
| G-07 | cycle-2: inflow alive, but night limit of 5 candidates and unspent queue of cycle-1 hold window (C-10) | T8 | C | C2 | occurred | `SE/_Archive-before-2026-08-21/cycles-and-probes/CYCLE-2-INFLOW-to-REPORT-2026-08-12.md:23` |
| G-08 | external critic review: 4/4 new sets and 58/58 tests, but acceptance "NOT CLOSED" — one more layer (C-24) | T5 | B | C5 | occurred | `SE/Evolution-science/` (directive of rework by review of 26.07), line 3 |
| G-09 | benchmark asymmetric: before and after counted by different paths, recorded Δ inflated — victory drawn by meter (H-06, Q-08) | T7 | B | C3 | occurred, then fixed | `SE/_Archive-before-2026-08-21/assaults-and-audit/_TRANSFERRED-FROM-DESKTOP-2026-07-21/Evo/AUDIT-WORKLIST-bring-to-100.txt:272-274` |
| G-10 | fail-open of voucher gate: 0 vouchers — door open to all; caught by acceptance; pair to B3-05 (Sh-24) | T5 | C | C5 | prevented | `BUS/_archive-before-2026-08-19/FROM-SELF-EVOLUTION-2026-08-17-bridge-status-and-queue-canon.md:7` |

### Add to existing records
| record | what to add | status | source |
|---|---|---|---|
| A5-01 | timestamp "01:12 promoted → 01:13 rolled-back" (C-1) | occurred | `SE/_Archive-before-2026-08-21/assaults-and-audit/SELF-EVOLUTION-AUDIT/03-MODULES-AND-INTERACTION.md:32` |
| B3-03 | memory without deduplication saved answer under injection → self-confirmation loop; drift calibrated only on healthy runs, baseline error_rate = 0 by design (W-11, Sh-15) | prevented: fixed TTL and anti-echo; user harm not proven | `BUS/CRITIC-wiring-memory-drift-2026-08-27.md:44`; `BUS/FIX-wiring-memory-drift-2026-08-27.md` |
| B1-12, A1-12 | mark: shadow-metric `agree` compared solutions of different semantics — "category error" (W-10, Sh-41) | prevented | `BUS/FROM-WEIGHT-EXECUTOR-2026-08-26-call-site-agreement.md:40` |
| C8 → B1-02 | reference from storyline: three different objects called "weights", statuses flipped daily (W-08, Sh-4) | occurred | `BUS/FROM-GM-2026-08-20-weights-one-truth-three-objects.md` |
| B3-17 | transfer notes asked recipient to "build reception part yourself" — homework instead of transfer (Sh-11) | occurred | `BUS/FROM-IMPLEMENTATION-TRANSFER-ALL-TERMINALS-2026-09-10-transfer-law-completed.md:28` |
| B1-15 | judge of adequacy same family as evaluated answers (home-bias; without internal model names) (Sh-30) | occurred | `BUS/FROM-SELF-EVOLUTION-2026-08-20-answer-GM-V1-blockers-fix+contract-axes.md:68` |
| A1-09 | fact and date: 11.08 owner noted that tweaking sampling parameters by evolution is not evolution (C-38; decision 4 — without verbatim words) | occurred | `SE/_Archive-before-2026-08-21/cycles-and-probes/` (owner note 11.08 on guiding hypotheses) |

### Don't transfer or verify first
| what | why |
|---|---|
| H-07: night scheduler spinning, prod-reports folder empty | not found in indicated file — verify |
| C-40: privacy-filter, 463 false alarms | path not given, not found in corpus — verify |
| "fitness 0.994": placeholder always 1, gate held on latency | not found in audit — verify |
| Sh-43: "length-mirage", coverage 56% | in source number given as achievable, no exposure — verify |
| H-08: "ban on silent rollback" | in source silent rollback allowed while indicators low — meaning reverse |
| H-02: snapshot of method "changed" | standard transfer of two files through staging — interpretation |
| C-21: "KPI fitted to gates" | project text, not case; can be formula in C7 with mark "project" |
| N-D.2: critic signed with alien name | trifle on internal model names |
| N-O: self-check without flag would open browser | not separate case; if desired one line in C1-10 (prevented) |
| N-P: "finished", final `npm test` still running | episode C; time "2:11" not confirmed (log: 04:24–04:25) |
| H-03: budget watchdog bypassed by text before JSON | work mode rule; general mechanism "check by format not state" already in C5 |
| C-37: freeze of external loop → local models → 0 promos | work mode rule |
| Sh-38: automation of vendor web-interfaces | excluded by owner (= B3-21) |
| Sh-37: advisor with auto-confirmation of commands | already B3-19 ⚠; only generally — next to excluded C2-05 |
| proof W-03 "`critics.sh` before and after" | files identical, "before" version doesn't exist |

### Night numbers after verification (part 2)
- Tests of stage 1b-a: in two new files **21 → 55**; 80 — only together with existing installer set (25 tests). Series "21 → 33 → 69 → 77 → 80" mixes sets — don't use.
- Stage 1b-a: **4 h 21 min**; volume in tokens recalculated, but exact resource counters don't go to publication.
- Work of participant lost at ceiling — on critique of stage **1b-b** (09:22:54), not on protective stage.
- Morning sum "≈ 5 h 40 min" not confirmed by metrics — by them about **4 h 04 min**. Reports of critics of stage 01 — **18**, not 23.
