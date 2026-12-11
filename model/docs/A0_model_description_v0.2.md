# A0 model v0.2 — description and run table (EXPLORATORY)

Date: 2026-12-10 · Branch A0 · Previous version: v0.1, DOI 10.5281/zenodo.25057041 (unchanged; v0.2 is added beside it).
**Every run is labelled "exploratory".** No calibration against measured volumes is possible with open data: there are no pre/post surveys, no directional wave climate and no drift rates per cell (integrator handoff 2026-12-10, items 1 and 9).

---

## 1. Model

**Core** (`code/bilan_sable.py`, same as v0.1):
- A one-line shoreline model on N alongshore nodes (dx = 50 m, 8 km domain).
- Three stocks per node: beach, dune and nearshore (m³).
- Five external accounts: updrift, downdrift, dredging, offshore and road.
- The budget is checked at every step. In v0.2 runs the residual is ≤ 2.6 × 10⁻¹⁴ relative.

**Longshore transport**: `Q = Qmax · Σₖ wₖ sin 2(θₖ − α)`. In v0.2 the wave climate is a mix of two components:
- a low-angle component at 25°, weight 1 − s;
- a high-angle component at 60°, weight s, where s is the share of waves > 45°.

**Validity (new in v0.2)**: a run is valid only if the net local diffusivity `Σₖ wₖ cos 2(θₖ − α)` stays ≥ 0 at every face and every step. Below zero the one-line equation is anti-diffusive and ill-posed. Such runs are flagged INVALID and give no numbers. (In v0.1, a run was flagged whenever any single component exceeded 45°, which was stricter.)

**Cross-shore sinks**, both uniform alongshore:
- background retreat of 0.34 m/yr (observed 1963–2008, tombolo / barrier);
- Bruun recession = Bruun factor × sea-level rise, moving sand from the beach to the nearshore (internal transfer).

Being uniform, these sinks change the **absolute** shoreline but cancel exactly in the **project effect** (scenario minus S0). A test checks this.

**Scenarios** (same total volume, 110,000 m³, over 30 years, 2026–2056):
| Code | Placement |
|---|---|
| S0 | none |
| S1 | repeated: 1/30 of the volume each year, cosine-bell shape over the 1,000 m reach |
| S2a | one large placement, 800 m cosine bell, **just updrift** (south) of the reach |
| S2b | one large placement, 800 m cosine bell, upstream end of the reach |

Ice: none (f_ice = 0). Aeolian and dune exchange: off (no data, see §4).

## 2. Inputs used (handoff section; V = spot-checked, NV = not yet)
| Input | Status | Use |
|---|---|---|
| Planned placement 100,000–120,000 m³, Pointe-aux-Loups (§5) | NV, A–C | V_tot = 110,000 m³ |
| Drift south → north, Pointe-aux-Loups (§4) | NV, B | transport sign |
| No reliable ice protection (§8) | handoff assumption | f_ice = 0 |
| Background retreat −0.34 m/yr, tombolo / barrier (§3) | V, B | uniform sink |
| Sea level 2100: 0.87 m (§2) | V, B | scenario SL-0.87 |
| Sea level 2100: 1.41–1.60 m (§2) | V, A | scenarios SL-1.41 and SL-1.60 (both ends of the range, no central value) |
| Detection threshold ±12.3 m (§6) | A2 | detectability flag only |

## 3. Sensitivity ranges (assumptions, not data)
| Parameter | Values | Why it is a range |
|---|---|---|
| Qmax (drift rate at 45°) | 10k, 30k, 100k, 300k m³/yr | drift rates per cell: introuvable |
| High-angle share s | 0, 0.25, 0.5 | share of waves > 45° per sector: introuvable |
| D_active | 6, 10 m | depth of closure / berm height: introuvable |
| Bruun factor | 25, 100 m per m of rise | active slope: introuvable |
| Sea-level path | linear 2026 → 2100 | baseline year of the 2100 values not given |

Run table: 3 sea levels × 4 Qmax × 2 D × 3 s × 2 Bruun factors × 4 scenarios = **576 runs, of which 444 are valid**.

## 4. Inputs that could not be used
| Input | Reason |
|---|---|
| **Sand removed from Route 199 (m³/yr)** | Not found by any branch. Aeolian transport, dune storage and the fences + vegetation scenario are **not run**. "Beach + dune storage" is reported, but the dune term is constant (0). |
| Pre / as-built / repeat surveys | Not available. No calibration or validation is possible. |
| Directional wave climate per sector | Not available. The high-angle share is run as an assumed range (above). |
| Drift rates per cell | Not available. Qmax is run as an assumed range. |
| Bulk density (t → m³) | Not found. It was not needed, because V_tot is taken in m³. |
| Maintenance placements in tonnes, MTMD table 6-1 (§5) | Tonnes only; conversion not done (no density). Needed later for a real-schedule scenario. |
| A1 L1 maintenance files (§5) | Not opened. Same reason; conflict C7 is unresolved. |
| CHS water levels, Fiona 2.70 m (§1) | The one-line model has no water-level forcing. Needed for a storm / profile module. |
| Retreat of other coast types, and 2060 rates (§3) | Only a tombolo / barrier reach is modelled. |
| Dubois ~1990 global budget (§4) | Island-wide and old, with method not extracted. It cannot be assigned to a cell. |
| Grain size d50 ≈ 0.25 mm (§4) | No d50-based transport formula in v0.2. |
| La Grave 37,800 m³ (§5) | Gravel. The sand parameters do not apply. |
| Grande-Entrée dredging 186,875 m³ (§5) | A source volume, not a placement on the reach. |
| Costs (§7) | No cost metric in v0.2. Cost per metre per year needs years of protection to a minimum width, and initial and minimum widths are not available. (Labelled unit costs are in v0.1: `results/A0_cost_labels.csv`.) |

## 5. Results (ranges over valid runs; `results/A0_v0.2_runs.csv` and `results/A0_v0.2_summary.csv`)

### 5.1 Project effect vs S0 (does not depend on sea level)
| High-angle share | Valid runs per scenario | Retained in reach at year 30: S1 | S2a (updrift) | S2b (in reach) |
|---|---|---|---|---|
| 0 | 48 / 48 | 0.33–0.94 | 0.09–0.27 | 0.20–0.87 |
| 0.25 | 48 / 48 | 0.42–0.97 | 0.05–0.26 | 0.27–0.93 |
| 0.5 | S1 12 / 48; S2a and S2b 0 / 48 | 0.72–0.80 (not grid-robust) | INVALID | INVALID |

- **Ranking S1 > S2b > S2a holds in all 96 valid parameter combinations** at s = 0 and s = 0.25.
- **The updrift placement (S2a) is the weakest option in every valid case.** It puts at most 27 % of its sand into the reach.
- **Erosion beyond the target reach caused by the placement: 0 m (rounding level) in every valid run.** End-of-deposit hotspots appear only where the net diffusivity turns negative. At s = 0.5 that happens for both single placements, which is exactly where v0.2 can say nothing. A further modelling step is required (wave shadowing or a regularised one-line model) together with the directional wave climate.
- **At s = 0.5, results are not robust.** The four S1 runs that are valid at dx = 50 m (Qmax 300k, both D) do not all stay valid at dx = 25 m (`results/A0_v0.2_grid_refinement.csv`). Treat s = 0.5 as unresolved. At s = 0 the refinement changes retention by < 0.5 %.

### 5.2 Route 199 protection: absolute shoreline vs the 2026 line, in the reach
| Sea level | S0: minimum change at year 30 (m) | Best scenario | Years the reach stays at or seaward of the 2026 line |
|---|---|---|---|
| SL-0.87 | −19 to −45 | S2b | 0–11 (S1 and S2a: 0) |
| SL-1.41 | −24 to −67 | S2b | 0–9 |
| SL-1.60 | −26 to −75 | S2b | 0–8 |

- **No scenario holds the 2026 shoreline in the reach through 2056, under any sea-level scenario or any parameter combination.** S2b holds it for up to 11 years early on, in 29 of 96 valid S2b runs. S1 never holds it, because its yearly placements are smaller than the yearly loss.
- **The absolute numbers are dominated by the assumed Bruun factor.** The 30-year rise is 0.35 m (SL-0.87) or 0.57–0.65 m (SL-1.41 to 1.60). Times 25–100, that gives 9–65 m of recession, plus 10 m of background retreat. The 110,000 m³ total is about 1/1 to 1/7 of the in-reach loss under S0 (114,000–751,000 m³ of beach storage lost over 30 years).
- **Beach + dune storage in the reach, change vs 2026 at year 30**: from −15,900 to −410,000 m³ (S1) and from −27,300 to −427,000 m³ (S2b) at SL-0.87, s = 0. All values are in `results/A0_v0.2_summary.csv`.

### 5.3 Erosion beyond the target reach, vs 2026
The background and sea-level retreat outside the reach is 19–75 m by 2056 in all scenarios, S0 included. It is not caused by the placements (§5.1).

## 6. What v0.2 can and cannot say
- **Can say (within the model class, low to moderate high-angle share):** at equal volume, an updrift placement feeds the reach poorly; repeated in-reach placements retain the most sand by 2056; a single in-reach placement protects more in the first years; and 110,000 m³ is small compared with the losses implied by the assumed sea-level response.
- **Cannot say:** anything once the high-angle share is near 0.5; anything about dunes and fences; any calibrated number; any cost per year of protection.
- **The v0.1 frozen predictions (P1–P5) stand.** v0.2 adds no new data, only sensitivity dimensions.

## 7. Files
- `code/experiment_v0_2.py` — run table; its header lists the inputs and assumptions.
- `tests/test_experiment_v0_2.py` — 6 tests: equal volume, labels, sea-level scenarios differ in absolute metrics, sea level does not change the project effect, high-angle invalid flag, budget closure with a mixed climate. All 17 project tests pass (`python -m pytest tests`).
- `results/A0_v0.2_runs.csv` (576 rows), `results/A0_v0.2_summary.csv`, `results/A0_v0.2_grid_refinement.csv`.
