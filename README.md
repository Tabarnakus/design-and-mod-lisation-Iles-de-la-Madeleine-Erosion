# Magdalen Islands: restarting the sand cycle

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25057041.svg)](https://doi.org/10.5281/zenodo.25057041)

Evidence register of coastal works, costs and measured outcomes on the Îles-de-la-Madeleine (Québec), with a testable design hypothesis.

**Status: working draft v0.1.** Published to be checked and criticized. The sand-budget model (branch A0) is not included yet; it will come in v0.2.

## In short

- Public reporting lists announced and committed money (309.7 M$ committed province-wide, 2022-23 to 2025-26) but no measured performance.
- No actual (réel) spend and no post-placement sand volume could be found for any project in open sources.
- The Pointe-aux-Loups cost trail rises from a 10–25 M$ estimate (2022) to 37.3 M$ announced (2023) and 40.5 M$ authorized.
- Tide-corrected Sentinel-2 shoreline series (172 transects, 2018–2026): net changes at the nourished sites are all within the ±12.3 m detection threshold. Performance is not detectable from free 10 m imagery; that is not the same as "no change".
- Design hypothesis (untested): one large updrift placement of harbour-dredged sand, plus sand fences and native beach grass, may retain more sand per dollar than repeated small placements. v0.2 will test it.

## Contents

| Path | Content |
|---|---|
| [`paper/`](paper/) | Working draft v0.1 (English): [`Iles_de_la_Madeleine_sand_cycle_v0.1.pdf`](paper/Iles_de_la_Madeleine_sand_cycle_v0.1.pdf), Markdown source and build script |
| [`data/integrator/`](data/integrator/) | Evidence register (every value with evidence level and spot-check status) and the spot-check log |
| [`data/branches/A1/`](data/branches/A1/) | Dated maintenance placements by MTMD site code, and source keys |
| [`data/branches/A2/`](data/branches/A2/) | Tide-corrected satellite shoreline synthesis |
| [`data/branches/A3/`](data/branches/A3/) | Water levels, sea-level scenarios, retreat rates, drift directions, grain size |
| [`data/branches/A4/`](data/branches/A4/) | Analogues (Bacton, Sand Engine, Columbia River mouth), cold climate, dunes and vegetation, dredged sand, legal framework, funding |

## Rules used

- Evidence levels: **A** official document, public-agency data or peer-reviewed paper; **B** technical report, thesis, municipal document; **C** media, company site, testimony.
- **V** = spot-checked by the integrator against the original; **NV** = not yet checked.
- Values not found are written *introuvable* (not found). Nothing is estimated.
- Units as reported. No tonne → m³ conversion anywhere.
- Conflicting sources are both kept. Estimate, announced, committed, contract, authorized and actual amounts are never added together.

## Method and branches

The work is split into independent branches (A0–A5) that do not see each other's outputs; an integrator compiles them, keeps conflict registers and spot-checks sources. The branches include generative artificial-intelligence systems working under the direction and responsibility of the author. Same method as the [Qattara](https://github.com/Tabarnakus/Tabarnackus-Design-Modelisation-) and [Lac Tremblant](https://github.com/Tabarnakus/lake-tremblant) projects.

## Build the PDF

```bash
cd paper/build
python3 build.py ../PAPER_iles_madeleine_v01.md ../Iles_de_la_Madeleine_sand_cycle_v0.1.pdf   # pandoc + XeLaTeX
```

## Data requests

The data that would make nourishment performance measurable (repeat beach surveys, wave-direction climate, drift rates, sand removed from Route 199, actual spend) are listed in section 9 of the paper, with their likely holders.

## Licence

Paper and data: [CC BY 4.0](LICENSE). Facts reproduced from third-party documents remain attributed to those documents.

## Citation

See [`CITATION.cff`](CITATION.cff). Zenodo archive: [doi.org/10.5281/zenodo.25057041](https://doi.org/10.5281/zenodo.25057041).
