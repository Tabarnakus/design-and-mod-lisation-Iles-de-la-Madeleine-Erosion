# Integrator review — round 3 (2026-12-10, ~14:05 UTC)

## Status
| Branch | New since round 2 | Verdict |
|---|---|---|
| A1 | maintenance events + by-year table, contract evidence, conflicts C5–C7 updated | strong; C6 resolved |
| A2 | R2 set (tide-corrected, 172 transects at 50 m, 3 controls, vegline) | round-1 headline withdrawn correctly; one new issue below |
| A3 | nothing since 2026-12-09 17:30 | round-1 corrections still pending |
| A4 | MCR, cold climate, legal, dunes (filed by integrator) | partial; snippets only |
| A5 | catalogue v3 (>30 items), hype_vs_preuve updated | Coastal Assembly now level C — correction applied |

## Spot-checks
1. A1 C6: tender 6311-25-0101, winner Les Entreprises P.E.C. inc., 32,103,999.50 $ (aoquebec.ca). **Confirmed.**
2. Round-2 A2 STAC + MTMD checks still hold.

## A2 R2 — remaining issues
- Tide correction applied (CHS 01970, LiDAR slopes 0.018–0.134). Control artifact +23.1 m → +4.6 m. Good.
- New conclusion: net changes at Pointe-aux-Loups, La Grave, La Martinique all within ±12.3 m. Correct reading: "not detectable at 10 m", NOT "no change" and NOT "nourishment works".
- **Vegetation line is season-sensitive.** Scenes range from June to late September; NDVI greenness changes with phenology. Dune_du_Nord_CTRL vegline +37.6 m on an unnourished beach is a red flag. Ask A2 to restrict vegline comparisons to same-month scenes or report scene month next to each vegline value.
- F0110 sand dates "2019–2020 & Jul–Sep 2023" must be cross-referenced with A1 L1_MTMD_maintenance_events (A1 has F0110 2018 M05; 2019 PAL M08 code unverified; no F0110 entry for 2023 in the maintenance table — the 2023 work is the 37.3 M$ capital project, not maintenance).

## Key facts now usable by A0
- MTMD maintenance in tonnes, 2024–Mar 2025: F0108 14,399 t (3 ops, 2024); F0103 14,594 t (7 ops); F0124 10,313 t (2 ops, partial 2025). Tonnes only; no density applied.
- Pointe-aux-Loups cost trail: 10–25 M$ estimate (2022) → 37.3 M$ announced (2023) → 40.5 M$ authorized (Treasury doc, S74, not yet spot-checked).
