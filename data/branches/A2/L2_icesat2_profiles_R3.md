# ICESat-2 Crossings, Beach/Dune Profiles & Nearshore Bathymetry Check — Round 3 (Branch A2)

- **Date:** 2026-12-11 · **Branch:** A2 · **Temporal Window:** 2018-10-24 to 2026-09-09
- **Products Checked:** NASA ICESat-2 `ATL03` V007 (geolocated photons, 0.7 m along-track), `ATL06` V007 (40 m segments at 20 m posting), and `ATL24` V002/V003 (`DOI 10.5067/ATLAS/ATL24.002`, coastal & nearshore bathymetry).
- **Stated Vertical Uncertainties (WGS 84 ellipsoidal height):**
  - `ATL03` V007: **`±0.05 m`** accuracy / **`±0.13 m`** (`1σ`) precision on flat, bare surfaces (Brunt et al., 2019; Neumann et al., 2019).
  - `ATL06` V007: **`±0.03 m`** accuracy / **`±0.09 m`** (`1σ`) precision on flat surfaces (two-date RSS = **`±0.13 m`** on flat bare surfaces; higher over steep dunes, vegetation, or winter snow/ice).
  - **Cross-track / non-exact-repeat caveat:** Where compared passes are on different RGTs or shifted laterally by `50–150 m` alongshore, topographic differences reflect both alongshore variability and temporal change. **No sediment volumes are inferred from single-track profiles.**

---

## 1. ICESat-2 Ground-Track Crossings Summary (`<= 250 m` from Transects)

Across the five target sites, **48 beam crossings** (`<= 250 m` from the nearest transect) were identified in `ATL03`/`ATL06` across four Reference Ground Tracks (`RGT 392, 735, 834, 1177`). The full per-beam table (`date`, `rgt`, `beam`, `is_strong_beam`, `dist_to_transect_m`, `nearest_transect_id`, `lat`, `lon`, `ATL24` CMR granule IDs) is in `L2_icesat2_crossings_R3.csv`.

| Site | Beam Crossings (`<= 250 m`) | RGTs | Date Range | Direct Intersections (`<= 10 m`) | `ATL24.002` CMR Granules |
|---|---:|---|---|---:|---:|
| `Pointe-aux-Loups_F0110` | 10 | `834, 1177` | `2018-12-14` → `2026-08-30` | 9 (`0.2–7.0 m`) | 8 |
| `Pointe-aux-Loups_F0108` | 6 | `1177` | `2021-03-11` → `2023-12-05` | 4 (`1.7–5.2 m`) | 6 |
| `Dune_du_Nord_CTRL` | 8 | `392, 1177` | `2020-10-19` → `2024-03-04` | 8 (`0.1–1.4 m`) | 8 |
| `La_Martinique_F0103` | 11 | `392, 735` | `2020-08-12` → `2026-07-09` | 8 (`0.3–2.9 m`) | 5 |
| `La_Grave` | 13 | `392, 735, 1177` | `2020-10-19` → `2025-07-11` | 5 (`1.1–7.2 m`) | 12 |

*(Note: OpenAltimetry `ATL03` also recorded `119` High/Med photons on `2024-12-02` `RGT 1177 gt2l` at `0.3 m` from `Pointe-aux-Loups_F0110_T04` where `ATL06` had no valid segment.)*

---

## 2. Beach & Dune Elevation Profiles (Before vs. After July–September 2023)

All `ATL03` elevations are binned at `10 m` cross-shore intervals along the nearest transect axis (`High + Medium + Low` confidence photons, `>= 3` photons/bin) and referenced both to the **WGS 84 ellipsoid ($h_{\text{ellip}}$)** and to the **same-beam offshore sea surface ($h_{\text{sea}}$)** to remove instantaneous tide/wave offset (`±0.13 m` single-date `ATL03` precision; `±0.18 m` two-date RSS on flat surfaces).

### 2.1 `Pointe-aux-Loups_F0110` (July–September 2023 Sand Placement Site)

- **Before (`2019-08-21`, `RGT 834 gt2r` @ `T05`, `0.0 m`):** `h_sea = -16.82 m` (`n = 253`). Beach (`0.3–3.0 m` above sea, `24` bins) mean = **`1.81 ± 0.13 m`**; Dune (`>3.0 m`, `8` bins) mean = **`4.13 ± 0.13 m`**; Dune crest peak = **`5.53 ± 0.13 m`** above sea (`h_ellip = -11.29 m` at `s = 20 m`).
- **End of placement (`2023-09-05`, `RGT 1177 gt3l` @ `T15`, `0.0 m`):** `h_sea = -16.87 m` (`n = 1,588`). Beach (`13` bins) mean = **`1.84 ± 0.13 m`**; Dune (`13` bins) mean = **`3.95 ± 0.13 m`**; Dune crest peak = **`4.98 ± 0.13 m`** above sea (`h_ellip = -11.90 m` at `s = 160 m`). *(Adjacent `gt3r` @ `T13`: beach mean = `2.18 ± 0.13 m`, crest = `5.07 ± 0.13 m`.)*
- **After (`2026-08-30`, `RGT 1177 gt1r` @ `T06`, `0.1 m`):** `h_sea = -16.99 m` (`n = 959`). Beach (`19` bins) mean = **`2.39 ± 0.13 m`**; Dune (`7` bins) mean = **`4.63 ± 0.13 m`**; Dune crest peak = **`5.59 ± 0.13 m`** above sea (`h_ellip = -11.40 m`). *(Adjacent `gt1l` @ `T08`: beach mean = `2.20 ± 0.13 m`, crest = `5.72 ± 0.13 m`.)*
- **Change (`2019-08-21` `T05` vs. `2026-08-30` `T06`, `~50 m` alongshore offset, different RGTs):** Mean beach elevation increased by **`+0.58 ± 0.18 m`** (`1.81` → `2.39 m` above sea), and dune crest peak was unchanged within error (**`+0.06 ± 0.18 m`**, `5.53` → `5.59 m`). Because the tracks cross at an oblique angle (`RGT 834` vs `1177`, `50 m` apart), this `+0.58 m` beach difference cannot be isolated from alongshore morphology.

### 2.2 `Dune_du_Nord_CTRL` (Exact Repeat Track Pair, Same Season)

- **Before (`2022-03-09`, `RGT 1177 gt1l` @ `T19`, `0.0 m`):** `h_sea = -17.41 m` (`n = 1,612`). Beach (`14` bins) mean = **`1.25 ± 0.13 m`**; Dune (`16` bins) mean = **`5.54 ± 0.13 m`**; Dune crest peak at `s = 160 m` = **`7.66 ± 0.13 m`** above sea (`h_ellip = -9.75 m`).
- **After (`2024-03-04`, `RGT 1177 gt1l` @ `T19`, `0.1 m`):** `h_sea = -17.33 m` (`n = 355`). Beach (`14` bins) mean = **`1.44 ± 0.13 m`**; Dune (`12` bins) mean = **`5.14 ± 0.13 m`**; Dune crest peak at `s = 160 m` = **`7.68 ± 0.13 m`** above sea (`h_ellip = -9.64 m`).
- **Change (`2022-03` → `2024-03`, exact repeat `RGT 1177 gt1l`):** Dune crest peak at `s = 160 m` changed by **`+0.02 ± 0.18 m`** relative to sea surface (`+0.11 m` ellipsoidal, within uncertainty); beach mean **`+0.19 ± 0.18 m`** (marginal/winter snow-ice caveat); dune mean **`-0.40 ± 0.18 m`** (`T17` `gt1r` showed `+0.40 ± 0.18 m` dune mean, reflecting winter drift/snow redistribution).

### 2.3 `La_Martinique_F0103` (Exact Repeat Track Pair, Same Month August)

- **Before (`2021-08-10`, `RGT 735 gt3r` @ `T24`, `0.1 m`):** `h_sea = -17.71 m` (`n = 281`). Beach (`13` bins) mean = **`1.61 ± 0.13 m`**; Dune (`22` bins) mean = **`4.79 ± 0.13 m`**; Dune crest peak at `s = 160 m` = **`8.50 ± 0.13 m`** above sea (`h_ellip = -9.22 m`).
- **After (`2025-08-02`, `RGT 735 gt3r` @ `T25`, `0.0 m`):** `h_sea = -17.27 m` (`n = 1,273`). Beach (`12` bins) mean = **`1.59 ± 0.13 m`**; Dune (`19` bins) mean = **`4.60 ± 0.13 m`**; Dune crest peak at `s = 170 m` = **`8.75 ± 0.13 m`** above sea (`h_ellip = -8.52 m`).
- **Change (`2021-08` → `2025-08`, exact repeat `RGT 735 gt3r`, `~50 m` alongshore shift `T24`→`T25`):** Mean beach elevation changed by **`-0.02 ± 0.18 m`** (no significant change); dune crest peak **`+0.25 ± 0.18 m`** relative to sea surface.

### 2.4 `Pointe-aux-Loups_F0108` & `La_Grave`

- **`Pointe-aux-Loups_F0108`:** Crossings exist before (`2021-03-11` `RGT 1177 gt1l/gt1r` at `T22/T19`; `2022-12-06` `gt2r` at `T25`) and after (`2023-12-05` `RGT 1177 gt3l/gt3r` at `T15/T10`), but they are **`200–600 m` apart alongshore** (no colocated before/after repeat beam).
- **`La_Grave`:** `RGT 392 gt2r` crossed `56–63 m` east of `La_Grave_T01` before (`2022-01-16`, `h_ellip = -5.67 m`) and after (`2024-01-13`, `h_ellip = -5.26 m`; `2025-07-11`, `h_ellip = -17.33 m` sea surface), outside the `650 m` gravel nourishment footprint.

---

## 3. `ATL24` Nearshore Bathymetry (`DOI 10.5067/ATLAS/ATL24.002`)

- **Official `ATL24` Access Status (`introuvable` without Earthdata credentials):** NASA CMR confirms **`194` `ATL24` V002** granules (`2018-10-24` to `2024-11-03`) and **`253` `ATL24` V003** granules (`2018-10-24` to `2024-12-02`) over Îles-de-la-Madeleine, including exact matches for `39` of our `48` crossings (granule IDs listed in `L2_icesat2_crossings_R3.csv` and `lacunes_R3.md`). However, both NSIDC Earthdata Cloud (`nsidc-cumulus-prod-protected`) and SlideRule's `atl24` API (`sliderule.slideruleearth.io`) require authenticated NASA Earthdata / OAuth tokens unavailable in this environment. Consequently, **official `ATL24` seafloor-classified depths and `ATL24`-derived nearshore bar detection are `introuvable`** (logged in `lacunes_R3.md`).
- **Exploratory Raw `ATL03` Subsurface Photon Check (Unclassified, Unrefracted):** Public OpenAltimetry `ATL03` photon clouds along `Pointe-aux-Loups_F0110` (`2023-09-05` `RGT 1177 gt3l` and `2026-08-30` `RGT 1177 gt1r`) and `La_Martinique_F0103` (`2025-08-02` `RGT 735 gt3r`) show dense `High`/`Medium` confidence subsurface photon clusters out to `s = 560–580 m` offshore down to **`-6.5 m` apparent depth** (`~ -4.9 m` approximate refraction-corrected depth using $n_w = 1.334$), including a shoaling cluster around `s = 320–360 m` (`-2.4 m` to `-2.8 m` apparent depth, `~1.8–2.1 m` corrected). Because `ATL03` does not separate true seafloor from water-column turbidity or afterpulse without `ATL24` classification, **we do not claim a post-2023 nearshore bar or deposit from raw `ATL03` alone**.
