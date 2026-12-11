# A0 — Equal-volume experiment: results (EXPLORATORY)

Date: 2026-12-10 · Branch A0 · Status: **exploratory, not calibrated**. Every number below is a model output under labelled assumptions. None of them is a measurement.

## 1. Question
Compare, at equal total volume (110,000 m³) and under the same waves, ice and sea level, over 30 years:
- **S1**: repeated placements in the reach, 1/30 of the volume each year;
- **S2a**: one large placement just updrift (south) of the reach;
- **S2b**: one large placement in the upstream part of the reach.

Each is measured against S0 (no placement), using the same parameters.

## 2. Valid runs
- **Wave angle 25° (low angle): 30 valid runs.** These cover 8 combinations of Qmax {10k, 30k, 100k, 300k} m³/yr × D_active {6, 10} m, plus 2 volume checks. Grid refinement (dx 50 → 25 m) changes the retained fractions by less than 0.5 %. The budget closes to ≤ 2.4 × 10⁻¹⁴ relative.
- **Wave angle 60° (high angle): all 24 runs INVALID.** The local wave angle exceeds 45°, the one-line equation becomes anti-diffusive, and the explicit scheme amplifies grid-scale noise. Model v0 cannot assess end-of-deposit hotspots driven by high-angle waves. That requires a wave-shadowing or regularised one-line model, plus the directional wave climate (missing).

## 3. Results (ranges over the valid low-angle runs, `results/A0_runs.csv`)
| Metric (vs S0) | S1 repeated, in reach | S2a single, updrift | S2b single, in reach |
|---|---|---|---|
| Retained in reach, year 3 | 0.07–0.10 (only 3/30 placed) | 0.00–0.24 | 0.56–1.00 |
| Retained in reach, year 10 | 0.16–0.33 (10/30 placed) | 0.03–0.27 | 0.34–0.97 |
| Retained in reach, year 30 | **0.33–0.94** | 0.09–0.27 | 0.20–0.87 |
| Time-mean of minimum advance in reach (m) | 1.3–4.4 | 0.0–2.7 | 1.1–6.4 |
| Minimum advance in reach at year 30 (m) | 3.1–9.1 | 0.0–3.0 | 2.4–8.2 |
| Retreat outside reach caused by placement (m) | 0 | 0 | 0 |
| Peak shoreline change (m) | 5–24 | 14–44 | 14–44 |
| Detectable by A2 (> 12.3 m) | 5 of 10 runs | 10 of 10 runs | 10 of 10 runs |

**Ranking of retention at year 30 is S1 > S2b > S2a in all 10 combinations.**

## 4. What this means, and its limits
1. **Updrift placement does not feed the reach here.** In one-line theory, with low-angle waves, a placement spreads by diffusion in both directions: it is not carried downdrift. S2a puts at most 27 % of its sand into the reach. The "sand engine placed updrift" idea only works if the waves or the geometry create net transport of the perturbation, and this model cannot show that without the directional wave climate. This is a **structural result of the model class**, not of the data.
2. **Single in-reach vs repeated.** S2b protects more early: higher time-mean advance in 7 of 10 combinations. S1 retains more at year 30. Part of S1's advantage at year 30 comes from timing: its last placements are recent and have had little time to spread. The comparison at a fixed date favours S1 for that reason. A fairer comparison needs a threshold criterion (years until width falls below a minimum), which requires the initial beach width and a minimum width. Both are missing.
3. **No hotspots under low-angle waves.** This is the expected behaviour of pure diffusion, not a finding about the Îles. Whether end hotspots exist is a high-angle question, and model v0 cannot answer it (section 2).
4. **Sea level and background retreat do not change sections 3–4.** Both are uniform alongshore, so they cancel exactly in S − S0 differences (`test_uniform_sinks_cancel_in_scenario_differences`). They affect only absolute shoreline position, which needs the Bruun factor. The active slope is not found, so absolute positions are not computed. The rise over 2026–2056, under an assumed linear path, is 0.35 m (0.87 m scenario) and 0.57–0.65 m (1.41–1.60 m scenario) (`results/A0_sea_level_2056.csv`).

## 5. Consistency check against data already opened (not validation)
A2 reports a net change of −7.7 to −11.5 m at Pointe-aux-Loups over 2020/2022 → 2026, below the ±12.3 m threshold. For a single in-reach placement of 110,000 m³ (S2b), the model predicts at year 3 a mean advance of 7–18 m in the reach and a peak of 9–39 m, compared with no placement. **6 of 8 combinations predict a peak advance above the 12.3 m threshold, which conflicts with A2's "no detectable change".** Possible explanations, none checked yet:
- the volume on the beach was smaller than 110,000 m³ (">120,000 m³ delivered to storage" is not the same as placed on the beach);
- part of the sand went to tubes or the nearshore;
- D_active is larger than 10 m;
- A2's dates or shoreline indicator (vegetation line) do not bracket the placement;
- the background retreat is larger than −0.34 m/yr.

This goes to the conflict register as **C-A0-1**.

## 6. Cost labels (`results/A0_cost_labels.csv`)
- 37.3 M$ announced ÷ 110,000 m³ planned ≈ **339 $/m³**. This is the whole project, including tubes; it is not the cost of sand alone.
- 37.3 M$ ÷ 1,000 m ≈ **37,300 $/m of shore**. This is an upper bound, because the reach is more than 1 km.
- Cost per metre per year of protection: **not computable**, because years-to-threshold cannot be computed without the initial and minimum widths.

## 7. Files
- `code/experiment_equal_volume.py` — the experiment; all assumptions are listed in its header.
- `results/A0_runs.csv`, `results/A0_grid_refinement.csv`, `results/A0_sea_level_2056.csv`, `results/A0_cost_labels.csv`
- `A0_predictions_frozen.md` — predictions P1–P5 with file hashes.
- Tests: `python -m pytest tests` (11 passing).
