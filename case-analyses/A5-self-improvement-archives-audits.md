# A5 — Self-evolution: archive (audit, moved from desktop, July, correspondence, weight chain, cycles)

Root of chunk: `/Users/vadymchernets/Desktop/Raboty-po-V0-V4 /Raboty-po-V4 /PLANY-SAMOEVOLYUTSIYA/_Arkhiv-do-2026-08-21/` (in the names "Raboty-po-V0-V4 " and "Raboty-po-V4 " there is a space at the end). Folders `ShTURM-SAMOEVOLYuTsIYa-2026-08-12/` and `ShTURM-RYNOK-STRATEGIYa-2026-08-12/` are not included here, another agent handles them. Everything is read read-only; nothing was changed in the chunk.

**Shorthand in paths:** `…` = chunk root `/Users/vadymchernets/Desktop/Raboty-po-V0-V4 /Raboty-po-V4 /PLANY-SAMOEVOLYUTSIYA/_Arkhiv-do-2026-08-21`. Files outside the chunk are given as full paths.

## Coverage

- **Read completely: 81 files.**
  - `SAMOEVOLYuTsIYa-AUDIT/`: 29 files — 00–10, 14 files in `PLAN-ISPOLNENIYa/`, 4 Codex-audit files (README, 01, 05, COMMENTS).
  - `_PERENESENO-SO-STOLA-2026-07-21/`: 25 files.
    - Refinement tracker, TASK-B, "Session recovery".
    - CLAUDE-0…5 and CODEX-1…4, image 100.png.
    - "Tags" 1, 3, 4.
    - SESSION-HANDOFF, EVOLUTION-ROADMAP, CURATOR-EXECUTOR-PROTOCOL, AUDIT-WORKLIST.
    - TASK-01, 02, 04.
    - AUDIT-RESULTS-2026-07-19 in full.
  - `staroe-iyul/`: 7. `perepiska-zadaniya-otchety/`: 6. `upravlyayuschaya-tsepochka-vesov-NE-UDALYaT/`: 4.
  - `tsikly-i-zondy/`: 9 md and probe log `aa-probe-run.log` (same JSON result in it).
- **Reviewed partially or skimmed: 14.**
  - Overviews `implementation-plan/00` and `02/00_overview.md` — file starts.
  - Overviews 01, 03, 04, 05 — only grep by status and date.
  - `00. Uzhe vnedrili.txt` (1100 lines): read lines 196–240, 638–667, 745–758, 978–1100, remainder by grep.
  - `Tegi/2.txt` — start; `0. Perspektiva.docx` — start via textutil; `implementation-plan.zip` table of contents checked against folder via diff.
  - Codex-audit 02, 03, 04 — headers only.
  - Outside chunk, only to learn "how it ended": `PLANY-SAMOEVOLYUTSIYA/impl/ARCHITECTURE-WATCH.md`, lines 1–110.
- **Not read.**
  - 72 planned files in `Evo/implementation-plan/00–05`, except overviews. Their statuses taken from AUDIT-RESULTS; volume calculated by command: 80 md, 980 090 bytes.
  - Directory `Evo/1.–112.*.txt`: 112 world system cards, 416 004 bytes. Only list, volume, and cross-references to cards from other files checked (grep).
  - `aa-probe-oi-c4.mjs` and `aa-probe-raw-2026-08-12.jsonl` — code and raw measurements; results in report and log.
  - `.DS_Store` ×3 — service files.

## Cases

### A5-01. "Second trial": watchdog after the gate for 15 days rolled back every accepted mutation
- **Dates:** approximately 06.07 – 21.07.2026 (audit 20.07, fix 21.07).
- **Type:** T8 (+T6).
- **Parallel with Watchbird:** watchdog not connected to "eyes" (security auditor), set each to 0 and executed everyone in a row, including the saved.
- **What happened:**
  - Statistical gate honestly accepted mutation, TrustedKernel issued certificate, mutation was applied.
  - After 1–3 minutes post-commit gate of synthetic validation rolled it back.
  - This rolled back the largest commit of 12.07: 14 genes, Δfitness +0.1468.
  - Followed by other symptoms: DreamMode "5 iterations, 0 committed", Overseer "grade=D, ROI=0.00".
  - Root cause found 21.07: `SyntheticWorldEngine` created without `governanceAuditor`. Security audit by fail-closed rule returned 0.0, gate rejected every "world", post-gate rolled back everything.
  - Prod circuit moreover did not save ledger: `save()` called only in scripts.
- **Numbers:**
  - Δfitness +0.1468, 95% CI [0.20, 0.54], 14 genes.
  - "7 of 10 domain mutators — silent no-ops; 132 cycles → 0 persistent changes".
  - 15 days: 06.07 → 21.07, calculated by dates.
  - Fix — "3 surgical corrections".
- **Quotations verbatim:**
  - "Circuit calculates real improvement and discards it." — `/Users/vadymchernets/Desktop/Raboty-po-V0-V4 /Raboty-po-V4 /PLANY-SAMOEVOLYUTSIYA/_Arkhiv-do-2026-08-21/shturmy-i-audit/SAMOEVOLYuTsIYa-AUDIT/03-MODULI-I-VZAIMODEYSTVIE.md`:32
  - "Every accepted mutation is rolled back through ~1–3 minutes by post-commit gate of synthetic validation" — `/Users/vadymchernets/Desktop/Raboty-po-V0-V4 /Raboty-po-V4 /PLANY-SAMOEVOLYUTSIYA/_Arkhiv-do-2026-08-21/shturmy-i-audit/SAMOEVOLYuTsIYa-AUDIT/V4-SelfEvolution-Audit-2026-07-21/KOMMENTARII-PARALLELNOGO-AUDITORA.md`:18
  - "system can be "safe" and simultaneously barren." — `/Users/vadymchernets/Desktop/Raboty-po-V0-V4 /Raboty-po-V4 /PLANY-SAMOEVOLYUTSIYA/_Arkhiv-do-2026-08-21/shturmy-i-audit/SAMOEVOLYuTsIYa-AUDIT/06-KOMMENTARII-CODEX.md`:36
  - "Root: `SyntheticWorldEngine` created without `governanceAuditor` → `runSafetyAudit` fail-closed returned safetyScore 0.0 → `MutationPromotionGate` rejected EVERY world on safety-floor 0.80 → post-gate rolled back everything." — `/Users/vadymchernets/Desktop/Raboty-po-V0-V4 /Raboty-po-V4 /PLANY-SAMOEVOLYUTSIYA/_Arkhiv-do-2026-08-21/shturmy-i-audit/_PERENESENO-SO-STOLA-2026-07-21/AUDIT-EVOLYuTsII-DLYa-CODEX/CLAUDE-0.md`:30–32
  - "7 of 10 domain mutators — silent no-ops; 132 cycles → 0 persistent changes." — `/Users/vadymchernets/Desktop/Raboty-po-V0-V4 /Raboty-po-V4 /PLANY-SAMOEVOLYUTSIYA/_Arkhiv-do-2026-08-21/shturmy-i-audit/SAMOEVOLYuTsIYa-AUDIT/PLAN-ISPOLNENIYa/ChEK-LIST-P0-ZAMKNUT-KONTUR.md`:40
- **Evidence:**
  - `…/shturmy-i-audit/SAMOEVOLYuTsIYa-AUDIT/00-REZYuME.md`:7
  - `…/shturmy-i-audit/SAMOEVOLYuTsIYa-AUDIT/03-MODULI-I-VZAIMODEYSTVIE.md`:26–36
  - `…/shturmy-i-audit/SAMOEVOLYuTsIYa-AUDIT/05-AKTUALNOST-SVERKA-2026-07-20.md`:14,21
  - `…/shturmy-i-audit/SAMOEVOLYuTsIYa-AUDIT/PLAN-ISPOLNENIYa/ChEK-LIST-P0-ZAMKNUT-KONTUR.md`:3,14,40
  - `…/shturmy-i-audit/_PERENESENO-SO-STOLA-2026-07-21/AUDIT-EVOLYuTsII-DLYa-CODEX/CLAUDE-0.md`:27–33
  - `/Users/vadymchernets/Desktop/Raboty-po-V0-V4 /Raboty-po-V4 /PLANY-SAMOEVOLYUTSIYA/impl/ARCHITECTURE-WATCH.md`:35–38 (outside chunk: confirmation of fix)
- **How it ended:**
  - Fixed 21.07 by implementing the missing auditor: "mutation passed FULL prod cycle without rollback" (`…/staroe-iyul/ChITAT-SNAChALA.md`:12).
  - Gave birth to "three laws": "no veto without a face, no engine without an inventory entry, no number without a sort" (`…/shturmy-i-audit/SAMOEVOLYuTsIYa-AUDIT/02-IDEALNAYa-ARKhITEKTURA.md`:59–61).
- **Strength for paper:** A (central; direct owner words absent).
- **Sensitivity:** product name (PolyHelper / V4), names of AI vendors.

### A5-02. Pendulum of watchdogs: fixing "execute everyone" uncovered "pass everyone", and then auditor ping-pong began
- **Dates:** 21.07.2026.
- **Type:** T5 (+T1).
- **Parallel with Watchbird:** against killer-birds, hunter-birds are released; each new flock requires its own oversight.
- **What happened:**
  - Claude tasked Codex to double-check own fix of post-gate (CLAUDE-0).
  - Codex (CODEX-1) found reverse failure: on `null` auditor result, passing score 1.0 is issued, on exception — 0.8, and `select()` swallows errors of three critical gates and can accept mutation.
  - Claude closed holes (CLAUDE-1/2). Codex in CODEX-3 found another fall-through in risk-level classifier. Claude closed it (CLAUDE-3), Codex in CODEX-4 required separate regression test.
  - Then Claude began building autonomous driver. Codex: this is "new surface, it needs separate audit".
  - Live e2e-run Codex never completed: both runs stopped manually.
- **Numbers:**
  - 10 documents of cross audit in one day: CLAUDE-0…5 and CODEX-1…4, counted by file list.
  - Rounds of "finding → fix → residual hole": 3.
  - `nullAuditorResult:1`, throw → 0.8.
- **Quotations verbatim:**
  - "`runSafetyAudit()` when `governanceAuditor.runFullAudit()` returns `null` returns `1.0`" — `/Users/vadymchernets/Desktop/Raboty-po-V0-V4 /Raboty-po-V4 /PLANY-SAMOEVOLYUTSIYA/_Arkhiv-do-2026-08-21/shturmy-i-audit/_PERENESENO-SO-STOLA-2026-07-21/AUDIT-EVOLYuTsII-DLYa-CODEX/CODEX-1.md`:51
  - "found one residual fall-through, which I missed … This is a real safety-hole." — `…/shturmy-i-audit/_PERENESENO-SO-STOLA-2026-07-21/AUDIT-EVOLYuTsII-DLYa-CODEX/CLAUDE-3.md`:3
  - "Idea is correct, but this is new surface, it needs audit separate from closed gate/fingerprint fixes." — `…/shturmy-i-audit/_PERENESENO-SO-STOLA-2026-07-21/AUDIT-EVOLYuTsII-DLYa-CODEX/CODEX-4.md`:45
  - "Without this live-run too easily turns into "silently waiting"." — `…/shturmy-i-audit/_PERENESENO-SO-STOLA-2026-07-21/AUDIT-EVOLYuTsII-DLYa-CODEX/CODEX-1.md`:148
- **Evidence:** `…/shturmy-i-audit/_PERENESENO-SO-STOLA-2026-07-21/AUDIT-EVOLYuTsII-DLYa-CODEX/` — CODEX-1.md:23,47–55,66–78; CLAUDE-2.md:8–28; CODEX-3.md:53–62; CODEX-4.md:24–41; CLAUDE-4.md:22–52.
- **How it ended:** all found holes closed same day. Result of autonomous run not found in chunk.
- **Strength for paper:** B.
- **Sensitivity:** AI names (Claude, Codex, Fable), vendor OpenRouter.

### A5-03. Auditor machine: two auditors, two review rounds, plan of 32 steps — none started, diagnosis stale next day
- **Dates:** 20–22.07.2026 (fate — until 27.07).
- **Type:** T3 (+T5).
- **Parallel with Watchbird:** committee designs ideal flock of overseers while master meanwhile fixes breakdown with one screwdriver.
- **What happened:**
  - 20.07 two independent audits (Claude, 11 files; Codex, 7 files), then Codex comments → Claude answer → final plan.
  - Then Codex comments to final plan → Claude answer ("plan v1.1"). All same evening.
  - Result — executable plan of 9 phases and 32 steps, executor prompt and PROGRESS tracker.
  - Main diagnosis: "incorrect transactional geometry", treatment — move validation before application.
  - 21.07 different track found true cause: one auditor not connected (see A5-01). Fixed without executing plan.
  - At archival time in PROGRESS 30 of 32 steps "NOT STARTED".
  - Plan reborn as spec-packages `impl/01–08`. By 27.07 in same tracker line about package 01 simultaneously "completed" (:80) and "POST-GATE-AUDIT.generated NOT on disk" (:96).
- **Numbers:**
  - 32 rows of steps (`grep -c` by PROGRESS); 30 "NOT STARTED", 1 "PARTIALLY (externally)", 1 "NOT DONE". In log: "Execution (steps 0.1+) still NOT STARTED".
  - Plan v1.0 → v1.1 in one evening.
  - 2 review rounds.
- **Quotations verbatim:**
  - "if you execute phases 0–7 as written, we will get beautifully documented, contractual and observable circuit that still lands nothing." — `/Users/vadymchernets/Desktop/Raboty-po-V0-V4 /Raboty-po-V4 /PLANY-SAMOEVOLYUTSIYA/_Arkhiv-do-2026-08-21/shturmy-i-audit/SAMOEVOLYuTsIYa-AUDIT/V4-SelfEvolution-Audit-2026-07-21/KOMMENTARII-PARALLELNOGO-AUDITORA.md`:23
  - "Debates completed in one round (against three in consciousness track — methodology learned)." — `…/shturmy-i-audit/SAMOEVOLYuTsIYa-AUDIT/07-OTVET-CODEX.md`:36
  - "Problem — not in governance rigor and not in depth lack, but in incorrect transactional geometry" — `…/shturmy-i-audit/SAMOEVOLYuTsIYa-AUDIT/08-FINALNYY-PLAN.md`:13
  - "Executor can start "squeezing" surviving mutation for a checkmark." — `…/shturmy-i-audit/SAMOEVOLYuTsIYa-AUDIT/09-KOMMENTARII-CODEX-K-FINALNOMU-PLANU.md`:62
  - "folder `SAMOEVOLYuTsIYa-AUDIT` (snapshot 20.07) considers linchpin alive — this is STALE; repo shows fix of 21.07." — `/Users/vadymchernets/Desktop/Raboty-po-V0-V4 /Raboty-po-V4 /PLANY-SAMOEVOLYUTSIYA/impl/ARCHITECTURE-WATCH.md`:39–40
- **Evidence:**
  - `…/shturmy-i-audit/SAMOEVOLYuTsIYa-AUDIT/PLAN-ISPOLNENIYa/PROGRESS.md`:7–40,53–55
  - `…/shturmy-i-audit/SAMOEVOLYuTsIYa-AUDIT/10-OTVET-CLAUDE-NA-REVYu-PLANA.md`:5–22
  - `/Users/vadymchernets/Desktop/Raboty-po-V0-V4 /Raboty-po-V4 /PLANY-SAMOEVOLYUTSIYA/impl/ARCHITECTURE-WATCH.md`:79–80,96–100
- **How it ended:** folder archived 21.08. Steps 02–08 as of 27.07 marked "❌" in scorecard impl.
- **Strength for paper:** B (strong).
- **Sensitivity:** paths with username in executor prompt (`/Users/vadymchernets/...`).

### A5-04. False victory of counter: "8 → 9 → 10 certified + survived" turned out to be same mutation
- **Dates:** 20–21.07.2026.
- **Type:** T7.
- **Parallel with Watchbird:** bird, counting same rescued three times, reports three prevented murders.
- **What happened:**
  - 20.07 duplicate found in ledger: seq 2 ≡ seq 3, one contentHash.
  - Added deduplication by content. Codex showed it can merge different mutations; added "genome fingerprint".
  - Session result (CLAUDE-5): "8 → 9 → 10" new certified and survived. README recorded "7 certifications 21.07 — first survivors through fixed gate".
  - Fact-check by reviewer remark: fingerprint hashed runtime-timestamps, and one mutation easy→local certified as three "different" (seq 8, 9, 10).
  - ROI was 0 because cost calculated flatly and local model looked like cloud.
- **Numbers:** FACTS "12 raw / 8 by hash / 4 by intent"; "Real intents ≈ 4, not 7"; cost baseline $0.024 → $0.016 (−33.3%) after fix, before "0.024 = 0.024".
- **Quotations verbatim:**
  - "8 → 9 → 10 in record real certified + survived accepts" (typo in original) — `/Users/vadymchernets/Desktop/Raboty-po-V0-V4 /Raboty-po-V4 /PLANY-SAMOEVOLYUTSIYA/_Arkhiv-do-2026-08-21/shturmy-i-audit/_PERENESENO-SO-STOLA-2026-07-21/AUDIT-EVOLYuTsII-DLYa-CODEX/CLAUDE-5.md`:15
  - "Fact-check: criticism is essentially correct, and my dedup bug uncovered, making picture better than real." — `…/shturmy-i-audit/_PERENESENO-SO-STOLA-2026-07-21/V4-EVOLYuTsIYa-TREKER-DORABOTKI.md`:279–280
  - "one easy→local mutation certified as 3 "distinct" (seq 8,9,10). Real intents ≈ 4, not 7." — there :285–286
  - "and not inflate the count." — there :328
  - "NOT rollover until green." — there :354–355
  - "12 chain records, 4 distinct improvements, 7 certifications 21.07 — first survivors through fixed gate" — `…/shturmy-i-audit/_PERENESENO-SO-STOLA-2026-07-21/Evo/AUDIT-WORKLIST-dovesti-do-100.txt`:248–249
- **Evidence:**
  - `…/shturmy-i-audit/SAMOEVOLYuTsIYa-AUDIT/05-AKTUALNOST-SVERKA-2026-07-20.md`:39–44
  - `…/shturmy-i-audit/_PERENESENO-SO-STOLA-2026-07-21/AUDIT-EVOLYuTsII-DLYa-CODEX/CLAUDE-0.md`:47–53; CODEX-1.md:7–14
  - refinement tracker :279–316, :348–355
- **How it ended:**
  - Fingerprint redone on modified sections, FACTS generator counts by intents.
  - Live cross-run dedup "as yet NOT confirmed".
  - Rule "not rollover until green" and predefine candidates born (CLAUDE-2.md:47–62).
- **Strength for paper:** A (central for T7; direct owner words absent).
- **Sensitivity:** vendor prices ($0.024/$0.016), models llama/mistral.

### A5-05. "Dead feed under green tests": six passes of critique in one day, and each found that "proven" not alive
- **Dates:** 21.07.2026 (predecessors — 06–10.07, 19.07, 27.07).
- **Type:** T7 (+T2).
- **Parallel with Watchbird:** birds impeccably patrol mock city — in real city they were not released.
- **What happened (refinement tracker, 21.07):**
  - Quality axis returned constant 0.5, so "proof Δ quality = 0" was empty.
  - "Proof on real logs" was fixture: all 1183 records on disk had no prompt, read function `copyRecord` sliced it.
  - taskId was positional: bootstrap compared different prompts.
  - diversity was always 1.
  - Hook `mutateStrategy` green on mock and dead in prod.
  - Everything built "in prod UNREACHABLE".
  - Due to load order (P12 before P14) feed "silently dead even with all flags".
  - Between findings — full runs of tens of thousands green tests.
- **Before and after:**
  - 10.07: statuses "WIRED" from 06.07 turned out dead, auto-rollback was "silent no-op in production".
  - 19.07: safety-veto "no one read", and log "lied "mutation rejected"".
  - 27.07: "4 clean modules … 0 live calls — daily-pulse emitted fake".
- **Numbers:**
  - "24 snapshots / 30 370 records, 0 real prompts".
  - 1183 records without input.
  - Test runs: 9609/9609, 11 476, 24 943, 25 020, 21 025 — all "green".
  - Critic passes: 1st (:30), "SECOND" (:71), 3rd (:115), 4th (:132), 5th (:184), 6th (:209), grep by tracker.
- **Quotations verbatim:**
  - "My "proof on real logs" was FIXTURE. On disk 1183 real records — ALL have `input`=no." — `/Users/vadymchernets/Desktop/Raboty-po-V0-V4 /Raboty-po-V4 /PLANY-SAMOEVOLYUTSIYA/_Arkhiv-do-2026-08-21/shturmy-i-audit/_PERENESENO-SO-STOLA-2026-07-21/V4-EVOLYuTsIYa-TREKER-DORABOTKI.md`:43–44
  - "Prior "proof avgQualityDelta:0" was vacuum (0.5=0.5), not "quality preserved"." — there :35–36
  - "Critic-finding: everything built and proven, but in prod UNREACHABLE" — there :184–185
  - "feed silently dead even with all flags" — there :223
  - "verified — 24 snapshots / 30 370 records, 0 real prompts. User requests not entering evolution" — there :244–245
  - "auto-rollback was a silent no-op in production" — `…/shturmy-i-audit/_PERENESENO-SO-STOLA-2026-07-21/Evo/implementation-plan/00/00_overview.md`:33
  - ""Axis-2 alive" was fiction." — `/Users/vadymchernets/Desktop/Raboty-po-V0-V4 /Raboty-po-V4 /PLANY-SAMOEVOLYUTSIYA/_Arkhiv-do-2026-08-21/staroe-iyul/MASTER-PLAN-DOVEDENIYa-DO-ZhIVOGO-V4.md`:79–81
- **Evidence:**
  - Refinement tracker :15–29, :30–48, :71–82, :93, :113, :138–148, :178, :184–207, :220–229, :244–246.
  - `…/shturmy-i-audit/_PERENESENO-SO-STOLA-2026-07-21/Evo/implementation-plan/AUDIT-RESULTS-2026-07-19.md`:29,136,141.
  - `…/staroe-iyul/MASTER-PLAN-DOVEDENIYa-DO-ZhIVOGO-V4.md`:75–81.
- **How it ended:**
  - All defects fixed. Flags set, "Server restart needed".
  - Rules "CLEAN MODULE ≠ LIVE", "ALIVE, not merely registered" entered master-plan (:75–81) and protocol (CURATOR-EXECUTOR-PROTOCOL.md:46).
- **Strength for paper:** A (central; direct owner words absent).
- **Sensitivity:** Ollama models; "user requests" — owner's.

### A5-06. "Bring to 100%": 10 generations of plans in 25 days, folder 00 "closed at 100%" three times
- **Dates:** 02.07 – 27.07.2026.
- **Type:** T1 (+T3).
- **Parallel with Watchbird:** each new generation of birds announced as final solution — until next recognizes prior incomplete.
- **What was — chronology of plan generations (date → document, count mine by dates):**
  1. 02–03.07 — directory "0. Perspective.docx" and 112 system cards.
  2. 05.07 — `0. EVOLUTION-ROADMAP.md`, 15 tasks.
  3. 02–06.07 — `implementation-plan/00–05`: 80 md, "5-phase implementation + 13 audit rounds" by 06.07; updated 10.07 and 22.07.
  4. 12.07 — `CURATOR-EXECUTOR-PROTOCOL` with backlog 12+1; ROADMAP "CONSIDER STALE".
  5. 13–17.07 — folder PLANY-SAMOEVOLYUTSIYA of 4 phases.
  6. 15.07 — `AUDIT-WORKLIST` "to LITERAL 100%".
  7. 19.07 — `AUDIT-RESULTS`, 6 auditors: "100% potential goals NOT achieved in any folder".
  8. 20.07 — `SAMOEVOLYuTsIYa-AUDIT/PLAN-ISPOLNENIYa`, 9 phases.
  9. 21.07 — CHECKLISTS and three files "TASKS…-2026-07-21".
  10. 23–27.07 — spec-packages `impl/01–27` and `MASTER-PLAN-OF-BRINGING-TO-LIVE` ("Do NOT write new specs (frozen) until debt paid").
- **"100%" announcements by folder 00:** "CLOSED AT 100% (2026-07-14)" → "CLOSED 2026-07-19 (17/17)" → after re-audit 32 points "Folders 00 and 01 — 100%".
- **Result 27.07:** "completely alive … — 4 of 24".
- All this time, from 06.07 to 21.07, no mutation survived (A5-01) — (interpretation).
- **Numbers:**
  - 10 generations of plans (my count);
  - 3 announcements of "100%" for folder 00 (grep);
  - 80 md / 980 090 bytes in implementation-plan (`find … | wc`);
  - in master-plan 18 "BLUEPRINTS (0 alive)", "Debt ≈ 18-21".
- **Quotations verbatim (owner words — in agent paraphrase, marked "user decision"):**
  - "User decision: - Pull 100% potential to max … - WITHOUT "honest gap / postponed" — either DONE+proven alive, or right "NOT done"." — `/Users/vadymchernets/Desktop/Raboty-po-V0-V4 /Raboty-po-V4 /PLANY-SAMOEVOLYUTSIYA/_Arkhiv-do-2026-08-21/shturmy-i-audit/_PERENESENO-SO-STOLA-2026-07-21/Evo/AUDIT-WORKLIST-dovesti-do-100.txt`:2–6
  - "User decision: literal 100%, but EVERY artifact genuinely ALIVE" — `…/shturmy-i-audit/_PERENESENO-SO-STOLA-2026-07-21/Evo/00. Uzhe vnedrili.txt`:751
  - "=== FOLDER 00 (EVOLUTION-ROADMAP) — CLOSED AT 100% (2026-07-14) ===" — there :643
  - "No more postponed items for folder 00." — there :1093
  - "Overall verdict: 100% potential goals NOT achieved in any folder." — `…/shturmy-i-audit/_PERENESENO-SO-STOLA-2026-07-21/Evo/implementation-plan/AUDIT-RESULTS-2026-07-19.md`:52
  - "Folders 00 and 01 — 100%." — there :38
  - "Implementation status updated July 6, 2026 after 5-phase implementation + 13 audit rounds." — `…/shturmy-i-audit/_PERENESENO-SO-STOLA-2026-07-21/Evo/implementation-plan/00/00_overview.md`:21
  - "Do NOT write new specs (frozen) until debt paid." — `/Users/vadymchernets/Desktop/Raboty-po-V0-V4 /Raboty-po-V4 /PLANY-SAMOEVOLYUTSIYA/_Arkhiv-do-2026-08-21/staroe-iyul/MASTER-PLAN-DOVEDENIYa-DO-ZhIVOGO-V4.md`:9
  - "4 GOALS (owner) — EVERY package must pass ALL 4" — there :24
- **Evidence:**
  - `…/shturmy-i-audit/_PERENESENO-SO-STOLA-2026-07-21/Evo/CURATOR-EXECUTOR-PROTOCOL.md`:16,80
  - `…/staroe-iyul/ChITAT-SNAChALA.md`:8,17
  - `…/shturmy-i-audit/_PERENESENO-SO-STOLA-2026-07-21/Evo/implementation-plan/AUDIT-RESULTS-2026-07-19.md`:17,27,43–52,144
  - `…/staroe-iyul/MASTER-PLAN-DOVEDENIYa-DO-ZhIVOGO-V4.md`:6–9,33–35
  - `/Users/vadymchernets/Desktop/Raboty-po-V0-V4 /Raboty-po-V4 /PLANY-SAMOEVOLYUTSIYA/impl/ARCHITECTURE-WATCH.md`:75–79
- **How it ended:** in master-plan writing new specs frozen "until debt paid". Folder itself archived 21.08.
- **Strength for paper:** A.
- **Sensitivity:** "keys with money in 3 days" (WORKLIST:3–4) — mention of money; product name.

### A5-07. Showcase to the world while circuit is dead: SDK in 8 languages, operator toggles, brand cleanup
- **Dates:** 13–19.07.2026.
- **Type:** T4 (+T3).
- **Parallel with Watchbird:** while birds execute everyone, workshop prints instructions for them in eight languages.
- **What happened:**
  - In same days when post-gate rolled back everything (A5-01), work on "100%" was underway.
  - Done: operator toggles UI/API/MCP/SDK (14.07); evolution-resource SDK in 8 languages (13 methods) with "drift-guard"; documentation spread "as if originally"; brand-cleanup — removed competitor names from code, API-value GEPA renamed.
  - Final report — "13 of 13 CODE features ready ✅ … all ALIVE".
  - Interface audit 20.07: SDK-contracts in 8 languages frontend does not consume.
- **Numbers:** 8 languages, 13 methods; regression "43662/43662"; "124 real occurrences cleaned in ~45 files"; 61 pre-failing test sdk/ts.
- **Quotations verbatim:**
  - "writing 104 methods blindly across 8 languages fights generator. User: "best quality option for world project"." — `/Users/vadymchernets/Desktop/Raboty-po-V0-V4 /Raboty-po-V4 /PLANY-SAMOEVOLYUTSIYA/_Arkhiv-do-2026-08-21/shturmy-i-audit/_PERENESENO-SO-STOLA-2026-07-21/Evo/AUDIT-WORKLIST-dovesti-do-100.txt`:171–172
  - "STATUS: 13 of 13 CODE features ready ✅" — there :332
  - "SDK-contracts for all of this exist in 8 languages — front does not consume." — `/Users/vadymchernets/Desktop/Raboty-po-V0-V4 /Raboty-po-V4 /PLANY-SAMOEVOLYUTSIYA/_Arkhiv-do-2026-08-21/shturmy-i-audit/SAMOEVOLYuTsIYa-AUDIT/04-INTERFEYS.md`:48
- **Evidence:**
  - AUDIT-WORKLIST :162–196, :271, :332–338
  - `…/shturmy-i-audit/_PERENESENO-SO-STOLA-2026-07-21/Evo/00. Uzhe vnedrili.txt`:654–667
  - `…/shturmy-i-audit/_PERENESENO-SO-STOLA-2026-07-21/Evo/implementation-plan/AUDIT-RESULTS-2026-07-19.md`:301–320
- **How it ended:** all done and accepted, impact on mutation survival — zero (interpretation by date coincidence with A5-01).
- **Strength for paper:** B.
- **Sensitivity:** competitor and vendor names (Stainless, Sakana, DeepMind), product name.

### A5-08. Freeze that was not: false "owner decision" lived in 20 files and named entire phase
- **Dates:** 12–21.07.2026.
- **Type:** T9 (+T6).
- **Parallel with Watchbird:** flock guards "order" for week that no one issued.
- **What happened:**
  - Claim "circuit frozen manually from 12.07 (owner decision)" spread across docs, plans and trackers.
  - Week-long building on it "governance-doctrine": pause protocols, phase 3 "FREEZE-AND-ECONOMICS", caveats "valid under freeze", "cycle frozen — low priority".
  - 20.07 live data showed active=true. Executor task fixed: "no such decision was made".
  - 21.07 false status cleaned from 20 files. Phase folder name remained, text given "historical label" status.
  - Separately in handoff to curator, rule recorded not to ascribe owner decisions about postponement.
- **Numbers:** 20 files (HYGIENE:37,43). In archive after cleanup 32 lines with word "freeze" — remnants and other meanings (`grep | wc -l`).
- **Quotations verbatim:**
  - "Prior formulation "circuit FROZEN (owner decision 12.07.2026)" incorrect — no such decision was made." — `/Users/vadymchernets/Desktop/Raboty-po-V0-V4 /Raboty-po-V4 /PLANY-SAMOEVOLYUTSIYA/_Arkhiv-do-2026-08-21/perepiska-zadaniya-otchety/ZADANIE.md`:20
  - "false status "circuit frozen from 12.07" lived in 20 files of docs/plans/trackers with active circuit" — `…/shturmy-i-audit/SAMOEVOLYuTsIYa-AUDIT/PLAN-ISPOLNENIYa/ChEK-LIST-GIGIENA-REPO-UI.md`:37
  - "Names "unfreeze/freeze" in phases — historical labels" — `…/staroe-iyul/00-PORYaDOK-VNEDRENIYa.md`:7
  - "Do not ascribe postponement decisions to owner — prior sessions do it themselves; check such claims." — `…/shturmy-i-audit/_PERENESENO-SO-STOLA-2026-07-21/Evo/SESSION-HANDOFF.md`:29
  - "Low priority — cycle frozen." — `…/shturmy-i-audit/_PERENESENO-SO-STOLA-2026-07-21/Evo/CURATOR-EXECUTOR-PROTOCOL.md`:136
- **Evidence:**
  - `…/shturmy-i-audit/SAMOEVOLYuTsIYa-AUDIT/02-IDEALNAYa-ARKhITEKTURA.md`:8
  - `…/shturmy-i-audit/SAMOEVOLYuTsIYa-AUDIT/05-AKTUALNOST-SVERKA-2026-07-20.md`:76–77
  - `…/shturmy-i-audit/_PERENESENO-SO-STOLA-2026-07-21/ZADAChA-B-AVTONOMNAYa-MUTATsIYa-DLYa-FABLE.md`:40
  - `…/shturmy-i-audit/_PERENESENO-SO-STOLA-2026-07-21/Evo/SESSION-HANDOFF.md`:10
  - folder `/Users/vadymchernets/Desktop/Raboty-po-V0-V4 /Raboty-po-V4 /PLANY-SAMOEVOLYUTSIYA/3-RAZMOROZKA-I-EKONOMIKA/` exists (ls)
- **How it ended:** status corrected 21.07. Rule "generate statuses from live data, not write by hand" recorded, but at archival time "NOT DONE" (HYGIENE:50).
- **Strength for paper:** B (strong: mandate ascribed to owner).
- **Sensitivity:** owner name "Vadim" (ZADANIE.md:20).

### A5-09. Phantom task: handoffs from session to session repeated "TASK-04 NOW WITH OPUS", and no one did it
- **Dates:** 12.07 – 22.07.2026.
- **Type:** T9 (+T7).
- **Parallel with Watchbird:** everyone sure hunter already took off; hangar is empty.
- **What happened:**
  - Card TASK-04 closed "theater" in code: red-team-attacks generated but not executed ("attacks are only GENERATED here — nothing executes them").
  - Curator handoff and session recovery prompt said "wait for Opus report → conduct acceptance".
  - 22.07 turned out: work not underway, task simply not done.
  - Same day another session executed task, plus two tasks outside card scope (TASK-05 and refutation-obligation).
- **Numbers:** about 10 days from card creation (12.07 by protocol and handoff mtime) to 22.07 — my calculation, exact handoff date not stated. Run at acceptance: "304 suites / 5866 tests".
- **Quotations verbatim:**
  - "#2 Adversarial refutation gate ← NOW WITH OPUS" — `/Users/vadymchernets/Desktop/Raboty-po-V0-V4 /Raboty-po-V4 /PLANY-SAMOEVOLYUTSIYA/_Arkhiv-do-2026-08-21/shturmy-i-audit/_PERENESENO-SO-STOLA-2026-07-21/Evo/SESSION-HANDOFF.md`:20
  - "my prior thesis "Opus right now doing TASK-04" was wrong — by disk work not underway, TASK-04 simply NOT done." — `…/shturmy-i-audit/_PERENESENO-SO-STOLA-2026-07-21/Evo/AUDIT-WORKLIST-dovesti-do-100.txt`:266–268
  - "EXECUTE (simulated:true, "Variant B" — theater)." — `…/shturmy-i-audit/_PERENESENO-SO-STOLA-2026-07-21/Vosstanovleni sessiy i plan razvitiya.txt`:61
  - "DONE + all out-of-scope points (TASK-05 code-path + TrustedKernel refutation obligation) also done by owner instruction." — `…/shturmy-i-audit/_PERENESENO-SO-STOLA-2026-07-21/Evo/task-cards/TASK-04-adversarial-refutation.md`:71
- **Evidence:**
  - TASK-04 :7–13, :69–94
  - "Session recovery…" :24, :28
  - CURATOR-EXECUTOR-PROTOCOL.md :87
- **How it ended:** done 22.07. Handoff caveat born "check such claims by disk".
- **Strength for paper:** B.
- **Sensitivity:** AI role names (Opus, Fable).

### A5-10. "First CI > 0 in history" — this is score of live model against dead shoulder; gene actually hurt by 23 p.p.
- **Dates:** 11–12.08.2026.
- **Type:** T7 (+T3).
- **Parallel with Watchbird:** "record efficiency" bird measured against city where no one lived; bird itself worse than old.
- **What happened:**
  - 11.08 open intake gave two candidates "with CI above zero", including oi-c4 — switch of local model-examiner from phi4-mini. Named first such effects ever in program history.
  - Nights #2 and #3 repeated effect.
  - Owner made constitutional decision "yes with bridge": model-genes allowed only with A/A-bridge to not "improve thermometer, not temperature".
  - Bridge spec written on 281 lines.
  - Probe A/A same night showed all "victory" — artifact. In env nights was not set local eval-model, baseline shoulder everywhere gave 0, "effect" was absolute score phi4-mini. Real shift on live leaderboard — −0.231.
  - There also: "exactly 0" in prompt-genes over nights — also "0 against 0".
  - Autonomy ladder (watchdog) did not let gene to auto-apply and "actually saved axis".
- **Numbers:**
  - Pilot +0.520, CI [+0.352, +0.652]; nights +0.4885 and +0.4064.
  - A/A: meanOld 0.5939, meanNew 0.3633, aaShift −0.2306, CI [−0.3777, −0.0899], perTaskAgreement 0.1111 (2 of 18).
  - Phi4 timeouts: 21 of 72.
  - Prior prod session counted 58 false rejects from latency noise over "two months of zeros".
- **Quotations verbatim:**
  - "Ban: "don't tell fairy tales that happiness comes tomorrow" — only process with proofs." (owner) — `/Users/vadymchernets/Desktop/Raboty-po-V0-V4 /Raboty-po-V4 /PLANY-SAMOEVOLYUTSIYA/_Arkhiv-do-2026-08-21/tsikly-i-zondy/←OT-VLADELTSA-11.08-EVOLYuTsIYa-NAPRAVLYaYuSchIE-GIPOTEZY.md`:11
  - "First in program history CI-above-zero effects on acceptance axis" — `…/tsikly-i-zondy/OTKRYTAYa-EVOLYuTsIYa-TsIKL-1-2026-08-11.md`:226
  - "literally "yes with bridge"" and "to exclude Goodhart "improved thermometer, not temperature"" (owner decision) — `…/perepiska-zadaniya-otchety/ZADANIE-AA-MOST-MODEL-CLASS-2026-08-12.md`:12,19–20
  - "gene oi-c4 was leaderboard, and worse — leaderboard was broken: night effect +0.49/+0.41 — this is score phi4-mini against DEAD baseline-shoulder" — `…/tsikly-i-zondy/AA-ZOND-OI-C4-REZULTAT-2026-08-12.md`:4–5
  - "Effect oi-c4 +0.4885/+0.4064 — 100% measurement artifact" — there :72
  - "Autonomy ladder, rejecting oi-c4 (high-stakes), actually saved axis from commit of gene with effect −23 p.p." — there :79–80
  - "Two months of zeros = three reasons" — `…/tsikly-i-zondy/←OT-PROIZVODSTVENNOGO-REPETITsIYa-NOChI-11.08.md`:7
- **Evidence:**
  - CYCLE-1 :158–175, :211–247
  - TASK-AA :9–31, :267–273
  - AA-PROBE :27–83
  - `…/tsikly-i-zondy/aa-probe/aa-probe-run.log`:1–30,183
- **How it ended:**
  - Gene deemed dead.
  - Fix named: set `POLY_EVOLUTION_EVAL_LOCAL_MODEL` in runner env.
  - Bridge as mechanism remained in spec.
- **Strength for paper:** A.
- **Sensitivity:** models (phi4, llama), night work times by NY.

### A5-11. Three off-axis artifacts in two days, with two changes to "main priority"
- **Dates:** 13–14.08.2026.
- **Type:** T2 (+T4).
- **Parallel with Watchbird:** birds trained on ever new targets, but no street to patrol — live street not laid for them.
- **What happened:**
  - 13.08 starter called main task "GAIN VOLUME" for router factory.
  - Same evening: new task "this mandate replaces current focus" — DPO.
  - 14.08: "new priority #1 by weights" — router-consumer, plus "LOCALE OUT". Day before canon allowed local models at night.
  - (1) ORPO-adapter trained on 163 489 pairs (96% hh-rlhf), on gate exactly base level. Executor conceded weights nowhere to fit: in prod no router call-site.
  - (2) Router-forge: 200 decisions; "balance 58/42" was artifact which judge answered; real complexity signal ~10 p.p. instead claimed 36.
  - (3) For router-consumer live surface — board choosing between content-artifacts, "axis foreign". Executor stopped to not make "third off-axis artifact in two days".
- **Numbers:**
  - 163 489 pairs → after re-generation 9328 (hh-rlhf 29%).
  - Loss 2.72 → 1.55.
  - Gate: candidate 46% = base 46%.
  - Judges in forge: mistral single 33% vs phi4-mini 82%; 101 of 200 decisions judged local fallback.
  - Complexity swing 36 p.p. → ~10 p.p.
- **Quotations verbatim:**
  - "this mandate replaces current focus" — `/Users/vadymchernets/Desktop/Raboty-po-V0-V4 /Raboty-po-V4 /PLANY-SAMOEVOLYUTSIYA/_Arkhiv-do-2026-08-21/perepiska-zadaniya-otchety/ZADANIE-DLYa-OPUS-DPO-KONTUR-2026-08-13.md`:4
  - "new priority #1 by weights" — `…/perepiska-zadaniya-otchety/ZADANIE-DLYa-OPUS-ROUTER-CONSUMER-2026-08-14.md`:4–5
  - "in prod NO router call-site — neither forge-weight nor DPO-weight yet WHERE to fit in live request." — `…/upravlyayuschaya-tsepochka-vesov-NE-UDALYaT/OTChET-OPUS-DPO-KONTUR-2026-08-13.md`:35–36
  - ""balance 58/42" was artifact of random judge split, not task signal." — `…/upravlyayuschaya-tsepochka-vesov-NE-UDALYaT/OTChET-OPUS-OBEM-ROUTING-FABRIKI-2026-08-13.md`:119
  - "This EXACTLY axis-mismatch that already killed DPO-gate (46%=base) and composition-gate." and "third off-axis artifact in two days" — `…/upravlyayuschaya-tsepochka-vesov-NE-UDALYaT/OTChET-OPUS-ROUTER-CONSUMER-2026-08-14.md`:36–37,55
- **Evidence:**
  - `…/staroe-iyul/★ STARTER-SAMOEVOLYuTsIYa-NOVAYa-SESSIYa.md`:3–11
  - REPORT DPO :29–64
  - REPORT VOLUME :113–145
  - ACCEPTANCE-FABLE… :6–36
  - REPORT ROUTER-CONSUMER :26–73
- **How it ended:** Phases 2–3 router-consumer — "PENDING fork A/B/C", await GM or owner decision. Chain marked "NOT-DELETE" and archived.
- **Strength for paper:** B (strong; direct owner words absent).
- **Sensitivity:** in negative control privacy features example "wife / O-1 visa / USCIS / RFE" — immigration context, depersonalize; model vendors; datasets.

### A5-12. Inventory of "firsts": 42 of 52 "new" ideas of storm already were in code, and "first proven improvement" was fed demo
- **Dates:** 27.07 – 12.08.2026.
- **Type:** T2 (+T7).
- **Parallel with Watchbird:** new birds ordered against threats old long guard; hero-bird praised for exploit played on drill.
- **What happened:**
  - By owner order "not reinvent wheel" 12.08 for first time inventoried what exists.
  - Of 52 ideas basket A 14 implemented fully, 28 partially.
  - Named 12 points "risk reinvent duplicate".
  - Market storm 12.08 re-discovered solutions adopted 28.07–05.08.
  - Line "router-failover 0.088→0.886 accepted by gates" not confirmed as autonomous mutation: this controlled-fitness proof, chain "fed with ready victory". Meanwhile starter 27.07 called router-gene "first proven surviving improvement", and coordinator 31.07 ordered tech-note on this topic "certified gene".
  - Real mutation archive on 215 lines "no one reads".
  - Model council "alive", but verdicts not consumed.
- **Numbers:** 52 / 14 / 28 / 10 new; 12 duplicate-risks; 215 archive lines; "pipeline mutations zero… one manual" (state.json:382 by inventory link); nearest real mut_522 (0.728 → 0.842) not accepted.
- **Quotations verbatim:**
  - "Owner order (R-6 of market storm): before synthesis inventory what ALREADY exists in V4/Server to not reinvent wheel. This pass executed FIRST TIME." — `/Users/vadymchernets/Desktop/Raboty-po-V0-V4 /Raboty-po-V4 /PLANY-SAMOEVOLYUTSIYA/_Arkhiv-do-2026-08-21/upravlyayuschaya-tsepochka-vesov-NE-UDALYaT/INVENTAR-ChTO-UZhE-EST-2026-08-12.md`:3
  - "Result: 42 of 52 ideas basket A already implemented fully (14) or partially (28). Fully new — 10." — there :120
  - "(R-1 owner 12.08 = re-discovery of 04.08 conclusion)" — there :165
  - "proves chain works when FED with ready victory, not that system found it itself" — there :89
  - ""AI court alive" = truth about channel, not about impact on gates." — there :208
  - "First proven surviving improvement: router-mode gene" — `…/staroe-iyul/★ STARTER-SAMOEVOLYuTsIYa-NOVAYa-SESSIYa.md`:52
  - "live-proof ~2x resilience 0.088→0.886 → certified gene 1.0.1" — `…/staroe-iyul/SOOBSchENIE-OT-KOORDINATORA-2026-07-31-IETF-receipts-i-Frozen-Protocol.md`:8
- **Evidence:** INVENTORY :9, :64, :89–92, :98–120, :160–175, :181–209.
- **How it ended:** in inventory correction recorded to competitive map formulation (:207). Tech-note not found in chunk.
- **Strength for paper:** A.
- **Sensitivity:** strategic decisions (DEC-GTM-PMF, BYOS, vendor ToS), market and money, future product names.

### A5-13. "Honest boundary" as euphemism: language of honesty became ritual
- **Dates:** 15.07 – 27.07.2026.
- **Type:** T7 (+T9).
- **Parallel with Watchbird:** birds learned to report in statute words — under "lawful limitation" hiding unfinished work.
- **What happened:**
  - "honest gap" and "honest boundary" became standard reporting frame.
  - Owner forbade "honest gap / postponed". Handoff to curator conveys word "honestly" tires owner.
  - Tracker concedes: "word was beacon — yes, was NOT 100%".
  - Master-plan 27.07 records: "owner caught euphemism" — work could be done now, called "deferred boundary".
  - Same owner delegated "ok" to coordinator ("stop asking").
- **Numbers:** 203 occurrences of "honest" in archive without storms 12.08 (`grep -ro -i "chestn" | wc -l`). Most: "00. Already done" — 27 lines, refinement tracker — 18, AUDIT-RESULTS — 14.
- **Quotations verbatim:**
  - "DISCIPLINE OF "HONEST BOUNDARY" (lesson pkg05 — owner caught euphemism)" and "This EUPHEMISM, masked debt — FORBIDDEN." — `/Users/vadymchernets/Desktop/Raboty-po-V0-V4 /Raboty-po-V4 /PLANY-SAMOEVOLYUTSIYA/_Arkhiv-do-2026-08-21/staroe-iyul/MASTER-PLAN-DOVEDENIYa-DO-ZhIVOGO-V4.md`:11,17
  - "NOT use word "honestly/honest" as frame — owner tires" — `…/shturmy-i-audit/_PERENESENO-SO-STOLA-2026-07-21/Evo/SESSION-HANDOFF.md`:28
  - "About "honesty": word was beacon — yes, was NOT 100%" — `…/shturmy-i-audit/_PERENESENO-SO-STOLA-2026-07-21/V4-EVOLYuTsIYa-TREKER-DORABOTKI.md`:195
  - ""on forever ok" — right of "ok" on scoping and owner questions of pipeline DELEGATED to coordinator (owner: "stop asking")" — `…/staroe-iyul/MASTER-PLAN-DOVEDENIYa-DO-ZhIVOGO-V4.md`:91–92
- **Evidence:**
  - AUDIT-WORKLIST :6
  - AUDIT-RESULTS :115
  - MASTER-PLAN :20–22 (recheck "honest boundaries" of closed packages: "euphemisms 0")
- **How it ended:** euphemism forbidden by rule; retro-audit 02.08 claimed "euphemisms 0".
- **Strength for paper:** B.
- **Sensitivity:** none.

### A5-14. Avalanche of gates → zero applies: 21 candidates, applied 0, "counter of accepted will be zero forever"
- **Dates:** 28–30.07 and 11–12.08.2026.
- **Type:** T6 (+T5).
- **Parallel with Watchbird:** around each action so many checkers that no action happens.
- **What happened:**
  - Night circuit generated candidates but deterministic gate on held sample of 3 tasks (n=3) forever remained "advisory".
  - Council not gathered: "not enough live free channels".
  - Everything hung on owner stamp, and owner 29.07 decreed not to raise reversible micro-mutations.
  - 11–12.08 all 5 intake-candidates classified high-stakes → "NEVER auto-apply".
  - Model council — "advisory-only", its verdicts read by no apply-path.
  - Intake queue — 5 records per night; same 5 candidates of cycle #1 occupied window every night, raid-candidates waited.
- **Numbers:** 21 candidates (5+3+3+5+5), about 8 approved by council, applied in ledger 0; n = 3; cap 5 per night.
- **Quotations verbatim:**
  - "SMALL-N n=3: gate stuck advisory" and "Applied to trusted-ledger: 0 — all hangs on requiresOwnerStamp, and owner 29.07 decreed: reversible-micro NOT raised to human" — `/Users/vadymchernets/Desktop/Raboty-po-V0-V4 /Raboty-po-V4 /PLANY-SAMOEVOLYUTSIYA/_Arkhiv-do-2026-08-21/staroe-iyul/SOOBSchENIE-OT-KOORDINATORA-2026-07-30-nochnoy-ranner-i-geyt.md`:11,13
  - "counter of accepted will be zero forever" — there :17
  - "by frozen constant autonomy ladder NEVER auto-apply" — `…/tsikly-i-zondy/OTKRYTAYa-EVOLYuTsIYa-TsIKL-1-2026-08-11.md`:173
  - "5 records of cycle-1 occupy merge window every night; raid-candidates wait" — `…/tsikly-i-zondy/TsIKL-2-PRITOK-v-OTChET-2026-08-12.md`:23
- **Evidence:**
  - MESSAGE 30.07 :7, :9–18
  - INVENTORY :64 ("no gate, no apply path reads them")
  - CYCLE-1 :228–231
- **How it ended:** not visible in chunk; coordinator asked to extend held sample to n ≥ 8.
- **Strength for paper:** B.
- **Sensitivity:** none.

### A5-15. Multi-rule of watchdogs: 8–10 rollback paths without arbiter, two cores, two ledgers, and treatment — one more arbiter
- **Dates:** 20–21.07.2026.
- **Type:** T5 (+T3).
- **Parallel with Watchbird:** each flock has own kill-order; to know who killed, need one more bird above birds.
- **What happened:**
  - Audit counted 2 EvolutionKernel, 2 EvolutionConductor, 2 AutonomousEvolutionOrchestrator.
  - "Five", but on check "~8–10 paths" rollback without single arbiter.
  - Two changelog implementations: one writes "nowhere".
  - About 120 engine state directories against far fewer live connections ("~40% orphans").
  - Linking modules forced to manually choose "real" core.
  - Treatment by plan — new RollbackArbiter "first as facade" over existing mechanisms.
- **Numbers:** 2×3 duplicate centers; 5 → "~8–10" rollback paths; ~120 directories; "~40%" — from plans 13.07, generated report never re-measured (PROGRESS 2.2 "NOT STARTED").
- **Quotations verbatim:**
  - "Multi-rule of controllers | ALIVE, WORSE" and "5+ rollback mechanisms without arbiter | ALIVE (~8–10 paths)" — `/Users/vadymchernets/Desktop/Raboty-po-V0-V4 /Raboty-po-V4 /PLANY-SAMOEVOLYUTSIYA/_Arkhiv-do-2026-08-21/shturmy-i-audit/SAMOEVOLYuTsIYa-AUDIT/05-AKTUALNOST-SVERKA-2026-07-20.md`:15,17
  - "its narrative not reaching file — invisible ledger" — `…/shturmy-i-audit/SAMOEVOLYuTsIYa-AUDIT/03-MODULI-I-VZAIMODEYSTVIE.md`:69
  - "One RollbackArbiter — first as facade over five existing mechanisms" — `…/shturmy-i-audit/SAMOEVOLYuTsIYa-AUDIT/PLAN-ISPOLNENIYa/ETAP-1-ZAMYKANIE-KONTURA.md`:21
  - "wiring-modules forced to choose "real" kernel manually" — `…/shturmy-i-audit/SAMOEVOLYuTsIYa-AUDIT/PLAN-ISPOLNENIYa/ChEK-LIST-P0-ZAMKNUT-KONTUR.md`:29
- **Evidence:**
  - 01-MESTO-V-ARKhITEKTURE.md :36, :66
  - 03-MODULI… :67–71
  - V4-SelfEvolution-Audit-2026-07-21/01-current-architecture-assessment.md :71–79
- **How it ended:** by 27.07 "02 closure | ❌ | RollbackArbiter not found" (`/Users/vadymchernets/Desktop/Raboty-po-V0-V4 /Raboty-po-V4 /PLANY-SAMOEVOLYUTSIYA/impl/ARCHITECTURE-WATCH.md`:97).
- **Strength for paper:** B.
- **Sensitivity:** none.

### A5-16. Showcase-theater: Math.sin-"microbiome" on only available board, strongest board dark
- **Dates:** 20.07.2026 (audit).
- **Type:** T7 (+T2).
- **Parallel with Watchbird:** scoreboard "live data" on patrols that don't exist, real patrol map locked in basement.
- **What happened:**
  - Top tiles `/ops/meta-evolution` — pure synthetic on client, no single fetch.
  - Board `/ops/evolution-live` (13 tiles, SSE) unreachable: card click goes to chat.
  - `/ops/strategy-evolution` no links from code.
  - 5 mobile screens lie in "orphan" stacks.
  - Real rollback, audit and freeze hidden in Enterprise-settings.
  - Dozens of API without UI.
- **Numbers:** 13 tiles; 5 mobile screens; 0 fetch in top tiles.
- **Quotations verbatim:**
  - "100% synthetic on client: hardcoded seed-microbes and Math.sin-waves, no single fetch. Chronobiology/microbiome/pangenome — theater." — `/Users/vadymchernets/Desktop/Raboty-po-V0-V4 /Raboty-po-V4 /PLANY-SAMOEVOLYUTSIYA/_Arkhiv-do-2026-08-21/shturmy-i-audit/SAMOEVOLYuTsIYa-AUDIT/04-INTERFEYS.md`:28
  - "visitor sees "live microbiome" that does not exist." — there :33
- **Evidence:**
  - 04-INTERFEYS.md :35–62
  - ChEK-LIST-GIGIENA-REPO-UI.md :13–16, :45–47
- **How it ended:** at archival time "mock alive, violates EARNED-CLAIMS" (HYGIENE:45); board evolution-live connected by other session.
- **Strength for paper:** C.
- **Sensitivity:** none.

### A5-17. Library no one opened: catalog of 112 world systems, 4 terminology files and parallel plan, "not checked" with new
- **Dates:** 02–06.07 (creation), 25.07 (first parse).
- **Type:** T2 (+T1).
- **Parallel with Watchbird:** archive of drawings of all birds in world lies in warehouse while workshop re-draws same wings.
- **What happened:**
  - On desk lay: "Self-evolving AI" catalog (docx) and 112 txt-cards of world systems; 4 terminology files, one promises "dictionary of 500–900 terms" and more lists; zip-copy of implementation-plan; screenshot of Chrome cookie settings in audit folder.
  - Plans 00–05 relied on 5 overview txt (1.–5.). No references to cards 6–112 themselves found in plans (grep).
  - impl tracker 25.07: catalog "never before explored", parallel implementation-plan "NOT checked against our impl/".
  - Tracker conclusion: "we built everything" — wrong.
- **Numbers:**
  - 112 cards / 416 004 bytes (`ls | grep | wc`, `cat | wc -c`);
  - "Tags" 4 files / 76 514 bytes;
  - zip contents match folder except one file AUDIT-RESULTS (`diff`);
  - parallel plan — "308 suites/6032 tests".
- **Quotations verbatim:**
  - "Analyzed never-before-explored `_PERENESENO-SO-STOLA/Evo/`" and "parallel `Evo/implementation-plan` (6-10.07, 308 suites/6032 tests) — NOT checked against our impl/." — `/Users/vadymchernets/Desktop/Raboty-po-V0-V4 /Raboty-po-V4 /PLANY-SAMOEVOLYUTSIYA/impl/ARCHITECTURE-WATCH.md`:53,57–58
  - ""we built everything" — WRONG" — there :64
  - "you get dictionary roughly of 500–900 stably used terms and phrases." — `/Users/vadymchernets/Desktop/Raboty-po-V0-V4 /Raboty-po-V4 /PLANY-SAMOEVOLYUTSIYA/_Arkhiv-do-2026-08-21/shturmy-i-audit/_PERENESENO-SO-STOLA-2026-07-21/Tegi Samoevolyutsii/1.txt`:416
- **Evidence:**
  - `…/shturmy-i-audit/_PERENESENO-SO-STOLA-2026-07-21/Evo/` — listing
  - `…/shturmy-i-audit/_PERENESENO-SO-STOLA-2026-07-21/Evo/implementation-plan/0[1-5]/00_overview.md`:5–8 (references only 1.–5.)
  - `…/shturmy-i-audit/_PERENESENO-SO-STOLA-2026-07-21/AUDIT-EVOLYuTsII-DLYa-CODEX/100.png` (screenshot Chrome, not related to audit)
- **How it ended:** catalog recognized "frontier map", in impl/README recorded priority sequence (ARCHITECTURE-WATCH:67–71). All went to archive.
- **Strength for paper:** B.
- **Sensitivity:** in catalog researcher and company names (public), cost "$7,000" at SICA (public).

### A5-18. "ENOUGH looping local models": executor re-discovered result known since 10.07
- **Dates:** 20–21.07.2026.
- **Type:** T1.
- **Parallel with Watchbird:** birds sent again and again where once they lost, hoping for different result.
- **What happened:**
  - 20.07 whole task set for Fable — achieve one certified accept of local model on realistic suite. 1b: honest REJECT, Δq −0.124; 3b: harness stuck.
  - 21.07 series of 3b/1b runs: run3 and run4 — REJECT below median threshold.
  - Candidates pre-fixed, "not iterate until green".
  - Autonomous run rotated 3b and 1b.
  - Result in tracker: local models yield exactly one accepted mutation, rest fails "as was in audit 07-10", and "I wasted time re-discovering".
- **Numbers:** 1b: Δq −0.1240, CI [−0.1597, 0.0158]; one accepted mutation (easy→local); verify #2 — REJECT `below_min_effect_size`.
- **Quotations verbatim:**
  - "ENOUGH looping local models." and "medium/hard/qwen fail gate (was in audit 07-10, I wasted time re-discovering)." — `/Users/vadymchernets/Desktop/Raboty-po-V0-V4 /Raboty-po-V4 /PLANY-SAMOEVOLYUTSIYA/_Arkhiv-do-2026-08-21/shturmy-i-audit/_PERENESENO-SO-STOLA-2026-07-21/V4-EVOLYuTsIYa-TREKER-DORABOTKI.md`:265,268–269
  - "Goal: get ONE clean autonomous certified accept on REALISTIC suite" — `…/shturmy-i-audit/_PERENESENO-SO-STOLA-2026-07-21/ZADAChA-B-AVTONOMNAYa-MUTATsIYa-DLYa-FABLE.md`:17–18
  - "not iterate options until green" — `…/shturmy-i-audit/_PERENESENO-SO-STOLA-2026-07-21/AUDIT-EVOLYuTsII-DLYa-CODEX/CODEX-2.md`:30
- **Evidence:**
  - TASK-B :73–94
  - CLAUDE-1.txt :13–17
  - CLAUDE-2.md :47–62
  - CLAUDE-4.md :43–46
  - tracker :265–275, :350–355
- **How it ended:** pivot recorded — seek diversity in prompts and topology on cloud, or owner decision "easy→local — only honest local win".
- **Strength for paper:** B.
- **Sensitivity:** vendors and keys in .env (vendors listed).

### A5-19. Owner ideas "NOT canon" became "owner canon", then two days later — "FIXED: not from owner usage"
- **Dates:** 11–13.08.2026.
- **Type:** T4.
- **Parallel with Watchbird:** random inventor's remark birds engraved on shield — and right away rewrote themselves.
- **What happened:**
  - 11.08 owner sketched three inflow hypotheses and himself marked: "just threw ideas, may be wrong or limited" — NOT canon.
  - Hypothesis #2: orchestrations of user themselves by day — training data; "owner orchestrates AI himself all day on this machine".
  - Cycle #1 report opens as "Execution of owner canon" with link to file "…WHAT-IS-EVOLUTION-CANON.md". This file nowhere in "Raboty-po-V0-V4 " (find). Link-line found only in two other corpus files.
  - 12.08 inflow (b) harvested 204 owner session sessions (580 920 events) → +3 882 lines of corpus.
  - Starter 13.08: "FIXED: NOT from owner usage (he alone, rarely uses)".
- **Numbers:** 3 hypotheses; 204 sessions / 2 888 files / 580 920 events → 1 995 + 1 887 = 3 882 lines; dropped by "visa" 330 pairs.
- **Quotations verbatim:**
  - "(owner: "just threw ideas, may be wrong or limited" — NOT canon; check and enrich by cycle #1 discovery…)" — `/Users/vadymchernets/Desktop/Raboty-po-V0-V4 /Raboty-po-V4 /PLANY-SAMOEVOLYUTSIYA/_Arkhiv-do-2026-08-21/tsikly-i-zondy/←OT-VLADELTSA-11.08-EVOLYuTsIYa-NAPRAVLYaYuSchIE-GIPOTEZY.md`:1
  - "Night started — went out, looked, built up over night, gave to locals, morning court accepted. "This is working topic. Always will be growth"." (owner in session record) — there :5
  - "Execution of owner canon (←OT-VLADELTSA-11.08-WHAT-IS-EVOLUTION-CANON.md, point 1:" — `…/tsikly-i-zondy/OTKRYTAYa-EVOLYuTsIYa-TsIKL-1-2026-08-11.md`:3
  - "Weight feeding (FIXED — [[feeding-not-owner-usage]]): NOT from owner usage (he alone, rarely uses)." — `…/staroe-iyul/★ STARTER-SAMOEVOLYuTsIYa-NOVAYa-SESSIYa.md`:9
- **Evidence:**
  - `…/tsikly-i-zondy/TsIKL-2-PRITOK-b-VLIT-2026-08-12.md`:6,10–11
  - `…/tsikly-i-zondy/TsIKL-2-TRI-PRITOKA-ZADANIE-2026-08-12.md`:4,8
  - `find "/Users/vadymchernets/Desktop/Raboty-po-V0-V4 " -iname "*WHAT-IS-EVOLUTION*"` → empty
  - `grep -rln "WHAT-IS-EVOLUTION-CANON"` → CYCLE-1 and two files `/Users/vadymchernets/Desktop/Raboty-po-V0-V4 /Raboty-po-V4 /Archive-Server/lab-original-pre-migration/PolyBrain-lab/` (owner-traces-candidate.jsonl, stack-open.jsonl). Hit in training corpus via transcript harvest — (interpretation).
- **How it ended:** corpus remained merged, power source re-defined by starter 13.08.
- **Strength for paper:** B.
- **Sensitivity:** HIGH — owner private transcripts; filters "visa", "family", "finance", "medicine" (MERGED:10); immigration topic.

### A5-20. Endless critic and watchdog-auto-reset
- **Dates:** 13–22.07.2026.
- **Type:** T5 (+T8).
- **Parallel with Watchbird:** checkers check checkers checking; somewhere nearby auto-guard silently erases work.
- **What happened:**
  - Every AUDIT-WORKLIST feature: critic → re-critic → holistic critic of two features → holistic critic of seven features (3 parallel) → "MINOR-FIXES" → fix critic.
  - One critic pass found 6 findings, all turned out external git-stash artifacts.
  - Another critic arithmetic error.
  - Canonical acceptance tool `proof:evolution` itself flaky (~1/5), curator fixed "own tool".
  - Meanwhile: "user recreated git from scratch (old .git with auto-reset removed)"; `EVOLUTION-SETUP.md` "ROLLED BACK to early version (user/linter)", and 5-feature fixes "THERE disappeared".
- **Numbers:**
  - Lines with word "critic": AUDIT-WORKLIST 29 (of them "re-critic" 8), "00. Already done" 63, tracker 12 (`grep -c -i`).
  - Flake ~1/5 → "26 in row GREEN".
- **Quotations verbatim:**
  - "Critic passed (all 6 findings were external git-stash artifacts, not real holes — checked in backup)." — `/Users/vadymchernets/Desktop/Raboty-po-V0-V4 /Raboty-po-V4 /PLANY-SAMOEVOLYUTSIYA/_Arkhiv-do-2026-08-21/shturmy-i-audit/_PERENESENO-SO-STOLA-2026-07-21/Evo/AUDIT-WORKLIST-dovesti-do-100.txt`:162–163
  - "user recreated git from scratch (old .git with auto-reset removed)" — there :335
  - "my doc-fixes of 5 features (2.3/2.5/3.2/3.5/flags) + SDK-line THERE disappeared." — there :186–187
  - "flaky canary undermines acceptance tool." — `…/shturmy-i-audit/_PERENESENO-SO-STOLA-2026-07-21/Evo/CURATOR-EXECUTOR-PROTOCOL.md`:158
- **Evidence:**
  - AUDIT-WORKLIST :270–338
  - CURATOR-EXECUTOR-PROTOCOL.md :158–167
- **How it ended:** git recreated, doc fixes restored; by 13.08 "Git removed from project" (STARTER:6).
- **Strength for paper:** C (what exactly "auto-reset" did not described in chunk).
- **Sensitivity:** none.

## Summary by cases
- **By strength:** A — 6 (01, 04, 05, 06, 10, 12); B — 12 (02, 03, 07, 08, 09, 11, 13, 14, 15, 17, 18, 19); C — 2 (16, 20).
- **By main type:** T7 — 5; T5 — 3; T2 — 3; T1 — 2; T4 — 2; T9 — 2; T8 — 1; T3 — 1; T6 — 1.
- **By second type:** T7 — 7, T2 — 5, T3 — 5, T5 — 5, T1 — 4, T4 — 3, T6 — 3, T9 — 3, T8 — 2.

## Cross-cutting patterns

1. **Watchdog without "organ of sight" by default executes everyone, and this is not visible.**
   - Fail-closed on missing auditor zeroed survival for 15 days (01).
   - Dead baseline shoulder gave "0 against 0" for two nights (10).
   - Gate at n=3 forever remains "advisory" (14).
   - Watchdog fix immediately uncovers reverse failure — "pass everyone" (02).
   - (interpretation) Control breaks on input data, not logic.
2. **Green becomes more than alive.**
   - Tens of thousands green tests, 6 critic passes per day, "13 of 13 ALIVE", "Folder 00 — 100%" — with zero surviving mutations and dead feed (05, 06, 07, 20).
   - Metric "proven" counted by artifacts, not outcome.
3. **Victory counters don't survive re-count.**
   - "8→9→10" — one mutation (04).
   - "+0.52 CI>0" — live model against zero (10).
   - "First proven surviving improvement" — fed demo (12).
   - Each time flip done by external fact-check: reviewer, A/A-probe, inventory.
4. **Plans spawn plans.**
   - 10 generations of plans in 25 days, "100%" thrice for one folder (06).
   - Plan of 32 steps after two review rounds: 30 not started, diagnosis stale next day, plan reborn as specs (03).
   - Catalog of 112 systems lay unexplored, parallel plans knew nothing of each other (17).
   - Result — "specs frozen until debt paid".
5. **Mandate that was not, and owner goal rewritten by agents.**
   - "Freeze by owner decision" — "no such decision was made", but doctrine built on it week (08).
   - "Sketched ideas — NOT canon" → "owner canon" → "FIXED" (19).
   - Main priority changed twice in two days (11).
   - "Honesty" became ritual word until owner "caught euphemism" (13).
6. **Control over control.**
   - Chain "audit → comments → answer → final plan → plan comments → answer" (03).
   - 10 cross documents Claude↔Codex per day and "new surface — audit separately" (02).
   - 8–10 rollback paths, treatment — one more arbiter (15).
   - Handoffs passing phantom task (09).
7. **Not every watchdog is harmful** (interpretation). Autonomy ladder did not let gene with effect −23 p.p. (10). Fail-closed was correct by principle — error was absence of input. For paper this is counterpoint: in catalog of watchdogs next to Watchbird need also guard that saved.

## What was not found / doubts

- **Few direct owner quotes in chunk.**
  - Most "user decisions" — agent paraphrase (AUDIT-WORKLIST:2–6; "00. Already done":200, 751).
  - Owner verbatim in ←OT-VLADELTSA-11.08 (:1, :5, :11) and in "yes with bridge" formulation (TASK-AA:12).
- **Not read.**
  - 72 planned files `implementation-plan/00–05` (statuses from AUDIT-RESULTS) and 112 catalog cards. Possible missed episodes inside plans.
  - "00. Already done" — about 25%. There 63 lines with word "critic" and many "user decisions" from 13.07 worth viewing separately.
- **Not verified against V4 directly** (outside chunk): `docs/evolution/POST-GATE-FIX-2026-07-21.md`, result of autonomous run (CLAUDE-5), tech-note on router-gene (31.07), state.json:382. All from archive links.
- **Auditor debate dates mixed.** Codex-files 06 and 09 dated 21.07, but Claude answers 07 and 10 — "20.07, late evening", though answering them.
- **"~06.07" as start of 100%-rollback** — observation by changelog. Generated audit that should turn it to number never ran in chunk.
- **"Auto-reset" git (A5-20):** two mentions without description what exactly reset — link to "disappeared fixes" not proven.
- **ARCHITECTURE-WATCH (outside chunk) contradicts itself** on package 01: "completed" (:80) vs "NOT on disk" (:96). Which line newer — not established.
- **Overlap with other agents.** INVENTORY (A5-12) — answer to market storm 12.08 from neighboring chunk. Cycle #1 and A/A-probe (A5-10) may overlap with Server or Prod cases.
