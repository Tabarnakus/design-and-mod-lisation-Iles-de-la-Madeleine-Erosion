# Integrator review — round 1 (2026-12-09)

Scope: deliverables uploaded to the project Drive folder by 12:45 EST. Spot-checks of sources by the integrator (independent of A0, which builds the model). This round checked 6 sources; the 10 % target per branch is not yet reached and continues in round 2.

## Status by branch

| Branch | Status | Verdict |
|---|---|---|
| A0 (model) | Files uploaded to Iles_A0 (structure, code, tests) | Good. Bilan closes; synthetic test values declared as such. No action. |
| A1 (inventory) | Iles_A1: 36 entries, sources, costs per metre, follow-ups, conflicts | Strongest deliverable. 2 corrections below. Still in French. |
| A2 (imagery) | Iles_A2 folder empty | Not started or not uploaded. |
| A3 (natural forces) | Iles_A3 uploaded (with duplicate older files) | Two errors and one missing conflict below. Most key numbers still "not found". |
| A4 (nature-based, sand, legal) | Only a summary doc in A4; files not uploaded (its Drive connector is not linked) | Useful Bacton data. Legal framework, cold climate, dredging volumes still open. |
| A5 (tech watch) | Iles_A5 uploaded, 9 catalogue items | Improved (links now present) but covers 2 of 7 families and redefines evidence levels. |

## Spot-checks

| # | Branch | Claim | Result |
|---|---|---|---|
| 1 | A1 | La Grave: 37,800 m³, 640 m, budget 7.4 M$ (S01, municipal news 2022-06-22) | Confirmed. |
| 2 | A1 | Pointe-aux-Loups: sand migrated faster than expected, tubes partly exposed, more recharges needed (S11, CFIM 2024-12-09) | Confirmed. But the same article, as read by the integrator, places the 13,800 t autumn maintenance talus (10–15 m wide) at Pointe-aux-Loups, while A1 attributes it to La Martinique (conflict C7). Keep as unresolved conflict; re-read the article. |
| 3 | A1 | La Martinique: works started 2026-09-14, total budget 52.6 M$, about 2 km, planned comparison of exposed and covered tubes (S20) | Confirmed. The 32.1 M$ contract value is not on S20; it must rest on another source (S52?) — cite it explicitly. |
| 4 | A3 | Historical retreat −0.24 m/yr (1963–2008), by type −1.10 / −0.30 / −0.34, probable 2060 −0.66 (Bernatchez et al. 2012, p. 58, table 19) | Numbers confirmed. Two errors: (a) L3_parametres_modele uses −0.66 (a 2060 projection) as the minimum of a historical range — historical and projected values must not be mixed in one range; (b) evidence level should be B (technical report), not A. |
| 5 | A3 | Relative sea level 2100: 1.41–1.60 m, central 1.50 (Ouranos) | The source exists, but it is the high scenario (RCP8.5 median plus 65 cm from West Antarctica). Ouranos also gives 0.87 m for SSP5-8.5, and the municipality's 2024 presentation gives 0.87 m at Cap-aux-Meules in 2100. Log as conflict; do not use 1.50 m as a central value. |
| 6 | A5 | Coastal Assembly: +90 ft of beach in 6 months over 300 ft; doubled in 2 years (Fast Company, 2026-09-25) | Figures are in the article, but the article does not say who measured them. Evidence level C, not A/B. |

## Integrator correction to the briefs

The brief's "about 75,000 t" for La Grave, flagged by A1 as unverified, comes from the Québec government page "Solutions pour s'adapter à l'érosion et à la submersion côtières" (Plan pour une économie verte), which states more than 75,000 t over 640 m in 2021. It is a government web page (level A per brief), but it conflicts in kind with the municipal 37,800 m³; tonnes and m³ cannot be compared without a bulk density.
