# Before / After Coastal Nourishment Measurements (Branch A2)

- **Date:** 2026-12-09

- **Branch:** A2

- **Imagery Series:** Sentinel-2 L2A (10 m, EPSG:32620, tile 20TNT, 0.00%–0.01% cloud cover, Earth Search AWS STAC, Evidence Level A, accessed 2026-12-09)

- **Indicator:** waterline_NDWI0 ((B03 - B08) / (B03 + B08) = 0), landward-to-seaward distance (m) from fixed 200 m landward baseline.

- **Error Budget (per site mean across 5 transects):**

  - Single-date georeferencing error (\$\sigma\_{\text{georef}}\$): **5.0 m**

  - Single-date measurement & microtidal uncertainty (\$\sigma\_{\text{meas}}\$): **10.0 m**

  - Combined single-date RSS error (\$\sigma\_{\text{total}}\$): **±11.2 m**

  - Two-date change detection threshold (\$\sigma\_{\Delta} = \sqrt{2} \times 11.2\text{ m}\$): **±15.8 m**

  - **Rule 4 Criterion:** Any measured change \$\|\Delta\| \le 15.8\text{ m}\$ is reported as **below error threshold (no conclusion)**.

## 1. Pointe-aux-Loups (Sand Nourishment, Route 199, 2023)

- **Site Role:** Intervention (sectors F0108 & F0110, NW-facing Gulf coast, azimuth 316.3°).

- **Context:** \>1 km sand nourishment from Grande Entrée channel dredging; \$37.3M CAD announced in 2023 (MTMD, Evidence Level A, accessed 2026-12-09: [<u>https://www.quebec.ca/transports/infrastructures-projets/projets/projets-routiers/gaspesie-iles-de-la-madeleine/protection-route-199-idlm</u>](https://www.quebec.ca/transports/infrastructures-projets/projets/projets-routiers/gaspesie-iles-de-la-madeleine/protection-route-199-idlm)).

- **Pre-nourishment baseline (2022-06-07):** **194.7 m ± 11.2 m** (2018–2022 range: 191.9–210.1 m).

| **Period / Role**      | **Date (UTC)** | **Mean Distance (m)** | **Error (m)** | **\$\Delta\$ vs. Pre-2023 (2022-06-07)** | **Trend Assessment (Threshold ±15.8 m)**     | **Image Source**                                                                                                                       |
|------------------------|----------------|-----------------------|---------------|------------------------------------------|----------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------|
| Pre-work               | 2018-07-30     | 192.8                 | ±11.2         | -1.9 m                                   | Below threshold                              | [<u>S2B_20TNT_20180730_1_L2A</u>](https://earth-search.aws.element84.com/v1/collections/sentinel-2-l2a/items/S2B_20TNT_20180730_1_L2A) |
| Pre-work               | 2019-09-13     | 210.1                 | ±11.2         | +15.4 m                                  | Below threshold                              | [<u>S2B_20TNT_20190913_1_L2A</u>](https://earth-search.aws.element84.com/v1/collections/sentinel-2-l2a/items/S2B_20TNT_20190913_1_L2A) |
| Pre-work               | 2020-09-05     | 191.9                 | ±11.2         | -2.8 m                                   | Below threshold                              | [<u>S2A_20TNT_20200905_1_L2A</u>](https://earth-search.aws.element84.com/v1/collections/sentinel-2-l2a/items/S2A_20TNT_20200905_1_L2A) |
| Pre-work               | 2021-08-03     | 193.0                 | ±11.2         | -1.7 m                                   | Below threshold                              | [<u>S2B_20TNT_20210803_3_L2A</u>](https://earth-search.aws.element84.com/v1/collections/sentinel-2-l2a/items/S2B_20TNT_20210803_3_L2A) |
| **Pre-work (closest)** | **2022-06-07** | **194.7**             | **±11.2**     | **0.0 m (ref)**                          | **Reference**                                | [<u>S2A_20TNT_20220607_0_L2A</u>](https://earth-search.aws.element84.com/v1/collections/sentinel-2-l2a/items/S2A_20TNT_20220607_0_L2A) |
| Post-work (Year 0)     | 2023-09-30     | 207.2                 | ±11.2         | +12.5 m                                  | Below threshold (no conclusion)              | [<u>S2A_20TNT_20230930_1_L2A</u>](https://earth-search.aws.element84.com/v1/collections/sentinel-2-l2a/items/S2A_20TNT_20230930_1_L2A) |
| Post-work (Year +1)    | 2024-07-03     | 218.4                 | ±11.2         | **+23.7 m**                              | **Seaward advance (exceeds ±15.8 m)**        | [<u>S2A_20TNT_20240703_0_L2A</u>](https://earth-search.aws.element84.com/v1/collections/sentinel-2-l2a/items/S2A_20TNT_20240703_0_L2A) |
| Post-work (Year +2)    | 2025-08-12     | 184.7                 | ±11.2         | -10.0 m (**-33.7 m vs 2024**)            | **Retreat from 2024 peak (exceeds ±15.8 m)** | [<u>S2B_20TNT_20250812_0_L2A</u>](https://earth-search.aws.element84.com/v1/collections/sentinel-2-l2a/items/S2B_20TNT_20250812_0_L2A) |
| Post-work (Year +3)    | 2026-09-24     | 183.4                 | ±11.2         | -11.3 m (-35.0 m vs 2024)                | Below threshold vs 2022; retreat vs 2024     | [<u>S2C_20TNT_20260924_0_L2A</u>](https://earth-search.aws.element84.com/v1/collections/sentinel-2-l2a/items/S2C_20TNT_20260924_0_L2A) |

## 2. La Grave (Gravel Nourishment, 2021–2022)

- **Site Role:** Intervention (640 m tombolo, azimuth 13.3°).

- **Context:** 37,800 m³ coastal gravel placed over 640 m (budget \$7.4M CAD), completed 2022-06-22 (Municipalité des Îles-de-la-Madeleine, Evidence Level B, accessed 2026-12-09: [<u>https://www.muniles.ca/actualites/les-travaux-de-recharge-de-plage-sur-la-grave-sont-termines/</u>](https://www.muniles.ca/actualites/les-travaux-de-recharge-de-plage-sur-la-grave-sont-termines/)).

- **Note:** Transect La_Grave_T5 intersects an adjacent harbor/basin pixel in 2024 and 2026 (108.3 m); therefore, T1–T4 mean is shown alongside the 5-transect mean.

| **Period / Role**          | **Date (UTC)** | **Mean T1–T5 (m)** | **Mean T1–T4 (m)** | **Error (m)** | **\$\Delta\$ T1–T4 vs. 2020-09-05** | **Trend Assessment (Threshold ±15.8 m)**     | **Image Source**                                                                                                                       |
|----------------------------|----------------|--------------------|--------------------|---------------|-------------------------------------|----------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------|
| Pre-work                   | 2018-07-30     | 231.7              | 239.6              | ±11.2         | -0.2 m                              | Below threshold                              | [<u>S2B_20TNT_20180730_1_L2A</u>](https://earth-search.aws.element84.com/v1/collections/sentinel-2-l2a/items/S2B_20TNT_20180730_1_L2A) |
| Pre-work                   | 2019-09-13     | 231.5              | 237.1              | ±11.2         | -2.7 m                              | Below threshold                              | [<u>S2B_20TNT_20190913_1_L2A</u>](https://earth-search.aws.element84.com/v1/collections/sentinel-2-l2a/items/S2B_20TNT_20190913_1_L2A) |
| **Pre-work (closest)**     | **2020-09-05** | **233.7**          | **239.8**          | **±11.2**     | **0.0 m (ref)**                     | **Reference**                                | [<u>S2A_20TNT_20200905_1_L2A</u>](https://earth-search.aws.element84.com/v1/collections/sentinel-2-l2a/items/S2A_20TNT_20200905_1_L2A) |
| During construction        | 2021-08-03     | 225.6              | 229.7              | ±11.2         | -10.1 m                             | Below threshold                              | [<u>S2B_20TNT_20210803_3_L2A</u>](https://earth-search.aws.element84.com/v1/collections/sentinel-2-l2a/items/S2B_20TNT_20210803_3_L2A) |
| **Completion (June 2022)** | **2022-06-07** | **254.3**          | **260.3**          | **±11.2**     | **+20.5 m**                         | **Seaward advance (exceeds ±15.8 m)**        | [<u>S2A_20TNT_20220607_0_L2A</u>](https://earth-search.aws.element84.com/v1/collections/sentinel-2-l2a/items/S2A_20TNT_20220607_0_L2A) |
| Post-work (Year +1)        | 2023-09-30     | 230.0              | 237.5              | ±11.2         | -2.3 m (-22.8 m vs 2022)            | **Retreat from 2022 peak**; back to pre-work | [<u>S2A_20TNT_20230930_1_L2A</u>](https://earth-search.aws.element84.com/v1/collections/sentinel-2-l2a/items/S2A_20TNT_20230930_1_L2A) |
| Post-work (Year +2)        | 2024-07-03     | 203.6              | 227.4              | ±11.2         | -12.4 m (-32.9 m vs 2022)           | Below threshold vs 2020; retreat vs 2022     | [<u>S2A_20TNT_20240703_0_L2A</u>](https://earth-search.aws.element84.com/v1/collections/sentinel-2-l2a/items/S2A_20TNT_20240703_0_L2A) |
| Post-work (Year +3)        | 2025-08-12     | 219.8              | 227.3              | ±11.2         | -12.5 m (-33.0 m vs 2022)           | Below threshold vs 2020; retreat vs 2022     | [<u>S2B_20TNT_20250812_0_L2A</u>](https://earth-search.aws.element84.com/v1/collections/sentinel-2-l2a/items/S2B_20TNT_20250812_0_L2A) |
| Post-work (Year +4)        | 2026-09-24     | 211.8              | 237.7              | ±11.2         | -2.1 m (-22.6 m vs 2022)            | Below threshold vs 2020; retreat vs 2022     | [<u>S2C_20TNT_20260924_0_L2A</u>](https://earth-search.aws.element84.com/v1/collections/sentinel-2-l2a/items/S2C_20TNT_20260924_0_L2A) |

## 3. Control Beaches (No Intervention, Same Method)

### 3A. Dune du Nord Control (Dune_du_Nord_CTRL — NW Gulf Exposure, Azimuth 317.3°)

Matches **Pointe-aux-Loups** (316.3°).

- 2018-07-30: **249.7 m** \| 2019-09-13: **238.4 m** \| 2020-09-05: **228.3 m** \| 2021-08-03: **241.2 m** \| 2022-06-07: **234.1 m** \| 2023-09-30: **221.8 m** \| 2024-07-03: **223.9 m** \| 2025-08-12: **233.9 m** \| 2026-09-24: **236.1 m** (±11.2 m each).

- **Key Comparison:** Between 2022-06-07 and 2024-07-03, Dune_du_Nord_CTRL shifted **-10.2 m** (below ±15.8 m threshold), whereas Pointe-aux-Loups advanced **+23.7 m** (above threshold), followed by **-33.7 m** retreat by 2025-08-12 while the control remained stable (+10.0 m, below threshold).

### 3B. Dune du Sud Control (Dune_du_Sud_CTRL — E/SE Exposure, Azimuth 108.4°)

Matches eastern/Baie de Plaisance exposure (**Cap-aux-Meules**, **La Martinique**, **La Grave**).

- 2018-07-30: **182.4 m** \| 2019-09-13: **189.1 m** \| 2020-09-05: **180.5 m** \| 2021-08-03: **191.5 m** \| 2022-06-07: **199.3 m** \| 2023-09-30: **193.1 m** \| 2024-07-03: **197.6 m** \| 2025-08-12: **190.8 m** \| 2026-09-24: **213.9 m** (±11.2 m each).

- **Key Comparison:** Between 2020 and 2025, Dune_du_Sud_CTRL varied within ±10.3 m year-to-year (below threshold), contrasting with the sharp 2022 nourishment advance (+20.5 m) and 2023–2025 retreat (-22.8 to -33.0 m) observed at La_Grave.

## 4. Cap-aux-Meules (Gravel on Sandstone Core, 2022) & La Martinique (Pre-2026 Baseline)

- **Cap-aux-Meules (azimuth 62.1°):** Automated 10 m NDWI = 0 waterline extraction produced discontinuous/noisy crossings across transects (73.8 m to 242.7 m; multiple NaNs in 2019–2022 and 2026) due to adjacent port seawalls, riprap, cliff shadows, and urban pavement. **Result: Inconclusive at 10 m Sentinel-2 resolution** (see lacunes.md — requires 0.20 m Québec orthophotos or RTK-DGPS surveys).

- **La Martinique (azimuth 64.5°, Route 199 ~2 km planned autumn 2026):** Pre-construction baseline measurements on NDWI = 0 show **198.0 m** (2018), **192.2 m** (2019), **196.6 m** (2023), **194.1 m** (2024), and **192.1 m** (2025) (±11.2 m each). Net change 2019–2025 is **-0.1 m** (below ±15.8 m threshold; no significant change detected at 10 m resolution prior to autumn 2026 works).
