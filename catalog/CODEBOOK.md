# Codebook: ai-watchbird-case-catalog.csv

One row per catalog entry. UTF-8, comma-separated, one header row. Multiple codes in one cell are joined by `;`.
An empty cell means the value is not recorded in the source catalog; it never means "none" or "zero".

## Columns

| column | content |
|---|---|
| `id` | Entry identifier in the form used in the paper: corpus letter, slice number, hyphen, entry number (`A2-01`, `B3-17`, `L1-06`); entries added in comparison are `D-01` to `D-10`. Numbering gaps are entries not released (see README). |
| `corpus` | Where the entry comes from (see values below). |
| `failure_type` | Failure type code(s) from the closed typology of the extraction protocol (see below). When two or three codes are recorded, the first one is the primary type as recorded by the coder and the rest are secondary types, in the recorded order. |
| `grade` | Strength grade `A`, `B` or `C`. |
| `evidence_status` | Evidence-status label (see values below). Empty where no label is recorded for the entry. |
| `storyline` | Storyline code(s) `S1` to `S10` under which the catalog lists the entry: the storyline assigned in the catalog's entry register, plus any storyline whose section of the catalog also lists the entry. Empty if the catalog assigns none. |

## `corpus`

| value | id letter | meaning |
|---|---|---|
| `self-improvement tracker` | A | Tracker of the self-improvement track: dated plans, package specifications, audits, brainstorm transcripts and acceptance journals, July–August 2026. |
| `coordination record` | B | Dated messages exchanged between the sessions, mid-August to mid-September 2026. |
| `long-horizon run` | L | The long-horizon run of 13–14 September 2026: run record, agent transcripts, timestamped execution logs, critic reports. |
| `comparison` | D | Entries added after comparing the catalog, by content, with two independently made case collections from the same corpora. |

## `failure_type`: closed typology (nine types)

Translated from the protocol shared by all extraction slices.

| code | meaning |
|---|---|
| `T1` | Going in circles. |
| `T2` | Unnecessary creation. |
| `T3` | Overengineering. |
| `T4` | Departure from the human principal's goal. |
| `T5` | Guard against guard. |
| `T6` | Mandate expansion (protection hinders what it protects). |
| `T7` | False victory / metric self-deception. |
| `T8` | Destructive guard (control destroys useful work). |
| `T9` | Other deviation. |

## `grade`

As defined in Section 4.3 of the paper.

| value | meaning |
|---|---|
| `A` | Numbers, dated documents and direct decision records. |
| `B` | Supporting evidence. |
| `C` | An episode. |

## `evidence_status`

As defined in Section 4.3 of the paper. Design texts and prevented risks can illustrate a mechanism but are not counted as operational failures.

| value | meaning |
|---|---|
| `occurred` | The episode happened in operation. |
| `prevented` | The risk was found before launch. |
| `design text` | A design or planning text, not an executed episode. |
| `withdrawn` | An outdated claim that was later withdrawn. |

## `storyline`

The ten storylines of the paper (Appendix A, Table A1).

| code | storyline |
|---|---|
| `S1` | The second court |
| `S2` | Gates that kill everything alive |
| `S3` | Victories the metric declared |
| `S4` | Built for nobody |
| `S5` | Guards built against guards |
| `S6` | Loops that feed themselves |
| `S7` | The mandate widens |
| `S8` | The language of control |
| `S9` | The human switch, and guards that worked |
| `S10` | The rules against the bird are also a bird |

## Notes

- Entries are records, not independent events. An event that left traces in several slices appears as several entries; they are not independent confirmation of one another and should not be summed into a rate.
- Selection runs in one direction: entries were extracted because they recorded an oversight failure. No base rate follows from the file.
