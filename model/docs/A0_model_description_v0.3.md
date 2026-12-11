# A0 model v0.3 — local sand-supply scale (EXPLORATORY)

Date: 2026-12-10 · Branch A0 · Builds on v0.2 (`A0_model_description_v0.2.md`); v0.1 is public at DOI 10.5281/zenodo.25057041. Earlier files are unchanged.
**Every run is labelled "exploratory".** It is not calibrated: there are no measured volumes, no directional wave climate and no drift rates per cell.

## 1. What changed from v0.2
- **Volumes are set by the real local supply** (integrator scale update, from A4 round 3), not by Bacton or Sand Engine analogues:
  - **Grande-Entrée channel (Mines Seleine), level A (BAPE PR5.1.1):** ~200,000 m³ per campaign. In 2014, only 108,875 m³ of sand was reusable, after 78,000 m³ of fines were capped.
  - **DFO fishing harbours, all combined, level C** (media table, partially cross-checked): ~25,500–45,000 m³/yr over 2020-21 to 2022-23.
- **Stockpile years** are a new variable. Harbour sand is collected for N years and placed all at once.
- **Every large placement is compared with its annual counterpart at equal total volume**, using paired runs with the same parameters (`code/compare_v0_3.py`).
- Physics, validity rule (net local diffusivity ≥ 0), sea-level scenarios and sensitivity ranges are as in v0.2. The high-angle share is {0, 0.25}. s = 0.5 was unresolved in v0.2 and is not rerun.

## 2. Scenario families (30 years, 2026–2056)
| Family | Large option | Annual counterpart (same total) | Size of one large placement |
|---|---|---|---|
| GE-2014-reusable | one placement at year 0: just updrift (GE-up) or in the reach (GE-in) | 108,875 m³ ÷ 30 per year | 108,875 m³ (in the 100k–250k range) |
| GE-campaign | same | 200,000 m³ ÷ 30 per year | 200,000 m³ (in range) |
| Harbour, q = 25,500 m³/yr | stockpile N = 3, 5 or 10 years; place N·q at years N, 2N, …, 30; updrift (SP-up) or in the reach (SP-in) | q every year in the reach (SP-ann); total 765,000 m³ | 76,500 (out of range), 127,500 (in), 255,000 m³ (just above) |
| Harbour, q = 45,000 m³/yr | same | total 1,350,000 m³ | 135,000 (in), 225,000 (in), 450,000 m³ (out) |

Assumptions (labelled):
- **All harbour sand goes to this one 1 km reach.** This is an upper bound for the reach.
- The last stockpile batch is placed at year 30, so it counts in the year-30 storage but has had no time to protect anything. That is the real cost of stockpiling, and it is kept on purpose.

**Legal time cost (recorded, not modelled):**
- Urgent Route 199 works are exempt (decree 1661-2023).
- Annual recharges run under authorization 3216-02-086.
- A planned large deposit would likely need the full authorization procedure. Its duration is not known. In model terms it acts like extra stockpile years before the first placement, and §4.2 shows that every year of waiting lowers protection.

## 3. Runs
- 2,016 runs: 1,062 valid and 954 INVALID. The budget closes to ≤ 2.6 × 10⁻¹⁴ relative.
- **Why so many runs are invalid:** 30 years of harbour sand is 765,000–1,350,000 m³ on one 1 km reach. That builds a steep shoreline bulge, where the one-line equation becomes anti-diffusive. The same happens for placements of 225,000 m³ and more when the high-angle share is 0.25.
- **The paired comparison keeps only parameter sets where both runs are valid.** These are mostly the higher drift rates (Qmax ≥ 30k m³/yr for harbour stockpiles, ≥ 100k for q = 45,000). The harbour results therefore hold only for a fairly active drift.

## 4. Results (`results/A0_v0.3_paired_comparison.csv`; differences are large option minus annual)

### 4.1 One Grande-Entrée campaign vs the same volume spread over 30 years
| Option | Valid pairs | Time-mean protection in reach, difference (m) | Pairs where large is better | Extra years at or seaward of the 2026 line | Retained at year 30, difference |
|---|---|---|---|---|---|
| GE-in, 108,875 m³ | 96 / 96 | −0.6 to +2.2 | 81 % | 0 to +11 (better in 30 % of pairs) | −0.18 to −0.04 |
| GE-in, 200,000 m³ | 72 / 96 | −0.9 to +3.9 | 75 % | 0 to +18 (better in 40 %) | −0.18 to −0.04 |
| GE-up, 108,875 m³ | 96 / 96 | −3.7 to −0.6 | 0 % | 0 | −0.92 to −0.15 |
| GE-up, 200,000 m³ | 72 / 96 | −6.8 to −1.1 | 0 % | 0 to +4 (1 pair) | −0.93 to −0.15 |

- **A whole Grande-Entrée campaign placed at once in the reach protects better on average than the same sand spread over 30 years**, in 75–81 % of valid pairs. It holds the 2026 line for up to 11–18 more years. It does keep less sand in the reach by 2056.
- **Placed just updrift, it is worse in every valid pair.** This is the v0.1 and v0.2 result again, now at the real supply scale.

### 4.2 Stockpiled harbour sand vs placing it every year
| Option | Valid pairs (of 96) | Time-mean protection, difference (m) | Years at or seaward of 2026, difference |
|---|---|---|---|
| SP-in, N = 3 / 5 / 10, q = 25,500 | 60 / 48 / 18 | −12.8 to −3.6 / −14.1 to −4.4 / −10.1 to −6.6 | −30 to 0 |
| SP-in, N = 3 / 5, q = 45,000 | 30 / 12 | −15.5 to −6.5 / −12.9 to −8.0 | −30 to 0 |
| SP-up, all N and q | 12–60 | −43.7 to −12.0 | −30 to 0 |

- **Stockpiling harbour sand is worse than placing it every year in every valid pair, for every N, every supply rate and both locations.** Sand that sits in a stockpile protects nothing while it waits. The penalty grows with N in absolute terms. Updrift stockpile placements are the worst.
- Retained at year 30 is slightly higher for SP-in (+0.02 to +0.17), but only because the last batch is dropped at year 30. That metric is biased at this one date, and the time-mean metric is the one to use.
- **Annual harbour sand can hold the 2026 line for the full 30 years in 42 of 102 valid annual runs**, mostly with the low Bruun factor (25). This depends on the upper-bound assumption that all harbour sand goes to this one reach.

### 4.3 Erosion beyond the target reach
The placement causes 0 m (rounding level) of erosion beyond the reach in every valid run, as in v0.2. End-of-deposit hotspots fall in the invalid (anti-diffusive) region and cannot be assessed.

## 5. What v0.3 says, and its limits
1. **The decision that matters most is location, not size: place in the reach, not updrift.** This holds at every scale tested.
2. **If a Grande-Entrée campaign is available, placing it at once in the reach is defensible** on time-mean protection, though not in every parameter set. If it is not available, **the annual harbour sand should go on the beach every year rather than being stockpiled.**
3. **Any delay before a large placement costs protection.** That includes the full authorization procedure.
4. **Limits:**
   - The harbour supply is level C.
   - The "all harbour sand to one reach" assumption is an upper bound.
   - Valid pairs lean towards higher drift rates.
   - The high-angle share of 0.5 and end hotspots are not resolved.
   - Dunes, fences and Route 199 sand removal are not modelled (no data).
   - Nothing is calibrated.

## 6. Inputs that could not be used (adds to v0.2 §4)
| Input | Reason |
|---|---|
| Grande-Entrée 78,000 m³ capped fines (2014) | Not beach-compatible. Used only to justify taking 108,875 m³ as the reusable share. |
| Harbour-by-harbour volumes and distances to the reach | Not provided. The haul cost, and how supply is shared between reaches, cannot be modelled. |
| Duration of the full authorization procedure | Not provided. Recorded as a time cost (§2), not a model input. |
| All items in v0.2 §4 | Still missing: Route 199 sand removal, surveys, directional waves, drift rates, bulk density, and the others listed there. |

## 7. Files
- `code/experiment_v0_3.py` — runs; `code/compare_v0_3.py` — paired comparison.
- `tests/test_experiment_v0_3.py` — 4 tests: full total placed (a regression test for the year-30 bug, §8), equal totals, scale-range flag, labels and budget closure. All 21 project tests pass.
- `results/A0_v0.3_runs.csv` (2,016 rows), `results/A0_v0.3_summary.csv`, `results/A0_v0.3_paired_comparison.csv`.

## 8. Correction made during this run
In the first v0.3 run, the year-30 stockpile placement was scheduled one step past the horizon and never applied. Stockpile scenarios placed only 67–90 % of their total, which broke the equal-volume rule. This was fixed by clamping the placement to the last step. A regression test was added, and all results above come from the corrected run. Before the fix, the stockpile retention difference was negative; after it, it is positive. The time-mean and years-at-2026 conclusions did not change.
