---
title: Level Design Metrics ProBuilder Greyboxing and Spatial Flow
tags: [level-design, metrics, greyboxing, probuilder, sightlines, landmarks, pacing, xkoster, unity6]
status: verified
---

<!-- tldr:start -->
- Lock character movement metrics in a `Gym_Metrics.unity` scene using **comfortable 1P/3P baselines** (`1.2-1.5 m W x 2.4 m H` 1P doors, `2.5-3.5 m` corridors, `3.0-3.5 m` ceilings); treat Pillar 07's narrower `1.0-1.2 m W x 2.1 m H` / `1.8-2.4 m` dimensions strictly as claustrophobic horror / grounded realistic overrides.
- Choose blockout tooling by workflow fit: **ProBuilder** (`com.unity.probuilder`) for rapid in-Unity collision/NavMesh/camera playtest iteration (with native Editor **Grid and Snap**; `ProGrids` is obsolete/removed), **Blender** for complex/organic kits evolving into production art, or **Sculta** for watertight programmatic CAD/mechanical/architectural meshes.
- For atmosphere- or hook-driven indies, pair iterative greyboxing (`грейбоксинг`) with a **1-room vertical-slice look-dev check** rather than blocking out the entire game untextured first; exempt puzzles, mazes, and tension corridors from mandatory 2-second exit sightlines.
- Audit traversal stretches for intentional experiential value (`смысловая нагрузка`) rather than accidental dead air (use a **2:30 semantic-load timer** and `10-20 s` beat check on action/platformer levels; exempt contemplative traversal and horror buildup). Alternate tight corridors and open vistas (`пейсинг`), follow the spatial guidance ladder, ban blind leaps of faith, and prune duplicate meaningless map paths.
<!-- tldr:end -->

# Level Design Metrics ProBuilder Greyboxing and Spatial Flow

A level is gameplay delivered through 3D space. Separate **spatial validation** (metrics, layout, sightlines, pacing) from **mass environmental art dressing**, while staying realistic for small indie teams whose lighting and visual hook are inseparable from feel. All Unity tooling notes target **Unity 6.7 LTS (`6000.7`)** and **Unity 6.3 LTS (`6000.3`)** (see `грейбоксинг`, `пейсинг`, and `диегетический` in [[Xkoster Game Design Vocabulary and Mental Models]]).

## 1. Character Metrics Gym and Cross-Pillar Scale Standard

Build a reusable `Gym_Metrics.unity` scene containing ruler blocks, stairs, ramps, cover walls, gap markers, and a `1x1x1` **`Unity-meter` reference cube** (`usE8OeLU7m4`).

**Cross-Pillar Canonical Metrics Rule**: The table below is the **comfortable 1P/3P navigation baseline** for UnityArtVault. The narrower dimensions in [[Asset Quality Rubric and Blind Critique]] and [[Multi-Genre Art Direction Profiles]] (`1.0-1.2 m W x 2.1 m H` doors, `1.8-2.4 m` halls, `2.6-3.0 m` ceilings) are **deliberate claustrophobic horror / grounded realistic genre overrides** - never pair narrow horror overrides with wide 3P cameras.

| Spatial Metric | Comfortable 1P / 3P Baseline | Genre Override / Camera Dependency |
| --- | --- | --- |
| Character capsule (stand / crouch) | `0.8 m dia x 1.8 m H` / `1.0 m H` crouch | Sets minimum collision clearance |
| Minimum doorway (1P vs 3P) | `1.2 - 1.5 m W x 2.4 m H` (1P); `1.8 - 2.4 m W x 2.8 - 3.2 m H` (3P) | Pillar 07 horror/realistic override: `1.0-1.2 m W x 2.1 m H` (1P only) |
| Standard corridor width | `2.5 - 3.5 m` (1P); `4.0 - 6.0 m` (3P / squad / combat) | Pillar 07 horror override: `1.8 - 2.4 m` (no wide 3P chase cam) |
| Ceiling height | `3.0 - 3.5 m` (1P); `4.5 - 6.0 m` (3P vertical clearance) | Pillar 07 realistic/horror override: `2.6 - 3.0 m` |
| Waist-high / full cover | `1.0 - 1.2 m` (crouch); `2.0 - 2.4 m` (standing) | Match muzzle/eye height so shots never clip cover |
| Max safe jump / ledge grab | Author gaps at **65% - 80%** of max measured horizontal reach | Never demand 98% pixel-perfect jumps outside challenge rooms |
| Max walkable stair / slope | Step offset `<= 0.35 - 0.45 m`; slope `<= 35 - 45 deg` | Match `CharacterController` and `NavMesh` agent settings |

Keep 1 Unity unit = 1 meter (`1:1` scale) so blockouts hand off cleanly to modular art kits in [[Asset Budgets by Genre and Platform]].

## 2. Blockout Tooling Choice (ProBuilder, Blender, Sculta) and 1-Room Look-Dev Slice

Select blockout tooling by workflow fit and honor explicit project preferences when a target repository standardizes on one tool:

| Tool | Best For | Key Strength |
| --- | --- | --- |
| **ProBuilder** (`com.unity.probuilder`) | Rapid in-Unity greyboxing | Instant collision, NavMesh, sightline, and camera playtest iteration inside Unity 6 |
| **Blender** | Complex, curved, or organic spaces | Evolves directly into modular UV-mapped production kits |
| **Sculta** | Deterministic CAD, mechanical, or architectural solids | Pure-Rust watertight booleans, lofts, gears, brackets, and fast multi-view studio checks |

When using Unity's official **`com.unity.probuilder`** package (verified for **Unity 6.7 LTS** and **Unity 6.3 LTS**; avoid archived CSG plugins like `SabreCSG`), **do NOT install `ProGrids`** (`com.unity.progrids` is obsolete/removed) - use Unity Editor's native Scene View **Grid and Snap** tools integrated directly with ProBuilder:
1. **Enable Unity Editor Grid and Snap** at `0.5 m` or `1.0 m` increments (`0.25 m` only for fine stairs/trim).
2. **Speed up rough blockouts**: use `Ctrl+Shift` dragging to snap props onto collider surfaces (`vdBbZVYzzgw`), and use a ProBuilder box with **inverted normals** to prototype quick interior rooms (`3SGzSTaTqtc`).
3. **Semantic greybox materials**: mid-grey = floor/walls; bright orange/yellow = climbable/interactive; deep blue/red = hazards/locked; warm emissive = light shafts/leading cues.
4. **Iterative indie workflow (relaxing AAA "greybox everything untextured first" dogma)**:
   - Blocking out an *entire* game untextured before art dressing makes sense for large AAA teams with separate LD/Art departments. For small indies, untextured blockouts + "gym levels" alone did NOT save *Prygunets* when platformer intuition was missing (`2WEPJV0AIYA`, `[22:01]`-`[24:05]`), and Sasha (*REPLACED*, `P43KvvisBp0`, `[02:50:01]`) warns you cannot verify combat feel or readability without representative art.
   - **Recommended indie sequence**: Paper/node graph (check zero soft-locks) -> **1-room vertical-slice look-dev check** (prove mood, lighting, readability, and feel in-engine early!) -> iterative greybox + art replacement per chapter/beat.

## 3. Fractal Scope Trap, 2:30 Audit, and Spatial Flow

- **Fractal level-design trap (`2WEPJV0AIYA`, `[00:00]`-`[03:01]`, `[14:05]`-`[21:01]`)**: In platformers/action adventures, "~10 story sections" explode fractally into 50+ micro-beats. Audit action/platformer slices with a live **2:30 semantic-load timer (`смысловая нагрузка`)** tracking points of interest per second (swaying grass, lever, puzzle, wildlife, vista). Flag accidental empty corridors lasting `> 10 - 20 s` without experiential payoff; exempt deliberate quiet traversal (*Journey*, *Shadow of the Colossus*, *Death Stranding*, liminal horror, contemplative walking sims) where sustained stillness is the intended aesthetic.
- **Spatial guidance ladder (`nvCqoMoFdfc`, `[02:05:02]`)**: Escalate subtlety intentionally: `0 = nothing -> 1 = yellow paint/explicit markers -> 2 = lighting pools -> higher = architectural walls, framing, and composition`.
- **Visual pacing (`визуальный пейсинг`, `5hzVJAaysxE`)**: Following *101 Things I Learned in Architecture School*, alternate tight corridors and open vistas - how a player *arrives* shapes the emotional impact of the reveal.
- **Real-world grounding and megastructures**: Ground impossible spaces in real architectural photo references (*Dark Souls* Anor Londo, Duke's Archives; `3E5hhwDa20w`). Use non-human-scale **megastructures** (*NaissanceE*; `ITZwL_iwpL4`) when targeting awe, existential dread, and curiosity.
- **Sightlines with genre exemptions**: Clear 2-3 second exit sightlines, macro landmarks ("weenies"), and foreground/midground/background framing work great in action/adventure hubs. **Deliberately exempt** puzzles, mazes, stealth routes, and claustrophobic horror corridors where temporary disorientation IS the desired experience.
- **Ban blind "leap of faith" jumps (`jbIEhnmP-Os`)**: Never force players to jump off-screen trusting the designer placed a floor below.

## 4. Gating, Critical Path, Loopbacks, and Meaningful Choices

- **Critical path vs optional branches**: Keep the main route readable while tucking optional rewards just off the sightline.
- **Intentional gating and loopbacks**: Show locked doors/broken bridges from both sides as curiosity hooks; connect late areas back to hubs with one-way valves or shortcuts to cut backtracking.
- **Prune duplicate parallel paths**: In *Slay the Spire 2*'s `ActMap` review (`h1xl0lxzE4s`, `[01:30:26]`), identical parallel pass-through nodes are pruned automatically - *"choice without meaning = bad game design."*

## Common Mistakes

- **Installing obsolete `ProGrids`**: Removed/deprecated; use native Unity Editor **Grid and Snap** tools.
- **Using tight `1.0 m` horror override doors with a 3P action camera**: Forces constant camera wall-clipping and breaks combat readability.
- **Greyboxing 10 hours untextured on an atmosphere-first indie**: Delays proving visual hook, lighting readability, and genre feel until months of rework are sunk.
- **Leaving 20-second empty walking corridors**: Players drop fast during dead air; catch it with the 2:30 semantic-load audit.
- **Blind leaps of faith or invisible walls**: Replace invisible colliders with readable physical barriers (sheer drop, rubble, locked grates) and always keep landing targets visible.
- **Shipping raw unoptimized ProBuilder prototypes as final art**: Treat ProBuilder meshes as structural guide or explicitly clean UVs, LODs, and shared trims before release.

## Checklist

- [ ] `Gym_Metrics` scene includes a `1x1x1` `Unity-meter` cube and locks comfortable 1P/3P baselines (or explicitly documented Pillar 07 horror/realistic overrides).
- [ ] Blockout tool matches workflow fit (ProBuilder with native Editor **Grid and Snap** and no `ProGrids`, Blender, or Sculta) and honors any project-level pipeline preference.
- [ ] Room connectivity graph confirms zero soft-locks and prunes meaningless identical parallel paths.
- [ ] Atmosphere/hook-driven projects run a **1-room vertical-slice look-dev check** alongside iterative greyboxing instead of deferring all art to the end.
- [ ] Traversal audited for intentional experiential value (2:30 semantic-load / `10-20 s` beat check on action/platformer levels; meditative/horror buildup explicitly exempted), alternating tight vs open spaces.
- [ ] Critical rooms use the spatial guidance ladder (architecture/lighting before yellow paint), zero blind leaps of faith, and exempt mazes/horror corridors from mandatory 2 s exit sightlines.

## Verified Primary References

- Robert Yang and contributors, *The Level Design Book* (CC BY-NC-SA 4.0): https://book.leveldesignbook.com/
- Unity 6.7 LTS & 6.3 LTS Manual, *ProBuilder Package* (`com.unity.probuilder`): https://docs.unity.com/en-us/engine/6000.7/manual/pack-safe/com-unity-probuilder and https://docs.unity.com/en-us/engine/6000.3/manual/pack-safe/com-unity-probuilder
- Unity 6.7 LTS Manual, *Scene View Grid Snapping*: https://docs.unity3d.com/6000.7/Documentation/Manual/GridSnapping.html
- Xkoster (2024), *ПУТЬ ИНДИ* (fractal scope trap, 2:30 semantic-load audit, blockout + gym-level limits): https://youtu.be/2WEPJV0AIYA (`[00:00]`-`[03:01]`, `[14:05]`-`[24:05]`)
- Xkoster & Sasha Barabanov (2026), *REPLACED* interview (art required to verify feel/readability): https://youtu.be/P43KvvisBp0 (`[02:50:01]`)
- Xkoster (2026), *Spatial guidance ladder*: https://youtu.be/nvCqoMoFdfc (`[02:05:02]`)
- Xkoster (2026), *Slay the Spire 2 code review* (`ActMap` meaningful-choice pruning): https://youtu.be/h1xl0lxzE4s (`[01:30:26]`)
- Xkoster Shorts: `Unity-meter` cube (https://youtu.be/usE8OeLU7m4), `Ctrl+Shift` snapping (https://youtu.be/vdBbZVYzzgw), ProBuilder inverted-normals rooms (https://youtu.be/3SGzSTaTqtc), visual pacing (https://youtu.be/5hzVJAaysxE), real-world *Dark Souls* architecture (https://youtu.be/3E5hhwDa20w), megastructures (https://youtu.be/ITZwL_iwpL4), leap of faith (https://youtu.be/jbIEhnmP-Os)
