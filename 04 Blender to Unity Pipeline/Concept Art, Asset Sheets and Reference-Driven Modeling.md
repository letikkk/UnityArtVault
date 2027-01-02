---
title: Concept Art, Asset Sheets and Reference-Driven Modeling
tags: [asset-sheet, model-sheet, turnaround, concept-art, visdev, blender, ассет, концепт, ракурсы]
status: local-guidance
---

<!-- tldr:start -->
- Validate proportions, silhouettes, joins, and material groupings visually before detailed production modeling of hero assets, interactive mechanisms, or multi-asset environment kits.
- Skip formal multi-view sheets for simple secondary props, jam prototypes, or quick blockouts; reserve turnaround sheets for pieces where silhouette, rigging, or fit across views matters.
<!-- tldr:end -->

# Concept Art, Asset Sheets and Reference-Driven Modeling

## Asset Sheet Contents and Scope

Gather references following [[Visual Research and Reference Gathering]]. Record the era, location, gameplay role, camera type, and typical viewing distance. For a new hero asset, interactive mechanism, or multi-asset environment kit, build a readable visual asset sheet (or reuse an approved project sheet covering the same family). Keep lightweight workflows for minor filler props or rapid prototypes instead of requiring formal turnaround approval for every crate or pencil.

- **Top band (lineup silhouette)**: overall silhouette of the kit next to a scale reference (human/character height). Verify height steps, part thicknesses, and straight-vs-curved rhythm.
- **Center (labeled scale views)**: one clear labeled drawing/render per asset type at shared scale. Tie each ID to the future asset filename. Show floor contact, attachment points, and moving clearances.
- **Bottom band (materials and joints)**: surface swatches, typical fasteners/joints, wear patterns, and allowed variants. Mark micro-detail visible only in close-ups.
- **Hero object turnaround**: add front, side, three-quarter, and rear views where needed. Note dimensions in meters, motion axes, collision bounds, and hand/grip contact points. Resolve conflicting view geometry before modeling.

## Illustrative Example: Classroom Kit Brief

An example brief for a school room asset sheet. Give each row a distinct silhouette and clear variant, prioritizing assets players see up close and touch directly:

| Series | Assets & Shared Trait | Variation & Storytelling Role |
| --- | --- | --- |
| DESK | Student desk, chair, teacher desk; bent tubular frame and bright edges | Chipped front edge, pulled-out chair, knee clearance underneath |
| TECH | Board, projector, computer; shared casing paint | Real button travel, visible cable run to outlet |
| ROOM | Radiator, windowsill, outlet, light switch | Brackets and wall gaps, readable interaction height |
| SMALL | Pencil case, notebook, pen, chalk | Clustered near active spot; one open case beside notes |
| STORY | Bulletin board, poster, clock, plant | Faded band behind poster or mark from a moved clock |

## Modeling Handoff (Blender / Sculta / Sourcing)

Decide between reusing cleared existing assets and bespoke authoring per [[From Blockout to Production-Ready Assets]]. For new hero shapes, test multiple silhouettes from the gameplay camera before detailing. On a desk, confirm tabletop overhang, legroom, and foot geometry. Block major masses first, then joints and edge bevels, then materials. Check the piece next to a neighboring chair and character proxy, and reuse approved sub-parts for background variants.

If a visual sheet cannot be drawn yet, label the table clearly as an asset-sheet brief and list unresolved shape decisions rather than calling text a finished visual sheet. Continue to [[From Blockout to Production-Ready Assets]].
