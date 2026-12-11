# Inputs for A0 (sand-budget model) — integrator handoff, 2026-12-10

Status column: **V** = spot-checked by the integrator against the source; **NV** = reported by a branch, not yet spot-checked. Evidence levels A/B/C as in the briefs. Units as reported; no tonne→m³ conversion has been applied anywhere.

## 1. Water levels (CHS Cap-aux-Meules, station 01970, chart datum)
| Item | Value | Level | Status |
|---|---|---|---|
| HHWLT | 1.41 m | A | V |
| LLWLT | 0.36 m | A | V |
| Large-tide range | 1.05 m (microtidal) | A | V |
| Mean water level | 1.01 m | A | V |
| Highest recorded | 2.70 m, 2022-09-24 (Fiona) | A | V |

## 2. Relative sea-level rise to 2100 (conflict — run as scenarios, no central value)
| Scenario | Value | Level | Status |
|---|---|---|---|
| SSP5-8.5, Cap-aux-Meules (Ouranos / municipality 2024) | 0.87 m | B | V |
| High scenario (RCP8.5 median + 65 cm W. Antarctica, Ouranos) | 1.41–1.60 m | A | V |

## 3. Historical shoreline retreat, 1963–2008 (Bernatchez et al. 2012, UQAR, level B)
| Coast type | Mean m/yr | Probable 2060 m/yr | Status |
|---|---|---|---|
| All types | −0.24 | −0.66 | V (p. 58, table 19) |
| Low soft cliff | −1.10 | −1.41 | V |
| Rock cliff | −0.30 | −0.42 | V |
| Tombolo / barrier | −0.34 | −0.98 | V |
| Sandy beach | ≈ −0.20 | — | NV |
| Accumulation sectors | +0.14 | — | NV (page missing) |
These are type means, not range bounds.

## 4. Sediment transport
- Drift direction: Pointe-aux-Loups south → north (NE); Baie de Plaisance convergent toward bay centre, divergent at ends (Bernatchez et al. 2010, B, NV).
- Drift rates per cell (m³/yr): **introuvable**.
- Share of waves > 45° to shore, per sector: **introuvable** (request ECCC MSC50 hindcast or UQAR WW3).
- Global beach budget (Dubois ~1990, B, NV): erosion 294,800 m³/yr, sedimentation 296,100 m³/yr, net +1,300 m³/yr. Old; method details not extracted.
- Grain size: Grande-Entrée dredged sand d50 ≈ 0.25 mm (BAPE 2005 study, B, NV). Beach d50 at Pointe-aux-Loups: introuvable.

## 5. Placements (inputs to the model's "dredged deposit" flux)
| Site | What | Quantity | Source / level | Status |
|---|---|---|---|---|
| Pointe-aux-Loups (capital project, 2023) | planned placement | 100,000–120,000 m³ | media / quebec.ca (A–C) | NV |
| same | delivered to storage | > 120,000 m³ | quebec.ca 2023 | NV |
| same | whole-project mass | 216,000 t (≈19,000 t in tubes) | CFIM 2024-12-09 (C) | V |
| Grande-Entrée dredging campaign | sand dredged | 186,875 m³ | BAPE PR5.1.1 (A) | NV |
| F0108 Pointe-aux-Loups | maintenance 2024, 3 ops | 14,399 t | MTMD, REE 3211-02-322 table 6-1 (A) | NV |
| F0103 La Martinique | maintenance 2024–Mar 2025, 7 ops | 14,594 t | same | NV |
| F0124 Grosse-Île | maintenance to Mar 2025, 2 ops (partial year) | 10,313 t | same | NV |
| La Grave (gravel, not sand) | 2021–22 | 37,800 m³ over 640 m | municipality 2022-06-22 (B) | V |
Full dated history per site code 2000–2026: Iles_A1 / L1_MTMD_maintenance_events.csv and L1_MTMD_maintenance_by_year.csv. The CFIM 13,800 t autumn-2024 talus is excluded from totals (site attribution unresolved, conflict C7).

## 6. Observed shoreline change (A2 round 2, Sentinel-2, tide-corrected)
- Detection threshold: ±12.3 m (two-date). Net 2020/2022→2026 changes at Pointe-aux-Loups (−7.7 to −11.5 m), La Grave (+4.0 m), La Martinique (+4.5 m) are **all below threshold**.
- Use only as: "no change larger than ~12 m is detectable". Do not convert to volume. Vegetation-line values are season-sensitive (open issue).

## 7. Costs (for cost per metre per year; label each)
| Item | Value | Type | Status |
|---|---|---|---|
| Pointe-aux-Loups | 10–25 M$ (2022 est.) → 37.3 M$ (2023 announced) → 40.5 M$ (Treasury, authorized) | estimate / announced / authorized | 37.3 V; 40.5 NV |
| La Martinique | 52.6 M$ budget; 32,103,999.50 $ contract (P.E.C.) | budget / contract | V |
| La Grave | 7.4 M$ budget; 4,849,163.71 $ pre-tax award | budget / award | 7.4 V |
| Bureau de projets, 2022-23 to 2025-26 | 309.7 M$ committed | committed | V |
No actual (réel) spend found for any project.

## 8. Analogues (for design sanity checks, not calibration)
- Bacton–Walcott 2019: ~1.8 Mm³, ~84% retained Sept 2021 (A/B).
- Sand Engine 2011: 21.5 Mm³ gross.
- Columbia River mouth: ~6.3 Mm³ placed nearshore 2014–19, Benson Beach still lost 2.1±0.8 Mm³ in 5 yr (USGS OFR 2020-1045, A, V). Lesson: placement location relative to drift pathway matters more than volume.
- Scale: Pointe-aux-Loups ≈ 0.1–0.12 Mm³, i.e. 15–180× smaller than these analogues.
- Ice: assume **no** reliable winter ice protection (East Coast trend; Le Goulet NB net loss only in the low-ice winter). Measured ice effect on nourishment lifetime: introuvable.

## 9. Still missing (blocks calibration)
1. Pre-, as-built and repeat beach/nearshore surveys (volumes) — MTMD / UQAR.
2. Wave climate with direction distribution per sector — ECCC MSC50 / UQAR.
3. Drift rates per cell — UQAR.
4. Sand removed from Route 199 (your data request) — **not found by any branch**.
5. Bulk density of placed sand (t → m³) — not found; if you need it, run it as a labelled sensitivity range, not as data.

## 10. Recommended use
- Treat the model as **exploratory**: calibration against measured volumes is not possible with open data.
- Run sea level as two scenarios (0.87 m, 1.41–1.60 m).
- Compare one large updrift placement vs repeated small placements **at equal total volume**, same wave/ice/sea-level assumptions; track beach + dune storage, protection at Route 199, and erosion beyond the target reach.
- Freeze predictions before any held-back data is opened.
