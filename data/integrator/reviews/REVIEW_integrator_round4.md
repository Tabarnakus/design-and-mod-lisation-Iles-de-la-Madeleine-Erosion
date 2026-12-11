# Integrator review — round 4 (2026-12-10, ~15:15 UTC)

## A0 v0.3 (exploratory model, 2,016 runs, 1,062 valid, 21 tests)
Results: placing in the reach beats placing just updrift in every valid pair, at every scale; one Grande-Entrée campaign placed at once in the reach beats the same volume spread over 30 years on time-mean protection in 75–81% of valid pairs; stockpiling harbour sand is worse than annual placement in every valid pair.

Integrator assessment:
1. **H1 (large updrift feeder) is refuted within this model — and largely by construction.** The climate is a fixed-angle mix (25° / 60°). In one-line (Pelnard-Considère) physics under such a climate, a uniform drift has no divergence; a placed bulge spreads by diffusion and does not migrate downdrift as a unit. An updrift placement therefore cannot outperform an in-reach one unless drift is blocked or strongly asymmetric (headland, groyne, inlet) or nonlinear high-angle effects dominate — both outside the valid region. State this in v0.2 as a theory-level result, not only an empirical one.
2. **Conflict C-A0-1 is the most important open item.** The model predicts a detectable advance (> 12.3 m) after a 110,000 m³ in-reach placement in 6 of 8 combinations; A2 sees none at Pointe-aux-Loups. Until resolved, all protection numbers are probably optimistic. Candidate causes: placed sand went into tubes/dune core rather than the active beach (≈19,000 t in tubes; 216,000 t whole project), placement dates vs scene dates, cross-shore losses not represented (CFIM: sand migrated faster than expected), background retreat or active depth too low.
3. Validity: ~47% of runs invalid (anti-diffusive). Valid pairs lean toward higher drift rates; results do not cover low-drift or high-angle (s = 0.5) conditions; end hotspots unassessed.
4. Good practice: predictions frozen with hashes before data; stockpile bug found, fixed, regression-tested; grid refinement checked.

## A1 v0.2
- Works register (36) and source catalogue S01–S78 exported as CSV; missing URLs repaired.
- **S74 confirmed by integrator** (Treasury ATI 2025-26-91766, project 926): 40.5 M$ total, 40.5 M$ Québec, 0 partner; initially 48.1 M$, reduced by 7.6 M$ (Feb 2024); planning authorization Mar 2022, realization Mar 2023, in service July 2024.
- Actual-spend evidence (municipal invoice disclosures, level B, NV): La Grave 5,790,345.60 $ (six 2021–22 invoice lines); Cap-aux-Meules 10,785,236.98 $ (2022); aerated ponds 1,228,341.92 $; Gros-Cap 3,961,814.22 $. These are invoiced amounts for scopes and periods, not closeouts.
- Route 199 road sand (GHD 2016, B, ministry staff communication, NV): ~5,000 t (2,500 m³) per year recovered from road shoulders and reused at Dune du Nord. Year-by-segment: introuvable. Implied ratios 2.0 and 1.6 t/m³ not used.

## Spot-check coverage added this round
A1: S74 (V). Running total in spotcheck_log.csv.
