# A0 — Frozen predictions (EXPLORATORY)

Frozen: 2026-12-10T14:14:40Z (UTC), before any held-back data is opened.
Model status: **exploratory**. Not calibrated: no measured volumes, no wave-direction climate and no drift rates per cell are available (integrator handoff 2026-12-10).

## File hashes at freeze (SHA-256)
| File | SHA-256 |
|---|---|
| code/bilan_sable.py | d8ed38771538ab57388ae1ca894d3ced68fbbcb594fff9ec463ef69647978005 |
| code/experiment_equal_volume.py | 982d123b4df720a5f01dfe3cd766b9a862a4c56a72dcc4f89758d750e4e262b2 |
| tests/test_bilan_sable.py | 8cdbae2982bfad6c668f29d4fcbe3667d5ac04d4cb8abc06e9696eeb486179c0 |
| tests/test_experiment.py | f9688b2ac9478f52808be88a0f33cd1e9dcbefd45c51a8631c42470119c06313 |
| results/A0_runs.csv | e79354b3a2253b77ed187bf7336ba6c5d894f615928227aaf166b2ca401c9f8c |
| results/A0_grid_refinement.csv | 571d7382cb15285cb70386ee578f7f58dfbd4fad96c1a28ea1db26455f2fe194 |
| results/A0_sea_level_2056.csv | 8ae802cecee6e24221972b44868036d876f15dce8ac8a9dbf5fbdce6e63a90ab |
| results/A0_cost_labels.csv | bcac631d4f4a9c66fc6ac1c8085d4922ef422f60049bb21446d319f3a9932628 |

Any later change to these files must be logged, with a new hash, and must not overwrite this table.

## Conditions the predictions apply to
Low-angle waves (25° to shore normal, assumption), no ice protection, drift south → north, 110,000 m³ total, 1,000 m reach. Ranges cover the assumed sensitivity grid: Qmax 10k–300k m³/yr and D_active 6–10 m. **All values are model outputs, not measurements.**

## Predictions
**P1 — single in-reach placement (scenario S2b, closest to the 2023 Pointe-aux-Loups placement).** Fraction of the placed volume still within the 1 km reach, compared with no placement:
- year 3 (≈ 2026): 0.56 – 1.00
- year 10 (≈ 2033): 0.34 – 0.97
- year 30: 0.20 – 0.87

**P2 — no end-of-deposit hotspot under low-angle waves.** Placement-induced retreat outside the reach is 0 m (to rounding) in every valid run. If a survey shows end-of-deposit erosion that is larger than the measurement error, then high-angle waves are significant at that site and model v0 does not apply there. That would falsify the low-angle assumption, not the budget.

**P3 — ranking at equal volume (holds in all 10 valid parameter combinations).** Retained fraction in the reach at year 30 ranks as follows: repeated in-reach (S1, 0.33–0.94) > single in-reach (S2b, 0.20–0.87) > single just updrift (S2a, 0.09–0.27).

**P4 — updrift placement does not feed the reach.** Under low-angle waves, a placement just updrift (S2a) delivers at most 27 % of its volume into the reach within 30 years. Drift direction gives no meaningful advantage: in one-line theory, a nourishment spreads in both directions rather than travelling downdrift.

**P5 — detectability.** The peak shoreline advance from a single placement is 14–44 m. This is above the ±12.3 m Sentinel-2 threshold, so a single placement is detectable by A2 in its early years. The advance from repeated placements is 5–24 m, and 5 of 10 valid S1 runs stay below the threshold.

## How these will be tested
Against the pre / as-built / repeat surveys requested from MTMD and UQAR (handoff, section 9, item 1), when they become available. P1 and P2 are the primary tests.
