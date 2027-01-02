---
title: Measured Blender Modeling from Profiles to Play Camera
tags: [blender, modeling, modelling, silhouette, geometry, mesh, shape, reference, bevel, bmesh, uv, headless, mesh-contract, loft, gltf, fbx, блендер, моделинг, силуэт, форма, геометрия, фаска, зазор, кривые, профиль]
status: local-guidance
---

<!-- tldr:start -->
- Derive a few shape landmarks, choose a construction per part, and test the distinguishing silhouette or opening at game-camera size before surfacing.
- Use an editable ring loft for changing cross-sections, a sweep for bent parts or a deformation cage for branching anatomy; keep explicit attachment anchors and pivots.
- Run a per-asset Blender mesh contract on evaluated geometry, inspect fixed views and round-trip the exported asset in the intended engine. A green report cannot establish visual likeness.
<!-- tldr:end -->

# Measured Blender Modeling from Profiles to Play Camera

## The first pass is a measurement, not a materials list

Record the dominant outside contour, one negative space and one feature that must be off-center. With an orthographic reference, mark the bottom, top and major contour breaks. If a bottle is known to be 0.26 m tall and its clean side silhouette spans 260 px, a shoulder 52 px below the top starts near 0.208 m. Measure width at that height and divide by two for a centered cross-section radius. Under perspective this is an estimate, not a blueprint: use another angle to constrain depth, or state the plausible range. Do not copy lens distortion, cast shadows or occluding parts into the geometry.

Choose which error matters **in the intended camera**. For a circular cross-section of projected radius `r` pixels and `n` equally spaced sides, the greatest inward deviation of an edge from the circle is `r * (1 - cos(pi / n))` pixels. At 36 px radius, 12 sides miss by about 1.23 px and 16 sides by 0.69 px. Add radial sides only if this error matters in target views. A long neck needs extra rings where its width changes, not equally spaced subdivisions along its straight section. This screen-space estimate is for a circular profile, not a triangle budget for all assets.

## Pick the operation that controls the perceptual feature

| Feature or defect | Construction and control | Proof or exception |
| --- | --- | --- |
| Bulged shell pinches near the neck | Loft varying sections with a large body-to-neck transition followed by a much smaller rim change. Tune radii and ring heights separately. | Compare outer width at three heights, front and side. Do not add a noise texture to simulate missing volume. |
| A smooth tube made of obvious balls | Sweep one profile along a continuous curve; adjust control handles at the bend, cap it or seat the ends in collars. | Inspect the negative space and both seats. Separate spheres are appropriate when joints actually articulate. |
| Punched recess, moving latch or visible opening | Lay out the aperture before fillets. Cut or model its outline and back wall; keep a movable insert separate around its hinge. | Look through or into the recess at grazing angle. A dark decal is enough only when no parallax, collision or visibility requires depth. |
| Limb, soft trunk or creature torso | Draw cross-sections normal to the spine, vary section offset and taper toward the joint. Bridge compatible counts and keep bend loops around the motion. For a true fork, redirect loops into the branch; a stack of closed solids is not continuous skin. | Compare the resting outline and full bend. Spend loops where deformation alters silhouette; smooth lighting does not remove a geometric crease. |
| Rigid kit with modular joints | Derive both mating boundaries from one datum; offsets for lip, recess and pin are parameters, not independent eye estimates. | Instance two modules, rotate one and test the worst legal join. A small visual seam may be intentional, a broken connector is not. |
| Foliage, fins, fabric or flat cutouts | Preserve open sheets when the shader and camera support them; add thickness only where rim or back-face reads. | Skip the closed-shell gate by design. Check normals, two-sided material policy and overlap sorting in the target pipeline. |

For a hard-surface edge, first test a single visible chamfer at target size under a moving highlight, then decide whether additional segments change that highlight. Fix non-uniform object scale on an editable copy where appropriate; do not apply transforms blindly to a bound armature. Normals do not enlarge an outline. Inspect the evaluated bevel where a nearby edge clamps its actual width.

## Build a clean radial form without operator context

The original `skills/unity-blender-modeling/scripts/ring_form.py` helper creates a new named object without resetting the scene, changing mode or touching existing data. It accepts ascending local-Z sections, supports offsets and elliptical radii, generates correctly oriented side quads and planar end caps, and assigns per-corner UVs including the longitudinal seam. The side strip and two caps occupy distinct UV regions. They are a starting layout, not a final uniform-density atlas.

Example inside a Blender Python session or authoring script. Use a new name or edit the existing generator; accidental name collisions raise an exception. Preserve a clear authoring source and derive the engine mesh from it.

```python
import os, sys
from pathlib import Path
import bpy
vault = Path(os.environ.get("UNITY_ART_VAULT", Path.home() / "Documents/UnityArtVault"))
sys.path.insert(0, str(vault / "skills/unity-blender-modeling/scripts"))
from ring_form import ring_form

# Metric scene, one Blender unit per meter; a 245 mm insulated mug body.
profile = [(0.000, .068), (.004, .076), (.014, .081), (.035, .083),
           (.156, .092), (.181, .092), (.211, .085), (.226, .068),
           (.230, .063), (.245, .063)]
body = ring_form("Body", [(z, 0, 0, r, r) for z, r in profile],
                 32, bpy.context.scene.collection)
```

For a runnable seven-part version with an editable swept handle, highlight bevel, foot and paired attachment seats, use `examples/profile_mug.py` from the specialist skill. Its default 32-sided and alternate nine-sided builds are both checked through the supplied CLI; the scene camera and final look are yours to author.

This example models the exterior of a **closed** prop. If the lid opens and a player can look inside, do not fake a vessel with a solid cap. Build a single outer profile, cross the lip and return along the inner wall with explicit thickness, provide a closed base and recalculate appropriate normals. The simple monotonic helper rejects that folded profile; use a different editable mesh, do not stack two coincident cylinders. Likewise, a rotating handle belongs to a distinct node with an actual hinge: moving its mesh around the world origin is not a hinge test.

## Test a declared contract, not one universal score

Start from what would break use of this prop: outside size, a particular seat, budget, UV0 and an opening in a named part. For the `Body` above, save this as `prop.contract.json`:

```json
{
  "meters_per_unit": 1.0,
  "objects": {
    "Body": {
      "size_m": [0.184, 0.184, 0.245],
      "tol_m": 0.0005,
      "max_tris": 700,
      "closed": true,
      "uv": "UV0",
      "probes": [
        {"name": "rim seat", "world_m": [0.063, 0, 0.242], "max_m": 0.0005}
      ]
    }
  }
}
```

With the finished `.blend` saved, run the command in the `unity-blender-modeling` skill. The JSON after `VAULT_MESH_CONTRACT` reports frame, world-axis size, origin and triangulated count for each target, plus results of requested checks. A failed gate returns nonzero with the documented `--python-exit-code` flag. No scene writes. Units default to Blender's scene scale; specify meters per Blender unit if the asset contract differs. Pick asset-specific tolerances based on actual use, not the sample vessel.

- **Evaluated vs source:** counts and areas come from the evaluated mesh after viewport modifiers in the current dependency graph, not the number of unmodified control points. If render/export modifier switches differ, inspect the exported mesh separately. [Blender evaluated-data API](https://docs.blender.org/api/5.3/bpy.types.Depsgraph.html).
- **Topology:** `closed:true` checks opposite directed edge incidences, unused vertices and loose edges on the triangulated shell. It does not certify orientation of whole islands, vertex fans, self-intersections or printable thickness. Open cards omit this gate. A re-import may split vertices at material, UV or normal boundaries: test the authoring topology before export; do not weld a shipped mesh just to silence a seam report.
- **UV:** the exact named layer must exist; every evaluated triangle needs a finite nonzero UV area. This is not an overlap, padding or density check. Intentional tiled, mirrored or stacked UVs are not grounds for failure; inspect a checker on hero seams and test a separate unique lightmap channel if needed. [Blender mesh loop/corner data](https://docs.blender.org/api/current/bpy.types.Mesh.html).
- **Probes:** `min_m` and `max_m` bound unsigned nearest-surface distance from one point in world meters **to that named mesh**. Include all relevant meshes when checking a gap. A point far from a surface can still be inside a closed solid. Prove a true opening by a silhouette/section and, for moving parts, a swept collider or pose series. A single seat probe on the body cannot prove the handle is attached: check a witness for each mate and inspect the assembled seam.
- **Source data:** the audit targets named mesh objects in the current view layer. Convert an evaluated curve to an export copy if required. It does not silently expand instances, read a shader tree, count draw calls, test collision or assess creative quality. Use collision proxies, material inspection or a game run for those questions.

## Save a useful comparison and a recipe

Use consistent lens, margin, light and orientation before/after. One front view exposes width, one profile exposes thickness, one use-angle shows what the player sees; add a view specifically for any hidden contact. Look first at the silhouette, then attachment transitions, and only then at material/light response. If everything passes but the result still looks like placeholders, identify **one** characteristic from the reference that the current shape lacks; revise the underlying cut, profile or negative space rather than running the same audit again.

For the mug example the handle read as a wire ending abruptly against the shell. Two short tapered seats made its attachment visible without changing its curve. The unit test did not discover this aesthetic problem; a three-quarter image did. In a separate Blender 5.3.1 example, the seven-piece finished mesh exported and re-imported as a GLB at 3,896 triangles. A Unity 6000.6.12f1 Edit Mode FBX import reported the same count and seven named parts, body bounds of (0.184, 0.245, 0.184) m in Unity world axes, and a handle center more than 0.11 m to the side. This establishes that example's size and orientation, not universal FBX settings or a playtest.

Keep a short recipe next to the game project: part names and relationships, the two or three parameters that change the silhouette, camera preset, contract file and approved image. Next time a related asset is requested, reuse the controls, not the last mesh's silhouette or style. See [[From Blockout to Production-Ready Assets]], [[Hard-Surface Modeling Weighted Normals and Smooth by Angle]], [[UV Unwrapping SLIM Packing and UDIMs vs Atlases]] and [[FBX vs GLB Export Settings for Unity 6]].

**Workflow references:** [EL4CTEO's MIT Blender skills, pinned asset QA](https://github.com/EL4CTEO/blender-skills/tree/164b01d081a3a45920402b527c0dddb4b02a3b14/skills/blender-asset-qa) separates technical checks and visual inspection; [calebrisc's MIT Blender modeler](https://github.com/calebrisc/blender-modeler) shows iterative fixed-view critique. Both are method references only. The supplied helper, JSON contract, probe implementation and worked object are original; no third-party skills, assets or installers are redistributed here.
