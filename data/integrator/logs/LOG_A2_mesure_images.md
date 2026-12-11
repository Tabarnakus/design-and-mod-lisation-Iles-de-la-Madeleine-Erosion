# Log — Branche A2 (Mesurer la côte avec des images datées)

- **Date :** 2026-12-09

- **Branche :** A2

- **Document de référence :** BRIEF_A2_mesure_images.md

## Journal des actions

### 2026-12-09 — 12:03 à 12:14 (HNE)

- **Lecture et synthèse du brief :** Consultation intégrale de BRIEF_A2_mesure_images.md (mandat, contexte commun Îles-de-la-Madeleine, règles méthodologiques, livrables attendus dans Iles_A2/ et critères d'acceptation).

- **Vérification du dossier :** Repérage des briefs présents dans le dossier partagé (BRIEF_A0 à BRIEF_A5).

- **Statut des travaux :** En attente de validation pour lancer le recensement des sources d'imagerie (orthophotos du Québec, photographies aériennes historiques, Google Earth, Sentinel-2, Landsat, LiDAR Données Québec / Forêt ouverte, Planet, sources municipales et MTMD).

### 2026-12-09 — 12:28 to 13:01 (HNE)

- **Step 1 (Imagery inventory):** Created subfolder Iles_A2 and uploaded L2_sources_images.csv covering 11 sources (Québec orthophotos, 2018 MRNF 1 m LiDAR across 12 sheets, Sentinel-2 L2A 2017–2026, Landsat C2 L2 1982–2026, EODMS/NAPL, BAnQ/Geoselec, Google Earth, PlanetScope, SIGEC Web, Municipalité des Îles-de-la-Madeleine, MTMD Route 199). Noted HTTP 503 on bulk Québec orthophoto GPKG index.

- **Steps 2 & 3 (Pointe-aux-Loups, La Grave, and 2 control beaches):** Placed 30 perpendicular 25 m-spaced transects (L2_transects.csv) and extracted 469 sub-pixel Sentinel-2 L2A measurements (waterline_NDWI0 ±11.2 m single-date / ±15.8 m two-date threshold; vegline_NDVI020 ±8.7 m / ±12.3 m) across 9 cloud-free dates 2018–2026 (L2_mesures.csv). Pointe-aux-Loups advanced +23.7 m by 2024-07-03 and retreated -33.7 m by 2025-08-12; La Grave (T1–T4) advanced +20.5 m by 2022-06-07 and retreated -22.6 to -33.0 m by 2023–2026; controls (Dune_du_Nord_CTRL, Dune_du_Sud_CTRL) showed no comparable nourishment spike.

- **Step 4 (Cap-aux-Meules & La Martinique + synthesis):** Marked Cap-aux-Meules inconclusive at 10 m resolution due to port/cliff interference; established stable pre-autumn-2026 baseline at La Martinique (192.1–198.0 m). Uploaded L2_avant_apres.md, lacunes.md, conflits.md, synthese.md, and README.md individually to Iles_A2.

### 2026-12-10 — 08:38 à 08:48 (HNE)

- **Tide correction & LiDAR slopes:** Pulled CHS Cap-aux-Meules (station 01970) water levels (wlo observed 2019–2026, wlp predicted 2018-07-30) at exact STAC UTC timestamps (0.523–1.223 m CD, mean 0.925 m) and computed 2018 MRNF 1 m LiDAR foreshore slopes (tan beta = 0.0184 to 0.1337) to tide-correct all waterline_NDWI0 measurements (eliminating the Dune_du_Sud_CTRL 2025–\>2026 +23.1 m artifact, now +4.6 m).

- **Extended sampling & surface area:** Extended sampling to full work-site lengths at 50 m spacing (172 transects, 2,697 rows in L2_mesures_R2.csv), computed alongshore area changes (m²), and documented spatial non-independence and zero volume inference from imagery.

- **Contractual attribution (Pointe-aux-Loups):** Mapped Pointe-aux-Loups transects to F0108 (1,200 m; 3x maintenance 2024, 14,399 t) and F0110 (1,450 m; 2019-2020 & Jul-Sep 2023 sand, 1,455 m) from REE dossiers 3211-02-298 and 3211-02-322, labeling unattributed shifts accordingly.

- **Azimuth-matched control & vegetation line:** Added azimuth-matched control Sandy_Hook_N_CTRL (0.3 deg) for La Grave (7.8 deg) instead of Dune_du_Sud_CTRL (103.4 deg), and reported vegline_NDVI020 alongside waterline_NDWI0 in synthese_R2.md and L2_avant_apres_R2.md.

- **Deliverables upload:** Uploaded all updated Round 2 files individually into Iles_A2/ (L2_transects_R2, L2_mesures_R2, L2_avant_apres_R2.md, lacunes_R2.md, synthese_R2.md, README_R2.md).

## Prochaine étape prévue

1.  Recenser les sources d'images publiques couvrant les Îles-de-la-Madeleine (résolution, dates disponibles, licence, accès) pour amorcer L2_sources_images.csv.

## 2026-12-10 — Branch A2 v0.2 Update (Same-Month Vegetation Line, Plain CSV Exports, Post-Fiona LiDAR/Orthophotos Check, La Martinique 2026 Baseline)

**Scope & Actions Completed:**

2.  **Same-month vegetation line (vegline_NDVI020) & Dune_du_Nord_CTRL artifact re-test:** Extracted a cloud-free (0.00%–0.49% cloud) same-month **September** Sentinel-2 L2A time series (2018-09-16 through 2026-09-24) plus 2026-10-21 (0.01% cloud) via Earth Search STAC (sentinel-2-l2a, tile MGRS-20TNT, EPSG:32620, 10 m) across all 172 transects (50 m spacing, 3,009 rows in L2_mesures_R2.csv), with exact STAC UTC timestamps, CHS Cap-aux-Meules (01970) water levels, and 2018 MRNF LiDAR foreshore slopes (tan(beta)). Re-testing Dune_du_Nord_CTRL confirmed the Round 2 +37.6 m gain was a seasonal phenology artifact from comparing July (2018-07-30: 137.2 m) against September (2026-09-24: 175.0 m); in the same-month September series, Dune_du_Nord_CTRL vegline_NDVI020 moved from 179.4 m (2018-09-16) to 175.0 m (2026-09-24), a net -4.4 m shift (not significant below the ±12.3 m two-date RSS error threshold).

3.  **Plain CSV exports:** Uploaded L2_transects_R2.csv ([<u>https://drive.google.com/file/d/1RZiIRm0Kfj7jDhh_iJlmmr7wLK\_-xKsH/view?usp=drivesdk</u>](https://drive.google.com/file/d/1RZiIRm0Kfj7jDhh_iJlmmr7wLK_-xKsH/view?usp=drivesdk)) and L2_mesures_R2.csv ([<u>https://drive.google.com/file/d/1Lb5u0S8slBBvZdEodDHuEHh4INrhSLFo/view?usp=drivesdk</u>](https://drive.google.com/file/d/1Lb5u0S8slBBvZdEodDHuEHh4INrhSLFo/view?usp=drivesdk)) as plain text/csv files (not Google Sheets) into Iles_A2.

4.  **Post-Fiona LiDAR (2022–2023) and sub-metre orthophotos check:** Queried NRCan HRDEM / CanElevation STAC ([<u>https://datacube.services.geo.ca/stac/api/search</u>](https://datacube.services.geo.ca/stac/api/search)) at Pointe-aux-Loups (F0108/F0110) and La Martinique (F0103). Confirmed **no open 2022–2023 post-Fiona LiDAR** covers these sites; latest open LiDAR flights are 2018 MRNF 1.0 m ([<u>https://www.donneesquebec.ca/recherche/dataset/produits-derives-de-base-du-lidar</u>](https://www.donneesquebec.ca/recherche/dataset/produits-derives-de-base-du-lidar), EPSG:2946, CGVD2013, CC-BY 4.0) and QC-600019_30_IlesDeLaMadeleine_MTM4_2019-1m (2019-06-08T12:00:00Z, EPSG:2946, CGVD2013). Sub-metre Québec orthophotos (0.08–0.50 m, EPSG:2946, CC-BY 4.0) are hosted on the interactive portal [<u>https://imagerie-telechargement.portailcartographique.gouv.qc.ca/</u>](https://imagerie-telechargement.portailcartographique.gouv.qc.ca/) ([<u>https://www.donneesquebec.ca/recherche/dataset/imagerie-orthorectifiee-du-quebec</u>](https://www.donneesquebec.ca/recherche/dataset/imagerie-orthorectifiee-du-quebec)); automated index downloads (Index_Imagerie_orthorectifiee_GPKG.zip HTTP 503 and WFS HTTP 400) were unavailable and logged in lacunes_v02.md.

5.  **La Martinique (F0103) 2026 baseline:** Recorded the latest cloud-free 2026 Sentinel-2 scenes (2026-09-24T15:19:44.432000Z, waterline_NDWI0 = 251.8 m, vegline_NDVI020 = 229.4 m; and 2026-10-21T15:09:46.732000Z, waterline_NDWI0 = 246.0 m, vegline_NDVI020 = 227.0 m). Local reporting ([<u>https://cfim.ca/dernieres-nouvelles/page/11/</u>](https://cfim.ca/dernieres-nouvelles/page/11/), 2026-08-20) noted major MTMD construction underway at La Martinique, but exact 2026 recharge completion and sand-fence installation dates remain unpublished; logged in lacunes_v02.md.

**Deliverables Uploaded to Iles_A2:**

- [<u>L2_transects_R2.csv</u>](https://drive.google.com/file/d/1RZiIRm0Kfj7jDhh_iJlmmr7wLK_-xKsH/view?usp=drivesdk) (plain CSV, 172 transects)

- [<u>L2_mesures_R2.csv</u>](https://drive.google.com/file/d/1Lb5u0S8slBBvZdEodDHuEHh4INrhSLFo/view?usp=drivesdk) (plain CSV, 3,009 rows)

- [<u>L2_avant_apres_v02.md</u>](https://docs.google.com/document/d/19tj_7ZNqE_dj0O6YQadlhcJRZH3IKev9fRNR_DNjSww/edit?usp=drivesdk&ouid=102308191085784407705)

- [<u>lacunes_v02.md</u>](https://docs.google.com/document/d/1bA548vGlEJuQgIRbH-MRiPLU_FOrNG5pp6c7G99wkaU/edit?usp=drivesdk&ouid=102308191085784407705)

- [<u>synthese_v02.md</u>](https://docs.google.com/document/d/1OEAjsDVBIBFPyCLBqHxqGXyLnewj-73mjaVnwHVBCJY/edit?usp=drivesdk&ouid=102308191085784407705)

- [<u>README_v02.md</u>](https://docs.google.com/document/d/10HV06osr1hl8BsYeGEtOvg1nEJod_aaQZq1MGGy7sd8/edit?usp=drivesdk&ouid=102308191085784407705)

## 2026-12-11 — Branch A2 Confirmations for A0 (Pointe-aux-Loups F0110 & F0108)

- **Confirmation 1 (F0110 September series):** Verified from L2_mesures_R2.csv that the -15.5 m waterline shift in synthese_v02.md is measured from 2023-09 (2023-09-30 → 2026-09-24), not from 2022-09. Mean F0110 (n = 30) tide-corrected waterline_NDWI0 positions: 202.56 m (2022-09-25), 221.46 m (2023-09-30, +18.90 m), 205.97 m (2026-09-24, -15.50 m from 2023-09, +3.40 m net from 2022-09). Corresponding vegline_NDVI020 means: 163.17 m (2022-09-25), 162.58 m (2023-09-30), 166.53 m (2026-09-24).

- **Confirmation 2 (F0110 & F0108 alongshore positions and 2023 footprint):** Reported EPSG:32620 (WGS 84 / UTM zone 20N) and EPSG:4326 start/end coordinates and local alongshore chainage for Pointe-aux-Loups_F0110 (T01–T30, 1,450.0 m) and Pointe-aux-Loups_F0108 (T01–T25, 1,200.0 m, starting 178.1 m SW of F0110_T30), plus the documentary (REE 3211-02-298 / 3211-02-322-31.pdf) and empirical (2022-09 → 2023-09) footprint of the 2023 nourishment.

- **Deliverable uploaded to Iles_A2:** [<u>A2_confirmations_A0_v02.md</u>](https://drive.google.com/file/d/1kxoA80LHKnv83NNl6RoazZztWTT0Yhfm/view?usp=drivesdk) (plain Markdown).
