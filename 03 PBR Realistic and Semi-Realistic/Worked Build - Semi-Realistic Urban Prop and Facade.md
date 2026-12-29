---
title: Worked Build - Semi-Realistic Urban Prop and Facade
tags: [worked-build, pbr, blender, baking, lod, unity6, urp]
status: verified
---

<!-- tldr:start -->
- End-to-end PBR prop workflow for Blender 5.2 LTS / 5.3 (and 4.5 LTS) to Unity 6.7 LTS / 6.3 LTS URP: clean blockout -> high-poly chamfered detail -> low-poly game mesh -> hardened UV seam splits -> synced MikkTSpace cage bake -> URP MetallicSmoothness pack -> `_LOD0`/`_LOD1`/`_LOD2` + collision proxy.
- Target specs for a hero urban prop (for example, steel electrical cabinet): 2,200 tris LOD0, 1024x1024 texture set (512 px/m), weighted normals on flat panels, and zero wavy bake skews.
- Unity does NOT auto-convert Unreal's `UCX_` prefix into colliders on import: either swap proxy child meshes manually to `BoxCollider`/`MeshCollider` or install a lightweight `AssetPostprocessor` that strips `MeshRenderer` and attaches a convex `MeshCollider` on `COL_`/`UCX_` children.
- Always test inside Unity 6 URP under both neutral overcast daylight and dramatic grazing night point lights.
<!-- tldr:end -->

# Worked Build - Semi-Realistic Urban Prop and Facade

Follow this complete sequence when creating a realistic or semi-realistic urban prop (electrical cabinet, mailbox, vending machine, fire hydrant, utility kiosk) ready for Unity 6 URP.

## Example Target: Street Electrical Cabinet (`SM_ElecCabinet_01`)

- Real dimensions: `0.90 m` wide x `0.45 m` deep x `1.65 m` tall (sits on `0.15 m` concrete plinth).
- Target budgets:
  - `LOD0`: ~2,200 tris (`SM_ElecCabinet_01_LOD0` - hinges, handle recess, vents, padlock clasp, chamfered bevels).
  - `LOD1`: ~950 tris (`SM_ElecCabinet_01_LOD1` - smaller bevels collapsed, thin handle simplified).
  - `LOD2`: ~240 tris (`SM_ElecCabinet_01_LOD2` - box + plinth silhouette).
  - Collision proxy: `COL_SM_ElecCabinet_01` (simple 12-tri convex box matching plinth + body; see Step 5 for Unity import handling - do NOT expect Unity to auto-wire Unreal's `UCX_` prefix natively).
  - Textures: `1024x1024` shared or hero (`T_ElecCabinet_BC`, `T_ElecCabinet_N`, `T_ElecCabinet_MS`, `T_ElecCabinet_AO`).

## Step 1: High-Poly Authoring (Blender)

1. Build clean primary proportions first (`1 BU = 1 m`, bottom-center pivot `(0,0,0)`).
2. Add crisp readability chamfers (`3-6 mm` on small clasps, `10-18 mm` on outer cabinet corners) so grazing lights catch highlights even from 10 m away.
3. Add baked-only surface detail: louvered vent slats, recessed screw heads, subtle welded seams, slight sheet-metal oil-canning dent.
4. Keep naming explicit: `ElecCabinet_Body_high`, `ElecCabinet_Door_high`, `ElecCabinet_Plinth_high` (matching low-poly suffixes for bake-by-name!).

## Step 2: Low-Poly Game Mesh and Normals

1. Duplicate and strip tiny screw heads and ultra-fine bevels that sit flat on panels (bake them into the Normal map).
2. Keep silhouette-defining shapes: roof overhang lip, recessed door seam, handle bump, plinth step.
3. Rule for Hard Edges and UV Seams:
   - Any edge sharpened (`Mark Sharp`, split shading > ~60 deg angle) **must** also be marked as a UV Seam with island padding (`8 px` minimum at 1024 px). Otherwise baked normals show dark black edge seams!
4. Triangulate a copy before baking (`Triangulate Modifier`, `Keep Normals = ON`) so Blender's bake tangents match Unity's imported triangulation 1:1 (see [[High-to-Low Cage Baking and MikkTSpace Sync]] and [[Hard-Surface Modeling Weighted Normals and Smooth by Angle]]).

## Step 3: Baking Clean Maps

- Output format: `32-bit Float` during Cycles bake -> save 16-bit PNG -> convert to 8-bit PNG (dithered) on final save to eliminate banding on smooth metal panels.
- Normal space: Tangent, **OpenGL (+Y)** for Unity.
- Ray / Cage distance: use an explicit smooth averaged Cage mesh inflated `0.015 m` (1.5 cm) over the low-poly and inspect exploded bake parts (`Body` vs `Door` vs `Handle`) so nearby parts do not project black ghosts onto each other (see [[High-to-Low Cage Baking and MikkTSpace Sync]]).
- Bake matching `AO` (`Distance = 0.25 m`, subtle local crevices only - do not bake full dark shadows into albedo!).

## Step 4: Texturing & URP Material Calibration

Layer materials physically rather than painting random grime:
1. Base powder-coated steel: faded slate-green `#4e5d52`, `Metallic = 0.0` (paint is dielectric!), `Smoothness = 0.34`.
2. Exposed edge wear (driven by baked Curvature mask, top-down wear): bare scratched steel `#9ba2a8`, `Metallic = 0.95`, `Smoothness = 0.65`.
3. Rust streaks below louvers and bottom plinth splash: rust `#5e3c2c`, `Metallic = 0.0`, `Smoothness = 0.14`.
4. Paper sticker/warning decal residue (`#d8c247`, roughness slightly rougher at edges).
5. Pack `Metallic (R)` + `Inverted Roughness / Smoothness (A)` into `T_ElecCabinet_MS.png`. Save `_N`, `_MS`, `_AO` as `sRGB OFF`.

## Step 5: Export, Import, Collision Proxy Handling, and Dual-Light Verification

1. Export `SM_ElecCabinet_01.fbx` with sibling meshes `SM_ElecCabinet_01_LOD0`, `SM_ElecCabinet_01_LOD1`, `SM_ElecCabinet_01_LOD2` (Unity natively auto-creates an `LODGroup` from `_LOD0`/`_LOD1`/`_LOD2` suffixes!) plus optional proxy mesh `COL_SM_ElecCabinet_01` (see [[FBX vs GLB Export Settings for Unity 6]]).
2. In Unity 6.7 LTS / 6.3 LTS URP:
   - Model Importer `Model` tab: `Normals = Import`, `Tangents = Calculate Mikktspace`, `Generate Colliders = OFF` (never auto-generate full-resolution `LOD0` triangle colliders on beveled props!).
   - Assign `Universal Render Pipeline/Lit`, assign `_BC`, `_N`, `_MS`, `_AO`.
   - Set `Occlusion Strength = 0.6-0.8`, `Normal Scale = 1.0`.
3. **Collision Proxy Workflow (Important Unity vs Unreal Correction)**:
   - Unlike Unreal Engine, **Unity does NOT natively recognize `UCX_` or `COL_` prefixes** and will import a collision proxy as a visible rendered child mesh unless you handle it explicitly.
   - **Option A (Simple props - fastest)**: Do not export a proxy mesh at all; attach primitive `BoxCollider` / `CapsuleCollider` components directly on the Unity Prefab root (cheapest runtime physics cost).
   - **Option B (Manual proxy swap)**: Select the imported `COL_` child on the prefab, attach `MeshCollider` (`Convex = ON` for dynamic props, or `OFF` for static concave architecture), assign its mesh, and remove its `MeshRenderer` + `MeshFilter`.
   - **Option C (Automated `AssetPostprocessor` for large prop libraries)**: Add a tiny Editor script overriding `OnPostprocessModel(GameObject root)` that finds any child named `COL_*` (never append `_LOD` to `COL_` helper meshes; legacy `UCX_*` handled only for imported Unreal packs), attaches a `MeshCollider` pointing to its `MeshFilter.sharedMesh`, destroys `MeshRenderer` and `MeshFilter`, and removes any `COL_` (or null) renderers from auto-generated `LODGroup` lists:

```csharp
using UnityEditor;
using UnityEngine;

public sealed class CollisionProxyPostprocessor : AssetPostprocessor
{
    private void OnPostprocessModel(GameObject root)
    {
        foreach (var lodGroup in root.GetComponentsInChildren<LODGroup>(true))
        {
            var lods = lodGroup.GetLODs();
            for (int i = 0; i < lods.Length; i++)
                lods[i].renderers = System.Array.FindAll(lods[i].renderers, r => r != null && !r.name.StartsWith("COL_") && !r.name.StartsWith("UCX_"));
            lodGroup.SetLODs(lods);
        }

        foreach (Transform child in root.GetComponentsInChildren<Transform>(true))
        {
            if (!child.name.StartsWith("COL_") && !child.name.StartsWith("UCX_"))
                continue;

            if (child.TryGetComponent<MeshFilter>(out var mf) && mf.sharedMesh != null)
            {
                var col = child.gameObject.AddComponent<MeshCollider>();
                col.sharedMesh = mf.sharedMesh;
                col.convex = true;
            }
            if (child.TryGetComponent<MeshRenderer>(out var mr)) Object.DestroyImmediate(mr);
            if (mf != null) Object.DestroyImmediate(mf);
        }
    }
}
```

4. Inspect in two lighting rigs:
   - Overcast daylight look-dev rig (checks albedo calibration and non-metal vs metal separation).
   - Rainy night grazing point light (checks normal seam integrity, edge bevel specular catch, and plinth grounding).

## Common Mistakes

- Hard edge without UV seam split: creates jagged black outlines around every 90-degree cabinet corner during normal baking.
- Leaving `Metallic = 0.8` under painted green steel: makes matte paint reflect bright green like anodized aluminum foil.
- Skipping cage / bake-by-name: door handle casts smeared black shadow silhouettes directly onto the front door texture.
- Triangulating differently in Blender vs Unity without saving a triangulated export mesh: subtle X-shaped shading twists appear across large flat cabinet doors.
- Exporting a `UCX_` mesh expecting Unity to convert it automatically like Unreal: leaves an opaque grey collision box rendering on top of your hero prop in Unity Play Mode unless converted manually or via `AssetPostprocessor`.

## Checklist

- [ ] Real-world dimensions and bottom-center pivot verified (`1 BU = 1 m`).
- [ ] Every sharp shading edge sits on a UV seam with 8 px+ padding.
- [ ] Baked Normal map is OpenGL (+Y) with zero waviness or ghost projection.
- [ ] Paint layer uses `Metallic = 0.0`; bare edge chips use `Metallic = 0.90-1.0`.
- [ ] `_LOD0`/`_LOD1`/`_LOD2` auto-wired into `LODGroup` and collision handled via primitive collider or stripped `COL_` proxy (`MeshRenderer` removed).
- [ ] Dual-light inspection passed (neutral daylight + grazing night light).

## Verified Primary References

- Blender Manual (5.3 latest) - Cycles Render Baking: https://docs.blender.org/manual/en/latest/render/cycles/baking.html
- Marmoset - The Toolbag Baking Tutorial: https://marmoset.co/posts/toolbag-baking-tutorial/
- Polycount Wiki - Normal Map Reference: https://wiki.polycount.com/wiki/Normal_map
- Unity 6.3 LTS Manual - Model Tab Import Settings: https://docs.unity.com/en-us/engine/6000.3/manual/assets-and-media/asset-types/models/importing/fbximporter-model
- Unity 6.7 LTS & 6.3 LTS Manual - LOD Group Component Reference: https://docs.unity.com/en-us/engine/6000.7/manual/analysis/graphics-performance-profiling/simplifying-distant-meshes-with-level-of-detail-lod/class-lodgroup and https://docs.unity.com/en-us/engine/6000.3/manual/analysis/graphics-performance-profiling/simplifying-distant-meshes-with-level-of-detail-lod/class-lodgroup
