# Before / After Coastal Measurements — v0.2 (Same-Month September Series, Branch A2)

- **Date:** 2026-12-10 · **Branch:** A2 · **Prior version:** v0.1 (DOI 10.5281/zenodo.25057041)

- **Imagery Series:** 9 same-month **September** Sentinel-2 L2A scenes (2018-09 to 2026-09, 0.00%–0.49% cloud cover) plus 2026-10-21 (0.01% cloud, late-2026 check for La_Martinique_F0103), tile 20TNT, EPSG:32620, 10 m resolution (Earth Search AWS STAC, Evidence Level A). Exact STAC UTC timestamps and scene_month are in L2_mesures_R2.csv.

- **Tide Correction:** CHS Cap-aux-Meules (01970, Evidence Level A) wlo (2019–2021, 2023–2024, 2026) and wlp (2018-09-16, 2022-09-25, 2025-09-29) normalized to the 10-scene mean (0.986 m CD) using 2018 MRNF 1.0 m LiDAR foreshore slopes (\$\tan\beta\$).

- **Error Budget:** Single-date RSS error = **±8.7 m**; two-date threshold = **±12.3 m**. Adjacent 50 m transects on 10 m pixels are **not independent**. **No sediment volumes** are inferred from imagery.

## 1. Pointe-aux-Loups (F0110 1,450 m & F0108 1,200 m) vs. Dune_du_Nord_CTRL (1,000 m, NW Gulf)

| **Site / Sector**      | **Period (Month→Month)** | **Attribution**                               | **n** | **Mean \$\Delta\$ Waterline (m)** | **Area \$\Delta\$ (\$\text{m}^2\$)** | **Threshold (±12.3 m)** | **Mean \$\Delta\$ Vegline NDVI020 (m)** |
|------------------------|--------------------------|-----------------------------------------------|-------|-----------------------------------|--------------------------------------|-------------------------|-----------------------------------------|
| Pointe-aux-Loups_F0110 | 2022-09 → 2023-09        | **Attributed (Jul–Sep 2023 sand)**            | 30    | **+18.9**                         | **+27,405**                          | **Exceeds ±12.3 m**     | -0.6                                    |
| Pointe-aux-Loups_F0110 | 2023-09 → 2026-09        | **Unattributed**                              | 30    | **-15.5**                         | **-22,475**                          | **Exceeds ±12.3 m**     | +3.9                                    |
| Pointe-aux-Loups_F0110 | 2018-09 → 2026-09        | Net same-month (8 yr)                         | 30    | -9.4                              | -13,630                              | Below threshold         | -6.1                                    |
| Pointe-aux-Loups_F0108 | 2023-09 → 2024-09        | 2024 maintenance (3x, 14,399 t; dates unpub.) | 25    | -7.3                              | -8,760                               | Below threshold         | -1.1                                    |
| Pointe-aux-Loups_F0108 | 2023-09 → 2026-09        | **Unattributed** (post-2024)                  | 25    | **-17.5**                         | **-21,000**                          | **Exceeds ±12.3 m**     | +0.5                                    |
| Pointe-aux-Loups_F0108 | 2018-09 → 2026-09        | Net same-month (8 yr)                         | 25    | **-18.2**                         | **-21,840**                          | **Exceeds ±12.3 m**     | **-16.8** (-20,160 m²)                  |
| Dune_du_Nord_CTRL      | 2022-09 → 2023-09        | Control (NW Gulf, az 317.3°)                  | 21    | +8.6                              | +8,600                               | Below threshold         | -4.0                                    |
| Dune_du_Nord_CTRL      | 2023-09 → 2026-09        | Control (NW Gulf, az 317.3°)                  | 21    | **-16.1**                         | **-16,100**                          | **Exceeds ±12.3 m**     | -6.4                                    |
| Dune_du_Nord_CTRL      | 2018-09 → 2026-09        | Control net same-month (8 yr)                 | 21    | **-15.6**                         | **-15,600**                          | **Exceeds ±12.3 m**     | **-4.4** (artifact resolved)            |

## 2. La Grave (650 m, Jun 2022) & Sandy_Hook_N_CTRL (az 0.3°)

| **Site**          | **Period (Month→Month)** | **Attribution**                        | **n** | **Mean \$\Delta\$ Waterline (m)** | **Area \$\Delta\$ (\$\text{m}^2\$)** | **Threshold (±12.3 m)** | **Mean \$\Delta\$ Vegline NDVI020 (m)** |
|-------------------|--------------------------|----------------------------------------|-------|-----------------------------------|--------------------------------------|-------------------------|-----------------------------------------|
| La_Grave          | 2020-09 → 2022-09        | **Attributed (2021–2022 gravel)**      | 13    | +11.1                             | +7,215                               | Below threshold         | -2.9                                    |
| La_Grave          | 2021-09 → 2022-09        | **Attributed (2021–2022 gravel)**      | 13    | **+25.6**                         | **+16,640**                          | **Exceeds ±12.3 m**     | +7.8                                    |
| La_Grave          | 2022-09 → 2026-09        | **Unattributed**                       | 13    | -7.1                              | -4,615                               | Below threshold         | +6.9                                    |
| La_Grave          | 2018-09 → 2026-09        | Net same-month (8 yr)                  | 13    | +3.8                              | +2,470                               | Below threshold         | +3.9                                    |
| Sandy_Hook_N_CTRL | 2020-09 → 2022-09        | Control (N Baie de Plaisance, az 0.3°) | 7     | -11.2                             | -3,920                               | Below threshold         | -13.5 (-4,725 m²)                       |
| Sandy_Hook_N_CTRL | 2018-09 → 2026-09        | Control net same-month (8 yr)          | 6     | +2.0                              | +600                                 | Below threshold         | **-30.1** (spit tip dynamics)           |

## 3. La Martinique (F0103, 1,400 m), Dune_du_Sud_CTRL & Cap-aux-Meules

- **La_Martinique_F0103 (28 transects, 1,400 m, az 129.0°):** Net 2018-09 → 2026-09 waterline = **-0.6 m** (-840 m², NS); vegline_NDVI020 = **+7.4 m** (+10,360 m², NS). Latest 2026 scenes recorded as baseline pending exact 2026 recharge/fence dates: **2026-09-24** (waterline_NDWI0 = **251.8 m**, vegline_NDVI020 = **229.4 m**) and **2026-10-21** (waterline_NDWI0 = **246.0 m**, vegline_NDVI020 = **227.0 m**).

- **Dune_du_Sud_CTRL (21 transects, az 103.4°):** Net 2018-09 → 2026-09 waterline = **+6.9 m** (+7,245 m², NS); vegline_NDVI020 = **-4.5 m** (-4,725 m², NS).

- **Cap-aux-Meules (18 transects, az 62.1°):** **Inconclusive** at 10 m resolution (only 4–7 transects valid due to port/cliff interference).
