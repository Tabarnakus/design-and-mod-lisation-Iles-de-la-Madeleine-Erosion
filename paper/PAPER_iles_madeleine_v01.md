# Restarting the Sand Cycle on the Magdalen Islands: An Evidence Register of Coastal Works, Costs and Measured Outcomes, with a Testable Design Hypothesis

## Abstract

The Magdalen Islands (Îles-de-la-Madeleine, Québec) are a chain of sandstone islands joined by sand barriers, and Route 199, the only road linking most of the archipelago, runs along several of the most exposed barriers. Public reporting on coastal protection there lists announced and committed funding, but not measured performance: the provincial coastal project office reports 309.7 M\$ committed between 2022-23 and 2025-26 with no measurable targets. This working draft compiles, from open sources only, what has been built, what it cost (separating estimate, announced, committed, contract and authorized amounts), what was placed, and what has been measured since. Every value carries an evidence level (A, B or C) and a spot-check status; values that could not be found are recorded as missing rather than estimated. Four findings stand out. First, no actual (réel) spend and no post-placement sand volume could be found for any project. Second, the documented cost trail for one project, Pointe-aux-Loups, rises from a 10–25 M\$ estimate (2022) to 37.3 M\$ announced (2023) and 40.5 M\$ authorized. Third, tide-corrected Sentinel-2 shoreline series (172 transects, 2018–2026) show net changes at the three nourished sites that are all within the ±12.3 m detection threshold of 10 m imagery: performance is not detectable from free satellite data, which is not the same as no change. Fourth, the information needed to design or evaluate a nourishment scheme (wave-direction climate per sector, longshore drift rates per cell, repeat beach surveys, sand removed from the road) is not in open sources. We state a design hypothesis to be tested in v0.2: one large updrift placement of harbour-dredged sand, combined with sand fences and native beach grass, may retain more sand per dollar than repeated small maintenance placements. We do not claim that it does. The draft ends with the specific data requests that would make the hypothesis testable.

## 1. Introduction

### 1.1 The problem

The Magdalen Islands sit in the centre of the Gulf of St. Lawrence. Sandstone islands are linked by long sand barriers and tombolos; Route 199 runs along several of them. Erosion historically averaged −0.24 m/yr for all coast types between 1963 and 2008, with −1.10 m/yr on low soft cliffs and −0.34 m/yr on tombolos and barriers [BernatchezEtAl2012]. Post-tropical storm Fiona produced the highest water level on record at Cap-aux-Meules, 2.70 m above chart datum on 24 September 2022 [CHS01970]. Relative sea level is projected to rise by 0.87 m by 2100 under SSP5-8.5 at Cap-aux-Meules, and by 1.41–1.60 m under a high scenario [Ouranos2024; MuniIles2024].

Since 2021, the province and the municipality have built beach nourishments, gravel recharges, rock revetments and geotextile-tube cores at several sites. The provincial coastal project office (Bureau de projets en érosion et submersion côtières), created in 2023, publishes an annual activity report [MAMH2026]. That report lists committed amounts; it does not report how much sand stayed in place, for how long, or at what cost per metre of protected shore per year.

### 1.2 Question and scope

This draft asks three questions, using open sources only:

1. What has been built, and what did it cost, by type of amount?
2. What was placed, where and when?
3. What has been measured since, and what can be concluded from it?

It also states one design hypothesis, to be tested by a sand-budget model in v0.2. The draft makes no claim about the hypothesis.

### 1.3 Contributions

- An evidence register for the main coastal works on the islands, with every value tagged by evidence level and spot-check status (Section 2, Data availability).
- A cost trail that separates estimate, announced, committed, contract and authorized amounts (Section 4).
- A placement history by modern MTMD site code, 2007–2025 (Section 5).
- A tide-corrected satellite shoreline series with an explicit detection threshold (Section 6).
- A list of the data that would allow the performance of nourishments to be measured, and who holds them (Section 9).

## 2. Method

### 2.1 Independent branches

The work was split into independent research branches that do not see each other's outputs: A0 (sand-budget model, in progress), A1 (inventory of works, costs and follow-up), A2 (measurement from dated imagery), A3 (natural forcing: waves, drift, water levels, sediment), A4 (nature-based options, analogues, dredged sand and legal framework) and A5 (technology watch). An integrator compiled the branch outputs, kept a conflicts register, and spot-checked sources against the original documents. The branches include generative artificial-intelligence systems working under the direction and responsibility of the author.

### 2.2 Evidence rules

- **Evidence levels.** A: official document, public-agency data or peer-reviewed paper. B: technical report, thesis, municipal document. C: media, company site, testimony.
- **Spot-check status.** V: checked by the integrator against the original; NV: reported by a branch, not yet checked. The spot-check log is released with the data.
- **No estimates.** A value that could not be found is recorded as introuvable (not found). No value was interpolated or assumed.
- **Units as reported.** Masses stay in tonnes and volumes in cubic metres. No bulk density was assumed, so no tonne-to-volume conversion appears anywhere.
- **Conflicts kept.** When sources disagree, both values are kept with their sources; none is silently chosen.
- **Types of amount.** Estimate, announced, committed, contract, authorized and actual are different quantities and are never added together.

### 2.3 Satellite measurement

Branch A2 measured shoreline position on Sentinel-2 Level-2A imagery (10 m; tile 20TNT; nine nearly cloud-free scenes, 2018-07-30 to 2026-09-24) [EarthSearch]. Two indicators were used: the waterline (NDWI = 0) and the vegetation line (NDVI = 0.20). Water level at each scene's exact acquisition time was taken from the Canadian Hydrographic Service gauge at Cap-aux-Meules (station 01970), and converted to a horizontal shift using foreshore slopes (tan β 0.018–0.134) from the 2018 provincial 1 m LiDAR [CHS01970; MRNFLidar]. In total, 172 transects at 50 m spacing cover the full length of each work site and three unnourished control beaches. The single-date error is ±8.7 m and the two-date detection threshold is ±12.3 m. Adjacent transects are not statistically independent on 10 m pixels, so no error reduction by averaging is applied. No sediment volume is inferred from waterline position.

## 3. Physical setting

**Tide.** The islands are microtidal. At Cap-aux-Meules, higher high water at large tide is 1.41 m and lower low water at large tide is 0.36 m above chart datum, a range of 1.05 m; mean water level is 1.01 m [CHS01970]. The Fiona record (2.70 m) therefore sat about 1.3 m above the highest normal tide.

**Sea level.** The two 2100 projections, 0.87 m (SSP5-8.5) and 1.41–1.60 m (high scenario including an additional Antarctic contribution), are kept as separate scenarios. No central value is used [Ouranos2024; MuniIles2024].

**Shoreline retreat.** Table 1 gives the 1963–2008 means by coast type and the most probable 2060 rates [BernatchezEtAl2012]. These are type means, not range bounds.

| Coast type | Mean 1963–2008 (m/yr) | Probable 2060 (m/yr) | Status |
|---|---|---|---|
| All types | −0.24 | −0.66 | V |
| Low soft cliff | −1.10 | −1.41 | V |
| Rock cliff | −0.30 | −0.42 | V |
| Tombolo / barrier | −0.34 | −0.98 | V |

*Table 1. Historical and projected shoreline change (evidence level B).*

**Longshore drift.** Drift directions are documented: south to north along Pointe-aux-Loups, and convergent toward the centre of Baie de Plaisance, divergent at its ends [BernatchezEtAl2010]. Drift rates per cell were not found in open sources. A global beach budget from about 1990 balances 294,800 m³/yr of erosion against 296,100 m³/yr of sedimentation, a net of +1,300 m³/yr [Dubois1990, as reported by A3; NV].

**Wave angles.** The share of waves arriving at more than about 45° to the shore, per sector, was not found. It matters because a large single deposit can develop erosion hotspots at its ends under high-angle wave climates [Ashton2006].

**Sediment.** Sand dredged from the Grande-Entrée channel has a mean grain diameter of about 0.25 mm (2005 sampling; B; NV) [BAPE2005]. Beach grain sizes at Pointe-aux-Loups were not extracted.

**Sea ice.** Winter ice cover and the shore ice foot have historically limited wave attack on East Coast beaches; both are declining, and years with low ice have brought more erosion [NRCan2016]. At Le Goulet, New Brunswick, the only year with a net sand loss at a nourished and fenced site was the low-ice, stormy winter of 2015-16 (preprint; B/C; NV) [LeGoulet2022]. This draft therefore assumes no reliable winter ice protection.

## 4. What has been built, and what it cost

Table 2 lists the main works for which A1 found dated sources. Amount types are kept separate.

| Site | Work | Length | Amount | Type | Status |
|---|---|---|---|---|---|
| La Grave | Gravel beach recharge, Sept 2021–June 2022, 37,800 m³ | 640 m | 7.4 M\$; 4,849,163.71 \$ pre-tax award | budget; award | V; NV |
| Cap-aux-Meules | Gravel on cliff toe, 2022 | ≈850 m | 11.6 M\$ | announced | NV |
| Pointe-aux-Loups south | Artificial dunes, 2021 | ≈715 m | 14 M\$ | announced | NV |
| Pointe-aux-Loups north | Beach recharge with geotextile-tube core, 2023 | >1 km | 10–25 M\$ → 37.3 M\$ → 40.5 M\$ | estimate → announced → authorized | NV → V → NV |
| La Martinique | Recharge, tubes, fences and planting; started 14 Sept 2026 | ≈2 km | 52.6 M\$; 32,103,999.50 \$ contract | budget; contract | V; V |
| Province, 2022-23 to 2025-26 | All coastal projects (MTMD share 163.0 M\$) | — | 309.7 M\$ | committed | V |

*Table 2. Main works and amounts by type. Sources: [MuniIles2022; Newswire2022; Newswire2023; TreasuryS74; MTMDMartinique; SEAO6311; MAMH2026].*

Two points follow. First, no actual (réel) spend was found for any project; only the La Martinique contract amount is an executed commitment. Second, cost per metre can only be stated with its amount type. The La Grave figure, about 11,600 \$/m, is a budget over 640 m of gravel. It is not comparable to a sand nourishment and is not a measured cost.

La Martinique is the only project that states an experimental comparison in its public description: one section of geotextile tubes will be covered by sand, fences and planting, and another left exposed, to compare tube durability [MTMDMartinique]. No baseline survey taken after the autumn-2026 recharge and before the fences were installed was found. Without one, the comparison will not separate the effect of the fences from that of the recharge.

## 5. What was placed

The recharge programme uses sand dredged from the islands' harbours and channels, and runs every year to the end of 2030 at four sectors: La Martinique, two Pointe-aux-Loups sites and Grosse-Île. Its public page gives no volumes or costs per sector [MTMDRoute199]. Table 3 summarizes the dated maintenance placements A1 could attribute to modern site codes; the full event list (17 records) is released with the data.

| Site code | Sector | Period | Operations | Mass | Source |
|---|---|---|---|---|---|
| F0103 | La Martinique | Autumn 2017 | 1 (200 m) | not reported | MTQ record; complete erosion by late-Nov 2018 inspection |
| F0110 | Pointe-aux-Loups | Autumn 2018 | 1 (200 m) | not reported | MTQ record; complete erosion at inspection |
| F0108 | Pointe-aux-Loups | 2024 | 3 | 14,399 t | MTMD table 6-1 |
| F0103 | La Martinique | 2024 – Mar 2025 | 7 | 14,594 t | MTMD table 6-1 |
| F0124 | Grosse-Île | to Mar 2025 (partial) | 2 | 10,313 t | MTMD table 6-1 |

*Table 3. Dated maintenance placements (A1; NV unless noted). Source: [REE3211-02-322; A1 records S13].*

The capital project at Pointe-aux-Loups north is reported differently by each source: 100,000–120,000 m³ planned, more than 120,000 m³ delivered to storage, and 216,000 t for the whole project, of which about 19,000 t went into the tubes. These are different quantities (forecast, logistic stock, total project mass), and none can be converted into another without a measured density [CFIM2024; Newswire2023]. In December 2024, a local broadcaster reported that the recharged sand had migrated faster than expected and that the tubes were partly exposed (V) [CFIM2024]. A 13,800 t emergency talus reported that autumn cannot be attributed to a site with confidence, and is excluded from all totals (conflict C7).

For scale: the 2023 Pointe-aux-Loups placement (0.10–0.12 Mm³) is about 15 times smaller than the Bacton–Walcott sandscaping scheme (about 1.8 Mm³) and about 180 times smaller than the Dutch Sand Engine (21.5 Mm³) [NNDC2022; Rijkswaterstaat2021].

## 6. What has been measured

**Agency follow-up.** The only post-placement observations found are qualitative: MTQ records of two 200 m maintenance placements (La Martinique, autumn 2017; Pointe-aux-Loups, autumn 2018) reported as completely eroded by the late-November 2018 inspection, and the 2024 report that sand migrated faster than expected at Pointe-aux-Loups. No pre-placement, as-built or repeat survey volumes were found in open sources.

**Satellite series.** Table 4 gives the tide-corrected net waterline changes (A2, round 2).

| Site | Net change (waterline) | Period | Detectable at ±12.3 m? |
|---|---|---|---|
| Pointe-aux-Loups F0110 | −7.7 m | 2022 → 2026 | no |
| Pointe-aux-Loups F0108 | −11.5 m | 2022 → 2026 | no |
| La Grave (gravel) | +4.0 m | 2020 → 2026 | no |
| La Martinique F0103 | +4.5 m | 2018 → 2026 | no |
| Cap-aux-Meules | inconclusive | — | port and cliff interference |

*Table 4. Tide-corrected Sentinel-2 waterline change. Shorter intervals reach the threshold at La Grave: +23.3 m from 2021-08 to 2022-06 (placement), then −20.6 m by 2024–2025.*

Before tide correction, a first pass had reported 22–34 m of retreat within one to three years after placement. That conclusion was withdrawn once water level at acquisition time was accounted for: on a control beach, an apparent +23.1 m shift became +4.6 m. The correct reading of Table 4 is that changes larger than about 12 m are not present in the net record, not that the nourishments held. Free 10 m imagery cannot measure nourishment performance at this scale; sub-metre orthophotos, LiDAR or RTK profiles can. Vegetation-line results are not reported here because they appear to be sensitive to the season of acquisition (scenes from June to late September); one unnourished control shows a +37.6 m vegetation-line advance, which is treated as a probable artifact.

## 7. What other places learned

- **Bacton–Walcott (UK, 2019).** About 1.8 Mm³ of dredged sand and gravel placed in one operation over 6 km; about 84% retained in the project area by September 2021 [NNDC2022].
- **Sand Engine (Netherlands, 2011).** 21.5 Mm³ placed as a single hook-shaped deposit, designed for 20 years of feeding by longshore drift [Rijkswaterstaat2021].
- **Columbia River mouth (USA).** About 6.3 Mm³ of channel-dredged sand was placed at nearshore sites between 2014 and 2019, yet the adjacent 3 km of Benson Beach still lost 2.1 ± 0.8 Mm³ over five years. The authors' model indicates that the placement sites could be configured to feed the beach more efficiently [StevensEtAl2020]. A 216,000 m³ submerged berm was predicted to lose about half its volume from the site in 169 days, with only 9–17% reaching the eroding shoreface [StevensEtAl2023]. Placement location relative to the drift pathway mattered as much as volume.
- **Le Goulet (New Brunswick).** A combination of nourishment, dune rebuilding and low-cost sand-retention structures gained +71.9 m³/m over five years; the only net-loss year was the low-ice winter [LeGoulet2022; NV].

None of these cases has sea ice comparable to the Gulf in a cold winter, and none uses volumes as small as those placed on the islands. Rates do not transfer; placement design and monitoring methods do.

## 8. Design hypothesis (to be tested, not a result)

**Principle.** Restart the natural sand cycle: sand moves from the sea to the beach, from the beach to the dune, and back to the beach in storms. Protection comes from keeping enough sand in that loop, not from fixing the shoreline.

**Hypothesis H1.** For the same total volume of harbour-dredged sand over a planning horizon, one large placement updrift of the reach to be protected (south of the Pointe-aux-Loups sectors, given the documented south-to-north drift), combined with sand fences and native American beach grass (*Ammophila breviligulata*) to recapture wind-blown sand now lost to Route 199, retains more sand in the beach and dune system per dollar than repeated small maintenance placements.

**What would falsify H1.**

- A high share of waves arriving at more than about 45° to the shore: the deposit would then build erosion hotspots at its ends [Ashton2006].
- Drift rates too low to distribute a single deposit within the planning horizon.
- Winter storm losses on ice-free years that remove a large deposit as fast as small ones.

**How it will be tested (v0.2).** Branch A0 is building a closed sand-budget model (beach, dune and nearshore stocks; longshore, aeolian, placement, storm and road-removal fluxes) with a one-line shoreline component. The core experiment compares one large placement with repeated small placements at equal total volume, under the same wave, ice and sea-level assumptions, and tracks beach and dune storage, protection of Route 199, and erosion beyond the target reach. Predictions will be frozen before any new data are opened. Without the data in Section 9, all runs will be labelled exploratory.

**Legal path.** The 2022 amendment to the Grande-Entrée channel dredging decree covers sand management, but states that beach-nourishment works are not covered; the transport ministry must obtain its own authorizations (A4; NV) [MELCC2022]. A large updrift deposit would therefore be a separate authorization file.

## 9. Data that would make performance measurable

| Data | Why it matters | Likely holder |
|---|---|---|
| Pre-placement, as-built and repeat beach and nearshore surveys | Only direct measure of sand retained | MTMD; UQAR coastal laboratory |
| Wave climate with direction distribution, per sector | Tests the high-angle instability condition | ECCC (MSC50 hindcast); UQAR |
| Longshore drift rates per cell | Sets how fast a deposit is redistributed | UQAR |
| Sand removed from Route 199, by segment and year | Closes the aeolian loss term | MTMD |
| Bulk density of placed sand | Converts tonnes to volume | MTMD contractors |
| Actual spend per project | Cost per metre per year | MTMD; Conseil du trésor |
| Post-recharge, pre-fence profiles at La Martinique (autumn 2026) | Baseline for the announced tube comparison | MTMD |

*Table 5. Data requests.*

## 10. Limitations

- Open sources only. Agency files, survey data and contractor records were not requested for this version.
- Several register entries are NV. The spot-check rate is uneven across branches; the log is released so that readers can check the rest.
- The satellite analysis cannot resolve changes below about 12 m and cannot measure volume.
- Media sources (level C) are used for some placement facts; they are labelled.
- The design hypothesis is untested. Nothing in this draft supports a recommendation for or against any particular scheme.

## 11. Next steps

Version 0.2 will add the A0 model and its exploratory runs, the full A1 works register and source catalogue, the A2 per-transect tables, and responses to the data requests in Table 5 if any are received.

## Data availability

All tables, branch files, the conflicts registers and the spot-check log are released with this paper in the project repository and its Zenodo archive, under CC BY 4.0. Facts reproduced from third-party documents remain attributed to those documents.

## References

- `Ashton2006` — Ashton, A. D. and Murray, A. B. (2006). High-angle wave instability and emergent shoreline shapes: 1. Modeling of sand waves, flying spits, and capes. *Journal of Geophysical Research: Earth Surface*, 111, F04011. https://doi.org/10.1029/2005JF000422
- `BAPE2005` — CJB Environnement (2005). Étude d'impact, dragage d'entretien du chenal de Grande-Entrée, Îles-de-la-Madeleine. Bureau d'audiences publiques sur l'environnement, dossier Dragage Grande-Entrée. https://archives.bape.gouv.qc.ca/sections/mandats/Dragage_Grande_Entree_IDM/
- `BernatchezEtAl2010` — Bernatchez, P., Toubal, T., Van-Wierts, S., Drejza, S. and Friesinger, S. (2010). Caractérisation géomorphologique et sédimentologique des unités hydrosédimentaires de la baie de Plaisance et de Pointe-aux-Loups, route 199, Îles-de-la-Madeleine. LDGIZC, Université du Québec à Rimouski, report to the ministère des Transports du Québec.
- `BernatchezEtAl2012` — Bernatchez, P., Drejza, S. and Dugas, S. (2012). Marges de sécurité en érosion côtière : évolution historique et future du littoral des îles de la Madeleine. LDGIZC, Université du Québec à Rimouski, report to the ministère de la Sécurité publique, 71 p. https://ldgizc.uqar.ca/Web/docs/default-source/default-document-library/marge_erosion_idlm_aout2012_uqar.pdf
- `CFIM2024` — CFIM (2024-12-09). Pointe-aux-Loups : la recharge de plage a migré plus vite que prévu. https://cfim.ca/pointe-aux-loups-la-recharge-de-plage-a-migre-plus-vite-que-prevu/
- `CHS01970` — Fisheries and Oceans Canada, Canadian Hydrographic Service. Station 01970, Cap-aux-Meules: heights and water-level observations. https://www.tides.gc.ca/en/stations/01970
- `Dubois1990` — Dubois, J.-M. M. (c. 1990). Global beach sand budget of the Magdalen Islands, as reported by branch A3; full reference to be confirmed in v0.2.
- `EarthSearch` — Element 84. Earth Search STAC catalogue, Sentinel-2 Level-2A collection (Copernicus Sentinel data). https://earth-search.aws.element84.com/v1
- `LeGoulet2022` — Le Goulet (New Brunswick) sand-retention, dune and nourishment monitoring, 2014–2018. SSRN preprint 4073287. https://papers.ssrn.com/sol3/papers.cfm?abstract_id=4073287
- `MAMH2026` — Ministère des Affaires municipales et de l'Habitation (2026). Bureau de projets en érosion et submersion côtières : bilan 2025-2026. https://collections.banq.qc.ca/document/s/t/okxUZ_fU7D2FU7jM6Qwo3g
- `MELCC2022` — Ministère de l'Environnement du Québec (2022). Rapport d'analyse environnementale, modification du décret 749-2018, dragage du chenal de Grande-Entrée. https://www.environnement.gouv.qc.ca/evaluations/decret/2022/1400-2022-rae.pdf
- `MRNFLidar` — Ministère des Ressources naturelles et des Forêts. Produits dérivés de base du lidar (2018 acquisition, Îles-de-la-Madeleine). https://www.donneesquebec.ca/recherche/dataset/produits-derives-de-base-du-lidar
- `MTMDMartinique` — Ministère des Transports et de la Mobilité durable. Construction d'ouvrages de protection de la route 199 dans le secteur de La Martinique. https://www.quebec.ca/transports/infrastructures-projets/projets/projets-routiers/gaspesie-iles-de-la-madeleine/ouvrages-protection-route-199-la-martinique
- `MTMDRoute199` — Ministère des Transports et de la Mobilité durable. Protection de la route 199 aux Îles-de-la-Madeleine (page updated 2026-11-17). https://www.quebec.ca/transports/infrastructures-projets/projets/projets-routiers/gaspesie-iles-de-la-madeleine/protection-route-199-idlm
- `MuniIles2022` — Municipalité des Îles-de-la-Madeleine (2022-06-22). Les travaux de recharge de plage sur La Grave sont terminés. https://www.muniles.ca/actualites/les-travaux-de-recharge-de-plage-sur-la-grave-sont-termines/
- `MuniIles2024` — Municipalité des Îles-de-la-Madeleine (2024). Cadre d'intervention en érosion et submersion côtières, public presentation (sea level 0.87 m at Cap-aux-Meules, SSP5-8.5). https://www.muniles.ca/wp-content/uploads/2024/09/240917_Cadre_intervention_erosion_submersion_vf-2.pdf
- `NNDC2022` — North Norfolk District Council (2022). Overview and Scrutiny Committee: Coastal management report, November 2022 (Bacton–Walcott sandscaping monitoring). https://modgov.north-norfolk.gov.uk/documents/s13581/Overview%20and%20Scrutiny%20Coastal%20Management%20November%202022%20Submitted%20v2.pdf
- `NRCan2016` — Natural Resources Canada (2016). Canada's Marine Coasts in a Changing Climate, chapter 4: East Coast region. https://natural-resources.canada.ca/sites/nrcan/files/earthsciences/pdf/assess/2016/Coastal_Assessment_Chapter4_EastCoastRegion.pdf
- `Newswire2022` — Gouvernement du Québec (March 2022). Trois nouveaux projets de protection des berges aux Îles-de-la-Madeleine. https://www.newswire.ca/fr/news-releases/trois-nouveaux-projets-de-protection-des-berges-aux-iles-de-la-madeleine-votre-gouvernement-en-action-pour-securiser-la-route-199-face-aux-aleas-naturels-803029912.html
- `Newswire2023` — Gouvernement du Québec (2023). Îles-de-la-Madeleine : lancement des travaux de protection de la route 199 dans le secteur de Pointe-aux-Loups. https://www.newswire.ca/fr/news-releases/iles-de-la-madeleine-lancement-des-travaux-de-protection-de-la-route-199-dans-le-secteur-de-pointe-aux-loups-890296431.html
- `Ouranos2024` — Ouranos. Sea level rise: projected changes (Magdalen Islands 1.41–1.60 m by 2100, high scenario). https://www.ouranos.ca/en/climate-phenomena/sea-level-rise-projected-changes
- `REE3211-02-322` — Ministère des Transports et de la Mobilité durable. Environmental filing, dossier 3211-02-322, table 6-1. https://www.ree.environnement.gouv.qc.ca/dossiers/3211-02-322/3211-02-322-31.pdf
- `Rijkswaterstaat2021` — Rijkswaterstaat and Provincie Zuid-Holland (2021). Policy evaluation Sand Engine 2021. https://23g-sharedhosting-zandmotor.s3.eu-west-1.amazonaws.com/app/uploads/2021/06/21114925/Beleidsevaluatie_Zandmotor_2021-Hoofdrapport-EN.pdf
- `SEAO6311` — Système électronique d'appel d'offres, tender 6311-25-0101 (result reproduced by aoquebec.ca). https://aoquebec.ca/appels-d-offres/6311-25-0101-6311-25-0101-construction-d-ouvrages-de-protection-9cbaba8c39bcd20e
- `StevensEtAl2020` — Stevens, A. W., Elias, E., Pearson, S., Kaminsky, G. M., Ruggiero, P. R., Weiner, H. M. and Gelfenbaum, G. R. (2020). Observations of coastal change and numerical modeling of sediment-transport pathways at the mouth of the Columbia River and its adjacent littoral cell. U.S. Geological Survey Open-File Report 2020-1045. https://doi.org/10.3133/ofr20201045
- `StevensEtAl2023` — Stevens, A. W., Moritz, H. R., Elias, E. P. L., Gelfenbaum, G. R., Ruggiero, P. R., Pearson, S. G., McMillan, J. M. and Kaminsky, G. M. (2023). Monitoring and modeling dispersal of a submerged nearshore berm at the mouth of the Columbia River, USA. *Coastal Engineering*, 181, 104285. https://doi.org/10.1016/j.coastaleng.2023.104285
- `TreasuryS74` — Secrétariat du Conseil du trésor (2025). Access-to-information response 2025-26-91766, p. 41 (Pointe-aux-Loups authorized project cost). https://cdn-contenu.quebec.ca/cdn-contenu/adm/min/secretariat-du-conseil-du-tresor/acces-information/demandes-acces/2025-2026/2025-26-91766.pdf
