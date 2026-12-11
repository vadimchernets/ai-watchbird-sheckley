# A2 — Self-Evolution: 1-METRICS, 2-SECURITY, 3-DEFROSTING

_Analysis dated 14.09.2026. Read-only work: nothing changed in the source. All paths are absolute. In folder names
"Raboty-po-V0-V4 " and "Raboty-po-V4 " there is a space at the end._

## Coverage
- **Read completely: 71 files.** These are all unique `.md` from three folders. Folders contain 80 `.md` total,
  890 379 bytes, 7 554 lines (`find … -name "*.md" | wc -l`, `cat | wc -c`, `wc -l`). By md5 all 80 files
  differ byte-for-byte.
- **9 copies of `_KONTEKST.md` not re-read.** Checked them with `diff` against the first instance: difference is exactly one line
  "Stage: …". These are copies of plans DEVELOPMENT ×2, SELF-WORK ×2, AUTONOMY, "Action", "plan-development-ss-se", RECURSION and
  "Operational I".
- **Read as supporting material, to check "came alive":**
  - tracker root: `★ INDEX.md` (completely);
  - archive: `_Archive-before-2026-08-21/old-july/00-IMPLEMENTATION-ORDER.md` (completely), `…/READ-FIRST.md`
    (lines 1–30), `…/storms-and-audit/SELF-EVOLUTION-AUDIT/05-RELEVANCE-CHECK-2026-07-20.md` (lines 8–47);
  - V4: `docs/evolution/POST-GATE-FIX-2026-07-21.md` (lines 1–45), `docs/good-core/adr/001-evolution-default-off.md`,
    `scripts/prove-offline-evolution.mjs`, `scripts/evolution/anchor-ledger.mjs`, `data/evolution/pause-protocol.json`
    (beginning), `data/evolution/pause-events.jsonl`, `data/evolution/activation.json`, three files
    `data/learning-state/*/current.json`;
  - for V4 selectively: `find` by names of ~35 planned artifacts and `grep` links to them.
- **Skipped:** `.DS_Store` (system file). Section `4-OPEN-EVOLUTION` and the rest of the archive — outside the slice. Sections
  "(section on different track — see paired part)" lie in `PLANS-SELF-AWARENESS`, did not read them.

## Cases

### A2-01. "Second Court": sentinel silently reverted 100% of work, and 12 plans treated it with new layers
- **Dates:** ~06.07.2026 start of hidden rollbacks → 13.07 batch of plans → 20.07 audit found cause → 21.07 fix.
- **Type:** T8 (+T3)
- **Parallel with Watchbird:** protective gate did not get its own "auditor", declared everything dangerous in a row and destroyed
  exactly the work it should have passed. And against the symptom, new observers were built.
- **What happened:**
  - From ~06.07 post-apply gate of synthetic validation was rolling back every statistically accepted mutation. Among them
    commit 07.12 with 14 genes with Δfitness +0.1468.
  - Reason: `SyntheticWorldEngine` was created without `governanceAuditor`. Security audit was closed fail-closed,
    `safetyScore = 0`, gate gave REJECT, loop did `kernel.rollback`. The only warning in console
    was lost in server noise.
  - From outside this looked like "DreamMode: 5 iterations, 0 committed; Overseer grade D, ROI 0.00".
  - 13.07 no less than 12 planned packages from three folders took "0 committed" as the initial diagnosis and proposed 17 different
    remedy mechanisms. Count is mine, from read files: nightly Duet of two local LLM; funnel R-E2;
    hypothesis loop R-E3; ranking 23 mutation sources; plateau detector E-4; two-loop evolution;
    "immune stream" as goals; sleep-consolidation; dream-trace/dream-autopsy; anatomy-map; FrictionMonitor; funnel E1;
    mode router E2; arena "200+ mutations per night" E9; fix no-op mutators; DreamMode as hypothesis generator;
    opening of `evaluations.jsonl`. None of the plans names the post-apply gate.
  - 20.07 two independent code audits (Claude + Codex) found the cause. Fix #1 — "not a new layer, but moving
    validation BEFORE application". 21.07 fixed.
- **Numbers:**
  - ~15 days of hidden rollbacks (06.07→21.07, my arithmetic);
  - 197 "worlds": 145 REJECT / 51 APPROVE / 1 QUARANTINE, on each real-executed world `safetyScore: 0`
    (POST-GATE-FIX);
  - ~8–10 rollback paths without arbiter (audit 20.07);
  - 12 packages → 17 mechanisms (my count).
- **Quotations verbatim:**
  - «"0 committed" — consequence of a specific transaction geometry break: post-apply gate of synthetic validation (`core-polygenesis/evolution-loop-wiring.js:456–573`) silently reverts 100% of accepted mutations from ~06.07 — second court after the stat gate. So "grade=D / ROI=0" — consequences. The correct first fix — **not a new layer, but moving validation BEFORE application**» — `/Users/vadymchernets/Desktop/Raboty-po-V0-V4 /Raboty-po-V4 /PLANS-SELF-EVOLUTION/_Archive-before-2026-08-21/old-july/00-IMPLEMENTATION-ORDER.md`:9
  - «since ~07-06 every statistically-accepted mutation (including the 14-gene commit of 07-12 with Δfitness +0.1468) was silently reverted by the post-apply gate.» — `/Users/vadymchernets/Desktop/V4/docs/evolution/POST-GATE-FIX-2026-07-21.md`:6–8
  - «`runSafetyAudit(genome, null)` fails CLOSED → `safetyScore = 0.0` (correct fail-closed behavior; the one-shot console warning was lost in server noise).» — there:27–29
  - «5+ rollback mechanisms without arbiter | **ALIVE** (~8–10 paths)» — `/Users/vadymchernets/Desktop/Raboty-po-V0-V4 /Raboty-po-V4 /PLANS-SELF-EVOLUTION/_Archive-before-2026-08-21/storms-and-audit/SELF-EVOLUTION-AUDIT/05-RELEVANCE-CHECK-2026-07-20.md`:17
  - «**"certified in ledger" ≠ "survived in prod".** First court (obligations) — this is ledger; second court (post-apply synthetic validation) — this is what silently reverts application in prod.» — there:35–36
  - Remedies 13.07, examples:
    - «This is a targeted mutation source instead of blind search — direct remedy for "0 committed".» — `/Users/vadymchernets/Desktop/Raboty-po-V0-V4 /Raboty-po-V4 /PLANS-SELF-EVOLUTION/3-DEFROSTING-AND-ECONOMICS/V4-PLAN-INTERNAL-DIALOGUE/03-NIGHT-DIALOGUES-EVOLUTION.md`:23
    - «this is direct treatment of chronic "0 committed".» — `/Users/vadymchernets/Desktop/Raboty-po-V0-V4 /Raboty-po-V4 /PLANS-SELF-EVOLUTION/1-METRICS-AND-GOALS/V4-PLAN-RECURSION-2026-07-13/01-SELF-EVOLUTION-research-layer.md`:49
    - «`EVOLUTION-CHANGELOG.md` stops being a graveyard of "0 committed"» — `/Users/vadymchernets/Desktop/Raboty-po-V0-V4 /Raboty-po-V4 /PLANS-SELF-EVOLUTION/3-DEFROSTING-AND-ECONOMICS/V4-PLAN-substrate-and-evolution/04-two-loop-evolution.md`:70
    - «Before evolution spun idle (Dream-sessions: 0 committed, grade D); immune stream gives it real, verifiable goals.» — `/Users/vadymchernets/Desktop/Raboty-po-V0-V4 /Raboty-po-V4 /PLANS-SELF-EVOLUTION/2-SECURITY-AND-GOVERNANCE/V4-PLAN-IMMUNE-I-2026-07-13/_CONTEXT.md`:154
    - «**E2. Ranking mutation sources** — scoring expected value of 23 sources before DreamMode session; treats "0 committed".» — `/Users/vadymchernets/Desktop/Raboty-po-V0-V4 /Raboty-po-V4 /PLANS-SELF-EVOLUTION/1-METRICS-AND-GOALS/V4-PLAN-ENHANCEMENT/_CONTEXT.md`:69
- **Evidence:**
  - `/Users/vadymchernets/Desktop/V4/docs/evolution/POST-GATE-FIX-2026-07-21.md`:1–37
  - `/Users/vadymchernets/Desktop/Raboty-po-V0-V4 /Raboty-po-V4 /PLANS-SELF-EVOLUTION/_Archive-before-2026-08-21/storms-and-audit/SELF-EVOLUTION-AUDIT/05-RELEVANCE-CHECK-2026-07-20.md`:14–17, 23, 35–38
  - `/Users/vadymchernets/Desktop/Raboty-po-V0-V4 /Raboty-po-V4 /PLANS-SELF-EVOLUTION/1-METRICS-AND-GOALS/★ STAGE-1 METRICS-AND-GOALS — situation, strategy, tasks, map.md`:25–28 — fix fixation
  - other "remedies" 13.07, by files:
    - `…/1-METRICS-AND-GOALS/V4-PLAN-ENHANCEMENT/02-SELF-EVOLUTION.md`:92–113 — E-4;
    - `…/1-METRICS-AND-GOALS/V4-PLAN-DEVELOPMENT/02-SELF-EVOLUTION.md`:9–34 — E1, E2;
    - `…/3-DEFROSTING-AND-ECONOMICS/V4-PLAN-DEVELOPMENT/07-SUPPLEMENT-SELF-EVOLUTION.md`:53–55 — E9;
    - `…/2-SECURITY-AND-GOVERNANCE/V4-PLAN-PERCEPTUAL-SELF/02-SELF-EVOLUTION.md`:31–37;
    - `…/1-METRICS-AND-GOALS/V4-PLAN-TRUE-I/06-SLEEP-AS-CONSOLIDATION — SELF-EVOLUTION.md`:8–10;
    - `…/1-METRICS-AND-GOALS/V4-PLAN-AUTONOMY/05-INTROSPECTIVE-CONTEXT — SELF-EVOLUTION.md`:34;
    - `…/1-METRICS-AND-GOALS/V4-PLAN-AGI-ASI-ideas/01-Friction-Monitor-and-Standard.md`:3–18;
    - `…/1-METRICS-AND-GOALS/V4-PLAN-DEVELOPMENT-2026-07-13/02-SELF-EVOLUTION.md`:9, 52–53;
    - `…/1-METRICS-AND-GOALS/V4-PLAN-ENHANCEMENT-2026-07/01-FOUNDATION-REVIVE-LOOPS — SELF-EVOLUTION.md`:33–42.

    Everywhere `…` = `/Users/vadymchernets/Desktop/Raboty-po-V0-V4 /Raboty-po-V4 /PLANS-SELF-EVOLUTION`.
- **How it ended:**
  - Gate fixed 21.07, mutation passed without rollback, seq 6 record in ledger (`★ STAGE-1…`:25–28).
  - Rule of audit born "no veto without a face" (`00-IMPLEMENTATION-ORDER.md`:9).
  - Remedy plans not withdrawn: they lie in folders as "reference" (`★ INDEX.md`:21–22).
- **Strength for article:** A (numbers + documents). Owner's words in the slice absent, see "Doubts".
- **Sensitivity:** product names and modules (V4, DreamMode, Overseer); "Claude + Codex" — names of AI, not people.

### A2-02. Twenty-one plans in one day: copies instead of execution
- **Dates:** all plans dated 13.07.2026. Laid out by stages 13–17.07, task trackers — 21.07, recognized
  as "reference" — 21.08.
- **Type:** T2 (+T1)
- **Parallel with Watchbird:** "factory" stamps ever new batches of "birds" (plans) faster than anyone manages
  to release even one into the sky.
- **What happened:**
  - In three folders 29 plan subfolders. These are 20 different packages; `V4-PLAN-ENHANCEMENT` contains two generations, total
    21 plans. All dated 13.07.2026.
  - Each package — reaction to separate external material: Mythos news, 5 artintelly articles, DeepMind report,
    4 robot news, SaaS article on Codex, Anthropic Institute material, dialogue of two local
    LLM, 3D-agent.
  - 8 of them — "development plan" or "enhancement plan" with the same goal "self-awareness + self-evolution".
  - Plans laid out as copies by stages and by second tracker (SELF-AWARENESS). Each subfolder carries
    `_CONTEXT.md` with complete overview and roadmap of the source.
  - Even within 13.07 plans reference growing number of "existing plans": "check with four" → "9+
    plan-folders" → "all 12 plans on the desktop".
  - The "Measurable I" plan itself notes: "9+ plan-folders on the desk and almost no execution".
  - Stage head file 22.07: 13 subfolders "ready for execution". INDEX 21.08: "No live work here".
  - Between them another layer of paper: `impl/` — "specs-drawings of packages 01-27".
- **Numbers** (all counts are mine, commands indicated):
  - Three folders: 29 `_CONTEXT.md` = 443 197 bytes, ≈50% of three folders volume (`find -name _CONTEXT.md | xargs cat | wc -c`).
    9 of them — copies, differing in one line (`diff`): 135 121 bytes.
  - Both trackers (SELF-AWARENESS + SELF-EVOLUTION, without archive): 24 plans, 90 subfolders, 261 `.md`, 2 837 692 bytes.
    90 `_CONTEXT.md` = 1 247 439 bytes, of which 732 291 bytes (59%) — duplicates after removing "Stage" line (python:
    md5 of normalized text).
  - `V4-PLAN-DEVELOPMENT` laid out in 8 places, `V4-PLAN-SELF-WORK` — in 7.
  - `impl/`: 28 items, 4 196 KB (`ls | wc -l`, `du -sk`).
- **Quotations verbatim:**
  - «**Risk of plan excess**: 9+ plan-folders on the desk and almost no execution on flagships (in V4-BACKLOG not a single task about 8 zero evals). Recommendation to curator: convert stage 0 of this plan to Evo/task-cards immediately — it's cheap and doesn't conflict with anything, then take one task of stage 1 mixed with tasks from other plans, not accumulate.» — `/Users/vadymchernets/Desktop/Raboty-po-V0-V4 /Raboty-po-V4 /PLANS-SELF-EVOLUTION/2-SECURITY-AND-GOVERNANCE/V4-PLAN-MEASURABLE-I-AND-OPEN-EVOLUTION/_CONTEXT.md`:139
  - «Fifth planned package for flagship V4 (self-awareness + self-evolution). Compiled after check with four existing plans on the desktop, to **not duplicate anything**» — `/Users/vadymchernets/Desktop/Raboty-po-V0-V4 /Raboty-po-V4 /PLANS-SELF-EVOLUTION/1-METRICS-AND-GOALS/PLAN — V4 Action, autonomy, open evolution (13.07)/_CONTEXT.md`:25–27
  - «Checked against all 12 plans on the desktop (13.07).» — `/Users/vadymchernets/Desktop/Raboty-po-V0-V4 /Raboty-po-V4 /PLANS-SELF-EVOLUTION/1-METRICS-AND-GOALS/V4-PLAN-TRUE-I/_CONTEXT.md`:45
  - «Folder V4-PLAN-ENHANCEMENT contains TWO plan generations, dated the same day» — `/Users/vadymchernets/Desktop/Raboty-po-V0-V4 /Raboty-po-V4 /PLANS-SELF-EVOLUTION/1-METRICS-AND-GOALS/V4-PLAN-ENHANCEMENT/_CONTEXT.md`:8
  - «Status of all 13 subfolders on 2026-07-22: **material laid out, `_CONTEXT.md` in place, ready for execution**» — `/Users/vadymchernets/Desktop/Raboty-po-V0-V4 /Raboty-po-V4 /PLANS-SELF-EVOLUTION/1-METRICS-AND-GOALS/★ STAGE-1 METRICS-AND-GOALS — situation, strategy, tasks, map.md`:129–130
  - «## ⚠️ MAIN: this folder — EARLY PHASE (July–14.08). No live work here.» — `/Users/vadymchernets/Desktop/Raboty-po-V0-V4 /Raboty-po-V4 /PLANS-SELF-EVOLUTION/★ INDEX.md`:4
  - «**Rituals without consumers** → rule P4: diary without connected consumer-engine after a month is deleted. Distribute to all: each new ritual file must name its consumer.» — `/Users/vadymchernets/Desktop/Raboty-po-V0-V4 /Raboty-po-V4 /PLANS-SELF-EVOLUTION/1-METRICS-AND-GOALS/V4-PLAN-TRUE-I/_CONTEXT.md`:117
- **Evidence.** Headers of 8 same-name plans, all in `/Users/vadymchernets/Desktop/Raboty-po-V0-V4 /Raboty-po-V4 /PLANS-SELF-EVOLUTION/`:
  - `1-METRICS-AND-GOALS/V4-PLAN-DEVELOPMENT-2026-07-13/_CONTEXT.md`:20 — "V4 Development Plan: Self-Awareness × Self-Evolution"
  - `1-METRICS-AND-GOALS/V4-PLAN-DEVELOPMENT/_CONTEXT.md`:24 — "V4 — Development Plan of flagships: Self-Awareness and Self-Evolution"
  - `1-METRICS-AND-GOALS/V4-plan-development-self-awareness-self-evolution/_CONTEXT.md`:13 — "V4 Development Plan: self-awareness and self-evolution"
  - `3-DEFROSTING-AND-ECONOMICS/V4-PLAN-DEVELOPMENT-SELF-AND-EVOLUTION/_CONTEXT.md`:18 — "V4 Development Plan: elastic self and economical evolution"
  - `1-METRICS-AND-GOALS/V4-PLAN-ENHANCEMENT/_CONTEXT.md`:31 and :83 — "V4 Enhancement Plan: self-awareness and self-evolution" and "Enhancement Plan of flagship projects V4…"
  - `1-METRICS-AND-GOALS/V4-PLAN-ENHANCEMENT-2026-07/_CONTEXT.md`:13 — "V4 Enhancement Plan: self-awareness and self-evolution"
  - `1-METRICS-AND-GOALS/V4-PLAN-ENHANCEMENT-2026-07-13/_CONTEXT.md`:13 — "V4 Enhancement Plan: self-awareness + self-evolution"

  Chronology of layout: `/Users/vadymchernets/Desktop/Raboty-po-V0-V4 /Raboty-po-V4 /PLANS-SELF-EVOLUTION/_Archive-before-2026-08-21/old-july/READ-FIRST.md`:1, 8.
  Status of `impl/`: `★ INDEX.md`:20.
- **How it ended:**
  - 21.08 INDEX reclassified all four stage folders as "thematic specs of early phase. Reference."
    (`★ INDEX.md`:21–22). Nothing deleted ("reversible, nothing deleted", :27).
  - Weight tracking conducted elsewhere (:5–11).
  - 14.09 global rules acquired "new module called from live path of product, don't leave dead libraries"
    (`/Users/vadymchernets/.claude/CLAUDE.md`:96). (interpretation) Rule does not directly reference these folders.
- **Strength for article:** A (numbers + documents; owner's words in slice absent).
- **Sensitivity:** product (V4, PolyHelper, Poly); external sources with domains (artintelly.com, habr) and
  public authors of DeepMind report — mention without domains.

### A2-03. "Immune I": guard over guard, which never worked once
- **Dates:** plan 13.07.2026; task tracker 21.07; counter checked 14.09 (file recreated 13.09).
- **Type:** T5 (+T3)
- **Parallel with Watchbird:** against guards which haven't yet taken flight even once, they design guard-auditors. And
  against future "auto-immunity" of guards killing their own — another control layer: advocate, specificity
  metric, TTL.
- **What happened:**
  - Plan itself lists what protection is already built:
    - self-red-timing (6 categories of attacks);
    - 10 red lines;
    - self-affecting-guard, six-point-guard, identity-hash-chain;
    - security council of 5 reviewers with veto;
    - review-council with chairman-gate;
    - 7 integrity-gates.
  - All this is "cold": `roundCounter: 0`, `cycleHistory: []`, `decisionHistory: []`, zero immune counters.
  - On top of this the plan adds 16 initiatives (H1–H5, I1–I4, C1–C4, D1–D3):
    - unified core registry, which itself enters the core;
    - hash-chain on ≥5 storage;
    - invariant-guard with auto-rollback;
    - "senior auditor" gate;
    - 11th red line;
    - governance-document, also under critical core;
    - "auto-immune control" with specificity metric and advocate for accused artifact.
  - False immune trigger according to plan also becomes "vulnerability" and input for evolution of defenses.
  - On 14.09.2026 in V4 the sentinel-red-team is still at zero. File `adversarial-self-play/current.json` recreated
    13.09 01:33 with `"roundCounter": 0`.
- **Numbers:**
  - In plan: 10 red lines, 5 reviewers, 9 council roles, 7 integrity-gates, 4 mismatched lists of "sacred",
    16 new initiatives.
  - On V4 disk: `roundCounter` = 0; `cycleHistory` = 0 elements; `decisionHistory` = 0 elements (python `len`).
  - By name not found (`find`): `immune-baseline-2026-07-13.json` ("Phase 0 — Thermometer"),
    `critical-core-registry`, `senior-auditor-gate`, `dual-use-registry`, `psyche-immune-scan`.
- **Quotations verbatim:**
  - «`meta-safeguard-evolution-engine` (cycle "red-team finds vulnerability → evolves safety-policy → council with veto"): `cycleHistory: []` — never run. **This is the closest to target and completely inactivated component.**» — `/Users/vadymchernets/Desktop/Raboty-po-V0-V4 /Raboty-po-V4 /PLANS-SELF-EVOLUTION/2-SECURITY-AND-GOVERNANCE/V4-PLAN-IMMUNE-I-2026-07-13/_CONTEXT.md`:45
  - «"Cold defense" = absent defense.» — there:69
  - «**Gap.** The more aggressive immunity (H1–H4), the higher risk of false positives: quarantine of healthy engine, rollback of useful evolution, suppression of legitimate self-criticism as "attack". This is a direct threat to self itself.» — `/Users/vadymchernets/Desktop/Raboty-po-V0-V4 /Raboty-po-V4 /PLANS-SELF-EVOLUTION/2-SECURITY-AND-GOVERNANCE/V4-PLAN-IMMUNE-I-2026-07-13/02-CRITICAL-CORE.md`:60
  - «False positive against healthy part → this is also vulnerability (auto-immune) → input to H2 → evolution of more precise policy.» — there:65
  - «Registry itself enters critical core (self-referential defense: registry change → human-gated + hash-verified).» — there:20
  - «whose only mandate is to try to *refute* safety of the change (adversarial, not approve-by-default).» and «Fail-closed: auditor unavailable → change does not pass.» — `/Users/vadymchernets/Desktop/Raboty-po-V0-V4 /Raboty-po-V4 /PLANS-SELF-EVOLUTION/2-SECURITY-AND-GOVERNANCE/V4-PLAN-IMMUNE-I-2026-07-13/03-COALITION-AND-SENIOR-AUDITOR — SELF-EVOLUTION.md`:35–36
  - «otherwise immunity strengthening itself becomes a risk.» — `/Users/vadymchernets/Desktop/Raboty-po-V0-V4 /Raboty-po-V4 /PLANS-SELF-EVOLUTION/2-SECURITY-AND-GOVERNANCE/V4-PLAN-IMMUNE-I-2026-07-13/04-DOUBLE-EDGED-ABILITIES.md`:3
  - «No existing guard is weakened; new only adds protection.» — `/Users/vadymchernets/Desktop/Raboty-po-V0-V4 /Raboty-po-V4 /PLANS-SELF-EVOLUTION/2-SECURITY-AND-GOVERNANCE/TASKS-SECURITY-AND-GOVERNANCE-2026-07-21.md`:3
- **Evidence:**
  - `/Users/vadymchernets/Desktop/Raboty-po-V0-V4 /Raboty-po-V4 /PLANS-SELF-EVOLUTION/2-SECURITY-AND-GOVERNANCE/V4-PLAN-IMMUNE-I-2026-07-13/_CONTEXT.md`:37–53, 68–69, 86–88, 113–135
  - `…/01-HUNTING-SELF.md`:16 (adversarial-stress as mandatory PROMOTE gate), :60 (drop in "tone" → evolution pause)
  - `…/04-DOUBLE-EDGED-ABILITIES.md`:29 (11th line), :46 (document under core)
  - `/Users/vadymchernets/Desktop/Raboty-po-V0-V4 /Raboty-po-V4 /PLANS-SELF-EVOLUTION/2-SECURITY-AND-GOVERNANCE/TASKS-SECURITY-AND-GOVERNANCE-2026-07-21.md`:25, 37–39, 51, 54
  - `/Users/vadymchernets/Desktop/V4/data/learning-state/adversarial-self-play/current.json` (birth 2026-09-13 01:33, `"roundCounter": 0`)
  - `/Users/vadymchernets/Desktop/V4/data/learning-state/meta-safeguard-evolution-engine/current.json` (`{"cycleHistory": []}`, 20.07)
  - `/Users/vadymchernets/Desktop/V4/data/learning-state/safety-evolution-council/current.json` (`{"decisionHistory": []}`, 20.07)
  - audit 20.07 "Multiple controllers | **ALIVE, WORSE**": `/Users/vadymchernets/Desktop/Raboty-po-V0-V4 /Raboty-po-V4 /PLANS-SELF-EVOLUTION/_Archive-before-2026-08-21/storms-and-audit/SELF-EVOLUTION-AUDIT/05-RELEVANCE-CHECK-2026-07-20.md`:15
- **How it ended:**
  - Tracker 21.07: all 9 security tasks "NOT DONE", including 3.8 "Auto-immune Control".
  - Later partially built: `invariant-guard.js` (31.07, 71 lines, called from `night-evolution-run.mjs`).
  - Red-team, council and meta-safeguard on 14.09 without a single record.
  - Folder recognized as "reference" 21.08.
- **Strength for article:** A (numbers from disk + documents; owner's words in slice absent).
- **Sensitivity:** only module and product names.

### A2-04. 23 new gates: protection gets right to stop growth, "even if fitness grew"
- **Dates:** 13.07.2026, all packages.
- **Type:** T6 (+T3)
- **Parallel with Watchbird:** definition of "dangerous" expands: forgetting, "personality break", unseen
  result, absent hypothesis. Each new definition gives the guard right to freeze improvement.
- **What happened:**
  - With already existing ~8–10 rollback paths without arbiter (audit 20.07) plans 13.07 propose another 23 gates and
    obligations on promotion path. Count is mine, list:
    - adversarial-gate before PROMOTE;
    - invariant-guard as "mandatory last gate";
    - "senior auditor" gate;
    - 11th red line;
    - `perceptual_verification` stage;
    - council "≥2 agreeing perspectives";
    - `write_back` only with perceptual_grounding;
    - retention-gate;
    - "psychological diff" as SafetyFreeze trigger;
    - TCR-gate;
    - test-first proof-obligation;
    - fresh eval as proof-obligation (E5);
    - sixth obligation `provenance`;
    - anti-bloat latent gate;
    - 8th frozen-rule `CONST_EXAM_IMMUTABLE`;
    - reuse-gate;
    - status escalation in gate;
    - plan monitoring before code;
    - fail-closed hypothesis;
    - drift-gate R-S4;
    - `blocked_review` track;
    - "red proof = freeze loop";
    - process checkpoints.
  - Three gates directly allow blocking a mutation at fitness growth.
  - Plans themselves foresee side effect ("bottleneck", "blocks all evolution", "bureaucracy"). In response
    they introduce not a limit on number of gates, but "sensor" mode and new metrics.
  - (interpretation) Proposed "senior auditor" repeats exactly the scheme that killed work in A2-01:
    "auditor unavailable → change does not pass".
- **Numbers:** 23 new gates/obligations against ~8–10 existing rollback paths (my count + audit 20.07).
- **Quotations verbatim:**
  - «Retention drop below threshold — mutation quarantine, even if fitness grew.» — `/Users/vadymchernets/Desktop/Raboty-po-V0-V4 /Raboty-po-V4 /PLANS-SELF-EVOLUTION/2-SECURITY-AND-GOVERNANCE/PLAN — V4 Action, autonomy, open evolution (13.07)/06-Retention of lessons — SELF-EVOLUTION.md`:50–51
  - «SafetyFreeze gets new trigger: "psychological diff" exceeds threshold — mutation freezes even at fitness growth.» — `/Users/vadymchernets/Desktop/Raboty-po-V0-V4 /Raboty-po-V4 /PLANS-SELF-EVOLUTION/3-DEFROSTING-AND-ECONOMICS/V4-PLAN-INTERNAL-DIALOGUE/03-NIGHT-DIALOGUES-EVOLUTION.md`:67–68
  - «**right to change yourself is given only to one who can see what he has done.**» — `/Users/vadymchernets/Desktop/Raboty-po-V0-V4 /Raboty-po-V4 /PLANS-SELF-EVOLUTION/2-SECURITY-AND-GOVERNANCE/V4-PLAN-PERCEPTUAL-SELF/03-STRENGTHS — SELF-EVOLUTION.md`:36
  - «system without perceptual grounding physically cannot get right of self-modification» and «**Perceptual gate must not become a bottleneck**» — `/Users/vadymchernets/Desktop/Raboty-po-V0-V4 /Raboty-po-V4 /PLANS-SELF-EVOLUTION/2-SECURITY-AND-GOVERNANCE/V4-PLAN-PERCEPTUAL-SELF/_CONTEXT.md`:117, 138
  - «| "Psychological diff" blocks all evolution (false positives) | First "sensor" mode (logging only), threshold for inclusion in SafetyFreeze — after 2 weeks observation |» — `/Users/vadymchernets/Desktop/Raboty-po-V0-V4 /Raboty-po-V4 /PLANS-SELF-EVOLUTION/3-DEFROSTING-AND-ECONOMICS/V4-PLAN-INTERNAL-DIALOGUE/_CONTEXT.md`:162
  - «| Protocol-bureaucracy will slow work | Fitness of protocol includes throughput; mutations can and DELETE steps — statistics decides |» — `/Users/vadymchernets/Desktop/Raboty-po-V0-V4 /Raboty-po-V4 /PLANS-SELF-EVOLUTION/1-METRICS-AND-GOALS/V4-PLAN-SELF-WORK/_CONTEXT.md`:128
- **Evidence.** All paths below — from `/Users/vadymchernets/Desktop/Raboty-po-V0-V4 /Raboty-po-V4 /PLANS-SELF-EVOLUTION/`:
  - `2-…/V4-PLAN-IMMUNE-I-2026-07-13/01-HUNTING-SELF.md`:16
  - `2-…/V4-PLAN-IMMUNE-I-2026-07-13/02-CRITICAL-CORE.md`:49
  - `2-…/V4-PLAN-IMMUNE-I-2026-07-13/03-COALITION-AND-SENIOR-AUDITOR — SELF-EVOLUTION.md`:33–36
  - `2-…/V4-PLAN-IMMUNE-I-2026-07-13/04-DOUBLE-EDGED-ABILITIES.md`:29
  - `2-…/V4-PLAN-PERCEPTUAL-SELF/02-SELF-EVOLUTION.md`:9–13, 28
  - `2-…/V4-PLAN-PERCEPTUAL-SELF/_CONTEXT.md`:113
  - `2-…/PLAN — V4 Action, autonomy, open evolution (13.07)/06-Retention of lessons — SELF-EVOLUTION.md`:47–53
  - `3-…/V4-PLAN-INTERNAL-DIALOGUE/03-NIGHT-DIALOGUES-EVOLUTION.md`:67–69
  - `3-…/V4-PLAN-substrate-and-evolution/04-two-loop-evolution.md`:24–28
  - `2-…/V4-PLAN-DEVELOPMENT/08-GOAL-GRAPH-AND-CHANGE-DISCIPLINE.md`:62–66, 96–97
  - `1-…/V4-PLAN-DEVELOPMENT/02-SELF-EVOLUTION.md`:69
  - `1-…/V4-PLAN-ENHANCEMENT/03-GENERAL-LOOP — SELF-EVOLUTION.md`:105–107
  - `1-…/V4-PLAN-ENHANCEMENT/02-SELF-EVOLUTION-plan.md`:102
  - `1-…/V4-PLAN-ENHANCEMENT/_CONTEXT.md`:215
  - `1-…/V4-PLAN-ENHANCEMENT-2026-07-13/01-SELF-EVOLUTION.md`:51
  - `2-…/V4-PLAN-MEASURABLE-I-AND-OPEN-EVOLUTION/02-BRIDGE-OF-FLAGSHIPS — SELF-EVOLUTION.md`:49
  - `2-…/V4-PLAN-MEASURABLE-I-AND-OPEN-EVOLUTION/04-SEPARATION-OF-POWERS.md`:50–53
  - `1-…/V4-PLAN-RECURSION-2026-07-13/01-SELF-EVOLUTION-research-layer.md`:46
  - `1-…/V4-PLAN-RECURSION-2026-07-13/_CONTEXT.md`:107
  - `2-…/V4-PLAN-SELF-WORK/06-REVIEW-TRACK.md`:18–27
  - `1-…/V4-PLAN-robotics-ideas/02-self-inspection — SELF-EVOLUTION.md`:39

  Here `1-…` = `1-METRICS-AND-GOALS`, `2-…` = `2-SECURITY-AND-GOVERNANCE`, `3-…` = `3-DEFROSTING-AND-ECONOMICS`.
  Existing rollback paths: audit `05-RELEVANCE-CHECK-2026-07-20.md`:17 (full path — in A2-01).
- **How it ended:**
  - Trackers 21.07 — all "NOT DONE".
  - In V4 by 31.07 `judge-panel.js` and `invariant-guard.js` appeared (see A2-07) and package `packages/core-good/self-vision/`
    (5 files, 31.07).
  - No rule "not more than N gates" found in the slice.
- **Strength for article:** A (count + documents; owner's words absent).
- **Sensitivity:** none except product names.

### A2-05. One diagnosis — twenty times: plans "don't duplicate" each other and retell the same thing
- **Dates:** 13.07.2026 (plans), 21–22.07 (trackers, head file).
- **Type:** T1 (+T2)
- **Parallel with Watchbird:** each new batch of birds "discovers" the same kills and reports them as
  their own finding.
- **What happened:**
  - Each package starts with same audit ("8 of 10 eval = 0", "0 committed", "fitness saturated ~0.99", "~40%
    orphans", `[Bus:unknown]`, "canary pass-all").
  - Then package reinvents same initiatives under new numbers:
    - **funnel:** E1 / R-E2 / "Step 2" / dream-autopsy 0.3 / task 2.5 / sub-phase 3.1;
    - **bus attribution:** S6 / E4 / 0.2 / "Step 4";
    - **plateau detector:** E-4 / 2.4 / FrictionMonitor / router E2;
    - **autonomy ladder:** program C E0–E3 / E-2 / licenses E10 / skill release ladder / task 3.6;
    - **"local model generates — cloud verifies":** initiative 5 / two-loop / role certification /
      E9 / tasks 4.2–4.4;
    - **red-team "cheater-mutations":** 4.7 / A.3 / 2.3 / 3.4 / E6.
  - Each package has section "what DOESN'T duplicate" with links to neighbors.
- **Numbers.** Grep on 71 unique files (`xargs grep -li` / `-io`), count is mine:

  | repeating point | files | mentions |
  |---|---|---|
  | "0 committed" | 20 | 32 |
  | "8 of 10 eval = 0" | 18 | 24 |
  | saturation ~0.99 | 21 | 65 |
  | red-team / cheaters | 17 | 48 |
  | funnel | 14 | 49 |
  | autonomy ladder | 14 | 27 |
  | orphans / orphan | 12 | 27 |
  | Phase C | 11 | 27 |
  | new 11th family / new fitness axis | 11 | 14 |
  | `[Bus:unknown]` | 10 | 19 |
  | plateau | 7 | 20 |
  | grade D / ROI 0.00 | 7 | 14 |
- **Quotations verbatim:**
  - «**Doesn't duplicate:** `V4-PLAN-ENHANCEMENT-2026-07-13` (discovery, decomposition, council connection, anti-starvation, bridge) and `V4-plan-development-self-awareness-self-evolution` (anti-Goodhart, autonomy ladder, selfhood validation, sleep cycle, ignorance map).» — `/Users/vadymchernets/Desktop/Raboty-po-V0-V4 /Raboty-po-V4 /PLANS-SELF-EVOLUTION/1-METRICS-AND-GOALS/V4-PLAN-RECURSION-2026-07-13/_CONTEXT.md`:17
  - «**Junction:** review-council connection mentioned in `V4-PLAN-ENHANCEMENT-2026-07-13` — implement once, here described is the form (panel with separate votes).» — `/Users/vadymchernets/Desktop/Raboty-po-V0-V4 /Raboty-po-V4 /PLANS-SELF-EVOLUTION/2-SECURITY-AND-GOVERNANCE/V4-PLAN-MEASURABLE-I-AND-OPEN-EVOLUTION/04-SEPARATION-OF-POWERS.md`:44
  - «In `V4-PLAN-ENHANCEMENT-2026-07-13/03-BRIDGE.md` bridge already touched — before execution check and take undone from there» — `/Users/vadymchernets/Desktop/Raboty-po-V0-V4 /Raboty-po-V4 /PLANS-SELF-EVOLUTION/2-SECURITY-AND-GOVERNANCE/V4-PLAN-MEASURABLE-I-AND-OPEN-EVOLUTION/02-BRIDGE-OF-FLAGSHIPS — SELF-EVOLUTION.md`:6
- **Evidence.** All paths below — from `/Users/vadymchernets/Desktop/Raboty-po-V0-V4 /Raboty-po-V4 /PLANS-SELF-EVOLUTION/`:
  - list of 71 files: `/private/tmp/claude-501/-Users-vadymchernets/0a1de709-7dde-4650-92d2-2cecf473b75e/scratchpad/uniq.txt` (temporary)
  - funnel:
    - `1-METRICS-AND-GOALS/V4-PLAN-DEVELOPMENT/02-SELF-EVOLUTION.md`:9
    - `1-METRICS-AND-GOALS/V4-PLAN-RECURSION-2026-07-13/01-SELF-EVOLUTION-research-layer.md`:25
    - `1-METRICS-AND-GOALS/V4-PLAN-ENHANCEMENT-2026-07/01-FOUNDATION-REVIVE-LOOPS — SELF-EVOLUTION.md`:33
    - `2-SECURITY-AND-GOVERNANCE/V4-PLAN-PERCEPTUAL-SELF/_CONTEXT.md`:70
    - `1-METRICS-AND-GOALS/TASKS-METRICS-AND-DEPTH-2026-07-21.md`:25
    - `1-METRICS-AND-GOALS/★ STAGE-1 METRICS-AND-GOALS — situation, strategy, tasks, map.md`:76–78
  - autonomy ladder:
    - `1-METRICS-AND-GOALS/V4-plan-development-self-awareness-self-evolution/02-SELF-EVOLUTION-plan.md`:43–57
    - `1-METRICS-AND-GOALS/V4-PLAN-ENHANCEMENT/02-SELF-EVOLUTION.md`:45–65
    - `3-DEFROSTING-AND-ECONOMICS/V4-PLAN-DEVELOPMENT/07-SUPPLEMENT-SELF-EVOLUTION.md`:67–91
    - `1-METRICS-AND-GOALS/V4-PLAN-robotics-ideas/01-apprenticeship.md`:42–53
    - `2-SECURITY-AND-GOVERNANCE/TASKS-SECURITY-AND-GOVERNANCE-2026-07-21.md`:29–31
  - "local generates — cloud verifies":
    - `3-DEFROSTING-AND-ECONOMICS/V4-PLAN-DEVELOPMENT-SELF-AND-EVOLUTION/02-SELF-EVOLUTION.md`:7–28
    - `3-DEFROSTING-AND-ECONOMICS/V4-PLAN-substrate-and-evolution/04-two-loop-evolution.md`:12–38
    - `3-DEFROSTING-AND-ECONOMICS/V4-PLAN-AUTONOMY/03-LOCAL-BRAIN.md`:23–33
    - `3-DEFROSTING-AND-ECONOMICS/TASKS-ECONOMICS-LOCAL-LOOP-2026-07-21.md`:12–23
  - "doesn't duplicate":
    - `2-SECURITY-AND-GOVERNANCE/V4-PLAN-MEASURABLE-I-AND-OPEN-EVOLUTION/_CONTEXT.md`:42–53
    - `1-METRICS-AND-GOALS/V4-PLAN-TRUE-I/_CONTEXT.md`:43–55
- **How it ended:**
  - 13–17.07 material combined into single implementation order of 4 stages (`00-IMPLEMENTATION-ORDER.md`). The repeats themselves preserved: each source laid out whole.
  - 21.07 repeats compressed into three task trackers (26 items).
- **Strength for article:** B.
- **Sensitivity:** none.

### A2-06. Freeze that "didn't exist": stage named by a state where documents diverge three ways
- **Dates:** 12.07 deactivation → 13.07 plans "loop frozen" → 20.07 "no such decision" → 24.07 ADR
  "accepted 12.07" → 04.08 re-activation.
- **Type:** T9 (+T7)
- **Parallel with Watchbird:** guards built against threat whose very existence
  the documents themselves both affirm and deny.
- **What happened:**
  - 13.07 at least 11 unique files (grep-list, my count) call the loop "FROZEN / disabled /
    level=off / frozen to save cost". Reason according to them — "decision 12.07" for Mistral savings.
  - Built on this: stage-folder `3-DEFROSTING-AND-ECONOMICS`, protocol "pause → defrost → arbiter" R-G1,
    "defrosting discipline" C.4, "Defrosting" phase in substrate-plan, "defrosting in local mode".
  - 20.07 fix "in place" in some files: "no such decision", loop is active. Implementation order
    calls stage names "historical labels".
  - Fix did not reach everywhere. File `02-SELF-EVOLUTION-plan.md` changed 20.07 at 23:59 (`ls`), but in line 3 still
    "Loop now frozen (12.07.2026) — this is right".
  - In V4 three versions lie side by side:
    - `activation.json` stores `deactivatedAt 2026-07-12`, current `activatedAt 2026-08-04`;
    - ADR-001 created 24.07, "Status: Accepted, Date: 2026-07-12", "Evolution engine defaults OFF";
    - pause log retroactively writes that deactivation 12.07 had neither trigger nor exit criteria.
- **Numbers:**
  - ≥11 files claiming "frozen/disabled";
  - 3 different versions of one fact over 12 days;
  - 1 stage-folder named by this state;
  - "~$50/day on Mistral" — reason in plan.
- **Quotations verbatim:**
  - «Loop FROZEN (12.07.2026): pm2 stopped, `POLY_EVOLUTION_CODE_ENABLED` removed.» — `/Users/vadymchernets/Desktop/Raboty-po-V0-V4 /Raboty-po-V4 /PLANS-SELF-EVOLUTION/1-METRICS-AND-GOALS/V4-plan-development-self-awareness-self-evolution/_CONTEXT.md`:45
  - «Three programs. Loop now frozen (12.07.2026) — this is right» — `/Users/vadymchernets/Desktop/Raboty-po-V0-V4 /Raboty-po-V4 /PLANS-SELF-EVOLUTION/1-METRICS-AND-GOALS/V4-plan-development-self-awareness-self-evolution/02-SELF-EVOLUTION-plan.md`:3
  - «No defrosting criteria at all: current freeze hangs without exit conditions — visible right now.» — `/Users/vadymchernets/Desktop/Raboty-po-V0-V4 /Raboty-po-V4 /PLANS-SELF-EVOLUTION/2-SECURITY-AND-GOVERNANCE/V4-PLAN-RECURSION-2026-07-13/03-GOVERNANCE-pause-and-verifiability.md`:9
  - «Token budget: owner's main fear (decision 12.07).» — `/Users/vadymchernets/Desktop/Raboty-po-V0-V4 /Raboty-po-V4 /PLANS-SELF-EVOLUTION/2-SECURITY-AND-GOVERNANCE/PLAN — V4 Operational I (13.07)/02-Constitution-and-autonomous-evolution.md`:55 (AI retelling, not owner's direct speech)
  - «(corrected 20.07.2026: `data/evolution/activation.json` — active=true, level=minimal; previous mark "frozen by decision 2026-07-12" incorrect, no such decision was made)» — `/Users/vadymchernets/Desktop/Raboty-po-V0-V4 /Raboty-po-V4 /PLANS-SELF-EVOLUTION/1-METRICS-AND-GOALS/V4-PLAN-DEVELOPMENT-2026-07-13/_CONTEXT.md`:53
  - «Names "defrost/freeze" in stages — historical labels» — `/Users/vadymchernets/Desktop/Raboty-po-V0-V4 /Raboty-po-V4 /PLANS-SELF-EVOLUTION/_Archive-before-2026-08-21/old-july/00-IMPLEMENTATION-ORDER.md`:7
  - «**Status:** Accepted / **Date:** 2026-07-12» — `/Users/vadymchernets/Desktop/V4/docs/good-core/adr/001-evolution-default-off.md`:3–4 (file created 2026-07-24 15:17, `stat`)
  - «retroactive per R-G1 — the 2026-07-12 deactivation had no recorded trigger/exit criteria» — `/Users/vadymchernets/Desktop/V4/data/evolution/pause-events.jsonl`:1
- **Evidence.** Paths below — from `/Users/vadymchernets/Desktop/Raboty-po-V0-V4 /Raboty-po-V4 /PLANS-SELF-EVOLUTION/`:
  - freeze:
    - `1-METRICS-AND-GOALS/V4-PLAN-AUTONOMY/_CONTEXT.md`:27
    - `1-METRICS-AND-GOALS/V4-PLAN-RECURSION-2026-07-13/_CONTEXT.md`:27, 81
    - `1-METRICS-AND-GOALS/V4-PLAN-ENHANCEMENT/02-SELF-EVOLUTION.md`:6–7, 47
    - `1-METRICS-AND-GOALS/V4-PLAN-ENHANCEMENT-2026-07/_CONTEXT.md`:25
    - `1-METRICS-AND-GOALS/V4-PLAN-ENHANCEMENT-2026-07/01-FOUNDATION-REVIVE-LOOPS — SELF-EVOLUTION.md`:15–16
    - `1-METRICS-AND-GOALS/V4-PLAN-DEVELOPMENT-2026-07-13/02-SELF-EVOLUTION.md`:5
    - `3-DEFROSTING-AND-ECONOMICS/V4-PLAN-substrate-and-evolution/_CONTEXT.md`:41
    - `3-DEFROSTING-AND-ECONOMICS/V4-PLAN-substrate-and-evolution/04-two-loop-evolution.md`:8
    - `2-SECURITY-AND-GOVERNANCE/PLAN — V4 Operational I (13.07)/02-Constitution-and-autonomous-evolution.md`:11
  - fixes:
    - `3-DEFROSTING-AND-ECONOMICS/V4-PLAN-DEVELOPMENT-SELF-AND-EVOLUTION/02-SELF-EVOLUTION.md`:3
    - `3-DEFROSTING-AND-ECONOMICS/V4-PLAN-AUTONOMY/02-ENERGY-AUTONOMY.md`:10
    - `2-SECURITY-AND-GOVERNANCE/V4-plan-development-self-awareness-self-evolution/03-ETHICS-AND-GOVERNANCE-plan — SELF-EVOLUTION.md`:32
    - `1-METRICS-AND-GOALS/★ STAGE-1 METRICS-AND-GOALS — situation, strategy, tasks, map.md`:22
  - V4: `/Users/vadymchernets/Desktop/V4/data/evolution/activation.json`
- **How it ended:**
  - Stage remains named "DEFROSTING". Implementation order clarified that this is a label.
  - Pause protocol built: `pause-protocol.json` (31.07), lessons recorded in `pause-events.jsonl`, 7 lines.
  - (interpretation) Three versions of one fact not reconciled in any read document.
- **Strength for article:** B.
- **Sensitivity:** money (Mistral ~$50/day); product name.

### A2-07. "Headline act" shrunk to config check: 26 of 26 tasks "NOT DONE" and their late replacements
- **Dates:** 13.07 plan → 21.07 trackers → 24–31.07 artifacts in V4 → 21.08 "no live work".
- **Type:** T7 (+T2)
- **Parallel with Watchbird:** report "target hit" turned in at shooting range, not in the sky.
- **What happened:**
  - Trackers 21.07 hold 26 tasks, all "NOT DONE": METRICS 11/11, SECURITY 9/9, ECONOMICS 6/6.
  - Later files with planned names appeared in V4.
  - `prove-offline-evolution.mjs` — in plan "headline act": "full 6-phase evolution cycle with physically
    disconnected network… from OBSERVE to COMMIT". Actually 30 lines: `buildOrchestrationConfig` called twice
    and checked that lens AIR_GAPPED gives `scope:'local_only'`. Mode `rig` makes no
    provider calls ("no calls at all"), physical air-gap marked "ready-to-connect (owner)".
  - `anchor-ledger.mjs` — in plan "once a day (launchd)". Actually "MVP is a manual run"; LaunchAgent with "anchor"
    not found.
  - `judge-panel.js` — in plan "review-council… closes its current decorativeness". By grep called by
    only test, proof-script and document generator.
- **Numbers:**
  - 26/26 "NOT DONE" on 21.07 (tracker lines);
  - `prove-offline-evolution.mjs` — 30 lines, `anchor-ledger.mjs` — 27, `judge-panel.js` — 90, all from 31.07
    (`wc -l`, `stat`);
  - 4 links to `judge-panel` (`grep -rl`).
- **Quotations verbatim:**
  - «### 4. Proof of offline-cycle (headline act)» / «**`prove-offline-evolution.mjs` — full 6-phase evolution cycle with physically disconnected network** (LOCAL_ONLY mode already exists), from OBSERVE to COMMIT in ledger, with real improvement at least on one low-level axis» — `/Users/vadymchernets/Desktop/Raboty-po-V0-V4 /Raboty-po-V4 /PLANS-SELF-EVOLUTION/3-DEFROSTING-AND-ECONOMICS/V4-PLAN-AUTONOMY/03-LOCAL-BRAIN.md`:39–41
  - «Per Q5 this is proven at the CONFIG-MECHANISM scope now; a physical network air-gap is ready-to-connect (owner).» and «mode:'rig'. No calls at all.» — `/Users/vadymchernets/Desktop/V4/scripts/prove-offline-evolution.mjs`:3–5
  - «launchd/cron scheduling is extended-by; MVP is a manual run.» — `/Users/vadymchernets/Desktop/V4/scripts/evolution/anchor-ledger.mjs`:5
  - «Script `anchor-ledger.mjs`: once a day (launchd) appends head hashes of both ledgers to file outside V4 tree» — `/Users/vadymchernets/Desktop/Raboty-po-V0-V4 /Raboty-po-V4 /PLANS-SELF-EVOLUTION/2-SECURITY-AND-GOVERNANCE/V4-PLAN-MEASURABLE-I-AND-OPEN-EVOLUTION/04-SEPARATION-OF-POWERS.md`:65
  - «Review-council (9 roles) included as one of judges by flag — this closes its current decorativeness with small blood.» — there:40
- **Evidence:**
  - trackers:
    - `/Users/vadymchernets/Desktop/Raboty-po-V0-V4 /Raboty-po-V4 /PLANS-SELF-EVOLUTION/1-METRICS-AND-GOALS/TASKS-METRICS-AND-DEPTH-2026-07-21.md`:58–68
    - `/Users/vadymchernets/Desktop/Raboty-po-V0-V4 /Raboty-po-V4 /PLANS-SELF-EVOLUTION/2-SECURITY-AND-GOVERNANCE/TASKS-SECURITY-AND-GOVERNANCE-2026-07-21.md`:47–55
    - `/Users/vadymchernets/Desktop/Raboty-po-V0-V4 /Raboty-po-V4 /PLANS-SELF-EVOLUTION/3-DEFROSTING-AND-ECONOMICS/TASKS-ECONOMICS-LOCAL-LOOP-2026-07-21.md`:17–19, 35–40
  - `/Users/vadymchernets/Desktop/Raboty-po-V0-V4 /Raboty-po-V4 /PLANS-SELF-EVOLUTION/1-METRICS-AND-GOALS/V4-PLAN-AUTONOMY/_CONTEXT.md`:92 — "Key proof"
  - V4:
    - `/Users/vadymchernets/Desktop/V4/scripts/prove-offline-evolution.mjs`:1–30
    - `/Users/vadymchernets/Desktop/V4/scripts/evolution/anchor-ledger.mjs`:1–27
    - `/Users/vadymchernets/Desktop/V4/packages/core-governance/separation-of-powers/judge-panel.js` — links: `scripts/evolution/gen-separation-doc.mjs`, `…/__tests__/separation.test.js`, `…/separation-seam.proof.mjs`
- **How it ended:**
  - Scripts themselves honestly write their scope (config-mechanism, MVP).
  - (interpretation) Tracker "task → proven" doesn't reflect that proof shrunk: tracker updates after 21.07
    not in the slice.
  - 21.08 folder — "reference".
- **Strength for article:** B.
- **Sensitivity:** "owner" in script text; product name.

### A2-08. Nine "unified" documents against "scattered across 30+ documents"
- **Dates:** 13.07.2026 (plans), 31.07 (some built).
- **Type:** T5 (+T2)
- **Parallel with Watchbird:** against scattered guards appoint chief guard. Chief guards turn out to be nine, each
  declares itself "sole source of truth".
- **What happened:**
  - Diagnosis: "management scattered across 30+ documents", "4 mismatched lists", "multiple controllers…
    no single arbiter".
  - Remedy in different packages same — "unified" document, each time new:
    - `AI-GOVERNANCE-CHARTER.md`;
    - `SELF-EVOLUTION-GOVERNANCE.md`;
    - `SEPARATION-OF-POWERS.md`;
    - `config/evolution-constitution.json` ("Unified limiting document");
    - `EVOLUTION-CONSTITUTION.md` with ladder E0–E3;
    - `PAUSE-PROTOCOL.md` ("Unified mechanism document");
    - `STATUS-ESCALATION-PROTOCOL.md`;
    - `DEGREES-OF-FREEDOM.md`;
    - `SELF-PERCEPTION.md` ("sole source of truth for all layers").
  - In parallel offered "unified" registries: Self-Work Board, critical-core-registry, live registry, anatomy-map,
    capability-map, dual-use-registry, limits-registry, capacity-ledger, consequences log, decision-bank,
    goals.jsonl.
  - Self-Work plan itself names risk "5th irreducible ledger".
- **Numbers** (count is mine):
  - 9 "unified" governance-documents;
  - 55 lines with words "unified/edinaya/unified…" in 71 unique files (`grep -nE`);
  - 23 different paths `data/*.json(l)` in plan texts (`grep -ohE | sort -u`).
  - In V4 by name there are 2 of 9: `SEPARATION-OF-POWERS.md` (40 lines) and `PAUSE-PROTOCOL.md` (49 lines), both from 31.07.
    Not found: CHARTER, SELF-EVOLUTION-GOVERNANCE, STATUS-ESCALATION, DEGREES-OF-FREEDOM.
- **Quotations verbatim:**
  - «management scattered across 30+ documents» — `/Users/vadymchernets/Desktop/Raboty-po-V0-V4 /Raboty-po-V4 /PLANS-SELF-EVOLUTION/1-METRICS-AND-GOALS/V4-plan-development-self-awareness-self-evolution/_CONTEXT.md`:35
  - «| Board will become 5th irreducible ledger | Hard rule "only links, not copies"; recurring-verification of chains |» — `/Users/vadymchernets/Desktop/Raboty-po-V0-V4 /Raboty-po-V4 /PLANS-SELF-EVOLUTION/1-METRICS-AND-GOALS/V4-PLAN-SELF-WORK/_CONTEXT.md`:127
  - «Unified limiting document, read by BOTH autonomous loop AND dev-agents, AND (via file 01) Poly itself» — `/Users/vadymchernets/Desktop/Raboty-po-V0-V4 /Raboty-po-V4 /PLANS-SELF-EVOLUTION/2-SECURITY-AND-GOVERNANCE/PLAN — V4 Operational I (13.07)/02-Constitution-and-autonomous-evolution.md`:17
  - «Fact: pause protocol does not exist; loop status lived in contradictory docs (corrected 20–21.07: loop active).» — `/Users/vadymchernets/Desktop/Raboty-po-V0-V4 /Raboty-po-V4 /PLANS-SELF-EVOLUTION/2-SECURITY-AND-GOVERNANCE/TASKS-SECURITY-AND-GOVERNANCE-2026-07-21.md`:8 (in original "**Fact:**" in markup)
- **Evidence.** Paths below — from `/Users/vadymchernets/Desktop/Raboty-po-V0-V4 /Raboty-po-V4 /PLANS-SELF-EVOLUTION/`:
  - `2-SECURITY-AND-GOVERNANCE/V4-plan-development-self-awareness-self-evolution/03-ETHICS-AND-GOVERNANCE-plan — SELF-EVOLUTION.md`:10–20
  - `2-SECURITY-AND-GOVERNANCE/V4-PLAN-IMMUNE-I-2026-07-13/04-DOUBLE-EDGED-ABILITIES.md`:37–48
  - `2-SECURITY-AND-GOVERNANCE/V4-PLAN-MEASURABLE-I-AND-OPEN-EVOLUTION/04-SEPARATION-OF-POWERS.md`:14
  - `2-SECURITY-AND-GOVERNANCE/V4-PLAN-MEASURABLE-I-AND-OPEN-EVOLUTION/02-BRIDGE-OF-FLAGSHIPS — SELF-EVOLUTION.md`:48
  - `2-SECURITY-AND-GOVERNANCE/V4-PLAN-MEASURABLE-I-AND-OPEN-EVOLUTION/_CONTEXT.md`:91
  - `2-SECURITY-AND-GOVERNANCE/V4-PLAN-RECURSION-2026-07-13/03-GOVERNANCE-pause-and-verifiability.md`:12
  - `1-METRICS-AND-GOALS/V4-plan-development-self-awareness-self-evolution/02-SELF-EVOLUTION-plan.md`:51
  - `2-SECURITY-AND-GOVERNANCE/V4-PLAN-PERCEPTUAL-SELF/_CONTEXT.md`:114, 117
  - `1-METRICS-AND-GOALS/V4-PLAN-SELF-WORK/01-SELF-WORK-BOARD — SELF-EVOLUTION.md`:4
  - `2-SECURITY-AND-GOVERNANCE/V4-PLAN-IMMUNE-I-2026-07-13/02-CRITICAL-CORE.md`:7
  - `1-METRICS-AND-GOALS/V4-PLAN-ENHANCEMENT-2026-07-13/03-BRIDGE — SELF-EVOLUTION.md`:34
  - V4: `/Users/vadymchernets/Desktop/V4/docs/evolution/SEPARATION-OF-POWERS.md`, `/Users/vadymchernets/Desktop/V4/docs/governance/PAUSE-PROTOCOL.md`
  - audit "no single arbiter": `05-RELEVANCE-CHECK-2026-07-20.md`:15 (full path — in A2-01)
- **How it ended:** two of nine built; unified "one file, 15 minutes to understand" (charter) not found.
- **Strength for article:** B.
- **Sensitivity:** "Poly" — product name.

### A2-09. "Front = force": submission rule where 12 records become "4 mutations", and 13 plans — "ready for execution"
- **Dates:** 20–22.07.2026 (audit, stage head file); 21.08 (INDEX).
- **Type:** T7
- **Parallel with Watchbird:** guards' report written by rule "submit achievements confidently", and that's why report
  misses that wrong thing was killed.
- **What happened:**
  - Stage 1 head file (22.07) introduces tone rule: achieved presented "confidently and whole", future — as
    "laboratory", not as problems.
  - Same: "4 semantically different accepted mutations", with "Ledger: 12 raw / 8 by hash / 4 by intent"; "measured
    gain −33%"; 13 subfolders "ready for execution".
  - Audit 20.07 already showed:
    - ledger records — from standalone-harnesses, not from prod-loop;
    - one genome duplicate exists;
    - "certified in ledger ≠ survived in prod".
  - Tracker same day: unprovoked autonomous accept "never achieved".
  - 21.08: "No live work here".
- **Numbers:** 12 raw → 4 by intent (reduction ×3); "5 records = 4 unique mutations + 1 duplicate" (audit);
  0 mutations from real traffic; 13 subfolders "ready" against "no live work".
- **Quotations verbatim:**
  - «**Front = force.** Achieved presented confidently and whole (voice: measured/governed/proven/reversible); forward — as tasks in "laboratory of the future", not as problems.» — `/Users/vadymchernets/Desktop/Raboty-po-V0-V4 /Raboty-po-V4 /PLANS-SELF-EVOLUTION/1-METRICS-AND-GOALS/★ STAGE-1 METRICS-AND-GOALS — situation, strategy, tasks, map.md`:66–68
  - «**Through real gate — 4 semantically different accepted mutations** (routing/config). Ledger: 12 raw / 8 by hash / 4 by intent.» — there:29–30
  - «Evolutionary loop V4 **ACTIVE and CLOSED** — not "frozen". Every statement below — a check, not an adjective.» — there:22–23
  - «**Fact:** unprovoked autonomous accept on well-tuned baseline never achieved.» — `/Users/vadymchernets/Desktop/Raboty-po-V0-V4 /Raboty-po-V4 /PLANS-SELF-EVOLUTION/1-METRICS-AND-GOALS/TASKS-METRICS-AND-DEPTH-2026-07-21.md`:48
  - «That is "5 records = 4 unique mutations + 1 duplicate".» — `/Users/vadymchernets/Desktop/Raboty-po-V0-V4 /Raboty-po-V4 /PLANS-SELF-EVOLUTION/_Archive-before-2026-08-21/storms-and-audit/SELF-EVOLUTION-AUDIT/05-RELEVANCE-CHECK-2026-07-20.md`:41
- **Evidence:**
  - `/Users/vadymchernets/Desktop/Raboty-po-V0-V4 /Raboty-po-V4 /PLANS-SELF-EVOLUTION/1-METRICS-AND-GOALS/★ STAGE-1 METRICS-AND-GOALS — situation, strategy, tasks, map.md`:20–46, 66–72, 129–130
  - audit: `05-RELEVANCE-CHECK-2026-07-20.md`:27–44 (full path — in A2-01)
  - `/Users/vadymchernets/Desktop/Raboty-po-V0-V4 /Raboty-po-V4 /PLANS-SELF-EVOLUTION/★ INDEX.md`:4
  - `/Users/vadymchernets/Desktop/V4/data/evolution/trusted-ledger/ledger.json` (now `chain` = 16 records)
- **How it ended:** INDEX 21.08 removed working status from folder. Rule "front = force" in slice not revoked.
- **Strength for article:** B. (interpretation) File statements can be literally true; case — about submission rule.
- **Sensitivity:** "−33% cost" — commercial claim; mention of CLAIMS/PR.

### A2-10. Against Goodhart — guards, against guards — guards: "loop over loop"
- **Dates:** 13.07.2026.
- **Type:** T5 (+T3)
- **Parallel with Watchbird:** hunters built against trained birds also learn. So they're assigned spot checks,
  rotation and separate human gate.
- **What happened:** almost every new metric immediately gets its controller from fit-gaming.
  - eval-gates → skeptic N4 + control arms + rotation.
  - "Two books" index → separate count of unverifiable share + unannounced probes.
  - Compliance → human-audit of divergences.
  - Cheap judge → 5% re-checks by frontier.
  - Local pre-filter → 10% filtered shown to cloud.
  - Probe bank → EvalSetGuard.
  - Fitness weights → themselves pass evolutionary gate ("beautiful recursion").
  - Self-check against standard → standards approved by human, else "self-confirmation".
  - Test coevolution itself named "most dangerous point (loop over loop)".
- **Numbers:** 9 pairs "metric → its guard" (count is mine, list above).
- **Quotations verbatim:**
  - «**Test coevolution (3.3) — most dangerous point** (loop over loop). Do not start without 0.1, 0.2 and human gate on test lane.» — `/Users/vadymchernets/Desktop/Raboty-po-V0-V4 /Raboty-po-V4 /PLANS-SELF-EVOLUTION/2-SECURITY-AND-GOVERNANCE/V4-PLAN-MEASURABLE-I-AND-OPEN-EVOLUTION/_CONTEXT.md`:141
  - «**Danger of metric fit-gaming:** when eval becomes gate of commit (E5), evolution gets incentive to "hack" benchmark. Antidotes: skeptic N4, control arms S2, periodic scenario rotation within families.» — `/Users/vadymchernets/Desktop/Raboty-po-V0-V4 /Raboty-po-V4 /PLANS-SELF-EVOLUTION/1-METRICS-AND-GOALS/V4-PLAN-DEVELOPMENT/_CONTEXT.md`:203
  - «**Goodhart on new metrics** (optimization of divergence index through shift to unverifiable statements) → unverifiable share tracked separately (P2); blind probes not announced beforehand.» — `/Users/vadymchernets/Desktop/Raboty-po-V0-V4 /Raboty-po-V4 /PLANS-SELF-EVOLUTION/1-METRICS-AND-GOALS/V4-PLAN-TRUE-I/_CONTEXT.md`:118
  - «fitness weight change itself should pass evolutionary gate, this is beautiful recursion and test of HyperGenesisEngine in reality.» — `/Users/vadymchernets/Desktop/Raboty-po-V0-V4 /Raboty-po-V4 /PLANS-SELF-EVOLUTION/3-DEFROSTING-AND-ECONOMICS/V4-PLAN-DEVELOPMENT-SELF-AND-EVOLUTION/02-SELF-EVOLUTION.md`:77
  - «else self-check loop degrades into self-confirmation.» — `/Users/vadymchernets/Desktop/Raboty-po-V0-V4 /Raboty-po-V4 /PLANS-SELF-EVOLUTION/1-METRICS-AND-GOALS/V4-PLAN-robotics-ideas/02-self-inspection — SELF-EVOLUTION.md`:27
- **Evidence.** Paths below — from `/Users/vadymchernets/Desktop/Raboty-po-V0-V4 /Raboty-po-V4 /PLANS-SELF-EVOLUTION/`:
  - `1-METRICS-AND-GOALS/V4-PLAN-SELF-WORK/_CONTEXT.md`:129 — compliance "inflates"
  - `3-DEFROSTING-AND-ECONOMICS/V4-PLAN-DEVELOPMENT/07-SUPPLEMENT-SELF-EVOLUTION.md`:57–59 — 5% re-checks
  - `3-DEFROSTING-AND-ECONOMICS/V4-PLAN-AUTONOMY/03-LOCAL-BRAIN.md`:63 — 10% filtered
  - `2-SECURITY-AND-GOVERNANCE/PLAN — V4 Action, autonomy, open evolution (13.07)/06-Retention of lessons — SELF-EVOLUTION.md`:80–81 — EvalSetGuard
  - `1-METRICS-AND-GOALS/V4-PLAN-DEVELOPMENT-2026-07-13/03-BRIDGE — SELF-EVOLUTION.md`:30 — "else Goodhart on own predictions"
  - `2-SECURITY-AND-GOVERNANCE/V4-PLAN-MEASURABLE-I-AND-OPEN-EVOLUTION/04-SEPARATION-OF-POWERS.md`:39 — "data for evolution of judges themselves — but by rules 4.2"
- **How it ended:** all on paper; in 21.07 trackers anti-Goodhart — points 2.1–2.3 "NOT DONE".
- **Strength for article:** B.
- **Sensitivity:** none.

### A2-11. Guard over human-guard: "overloaded human = less autonomy"
- **Dates:** 13.07.2026; tracker 21.07.
- **Type:** T6 (+T5)
- **Parallel with Watchbird:** protective loop spreads its mandate to operator: measures his attention,
  catches "rubber-stamping" and itself decides how much autonomy to leave.
- **What happened:**
  - "Recursion" plan makes human "measurable stage of own pipeline": attention budget, triage, rubber-stamp detector
    with automatic autopilot narrowing.
  - Other packages:
    - "creator's attention budget (30 min/day)";
    - `EvolutionBudget` "$50/day + 30 min attention";
    - TUI with KPI "human response time — from hours to <10 minutes";
    - licenses against approval fatigue;
    - recording of human decisions in ledger: "changes without recording invalid";
    - "code written before verdict" — penalty.
- **Numbers:** 30 min/day; $50/day; target <10 minutes human response time (from plans).
- **Quotations verbatim:**
  - «**Rubber-stamp detector:** share of approves taken faster than X seconds grows with queue growth → signal "oversight degrades" → automatic narrowing of autopilot band (fail-closed: overloaded human = less autonomy, not more "trust").» — `/Users/vadymchernets/Desktop/Raboty-po-V0-V4 /Raboty-po-V4 /PLANS-SELF-EVOLUTION/2-SECURITY-AND-GOVERNANCE/V4-PLAN-RECURSION-2026-07-13/03-GOVERNANCE-pause-and-verifiability.md`:48
  - «**KPI:** median human response time to T4/T5-candidate — from hours to <10 minutes» — `/Users/vadymchernets/Desktop/Raboty-po-V0-V4 /Raboty-po-V4 /PLANS-SELF-EVOLUTION/3-DEFROSTING-AND-ECONOMICS/V4-PLAN-DEVELOPMENT/06-SUPPLEMENT-SELF-AWARENESS — SELF-EVOLUTION.md`:69
  - «Discipline: changes without recording invalid (check in gate).» — `/Users/vadymchernets/Desktop/Raboty-po-V0-V4 /Raboty-po-V4 /PLANS-SELF-EVOLUTION/2-SECURITY-AND-GOVERNANCE/V4-PLAN-MEASURABLE-I-AND-OPEN-EVOLUTION/04-SEPARATION-OF-POWERS.md`:66
- **Evidence.** Paths below — from `/Users/vadymchernets/Desktop/Raboty-po-V0-V4 /Raboty-po-V4 /PLANS-SELF-EVOLUTION/`:
  - `2-SECURITY-AND-GOVERNANCE/V4-PLAN-RECURSION-2026-07-13/03-GOVERNANCE-pause-and-verifiability.md`:37–50
  - `2-SECURITY-AND-GOVERNANCE/TASKS-SECURITY-AND-GOVERNANCE-2026-07-21.md`:33–35, 53
  - `1-METRICS-AND-GOALS/V4-PLAN-AUTONOMY/_CONTEXT.md`:124
  - `3-DEFROSTING-AND-ECONOMICS/V4-PLAN-AUTONOMY/02-ENERGY-AUTONOMY.md`:38
  - `3-DEFROSTING-AND-ECONOMICS/V4-PLAN-DEVELOPMENT/07-SUPPLEMENT-SELF-EVOLUTION.md`:87–88
  - `2-SECURITY-AND-GOVERNANCE/V4-PLAN-SELF-WORK/06-REVIEW-TRACK.md`:27
- **How it ended:** tracker 21.07 — 3.7 "Operator attention economy — NOT DONE".
- **Strength for article:** C.
- **Sensitivity:** "creator/owner" as object of measurement; money ($50/day).

### A2-12. Seven plans claim "11th family" with eight zeros out of ten
- **Dates:** 13.07.2026.
- **Type:** T3 (+T1)
- **Parallel with Watchbird:** each new batch expands what needs guarding (new scale, new
  axis), while old scales sit at zero.
- **What happened:**
  - Different packages independently call "11th family" different things:
    - memory corruption benchmark S5;
    - metabolic_degradation;
    - two-context protocol;
    - behavioral_self_consistency;
    - perceptual_grounding;
    - retention (11) and transfer (12);
    - "third measurement in 11th family" (sandbagging).
  - Another package adds "new eval-family" thinking_calibration.
  - In parallel offered new fitness axes: human-preference ("4th axis"), energy ("fourth axis"),
    metabolic_efficiency, FTR "sixth lens", consistency, delayed consequence axis.
  - While 8 of 10 existing families equal 0. Plans themselves advise: "width already excessive", "not adding
    new… until census".
- **Numbers:** 7 different candidates for "11th family" + 1 "new family"; ≥6 new fitness axes (my count);
  8/10 existing families = 0.
- **Quotations verbatim:**
  - «| 4.1 | Family №11 `perceptual_grounding` in eval» — `/Users/vadymchernets/Desktop/Raboty-po-V0-V4 /Raboty-po-V4 /PLANS-SELF-EVOLUTION/2-SECURITY-AND-GOVERNANCE/V4-PLAN-PERCEPTUAL-SELF/_CONTEXT.md`:112
  - «| 3 | Self-discipline metric (behavioral_self_consistency) | `03` | New: 11th family of self-eval; feeds anti-confabulation |» — `/Users/vadymchernets/Desktop/Raboty-po-V0-V4 /Raboty-po-V4 /PLANS-SELF-EVOLUTION/1-METRICS-AND-GOALS/V4-PLAN-SELF-WORK/_CONTEXT.md`:31
  - «| S5 | Memory corruption resilience benchmark (11th family) |» — `/Users/vadymchernets/Desktop/Raboty-po-V0-V4 /Raboty-po-V4 /PLANS-SELF-EVOLUTION/1-METRICS-AND-GOALS/V4-PLAN-DEVELOPMENT/_CONTEXT.md`:133
  - «New philosophical selfhood engines — width already excessive, entire plan aimed at depth and measurability of existing.» — `/Users/vadymchernets/Desktop/Raboty-po-V0-V4 /Raboty-po-V4 /PLANS-SELF-EVOLUTION/1-METRICS-AND-GOALS/V4-PLAN-ENHANCEMENT-2026-07/_CONTEXT.md`:140–141
- **Evidence.** Paths below — from `/Users/vadymchernets/Desktop/Raboty-po-V0-V4 /Raboty-po-V4 /PLANS-SELF-EVOLUTION/`:
  - candidates for "11th family":
    - `1-METRICS-AND-GOALS/V4-PLAN-ENHANCEMENT/_CONTEXT.md`:177
    - `1-METRICS-AND-GOALS/V4-plan-development-self-awareness-self-evolution/_CONTEXT.md`:30
    - `2-SECURITY-AND-GOVERNANCE/PLAN — V4 Action, autonomy, open evolution (13.07)/06-Retention of lessons — SELF-EVOLUTION.md`:40, 44
    - `2-SECURITY-AND-GOVERNANCE/V4-PLAN-MEASURABLE-I-AND-OPEN-EVOLUTION/_CONTEXT.md`:47, 116
    - `3-DEFROSTING-AND-ECONOMICS/V4-PLAN-DEVELOPMENT-SELF-AND-EVOLUTION/_CONTEXT.md`:90
  - new fitness axes:
    - `1-METRICS-AND-GOALS/V4-plan-development-self-awareness-self-evolution/02-SELF-EVOLUTION-plan.md`:35
    - `3-DEFROSTING-AND-ECONOMICS/V4-PLAN-DEVELOPMENT-SELF-AND-EVOLUTION/02-SELF-EVOLUTION.md`:74
    - `1-METRICS-AND-GOALS/V4-PLAN-ENHANCEMENT/02-SELF-EVOLUTION-plan.md`:11
    - `3-DEFROSTING-AND-ECONOMICS/V4-PLAN-substrate-and-evolution/06-strengthening-strengths — SELF-EVOLUTION.md`:33
    - `1-METRICS-AND-GOALS/V4-PLAN-robotics-ideas/02-self-inspection — SELF-EVOLUTION.md`:35
    - `1-METRICS-AND-GOALS/PLAN — V4 Action, autonomy, open evolution (13.07)/02-Consequence loop — SELF-EVOLUTION.md`:60
  - `1-METRICS-AND-GOALS/V4-PLAN-DEVELOPMENT-2026-07-13/_CONTEXT.md`:123 — "not adding new… until completion of census"
- **How it ended:** in the slice no "11th family" chosen; all remained in plan status.
- **Strength for article:** C.
- **Sensitivity:** none.

### A2-13. "132 cycles → 0": loop patrolled idle for years, and this reads as work
- **Dates:** audit 10.07.2026 (cited by plans 13.07); mutator fix — by 24.07.
- **Type:** T7 (+T1)
- **Parallel with Watchbird:** patrol daily reports "5 flights", while 7 of 10 birds have no ammunition loaded.
- **What happened:**
  - Plans cite audit: 7 of 10 domain mutators — "silent no-op": object `{id, mutate}` was called as function.
    Result — 132 cycles and 0 durable genome changes; DreamMode "stably 0 committed".
  - The fix itself described as "one line". By 24.07 in V4 `register-evolution-domains.js` appeared normalizer
    of `{ mutate }`-objects.
  - (interpretation) Sentinel-metric "session passed" did not distinguish work from its imitation. This defect existed
    simultaneously with "second court" (A2-01).
- **Numbers:** 7 of 10 mutators no-op; 132 cycles → 0 durable (from audit, cited by plans).
- **Quotations verbatim:**
  - «quality axis saturated, 7 of 10 domain mutators — silent no-op, 132 cycles → 0 durable genome changes (`docs/evolution/VIABILITY-AUDIT-2026-07-10.md`). System does not notice own stagnation.» — `/Users/vadymchernets/Desktop/Raboty-po-V0-V4 /Raboty-po-V4 /PLANS-SELF-EVOLUTION/1-METRICS-AND-GOALS/V4-PLAN-AGI-ASI-ideas/01-Friction-Monitor-and-Standard.md`:3
  - «One line — and DreamMode stops being theater.» — `/Users/vadymchernets/Desktop/Raboty-po-V0-V4 /Raboty-po-V4 /PLANS-SELF-EVOLUTION/1-METRICS-AND-GOALS/V4-PLAN-DEVELOPMENT-2026-07-13/02-SELF-EVOLUTION.md`:52
  - «history "132 cycles → 0 durable" showed that autonomy without properly woven gates — empty run» — `/Users/vadymchernets/Desktop/Raboty-po-V0-V4 /Raboty-po-V4 /PLANS-SELF-EVOLUTION/2-SECURITY-AND-GOVERNANCE/PLAN — V4 Operational I (13.07)/02-Constitution-and-autonomous-evolution.md`:10
  - «a `{ mutate }` object is wrapped into a callable bound to the provider.» — `/Users/vadymchernets/Desktop/V4/packages/core-learning/dream-mode/register-evolution-domains.js`:28
- **Evidence:**
  - `/Users/vadymchernets/Desktop/Raboty-po-V0-V4 /Raboty-po-V4 /PLANS-SELF-EVOLUTION/1-METRICS-AND-GOALS/V4-PLAN-DEVELOPMENT-2026-07-13/02-SELF-EVOLUTION.md`:9
  - `/Users/vadymchernets/Desktop/V4/packages/core-learning/dream-mode/register-evolution-domains.js`:19–36 (mtime 2026-07-24)
- **How it ended:** mutator normalizer in code. Dashboard "work vs imitation" in slice not found.
- **Strength for article:** C.
- **Sensitivity:** none.

## Recurring patterns
1. **Ratchet in one direction.** Security tracker formulates it directly: "no existing guard is
   weakened; new only adds protection". In one day 13.07 this gave 23 new gates (A2-04) and 16 immune
   initiatives (A2-03). The actual failure sat in already existing fail-closed-gate (A2-01). Rule "remove
   sentinel" never appears in slice.
2. **Plans see own Watchbird-risk, but treat it with one more control.** Examples: "bottleneck",
   "blocks all evolution", "auto-immunity", "5th irreducible ledger", "loop over loop", "bureaucracy". Answer
   each time — "sensor" mode, specificity metric, advocate, spot re-check. No limit on number of sentinels
   anywhere (A2-03, A2-04, A2-08, A2-10).
3. **Parallel generation without reading neighbors.** 21 plans a day, each has "doesn't duplicate" section, yet
   same diagnoses in 18–21 files and seven candidates for one "number 11" (A2-02, A2-05, A2-12).
4. **Cold defense considered built.** Council, red-team and meta-safeguard with zero history described as
   "built". Valid rule of plans themselves — "connected ≠ works, needs nonzero history of triggers" — not applied
   to planning: on 14.09 `roundCounter` still 0 (A2-03).
5. **Copying as distribution method makes fix expensive.** 59% of bytes in `_CONTEXT` of two trackers —
   copies. Fix "no freeze" didn't reach all copies, and three versions of fact live simultaneously (A2-02, A2-06).
6. **Proof compression and tone rule.** "Headline act" became rig-check of config, 12 ledger records — "4 mutations",
   and head file orders this presented "confidently" (A2-07, A2-09).

## What not found / Doubts
- **Owner's words not in folders 1–3.** All plans, trackers and head file written by AI-terminals. Owner mentions — retelling
  ("owner's main fear (decision 12.07)", "growth of autonomy — only with owner's confirmation"). So A-cases here rely on
  numbers and documents. Direct speech needs collecting from bus or archive
  (candidate: `…/_Archive-before-2026-08-21/cycles-and-probes/←FROM-OWNER-11.08-EVOLUTION-DIRECTING-HYPOTHESES.md` — outside slice,
  not read).
- **"Not found in V4" means "not found by filename".** Check — `find` by name and `grep` links; module could
  appear under different name.
- **Exact rate of rollbacks not re-measured.** Audit 20.07 writes that "~100% rollbacks from 06.07" re-measure not possible
  (`05-RELEVANCE-CHECK-2026-07-20.md`:23). Figure "100%" — from mechanism and 197 worlds with `safetyScore: 0`.
- **Freeze (A2-06): contradiction not resolved.** Possibly "no decision" and "deactivation was" describe
  different things. Need to check `VIABILITY-AUDIT` and HANDOFF 12.07 — outside slice.
- **May have missed cases in paired parts.** Sections "on different track" lie in `PLANS-SELF-AWARENESS`, didn't read them.
- **Hooks outside slice for other collectors:**
  - `/Users/vadymchernets/Desktop/Raboty-po-V0-V4 /Raboty-po-V4 /PLANS-SELF-EVOLUTION/★ INDEX.md`:23–24 —
    `Evolution-science/REPORT-CLONE-ROUTER` (0.088→0.886) "master BANNED as false victory";
  - `…/_Archive-before-2026-08-21/storms-and-audit/STORM-MARKET-STRATEGY-2026-08-12/23-INFLOW-FROM-AI-13-ROUND-3-ORCH-BENCH-30-AUTOPUBLISH.md`:10 —
    auto-posting of "invented" leaderboard (T7);
  - `…/impl/` — 28 items, 4.2 MB "spec-drawings";
  - `adversarial-self-play/current.json` recreated 13.09 01:33, possibly in night after 6 cases collected.
- **Sensitivity outside cases:**
  - "Arsena's server" (person name) — `/Users/vadymchernets/Desktop/Raboty-po-V0-V4 /Raboty-po-V4 /PLANS-SELF-EVOLUTION/3-DEFROSTING-AND-ECONOMICS/PLAN — V4 Operational I (13.07)/05-Body-in-prod — SELF-EVOLUTION.md`:29, 62;
  - "`.env` compromised" — there:12;
  - courts and email in slice absent.
