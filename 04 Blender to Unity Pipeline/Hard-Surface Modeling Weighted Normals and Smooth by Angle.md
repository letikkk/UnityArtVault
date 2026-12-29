---
title: Hard-Surface Modeling Weighted Normals and Smooth by Angle
tags: [blender, hard-surface, topology, weighted-normals, smooth-by-angle, bevels, unity6]
status: verified
---

<!-- tldr:start -->
- Legacy mesh-property `Auto Smooth` was removed in Blender 4.1+; in Blender 5.2 LTS / 5.3 (and 4.5 LTS), use the `Smooth by Angle` modifier or explicit `Mark Sharp` edges paired with `Weighted Normal`.
- Use 1-segment chamfer bevels plus `Weighted Normal` (`Keep Sharp = ON`, `Weighting Mode = Face Area`) on mid-poly hard-surface props to get razor-clean specular highlights in Unity 6 URP without baking unique normal maps.
- Export hard-surface custom split normals cleanly to Unity 6.7 LTS / 6.3 LTS by setting FBX `Smoothing = Normals Only` (or `Face`) and Unity Model Importer `Normals = Import` (never `Calculate`).
- Reserve strict quad loops and 3/5-edge pole relocation for deforming organic/character meshes; on static hard-surface props, prioritize silhouette accuracy, shading stability, and triangulated export parity.
<!-- tldr:end -->

# Hard-Surface Modeling Weighted Normals and Smooth by Angle

Clean hard-surface shading in Unity 6 URP relies on controlling vertex normals deliberately rather than throwing subdivision levels at flat metal boxes. Blender 4.1+ replaced the legacy Object Data `Auto Smooth` checkbox with a Geometry-Nodes-based `Smooth by Angle` modifier, changing how hard-surface modifier stacks must be ordered in Blender 5.2 LTS, Blender 5.3, and Blender 4.5 LTS.

## 1. Smooth by Angle vs Mark Sharp (Blender 4.5 LTS / 5.2 LTS / 5.3)

Running `Object -> Shade Auto Smooth` in Blender 4.5 LTS, 5.2 LTS, or 5.3 adds a `Smooth by Angle` modifier (Geometry Nodes asset) pinned to the bottom of the modifier stack instead of toggling a mesh flag.

| Technique | Best Use Case | Modifier Stack Placement | Caveat for Unity 6 Export |
| --- | --- | --- | --- |
| `Smooth by Angle` modifier (`Angle = 30-45 deg`) | Rapid blockout, boolean hard-surface iteration | Bottom of stack (above `Triangulate` if baking) | Must be evaluated on export (`Apply Modifiers = ON`) or applied manually before rig skinning |
| Manual `Mark Sharp` (`Ctrl+E -> Mark Sharp`) + `Shade Smooth` | Production baked props with intentional UV seam parity | Stored directly in mesh edge attribute `sharp_edge` | Survives without modifiers; remember every sharp edge needs a matching UV seam when baking normals |
| `Weighted Normal` modifier (`Keep Sharp = ON`) | Mid-poly chamfered props, trim-sheet kits, vehicles, sci-fi panels | Below `Bevel` and `Smooth by Angle`; above `Triangulate` | Writes explicit custom split normals (`custom_normal`); Unity MUST use `Normals = Import` |

## 2. Mid-Poly Bevel + Weighted Normals Workflow (No Unique Bake Required)

For architectural doors, steel lockers, machines, vehicles, and trim-sheet props (see [[Texel Density Trim Sheets and Modular Kits]]), face-weighted normals eliminate shading gradients across large flat panels without paying VRAM for unique baked normal maps.

1. Block out real silhouette proportions in Metric `1.0` (`1 BU = 1 m`) with clean boolean/inset cuts.
2. Add a `Bevel` modifier:
   - `Limit Method = Angle` (`30 deg`) or `Weight` (using `bevel_weight_edge` for per-edge width control).
   - `Segments = 1` (chamfer) for crisp game-ready edges, or `Segments = 2` with `Profile = 0.5` for hero close-up curved rims.
   - `Width`: `4 - 12 mm` for foreground cabinets/weapons; `15 - 30 mm` for large concrete/steel architecture so highlights read at 10 m.
   - Under `Shading`, check `Harden Normals` ONLY if you are NOT stacking a dedicated `Weighted Normal` modifier (prefer `Weighted Normal` for finer control across booleans).
3. Add a `Weighted Normal` modifier below `Bevel`:
   - `Weighting Mode = Face Area` (pushes vertex normals perpendicular to large flat panels, pushing all curvature onto the narrow bevel strip).
   - `Weight = 50` (increase to `75 - 100` if wide flat panels still show faint gradients).
   - `Keep Sharp = ON` (respects explicit `Mark Sharp` creases and `Smooth by Angle` splits).
4. Inspect with a glossy MatCap (`Studio` metallic matcap in Solid view) to spot pinched shading or micro-triangles immediately.
5. Before final export to Unity 6.7 LTS or 6.3 LTS:
   - Apply non-destructive modifiers (`Boolean -> Bevel -> Weighted Normal -> Triangulate` with `Keep Normals = ON`) on an export duplicate, or enable `Apply Modifiers = ON` during static FBX/GLB export.
   - In Unity Model Importer (`Model` tab), lock `Normals = Import` and `Tangents = Calculate Mikktspace`. Setting `Normals = Calculate` destroys all Blender face-weighted normals!

## 3. Boolean Cleanup and Static vs Organic Topology Rules

Stop confusing static hard-surface topology rules with deforming character topology rules:

| Criterion | Static Hard-Surface Prop | Deforming Organic / Character Mesh |
| --- | --- | --- |
| **Quads vs Tris** | Triangles and clean n-gons (triangulated on export) are fine on flat coplanar surfaces | All-quad edge flow required across every bending joint and facial region |
| **Boolean cleanup** | Merge vertices closer than `1-2 mm` (`M -> By Distance`), route cut corners to nearest support vertex so thin sliver triangles never form along curved bevels | Avoid raw booleans on deforming zones; retopologize cleanly over sculpt |
| **Poles (3-edge / 5-edge)** | Harmless on flat coplanar faces; keep poles off curved cylinder silhouettes where bevels pinch | Relocate 5-edge poles away from joint hinge lines (elbow/knee/mouth corners) onto rigid flat areas |
| **Density distribution** | Dense on curved silhouette arcs and chamfered bevels; sparse on flat walls/panels | Dense 3-loop rings at bending hinges (see [[Character Budgets Topology and Silhouette]]); sparse on straight limbs |
| **Subdivision (High-Poly)** | Support loops or `Bevel` modifier (`Segments = 2-3`, `Profile = 1.0` for sharp support) before `Subdivision Surface` | Even quad spacing following muscle anatomy so creases deform without pinching |

### Practical Boolean-to-Game-Mesh Hygiene

1. Keep live `Boolean` above `Bevel` in the stack, choosing the Blender 4.5 LTS / 5.2 LTS / 5.3 solver names: **`Manifold`** (new in 4.5 LTS, fast and reliable for watertight manifold cuts), **`Float`** (renamed from the removed legacy `Fast` solver), and **`Exact`** (for coplanar or non-manifold overlaps).
2. Turn on `Viewport Overlays -> Statistics` and `Face Orientation` (all visible faces solid blue; zero red inverted backfaces).
3. After applying Booleans, run `Mesh -> Clean Up -> Merge by Distance` (`0.0005 - 0.001 m`) and dissolve stray coplanar collinear vertices (`Limited Dissolve` cautiously, or knife-cut `K` clean quad/tri anchors to protect bevel edges).
4. Verify no floating zero-area sliver faces remain near cut corners before adding `Bevel` (slivers cause `Clamp Overlap` to collapse bevel width across the entire object to `0 mm`!).

## 4. Export Parity Checks (Blender 5.2 LTS / 5.3 -> Unity 6.7 LTS / 6.3 LTS)

- **FBX**: Set `Geometry -> Smoothing = Normals Only` (`mesh_smooth_type="OFF"` in Python; required for custom split/weighted normals) and `Apply Modifiers = ON` for static meshes; verify `Scale = (1, 1, 1)` per [[Blender Scene Setup Scale Axis and Pivots]].
- **GLB (glTF 2.0 + glTFast)**: Custom split normals export automatically when `Data -> Mesh -> Normals` is checked and `Apply Modifiers = ON`.
- **LOD downgrade rule**: On `LOD1`, strip micro-bevels (`< 8 mm`) and replace with simple sharp edges or baked normal fallback; never preserve 2-segment tiny bevels on `LOD2` where bevel edges sub-pixel alias and shimmer in Unity URP!

## Common Mistakes

- **Searching for the old Blender 3.x `Auto Smooth` checkbox in Object Data Properties**: Removed in Blender 4.1+; add the `Smooth by Angle` modifier or assign `Mark Sharp` + `Weighted Normal`.
- **Leaving `Bevel -> Clamp Overlap = ON` while one dirty boolean vertex sits 0.1 mm from an edge**: Silently shrinks every bevel on the entire mesh to zero width. Clean boolean vertices first or use `Weighted` bevels.
- **Putting `Weighted Normal` above `Bevel` or `Boolean`**: Downstream modifiers overwrite or invalidate custom split normals; `Weighted Normal` must sit below `Boolean` and `Bevel`.
- **Importing weighted-normal meshes with Unity `Normals = Calculate`**: Throws away Blender's custom split normals and turns crisp flat steel panels into puffy pillow-shaded balloons.
- **Over-obsessing about pure quads on flat static crates while leaving 6-sided cylinders on foreground pipes**: Spend triangles on curved silhouette edges and bevels, not flat interior grids.

## Checklist

- [ ] Modifiers ordered cleanly: `Boolean -> Bevel -> Smooth by Angle -> Weighted Normal (Keep Sharp = ON) -> Triangulate (Keep Normals = ON)`.
- [ ] Zero red faces in `Face Orientation` overlay; zero non-manifold slivers collapsing bevels.
- [ ] Metallic MatCap inspection passes with clean flat reflections and zero shading pinches.
- [ ] Static hard-surface props triangulated identically on export; organic meshes keep 3-loop quad flow around joints with poles off bend lines.
- [ ] Unity 6 Model Importer verified: `Normals = Import`, `Tangents = Calculate Mikktspace`, `Scale = (1, 1, 1)`.

## Verified Primary References

- Blender Manual (5.3 latest) - Weighted Normal Modifier: https://docs.blender.org/manual/en/latest/modeling/modifiers/normals/weighted_normal.html
- Blender 4.5 LTS Release Notes (modifier and modeling baseline): https://developer.blender.org/docs/release_notes/4.5/
- Blender 5.0 Release Notes: https://developer.blender.org/docs/release_notes/5.0/
- Polycount Wiki - Topology and Pole Management Reference: https://wiki.polycount.com/wiki/Topology
- Polycount Wiki - Normal Map and Smoothing Groups Reference: https://wiki.polycount.com/wiki/Normal_map
- Unity 6.7 LTS & 6.3 LTS Manual - Model Tab Import Settings (`Normals = Import`): https://docs.unity.com/en-us/engine/6000.7/manual/assets-and-media/asset-types/models/importing/fbximporter-model and https://docs.unity.com/en-us/engine/6000.3/manual/assets-and-media/asset-types/models/importing/fbximporter-model
