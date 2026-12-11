# A0 — Use of the integrator inputs (handoff 2026-12-10)

Status codes from the handoff: V = spot-checked, NV = not yet checked. Evidence levels A/B/C.

## Used
| Input (handoff section) | Status / level | How it is used |
|---|---|---|
| Planned placement, Pointe-aux-Loups, 100,000–120,000 m³ (§5) | NV, A–C | V_tot = 110,000 m³ (midpoint); 100k and 120k run as checks. Retention fractions change by < 0.1 %. |
| Drift direction south → north at Pointe-aux-Loups (§4) | NV, B | Sign of transport (+x). Rate unknown, so run as a sensitivity range. |
| No reliable ice protection (§8) | assumption from the handoff | f_ice = 0 in all runs. |
| Background retreat, tombolo / barrier, −0.34 m/yr (§3) | V, B | Uniform background sink. It cancels in S − S0 differences. |
| Sea-level rise to 2100: 0.87 m; 1.41–1.60 m (§2) | V, B and A | Rise over 2026–2056 under an assumed linear path (baseline year not given). Uniform, so it cancels in S − S0 differences. Absolute recession needs the Bruun factor (active slope not found). |
| Sentinel-2 detection threshold ±12.3 m, and observed changes below it (§6) | A2 round 2 | Used as a bound only: a detectability flag per run, plus consistency check C-A0-1. Never converted to a volume. |
| Pointe-aux-Loups 37.3 M$ announced (§7) | V | Labelled cost per m³ placed and per m of shore. |
| Analogues (§8) | A/B | Design sanity check only. The Columbia River lesson ("location relative to drift pathway matters more than volume") is consistent with result P4. |

## Not used, and why
| Input (handoff section) | Reason |
|---|---|
| Water levels, CHS 01970 (§1) | The one-line model has no water-level forcing. They are needed later for berm height and storm-loss events in a profile model. |
| Retreat rates of other coast types, and 2060 rates (§3) | The only reach modelled is a tombolo / barrier. The 2060 rate (−0.98 m/yr) would cancel in differences in the same way. |
| Dubois ~1990 global budget (§4) | Island-wide and old, with method not extracted. It cannot be assigned to a cell. |
| Grain size d50 ≈ 0.25 mm (§4) | No transport formula in v0 uses d50 (Qmax is run as a range instead). Needed once K-based transport is used. |
| Maintenance placements in tonnes (§5, MTMD table 6-1) | The equal-volume design uses m³ directly. A tonne → m³ conversion was not needed, so no bulk-density assumption was introduced. |
| La Grave 37,800 m³ (§5) | Gravel. The sand-model parameters do not apply (structure, point 2). |
| Grande-Entrée dredging 186,875 m³ (§5) | A source volume, not a placement on the reach. It will matter for a "how much sand is available" scenario. |
| La Martinique and La Grave costs; 309.7 M$ committed (§7) | Not modelled reaches. The committed total is not per project. |
| Iles_A1 / L1_MTMD_maintenance_*.csv (§5) | Not opened. The equal-volume design does not need the real schedule (tonnes only, conflict C7 unresolved). It will be used for scenario S1-real. |

## Could not be used: missing inputs that block calibration (§9)
1. Pre / as-built / repeat surveys (volumes) → no calibration, no validation.
2. Directional wave climate per sector → wave angle run as an assumption; high-angle cases are not runnable in v0.
3. Drift rates per cell → Qmax run as a 10k–300k m³/yr sensitivity range (assumption).
4. **Sand removed from Route 199 (m³/yr): not found by any branch** → aeolian transport, dune storage and scenario S3 (fences + vegetation) are **not run**. Dune storage is constant in all runs, so "beach + dune" is effectively "beach".
5. Bulk density → not needed (see above).

## Assumptions introduced by A0 (labelled, not data)
- Qmax {10k, 30k, 100k, 300k} m³/yr; D_active {6, 10} m; wave angle 25° (60° attempted).
- Reach 1,000 m ("more than 1 km"); placement footprint shaped as a cosine bell, 800 m long; horizon 30 years from 2026.
