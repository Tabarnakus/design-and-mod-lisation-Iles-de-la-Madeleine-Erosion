# Synthesis — Branch A2: Same-Month Tide-Corrected Shoreline & Vegetation Line (v0.2)

- **Date:** 2026-12-10 · **Branch:** A2 · **Prior version:** v0.1 (DOI 10.5281/zenodo.25057041)

## 1. v0.2 Updates

1.  **Same-Month Vegetation Line (vegline_NDVI020) & Resolution of +37.6 m Artifact:** Comparing **September-only** scenes (2018-09-16 to 2026-09-24, 0.00%–0.49% cloud) completely eliminated the Round 2 +37.6 m Dune_du_Nord_CTRL artifact—which was caused by comparing July (2018-07-30: 137.2 m) to September (2026-09-24: 175.0 m). In the same-month September series, Dune_du_Nord_CTRL vegline_NDVI020 shifted **-4.4 m** (179.4 m → 175.0 m, below ±12.3 m).

2.  **Post-Fiona LiDAR & Sub-metre Orthophotos Check:** No open **2022–2023 post-Fiona LiDAR** exists over F0108/F0110 or F0103 in Données Québec or NRCan HRDEM (datacube.services.geo.ca); the latest open LiDAR surveys are **2018** (MRNF 1 m, EPSG:2946, CGVD2013) and **2019-06-08** (QC-600019_30_IlesDeLaMadeleine_MTM4_2019-1m, EPSG:2946, CGVD2013). Sub-metre Québec orthophotos (EPSG:2946, CC-BY 4.0) require interactive download via imagerie-telechargement.portailcartographique.gouv.qc.ca (bulk GPKG HTTP 503 / WFS HTTP 400).

3.  **La Martinique 2026 Baseline:** Latest cloud-free 2026 scenes **2026-09-24** (waterline_NDWI0 = **251.8 m**, vegline_NDVI020 = **229.4 m**) and **2026-10-21** (waterline_NDWI0 = **246.0 m**, vegline_NDVI020 = **227.0 m**) are recorded as the 2026 baseline pending MTMD's exact recharge/fence dates.

## 2. Same-Month (September 2018–2026) Summary (Threshold: ±12.3 m, No Volumes Inferred)

- **Pointe-aux-Loups_F0110 (1,450 m, NW Gulf):** Post-2023 waterline advance (2022-09 → 2023-09) was **+18.9 m** (+27,405 m², \> ±12.3 m), followed by **-15.5 m** (-22,475 m², unattributed) by 2026-09 (net 2018→2026: **-9.4 m**, NS); vegline_NDVI020 was stable (**-6.1 m**, NS). Dune_du_Nord_CTRL showed -16.1 m waterline (2023-09 → 2026-09) and -4.4 m vegline (2018-09 → 2026-09).

- **Pointe-aux-Loups_F0108 (1,200 m, NW Gulf):** Net 2018-09 → 2026-09 waterline **-18.2 m** (-21,840 m²) and vegline_NDVI020 **-16.8 m** (-20,160 m²), both \> ±12.3 m.

- **La_Grave (650 m gravel, az 7.8°):** Waterline advanced **+25.6 m** (2021-09 → 2022-09, \> ±12.3 m), with net 2018-09 → 2026-09 at **+3.8 m** (NS) and vegline_NDVI020 at **+3.9 m** (NS).

- **La_Martinique_F0103 (1,400 m):** Net 2018-09 → 2026-09 waterline **-0.6 m** (NS) and vegline_NDVI020 **+7.4 m** (NS). Cap-aux-Meules remains **inconclusive** at 10 m resolution.
