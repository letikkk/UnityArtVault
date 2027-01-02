---
title: Character Budgets Topology and Silhouette
tags: [characters, topology, blender, silhouette, budgets, rigging]
status: verified
---

<!-- tldr:start -->
- Build clean quad edge loops flowing around muscles and joints; add 3 evenly spaced loops across every bending elbow, knee, finger knuckle, and shoulder.
- Prioritize silhouette and head/shoulder readability at actual gameplay camera distance before modeling micro facial wrinkles.
- Keep characters in a relaxed A-pose (arms 30-45 deg down) or clean T-pose with slightly bent elbows/knees so IK solvers know the bend direction.
- Budget bone counts carefully (starting heuristics): `18-32` bones for PSX/retro NPCs, `45-70` for standard Unity Humanoid, `70-120` for hero rigs with facial/cloth bones.
<!-- tldr:end -->

# Character Budgets Topology and Silhouette

A sculpted hero character that looks great in a static ZBrush turntable falls apart in game the instant it raises an arm or runs away from a monster. Clean deformation topology matters more than raw polygon count.

## Triangle and Bone Budgets

| Style Tier | Total Triangles | Bone Count | Texture Set |
| --- | --- | --- | --- |
| PSX / Retro Low-Poly Character | `300 - 1,200 tris` | `18 - 32` | Single `128x128` or `256x256` atlas |
| Stylized Indie Hero | `4,000 - 15,000 tris` | `45 - 70` | One `1024` or `2048` body + optional hair/prop |
| Semi-Realistic PBR Hero | `12,000 - 35,000 tris` | `70 - 120` (w/ facial/cloth; `45 - 70` base) | `2048` head/skin + `2048` clothes/gear |
| Background Crowd / Distant NPC | `150 - 3,000 tris` | `15 - 30` | Shared low-res texture atlas |

## Joint Deformation Loop Rules

Every hinge joint (elbow, knee, finger, ankle, wrist) needs **3 dedicated loops** straddling the pivot:
- Center loop directly on the bone joint hinge line.
- One support loop slightly above and one slightly below the hinge (~1.5-2.5 cm spacing on a human wrist/elbow, ~3-4 cm on a knee).
- On the *outer* side of a sharp bend (back of elbow, front of knee), slightly pinch extra fan volume or diamond-cut an extra loop so bone skinning never collapses flat to paper thin!
- On the **shoulder** (`deltoid` cap), keep continuous concentric loops wrapping over the collar-to-armpit transition so lifting the arm to 90 degrees does not tear a dark dent across the armpit.

## Modeling Posture for Clean Auto-Rigging & Retargeting

- **Neutral A-Pose** (preferred for realistic/jacketed characters): arms lowered `30-45 deg` from horizontal so shoulder cloth drapes naturally instead of pinching at resting pose.
- **T-Pose** (easiest for clean PSX/Mixamo mapping): horizontal straight arms.
- **Subtle pre-bend**: angle elbows backward ~5 deg and knees forward ~5 deg in rest pose so Unity/Blender IK knows which direction to bend (never dead straight or backwards!).
- Separate overlapping garments? Delete completely hidden skin polygons underneath jackets, boots, and pants! Saves triangles and prevents flesh clipping through coats during extreme sprints!

## Worked Example: PSX Rainy Night Urban NPC ("Guy in Blue Jacket")

- Budget: ~680 tris, `22` bones (`root`, `pelvis`, `spine`, `chest`, `neck`, `head`, L/R `clavicle`, `upper arm`, `forearm`, `hand`, `thigh`, `shin`, `foot`, `toe`), single `256x256` atlas (`Point` filter).
- Readability cues: high-contrast desaturated navy-blue hooded jacket silhouette (`#2c4161`), pale warm skin head (`#c7a790`), dark charcoal pants (`#2a2d33`) so the upper torso pops sharply against dark indigo fog `#090e18`!
- Avoid tiny loose straps or thin fingers (mitten hand silhouette reads far cleaner at `480x270`!).
- Hidden torso under jacket deleted; elbows and knees built with 3-loop bends (no spaghetti twists on chase sprint!).

## Common Mistakes

- Using automated decimation or raw voxel remesh directly as the rigged game mesh: triangles shatter across joints and twist hideously during walk cycles.
- Modeling shoulders glued tightly to the hips: vertex weights bleed torso onto arm bones and rip the armpit open when raising hands.
- Leaving inner skin meshes under tight jackets: causes pink/beige skin patches to clip through coats during crouch and sprint animations.
- Exceeding `4 bone weights per vertex`: Unity drops weaker weights silently (unless explicitly configured up to `Unlimited` / `Skin Weights` override), shifting seams.

## Checklist

- [ ] Character built to Art Bible proportions (`1.65 - 1.85 m` realistic humanoid baseline; stylized chibi/toon, creatures, animals, and bosses follow their own Art Bible scale), feet/base planted at `Z = 0`.
- [ ] Joint topology matches style tier: `3` clean quad loops for mid/high-poly characters, or collapsible diamond/triangle joints (`2` inner / `3` outer edges) for PSX low-poly (`300-1,200 tris`).
- [ ] Rest pose includes slight natural elbow/knee bend.
- [ ] Hidden inner body polygons deleted under solid clothes.
- [ ] Single readable silhouette pops against background lighting value key.
- [ ] Triangle and bone count fit chosen genre row.

## Verified Primary References

- Polycount Wiki - Character Topology and Joint Loops: https://wiki.polycount.com/wiki/Limb_Topology
- Unity 6.7 LTS Manual - Humanoid Avatar Setup and Skin Weights: https://docs.unity.com/en-us/engine/6000.7/manual/animation-section/animation-mecanim/avatar-creationand-setup
- Blender Manual (5.3 latest) - Armature Skinning and Weight Painting: https://docs.blender.org/manual/en/latest/animation/armatures/skinning/index.html
