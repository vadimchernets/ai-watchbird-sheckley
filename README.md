# AI-Watchbird-Sheckley

> This repository is the open copy of the AI-Watchbird-Sheckley 1.1.0 archive (module, case catalog, case analyses and the 144-run randomized test) that was deposited on Zenodo under 10.5281/zenodo.22774269 until December 2026. It is the data and code cited by *AI-Watchbird (Sheckley)* ([SSRN 7473658](https://ssrn.com/abstract=7473658), full text: [github.com/vadimchernets/papers/tree/main/ai-watchbird](https://github.com/vadimchernets/papers/tree/main/ai-watchbird)) and *Guards That Add Guards* ([SSRN 7496678](https://ssrn.com/abstract=7496678)). Licence as on Zenodo: CC BY 4.0. The 144 run logs are in `randomized-test/runs.tar.gz`.

**A read-only auditor for the event logs of AI agent systems. It measures; it never gates.**

```
pip install ./module
ai-watchbird-sheckley audit your-run.jsonl
```

It reads a finished run's event log and reports nine signals: a stage opened before the goal it
serves, a guard giving one verdict on every decision it sees, controls added without a recorded
authority, rounds running past their budget, a win recorded with no negative control, artifacts
built with no caller, work destroyed at a ceiling, a fix round opened with no confirmed blocker, and
a stop whose only witness is the thing it stopped.

**What it does not do.** It has no authority to block, edit, retry or open anything. It never calls
the network. It says a pattern is present in a log; it does not say the pattern caused a loss, and
it does not say the work was wasted. It sees only what was logged, so a guard that writes nothing is
invisible to it. Python 3, standard library only.

**An honest result about this tool.** It was ported into a live pipeline and read three real runs.
It reported nothing on all three. A person reading the same runs found five oversight failures, and
the module was removed by a criterion written down before it ran. That is reported in both papers,
and it is the reason to treat the signals as a starting point rather than a verdict.

## What is in here

| folder | what |
|---|---|
| `module/` | the auditor: source, specification, conformance checklist, 67 tests, 18 mutations |
| `randomized-test/` | the 144-run randomized test that prices the remedies, with its preregistration, seeds, harness and full run log |
| `case-analyses/` | the case analyses the field evidence was extracted from |
| `catalog/` | the case catalog of Appendix A as a codes-only CSV, with its codebook |

## The papers

- **Short, start here.** *Guards That Add Guards: Automated Oversight in Multi-Agent AI.* A field record, public incidents, and the 144-run test.
- **Full study.** *AI-Watchbird (Sheckley): When Automated Oversight Widens Its Own Mandate and Harms What It Guards*, https://ssrn.com/abstract=7473658
- **Archive with the data.** https://github.com/vadimchernets/ai-watchbird-sheckley

The term names an automated oversight component that fails in one or more of three ways: it widens
its own notion of harm or its own scope past the declared mission; it obstructs or destroys the work
it exists to protect, or lets counterfeit results through while appearing to guard; or its failures
are answered inside the same loop by more oversight of the same kind rather than by a budget, a
repair or a retirement. The three are named together because they share a cause and compound.

This package holds the two things behind that argument that can be released: the reference
implementation that measures the theory's indicators in an event log, and the case analyses from which
the field evidence was extracted.

## Contents

| path | what it holds |
|---|---|
| `module/` | Reference implementation `ai-watchbird-sheckley`, version 1.1.0: the three budget rules, the nine log signals, the replay logs, unit tests and the mutation script. Python 3 standard library only, no network. |
| `case-analyses/` | The case catalog and the thirteen per-source analyses behind the paper's field evidence. English. |
| `LICENSE` | Creative Commons Attribution 4.0 International (CC BY 4.0). |
| `SHA256SUMS.txt` | SHA-256 of every file in this package. |

## How this maps to the paper

| paper | here |
|---|---|
| §10 The module; Appendix B Running the module | `module/` |
| §10.2 Design, Table 11 Signals | `module/ai_watchbird_sheckley.py`, `module/SPEC.md` (spec version 1.0) |
| §10.3 Falsifiers, Table 12 | `module/test_ai_watchbird_sheckley.py`, `module/mutate.py` |
| §10.4 Replays, Table 13 | `module/replays/` — regenerate with `ai-watchbird-sheckley replay replays/` |
| Appendix G Questions for a deployer | `module/CONFORMANCE.md` |
| §4.2 Sources, §4.3 Extraction and verification; §5 Field evidence; Table 3 the ratchet in three corpora; Appendix A Tables A1 and A2 | `case-analyses/` |

### The case analyses

`case-analyses/00-case-register.md` is the consolidated catalog: the 172 entries that Appendix A
summarises, each tied to a dated source file by path and line. The other thirteen files are the
per-source analyses it was consolidated from, one group per corpus of §4.2.

| file | corpus (§4.2) | entry prefix used in the catalog |
|---|---|---|
| `A1`–`A5-self-improvement-*.md` | the self-improvement track's tracker, July–August 2026 | `A1-01` … `A5-nn` |
| `B1`–`B3-bus-*.md` | the coordination record, mid-August to mid-September 2026 | `B1-01` … `B3-nn` |
| `L1`, `L2-long-run-14-09-*.md` | the long-horizon run of 13–14 September 2026 | `C1-01` … `C2-nn` |
| `D1`–`D3-comparison-*.md` | the two independent case collections compared against the catalog (§4.3, Table A2) | `IX-`, `H-01` … `H-08` |

**Note on identifiers.** The catalog refers to the long-horizon-run analyses as `C1` and `C2`, but the
files carrying them are named `L1` and `L2`, and their own first-line headings read `B1` and `B2` — which
are also the names of two different files, the coordination-record analyses. Read the prefix by the
catalog's key, not by the heading: `C1`/`C2` entries are in `L1`/`L2`. The `D1`–`D3` files are likewise
headed `G1`–`G3` internally. These identifiers were carried across from the Russian originals unchanged
rather than renumbered.

## Running the module

All commands run from `module/`.

```
pip install .                                                       # installs the ai-watchbird-sheckley command

ai-watchbird-sheckley audit replays/night-stage-1b-a.jsonl          # human-readable report on one log
ai-watchbird-sheckley audit replays/night-stage-1b-a.jsonl --json   # machine-readable report
ai-watchbird-sheckley replay replays/                               # the table over every replay log
```

Without installing, the same commands run as `python3 ai_watchbird_sheckley.py ...`.

Tests — 67 unit and falsifier tests, which pass under either runner:

```
python3 -m pytest -q        # 67 passed
python3 -m unittest -v      # Ran 67 tests — OK
python3 mutate.py           # 18 targeted mutations plus 1 control; the last line counts
                            # mutations that misbehaved, and must be 0
```

The module only reports. It never blocks, edits a file, or opens a phase.

## Limits

The selection runs in one direction: entries were extracted because they recorded an oversight failure,
and the loops, stages and deployments in which guards stayed within their mandate were never counted, so
no rate of any kind follows from these records — they support the existence and the shape of the pattern,
not its frequency. The field record comes from one operator's systems, run largely through autonomous AI
sessions between July and mid-September 2026, so it carries that operator's tooling, habits and
conventions throughout. The analyses in `case-analyses/` are a machine translation of Russian originals,
checked against those originals, with identifiers, paths, dates and quoted strings carried across
unchanged — which is why Cyrillic still appears in folder names, document titles and quoted search
strings, and why the entry prefixes are the originals' rather than a tidier scheme. The underlying
coordination records are available from the author on request.

## Citation and licence

Cite the module through `module/CITATION.cff`. Everything in this package is licensed CC BY 4.0; see
`LICENSE`.
