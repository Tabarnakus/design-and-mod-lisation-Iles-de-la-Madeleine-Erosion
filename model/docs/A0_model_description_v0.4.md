# A0 model v0.4 — round 4 (EXPLORATORY)

Date: 2026-12-10 · Branch A0 · Builds on v0.3 (accepted as exploratory). v0.1 is public at DOI 10.5281/zenodo.25057041. Earlier files are unchanged.
**Every run is labelled "exploratory".** It is not calibrated. **The predictions frozen in v0.1 (`A0_predictions_frozen.md`) are unchanged.** The settings found in §2 are *conditioned on A2 data already seen*: they narrow the plausible range, but they are not a validation.

---

## 1. Physics statement: diffusion, not advection
Under a fixed-angle wave climate, the one-line equation for a perturbation of a straight coast is a **diffusion equation**, with diffusivity ε = 2 Qmax Σ wₖ cos 2θₖ / D_active. A placement spreads in **both** directions at a rate set by ε. It is **not carried downdrift** by the background drift, because a uniform drift has no gradient and moves no sand into or out of any node.

Consequence: **an updrift placement cannot beat an in-reach placement of the same volume** unless one of the following holds:
- drift is **blocked** (headland, groyne, inlet), so the half of the placement that spreads downdrift is held in the reach (tested in §3);
- drift is **asymmetric**, through a non-uniform wave climate along the coast, curvature, or a sediment sink updrift.

Under the v0.1–v0.3 settings neither condition is present, which is why every run so far ranks in-reach above updrift. This is a property of the model class, not a measured fact about the Îles.

---

## 2. Conflict C-A0-1 — which settings agree with "no detectable change"
**Test case:** 110,000 m³ placed in the reach in 2023 (model year 1). Shoreline change from 2022 (year 0) to 2026 (year 4) in the reach.

**Criteria:**
- **strict**: max |change| in the reach ≤ 12.3 m;
- **lenient**: |mean change| ≤ 12.3 m;
- in addition, whether the sign matches A2's net retreat.

**Grid:** 1,536 settings, all valid. Sea level SL-0.87.
| Dimension | Values |
|---|---|
| Qmax | 10k, 30k, 100k, 300k m³/yr |
| D_active | 6, 10, 15 m |
| High-angle share | 0, 0.25 |
| Bruun factor | 25, 100 |
| Background retreat | 0.34, 0.98 m/yr |
| Share on active beach, f_active | 1.0, 0.6, 0.45, 0.3 |
| Cross-shore loss, k | 0, 0.1, 0.2, 0.4 /yr |

Overall: **1,420 settings are strict-consistent, 1,528 are lenient-consistent, and 976 also match the sign of A2's retreat.** Budget closure is ≤ 3 × 10⁻¹⁵.

**Each cause alone** (other causes held at baseline, D = 6–10 m; share of settings that are strict-consistent):
| Cause | Setting | Strict-consistent |
|---|---|---|
| Baseline (v0.1 case) | f = 1, k = 0, background 0.34 | 31 % |
| (a) only part of the volume on the active beach | f = 0.6 / 0.45 / **0.3** | 72 % / 88 % / **100 %** |
| (b) cross-shore loss offshore | k = 0.1 / 0.2 / **0.4** /yr | 50 % / 78 % / **100 %** |
| (c) higher background retreat | 0.98 m/yr | 41 % |
| (c) larger active depth | D = 15 m | 75 % |

**Reading:**
- **Each of (a) and (b) alone can resolve C-A0-1:** 30 % of the volume on the active beach, or an e-folding time of ~2.5 years for cross-shore loss.
- **(c) alone does not** resolve it, unless D ≥ 15 m and the drift is high.
- The data cannot tell (a) from (b): both reduce the beach signal by 2026. A repeat survey of the dune core and the nearshore would separate them. The ≈19,000 t in tubes and the CFIM 2024 report (level C) are both consistent with either.

## 3. Do the conclusions hold under the consistent settings?
`results/A0_v0.4_conclusions_under_consistent_settings.csv`: each of the 1,420 strict-consistent settings was rerun over 30 years. The same f_active and k apply to every placement in every scenario.

| Comparison | v0.3 (baseline settings) | v0.4, strict-consistent settings |
|---|---|---|
| In reach vs updrift, 110k: time-mean protection | in reach better in 100 % | **in reach better in 100 %** (+0.03 to +4.6 m) |
| GE campaign in reach vs updrift | in reach better in 100 % | **in reach better in 100 %** (+0.04 to +8.2 m) |
| Single in-reach vs annual, 110k: time-mean protection | single better in most pairs | **single better in 51 %** (−2.3 to +2.3 m) |
| GE campaign at once vs annual: time-mean protection | campaign better in 75–81 % | **campaign better in 40 %** (−3.9 to +3.9 m) |
| Campaign vs annual: retained at year 30 | annual higher | **annual higher in 100 %** (by 0.01–0.76) |
| Erosion beyond the reach caused by a placement | 0 m | **0 m** (≤ 1.4 × 10⁻¹⁴) |

**What changes:**
- **"Place in the reach, not updrift" is robust**: it is unchanged under every consistent setting.
- **"One campaign at once beats annual" weakens and becomes setting-dependent.** It holds mainly when cross-shore loss is small and drift is high. The campaign is better in time-mean protection in 77 % of settings with k = 0, but only 5 % with k = 0.4. By drift rate: 2 % at Qmax 10k and 69 % at Qmax 300k. A large placement exposes more sand above the 2026 line to cross-shore loss, while annual placements expose less at any one time.
- So **whether the 2023 placement went offshore (cause b) or into the dune core (cause a) decides between a campaign strategy and an annual strategy.** It is the most decision-relevant unknown found so far.

## 4. Downdrift barrier (headland / groyne): where an updrift feeder can work
`results/A0_v0.4_barrier.csv`.
- **Barrier:** at the downdrift end of the 1 km reach, with bypass 0 (full) or 0.5. The structure sets the transport at its face (bypass × transport arriving from updrift), so that face is excluded from the validity check.
- **Other settings:** low angle, SL-0.87, Bruun 25, f = 1, k = 0. All runs are valid.

| Scenario, vs S0 with the same barrier | No barrier | Barrier, bypass 0 or 0.5 |
|---|---|---|
| S2a updrift: retained at year 30 | 0.09–0.27 | 0.09–0.35 |
| S2a updrift: time-mean protection (m) | 0.0–2.7 | 0.0–5.2 |
| S2a vs S1 (annual), time-mean | S2a worse in all | **S2a better at Qmax 300k (both D)**; worse at lower drift |
| S2a vs S2b (in reach), time-mean | S2a worse in all | **S2a still worse in all** |

- **An updrift feeder works once the downdrift spreading is held.** The sand that would leave the reach is trapped, and at high drift the feeder beats annual placement. **It still does not beat the same volume placed in the reach**, because the barrier traps that sand as well.
- **The barrier's own cost is large.** Compared with no barrier, the idealised barrier causes **90–825 m of extra retreat downdrift of it by 2056**, with a mirror fillet of the same size updrift. That violates the "no erosion beyond the target reach" criterion by far. This is the classic groyne trade-off. The barrier here has infinite length (it never fills and bypasses), so these numbers are upper bounds. A real headland or groyne of finite length would cut them, but not remove them.
- In the barrier runs, the "years at or seaward of the 2026 line" comes mostly from the barrier trapping natural drift, not from the placements.

## 5. Route 199 shoulder sand as an aeolian loss
**Input:** ~2,500 m³/yr (5,000 t) of Route 199 shoulder sand, reused at Dune du Nord (GHD 2016, level B, ministry staff communication).
- **Use:** a loss from the beach to the road account, along the reach only.
- **Rates:** {0, 2.5, 5.0} m³/m/yr. 2.5 assumes all 2,500 m³/yr comes from this 1 km reach, an upper bound per metre. 5.0 is a ×2 stress test.
- **Other settings:** low angle, SL-0.87, Bruun 25. File: `results/A0_v0.4_aeolian_route199.csv`.

**Note on the input:** 5,000 t ÷ 2,500 m³ implies 2.0 t/m³. That is high for loose sand, so at least one of the two figures is rounded. Logged as a minor conflict, **C-A0-2**. The m³ figure was used, with no density applied.

**Results:**
- **In-reach loss over 30 years: 75,000 m³ at 2.5 m³/m/yr** (150,000 m³ at ×2). That is **68 % of the 110,000 m³ placement**, and 0.68× the annual S1 rate (3,667 m³/yr).
- S0 storage loss in the reach grows from 114,000–190,000 m³ to 139,000–254,000 m³ (2.5) and 163,000–318,000 m³ (5.0).
- **Project-effect metrics barely change** (retained fraction, time-mean protection), because the loss acts on every scenario equally.
- **Route 199 protection does drop:** the maximum years at or seaward of the 2026 line for S2b go from 11 to 8 (at 2.5) and to 7 (at 5.0).
- **Implication:** sand blown onto the road is a loss of the same order as a whole placement. Keeping it on the beach–dune system is worth almost as much as the placement itself. **Fences + vegetation remain unmodelled:** no trapping-efficiency data exists, so the gain from fences cannot be computed.

## 6. Inputs that could not be used (adds to v0.2 §4 and v0.3 §6)
| Input | Reason |
|---|---|
| Route 199 sand removed along which length | Not given. The whole 2,500 m³/yr was put on the 1 km reach (upper bound). |
| Trapping efficiency of fences / vegetation | Not available. The fences scenario is still not run. |
| Split of the 2023 placement between active beach, dune core and tubes | Not available. Run as f_active 0.3–1.0. |
| Measured cross-shore loss rate (CFIM 2024 is qualitative, C) | Run as k 0–0.4 /yr (assumed first-order form). |
| Real headland / groyne geometry near the reach | Not available. The barrier is idealised (infinite length, fixed bypass). |

## 7. Corrections made during this round
1. **First barrier run:** every barrier run was INVALID. The validity check was scoring the shoreline step at the barrier face, and the bypass was computed from that step's angle. Fixed: at the barrier face the structure sets the transport (bypass × transport arriving from updrift), and that face is excluded from the validity check. All barrier results above come from the corrected code.
2. After the fix, the full v0.4 table (consistency and conclusions) was **rerun with the corrected code**. The corrected code is identical whenever there is no barrier. All v0.4 CSVs come from the final code.

## 8. Files
- `code/experiment_v0_4.py` — ModelV4 (barrier, cross-shore loss, aeolian loss, split placement; all fluxes booked in the ledger) and all four studies.
- `tests/test_experiment_v0_4.py` — 6 tests: budget closed with all v0.4 fluxes; inactive share counted; barrier blocks transport; aeolian loss = rate × length × time; cross-shore loss reduces the signal; label. All 27 project tests pass.
- `results/A0_v0.4_C-A0-1_consistency.csv` (1,536 rows), `results/A0_v0.4_conclusions_under_consistent_settings.csv`, `results/A0_v0.4_barrier.csv`, `results/A0_v0.4_aeolian_route199.csv`.
