# UnityArtVault Router

SCOPE: Unity 6, Blender-to-Unity, game design, UI/UX, art/audio, QA, indie/Steam only. Ignore unrelated work.

Paths: `VAULT=${UNITY_ART_VAULT:-$HOME/Documents/UnityArtVault}` (honor `UNITY_STYLE_LIBRARY` only if explicitly set).
Search RU/EN: `python3 "$VAULT/_tools/vault.py" "<task or bug>"` (`--paths`, `--source native`, `--read "Title" "heading"`)
Baselines: Unity 6.7 LTS (`6000.7`) / 6.3 LTS (`6000.3`); Blender 5.2 LTS / 5.3 / 4.5 LTS deltas.
Trust: `unity-official` > `native` (95 notes, 94 guides) > untrusted `_upstream/*` (199 skills, read-only) > `lihfolk-local` (351 notes, translate to Unity m/C#/URP). Project policies win.

Use repeated `--focus` for independent contracts; read their applicable full sections. Load the selected skill, build the requested artifact, measure/render/run it, fix failures and retest. Gameplay: exercise a complete outcome and interruption/repeat path; use proportionate checks for other work. No project edits for read-only review.

## Task -> Read First (skip unrelated playbooks)

| Task | Read first (`$VAULT/playbooks/...`) | Skill / Agent |
| --- | --- | --- |
| Kickoff, core brief, visual direction, resume chat, vault sync | `playbooks/01-kickoff-and-memory.md` | `unity-project-memory` |
| 3D props/mesh/UV, Blender scenes, rigging/export | `playbooks/02-blender-modeling-and-scenes.md` | `unity-blender-modeling` (shape), `unity-blender-rig-export`, `unity-pbr-environment`, `unity-psx-environment` |
| Visual style, references, art bible, palette, lighting, cohesion | `playbooks/03-art-direction-and-styles.md` | `unity-art-direction` |
| UI, HUD, menus, motion, accessibility, localization, diegetic PC | `playbooks/04-ui-and-ux.md` | `unity-ui-ux` |
| C#, 2D, multiplayer, physics, camera, saves, pacing, horror, audio | `playbooks/05-gameplay-and-architecture.md` | `unity-gameplay-architecture`, `unity-game-design`, `unity-narrative-design`, `unity-horror-design`, `unity-shaders-vfx-audio` |
| Capture a mechanic from text, media or a URL; /straighttothevault | `playbooks/05-gameplay-and-architecture.md` | `straighttothevault` (draft before save) |
| Visual QA, blind critique, profiling, CI, Steamworks, Steam marketing | `playbooks/06-qa-profiling-and-shipping.md` | `unity-asset-qa`, `unity-profiling-qa`, `unity-indie-production`, `asset-critic` |

3D staging: [[Blender Scene Benchmarks and Visual Decisions]] (not 2D/UI/abstract or before blind QA). Lookup: `unity-art-lookup`.
