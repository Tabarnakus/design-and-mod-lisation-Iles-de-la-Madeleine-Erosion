# LOG — Branch A0 (sand-budget model, integration and checks)

English log. It continues the French log `LOG_A0_modele_bilan_sable.md` (2026-12-09) at the project root.

## 2026-12-09
- 12:01–12:05 EST: brief read; `A0_structure_modele.md` and prototype `code/bilan_sable.py` with 7 tests (budget closed < 1e-12).
- 12:29 EST: files translated to English and uploaded one by one to `Iles_A0/` (`code/`, `tests/`). The Route 199 sand-removal request was kept in the data-request table.

## 2026-12-10
- 09:10 EST: integrator handoff received (`A0_INPUTS_from_integrator_2026-12-10.md`).
- First experiment run: rectangular placements gave local wave angles > 45° at the deposit edges, which made the runs spuriously unstable even at a 25° wave angle. **Run discarded.** Fix: cosine-bell footprints, plus a local-angle validity flag in each run.
- Second run: 30 valid low-angle runs; all 24 high-angle runs flagged INVALID. Grid refinement dx 50 → 25 m changes retention by < 0.5 %.
- Added tests: uniform sinks cancel in S − S0 differences; equal volume across scenarios; high angle flagged; low angle valid and closed. 11 tests in total, all passing.
- 14:14:40 UTC: predictions frozen with file hashes (`A0_predictions_frozen.md`). After the freeze, two counts in the prediction text were corrected before upload (P3 "10 combinations"; P5 "5 of 10"). No data were opened between the freeze and the correction, and no hashed file changed.
- New conflict **C-A0-1**: the model predicts a detectable advance (> 12.3 m) after a 110,000 m³ in-reach placement in 6 of 8 combinations, while A2 sees no detectable change at Pointe-aux-Loups. Possible explanations are listed in `A0_results_equal_volume.md` §5.
- `tests/test_bilan_sable.py` was replaced in Drive (a new test was added); the old copy was moved to the trash.
- Uploaded to `Iles_A0/`: results, predictions, inputs-used, this log, code, tests. No zip.

## 2026-12-10 (v0.2)
- 09:48 EST: v0.2 brief received. v0.1 is public (DOI 10.5281/zenodo.25057041); the v0.1 files are left unchanged.
- Added `code/experiment_v0_2.py`: mixed wave climate (high-angle share s in {0, 0.25, 0.5}), validity judged on the net local diffusivity, sea-level scenarios run explicitly (0.87, 1.41, 1.60 m) with a Bruun factor range, absolute Route 199 protection and storage metrics.
- 576 runs, 444 valid; every row is labelled "exploratory". At s = 0.5 the single placements are INVALID and the S1 runs are not grid-robust.
- Added `tests/test_experiment_v0_2.py` (6 tests); 17/17 pass.
- Uploaded `A0_model_description_v0.2.md`, the code, the tests and 3 result CSVs. This log replaces the previous `LOG_A0.md`, which was moved to the Drive trash.
- No new data opened; the v0.1 frozen predictions stand.

## 2026-12-10 (v0.3, local supply scale)
- 09:56 EST: scale update received (A4 round 3): harbours ~25,500–45,000 m³/yr (C); Grande-Entrée ~200,000 m³ per campaign, 108,875 m³ reusable in 2014 (A); large placements set at 100k–250k m³; legal procedure recorded as a time cost.
- Added `code/experiment_v0_3.py` (Grande-Entrée and stockpiled-harbour families, stockpile years N ∈ {3, 5, 10}) and `code/compare_v0_3.py` (paired comparisons, valid pairs only).
- **Bug found and fixed:** the year-30 stockpile placement was scheduled past the horizon, so stockpile runs placed only 67–90 % of their total. Fixed by clamping to the last step, with a regression test added (`test_every_family_places_its_full_total`). All reported v0.3 results come from the corrected run.
- 2,016 runs, 1,062 valid; 21/21 tests pass. Results: placing in the reach beats placing updrift at every scale; one Grande-Entrée campaign placed at once in the reach gives better time-mean protection in 75–81 % of valid pairs; stockpiling harbour sand is worse than annual placement in every valid pair.
- Uploaded `A0_model_description_v0.3.md`, the code, the tests and 3 CSVs. The previous `LOG_A0.md` was moved to the Drive trash.

## 2026-12-10 (v0.4, round 4)
- 10:24 EST: round 4 received (v0.3 accepted as exploratory). Priorities: resolve C-A0-1; state diffusion vs advection and add a downdrift-barrier scenario; Route 199 shoulder sand (~2,500 m³/yr, GHD 2016, B) as an aeolian loss.
- Added `code/experiment_v0_4.py` (ModelV4: barrier with bypass, first-order cross-shore loss, reach-only aeolian loss, placement split between active beach and dune core; every flux booked in the ledger).
- C-A0-1: 1,536 settings tested; 1,420 strict-consistent with "no change > 12.3 m". Cause (a) f_active = 0.3, or cause (b) k = 0.4 /yr, resolves it alone; cause (c) alone does not.
- Under consistent settings: in reach > updrift still holds in 100 % of pairs; campaign vs annual drops from 75–81 % to 40 % (setting-dependent, mostly driven by k).
- **Correction:** the first barrier run was all INVALID (validity scored the barrier-face step, and the bypass used that step's angle). Fixed; the full v0.4 table was rerun with the final code.
- Barrier: an updrift feeder beats annual placement at high drift but never beats in-reach placement; the barrier itself causes 90–825 m of extra downdrift retreat (idealised, upper bound).
- Aeolian: 2,500 m³/yr over the reach = 75,000 m³ in 30 years (68 % of a 110,000 m³ placement). New minor conflict C-A0-2: 5,000 t ÷ 2,500 m³ implies 2.0 t/m³.
- 27/27 tests pass. v0.1 frozen predictions unchanged. The previous `LOG_A0.md` was moved to the Drive trash.

## 2026-12-10 (v0.5, round 5)
- 18:05 EST: round 5 received. A2 v0.2 same-month series (F0110: +18.9 m 2022→2023, −15.5 m by 2026; F0108 −18.2 m), plus Goudreault 2025 (level B). Read as d1 = +18.9 m, d2 = −15.5 m from 2023; the alternative reading (d2 = −34.4 m) was run as a check. **Reading to be confirmed by the integrator.**
- Added `code/experiment_v0_5.py`: ModelV5 = v0.4 + downdrift alongshore leakage (speed u, upwind, budget closed).
- Fit (seen data, not validation): 7,200 settings, 3,380 fit (±12.3 m), 1,110 tight (±6.15 m). f_active = 0.3 now barely fits (2 tight), so v0.4's main C-A0-1 resolution is not supported. The decay does not require a loss term. u = 1,000 is ruled out.
- Decisions under the fit: campaign beats annual in 27 % (tight 23 %), down from 40 %. In reach beats updrift in 87 % (was 100 %); updrift wins at u = 300 m/yr in 43 % of settings.
- Frozen v0.1 P5 is consistent with the observed +18.9 m; P2 cannot be scored without transect positions. Predictions unchanged.
- 32/32 tests pass. The previous `LOG_A0.md` was moved to the Drive trash.

## 2026-12-11 (round 6)
- 10:20 EST: integrator confirms the main F0110 reading (d2 = 2023-09 → 2026-09 = −15.5 m). Basis: in A2 round 2, −15.5 m followed +7.7 m with a reported net of −7.7 m for 2022 → 2026, which only holds if −15.5 m is measured from 2023. A2 has been asked to confirm on the September series.
- Consequence: the main fit (`A0_v0.5_F0110_fit.csv`) is the one to use; the alternative-reading fit stays only as a record. v0.5 is accepted as exploratory.
- **No runs this round.** Waiting on: A2 confirmation of the reading on the September series; transect positions for F0108 and F0110 (from A2); wave-angle data (from A3).

## Next
- When A3 wave angles arrive: replace the assumed high-angle share range, re-check validity, and rerun v0.5 decisions.
- When transect positions arrive: move the probe to the real F0110 position, fit F0108, and score frozen prediction P2.
- Directional wave climate (MSC50 / WW3) → high-angle model (wave shadowing).
- Real maintenance schedule (A1 L1 files) → scenario S1-real.
- Harbour-by-harbour volumes and haul distances → supply split between reaches.
- Where did the 2023 sand go (dune core, nearshore, or downdrift)? A volume survey plus downdrift transects would constrain k and u. This decides campaign vs annual and updrift vs in reach.
- `A0_revue_A1_A4.md`: random check of ≥ 10 % of sources per branch.
