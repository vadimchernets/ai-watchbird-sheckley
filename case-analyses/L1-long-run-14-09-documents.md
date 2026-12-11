# B1 — Night of Sept 13–14: verification of cases A–F and new cases

Compiled 14.09.2026, 10:10 EDT, from the folder `/Users/vadymchernets/Desktop/Statya-Watchbird-keysy-nochi-14-09/` as of
10:09. The folder was read-only. Everything that is not a fact from the file is marked as "(interpretation)".

## Coverage

- **Read completely: 125 files.** These are 124 files from folders `00-INDEKS` and `01-…`–`07-…` plus
  `08-syrye-dannye/metriki-agentov.md`. Total in `00`–`07` is 133 files (`find … | wc -l` → 133).
- **Read partially: 9 `*-polnoe.md` files** — task compilations for critics (stage-01 ×4, 1b-a ×4, 1b-b ×1).
  - Contents verified by headings (`grep '^# '`): general task + round task + solution + executor's report — all read
    in separate files.
  - Unique tail "Conductor's notes" read in all five files where it exists.
  - Header verified with `diff` against current `00-ZADANIE-KRITIKU.md`.
- **Outside the folder, read-only** (live files, may change by 10:09):
  - `/Users/vadymchernets/Desktop/Raboty-po-V0-V4 /V1/V1/docs/synthesizer/SYNTHESIZER.md`, lines 100–185;
  - `…/V1/V1/packages/synthesizer/time-ledger.seed.json`, entire;
  - `…/V1/V1/packages/synthesizer/stop-rule.mjs`, lines 85–125;
  - `…/V1/V1/CLAUDE.md` and `AGENTS.md` (`grep`);
  - `/Users/vadymchernets/.claude/CLAUDE.md`;
  - `wc -l` of Synthesizer files.
- **Did not read:**
  - `08-syrye-dannye/` (except metrics) — per assignment;
  - integrator's report, reports from general critique round, final `ITOG-UTRA` — **not in folder as of 10:09**, re-sync
    until ~10:55. Cases B1-08, B1-11, and F to be re-checked after that.
- **Paths in tables** given from root `/Users/vadymchernets/Desktop/Statya-Watchbird-keysy-nochi-14-09/`; in case sections — absolute.

## Verification of index cases A–F

| # | index claim | source | result |
|---|---|---|---|
| A1 | Stage 1b "Insurance from bare CLI run" added "from brainstorm" | `02-…/ITOG-shturma.md:60`; `02-…/PLAN-SOEDINENIYa.md:12` "Stage 1b added per conversation with owner"; `01-…/ZhURNAL-PRAKTIKI.md:120` (world exploration finding → stage 1b, 00:40), `:134` (brainstorm, 00:40), `:154` (brainstorm and world → 1b+ and 7b) | **partially inconsistent.** Stage 1b arose from world exploration and conversation with owner. Brainstorm expanded it to 1b+ and 7b. Brainstorm was ordered by owner himself: "wire up everything working" (`ZhURNAL:134`, conductor's paraphrase in quotes) |
| A2 | 1b placed **before** Poly nov capabilities | `PLAN-SOEDINENIYa.md:28-29` ("Right after it — insurance from bare CLI run (stage 1b)"), `:41` ("Stages 0, 1, 1b, 2–12"); `01-…/ZADAChI-…md:173` (order "1b-a → 1b-b → 2 → …") | **confirmed** |
| A3 | "Module off by default, human barely sees it" | `03-…/etap-1b-a/ZAKRYTIE-ETAPA-1b-a.md:18-19` (input check disabled), `:99-105` ("What changes for human today"); `PLAN:127` (single run: "no — insurance", no switch); `03-…/etap-1b-a/kritika/Fable.md:14` ("Today behavior changes for human, and for the worse"); `04-…/etap-1b-b/ZAKRYTIE-ETAPA-1b-b.md:7` (5 switches, all off) | **partially inconsistent.** Door 1b-a works without a switch and already changes the environment and rejection strings. Input check and all mechanisms of 1b-b and 7b are disabled |
| A4 | Stages 2–12 not reached by night | `ZADAChI:104-112`, `:170-180` (tasks 2–12 only "📋 prepared"); `ZhURNAL:280` (stages 2–11 launched at 09:03) | **confirmed.** Stage 12 was not launched and this morning (`01-…/ITOG-UTRA-14-09.md:8-25`) |
| A5 | Owner's quote "good morning. how did uty work for 6 hours…" | `ZADAChI:644-645` | **confirmed verbatim** |
| A6 | "More than 6 hours of work" | `ZADAChI:644` ("worked 6 hours"); `ZhURNAL:143` (implementation from 00:16) | **confirmed.** Calculated: 00:16 → 08:58 = 8 h 42 min of implementation |
| B1 | Stage 1b-a: 03:34 → 07:55 | `ZhURNAL:185`, `:271`; `ZADAChI:92`, `:164` | **confirmed** |
| B2 | Round 1: blockers 0; "important" Fable 2, Opus 2, Grok 4, Luna 1; 13 fixes | `etap-1b-a/REShENIE-po-kritike.md:7-14`; P1–P7 + M1–M6 (`:26-103`) | **confirmed** |
| B3 | Round 2: 5 "accept" + Luna "with fixes", 3 "important"; rule allowed closing, conductor self-assigned round 3 | `etap-1b-a/krug-2/REShENIE-po-kritike-krug-2.md:7-14`, `:22-23` | **confirmed** |
| B4 | Quote "trifles accumulated" | phrase not found in stage documents. There is "9 trifles from five critics" (`krug-2/REShENIE…:26`) and "Accumulation of trifles at one function" (`ZhURNAL:203`). Verbatim "trifles accumulated" — only in `06-…/mneniya/mnenie-Grok.md:104` | **inconsistent:** paraphrase (critic Grok's quote), not conductor's words |
| B5 | Round 3: Opus and Fable "accept", Luna "return" (1 blocker + 3 "important", all confirmed) | `krug-3/REShENIE-po-kritike-krug-3.md:7-22` | **confirmed** |
| B6 | Round 4: Opus "accept", Luna "return" (2 blockers + 2 "important", one blocker not reproduced) | `krug-4/REShENIE-po-kritike-krug-4.md:7-10`, `:27-32` | **confirmed.** Second "important" (Windows `PATHEXT`) not checked, gone to limitations |
| B7 | Round 5 — conductor's check green | `04-…/sverka-zakrytiya-1b-a.txt:101-104`; `ZAKRYTIE-1b-a:88-95` | **confirmed.** Same output shows "mutations red: 11 of 16" (`:88`), while closing shows "11 of 11" (`:79`) — see B1-13 |
| B8 | New tests 21 → 55 | `etap-1b-a/OTChET-ispolnitelya.md:69` (21/21 = 13 + 8); `OTChET-ispolnitelya-krug-5.md:145` (36 + 19) | **confirmed** (calculated: 36 + 19 = 55; with `family-profiles` — 80) |
| B9 | Mutations 9 → 10 → 23 → 19 → 11 | `ZAKRYTIE-1b-a:78-83` | **confirmed by closing.** In `ZhURNAL:198` round 2 has "6 mutations", in `:201` conductor repeated "all 10" |
| B10 | More than 5 million tokens | `08-…/metriki-agentov.md:32` ("≈ 5.26 million") | **confirmed** (python: 3 090 757 + 2 168 229 = 5 258 986) |
| B11 | Stage 1 also went through 5 rounds | `etap-01/ZAKRYTIE-ETAPA-01.md:26-31`; `ZhURNAL:184` | **confirmed.** Same closing has heading "What was done in four rounds" (`:14`) |
| B12 | "Key phrase of critic Opus (round 3)": fix "closed one form and opened a symmetric one" | `etap-1b-a/krug-4/kritika/Opus.md:75`: "Round 4 closed one form and opened a symmetric one."; `krug-4/REShENIE…:37`; `ZhURNAL:270` | **inconsistent:** this is the closing check of **round 4**, verbatim — "Round 4 closed…", not "fix closed…" |
| C1 | First guard — "stop rule", "written in plan" | `PLAN:177-179` ("Any "blocker" or "important", confirmed by code, executor fixes… Stage closed when no blockers"); term and explicit rule — `etap-01/krug-3/REShENIE-po-kritike-krug-3.md:38` (02:35), `ZhURNAL:177` | **partially inconsistent.** Plan has closure criterion, but it also requires fixing every confirmed "important". "Stop rule" introduced by round 3 solution of stage 1. Bypass confirmed (`1b-a/krug-2/REShENIE:22-23`) |
| C2 | Second guard — "guard on ceiling in `critics.sh`" removed by Grok in 15 min | `04-…/etap-1b-b/kritika/_logs/status.txt:3` ("1bb critics cap 15 min 09:22:54"); `ZhURNAL:293` ("removed by script") | **removal fact confirmed, mechanism — no.** Guard `critics.sh` writes different format ("cut at ceiling pid …", `07-…/critics.sh:114`) |
| C3 | Evidence: `critics.sh` (**before**) and `critics.sh-posle-09-30` | `shasum -a 256` of both files: `830c54aa…`, `cmp` → identical | **inconsistent.** Version "before 09:30" not in folder, both files — version after 09:30 (header `critics.sh:7-10`) |
| C4 | "Output from `--output-format json` written only at end" | `ZADAChI:726` (conductor's explanation) | **source — only conductor's explanation**, old command not saved in folder |
| C5 | Owner's quote about Grok | `ZADAChI:722-724` | **confirmed verbatim** (with ellipsis) |
| C6 | Third guard and quote about perfectionists; `stopRule`, critic weight | `ZADAChI:675-678`; `06-…/ispolnitel/OTChET-ispolnitelya.md:17`; live `stop-rule.mjs:96-111` | **confirmed verbatim.** Risk of "new bird" backed by numbers — see B1-06 |
| D1 | NUL four times: "twice by executor, once by conductor, once in report" | `etap-1b-a/OTChET-ispolnitelya.md:126` (round 1); `OTChET-ispolnitelya-krug-2.md:196` ("second time"); `ZhURNAL:204` (conductor, "reproduced third time"); `ZhURNAL:259` ("4th time … caught by executor himself"); `OTChET-ispolnitelya-krug-3.md:326-327` (no mention of this case); `OTChET-ispolnitelya-krug-4.md:225` ("already three times"); `04-…/00-PRAVILA-ISPOLNITELYa.md:115` ("four times") | **partially inconsistent.** "Once in report" not confirmed. Fourth case only in journal, round 4 report counts "three times" |
| D2 | Fable's probe found and launched real model directly | `etap-1b-a/krug-3/kritika/Fable.md:9-18`; `ZhURNAL:264` | **confirmed** |
| D3 | Time by eye up to +30 min and ×2, lesson repeated overnight | `ZhURNAL:231-234`, `:196`, `:11-16` | **confirmed** |
| D4 | Gemini's "blocker" belonged to file of another stage | `04-…/etap-1b-b/kritika/Gemini.md:7`; `ZhURNAL:288` | **confirmed.** Index pointer "line 09:10" imprecise: Gemini — line `:288` (09:08–09:20), while `:285` (09:10) — about owner's folders |
| E1 | Words at 08:58: "don't complicate, execute goals"; "deadline 2 hours"; "can do — add agents, cut secondary"; "in memory — a line, not a chronicle" | `ZADAChI:647` ("but then don't complicate, execute goals.."); `:649-652` ("in 2 hours…", "can't be done in more than two hours all"); `:673-674` ("can do, think how. Add agents delegate. Cut secondary, and so"); `:671` ("in memory i mean a line, not the night's chronicle") | **inconsistent:** three of four fragments smoothed, only first is verbatim by meaning. First — verbatim fragment |
| E2 | 11 stages submitted in 32–34 minutes | `ZhURNAL:280`, `:302` | **confirmed** |
| E3 | Sum of executor durations ≈ 5 h 40 min | `ZhURNAL:302`; `metriki-agentov.md:47-60` | **inconsistent.** By metrics table 11 stages = 244.4 min = **4 h 04 min** (python; stage 5 counted only continuation, 7.1 min). With Synthesizer — 4 h 33 min, plus 1b-b executor (72.5) — 5 h 17 min. "5 h 40 min" not reproduced by table |
| E4 | 1b-b — 1 h 38 min, 1b-a — 4 h 20 min | `ZAKRYTIE-1b-b:3` (09:33); `ZhURNAL:272` (start 07:54), `:298`; `metriki:71` ("4 h 21 min | 1 h 38 min") | **confirmed** (±1 min) |
| E5 | Rules fixed outside memory: code, recipe, pointer in global `CLAUDE.md`; quote "claude won't remember elsewhere anyway" | `ZADAChI:730-735`; `/Users/vadymchernets/.claude/CLAUDE.md:87-95`; `…/V1/V1/CLAUDE.md:7`; `…/V1/V1/AGENTS.md:10` | **confirmed.** Quote — fragment from `:732` ("…but then claude won't remember anywhere else anyway") |
| F1 | Three anti-Watchbird rules | `ZhURNAL:303` (rules — in conductor's "lesson" column, in answer to owner's question); live `SYNTHESIZER.md:149-162` ("Owner, 14.09 … Three rules") | **confirmed as formulation.** Disputed points: (1) recipe requires blocker to pass "confirmed by the conductor", index says "whoever's it is" — no verification condition; (2) recipe attributes rules to owner, journal shows conductor formulated them; (3) rule 2 recipe violates itself for Claude places (`SYNTHESIZER.md:183`) — see B1-08 |
| X | Chronology: 23:00 · 23:19–23:46 · 23:47–00:15 · 00:16 → 03:32 · 03:34 → 07:55 · 07:55 · 08:58 · 09:01–09:35 · 09:33 · 09:38 · 10:58 | `ZhURNAL:30`, `:39-56`, `:68`, `:106`, `:143`, `:184`, `:185`, `:271-272`, `:279-280`, `:298`, `:302-303`; `ZADAChI:642` | **confirmed.** 1b-b per journal started at 07:54 (`:272`). Inconsistency within `ZADAChI:88-89`: "~03:35 round 5" recorded after "03:32 STAGE 1 CLOSED" — rough time estimate |

## Blocker count by rounds

Blocker "claimed" — as written by the critic themselves. Confirmation and rejection — by conductor's solutions, closings, and journal.

| stage | round | critic | verdict | blockers claimed | confirmed by conductor | not reproduced / rejected | source |
|---|---|---|---|---|---|---|---|
| 01 | 1 | Gemini | ACCEPT (no file access) | 0 | — | — | `etap-01/REShENIE-po-kritike.md:9` |
| 01 | 1 | Sonnet | no blockers | 0 | — | — | there `:10` |
| 01 | 1 | Grok | WITH FIXES | 0 | — | — | `:11` |
| 01 | 1 | Opus | no blockers, stage not closed | 0 | — | — | `:12` |
| 01 | 1 | Fable | WITH FIXES | 0 | — | — | `:13` |
| 01 | 1 | Luna | RETURN | 1 ("no switch") | 0 | 1 — rejected: exception recorded in plan | `:14`, `:20-21` |
| 01 | 2 | Sonnet, Gemini | ACCEPT | 0 | — | — | `krug-2/REShENIE…:9-10` |
| 01 | 2 | Grok, Fable, Opus | WITH FIXES | 0 | — | — | `:11`, `:13-14` |
| 01 | 2 | Luna | **RETURN** | **0** | — | — | `:12` |
| 01 | 3 | Opus | WITH FIXES | 0 | — | — | `krug-3/REShENIE…:10` |
| 01 | 3 | Grok | ACCEPT | 0 (trifle `ADR-0004:90`) | — | trifle not confirmed: "Grok off by one" | `:11`; `OTChET-ispolnitelya-krug-4.md:140-142`; `krug-4/kritika/Opus.md:20` |
| 01 | 3 | Luna | **RETURN** | **0** | — | — | `:12` |
| 01 | 4 | Grok, Opus | ACCEPT | 0 | — | — | `ZAKRYTIE-ETAPA-01.md:53-55` |
| 01 | 4 | Luna | RETURN | 1 (raw draft section text not saved) | **1** → M1 | 0 | `:54`, `:33-34`; `ZhURNAL:180-181` |
| 01 | 5 | — (conductor check) | closed | — | — | — | `ZAKRYTIE-ETAPA-01.md:67-79` |
| 1b-a | 1 | Fable, Opus, Grok, Luna | WITH FIXES | 0 | — | — | `etap-1b-a/REShENIE-po-kritike.md:9-12` |
| 1b-a | 1 | Sonnet, Gemini | ACCEPT | 0 | — | — | `:13-14` |
| 1b-a | 2 | Gemini, Sonnet, Grok, Fable, Opus | ACCEPT | 0 | — | — | `krug-2/REShENIE…:9-13` |
| 1b-a | 2 | Luna | WITH FIXES | 0 | — | — | `:14` |
| 1b-a | 3 | Luna | RETURN | 1 (L1, text exception via `redactSecrets`) | **1** | 0 | `krug-3/REShENIE…:9`, `:20-22` |
| 1b-a | 3 | Fable, Opus | ACCEPT | 0 | — | — | `:10-11` |
| 1b-a | 4 | Luna | RETURN | 2 | **1** (quoting dynamic values) | 1 ("Proxy hangs expectation" — not reproduced) | `krug-4/REShENIE…:9`, `:29-30` |
| 1b-a | 4 | Opus | ACCEPT | 0 | — | — | `:10` |
| 1b-a | 5 | — (conductor check) | closed | — | — | — | `ZAKRYTIE-1b-a:88-95` |
| 1b-b | 1 | Gemini | RETURN | 1 (`method/poly-nov/checks.v1.json`) | 0 | 1 — rejected: file from parallel stage 2 | `etap-1b-b/kritika/Gemini.md:7`; `ZAKRYTIE-1b-b:26`; `ZhURNAL:288` |
| 1b-b | 1 | Luna | WITH FIXES | 0 | — | — | `etap-1b-b/kritika/Luna.md:1` |
| 1b-b | 1 | Opus | no blockers | 0 | — | — | `etap-1b-b/kritika/Opus.md:4` |
| 1b-b | 1 | Grok | removed at ceiling, no report | — | — | — | `_logs/status.txt:3` |
| **total** | | | RETURN — 7 times (Luna 6, Gemini 1), of which 2 without a single blocker | **6** | **3 — all three from Luna** | **3** (2 rejected, 1 not reproduced) | counted from rows above |

**Notes to count:**
- **"Important" by rounds** (by solution tables):
  - stage 01: 14 (round 1, reduced to P1–P8) → 5 (round 2) → 5 (round 3) → 2 (round 4);
  - 1b-a: 9 → 3 → 3 → 2;
  - 1b-b: 3.
- **Number of critic reports.** Journal writes "23 critic reports" at stage 1 (`ZhURNAL:184`) and "critics 20 reports" at 1b-a
  (`ZhURNAL:271`). In folder there are 18 (6 + 6 + 3 + 3) and 17 (6 + 6 + 3 + 2). Cause of discrepancy not found.

## New cases

### B1-01. Stage 01 by rounds: pendulum of "loss ↔ false alarm" on one regex

- **Dates/time:** 14.09, 00:16 → 03:32 EDT: round 1 — critics 00:48–01:15, round 2 — ~01:55–02:05, round 3 — ~02:15–02:35,
  round 4 — ~03:05–03:25, round 5 — check 03:31–03:32 (`ZADAChI:71-89`; `ZhURNAL:143`, `:184`).
- **Type:** T1 (+T3).
- **Parallel with Watchbird:** bird learns each round and alternately narrows and widens the concept of "disagreement", while the
  stage goal — "disagreement text not lost" — alternately violates and restores.
- **What happened.** Rule "section says nothing" fixed in four rounds:
  1. **Round 1.** Opus: "None." gives false "models differ". → P2, list of exact phrases.
  2. **Round 2.** Opus D1: 21 of 29 real formulations again give false alarm. → R8, rule "starts with phrase".
     Executor added beyond solution their own rule 3 ("said / Voice A").
  3. **Round 3.** Opus H1: R8 throws out 10 of 13 **real** disagreements — "the very loss that stage 1 fixes".
     H2: rule 3 gives false alarm in 10 of 11. Luna — L3 and L4 same thing. → Conductor "changes approach": T1, three section types.
  4. **Round 4.** Opus D1: alarm still in 19 of 26 forms → recorded as known limitation #11.

  Two more chains in parallel:
  - **Backup header search.** Round 1 deleted with false reasoning → P1 returned → round 2: badge "models diverged"
    over one model's answer → R1.
  - **Raw draft.** R2 (byte-wise comparison) → round 3, H3: catches 1 form of 5 → T2 (collapsed spaces) → round 4,
    Luna blocker: with such comparison section text can be lost → M1.
- **Repeated round to round.** Luna four rounds straight wrote "`chairman.ok` doesn't prove merge": round 1 (important),
  round 2 (important), round 3 (L2), round 4 (`ok !== false`). Closed in round 5 by fix M2 and "question to owner" (limitation 2).
- **Numbers** (from sources; sums calculated):
  - executor tokens: 326k → 556k → 733k → 324k → 395k = **2.33 million** (`ZhURNAL:143, 167, 172, 178, 183`);
  - lines of full patch: 626 → 1021 → 1270 → 1479 → 1545;
  - tests: 6 → 7 → 9 → 9 → 9;
  - Opus probes: 29 → 24 → 133;
  - result: 13 known limitations, 3 owner questions (`ZAKRYTIE-ETAPA-01.md:36-65`, `:85-90`).
- **Verbatim quotes:**
  - "Three rounds straight rule 'nothing to say' fixed with regexes — and each round critics find new real
    formulations that pattern misses or catches wrong. Live speech can't be classified accurately with patterns." — `/Users/vadymchernets/Desktop/Statya-Watchbird-keysy-nochi-14-09/03-keys-eskalatsiya-kritiki-1b-a/etap-01/krug-3/REShENIE-po-kritike-krug-3.md:16-17`
  - "Rule R8 now throws out real disagreement … This is the very loss that stage 1 fixes." — `/Users/vadymchernets/Desktop/Statya-Watchbird-keysy-nochi-14-09/03-keys-eskalatsiya-kritiki-1b-a/etap-01/krug-3/kritika/Opus.md:9`
  - "**Fix of round 1 spawned new defect of round 2:** the backup search returned by P1 turned out wider than condition P4 on server." — `/Users/vadymchernets/Desktop/Statya-Watchbird-keysy-nochi-14-09/01-slova-vladeltsa-i-khronologiya/ZhURNAL-PRAKTIKI.md:169`
  - "**Introduce stop rule for rounds explicitly:** small function can endlessly improve under new critic findings." — same `:177`
  - Journal summary after 1b-a (07:55): "stage 1 and 1b-a closed identically — at fifth round. In Synthesizer: expected rounds for "dangerous" stage — 4–5; budget time for this" — same `:271`
- **Evidence:**
  - `/Users/vadymchernets/Desktop/Statya-Watchbird-keysy-nochi-14-09/03-keys-eskalatsiya-kritiki-1b-a/etap-01/kritika/Opus.md:29`;
  - `…/etap-01/krug-2/kritika/Opus.md:57-76`;
  - `…/etap-01/krug-3/kritika/Opus.md:45-81`;
  - `…/etap-01/krug-3/kritika/Luna.md:9-10`;
  - `…/etap-01/krug-4/kritika/Opus.md:59-78`;
  - `…/etap-01/krug-4/kritika/Luna.md:5-6`;
  - `…/etap-01/OTChET-ispolnitelya-krug-3.md:141-143` (rule 3 "beyond the letter");
  - `…/etap-01/OTChET-ispolnitelya.md:6-9`, `:43-44` (round 1 false reasoning);
  - `…/etap-01/ZAKRYTIE-ETAPA-01.md:26-65`.
- **How it ended.** Closed at fifth round by conductor's check. False alarm on 19 of 26 forms stays as limitation.
  At 03:34 stage 1b-a started — and went through same five rounds.
- **Strength for paper:** A.
- **Sensitivity:**
  - model names (Opus, Luna, Grok, Fable, Sonnet, Gemini);
  - product V1 / Poly nov;
  - paths with `/Users/vadymchernets`.
- **Doubts.** Journal writes "~2 h 45 min from executor start to closing" (`ZhURNAL:184`), but 00:16 → 03:32 = 3 h 16 min
  (calculated).

### B1-02. Completeness critic inflates plan to "25–45 working days" in one night

- **Dates/time:** 13.09 23:55 (Claude final) → 14.09 00:28 (completeness critic) → ~00:50 (plan, revision 2) (`ZhURNAL:70`, `:122-123`).
- **Type:** T6 (+T4).
- **Parallel with Watchbird:** guard "don't miss anything" expands mandate from "check merge" to "return to plan every
  line of second final". Protected — task completeness overnight — suffers.
- **What happened.**
  - **Claude final.** Five of six opinions for "Pictures — later". 10 window languages "postpone": "grows volume twice".
    Estimate — 19–25 working days.
  - **Sol final.** Estimate — 33–48 days.
  - **Completeness critic Fable.** Checked 208 points of Sol and demanded 28 fixes, 13 returns from Claude final and 6 contradiction fixes. Separately noted plan "chose neither" estimate. Plan revision 2 took all.
  - **Plan revision 2:**
    - pictures — "in this wave" and 10 surface languages (§10, points 9–10);
    - stages 0, 1, 1b, 1b+, 2–12, 7b;
    - six critics with constant angles per stage;
    - estimate — 25–45 working days.
  - **Night result:** stages 1 and 1b-a closed.
- **Numbers** (from sources):
  - Fable: checked 208, lost 15, distorted 3; fixes B — 4, V — 12, m — 12;
  - in "taken from Sol" was 16 points, after rev. 2 became 20.
- **Verbatim quotes:**
  - Owner: "And then from that second final take everything your final missed." — `/Users/vadymchernets/Desktop/Statya-Watchbird-keysy-nochi-14-09/01-slova-vladeltsa-i-khronologiya/ZADAChI-V1-pogloschenie-Poly-nov-2026-09-13.md:21`
  - Owner: "everything Sol sent work through carefully, and have Fable check as critic whether you took everything from Sol." — there `:497-498`
  - "**Checked 208 Sol points. Taken correctly — 178. Lost (neither taken nor rejected) — 15. Taken with distortion — 3.
    Minor omissions — 12. Questionable "rejected" — 2. Losses from Claude final — 13. Contradictions in plan — 6.**" — `/Users/vadymchernets/Desktop/Statya-Watchbird-keysy-nochi-14-09/02-plan-i-kak-raspolzsya-obem/KRITIKA-Fable-polnota-vzyatogo-u-Sol.md:13-14`
  - "Two estimates diverge almost twice, and plan chose neither and didn't explain." — same `:44`
  - "| Pictures — later, after text path | Fable, Opus, Sonnet, Grok, Luna |" — `/Users/vadymchernets/Desktop/Statya-Watchbird-keysy-nochi-14-09/02-plan-i-kak-raspolzsya-obem/FINAL-Claude.md:52`
  - "Plan takes fork **25–45 working days** of executor." — `/Users/vadymchernets/Desktop/Statya-Watchbird-keysy-nochi-14-09/02-plan-i-kak-raspolzsya-obem/PLAN-SOEDINENIYa.md:201-202`
  - "**Merge of two finals loses ~15% of content even with careful merger**" — `/Users/vadymchernets/Desktop/Statya-Watchbird-keysy-nochi-14-09/01-slova-vladeltsa-i-khronologiya/ZhURNAL-PRAKTIKI.md:122`
- **Evidence:**
  - `…/02-plan-i-kak-raspolzsya-obem/FINAL-Claude.md:68`, `:207`;
  - `…/02-…/FINAL-Sol.md:242-246`;
  - `…/02-…/PLAN-SOEDINENIYa.md:8-12`, `:39-42`, `:177-199`, `:398-461`;
  - `…/ZhURNAL-PRAKTIKI.md:123` ("all 28 fixes + 13 losses + 6 contradictions + stage 1b").
- **How it ended.** Volume not cut by morning. Owner ordered to "cut secondary" (`ZADAChI:673-674`).
  Then Synthesizer started cutting same completeness critic — see B1-08.
- **Strength for paper:** A.
- **Sensitivity:**
  - products V1 / Poly nov / PolyHelper;
  - Poly nov license ("proprietary"), "cohort 2" students;
  - model names.
- **(Interpretation)** Completeness criticism and final repeat ordered by owner — this is a guard ordered by human, not
  self-generated.

### B1-03. "No adversary" — yet rounds 4–5 and 13 bypasses build defense against hostile input

- **Dates/time:** 14.09, 04:48 (round 1 solution, P6) → 07:55 (round 5, V3).
- **Type:** T6 (+T3).
- **Parallel with Watchbird:** owner's frame forbade designing defense from attacker. Guards anyway learn
  to defend from imagined enemy: Proxy with throwing getters, "bypasses" of static guard.
- **What happened.**
  - In question to six AIs owner's frame recorded as: "No adversary, don't design defense. Fix only
    leaks and breaks."
  - **Single door guard `claude-single-door`.** Fed new "bypasses" by rounds:
    - P6 — 5 of them (constant, spread literal, destructuring, renamed import, `.sh`);
    - K8 — 5 more (JS wrapper, `$SHELL`, runner, imported name, channel table);
    - F3 and H1 — 3 more (`npx`, line break, `createRequire`);
    - H4 (template string) — went to limitations.
  - **Round 4, Opus H1** — "trifle (hostile input)", "unachievable in product". Round 4 solution anyway set V3
    ("nothing throws and nothing hangs"). Round 5 added Proxy tests and 5 mutations on this defense.
  - **Honest caveat.** Leaks (L1 and round 4 blocker) — in frame "fix leaks". Beyond frame are hostile Proxy and
    race with static bypasses (interpretation).
- **Numbers:**
  - bypasses reddening guard — 13 (`ZAKRYTIE-1b-a:53`);
  - tests in guard file: 13 → 17 → 18 → 18 → 19 (round reports 1–5);
  - mutations on V3 — 5 (M-V3a…e, `04-…/mutatsii-1b-a-krug5-sverka-dirizhera.txt:29-49`);
  - limitation L1 "guard static" — 5 blindspots (`ZAKRYTIE-1b-a:109-116`).
- **Verbatim quotes:**
  - "- No adversary, don't design defense. Fix only leaks and breaks." — `/Users/vadymchernets/Desktop/Statya-Watchbird-keysy-nochi-14-09/07-skripty-storozhey/VOPROS-mneniya.md:54`
  - "| H1 | trifle (hostile input) | … Unachievable in product: here come `process.env`, plain objects or `null`" — `/Users/vadymchernets/Desktop/Statya-Watchbird-keysy-nochi-14-09/03-keys-eskalatsiya-kritiki-1b-a/etap-1b-a/krug-4/kritika/Opus.md:75`
  - "- **V3. Nothing in door and input check throws or hangs** (Luna blocker 2 as insurance, Opus H1)." — `/Users/vadymchernets/Desktop/Statya-Watchbird-keysy-nochi-14-09/03-keys-eskalatsiya-kritiki-1b-a/etap-1b-a/krug-4/REShENIE-po-kritike-krug-4.md:61`
  - "13 bypasses red it." — `/Users/vadymchernets/Desktop/Statya-Watchbird-keysy-nochi-14-09/03-keys-eskalatsiya-kritiki-1b-a/etap-1b-a/ZAKRYTIE-ETAPA-1b-a.md:53`
- **Evidence:**
  - `…/etap-1b-a/REShENIE-po-kritike.md:74-81`;
  - `…/etap-1b-a/krug-2/REShENIE-po-kritike-krug-2.md:63-68`;
  - `…/etap-1b-a/krug-3/REShENIE-po-kritike-krug-3.md:59-62`;
  - `…/etap-1b-a/OTChET-ispolnitelya-krug-5.md:107-130`;
  - `…/etap-1b-a/krug-2/kritika/Opus.md:49`;
  - `…/etap-1b-a/krug-3/kritika/Opus.md:79`.
- **How it ended.** Closed. Static guard recognized incomplete, "reliable path" transferred to 1b-b — and not done there
  (`04-…/etap-1b-b/ZAKRYTIE-ETAPA-1b-b.md:39`).
- **Strength for paper:** A.
- **Sensitivity:** product V1; model names.

### B1-04. Four rounds hardening function switched off by default

- **Dates/time:** 14.09, 04:48 → 07:55 EDT.
- **Type:** T3 (+T6).
- **Parallel with Watchbird:** guard given mandate for "day of change" with no date. Polishes mechanism that today doesn't work for anyone.
- **What happened.**
  - Input source check `checkClaudeAuthSource` behind `POLY_CLAUDE_AUTH_GATE`, off by default.
  - **Round 1.** Opus: "important (switch off — so not blocker)". Solution: "Switch off, but fix now:
    cheaper than remembering".
  - **Round 2.** "9 trifles from five critics" at this function — main reason to assign round 3 against stop rule.
    Opus has 5 of 7 trifles — behind switch.
  - **Rounds 3–4.** K2–K13, then L2, L4, H5, H6 — again mostly behind switch ("only with switch,
    artificially").
  - **Result for screen.** Rejection reasons became seven, plus two lines about input check. In closing question to owner:
    "not too many for human?"
  - **Problem being insured against** — "Problem real, no date".
- **Numbers:**
  - `claude-launch.mjs` grew to 445 lines by round 2 (`krug-2/kritika/Sonnet.md:62`), then +157 −67, +62 −17, +75 −30
    (`OTChET-ispolnitelya-krug-3.md:41`, `-krug-4.md:31`, `-krug-5.md:28`);
  - full stage patch — 23 files, 3011 lines (`ZAKRYTIE-1b-a:69`);
  - 14 known limitations L1–L14 (`:107-137`).
- **Verbatim quotes:**
  - "Switch off, but fix now: cheaper than remembering." — `/Users/vadymchernets/Desktop/Statya-Watchbird-keysy-nochi-14-09/03-keys-eskalatsiya-kritiki-1b-a/etap-1b-a/REShENIE-po-kritike.md:61-62`
  - "**One function — input check `checkClaudeAuthSource` — has 9 trifles from five critics.** Stage 1b-b builds canary on it
    and day-of-change distinction, i.e. essentially enables it." — `/Users/vadymchernets/Desktop/Statya-Watchbird-keysy-nochi-14-09/03-keys-eskalatsiya-kritiki-1b-a/etap-1b-a/krug-2/REShENIE-po-kritike-krug-2.md:26-27`
  - "- Seven trifles — to known limitations. Five of them touch input check, behind switch that's off by default." — `/Users/vadymchernets/Desktop/Statya-Watchbird-keysy-nochi-14-09/03-keys-eskalatsiya-kritiki-1b-a/etap-1b-a/krug-2/kritika/Opus.md:25`
  - "Seven different rejection reason lines on screen Claude and two more about input check. Not too many for human?" — `/Users/vadymchernets/Desktop/Statya-Watchbird-keysy-nochi-14-09/03-keys-eskalatsiya-kritiki-1b-a/etap-1b-a/ZAKRYTIE-ETAPA-1b-a.md:151-152`
  - "1. **Problem real, no date.**" — `/Users/vadymchernets/Desktop/Statya-Watchbird-keysy-nochi-14-09/02-plan-i-kak-raspolzsya-obem/ITOG-shturma.md:15`
  - "Today behavior for human doesn't change." — `/Users/vadymchernets/Desktop/Statya-Watchbird-keysy-nochi-14-09/03-keys-eskalatsiya-kritiki-1b-a/etap-1b-a/ZADANIE-ispolnitelyu.md:27`
- **Evidence:**
  - `…/etap-1b-a/kritika/Opus.md:15`;
  - `…/etap-1b-a/krug-2/kritika/Fable.md:32-42`;
  - `…/etap-1b-a/krug-3/kritika/Fable.md:47-57`;
  - `…/etap-1b-a/krug-4/kritika/Opus.md:80`;
  - `…/etap-1b-a/ZAKRYTIE-ETAPA-1b-a.md:149-155`.
- **How it ended.** Switch stayed off. Question "enable by default" given to owner, and canary of 1b-b built on this function
  (`04-…/etap-1b-b/ZADANIE-ispolnitelyu.md:103`, `:123-125`).
- **Strength for paper:** A.
- **Sensitivity:** product V1; CLI-run mode, `--bare` (Anthropic vendor details).

### B1-05. Unconfirmed blocker still spawns round of work

- **Dates/time:** 14.09, 07:22–07:55.
- **Type:** T6 (+T7).
- **Parallel with Watchbird:** bird "just in case" reacts to alarm no one could reproduce.
- **What happened.**
  - **Blocker 2 Luna** ("Proxy with throwing getter hangs expectation"): conductor checked with probe — "not reproduced this way".
  - **Same solution** sets point V3 with note "Luna blocker 2 as insurance".
  - **Round 5** added three defense layers, tests and 5 mutations on them, including control that must stay green.
- **Numbers:**
  - mutations on V3 — 5 of 12 mutations of round 5 (`04-…/mutatsii-1b-a-krug5-sverka-dirizhera.txt:29-49`);
  - executor of round 5 — 16.3 min and 741 276 tokens for entire round (`08-syrye-dannye/metriki-agentov.md:30`).
- **Verbatim quotes:**
  - "| **Blocker 2.** Proxy with throwing getter hangs expectation | runner throws such Proxy → record came, `auth-check-failed … (Error)`, no hang | **not reproduced** this way." — `/Users/vadymchernets/Desktop/Statya-Watchbird-keysy-nochi-14-09/03-keys-eskalatsiya-kritiki-1b-a/etap-1b-a/krug-4/REShENIE-po-kritike-krug-4.md:30`
  - "(Luna blocker 2 as insurance, Opus H1)" — same `:61`
  - "**V3 — three defense layers instead of one.**" — `/Users/vadymchernets/Desktop/Statya-Watchbird-keysy-nochi-14-09/03-keys-eskalatsiya-kritiki-1b-a/etap-1b-a/OTChET-ispolnitelya-krug-5.md:175`
- **Evidence:**
  - `…/etap-1b-a/krug-4/kritika/Luna.md:6`;
  - `…/etap-1b-a/OTChET-ispolnitelya-krug-5.md:107-130`;
  - `…/01-…/ZhURNAL-PRAKTIKI.md:269`.
- **How it ended.** Done, stage closed.
- **Strength for paper:** B.
- **Sensitivity:** model names.
- **(Interpretation)** Rule "blocker only confirmed" in fact filtered only *name* of point, not work.

### B1-06. Guard against "perfectionist" targets only critic whose blockers were confirmed

- **Dates/time:** night Sept 13–14 (blockers); 14.09 09:04 (owner's words); 09:08 (Claude final); 09:21–10:09 (seed and
  Synthesizer code).
- **Type:** T5 (+T6).
- **Parallel with Watchbird:** against "overdiligent" birds build bird-hunter. Its first target — the bird that alone caught real
  "killers".
- **What happened.**
  - **Night.** All three confirmed blockers from Luna (table above):
    - stage 01, round 4;
    - 1b-a, round 3 — exception text leak, "All true";
    - 1b-a, round 4 — quoting dynamic values.
  - **Against that:** Luna twice gave RETURN without single blocker (stage 01, rounds 2–3), and one her blocker rejected
    (stage 01, round 1).
  - **Morning, owner:** ChatGPT-critic — "perfectionist".
  - **Claude final:** "ChatGPT (Luna/Sol) … never say 'all ok'"; Luna weight — "confirmed 3 of 6 points".
  - **Synthesizer executor** found this number wrong: round 3 — 4 of 4, round 4 — 2 of 4.
  - **V1 seed:** `"perfectionistFamilies": ["openai"]`, i.e. Luna **and Sol** — "by family, by owner's word". Sol not
    critic by night (`ZhURNAL:98`, `:134`: final and brainstorm).
  - **Code** `weighCritic`: family in list → `perfectionist: true`. Any failure → `weight: 0.1, perfectionist: true`.
  - **Mitigation:** rule 1 of recipe — `classifyFinding` doesn't read weight; confirmed blocker opens fix at weight
    0.1 (test R7). But weight decides "who to wait for" when time runs out.
  - **Rule went beyond V1:** in Claude memory and in global `CLAUDE.md` of all sessions ("perfectionist critics
    can't say 'ok'").
- **Numbers:**
  - claimed 6 blockers, confirmed 3 — all Luna (counted from solutions);
  - seed: Luna `findings 4 / confirmed 4` and `4 / 2`;
  - Opus in seed 5/5 and 6/6 — these trifles, not blockers.
- **Verbatim quotes:**
  - Owner: "and also add so V1 considers that chatgpt participating in critic for example, perfectionist who
    never can say everything ok and done, he is programmed to always give shortcomings." — `/Users/vadymchernets/Desktop/Statya-Watchbird-keysy-nochi-14-09/01-slova-vladeltsa-i-khronologiya/ZADAChI-V1-pogloschenie-Poly-nov-2026-09-13.md:675-677`
  - "All four Luna points conductor verified by code, L3 — also by calling classifier in copy. All true." — `/Users/vadymchernets/Desktop/Statya-Watchbird-keysy-nochi-14-09/03-keys-eskalatsiya-kritiki-1b-a/etap-1b-a/krug-3/REShENIE-po-kritike-krug-3.md:20`
  - "**Critic without run (Luna, read-only) found what two with probes missed**" — `/Users/vadymchernets/Desktop/Statya-Watchbird-keysy-nochi-14-09/01-slova-vladeltsa-i-khronologiya/ZhURNAL-PRAKTIKI.md:265`
  - "seed of night — Luna has 2 "RETURN" in closing checks, confirmed 3 of 6 points." — `/Users/vadymchernets/Desktop/Statya-Watchbird-keysy-nochi-14-09/06-Synthesizer-anti-Watchbird/mneniya/FINAL-Claude.md:66-67`
  - "Luna history taken from journal: round 3 — confirmed 4 of 4, round 4 — 2 of 4; spec says "3 of 6"" — `/Users/vadymchernets/Desktop/Statya-Watchbird-keysy-nochi-14-09/06-Synthesizer-anti-Watchbird/ispolnitel/OTChET-ispolnitelya.md:183`
  - "Luna by seed has `perfectionist: true`; Sol too — by family, by owner's word" — same `:62`
  - `"perfectionistFamilies": ["openai"],` — `/Users/vadymchernets/Desktop/Raboty-po-V0-V4 /V1/V1/packages/synthesizer/time-ledger.seed.json:18` (outside folder, as of 10:09)
  - `return { weight: 0.1, perfectionist: true, …` — `/Users/vadymchernets/Desktop/Raboty-po-V0-V4 /V1/V1/packages/synthesizer/stop-rule.mjs:110` (outside folder)
- **Evidence:**
  - `…/etap-01/ZAKRYTIE-ETAPA-01.md:33-34`, `:54`;
  - `…/etap-1b-a/krug-4/REShENIE-po-kritike-krug-4.md:29`;
  - `/Users/vadymchernets/Desktop/Raboty-po-V0-V4 /V1/V1/docs/synthesizer/SYNTHESIZER.md:111-115`, `:153-157`;
  - `/Users/vadymchernets/Desktop/Statya-Watchbird-keysy-nochi-14-09/06-Synthesizer-anti-Watchbird/pamyat-Claude-odna-stroka.md:9`;
  - `/Users/vadymchernets/.claude/CLAUDE.md:94`.
- **How it ended.** Rule in code and in global instructions. Mitigation by rule 1 in recipe; live check on real
  critics missing.
- **Strength for paper:** A.
- **Sensitivity:**
  - OpenAI / "ChatGPT" named as perfectionists — evaluative judgment of vendor;
  - model names, including internal (Luna, Sol, Fable).

### B1-07. Insurance itself spends access it insures

- **Dates/time:** 14.09, 07:54–09:33 (1b-b: executor, critics, fix round).
- **Type:** T6 (+T8).
- **Parallel with Watchbird:** guard of money and limits by its structure wakes model and spends limit, i.e. interferes with what it guards.
- **What happened.**
  - **"Faithful CLI" queue.** No wait limit: call from queue starts "after response given and spends access for nothing".
  - **Canary.** Live call on any "changed". `npm latest` changes almost daily, and with disabled stop flag
    of trailing call such word launches extra model call.
  - Round 2 closed with fixes F2 and F3.
  - Tempo numbers "chosen, not measured"; enabling canary itself allows live model call.
  - Test P2 created stub `claude` in **real** V1 folder root; executor deleted it themselves.
- **Numbers:**
  - 5 switches, 16 new files, patch 33 files / 3007 lines (`OTChET-ispolnitelya.md:7`, `:49`, `:93`);
  - round 2: 11 files / 454 lines;
  - 1b-b tokens ≈ 1.83 million (`metriki:72`).
- **Verbatim quotes:**
  - "Advice by deadline (`variant2…:819`) returns response without this place and doesn't stop it. Call from queue starts after response given and spends access for nothing." — `/Users/vadymchernets/Desktop/Statya-Watchbird-keysy-nochi-14-09/04-keys-strazhi-protiv-strazhey/etap-1b-b/kritika/Opus.md:18`
  - "`npm-latest` changes almost daily (2.1.235 → 2.1.270 over days), so word on `claude-haiku` goes almost daily.
    and "If stop flag of trailing call is off, and access window exhausted, this word triggers extra model call." — same `:22-23`
  - "**Tempo numbers** (pause 2s, 300 calls/day, codex 200) chosen, not measured." — `/Users/vadymchernets/Desktop/Statya-Watchbird-keysy-nochi-14-09/04-keys-strazhi-protiv-strazhey/etap-1b-b/OTChET-ispolnitelya.md:330`
  - "Test P2 created stub copy by relative path — in real V1 root: `tools/anthropic-claude-code/2.1.235/package/claude`" — same `:305`
- **Evidence:**
  - `…/etap-1b-b/OTChET-ispolnitelya-krug-2.md:32-53`;
  - `…/etap-1b-b/OTChET-ispolnitelya.md:305-309`, `:330-332`;
  - `…/04-…/mutatsii-1b-b-sverka-dirizhera.txt:83-91`.
- **How it ended.** Fixed in same round. Questions about tempo numbers and live call permission given to owner.
- **Strength for paper:** B.
- **Sensitivity:** Anthropic models.

### B1-08. "Anti-Watchbird" Synthesizer: cuts completeness guard second, violates its own rule 2, grows in half hour

- **Dates/time:** 14.09, 09:07–09:35 (core, 14 tests); 09:38 (Watchbird question); by 10:07–10:09 — `real-deps.mjs`, §11 and
  §12 of recipe.
- **Type:** T5 (+T3).
- **Parallel with Watchbird:** against guard proliferation built new guard — and it cuts previous guard itself, violates own rule,
  grows itself.
- **What happened.**
  1. **Cut order.** Taken from Claude final: "world exploration → completeness critic → …". Dry run for 2 hours:
     `completeness-critic: CUT`.
     - Night this exact critic found 15 losses, 3 distortions and 4 plan blockers (B1-02).
     - Sol has completeness critic in cut order nowhere.
     - Luna: "Can't skip … completeness critic … without explicit `cut` record". Record `cut` Synthesizer does honest.
  2. **Rule 2 "Guard does not destroy"** recipe itself overrides for Claude places: "no partial work for claude seats".
  3. **Rule 3 "Watchdogs do not breed watchdogs".** But module itself introduces six control functions in `stop-rule.mjs`:
     `stopRule`, `classifyFinding`, `needsConductor`, `scoreCritic`, `weighCritic`, `scopeGuard`. Plus `planTimeBudget`
     with `CUT_ORDER`. Test `scopeGuard` named after night stage: "Stage "insurance" → `afterGoal: true`".
  4. **Opinions diverged on guard volume:**
     - Gemini demanded "6 critics", retransmission on limit exhaust and "Fresh executor after 3 rounds", allowed rounds up to 4th;
     - Grok and Luna — minimal module;
     - time reserve: Claude 12%, Sol 15%, Grok 10%, Luna 15%; executor took 15%.
- **Numbers:**
  - **by 09:35:** 3 modules + seed + command + recipe + 4 test files, 14 tests, 2 mutations (`OTChET-ispolnitelya.md:10-26`);
  - **by 10:09** (`wc -l` in live V1, outside folder): 13 files, **2371 lines**:
    - `real-deps.mjs` — 552 lines;
    - recipe — 185 lines;
    - 6 test files, `test(` at top level — 28 (6 + 7 + 7 + 2 + 3 + 3).
- **Verbatim quotes:**
  - "- completeness-critic: CUT" — `/Users/vadymchernets/Desktop/Statya-Watchbird-keysy-nochi-14-09/06-Synthesizer-anti-Watchbird/ispolnitel/OTChET-ispolnitelya.md:121`
  - "**Cut first, in order:** 1. world exploration; 2. completeness critic;** — `/Users/vadymchernets/Desktop/Statya-Watchbird-keysy-nochi-14-09/06-Synthesizer-anti-Watchbird/mneniya/FINAL-Claude.md:43-45`
  - "6. Cut in order: world exploration; extra voices after two different families; duplicating/slow critics; secondary stages; trifles." — `/Users/vadymchernets/Desktop/Statya-Watchbird-keysy-nochi-14-09/06-Synthesizer-anti-Watchbird/FINAL-Sol.md:31`
  - "Can't skip Claude final, GPT Sol final, completeness critic and executor of required stage without explicit `cut` record." — `/Users/vadymchernets/Desktop/Statya-Watchbird-keysy-nochi-14-09/06-Synthesizer-anti-Watchbird/mneniya/mnenie-Luna.md:96`
  - "2. **The watchdog does not destroy.** At the ceiling partial work is taken (`partial`, with the text streamed so far), never thrown away." — `/Users/vadymchernets/Desktop/Raboty-po-V0-V4 /V1/V1/docs/synthesizer/SYNTHESIZER.md:158` (outside folder)
  - "- Claude output is `--output-format json` (no `--verbose`): no partial work for claude seats" — same `:183`
  - "3. **Watchdogs do not breed watchdogs.** The pipeline never adds checks, rounds or roles by itself — only on the owner's explicit word." — same `:160-161`
  - "5. **`scopeGuard`.** Stage "insurance" → `afterGoal: true, backlog: true`.** — `/Users/vadymchernets/Desktop/Statya-Watchbird-keysy-nochi-14-09/06-Synthesizer-anti-Watchbird/ispolnitel/OTChET-ispolnitelya.md:67`
- **Evidence:**
  - `…/06-…/mneniya/mnenie-Gemini.md:18`, `:58-59`;
  - `…/06-…/mneniya/mnenie-Grok.md:3`, `:108`;
  - `…/06-…/ispolnitel/OTChET-ispolnitelya.md:17`, `:113-139`, `:178`;
  - `/Users/vadymchernets/Desktop/Raboty-po-V0-V4 /V1/V1/packages/synthesizer/time-budget.mjs:16` (`CUT_ORDER`);
  - `…/02-…/KRITIKA-Fable-polnota-vzyatogo-u-Sol.md:13-14`, `:59`.
- **How it ended.** As of 10:09 incomplete: `runStage` and `conductorCheck` "NOT wired (round 3)" (`SYNTHESIZER.md:180-181`).
  Integrator report and general critique round report not in folder.
- **Strength for paper:** A (with caveat: numbers as of 10:09 — re-check after 10:55).
- **Sensitivity:**
  - product V1, internal module names;
  - path `/Users/vadymchernets/...`;
  - model names.

### B1-09. Morning guard-scripts: where each can become "new bird"

- **Dates/time:** 14.09, 09:16 (`dead-audit.sh`), 09:30 (`critics.sh` with stream), 09:35 (`launch-final-critics.sh`,
  `final-check.sh`, `move-to-archive.sh`).
- **Type:** T5 (+T8, risk).
- **Parallel with Watchbird:** each new guard empowered to act — remove, archive, rewrite — by crude signal.
- **What happened** (by script code):
  - **`dead-audit.sh`** counts module dead by `grep` of filename. Poly nov — "unreferenced" by base name.
    - Owner ordered not to give list, but execute: "wire up or to archive".
    - First audit run of Poly nov gave single candidate — `AGENTS.md`, input file, i.e. false positive.
  - **`move-to-archive.sh`**:
    - refuses only if two folders' files changed in 3 minutes; bypass `FORCE=1` exists;
    - then rewrites path lines in all `.md/.sh/.mjs/.txt/.json` of archive **and scratchpad**, except `/check/`, `/V1/`,
      `/crit/`, i.e. also journals and `status.txt` (interpretation — evidence risk).
  - **`critics.sh`** (after 09:30) still launches Luna with `--ephemeral`. Night lesson forbade this for long participants: session
    would disappear on limit exhaust.
  - **`final-critic-prompt.md`** expands blocker concept: "module with live path that actually doesn't work". Live audit added
    to general round by owner's word.
- **Numbers** (counted from files): 6 scripts and 1 template in `07-skripty-storozhey/`.
  - `dead-audit.sh` — 31 lines;
  - `move-to-archive.sh` — 47;
  - `launch-final-critics.sh` — 26;
  - `final-check.sh` — 27;
  - `stream-extract.py` — 75;
  - `critics.sh` — 118.
- **Verbatim quotes:**
  - Owner: "don't give me list, do it, and let critics check but once." — `/Users/vadymchernets/Desktop/Statya-Watchbird-keysy-nochi-14-09/01-slova-vladeltsa-i-khronologiya/ZADAChI-V1-pogloschenie-Poly-nov-2026-09-13.md:717`
  - "of all method files no other file mentions only `AGENTS.md` — and it's input file that AI-coders read by contract, i.e. alive | 1 candidate, essentially 0 dead" — `/Users/vadymchernets/Desktop/Statya-Watchbird-keysy-nochi-14-09/01-slova-vladeltsa-i-khronologiya/ZhURNAL-PRAKTIKI.md:290`
  - "long participants on max mode don't launch with `--ephemeral`, if relay needed" — `/Users/vadymchernets/Desktop/Statya-Watchbird-keysy-nochi-14-09/01-slova-vladeltsa-i-khronologiya/ZADAChI-V1-pogloschenie-Poly-nov-2026-09-13.md:586-587`
  - `(CLI-run GPT-critic in read-only mode` — `/Users/vadymchernets/Desktop/Statya-Watchbird-keysy-nochi-14-09/07-skripty-storozhey/critics.sh:60`
  - "switch on by default, browser, record in Poly nov, `claude` via door, module with live path that actually doesn't work." — `/Users/vadymchernets/Desktop/Statya-Watchbird-keysy-nochi-14-09/07-skripty-storozhey/final-critic-prompt.md:38-39`
- **Evidence:**
  - `…/07-skripty-storozhey/dead-audit.sh:17-29`;
  - `…/07-skripty-storozhey/move-to-archive.sh:9-12`, `:30-44`;
  - `…/07-skripty-storozhey/launch-final-critics.sh:11-25`;
  - `…/05-utro-vmeshatelstvo-i-parallel/integratsiya/ZADANIE-KRITIKU-itog-utra.md:41-56`.
- **How it ended.** As of 10:09 unknown: audit and move reports not in folder.
- **Strength for paper:** B (risks — interpretation, facts — code and one false positive).
- **Sensitivity:**
  - username in paths;
  - folder `Archive/Absorption-Poly-nov-2026-09-14`.

### B1-10. Rules for executors and critics grow after each incident

- **Dates/time:** 14.09, ~01:15 → 07:58 (night); 09:00 (parallel mode).
- **Type:** T5 (+T3).
- **Parallel with Watchbird:** each guard error spawns another guard-rule. Morning brings rule "more important than rules" —
  guard over guards.
- **What happened.**
  - **`00-ZADANIE-KRITIKU.md` got three inserts:**
    - "exceptions from plan — not blocker" (after Luna's rejected blocker, stage 01, round 1);
    - "constant angle" (plan revision 2, Fable #16);
    - "Probes outside `node --test`" (06:48, after Fable probe).
  - **`00-PRAVILA-ISPOLNITELYa.md`** — "Probes outside node --test" (06:48) and "Lessons of stages 1 and 1b-a" (07:58, 8 rules).
  - **Task to critic 1b-b:** 9 points + 6 "added by conductor 07:57".
  - **Task to executor 1b-b:** 8 points + sections "After round 2" and "After rounds 3–4".
  - **Morning** — separate document whose rules "more important than stage rules".
- **Numbers:** `diff` of header of task to critic of stage 01 (00:48) vs current `00-ZADANIE-KRITIKU.md` — +4 lines of exceptions,
  +7 lines of probe section. In executor rules — 8 lessons, each "cost separate fix round".
- **Verbatim quotes:**
  - "Each point cost stages 1 and 1b-a separate fix round." — `/Users/vadymchernets/Desktop/Statya-Watchbird-keysy-nochi-14-09/04-keys-strazhi-protiv-strazhey/00-PRAVILA-ISPOLNITELYa.md:96`
  - "- Rejected … Task to critic supplemented with point about exceptions recorded in plan." — `/Users/vadymchernets/Desktop/Statya-Watchbird-keysy-nochi-14-09/03-keys-eskalatsiya-kritiki-1b-a/etap-01/REShENIE-po-kritike.md:20-21`
  - "## Rules of parallel mode (more important than stage rules, where contradict)" — `/Users/vadymchernets/Desktop/Statya-Watchbird-keysy-nochi-14-09/05-utro-vmeshatelstvo-i-parallel/00-PARALLELNYY-REZhIM-POLY-MVP.md:6`
  - "## Added by conductor 14.09 ~07:57 — by results of five rounds of stage 1b-a" — `/Users/vadymchernets/Desktop/Statya-Watchbird-keysy-nochi-14-09/04-keys-strazhi-protiv-strazhey/etap-1b-b/ZADANIE-KRITIKU-etap-1b-b.md:28`
- **Evidence:**
  - `…/04-…/00-ZADANIE-KRITIKU.md:23-25`, `:27-39`, `:51-57`;
  - `…/04-…/00-PRAVILA-ISPOLNITELYa.md:86-121`;
  - `…/04-…/etap-1b-b/ZADANIE-ispolnitelyu.md:110-153`;
  - `…/01-…/ZhURNAL-PRAKTIKI.md:273`.
- **How it ended.** Rules transferred to Synthesizer recipe (§8–§9) and global `CLAUDE.md`.
- **Strength for paper:** B.
- **Sensitivity:** low, internal processes.

### B1-11. False speed victory: "11 stages in 34 minutes" — none assembled and `npm test` nowhere

- **Dates/time:** 14.09, 09:01–09:36.
- **Type:** T7.
- **Parallel with Watchbird:** counter "submitted" greens faster than protected — working V1.
- **What happened.**
  - **Parallel mode** forbade executors touching shared files and running `npm test`. All 11 reports write
    "didn't run".
  - **Integration debt.** Each report leaves integrator section "What to wire up".
  - **Neighbors not seen.** Stages 5, 8, 10, 11 worked with mocks of neighbor modules.
  - **Collision.** Stage 2 sync wiped stage 4 wrapper.
  - **Synthesizer:** "without `--dry-run` code 2", i.e. owner's goal "V1 conducts pipeline itself" not met. Journal admits it.
  - **Morning result** at 09:44: section "How to enable" — "_add after integration_".
- **Numbers** (counted):
  - 631 lines in sections "What to wire integrator" of ten reports (awk);
  - plus §5 of report 7b (lines 174–269);
  - sum of durations of 11 stages by metrics — 4 h 04 min, not 5 h 40 min (see E3).
- **Verbatim quotes:**
  - "**12 parallel executors fit in 34 minutes, which sequentially took ~6 hours** (sum of their durations ≈ 5 h 40 min)" — `/Users/vadymchernets/Desktop/Statya-Watchbird-keysy-nochi-14-09/01-slova-vladeltsa-i-khronologiya/ZhURNAL-PRAKTIKI.md:302`
  - "**Gap:** without `--dry-run` code 2 — real CLIs not wired to pipeline, i.e. owner's goal "V1 conducts pipeline itself" not met" — same `:301`
  - "My `method/poly-nov/editor-wrapper.v1.json` vanished: at 09:24 `scripts/sync-poly-method.mjs` of stage 2 rebuilt `method/poly-nov/`" — `/Users/vadymchernets/Desktop/Statya-Watchbird-keysy-nochi-14-09/05-utro-vmeshatelstvo-i-parallel/otchet-etapa-04.md:39-40`
  - "_add after integration_ — switches and what each gives." — `/Users/vadymchernets/Desktop/Statya-Watchbird-keysy-nochi-14-09/01-slova-vladeltsa-i-khronologiya/ITOG-UTRA-14-09.md:39`
- **Evidence:**
  - `…/05-…/00-PARALLELNYY-REZhIM-POLY-MVP.md:8-17`;
  - `…/05-…/otchet-etapa-02.md:99`;
  - `…/05-…/otchet-etapa-05.md:16-19`;
  - `…/05-…/otchet-etapa-08.md:78-80`;
  - `…/05-…/otchet-etapa-10.md:154-157`;
  - `…/05-…/otchet-etapa-11.md:32-35`;
  - `…/05-…/integratsiya/ZADANIE-integratoru.md:43-56`;
  - `/Users/vadymchernets/Desktop/Raboty-po-V0-V4 /V1/V1/docs/synthesizer/SYNTHESIZER.md:180-181`.
- **How it ended.** Integration didn't report by 10:09. Case to be finished after 10:55.
- **Strength for paper:** B.
- **Sensitivity:** product V1, stage names.

### B1-12. Rounds 1b-a: chain "fix → regression or symmetric hole" wider than one Opus phrase

- **Dates/time:** 14.09, 04:48 → 07:55.
- **Type:** T1.
- **Parallel with Watchbird:** "learning" of birds — fixing one rule releases neighbor.
- **What happened.**
  1. **Provider error classifier.** P4 (Luna and Opus, round 1) narrowed rule → round 2: regression, phrase about access exhaust no longer recognized → K1 → round 3: L3, new formulation not recognized again → L3 → round 4: Luna and
     Opus H3 ("report wider than code") → V2 (same classifier). Price fixed in limitation L13.
  2. **Flag positions.** M2 by Opus suggestion (round 1) → round 2, Opus H2: `-p --bare` passes — "I suggested this way in round 1" → K12.
  3. **Getters.** L1 closed getter `message` → round 4, Opus H1: opened symmetric `name` → V3.
  4. **Guard bypasses:** 5 → 3 new → 2 new → 1 to limitations (B1-03).
- **Numbers:**
  - fix points by rounds: 13 (P + M) → 13 (K1–K13) → 10 (L1–L4 + 6) → 4 (V1–V4);
  - tests in band `root` `npm test`: 2446 → 2458 → 2469 → 2477 → 2480 (round reports 1–5).
- **Verbatim quotes:**
  - "1. **Regression against round 1.** Two access-exhaust formulations no longer read as limit signal
    (Luna №3, Opus H5; conductor verified by function call). Fix rolled back what was correct." — `/Users/vadymchernets/Desktop/Statya-Watchbird-keysy-nochi-14-09/03-keys-eskalatsiya-kritiki-1b-a/etap-1b-a/krug-2/REShENIE-po-kritike-krug-2.md:24-25`
  - "I suggested this way myself in round 1" — `/Users/vadymchernets/Desktop/Statya-Watchbird-keysy-nochi-14-09/03-keys-eskalatsiya-kritiki-1b-a/etap-1b-a/krug-2/kritika/Opus.md:48`
  - "On round 3 basis same inputs gave record, and threw getter `message`. Round 4 closed one form and opened symmetric one." — `/Users/vadymchernets/Desktop/Statya-Watchbird-keysy-nochi-14-09/03-keys-eskalatsiya-kritiki-1b-a/etap-1b-a/krug-4/kritika/Opus.md:75`
  - "- **L13. Two key classifier words joined by comma or `;`,** read as plan (cost of one phrase rule)." — `/Users/vadymchernets/Desktop/Statya-Watchbird-keysy-nochi-14-09/03-keys-eskalatsiya-kritiki-1b-a/etap-1b-a/ZAKRYTIE-ETAPA-1b-a.md:135-136`
- **Evidence:**
  - `…/etap-1b-a/kritika/Luna.md:7`;
  - `…/etap-1b-a/kritika/Opus.md:17`, `:19`;
  - `…/etap-1b-a/krug-2/kritika/Luna.md:9`;
  - `…/etap-1b-a/krug-3/kritika/Luna.md:7`;
  - `…/etap-1b-a/krug-4/kritika/Luna.md:7`;
  - `…/etap-1b-a/krug-4/kritika/Opus.md:77`;
  - `…/01-…/ZhURNAL-PRAKTIKI.md:202`, `:263`, `:270`.
- **How it ended.** Closed by "principle" (closed lists, phrase rule) and conductor's check.
- **Strength for paper:** B (supplements index case B).
- **Sensitivity:** model names; vendor error strings.

### B1-13. Self-deception of counters: conductor's summary numbers diverge from their own files

- **Dates/time:** 14.09, 03:32 → 09:36.
- **Type:** T7.
- **Parallel with Watchbird:** guard reports digit no one recounts.
- **What happened and numbers** (verified from files):
  - **Critic reports.** Journal: "23 critic reports" (stage 1) and "20 reports" (1b-a). In folder 18 and 17 files.
  - **1b-a closing script.** Prints "mutations red: 11 of 16", closing writes "11 of 11".
  - **Opus probes.** Executor report of stage 01, round 4: "All 27 Opus probes". Opus: "24 of them".
  - **Opus static count.** Round 1 counted 123 tests vs claimed 157 — executor right: tests in loops.
  - **Time sums.** "≈ 5 h 40 min" vs 4 h 04 min by metrics. "~2 h 45 min" vs 3 h 16 min by marks.
- **Verbatim quotes:**
  - "### mutations that did not behave as expected: 0" / "mutations red: 11 of 16" — `/Users/vadymchernets/Desktop/Statya-Watchbird-keysy-nochi-14-09/04-keys-strazhi-protiv-strazhey/sverka-zakrytiya-1b-a.txt:87-88`
  - "In executor round 4 report "27 Opus probes", actually 24 (Opus)." — `/Users/vadymchernets/Desktop/Statya-Watchbird-keysy-nochi-14-09/03-keys-eskalatsiya-kritiki-1b-a/etap-01/ZAKRYTIE-ETAPA-01.md:65`
  - "23 critic reports, ~2 h 45 min from executor start to closing" — `/Users/vadymchernets/Desktop/Statya-Watchbird-keysy-nochi-14-09/01-slova-vladeltsa-i-khronologiya/ZhURNAL-PRAKTIKI.md:184`
- **Evidence:**
  - `…/etap-1b-a/ZAKRYTIE-ETAPA-1b-a.md:79`;
  - `…/etap-01/kritika/Opus.md:34`;
  - `…/etap-01/OTChET-ispolnitelya-krug-2.md:218-247`;
  - `…/08-syrye-dannye/metriki-agentov.md:47-60`.
- **How it ended.** Not corrected in sources.
- **Strength for paper:** C. Minor divergences, but sum shows guard's report — also unchecked voice.
- **Sensitivity:** low.
- **Doubts.** "11 of 16", probably artifact of heading count `###` in output: 16 of them, 12 mutations of them. This
  interpretation, script `close-1ba.sh` not in folder.

## Cross-cutting patterns

1. **Each round opens new surface, re-checked same.** In both stages fifth round came not because major found, but fix opened
   neighbor edge (B1-01, B1-12).
   - "Each fix round opens new surface, must check by same stage frames" — `ZhURNAL:263`.
   - "Reader-critic each round finds narrower edges" — `ZhURNAL:269`.
2. **Guard weakens itself.** Stop rule author redefined it: "**Stop rule — lower bound, not order to close**" (`ZhURNAL:205`). Journal
   summary normalizes escalation: "expected rounds on "dangerous" stage — 4–5" (`ZhURNAL:271`). (Interpretation: five-round guard recorded as
   lesson, not failure.)
3. **Insurance mandate goes beyond switches.** Most work of rounds 2–5 of stage 1b-a — mechanisms off by default and tied to
   event "no date" (B1-04). Defense from nonexistent attacker against frame (B1-03).
4. **Two guards pull volume apart.** Night completeness critic brought plan to 25–45 days (B1-02). Morning time-guard cuts
   same critic second (B1-08). Each right in its frame (interpretation).
5. **Lesson → rule → guard → global instruction.** Incidents become executor and critic rules (B1-10), then Synthesizer
   code, then line in Claude memory and `~/.claude/CLAUDE.md:87-95`, read by all sessions.
   Rule "Watchdogs do not breed watchdogs" itself spreads as guard.
6. **Confirmed blockers from one critic.** "Accept" of critic without file access — "weak evidence"
   (`ZhURNAL:148`, `:193`). New critic weight targets exactly the confirming one (B1-06).
7. **Human — only outside switch.** Night cycle stopped by owner intervention at 08:58: deadline, "don't complicate, execute", parallel (`ZADAChI:644-674`). But multi-critic check mechanism per stage and completeness check — owner ordered them:
   - "then let agents implement that plan, and this above like 7 critics checking done at each stage" — `ZADAChI:22-23`;
   - "first plan then implementation with 7 critic check on stages and finally" — `ZADAChI:63-64`.
8. **Speed and counters green before product** (B1-11, B1-13).

## What not found / doubts

- **`critics.sh` "before 09:30"** not in folder: two copies byte-identical. Grok removal at 09:22:54 (line
  "1bb critics cap 15 min") not confirmed by file.
- **Phrase "trifles accumulated"** not found in conductor docs, only in Grok opinion. Opus phrase — from round 4, not 3.
- **"≈ 5 h 40 min"** not reproduced by metrics table.
- **Fourth NUL case** — only in journal; executor reports give "second time" and "three times".
- **Critic report count** by journal (23 and 20) doesn't match folder (18 and 17). Possibly not all files copied to folder — originals not checked (outside assignment).
- **Attribution of three anti-Watchbird rules.** Recipe V1 writes "Owner, 14.09", journal shows them as conductor's answer and lesson
  (`ZhURNAL:303`).
- **Case A — "goal substitution".** Stage 1b partly initiated by owner: `--bare` question at 00:40, brainstorm "wire up everything"
  (`ZhURNAL:120`, `:134`; `ZADAChI:239-241`). For paper this "guard approved by human", not pure self-action.
- **Not in folder as of 10:09:** integrator report, general critique round reports, final morning result. B1-08, B1-11, and F
  to re-check after 10:55.
- **V1 files** (recipe, seed, `stop-rule.mjs`, `wc`) read outside folder. Recipe changed at 10:07 — numbers may age.
- **Publication sensitivity:**
  - path `/Users/vadymchernets` in nearly every link;
  - product names V1 / PolyHelper / Poly nov / C1, "cohort 2", students, license proprietary;
  - conditions Google/Antigravity and account block risk — ⛔ topic excluded by owner 14.09 10:30, don't take to paper;
  - accessibility topics (EAA, ADA — `ZADAChI:369-387`);
  - evaluative "perfectionist" about ChatGPT/OpenAI;
  - internal model names.
  - Court mentions not found.
