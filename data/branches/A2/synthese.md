# Synthesis — Branch A2: Dated Imagery Shoreline Measurements (Îles-de-la-Madeleine)

- **Date:** 2026-12-09 · **Branch:** A2

- **Scope:** Inventory of imagery sources (L2_sources_images.csv) and reproducible 2018–2026 shoreline measurements (L2_transects.csv, L2_mesures.csv, L2_avant_apres.md) across four intervention sites and two unnourished control beaches.

## 1. Imagery Sources Available

Eleven imagery and coastal-monitoring sources were catalogued (Evidence Levels A–C). For direct, reproducible, multi-date measurement across 2018–2026, **Sentinel-2 L2A (10 m, Copernicus Open Access)** provided 9 cloud-free (0.00%–0.01% cloud) summer/early-autumn scenes (2018-07-30 to 2026-09-24) on tile 20TNT. **Landsat C2 L2 (30 m, 1982–2026)** and **MRNF 1.0 m LiDAR DEMs (2018, 12 sheets 11N..., CC-BY 4.0)** are also directly accessible. Sub-meter **Québec orthophotos (0.08–0.50 m, CC-BY 4.0)** exist on Données Québec / Forêt ouverte, but the bulk GPKG index returned HTTP 503 on 2026-12-09 (logged in lacunes.md). Commercial **PlanetScope (3.7 m)** is not freely accessible at 47.4°N.

## 2. Before / After Findings (Threshold: ±15.8 m RSS Error)

Using a consistent waterline_NDWI0 indicator across 30 perpendicular transects (5 per site, 25 m spacing), every single-date measurement carries a conservative RSS error of **±11.2 m** (\$\sigma\_{\text{georef}} = 5.0\text{ m}\$, \$\sigma\_{\text{meas+tide}} = 10.0\text{ m}\$), yielding a **±15.8 m** two-date change detection threshold:

1.  **Pointe-aux-Loups (2023 sand nourishment, NW Gulf, 316.3°):**

    - Pre-work baseline (2022-06-07): **194.7 m**.

    - Post-work: **207.2 m** (2023-09-30, +12.5 m, below threshold), peaking at **218.4 m** (2024-07-03, **+23.7 m**, exceeds threshold), then retreating to **184.7 m** (2025-08-12, **-33.7 m** vs. 2024) and **183.4 m** (2026-09-24).

    - **Control 1 (Dune_du_Nord_CTRL, NW Gulf, 317.3°):** Remained within **221.8–236.1 m** from 2020–2026 (all year-to-year shifts ≤12.9 m, below ±15.8 m), confirming that the 2024 advance and 2025 retreat at Pointe-aux-Loups are not mirrored on the unnourished NW control beach.

2.  **La Grave (2021–2022 gravel nourishment, 13.3°):**

    - Pre-work (2020-09-05, T1–T4): **239.8 m**.

    - Completion (2022-06-07, T1–T4): **260.3 m** (**+20.5 m**, exceeds threshold).

    - Post-work (2023-09-30 to 2026-09-24, T1–T4): **227.3–237.7 m** (**-22.6 to -33.0 m** from the 2022 peak, returning near the pre-work baseline).

    - **Control 2 (Dune_du_Sud_CTRL, E/SE, 108.4°):** Stable within **180.5–199.3 m** from 2018–2025 (below threshold), with a +23.1 m shift in 2026-09-24.

3.  **Cap-aux-Meules & La Martinique:**

    - **Cap-aux-Meules (2022):** Inconclusive at 10 m Sentinel-2 resolution due to port/cliff/urban interference in NDWI = 0.

    - **La Martinique (pre-autumn 2026):** Stable baseline (192.1–198.0 m across 2018–2025, net change -0.1 m, below threshold).

## 3. Implications for Modeling

At 10 m satellite resolution, both **Pointe-aux-Loups** (sand) and **La Grave** (gravel) show measurable seaward advance (\> +20 m) immediately following placement, followed by **retreat of 22–34 m back toward pre-work positions within 1–3 years**. However, sub-16 m shifts, dry beach width changes, and urban/cliff sites (Cap-aux-Meules) fall below Sentinel-2's detection limit and require 0.20 m Québec orthophotos and RTK-DGPS profiles.
