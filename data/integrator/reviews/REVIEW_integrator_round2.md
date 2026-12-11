# Integrator review — round 2 (2026-12-10)

## Status since round 1 (2026-12-09 17:48 UTC)
| Branch | New files | Status |
|---|---|---|
| A0 | none seen in this folder | other instance; waiting on Route 199 sand-removal data |
| A1 | none | round-1 corrections pending (C7 talus attribution, 32.1 M$ source) |
| A2 | 8 files (Sentinel-2 series, transects, measures, before/after, gaps, conflicts) | delivered; method gaps below |
| A3 | none | round-1 corrections pending (Bernatchez range, evidence level, Ouranos conflict) |
| A4 | none | files still only in its own chat; manual upload needed |
| A5 | none | round-1 correction pending (Coastal Assembly = level C) |
| contribution/ | Route_199_measurement_priorities.md (author unknown) | sound; see below |

## A2 spot-checks
1. STAC item S2A_20TNT_20240703_0_L2A exists: date 2024-07-03, cloud ≈0.001 %, tile bbox −62.74…−61.53 / 46.86…47.85. **Confirmed.** Minor: STAC time is 15:09:50Z; L2_mesures lists 15:19:xxZ for other dates — check timestamps are copied from STAC, not estimated.
2. MTMD Route 199 page: confirms an annual recharge programme to end-2030 at four sectors (La Martinique, Pointe-aux-Loups ×2, Grosse-Île), sand from harbour dredging, **no volumes or costs per sector**. **Confirmed.** Consequence: at Pointe-aux-Loups there is not one "before/after" event but repeated placements.

## A2 method issues (headline not yet supported)
- **No tide correction.** Waterline (NDWI=0) moves with water level; on a 1:10–1:30 beach a few decimetres of water level shift the line by metres to tens of metres. The ±10 m allowance is a guess, not a measurement. Red flag: the unnourished control Dune_du_Sud_CTRL moves +23.1 m (2025→2026), above the ±15.8 m threshold. So noise can exceed the threshold.
- **Attribution at Pointe-aux-Loups.** The +23.7 m peak is 2024-07-03, i.e. after possible 2024 placements (contribution file cites three 2024 operations attributed to F0108). Transects are not yet mapped to F0108 vs F0110.
- **Control mismatch for La Grave.** La Grave azimuth 13°, control Dune du Sud 108° (≈95° apart). Not an exposure-matched control.
- **Sampling.** 5 transects × 25 m = 100 m per site on 10 m pixels: transects are not independent and cover a small part of 640 m / >1 km works. Averaging 5 correlated transects does not reduce error.
- **Vegetation line computed but not reported** in synthesis; it is the more stable indicator and should be shown next to the waterline.

## Contribution file (author unknown)
Content is consistent with the evidence: keep shoreline position, volume and road protection separate; get post-recharge pre-fence profiles at La Martinique; freeze model predictions before validation. The F0108 2024 claim is not yet independently verified by the integrator.

## Spot-check coverage so far
A1 3/≈20 sources, A3 2, A5 1, A2 2/11, A4 0. Target ≥10 % per branch: A4 still at 0.
