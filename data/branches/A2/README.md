# Branch A2 — Reproducible Methodology & Provenance (README.md)

- **Date:** 2026-12-09

- **Branch:** A2

- **Task:** Inventory dated imagery sources for Îles-de-la-Madeleine and measure shoreline evolution before/after beach nourishment vs. unnourished control beaches.

## 1. Files in Iles_A2/

- L2_sources_images.csv: Inventory of 11 imagery and coastal monitoring sources (coverage, resolution, dates, license, access URL, evidence level, date accessed).

- L2_transects.csv: 30 perpendicular coastal transects (5 per site × 6 sites, 25 m along-shore spacing, 400 m length: 200 m landward to 200 m seaward in WGS84 and EPSG:32620).

- L2_mesures.csv: 469 individual transect measurements across 9 annual Sentinel-2 L2A dates (2018-07-30 to 2026-09-24), with separate waterline_NDWI0 and vegline_NDVI020 indicators and explicit error estimates.

- L2_avant_apres.md: Site-by-site before/after tables and trend assessments against the ±15.8 m RSS threshold.

- lacunes.md: Gaps register (Rule 1 & Rule 8).

- conflits.md: Source conflicts register (Rule 5).

- synthese.md: Two-page synthesis of findings.

## 2. Reproducible Measurement Method

1.  **Imagery Selection:** Earth Search AWS STAC (https://earth-search.aws.element84.com/v1) was queried for sentinel-2-l2a scenes on tile MGRS-20TNT (EPSG:32620, 10 m bands B03 Green, B04 Red, B08 NIR) between June and October for each year 2018–2026 with \< 5% cloud cover. Selected scenes all have 0.00%–0.01% cloud cover.

2.  **Transect Placement:** On the reference scene (S2A_20TNT_20240703_0_L2A), NDWI = (B03 - B08) / (B03 + B08) was smoothed (\$\sigma = 1.5\$ px) to locate the NDWI = 0 shoreline and its seaward unit normal at each site's coordinates. Five transects were placed at -50, -25, 0, +25, +50 m along the shore tangent, each running 200 m landward (d = 0 m baseline) to 200 m seaward (d = 400 m).

3.  **Sub-pixel Shoreline Extraction:** Along each transect (1 m sampling step), waterline_NDWI0 is the first land-to-water zero-crossing (NDWI = 0) between d = 50 m and d = 400 m, linearly interpolated between adjacent 1 m samples. vegline_NDVI020 is the seaward-most crossing of NDVI = (B08 - B04) / (B08 + B04) = 0.20 landward of the waterline. Indicators are never mixed within a series.

4.  **Error Propagation:**

    - Georeferencing (\$\sigma\_{\text{georef}}\$): 5.0 m (Sentinel-2 L2A nominal).

    - Measurement + microtidal stage (\$\sigma\_{\text{meas}}\$): 10.0 m for waterline_NDWI0; 7.1 m for vegline_NDVI020.

    - Single-date RSS error: \$\sqrt{5.0^2 + 10.0^2} = 11.2\text{ m}\$ (waterline_NDWI0); \$\sqrt{5.0^2 + 7.1^2} = 8.7\text{ m}\$ (vegline_NDVI020).

    - Two-date change threshold (\$\sqrt{2} \cdot \sigma\_{\text{total}}\$): **±15.8 m** (waterline_NDWI0); **±12.3 m** (vegline_NDVI020). Any \$\|\Delta\|\$ below threshold is reported as inconclusive.
