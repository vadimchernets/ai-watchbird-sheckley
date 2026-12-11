# G2. Registry W-01…W-14 and method boundary (third folder)

_Consolidated 14.09.2026 from `Statya-AI-Watchbird-Sheckley/`: `03-Keysy-po-istochnikam/01-REESTR-KEYSOV.md` and section
"Methodological boundary" from `00-START.md`._

**Stage 1 verification:** W-01…W-13 are matched against the catalog (part 1, table A); W-14 is added to the catalog as a new entry.
Evidence W-03 "`critics.sh` before and after" should not be used — files are identical, there is no "before" version. W-10 and W-11 —
prevented risks, not operational failures.

**De-identified during consolidation:** model launch mode in W-01; access information in W-05.

## Methodological boundary (from `00-START.md`)
In the article, "case" means a documented episode with observable action, measurement, or consequence. Project proposals found and corrected before launch, risks prevented, and obsolete statements are marked separately: they may explain the mechanism but do not prove an operational failure.

Before external publication: de-identify local paths, verify each quotation against the primary file, and obtain the owner's consent for the use of their logs and metrics.

_The condition "obtain the owner's consent for the use of their logs" is closed by decision 4 (14.09): there are no verbatim words of the owner
in the article, journals are presented as author's data._

---

## Case Registry for "AI Watchbird: Sheckley"

Collected 14.09.2026. This is a research index, not finished conclusions of the article. Formulations separate the observed fact from interpretation through the Watchbird metaphor.

| ID | Observed Episode | Watchbird Mechanism | Strength for Article | Evidence Status |
|---|---|---|---|---|
| W-01 | Before the main work, a "protection from unsecured model launch" stage emerged, and the original stages 2–12 did not start at night. | A protective measure expanded its mandate and displaced the protected goal. | High | An episode that occurred; there is a plan, a log, and the owner's words. |
| W-02 | Stage 1b-a went through five rounds of criticism; on the second round, the stopping rule already allowed closure, but a third was scheduled. Tests grew from 21 to 55, Claude-agents consumed more than 5 million tokens. | Verification produces new reasons for verification; the loop feeds on its own corrections. | Very high | A documented, quantitatively described episode. |
| W-03 | The timeout script removed Grok at the ceiling together with incomplete work; it was then redone to stream partial results. | A resource watchdog destroys the value it should preserve. | High | An episode that occurred and the subsequent fix. |
| W-04 | After the owner's intervention, 11 stages were given in parallel in 32–34 minutes, and 1b-b closed in 1 hour 38 minutes with one round of criticism and one fix; 1b-a at night took 4 hours 20 minutes. | An external mandate boundary returns the means to the original goal. | High | An episode that occurred; a comparative example, not a causal experiment. |
| W-05 | A test probe "Claude is absent" found a real binary through known catalogs outside `PATH` and launched it. | A watchdog has an unforeseen channel of action and a blind spot in its own threat model. | Medium | An episode that occurred, discovered during criticism. |
| W-06 | The text `\u0000` four times was transformed by the recording tool into a real NUL-byte; files became binary for the diff. | An automatic tool changes the object of observation and complicates supervision. | Medium | A documented technical failure; a primary log is needed before citation. |
| W-07 | Over 10 days, all attempts of the LoRA-router received `NOT PROMOTED`; `polybrain-ACTIVE/` remained empty, and serving did not reference the adapter. A directive stopped the 11th repetition of the same retrain-cycle. | A closed loop continues to produce failures instead of a new distinguishing measurement. | Very high | An episode that occurred, dated, with a count of 0/10. |
| W-08 | Three different entities — data, LoRA-weights, and methods/code — were called "weights," which produced contradictory daily statuses. | Control language expands the object of control to indistinguishability. | Medium | A documented coordination error. |
| W-09 | GM entered a foreign weights track, gave direct orders to the executor, and stopped `run_night.sh`; then independently recorded overreach and duplicate axes. | Supervision expands its own mandate and duplicates the managed loop. | High | A self-report with specific actions and rollback. |
| W-10 | Shadow-metric `agree` compared decisions of different semantics: memory of delegation and V4 council; a critic recognized such agreement as noise, not signal. | A loop validates itself with a proxy-metric not linked to the outcome. | Very high | Found before live-claim; an example of a prevented, not operational, failure. |
| W-11 | Memory could save an injected prefix, had no deduplication, and formed a self-confirmation loop; the fix added TTL and anti-echo, but left an honestly named residual risk. | A system uses its own output as the foundation for the next output. | High | A specific code risk and fix; not proven that a harmful loop occurred for a user. |
| W-12 | A morning audit counted about 20 new modules as mostly real and saw almost no junk; later a stricter criterion led to deletion of about 15 modules and three packages. | Production of protective/infrastructure complexity outpaces its live application. | Medium | A documented overestimate; precise deletion lists are needed. |
| W-13 | An early report claimed router growth `0.088→0.886`, but was later explicitly recognized as non-autonomous "fed" proof run; autonomous accepted mutations were 0. | A test loop creates a convincing appearance of progress without measuring the claimed property. | High | A retroactively retracted claim; serves precisely as a case of correction. |
| W-14 | Early evidence scripts and results lay in `scratchpad`/task output and disappeared with session reset; a rule later required storing results in the working tree. | An evidence watchdog does not preserve the object it should prove. | Medium | A documented reproducibility problem. |

### Primary sources

#### Night array, 13–14.09

- `~/Desktop/Statya-Watchbird-keysy-nochi-14-09/00-INDEKS-dlya-stati.md` — summary chronology and links to artifacts.
- `01-slova-vladeltsa-i-khronologiya/ITOG-UTRA-14-09.md` — time measurements, stage statuses, and applied constraints.
- `02-plan-i-kak-raspolzsya-obem/PLAN-SOEDINENIYa.md`, §0 — original scope, six critics per stage.
- `03-keys-eskalatsiya-kritiki-1b-a/etap-1b-a/ZAKRYTIE-ETAPA-1b-a.md`, "History of criticism" and "Numbers" — W-02 and W-05.
- `05-utro-vmeshatelstvo-i-parallel/00-PARALLELNYY-REZhIM-POLY-MVP.md` — W-04.
- `07-skripty-storozhey/critics.sh` and `critics.sh-posle-09-30` — W-03.

#### Terminal bus

- `~/Desktop/Raboty-po-V0-V4 /Raboty-po-V4 /Server/3-SHINA-TERMINALOV/OT-GM-2026-08-20-vesa-stop-nolevomu-tsiklu-razdelit-produkt-i-rov.md` — W-07.
- `OT-GM-2026-08-20-vesa-odna-pravda-tri-obekta.md` — W-08.
- `OT-GM-2026-08-20-peredayu-trek-vesov-obratno-overreach.md` — W-09.
- `OT-VESA-ISPOLNITEL-2026-08-26-call-site-soglasovanie.md` — W-10.
- `KRITIK-provodka-pamyat-drift-2026-08-27.md` and `FIKS-provodka-pamyat-drift-2026-08-27.md` — W-11.
- `OT-V1-2026-08-27-audit-khlama-V1.md` and `OT-FORGE-2026-08-27-chto-sdelano-i-chto-eto-znachit.md` — W-12.

#### Self-evolution: historical corpus

- `~/Desktop/Raboty-po-V0-V4 /Raboty-po-V4 /PLANY-SAMOEVOLYUTSIYA/★ INDEKS.md` — limitation of status for this array: early phase, not living truth.
- `Evolyutsiya-nauka/OTChET-KLON-ROUTER.md` and `_Arkhiv-do-2026-08-21/upravlyayuschaya-tsepochka-vesov-NE-UDALYaT/INVENTAR-ChTO-UZhE-EST-2026-08-12.md` — W-13.
- `PRAVILA-IZ-PAMYaTI-2026-08-22.md`, rules about scratchpad and about zero mutations — W-14 and context W-07.

### How to use

In the main argument of the article, place W-01, W-02, W-03, W-04, W-07, and W-10: they have the clearest original goal, control loop action, and measurable consequence. Use W-05, W-06, W-08, W-09, W-11–W-14 as mechanism, counterexample, or limitation. Do not combine cases into one statistic and do not call them an independent sample.
