# MSC50 grid points nearest the Route 199 sites

Source: ECCC MSC50 wave hindcast inventory files (`MSCAtlanticInventory.csv`, `MSCDSBBInventory.csv`), read by the integrator on 2026-12-11. Distances are great-circle approximations from the reference points below. The DSBB grid starts at 52.1° N and has no point within 680 km of the islands, so only the Atlantic grid is relevant.

Reference points (approximate, chosen by the integrator): Pointe-aux-Loups 47.555 N, −61.66; La Martinique / Baie de Plaisance 47.33 N, −61.84; La Grave 47.24 N, −61.83.

| Site | Grid point | Directory | Lat | Lon | Depth (m) | Spectra | Distance (km) |
|---|---|---|---|---|---|---|---|
| Pointe-aux-Loups | M6012680 | N476 | 47.6 | −61.7 | 27.8 | No | 5.8 |
| Pointe-aux-Loups | **M6012490** | N475 | 47.5 | −61.6 | 19.3 | **Yes** | 7.6 |
| La Martinique / Baie de Plaisance | **M6012099** | N473 | 47.3 | −61.8 | 20.4 | **Yes** | 4.5 |
| La Martinique / Baie de Plaisance | M6012098 | N473 | 47.3 | −61.9 | 19.2 | No | 5.6 |
| La Grave | M6011896 | N472 | 47.2 | −61.8 | 24.1 | No | 5.0 |
| La Grave | M6011895 | N472 | 47.2 | −61.9 | 26.4 | No | 6.9 |

**Points to request (hourly Hs, Tp, mean direction, 1954–2018, plus 2D spectra where available): M6012490 and M6012099** (both have spectra), with M6012680 and M6011896 as nearest non-spectral neighbours.

Use: compute the share of time and of wave energy arriving more than 45° from the local shore normal (the open A3 item), then give it to A0 as the high-angle share instead of the assumed 0 / 0.25.

Contact conflict (kept): the open-data catalogue lists enviroinfo@ec.gc.ca; A3 reports climatatlantique-climateatlantic@ec.gc.ca. Both should be tried.
