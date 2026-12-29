---
title: Blender Scene Setup Scale Axis and Pivots
tags: [blender, unity6, scale, axis, pivot, fbx, workflow]
status: verified
---

<!-- tldr:start -->
- Work in Blender with Metric units and Scale 1.0 (`1 BU = 1 m`); never double-convert axes between exporter and Unity.
- Run `Apply -> Rotation & Scale` (`Ctrl+A`) on every mesh before export so Unity reads `Scale (1, 1, 1)` instead of `100` or `-1`.
- Place pivots deliberately: bottom-center for props/trees, exact hinge line for doors/lids, bottom-grid corner for modular architecture, ground between feet for characters.
- Face front of characters and vehicles toward `-Y` in Blender so they face `+Z` forward inside Unity after standard FBX conversion.
<!-- tldr:end -->

# Blender Scene Setup Scale Axis and Pivots

Half of all broken Blender-to-Unity assets happen before a single shader exists: rotated meshes, `100x` scale transforms, inside-out normals, and doors swinging from the origin of the street.

## Scene Units and Axis Mapping

| Setting | Blender Value | Unity Equivalent |
| --- | --- | --- |
| Unit System | `Metric` | `1 Unity Unit = 1 meter` |
| Unit Scale | `1.0` | `1.0` |
| Up Axis | `+Z` | `+Y` |
| Forward (model front faces) | `-Y` (looking from Front Ortho Numpad 1) | `+Z` (Unity forward) |
| Model Right Axis | `-X` (Right side of character facing `-Y`; `+X` is viewer-right in Front Ortho) | `+X` (Unity model Right; FBX importer negates X for RH -> LH conversion) |

Critical rule: verify scale and forward direction with a single 2 m x 1 m x 0.5 m asymmetric L-arrow test cube on every new project. Do **not** both rotate geometry 90 degrees manually AND swap exporter axes - you will double-convert! For static FBX meshes that still import with a `-90` X root rotation, enable Unity 6 Model Importer's native **`Bake Axis Conversion`** checkbox (`Model` tab) to bake axis conversion directly into mesh vertices for a clean `(0, 0, 0)` root rotation without Blender's experimental `Apply Transform`.

## Pivot Placement Rules by Asset Type

| Asset Type | Required Pivot Location | Why |
| --- | --- | --- |
| Ground props (lamps, bins, chairs, benches) | Bottom-center (`Z = 0` at ground contact) | Snaps cleanly to terrain/floor with zero floating |
| Doors, gates, chests, cabinets | Exact vertical hinge axis at bottom or mid-hinge | Rotating `Y` in Unity swings cleanly without clipping the frame |
| Modular wall / floor pieces | Exact bottom-left outer grid corner `(0,0,0)` | 90-degree rotations align seamlessly on `0.25-1.0 m` grid |
| Characters / NPCs / creatures | Ground center directly between feet `(0,0,0)` | Ground checks, NavMeshAgent height, and root motion stay grounded |
| Handheld first-person props (phone, mug, tool) | Exact palm / grip anchor point | Parent attachment aligns with hand bone with zero trial-and-error offsets |
| Trees & foliage | Base of trunk sunken `0.05-0.10 m` below `Z = 0` | Prevents exposed floating roots on gently sloped hillsides |

## Pre-Export Normals and Transform Checklist

In Blender:
1. Turn on **Overlays -> Face Orientation** (blue = front/outward, red = inverted/backface). Fix any red faces with `Shift+N` (`Recalculate Outside`) - inverted faces look invisible in Unity single-sided shaders!
2. Inspect for negative object scale (`-1` from mirroring without applying). Negative scale flips normals inside out during export even if Face Orientation looks blue!
3. Run `Object -> Apply -> Rotation & Scale` (skip `Location` if using local prop origin, or move origin deliberately to pivot first).
4. Put non-game helpers (`Cameras`, `Lights`, `Guidance_Empties`, `Reference_Photos`) in a separate excluded collection so exports stay spotless.

## Common Mistakes

- Mirroring a door or building wing using `Scale X = -1` and exporting without applying scale: normals invert silently or Physics colliders reject negative scale in Unity.
- Forgetting to move the pivot to the hinge before freezing transforms: scripts end up creating wrapper parent `GameObject` hacks around every single door.
- Modeling in centimeters (`Unit Scale = 0.01`) without adapting FBX scaling: imports as tiny specks or requires Unity `Scale Factor = 100` everywhere.

## Checklist

- [ ] Blender Scene Units = `Metric`, Scale `1.0`.
- [ ] All meshes show pure blue in Face Orientation overlay.
- [ ] Zero negative scales; Rotation & Scale applied (`1,1,1`).
- [ ] Model fronts face `-Y` in Blender (`+Z` in Unity).
- [ ] Pivots placed according to asset type table.
- [ ] Helper collections excluded from game export.

## Verified Primary References

- Blender Manual (5.3 latest) - FBX Import/Export and Axis Conversion: https://docs.blender.org/manual/en/latest/files/import_export/fbx.html
- Unity 6.7 LTS & 6.3 LTS Manual - Model Import Settings (`Bake Axis Conversion`): https://docs.unity.com/en-us/engine/6000.7/manual/assets-and-media/asset-types/models/importing/fbximporter-model and https://docs.unity.com/en-us/engine/6000.3/manual/assets-and-media/asset-types/models/importing/fbximporter-model
