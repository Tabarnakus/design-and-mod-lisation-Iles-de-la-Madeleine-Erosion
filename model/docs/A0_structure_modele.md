# A0 — Model structure (before data are received)

Date: 2026-12-09 · Branch A0 · Status: **structure only**. No Îles-de-la-Madeleine values are used here. The numbers in the tests are synthetic and only check the equations.

---

## 1. Brief issues to settle before modelling

These points do not block the code, but they change the form of the data to request from the other branches.

1. **Tonnes vs m³.** La Grave is given in tonnes (75 000 t); the model counts in-place m³. Converting needs a sourced bulk density and porosity. Without a source, the conversion stays "unconstrained", with a wide range.
2. **Gravel vs sand.** La Grave and Cap-aux-Meules are gravel nourishments. The transport formula (coefficient K, wave response) is not the same for gravel and sand. A calibration on La Grave does not transfer directly to the sand engine: each material needs its own parameter set. **Only Pointe-aux-Loups can calibrate the sand case.**
3. **The one-line model does not see the cross-shore profile.** It moves the shoreline, not the beach ↔ dune ↔ nearshore exchanges. These exchanges are added as coupled boxes at each node (see §2). This is a declared simplification: it does not reproduce the post-storm profile shape.
4. **Sea level.** The Bruun rule moves sand from the beach to the nearshore. It is **not a loss** from the budget. Counting it as a loss would make sand disappear without explanation, which rule 1 of the model forbids.
5. **Calibration may be impossible.** The UQAR thesis reports no reference state and no monitoring. If A2 finds no before/after surveys at Pointe-aux-Loups, the criterion "reproduces at least one site" cannot be met. Fallback: qualitative validation (spreading direction, eroding ends) and parameters declared unconstrained. This must be **stated plainly in the paper, not hidden**.
6. **Cost per metre per year.** Public reports give *committed* amounts. The criterion will be computed with committed amounts, labelled "committed", never presented as actual spending.
7. **Cell definition.** The brief fixes neither the sediment cell boundaries, the simulation horizon nor the time step. Proposal: 30-year horizon, time step set by numerical stability, cells defined from geomorphology (spits, tombolos, headlands) once data arrive. Boundaries stay marked "provisional" until then.
8. **High-angle waves.** When waves approach at more than about 45° from the shore normal, the shoreline equation becomes anti-diffusive: undulations grow. This is physical, not a bug. The explicit model reproduces it (test 4), but a pure numerical instability grows the same way. Any such result must be compared against a run with time and space steps halved before drawing a conclusion.

---

## 2. Model structure

### 2.1 Grid and stocks
- N alongshore nodes at spacing `dx` (m). A **cell** is a group of nodes.
- Each node carries three stocks (m³):
  - **beach**, relative to a reference line (can be negative: retreat behind the line);
  - **dune**, always ≥ 0 (outgoing fluxes are capped at the available stock);
  - **nearshore**, relative.
- Shoreline position: `y = beach / (dx · D_active)`, where `D_active` = berm height + depth of closure.

### 2.2 External accounts (the only entry and exit points)
| Account | Direction | Origin |
|---|---|---|
| Updrift | in (signed) | `Q_updrift` imposed at the boundary |
| Downdrift | out (signed) | zero-gradient downdrift boundary |
| Dredging | in | deposit schedule (node, volume, date) |
| Offshore | out | storm losses offshore |
| Road | out | sand blown past the dune and removed |

### 2.3 Fluxes at each step `dt`
1. **Longshore drift**: `Q = (1 − f_ice) · Qmax · Σ wₖ sin 2(θₖ − α)`, where α is the local shoreline orientation. Finite differences between node faces.
2. **Dredged deposits**: added to the beach of the target nodes.
3. **Aeolian**: beach → dune for the trapped fraction (natural, or with fences and vegetation), the rest → road. Active only when beach width exceeds a threshold.
4. **Storm, dune → beach**: the natural return leg of the cycle, capped at the dune stock.
5. **Storm, beach → offshore**: external loss.
6. **Sea level (Bruun)**: beach → nearshore, internal transfer.

Ice scales fluxes 1, 4 and 5 by `(1 − f_ice)`. This is a mean seasonal approximation, to be replaced by a monthly series if A1–A4 provide one.

### 2.4 Closed budget
At every step:

```
Δ(stocks) = updrift_net − downdrift_net + dredging − offshore − road
```

The residual is logged at every step. **Prototype result:** 2 000 steps with 20 deposits give a maximum residual of 2.1 × 10⁻⁷ m³ for about 3.3 × 10⁵ m³ in play, i.e. about 6 × 10⁻¹³ relative. This is accumulated rounding, not a leak. The test threshold is 10⁻¹².

### 2.5 Stability
The explicit step is limited by `dt ≤ 0.4 · dx² / |ε|`, with `ε = 2 (1 − f_ice) Qmax |Σ wₖ cos 2θₖ| / D_active`. A `dt` that is too large is rejected.

---

## 3. Scenarios (same parameters, only the forcing changes)

| Code | Scenario | What changes |
|---|---|---|
| S0 | Status quo | no deposits |
| S1 | Current repeated nourishments | small annual deposits, on the real schedule (A1–A4) |
| S2 | Sand engine | one deposit, updrift, with the same total volume over 30 years as S1 (equal-volume comparison) |
| S3 | S2 + fences + vegetation | `fence = true` in the zone, `trap_fenced` |
| S4 | Riprap | shoreline fixed at the protected nodes (Q blocked); downdrift erosion measured |
| V-sea | Sea-level variants | 3 rates (low, central, high), sourced |
| V-ice | Ice variants | `f_ice`: historical and reduced |

**Equal-volume comparison (S1 vs S2).** Without it, a bigger sand engine always wins and the comparison proves nothing.

---

## 4. Pass/fail criteria (formulas ready, thresholds to set with the data)

| Criterion | Calculation | Threshold |
|---|---|---|
| Years without nourishment | first `t` when the minimum width in the protected zone drops below `width_min` | to source (minimum width in front of Route 199) |
| Cost / m / yr | **committed** amount ÷ (protected length × years gained vs S0) | none; compared across scenarios |
| Retained fraction | (cell stock in scenario − cell stock in S0) ÷ deposited volume | to decide |
| Erosion hotspots outside zone | nodes outside the zone with retreat beyond threshold vs S0 | 0 nodes |
| Minimum width | minimum width in front of infrastructure over the whole horizon | to source |

All criteria are computed **as differences from S0**. That is what separates the project's effect from the background trend.

---

## 5. Parameters to receive from the other branches

For each parameter: min / central / max range, source, evidence level. A missing parameter is declared "unconstrained".

| Parameter | Unit | Why |
|---|---|---|
| Wave climate per cell (direction, height, weights) | °, m | drives the drift; tells whether we are in the high-angle regime |
| `Qmax`, or K and wave height | m³/yr | drift rate |
| Depth of closure, berm height | m | `D_active` |
| Shoreline orientation, historical shorelines | °, m | initial state and S0 trend |
| Volumes and dates of completed deposits (m³, **or** t with bulk density and porosity) | m³ | S1 and calibration |
| Before/after surveys (Pointe-aux-Loups, La Grave) | m | calibration and validation |
| **Volume of sand removed from Route 199** | m³/yr | the only direct measurement to calibrate aeolian transport (**key data**) |
| Ice cover duration | days/yr | `f_ice` |
| Local relative sea-level rise rate | m/yr | Bruun |
| Active profile slope | — | Bruun factor |
| Grain size (dredged sand and native beach) | mm | compatibility; gravel vs sand |
| Committed amounts per project | $ | cost criterion |

---

## 6. Cross-check of A1–A4
- At least 10 % of each branch's sources, drawn at random with a seed recorded in `A0_revue_A1_A4.md` so the draw can be repeated.
- For each drawn source: the link works, the value is at the stated page or table, the unit is right, and the evidence level (A, B or C) is consistent.
- Any discrepancy is documented without editing the branch's results, as the brief requires. A0's decision is noted alongside.

---

## 7. Files delivered with this structure
- `code/bilan_sable.py`: model (stocks, fluxes, ledger, closed budget, criteria).
- `tests/test_bilan_sable.py`: 7 tests, all passing — budget closed to 10⁻¹², low-angle diffusion, high-angle instability, fence effect, retained fraction, rejection of an unstable step.
- Run: `python -m pytest tests`.
