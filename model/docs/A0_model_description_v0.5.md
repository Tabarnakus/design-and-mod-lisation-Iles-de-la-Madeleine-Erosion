# A0 model v0.5 — round 5: fit to the F0110 series (EXPLORATORY)

Date: 2026-12-10 · Branch A0 · Builds on v0.4. v0.1 is public at DOI 10.5281/zenodo.25057041. Earlier files are unchanged.
**Every run is labelled "exploratory".**
- **The v0.1 frozen predictions (`A0_predictions_frozen.md`) are unchanged.**
- **Everything in §2–§3 is a fit to data already seen, not a validation.**

---

## 1. New evidence and how it is read
- **A2 v0.2**, same-month (September), tide-corrected. Pointe-aux-Loups **F0110** waterline:
  - +18.9 m from 2022-09 to 2023-09;
  - then −15.5 m by 2026-09;
  - net 2018 → 2026: −9.4 m.
- **Reading used:**
  - **d1** = change 2022-09 → 2023-09 = **+18.9 m**;
  - **d2** = change 2023-09 → 2026-09 = **−15.5 m**.

  This implies +3.4 m over 2022 → 2026 and, by subtraction, −12.8 m over 2018 → 2022 (≈ −3.2 m/yr before the placement).
- **Alternative reading** (−15.5 m relative to 2022-09, so d2 = −34.4 m): run as a check (§2.3). **Please confirm which reading is meant**; the two give very different fits.
- **F0108**: −18.2 m waterline and −16.8 m vegetation line over 2018 → 2026, despite 14,399 t of maintenance in 2024. Not fitted: its position relative to the 2023 placement is not known (see §5).
- **Goudreault 2025** (UQAR thesis, level B):
  - Pointe-aux-Loups, Dec 2018 – May 2019: ~7,950 m³ eroded and ~6,600 m³ left the study reach, without accumulating on the lower foreshore.
  - La Martinique: Dorian removed almost all of ~9,260 m³.
  - Design slope ~1:2, relatively fine sand.

  This is the basis for the new leakage term (§1.1). Event-driven losses (Dorian) are smoothed here into a continuous rate, which is a simplification.

### 1.1 New term: alongshore leakage (variant of cause b)
- Sand seaward of the reference line is carried **downdrift** at speed u (m/yr), on top of the diffusive one-line transport. The scheme is upwind, with an advective CFL ≤ 0.5.
- The sand **stays in the system**: it moves to downdrift nodes or leaves through the downdrift boundary, so the budget stays closed (≤ 4.5 × 10⁻¹⁴).
- u ∈ {0, 100, 300, 1,000} m/yr (assumption).
- **This term is asymmetric**: unlike pure diffusion, it carries a placement downdrift. This is the "asymmetric drift" condition named in v0.4 §1.

## 2. (a) Fit to F0110
**Case:** 110,000 m³ in-reach placement at model t = 0.5 yr (2023). Model changes d1 (year 0 → 1) and d2 (year 1 → 4), taken at the centre of the placement footprint. Assumption: F0110 lies in the nourished section. The reach mean is also reported.

**Windows:** fit = both changes within ±12.3 m of the observed values (the A2 two-date threshold, used as the error bar); tight = within ±6.15 m.

**Grid:** 7,200 settings, of which 6,869 are valid. Sea level SL-0.87, Bruun 25 (over 4 years the sea-level effect is ≤ 1.2 m).
| Dimension | Values |
|---|---|
| Qmax | 10k, 30k, 100k, 300k m³/yr |
| D_active | 6, 10, 15 m |
| High-angle share | 0, 0.25 |
| Background retreat | 0.34, 0.98, 3.2 m/yr (3.2 derived from F0110, seen) |
| Share on active beach, f_active | 1.0, 0.8, 0.6, 0.45, 0.3 |
| Cross-shore loss, k | 0, 0.1, 0.2, 0.4, 0.8 /yr |
| Leakage, u | 0, 100, 300, 1,000 m/yr |

### 2.1 Results
- **3,380 settings fit; 1,110 fit tightly.** 3,490 reproduce the rise and 6,173 the decay. The rise is the binding constraint.
- **Share of settings that fit, by (f_active, k)**, all u (`results/A0_v0.5_F0110_fit.csv`):

| f_active \ k | 0 | 0.1 | 0.2 | 0.4 | 0.8 |
|---|---|---|---|---|---|
| 0.30 | 0.26 | 0.22 | 0.20 | 0.15 | 0.08 |
| 0.45 | 0.50 | 0.47 | 0.45 | 0.39 | 0.27 |
| 0.60 | 0.69 | 0.68 | 0.65 | 0.58 | 0.43 |
| 0.80 | 0.64 | 0.66 | 0.70 | 0.71 | 0.65 |
| 1.00 | 0.58 | 0.59 | 0.60 | 0.61 | 0.63 |

- **Tight fits, by (f_active, k):**
  - f = 0.3: 2 tight fits in total.
  - f ≥ 0.45: 4–90 per cell, with fewer at k = 0.8.
- **By leakage u:** fit rate 0.67 (u = 0), 0.68 (100), 0.58 (300), **0.01 (1,000)**.
- **By background retreat:** 0.54 (0.34 m/yr), 0.51 (0.98), 0.42 (3.2).

### 2.2 What the fit says
1. **The +18.9 m rise needs most of the volume on the active beach.**
   - With f = 0.3, only 2 settings fit tightly.
   - **v0.4's main resolution of C-A0-1 (f = 0.3) is not supported by the same-month series.** That conflict mostly came from the June-vs-September comparison hiding the 2023 signal, as A2 found.
   - f = 0.45–1.0 all remain possible.
2. **The −15.5 m decay does not require a loss term.**
   - Pure spreading fits in 255 of 360 settings with k = 0 and u = 0, and in every one of them at Qmax = 300k.
   - Cross-shore loss (k) or moderate leakage (u ≤ 300) also fit.
   - **Fast leakage (u = 1,000 m/yr) is ruled out**: it removes the placement before the 2023 image.
3. **The fit does not identify (f_active, k) on its own.** Two numbers at one transect cannot separate placement share, cross-shore loss, leakage and drift rate. Every row of the table above has fitting settings. What separates them is **where the sand went**: dune core, nearshore, or downdrift. Goudreault 2025 suggests downdrift or offshore, with no lower-foreshore accumulation; that is consistent with k > 0 or u > 0, but it is not a rate.

### 2.3 Alternative reading (d2 = −34.4 m)
381 settings fit and 11 fit tightly (`results/A0_v0.5_F0110_fit_alt_reading.csv`). Only f ≥ 0.6 fits, at a rate of 0–18 % per cell. **Under this reading the model struggles to reproduce the decay without stronger losses than the grid allows.** The reading matters, so please confirm it.

## 3. (b) Decisions under the fitted settings only
Each of the 3,380 fitting settings was rerun over 30 years (`results/A0_v0.5_decisions_under_F0110_fit.csv`; 19,465 valid runs, 815 invalid). The values are the share of settings where the first option beats the second on time-mean protection in the reach.
| Comparison | v0.3 | v0.4 (consistent) | **v0.5 fit** | **v0.5 tight** |
|---|---|---|---|---|
| GE campaign at once vs annual | 75–81 % | 40 % | **27 %** | **23 %** |
| 110k single in-reach vs annual | most | 51 % | **40 %** | **35 %** |
| In reach vs updrift (110k) | 100 % | 100 % | **87 %** | **84 %** |
| In reach vs updrift (GE campaign) | 100 % | 100 % | **81 %** | **78 %** |
| Annual retains more sand at year 30 | yes | 100 % | **100 %** | **100 %** |

**Campaign vs annual now leans towards annual.** The campaign is better in 27 % of fitted settings. That share depends mostly on:
- **cross-shore loss**: 59 % at k = 0, 40 % at 0.1, 22 % at 0.2, 10 % at 0.4, 0 % at 0.8;
- **leakage**: 31 % at u = 0, 39 % at 100, 4 % at 300;
- **drift rate**: 12 % at Qmax 10k up to 46 % at 300k;
- **background retreat**: 13 % at 0.34 m/yr up to 49 % at 3.2.

Under the fitted settings, the "one campaign at once" case holds only if losses are low and drift is high. **Annual placement is the more robust choice across what the data allow.**

**In reach vs updrift is no longer universal.** With leakage, the updrift placement beats the in-reach one:
- in 0 % of settings at u = 0;
- in 0.8 % at u = 100;
- in **43 % at u = 300**;
- in 100 % at u = 1,000 (only 17 valid pairs; u = 1,000 does not fit F0110, §2.1).

This is the asymmetry predicted in v0.4 §1: once sand is carried downdrift, a feeder placed updrift supplies the reach. **Whether to place updrift therefore depends on the real leakage speed, which no input constrains yet.** "In reach" remains the safer default (84–87 %).

**Beyond the target reach:**
- With leakage, single placements cause up to **5.0 m** of retreat outside the reach compared with S0 (below the A2 threshold).
- Annual placements cause none.
- The downdrift neighbours gain up to 43 m of advance at u = 300 m/yr: leaked sand supplies them.

## 4. (c) The leakage variant in summary
- It is a second form of cause (b): sand leaves the reach alongshore instead of offshore.
- The F0110 rise limits it to **u ≤ ~300 m/yr**.
- It is the only term so far that can make an updrift feeder competitive without a structure.
- It shifts campaign-vs-annual towards annual when u = 300 m/yr.

## 5. Frozen v0.1 predictions against the new data (data arrived after the 14:14:40 UTC freeze)
- **P5 (detectability):** a single placement gives a peak change of 14–44 m, detectable in its early years. The observed **+18.9 m in the first year at F0110 is consistent with P5.**
- **P2 (no end-of-deposit hotspot under low-angle waves):** F0108 retreated −18.2 m (waterline) over 2018 → 2026 despite maintenance. Without F0108's position relative to the 2023 footprint, this **cannot be scored** for or against P2. Requested: transect positions for F0108 and F0110.
- **P1, P3, P4** (volume retention and ranking): **not testable** with shoreline positions alone. They need volume surveys.

## 6. Inputs that could not be used (adds to v0.4 §6)
| Input | Reason |
|---|---|
| F0108 series | Position relative to the 2023 placement unknown, so it was not fitted (§5). |
| Exact positions of transects F0110 and F0108 | Not given. The probe is set at the placement centre (assumption). |
| Destination of the sand leaving the reach (Goudreault) | Unresolved in the source, so u and k stay assumed ranges. |
| Dorian / event timing as a forcing | The model has no storm events; losses are continuous rates. |
| Design slope ~1:2, fine sand | No profile module. It qualitatively supports fast cross-shore adjustment (k > 0). |
| Exact 2023 placement date | Set at t = 0.5 yr between the two September images. |

## 7. Files
- `code/experiment_v0_5.py` — ModelV5 (v0.4 + leakage), F0110 fit, decisions under fit.
- `tests/test_experiment_v0_5.py` — 5 tests: budget closed with leakage; u = 0 reproduces v0.4; leakage moves sand downdrift; probe inside the reach; label. All 32 project tests pass.
- `results/A0_v0.5_F0110_fit.csv` (7,200 rows), `results/A0_v0.5_F0110_fit_alt_reading.csv`, `results/A0_v0.5_decisions_under_F0110_fit.csv`.
