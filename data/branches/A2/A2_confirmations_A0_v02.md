# A2 Confirmations for A0 (Integrator) — Pointe-aux-Loups F0110 & F0108

- **Date:** 2026-12-11 · **Branch:** A2 · **Reference files:** `L2_mesures_R2.csv`, `L2_transects_R2.csv`, `synthese_v02.md`

---

## 1. Pointe-aux-Loups `F0110` September Series (`synthese_v02.md` & `L2_mesures_R2.csv`)

In `synthese_v02.md`, the **`-15.5 m`** waterline shift reported *"by 2026-09"* for `Pointe-aux-Loups_F0110` is measured from **`2023-09`** (`2023-09-30` → `2026-09-24`), **not** from `2022-09`.

Mean positions across all `n = 30` transects (`Pointe-aux-Loups_F0110_T01` to `T30`, measured seaward in metres from the landward transect origin) from `L2_mesures_R2.csv`:

| Scene Date | STAC Timestamp (UTC) | CHS `01970` Tide (m CD) | Tide Corr. (m) | `waterline_NDWI0` Raw (m) | `waterline_NDWI0` Tide-Corrected (m) | `vegline_NDVI020` (m) |
|---|---|---:|---:|---:|---:|---:|
| `2022-09-25` | `2022-09-25T15:19:50.581000Z` | `0.980` (`wlp`) | `-0.1` | `202.67` | **`202.56`** | **`163.17`** |
| `2023-09-30` | `2023-09-30T15:19:44.804000Z` | `1.223` (`wlo`) | `+3.9` | `217.58` | **`221.46`** | **`162.58`** |
| `2026-09-24` | `2026-09-24T15:19:44.432000Z` | `0.739` (`wlo`) | `-4.1` | `210.03` | **`205.97`** | **`166.53`** |

- **`2022-09` → `2023-09`:** `waterline_NDWI0` = **`+18.90 m`** (`+18.9 m` in `synthese_v02.md`, exceeds `±12.3 m`); `vegline_NDVI020` = **`-0.59 m`** (`-0.6 m`, NS).
- **`2023-09` → `2026-09`:** `waterline_NDWI0` = **`-15.50 m`** (`-15.5 m` in `synthese_v02.md`, exceeds `±12.3 m`); `vegline_NDVI020` = **`+3.95 m`** (`+3.9 m`, NS).
- **`2022-09` → `2026-09` (net):** `waterline_NDWI0` = **`+3.40 m`** (NS); `vegline_NDVI020` = **`+3.36 m`** (NS).

---

## 2. Alongshore Positions (`F0110` & `F0108`) and 2023 Placement Footprint

Both transect groups are spaced at **`50.0 m`** alongshore (`400.0 m` cross-shore length, indexed **NE → SW** from `T01`). Projected coordinates are **`EPSG:32620`** (`WGS 84 / UTM zone 20N`, metres); geographic coordinates are **`EPSG:4326`** (`WGS 84`, decimal degrees). Because open REE dossiers do not include MTMD road-chainage (`PM`) shapefiles, alongshore positions are given in local transect chainage (`0 m` at `T01`) and exact coordinates from `L2_transects_R2.csv`:

| Sector / Group | Transects | Alongshore Span (Local Chainage) | Seaward Azimuth | Start (`T01`, NE End) Landward → Seaward | End (`T30` / `T25`, SW End) Landward → Seaward |
|---|---|---:|---:|---|---|
| **`Pointe-aux-Loups_F0110`** | `30` (`T01`–`T30`) | `1,450.0 m` (`0` → `1,450 m`) | `319.0°` | `EPSG:32620`: `(601240.65, 5268097.94)` → `(600978.17, 5268399.78)`<br>`EPSG:4326`: `(47.558403, -61.654238)` → `(47.561159, -61.657657)` | `EPSG:32620`: `(600146.49, 5267146.47)` → `(599884.01, 5267448.30)`<br>`EPSG:4326`: `(47.550014, -61.668996)` → `(47.552769, -61.672414)` |
| **`Pointe-aux-Loups_F0108`** | `25` (`T01`–`T25`) | `1,200.0 m` (`0` → `1,200 m`) | `315.3°` | `EPSG:32620`: `(600014.11, 5267027.28)` → `(599732.65, 5267311.50)`<br>`EPSG:4326`: `(47.548962, -61.670782)` → `(47.551562, -61.674457)` | `EPSG:32620`: `(599161.44, 5266182.91)` → `(598879.99, 5266467.13)`<br>`EPSG:4326`: `(47.541497, -61.682301)` → `(47.544097, -61.685976)` |

- **Gap between groups:** `F0108_T01` starts **`178.1 m` SW** of `F0110_T30` (landward origins).
- **2023 placement footprint relative to `F0110` and `F0108`:**
  - **Documentary mapping (REE dossiers `3211-02-298` and `3211-02-322-31.pdf`):** MTMD's **July–September 2023** sand nourishment is assigned to sector **`F0110`** (documented project length **`1,455 m`**, matching the `1,450 m` `F0110_T01..T30` group). Sector **`F0108`** is assigned to the **2024** maintenance placements (`3x` in 2024, `14,399 t`). Exact as-built `PM` coordinates/GIS polygons for the 2023 placement are **not published** in the open REE PDFs.
  - **Empirical footprint in `L2_mesures_R2.csv` (`2022-09-25` → `2023-09-30`):** In `F0110`, `28 of 30` transects advanced by **`+12.8 m` to `+29.4 m`** (`>` `±12.3 m`), covering **`F0110_T02` through `F0110_T30` (`~1,400 m`)** (only `T01` `+5.3 m`, `T03` `+6.9 m`, and `T11` `+3.2 m` were below threshold). In `F0108`, `10 of 25` transects (`T04–T07`, `T09–T10`, `T13–T15`, `T17`, `T24–T25`) also showed `>+12.3 m` advance (`+12.5 m` to `+33.2 m`; `F0108` mean `+10.2 m`, NS), which may reflect SW littoral drift from `F0110` or unrecorded local 2023 placement; without an MTMD as-built footprint, `F0108` `2022→2023` shifts remain unattributed.
