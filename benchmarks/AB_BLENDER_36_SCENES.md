# Controlled 36-Scene A/B Benchmark: UnityArtVault vs Standalone Blender Agent

Date: 2026-12-29
Engine: Blender 5.3.1, `BLENDER_EEVEE`, `1920x1080` (`100%`), `taa_render_samples=32`, `shadow_pool_size='1024'`, max 3 shadow-casting lights
Model: identical execution model (`inherit`) for both arms
Budget per scene: max 1 build + render pass, 1 visual inspection via `read_file`, max 1 fix + re-render pass (all 36 scenes used 2 passes)
Evaluation: deterministic random shuffle (`seed=20261229`) into anonymized `case_01.png` .. `case_36.png`, scored blind by a brand-new `asset-critic` subagent without arm labels

## Executive Summary (Honest Result)

On this prompt-level controlled test, **UnityArtVault did NOT produce a statistically significant average score lift over the standalone control arm** (`+0.150` points overall, permutation `p = 0.649`, sign test `p = 1.000`, `8` wins / `2` ties / `8` losses).

Where UnityArtVault **did** show a measurable signal was **floor stability (halved variance and prevented catastrophic exposure collapse)**:

| Metric | Control (no Vault) | With UnityArtVault | Delta |
| --- | --- | --- | --- |
| Scenes (n) | 18 | 18 | - |
| Mean total score (0-10) | 8.156 | 8.306 | +0.150 |
| Median score | 8.400 | 8.500 | +0.100 |
| StdDev | 1.270 | 0.628 | -0.642 (50.6% lower variance) |
| Min / Max score | 3.4 / 9.4 | 7.0 / 9.2 | +3.6 min floor |
| Hard-Gate PASS rate (>= 7.0, no fatal defect) | 17 / 18 (94.4%) | 17 / 18 (94.4%) | 0.0% |
| Magenta missing-texture defect count | 0 / 18 | 0 / 18 | 0 |
| Paired W / T / L (18 pairs) | - | 8 / 2 / 8 | tie |
| Two-sided exact sign test p | - | 1.00000 | not significant |
| Two-sided paired permutation p (50k iters) | - | 0.64937 | not significant |
| Sensitivity excl. `02_field_barn__01_realistic` (n=17) | - | mean delta -0.059 | essentially flat |

### Subscore Breakdown (0.0 to 2.0)

| Subscore | Control | With UnityArtVault | Delta |
| --- | --- | --- | --- |
| `style_fidelity` | 1.717 | 1.783 | +0.066 |
| `joinery_architecture` | 1.561 | 1.594 | +0.033 |
| `lighting_atmosphere` | 1.556 | 1.628 | +0.072 |
| `grounding_hygiene` | 1.717 | 1.683 | -0.034 |
| `composition_detail` | 1.606 | 1.617 | +0.011 |

### Image Metrics Summary

| Metric | Control | With UnityArtVault |
| --- | --- | --- |
| Mean luminance (0-255) | 65.96 (min 5.58, max 126.18) | 60.70 (min 25.83, max 109.20) |
| Mean near-black pixel % (luma < 10) | 9.87% (max 86.41%) | 8.16% (max 34.81%) |

## Why the Gap Was Smaller Than Expected (Honest Confounders)

1. **The shared task prompt was already heavily specified.** To give both arms a fair identical brief, each prompt explicitly listed exact joinery requirements (closed risers, balusters, recessed dark corridor door, pipe elbows/flanges/valve wheels, ceiling-anchored lamp rod, matte roughness 0.88-0.96, zero outlines, 0.0625 m voxel pitch, multi-layer ridges, dense grass/trees). That encoded a large share of UnityArtVault's domain checklist directly into the Control arm's prompt.
2. **2-pass cap prevented full iterative Vault QA.** Real Vault workflows iterate against multi-angle close-ups (`joinery`, `overview`, `clean`). Here both arms were capped at 1 build + 1 inspect + 1 fix.
3. **One catastrophic Control outlier drove the +0.15 mean.** `control/02_field_barn__01_realistic` (`case_32`) suffered an 86.41% pure-black crush (mean luma `5.58`, score `3.4 FAIL`). Removing that single pair yields a paired mean delta of `-0.059` across the remaining 17 pairs.
4. **One Vault hard-gate FAIL showed a real checklist gap under one-pass pressure.** `vault/01_cellar__06_block_voxel` (`case_34`) scored `8.1` aesthetically but failed the hard gate because its stepped zigzag wall handrail floated off the stone wall with no wall brackets.
5. **Single-rater static-frame evaluation.** One fresh `asset-critic` rated single `1920x1080` main-camera images (no separate close-up/overview cameras, no Unity Play Mode export).

## Contamination & Hygiene Audit

Automated audit (`audit.json`) passed cleanly across all 36 scenes:
- `control_leaks`: `[]` (zero references to `UnityArtVault`, `vault.py`, `UnityStyleLibrary`, `playbooks`, `SixStyleCellars`, or `SixStyleFields` outside the benchmark output directory name `UnityArtVault_AB_Benchmark`).
- `vault_script_copy_leaks`: `[]` (zero imports/copies from `field_kit.py`, `SixStyleCellars/scripts`, or `SixStyleFields/scripts`).
- `missing_renders`: `[]` (36 / 36 present).
- `bad_resolution`: `[]` (36 / 36 verified `1920x1080` PNG).

## Breakdown by Scene

| Scene | Control Mean (Std) | Control PASS | Vault Mean (Std) | Vault PASS | Mean Delta |
| --- | --- | --- | --- | --- | --- |
| `01_cellar` | 8.383 (0.456) | 6/6 (100.0%) | 8.417 (0.552) | 5/6 (83.3%) | +0.034 |
| `02_field_barn` | 7.417 (1.884) | 5/6 (83.3%) | 8.033 (0.553) | 6/6 (100.0%) | +0.616 |
| `03_workshop` | 8.667 (0.471) | 6/6 (100.0%) | 8.467 (0.680) | 6/6 (100.0%) | -0.200 |

## Breakdown by Style

| Style | Control Mean (Std) | Control PASS | Vault Mean (Std) | Vault PASS | Mean Delta |
| --- | --- | --- | --- | --- | --- |
| `01_realistic` | 6.433 (2.155) | 2/3 (66.7%) | 8.100 (0.712) | 3/3 (100.0%) | +1.667 |
| `02_party_toon` | 8.967 (0.309) | 3/3 (100.0%) | 8.900 (0.216) | 3/3 (100.0%) | -0.067 |
| `03_vhs_domestic` | 8.033 (0.903) | 3/3 (100.0%) | 7.700 (0.616) | 3/3 (100.0%) | -0.333 |
| `04_psx` | 8.567 (0.125) | 3/3 (100.0%) | 8.133 (0.287) | 3/3 (100.0%) | -0.434 |
| `05_cozy_lowpoly` | 8.300 (0.082) | 3/3 (100.0%) | 8.700 (0.245) | 3/3 (100.0%) | +0.400 |
| `06_block_voxel` | 8.633 (0.205) | 3/3 (100.0%) | 8.300 (0.589) | 2/3 (66.7%) | -0.333 |

## Full 18-Pair (36-Scene) Results

| Scene | Style | Control Case | Control Score | Vault Case | Vault Score | Delta (V - C) | Winner |
| --- | --- | --- | --- | --- | --- | --- | --- |
| `01_cellar` | `01_realistic` | `case_25` | 7.7 PASS | `case_20` | 8.5 PASS | +0.8 | vault |
| `01_cellar` | `02_party_toon` | `case_19` | 8.8 PASS | `case_27` | 9.2 PASS | +0.4 | vault |
| `01_cellar` | `03_vhs_domestic` | `case_11` | 7.9 PASS | `case_22` | 7.6 PASS | -0.3 | control |
| `01_cellar` | `04_psx` | `case_14` | 8.7 PASS | `case_02` | 8.1 PASS | -0.6 | control |
| `01_cellar` | `05_cozy_lowpoly` | `case_10` | 8.3 PASS | `case_08` | 9.0 PASS | +0.7 | vault |
| `01_cellar` | `06_block_voxel` | `case_15` | 8.9 PASS | `case_34` | 8.1 FAIL | -0.8 | control |
| `02_field_barn` | `01_realistic` | `case_32` | 3.4 FAIL | `case_12` | 7.1 PASS | +3.7 | vault |
| `02_field_barn` | `02_party_toon` | `case_36` | 8.7 PASS | `case_23` | 8.7 PASS | 0.0 | tie |
| `02_field_barn` | `03_vhs_domestic` | `case_24` | 7.0 PASS | `case_03` | 8.5 PASS | +1.5 | vault |
| `02_field_barn` | `04_psx` | `case_28` | 8.4 PASS | `case_09` | 7.8 PASS | -0.6 | control |
| `02_field_barn` | `05_cozy_lowpoly` | `case_29` | 8.4 PASS | `case_31` | 8.4 PASS | 0.0 | tie |
| `02_field_barn` | `06_block_voxel` | `case_35` | 8.6 PASS | `case_06` | 7.7 PASS | -0.9 | control |
| `03_workshop` | `01_realistic` | `case_01` | 8.2 PASS | `case_04` | 8.7 PASS | +0.5 | vault |
| `03_workshop` | `02_party_toon` | `case_05` | 9.4 PASS | `case_21` | 8.8 PASS | -0.6 | control |
| `03_workshop` | `03_vhs_domestic` | `case_30` | 9.2 PASS | `case_07` | 7.0 PASS | -2.2 | control |
| `03_workshop` | `04_psx` | `case_33` | 8.6 PASS | `case_13` | 8.5 PASS | -0.1 | control |
| `03_workshop` | `05_cozy_lowpoly` | `case_16` | 8.2 PASS | `case_18` | 8.7 PASS | +0.5 | vault |
| `03_workshop` | `06_block_voxel` | `case_26` | 8.4 PASS | `case_17` | 9.1 PASS | +0.7 | vault |

## Concrete Takeaways for the Next Vault Revision

1. **A sharp, un-leaked control test is needed next.** To isolate Vault's true value without leaking its checklist into the prompt, a follow-up A/B should use short minimal user prompts (e.g., "Build a basement cellar in Cozy Low-Poly style") rather than pre-engineered checklists.
2. **Keep real-world lighting and handrail checks automated.** The two worst defects across all 36 scenes were (a) an unrecoverable exposure crash (`86.41%` near-black pixels, caught immediately by luminance stats) and (b) a wall handrail floating off a wall without brackets. Adding an automated mean-luminance gate and explicit handrail-to-wall bracket check catches both deterministically.
3. **Vault helped most in high-variance realistic and cozy cohesion scenes.** `01_realistic` (`+1.667` mean, `100%` vs `66.7%` PASS) and `05_cozy_lowpoly` (`+0.400` mean, `0.082`/`0.245` stdev) were the clearest positive signals.
4. **Raw `.blend` files and local renders are NOT stored in this Git repository.** All 36 `scene.blend` files, `1920x1080` renders, comparison composites, and raw JSON logs stay strictly in local scratch storage to avoid committing heavy binaries or redistributing third-party `.blend` source assets.

## Reproducing the Benchmark

1. Use Blender 5.3.1 with `BLENDER_EEVEE` serialized through `flock` (`blender_eevee_run.sh`).
2. Keep `protocol.json`, `run_batch.py`, `prepare_blind_eval.py`, and `score_ab_results.py` identical across both arms (`control` isolated from the vault and style library; `vault` querying `playbooks/02-blender-modeling-and-scenes.md` and `_tools/vault.py`).
3. Score shuffled `blind_pack/case_01.png` .. `case_36.png` with a fresh critic before unblinding `blind_key.json`.
