# Synthesis — Branch A2: Tide-Corrected Shoreline & Vegetation Line Measurements (Round 2)

- **Date:** 2026-12-10 · **Branch:** A2
- **Scope:** Inventory of 11 imagery sources and reproducible, tide-corrected 2018–2026 measurements across 172 transects (50 m spacing) covering full work-site lengths and three unnourished control beaches. Full per-transect tables (L2_transects_R2, L2_mesures_R2) will be added in v0.2.

## 1. Methodological updates (Round 2)

1. **Tide correction:** CHS Cap-aux-Meules (01970) water levels at exact STAC UTC timestamps (range 0.523 m on 2024-07-03 to 1.223 m on 2023-09-30; mean 0.925 m) were converted to horizontal shifts using 2018 MRNF 1 m LiDAR foreshore slopes (tan β = 0.0184 to 0.1337). This removed the Round 1 Dune_du_Sud_CTRL 2025→2026 artifact (+23.1 m raw → +4.6 m tide-corrected).
2. **Error and independence:** single-date RSS error ±8.7 m; two-date change threshold ±12.3 m. Adjacent 50 m transects on 10 m-pixel imagery are not statistically independent; no 1/√n error reduction is applied, and no sediment volumes are inferred from waterline shifts.

## 2. Key findings: waterline (NDWI = 0, tide-corrected) and vegetation line (NDVI = 0.20)

1. **Pointe-aux-Loups (F0110 1,450 m and F0108 1,200 m) vs Dune_du_Nord_CTRL (1,000 m, NW Gulf):**
   - F0110: waterline +7.7 m (+11,615 m², below ±12.3 m) from 2022-06-07 to 2023-09-30, then −15.5 m (−23,235 m², unattributed) by 2026-09-24 (net 2022→2026: −7.7 m, below threshold). Vegetation line stable (−0.5 m, −750 m², 2018–2026).
   - F0108 (3 maintenance placements in 2024, 14,399 t): waterline −14.2 m (−17,740 m², 2023→2024, unattributed) and −11.5 m net (2022→2026, below threshold); vegetation line −8.2 m (−10,255 m², below threshold).
   - Dune_du_Nord_CTRL (az 317.3°): waterline −16.0 m (−16,830 m²) over 2023→2026, while its vegetation line advanced +37.6 m over 2018–2026. F0110's 2023–2026 waterline retreat is within the unnourished control range.
2. **La Grave (650 m gravel, June 2022) vs Sandy_Hook_N_CTRL (az 0.3°):** waterline +10.4 m vs 2020-09-05 (not significant) and +23.3 m vs 2021-08-03 (> ±12.3 m) by 2022-06-07; −20.6 m vs 2022 in 2024–2025; +4.0 m net 2020→2026 (not significant). Vegetation line +15.1 m (2018→2026, > ±12.3 m). Control: −7.6 m (2020→2022, NS), +23.5 m (2020→2026 on spit tip), +0.2 m vegetation line.
3. **La Martinique (F0103, 1,400 m; 7 maintenance placements 2024–2025, 14,594 t):** net 2018→2026 waterline +4.5 m (NS), vegetation line +12.4 m; Dune_du_Sud_CTRL (103.4°) within +2.7 m waterline and −0.5 m vegetation line. **Cap-aux-Meules:** inconclusive at 10 m resolution (port and cliff interference).

## 3. Conclusion

Once CHS tide stages and LiDAR beach slopes are applied, 10 m Sentinel-2 imagery does not support a generalized "22–34 m retreat" claim: net 2020/2022→2026 waterline positions at Pointe-aux-Loups (−7.7 to −11.5 m), La Grave (+4.0 m) and La Martinique (+4.5 m) all fall within the ±12.3 m detection threshold. Sub-metre orthophotos and RTK-DGPS surveys remain essential to resolve nourishment performance below ±12 m.

## Integrator note (open issue)

Vegetation-line values are season-sensitive (scenes span June to late September). The +37.6 m vegetation-line advance on an unnourished control is treated as a probable phenology artifact until same-month comparisons are reported.
