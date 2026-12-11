# Synthesis — Branch A2: Tide-Corrected Shoreline & Vegetation Line Measurements (Round 2)

- **Date:** 2026-12-10 · **Branch:** A2

- **Scope:** Inventory of 11 imagery sources (L2_sources_images.csv) and reproducible, tide-corrected 2018–2026 measurements (L2_transects.csv, L2_mesures.csv, L2_avant_apres.md) across 172 transects (50 m spacing) covering full work-site lengths and three unnourished control beaches.

## 1. Methodological Updates (Round 2)

1.  **Tide Correction:** CHS Cap-aux-Meules (01970) water levels (wlo, with wlp for 2018-07-30) at exact STAC UTC timestamps (range: 0.523 m on 2024-07-03 to 1.223 m on 2023-09-30; mean: 0.925 m) were converted to horizontal shifts using 2018 MRNF 1 m LiDAR foreshore slopes (\$\tan\beta = 0.0184\text{ to }0.1337\$). This removed the Round 1 Dune_du_Sud_CTRL 2025→2026 artifact (+23.1 m raw → **+4.6 m** tide-corrected).

2.  **Error & Independence:** Single-date RSS error is **±8.7 m**; two-date change threshold is **±12.3 m**. Adjacent 50 m transects on 10 m-pixel imagery are **not statistically independent**; no \$1/\sqrt{n}\$ error reduction is applied, and **no sediment volumes** are inferred from waterline shifts.

## 2. Key Findings: Waterline (NDWI = 0, Tide-Corrected) & Vegetation Line (NDVI = 0.20)

1.  **Pointe-aux-Loups (F0110 1,450 m & F0108 1,200 m) vs. Dune_du_Nord_CTRL (1,000 m, NW Gulf):**

    - **F0110 (2019–2020 & Jul–Sep 2023 sand):** Waterline shifted **+7.7 m** (+11,615 m², below ±12.3 m) immediately post-2023 (2022-06-07 → 2023-09-30), followed by **-15.5 m** (-23,235 m², unattributed) by 2026-09-24 (net 2022→2026: **-7.7 m**, below threshold). The vegline_NDVI020 was stable (**-0.5 m**, -750 m² over 2018–2026).

    - **F0108 (3x maintenance in 2024, 14,399 t):** Waterline shifted **-14.2 m** (-17,740 m², 2023→2024, unattributed) and **-11.5 m** net (2022→2026, below threshold); vegline_NDVI020 shifted **-8.2 m** (-10,255 m², below threshold).

    - **Dune_du_Nord_CTRL (az 317.3°):** Waterline retreated **-16.0 m** (-16,830 m²) over 2023→2026 (while vegline_NDVI020 advanced **+37.6 m** over 2018–2026), showing that F0110's 2023–2026 waterline retreat is **within the unnourished control range**.

2.  **La Grave (650 m gravel, Jun 2022) vs. Sandy_Hook_N_CTRL (az 0.3°):**

    - Waterline advanced **+10.4 m** vs 2020-09-05 (+6,785 m², NS) and **+23.3 m** vs 2021-08-03 (+15,165 m², \> ±12.3 m) by 2022-06-07, dipped in 2024–2025 (**-20.6 m** vs 2022), and finished at **+4.0 m** net (2020→2026, +2,615 m², NS). Its vegline_NDVI020 expanded **+15.1 m** (+7,555 m², 2018→2026, \> ±12.3 m). Sandy_Hook_N_CTRL showed -7.6 m (2020→2022, NS), +23.5 m (2020→2026 on spit tip), and +0.2 m vegline change (2018–2026).

3.  **La Martinique (F0103, 1,400 m) & Cap-aux-Meules (850 m):**

    - La_Martinique_F0103 (7 maintenance placements 2024–2025, 14,594 t): Net 2018→2026 waterline **+4.5 m** (+6,270 m², NS) and vegline_NDVI020 **+12.4 m** (+16,765 m²), while Dune_du_Sud_CTRL (103.4°) stayed within **+2.7 m** waterline and **-0.5 m** vegline.

    - Cap-aux-Meules: **Inconclusive** at 10 m resolution due to port/cliff interference.

## 3. Conclusion

Once CHS tide stages and LiDAR beach slopes are applied, **10 m Sentinel-2 imagery does not support a generalized "22–34 m retreat" claim**: net 2020/2022→2026 waterline positions at Pointe-aux-Loups (-7.7 to -11.5 m), La Grave (+4.0 m), and La Martinique (+4.5 m) all fall within the **±12.3 m** detection threshold, while vegetation lines remained stable or prograded slightly (-0.5 to +15.1 m). Sub-meter orthophotos and RTK-DGPS surveys remain essential to resolve nourishment performance below ±12 m.
