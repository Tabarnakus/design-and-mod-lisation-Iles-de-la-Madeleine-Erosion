# Synthesis A3 — Natural Forces (corrected 2026-12-10, English)

## Sedimentary cells and units
UQAR (Bernatchez et al., 2012, evidence B) divides the ~235.5 km of outer coast into hydrosedimentary units and 251 homogeneous zones. Coast types include sandy beaches, pebble ridges, sandstone cliffs, dunes, tombolos and spits. Specific units for Route 199: Baie de Plaisance and Pointe-aux-Loups (detailed in 2010 characterization report, evidence B).

## Waves (Priority 1)
MSC50 hindcast (1954–2018) and WAVEWATCH III extractions exist and have been used in UQAR work. Full wave roses by sector and the share of waves arriving at >45° to local shoreline orientation remain **unfound** in open tabulated form. Request from ECCC Climate Services or UQAR/LDGIZC.

## Longshore drift (Priority 2)
Directions extracted from UQAR 2010–2012 reports (evidence B):
- Baie de Plaisance: convergent drifts toward the center of the bay (accumulation >1 m/yr over 5.7 km historically).
- Pointe-aux-Loups: principal drift NE (south to north).
Global beach budget nearly balanced (~+1 300 m³/yr net). Per-cell volumetric rates (m³/yr) still **unfound**.

## Wind, ice, water levels, sediments, shoreline retreat
- Historical retreat (1963–2008): mean –0.24 m/yr (range by type –1.10 to +0.14). Projected most-probable mean to 2060: –0.66 m/yr. Separated in L3_parametres_modele.csv. Evidence B (UQAR technical report).
- Relative sea level 2100: scenarios only (see conflits.md). Ouranos high 1.41–1.60 m; SSP5-8.5 / municipality 0.87 m at Cap-aux-Meules. No single central value used.
- Grain size: dredged sand in Grande-Entrée channel mean d50 ≈ 0.25 mm (BAPE 2005, evidence B). Beaches in Baie de Plaisance: medium to fine sand.
- Storm water levels: Cap-aux-Meules CHS gauge highest recorded 2.70 m (2022, Fiona period). Municipality notes Fiona produced >2 m surge / submersion at several sites. Return periods not fully extracted.
- Ice, Route 199 annual sand volumes, full wave >45° share, and some grain-size details: still unfound or not fully extracted. Organizations to ask listed in lacunes.md.

## For the model
Updated parameters in L3_parametres_modele.csv (historical and projected retreat separated; sea-level as scenarios). The “sand engine” hypothesis remains testable once per-cell drift rates and the >45° wave share are obtained.