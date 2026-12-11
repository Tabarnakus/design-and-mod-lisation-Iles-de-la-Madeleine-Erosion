# Before / After Coastal Nourishment Measurements — Round 2 (Branch A2)

- **Date:** 2026-12-10

- **Branch:** A2

- **Imagery Series:** Sentinel-2 L2A (10 m, EPSG:32620, tile 20TNT, 0.00%–0.01% cloud cover, Earth Search AWS STAC, Evidence Level A, accessed 2026-12-09/10). Exact STAC UTC timestamps are recorded in L2_mesures.csv.

- **Tide Correction:** CHS Cap-aux-Meules tide gauge (01970, Evidence Level A, IWLS API) observed (wlo, 2019–2026) and predicted (wlp, 2018-07-30 fallback) water levels at each scene's exact STAC timestamp, normalized to the 9-scene mean (0.925 m Chart Datum) using each site's 2018 MRNF 1.0 m LiDAR foreshore slope (\$\tan\beta\$, 0.2 m \<= z \<= 1.2 m, CC-BY 4.0, Evidence Level A).

- **Indicators (kept strictly separate):** waterline_NDWI0 (tide-corrected) and vegline_NDVI020 (NDVI = 0.20, not tide-corrected).

- **Error Budget & Sampling Independence:**

  - Single-date RSS error: **±8.7 m** (\$\sigma\_{\text{georef}} = 5.0\text{ m}\$, \$\sigma\_{\text{meas+residual}} = 7.1\text{ m}\$).

  - Two-date change threshold (\$\sqrt{2} \times 8.7\text{ m}\$): **±12.3 m**. Any \$\|\Delta\| \le 12.3\text{ m}\$ is reported as **below error threshold (no conclusion)**.

  - **Non-independence:** Adjacent 50 m transects sampled on 10 m-pixel imagery are **not statistically independent**; therefore, uncertainty is NOT reduced by \$1/\sqrt{n}\$.

  - **Volume rule:** Waterline shift \$\neq\$ sand volume. No sediment volumes are estimated from imagery.

## 1. Pointe-aux-Loups — Sector F0110 (Golfe Nord) & Sector F0108 (Golfe Sud)

### Documented Placement Dates & Attribution (MTMD / REE Dossiers 3211-02-298 & 3211-02-322)

- **Sector F0110 (30 transects, 1,450 m span @ 50 m, azimuth 319.0°, LiDAR \$\tan\beta = 0.0610\$ \[1:16.4\]):**

  - **2019–2020:** Beach nourishment documented in WSP (2020) *Recharge de plage, secteur F0110, Pointe-aux-Loups* (cited in REE 3211-02-298-5.pdf, p. 38, Evidence Level A).

  - **2023-07-15 to 2023-09-23:** Sand nourishment from Grande Entrée channel dredging between chainages 13+655 and 15+110 (1,455 m) (Transport Canada / MTMD notice TC-NWAR-1-2e2d9b2b-6507-ed11-82e5-000d3af3713f, Evidence Level A).

- **Sector F0108 (25 transects, 1,200 m span @ 50 m, azimuth 315.3°, LiDAR \$\tan\beta = 0.0491\$ \[1:20.4\]):**

  - **2024 (3 maintenance placements, 14,399 t total):** *"Fait (3 entretiens en 2024)"* under Decree 1661-2023 / authorization 3216-02-086 (REE 3211-02-322-31.pdf, Tableau 6-1, p. 11, Evidence Level A; exact day-month dates unpublished).

- **Unattributed:** Any shoreline change outside the documented placement windows above is labeled **unattributed**.

| **Site / Sector**      | **Period**              | **Attribution**                           | **n** | **Mean \$\Delta\$ Waterline (m)** | **Alongshore Area \$\Delta\$ (\$\text{m}^2\$)** | **Threshold (±12.3 m)** | **Mean \$\Delta\$ Vegline NDVI020 (m)** |
|------------------------|-------------------------|-------------------------------------------|-------|-----------------------------------|-------------------------------------------------|-------------------------|-----------------------------------------|
| Pointe-aux-Loups_F0110 | 2022-06-07 → 2023-09-30 | **Attributed (Jul–Sep 2023 placement)**   | 30    | +7.7                              | +11,615                                         | Below threshold         | +5.7                                    |
| Pointe-aux-Loups_F0110 | 2023-09-30 → 2024-07-03 | **Unattributed**                          | 30    | -8.7                              | -13,025                                         | Below threshold         | -1.1                                    |
| Pointe-aux-Loups_F0110 | 2023-09-30 → 2025-08-12 | **Unattributed**                          | 30    | -8.9                              | -13,315                                         | Below threshold         | -0.5                                    |
| Pointe-aux-Loups_F0110 | 2023-09-30 → 2026-09-24 | **Unattributed**                          | 30    | **-15.5**                         | **-23,235**                                     | **Exceeds ±12.3 m**     | +3.9                                    |
| Pointe-aux-Loups_F0110 | 2022-06-07 → 2026-09-24 | Net (2023 placement + unattributed)       | 30    | -7.7                              | -11,620                                         | Below threshold         | +9.6 (2018→2026: -0.5 m)                |
| Pointe-aux-Loups_F0108 | 2023-09-30 → 2024-07-03 | **Unattributed** (2024 dates unpublished) | 25    | **-14.2**                         | **-17,740**                                     | **Exceeds ±12.3 m**     | -2.7                                    |
| Pointe-aux-Loups_F0108 | 2023-09-30 → 2025-08-12 | Post-2024 maintenance                     | 25    | -10.4                             | -12,990                                         | Below threshold         | +0.3                                    |
| Pointe-aux-Loups_F0108 | 2022-06-07 → 2026-09-24 | Net                                       | 25    | -11.5                             | -14,430                                         | Below threshold         | +13.0 (2018→2026: -8.2 m)               |
| Dune_du_Nord_CTRL      | 2022-06-07 → 2023-09-30 | Control (NW Gulf, az 317.3°)              | 21    | +0.0                              | +10                                             | Below threshold         | —                                       |
| Dune_du_Nord_CTRL      | 2023-09-30 → 2026-09-24 | Control (NW Gulf, az 317.3°)              | 21    | **-16.0**                         | **-16,830**                                     | **Exceeds ±12.3 m**     | —                                       |
| Dune_du_Nord_CTRL      | 2022-06-07 → 2026-09-24 | Control net (2018→2026 vegline)           | 21    | **-16.0**                         | **-16,820**                                     | **Exceeds ±12.3 m**     | 2018→2026: **+37.6 m**                  |

**Interpretation:** After tide correction, Pointe-aux-Loups_F0110 shows a modest +7.7 m (+11,615 m²) post-2023 advance (below ±12.3 m) followed by -15.5 m (-23,235 m²) unattributed retreat by 2026-09-24—a magnitude identical to the unnourished Dune_du_Nord_CTRL (-16.0 m over 2023–2026).

## 2. La Grave (Gravel Nourishment, 2021–2022) & Azimuth-Matched Control (Sandy_Hook_N_CTRL)

- **La Grave (13–14 transects, 650 m span @ 50 m, azimuth 7.8°, LiDAR \$\tan\beta = 0.1105\$ \[1:9.0\]):** 37,800 m³ gravel over 640 m, completed 2022-06-22 (Municipalité des Îles-de-la-Madeleine, Evidence Level B).

- **Control (Sandy_Hook_N_CTRL, 6–7 valid transects on spit tip, azimuth 0.3°, LiDAR \$\tan\beta = 0.0238\$ \[1:42.1\]):** Unnourished N-facing sand spit in Baie de Plaisance (within 7.5° of La Grave's 7.8° azimuth; Dune_du_Sud_CTRL at 103.4° is **not** used as La Grave's control). Caveat: Sandy_Hook_N_CTRL is a gentler sand spit (1:42.1) rather than a steep gravel tombolo (1:9.0), and only 6–7 transects intersect land cleanly.

| **Site**          | **Period**              | **Attribution**                        | **n** | **Mean \$\Delta\$ Waterline (m)** | **Alongshore Area \$\Delta\$ (\$\text{m}^2\$)** | **Threshold (±12.3 m)** | **Mean \$\Delta\$ Vegline NDVI020 (m)** |
|-------------------|-------------------------|----------------------------------------|-------|-----------------------------------|-------------------------------------------------|-------------------------|-----------------------------------------|
| La_Grave          | 2020-09-05 → 2022-06-07 | **Attributed (2021–2022 placement)**   | 13    | +10.4                             | +6,785                                          | Below threshold         | +2.1                                    |
| La_Grave          | 2021-08-03 → 2022-06-07 | **Attributed (2021–2022 placement)**   | 13    | **+23.3**                         | **+15,165**                                     | **Exceeds ±12.3 m**     | -4.9                                    |
| La_Grave          | 2022-06-07 → 2023-09-30 | **Unattributed**                       | 13    | -2.8                              | -1,815                                          | Below threshold         | -0.1                                    |
| La_Grave          | 2022-06-07 → 2025-08-12 | **Unattributed**                       | 12    | **-20.6**                         | **-12,345**                                     | **Exceeds ±12.3 m**     | -7.4                                    |
| La_Grave          | 2020-09-05 → 2026-09-24 | Net (2020 pre-work → 2026)             | 13    | +4.0                              | +2,615                                          | Below threshold         | +4.0 (2018→2026: **+15.1 m**)           |
| Sandy_Hook_N_CTRL | 2020-09-05 → 2022-06-07 | Control (N Baie de Plaisance, az 0.3°) | 7     | -7.6                              | -2,660                                          | Below threshold         | -3.1                                    |
| Sandy_Hook_N_CTRL | 2020-09-05 → 2026-09-24 | Control net (2018→2026 vegline)        | 6     | **+23.5**                         | +7,040                                          | **Exceeds ±12.3 m**     | 2018→2026: +0.2 m                       |

## 3. La Martinique (F0103), Dune du Sud Control & Cap-aux-Meules

- **La_Martinique_F0103 (28–29 transects, 1,400 m @ 50 m, azimuth 129.0°, LiDAR \$\tan\beta = 0.0184\$ \[1:54.5\]):** Received **7 maintenance nourishments in 2024–2025** totaling 14,594 t prior to major 2026–2027 works (REE 3211-02-322-31.pdf, Tableau 6-1, p. 11). Net 2018-07-30 → 2026-09-24 tide-corrected waterline change is **+4.5 m** (+6,270 m², below ±12.3 m); vegline_NDVI020 shifted **+12.4 m** (+16,765 m², just above ±12.3 m).

- **Dune_du_Sud_CTRL (21 transects, 1,000 m @ 50 m, azimuth 103.4°, LiDAR \$\tan\beta = 0.0332\$ \[1:30.1\]):** After tide correction, 2025-08-12 → 2026-09-24 is **+4.6 m** (+4,810 m², below ±12.3 m), and net 2018→2026 is **+2.7 m** (+2,850 m²; vegline_NDVI020: **-0.5 m**, -555 m²).

- **Cap-aux-Meules (18 transects, 850 m @ 50 m, azimuth 62.1°, LiDAR \$\tan\beta = 0.1337\$ \[1:7.5\]):** Only 4–7 of 18 transects produced valid NDWI = 0 crossings due to port seawalls, riprap, and cliff shadows. **Result: Inconclusive at 10 m Sentinel-2 resolution** (see lacunes.md).
