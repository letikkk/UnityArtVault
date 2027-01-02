---
name: unity-blender-modeling
description: "Build or repair the shape of an editable Blender game asset for Unity. Use for reference matching, meshes that read as stacked primitives, faceted silhouettes, hollow handles, modeling a hard-surface prop or an organic form, and checking dimensions, contact, UVs and exported form. Not a rigging, scene-dressing or shader-only workflow."
---

# Blender model workshop

Return an editable source and measured evidence, not just a plausible Python file. Keep the requested art direction: a jagged silhouette, asymmetrical gait or open card can be correct.

1. **Identify the view that matters.** Record one real/estimated dimension, facing direction, pivot, use pose and expected screen height in the game. Compare front/profile proportions and the empty spaces that make the object recognizable. If the reference has only one view, separate visible facts from the assumptions about the hidden side.
2. **Choose a construction, not a primitive list.** A variable-radius stack of rings fits a tapered vessel or an individual limb. Draw a side profile and sweep it for tubing; cut an actual opening if the player sees through it; use joined contours and deformation loops or sculpt/retopo for a continuous branching body. For vehicles/architecture choose modular sections and shared seams. Build moving parts around real pivots. See [[Measured Blender Modeling from Profiles to Play Camera]] for examples, exceptions and screen-space sizing.
3. **Block the dominant silhouette and one critical relation first.** Example: build a mug body, curve the handle through two seats and leave a finger gap; do not model speckles before the grip reads. For an offset spout, put its tip off the symmetry plane by a measured distance. Set a small contract for this asset, not a universal tri/texture quota.
4. **Inspect and iterate.** Save a camera preset. Compare a flat silhouette at gameplay size, a profile exposing the critical gap and a grazing-light close-up. Write the largest actual defect, change the relevant control, regenerate and compare the same view. If the defect is not visible in these views, use a section, extreme pose or an in-engine close-up. Never grade an unseen PNG.
5. **Validate the delivered object, then the import.** Use this vault's read-only checker for named meshes in the current frame. The source Vault used by the search router includes the checker below. The Codex installation also bundles it in this skill's own `scripts/` directory, which you can use if only the installed skill is available:

   ```bash
   VAULT="${UNITY_ART_VAULT:-$HOME/Documents/UnityArtVault}"
   blender --background --factory-startup --disable-autoexec Asset.blend --python-exit-code 7 --python "$VAULT/skills/unity-blender-modeling/scripts/mesh_contract.py" -- prop.contract.json
   ```

   Read the `VAULT_MESH_CONTRACT` JSON and exit status; pass means the supplied contract passed, not that the art is good. Use actual object names and units. Do not feed the tool arbitrary downloaded scripts. For procedural profile modeling, the same source folder contains `ring_form.py`; a working example and contract are in the note. For inspection only, never save over the user's scene.
6. **Close the loop in the intended engine.** Import the exported asset into a disposable scene, use the project's actual scale and materials, verify one asymmetric feature, ground/hinge and the real shot. State what was observed in Blender versus Unity. Leave a short project-local note with the reference measurement, names of editable controls, actual camera, tested contract and outstanding defect. Don't store client meshes or images in the public Vault.

**Runnable starter, not a mandatory style.** To exercise the profile, sweep and seat workflow without touching a project, pass a **new** directory name (its parent must exist). The example refuses existing directories or an open .blend and writes an editable .blend, .glb and a body contract:

```bash
SKILL="${UNITY_ART_VAULT:-$HOME/Documents/UnityArtVault}/skills/unity-blender-modeling"
blender -b --factory-startup --disable-autoexec --python-exit-code 7 --python "$SKILL/examples/profile_mug.py" -- ./mug-study
blender -b --factory-startup --disable-autoexec ./mug-study/mug.blend --python-exit-code 7 --python "$SKILL/scripts/mesh_contract.py" -- ./mug-study/body.contract.json
```

**Route onward:** use `unity-blender-rig-export` for skeleton, weights, animation or export settings, `unity-asset-qa` for production acceptance. This skill does not require installing a remote add-on, connecting a server or switching on script auto-run.

If a shot has the correct object list but its shape still misses, mark the same two contour breaks and a negative gap on a locked front and oblique view. Route the observations to **Measure a specific shot without grading the whole image** in [[Visual Fidelity and Reference Comparison]]. Move the editable control that changes the measured outline (profile radius, silhouette arc, opening, far-side thickness); don't compensate for a wrong profile with albedo or noise. A matched front outline does not establish volume.
