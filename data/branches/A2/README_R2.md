# Branch A2 — Reproducible Methodology & Provenance (README.md, Round 2)

- **Date:** 2026-12-10

- **Branch:** A2

- **Files in Iles_A2/:** L2_sources_images.csv, L2_transects.csv (172 transects @ 50 m spacing), L2_mesures.csv (2,697 rows), L2_avant_apres.md, lacunes.md, conflits.md, synthese.md.

## Reproducible Method

1.  **Imagery:** 9 cloud-free (0.00%–0.01%) Sentinel-2 L2A scenes on tile MGRS-20TNT (2018-07-30 to 2026-09-24) from Earth Search AWS STAC (EPSG:32620, 10 m bands B03, B04, B08). Exact STAC UTC timestamps are preserved verbatim.

2.  **Transects:** Full work-site lengths sampled at **50 m alongshore spacing** (400 m long: 200 m landward to 200 m seaward). Adjacent 50 m transects on 10 m-pixel imagery are **not statistically independent**.

3.  **Tide Correction:** CHS Cap-aux-Meules (01970) water levels (wlo observed; wlp predicted for 2018-07-30) retrieved from api-iwls.dfo-mpo.gc.ca within ±15 min of each STAC timestamp, normalized to the 9-scene mean (0.925 m CD) using each site's 2018 MRNF 1.0 m LiDAR foreshore slope (\$\tan\beta\$ over 0.2 m \<= z \<= 1.2 m): \$d\_{\text{corr}} = d\_{\text{raw}} + (z_t - 0.925) / \tan\beta\$.

4.  **Indicators & Error:** waterline_NDWI0 and vegline_NDVI020 are kept strictly separate. Single-date RSS error = **±8.7 m** (\$\sigma\_{\text{georef}} = 5.0\text{ m}\$, \$\sigma\_{\text{meas}} = 7.1\text{ m}\$); two-date change threshold = **±12.3 m**. Alongshore area change (\$\text{m}^2\$) is computed as \$\sum \Delta d_i \times 50\text{ m}\$. No sediment volumes are derived from imagery.
