# Magdalen Islands: restarting the sand cycle

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25101461.svg)](https://doi.org/10.5281/zenodo.25101461)
[![tests](https://github.com/Tabarnakus/design-and-mod-lisation-Iles-de-la-Madeleine-Erosion/actions/workflows/tests.yml/badge.svg)](https://github.com/Tabarnakus/design-and-mod-lisation-Iles-de-la-Madeleine-Erosion/actions/workflows/tests.yml)

An independent public audit of the beach-nourishment works on the Îles-de-la-Madeleine (Québec): an open register of the money, the sand and the measured results, plus a decision analysis built on a reproducible sand-budget model.

**Status: working paper v0.2** ([PDF](paper/Iles_de_la_Madeleine_sand_cycle_v0.2.pdf)), with the data and model release v0.2. Published to be checked and criticized.

## What this is, and what it is not

- **It is** a register built from open sources only, where every value carries an evidence level and a spot-check status; a sand-budget model whose code, tests and results are all here; and a short list of the measurements that would settle the open questions.
- **It is not** field work. The reference field study of these sites is Goudreault (2025), UQAR master's thesis, *Évaluation de l'efficacité des travaux de rechargement de plage dans l'estuaire maritime et le golfe du Saint-Laurent* ([PDF](https://semaphore.uqar.ca/id/eprint/3438/1/Marc-Olivier_Goudreault_octobre2025.pdf)), with RTK profiles and terrain models at La Martinique and Pointe-aux-Loups. This repository is meant to complement that work, not to compete with it.

## Main results so far

**Money.** Public reporting lists announced and committed amounts (309.7 M$ committed province-wide, 2022-23 to 2025-26) but no measured performance. Pointe-aux-Loups rises from a 10–25 M$ estimate (2022) to 37.3 M$ announced (2023) and 40.5 M$ authorized; published contractor-invoice subtotals were found for La Grave (5.79 M$) and Cap-aux-Meules (10.79 M$), before taxes and settlement. Amounts of different kinds are never added together.

**Sand.**
- Harbour dredging produces sand: about 25,500–45,000 m³/yr across the harbours (level C), and about 200,000 m³ per Grande-Entrée campaign, of which 108,875 m³ was reusable in 2014 (level A).
- Shoulder sand removed from Route 199 is about 2,500 m³/yr (5,000 t; GHD 2016, level B).
- Goudreault (2025) measured about 7,950 m³ eroded and 6,600 m³ leaving the Pointe-aux-Loups reach in winter 2018–19.

**Measured results.**
- Tide-corrected Sentinel-2 series, same-month (September) comparison: Pointe-aux-Loups transect F0110 moved +18.9 m (2022→2023, after the placement) and then −15.5 m (2023→2026).
- An unnourished control 11 km away moved +8.6 m and −16.1 m over the same intervals: the retreat after 2023 is regional, and the part of the 2023 rise attributable to the placement is about 10 m, below the detection threshold.
- Across all 172 transects, 2018→2026 net changes at the nourished sites stay within the ±12.3 m two-date detection threshold.

**Decision analysis (model A0 v0.5, exploratory).**
- Annual placement is more robust than one large campaign: the campaign wins in only 27 % of the settings that fit F0110.
- The v0.1 design hypothesis, one large updrift placement, is **not supported**. In-reach placement beats updrift in 84–87 % of fitted settings, and updrift wins only if alongshore leakage is near 300 m/yr, which no measurement constrains yet.

## Correction to the v0.1 draft

The v0.1 paper says no post-placement sand volume was found for any project. That is wrong: Goudreault (2025) reports survey-derived volumes for La Martinique and Pointe-aux-Loups (2018–2019). The correction is made in paper v0.2 (section 1.5); the volumes are in [`data/branches/A1/A1_S67_islands_evidence.csv`](data/branches/A1/A1_S67_islands_evidence.csv).

## Related work by others (checked 2026-12-11)

- **UQAR (LDGIZC) beach-nourishment monitoring programme, phase 2.** 1.5 M\$ from the Québec government, 2025-26 to 2026-27, sites include the Îles-de-la-Madeleine. Its results are not yet public; it likely holds the post-2019 surveys this project lacks. [Announcement, 27 May 2025](https://www.quebec.ca/nouvelles/actualites/details/prevention-des-sinistres-15-m-a-luniversite-du-quebec-a-rimouski-pour-la-recherche-scientifique-63167)
- **Savoie-Ferron, Goudreault, Autret, Bernatchez and Bandet (2020), UQAR report to the MSP (CPS 17-18-02).** Public phase-1 monitoring report covering La Martinique and Pointe-aux-Loups, 2018–2019. Same Pointe-aux-Loups budget as Goudreault (2025), but different values for La Martinique placements and fill recession: see [`data/integrator/conflicts_UQAR_2020_vs_2025.md`](data/integrator/conflicts_UQAR_2020_vs_2025.md). [PDF](https://ldgizc.uqar.ca/Web/docs/default-source/default-document-library/savoie-ferron_etal_2020_rapport_final_recharge_corrige_cps-17-18-02.pdf)
- **Caulet, Bernatchez et al. (EGU 2025).** La Grave (Havre-Aubert) gravel nourishment during Fiona: in-situ surveys days before and after the storm, XBeach simulations with and without the nourishment. The abstract reports reduced submersion and no significant offshore loss; no figures yet. [Abstract](https://meetingorganizer.copernicus.org/EGU25/EGU25-16109.html)
- **Auger (2025), UQAR M.Sc.** Geomorphological impact of post-tropical storm Dorian on low sandy coasts of the islands. Not yet read by the integrator. [PDF](https://semaphore.uqar.ca/3354/1/Jean-Gabriel_Auger_aout2025.pdf)
- **BAPE report 398 (September 2026)** on the MTMD ten-year coastal programme (dossier 3211-02-322, whose filings this project uses). The MTMD proposes an annual public follow-up report through the environmental assessment registry. [Report](https://voute.bape.gouv.qc.ca/dl?id=00000803084)
- **Université Laval biological monitoring of nourishments, phase 2** (1 M\$, 2025-26 to 2026-27), including La Grave.

None of these contradicts the results here; the 2020 report and the 2025 thesis disagree with each other on three values. They are to be read and cited in paper v0.3.

## Contents

| Path | Content |
|---|---|
| [`paper/`](paper/) | Working paper v0.2 ([PDF](paper/Iles_de_la_Madeleine_sand_cycle_v0.2.pdf)), v0.1 draft kept for the record, Markdown sources, build script |
| [`model/`](model/) | Branch A0: sand-budget model code, 32 tests, all results, model descriptions v0.2–v0.5, frozen predictions, reproduction script |
| [`data/integrator/`](data/integrator/) | Evidence register, spot-check log, review rounds 1–4, briefs, inputs passed to A0, MSC50 grid points, branch logs |
| [`data/branches/A1/`](data/branches/A1/) | Works register, spending evidence, Route 199 sand removal, 78-source catalogue, Goudreault (2025) extraction |
| [`data/branches/A2/`](data/branches/A2/) | Sentinel-2 shoreline and vegetation-line measurements (v0.1, v0.2 same-month, round 2), transects, image sources |
| [`data/branches/A3/`](data/branches/A3/) | Waves, drift, wind, ice, water levels, grain size, retreat, model parameters, MSC50 access |
| [`data/branches/A4/`](data/branches/A4/) | Analogues (Bacton, Sand Engine, Columbia River mouth), cold climate, dunes, dredged sand, legal framework, funding; earlier versions in `history/` |
| [`data/branches/A5/`](data/branches/A5/) | Low-cost monitoring options (CoastSnap, drone photogrammetry, RTK profiles) and technology catalogue; earlier versions in `history/` |

Each branch folder keeps its own `synthese`, `lacunes` (gaps) and `conflits` (conflicts) files. Files ending in `_v02` or `_R2` are later rounds of the same branch.

## Reproduce

```bash
pip install -r requirements.txt
python -m pytest -q model/tests      # 32 tests
python model/reproduce.py            # regenerates the fast results and compares them byte for byte
```

The integrator regenerated every round on 2026-12-11. Every result file regenerated so far is byte-identical, including the full v0.5 decision run. One file, `A0_v0.5_F0110_fit_alt_reading.csv`, has no producing script in the delivered code yet. Details: [`model/README.md`](model/README.md).

## Rules used

- Evidence levels: **A** official document, public-agency data or peer-reviewed paper; **B** technical report, thesis, municipal document; **C** media, company site, testimony.
- **V** = spot-checked by the integrator against the original; **NV** = not yet checked. At least 10 % of each branch's sources are spot-checked.
- Values not found are written *introuvable* (not found). Nothing is estimated.
- Units as reported. No tonne → m³ conversion anywhere.
- Conflicting sources are both kept. Estimate, announced, committed, contract, authorized and actual amounts are never added together.
- Model predictions were frozen, with hashes, before the data were opened. Everything fitted afterwards is labelled exploratory.

## Method and branches

The work is split into independent branches (A0 model, A1 works and money, A2 satellite measurement, A3 natural forces, A4 nature-based solutions, sand sources and law, A5 monitoring technology). The branches do not see each other's outputs. An integrator compiles them, keeps conflict registers and spot-checks sources. The branches include generative artificial-intelligence systems working under the direction and responsibility of the author. Same method as the [Qattara](https://github.com/Tabarnakus/Tabarnackus-Design-Modelisation-) and [Lac Tremblant](https://github.com/Tabarnakus/lake-tremblant) projects.

## Data that would settle the open questions

1. Repeat beach-profile or LiDAR surveys after each placement (volumes, not shoreline positions).
2. Hourly MSC50 wave directions at grid points M6012490 and M6012099 ([`data/integrator/MSC50_grid_points.md`](data/integrator/MSC50_grid_points.md)), to measure the share of waves arriving at more than 45°.
3. Exact positions of transects F0108 and F0110 relative to the 2023 placement footprint.
4. Where the sand leaving the reach goes (dune, nearshore or downdrift). This sets the leakage rate that decides in-reach against updrift.
5. Actual spend per project.

## Build the PDF

```bash
cd paper/build
python3 build.py ../PAPER_iles_madeleine_v02.md ../Iles_de_la_Madeleine_sand_cycle_v0.2.pdf "Working paper v0.2 · 11 December 2026 · DOI 10.5281/zenodo.25101461"   # pandoc + XeLaTeX
```

## Licence

Paper, data and code: [CC BY 4.0](LICENSE). Facts reproduced from third-party documents remain attributed to those documents.

## Citation

See [`CITATION.cff`](CITATION.cff).

- v0.3.0 (working paper v0.2): [10.5281/zenodo.25101461](https://doi.org/10.5281/zenodo.25101461)
- v0.2.0 (data and model release): [10.5281/zenodo.25096972](https://doi.org/10.5281/zenodo.25096972)
- v0.1 (working draft): [10.5281/zenodo.25057041](https://doi.org/10.5281/zenodo.25057041)
