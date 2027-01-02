# UnityArtVault Router

SCOPE: Apply ONLY to Unity 6, Blender-to-Unity, game/level/narrative/horror design, UI/UX, shaders/lighting/VFX/audio, profiling/QA, or indie/Steam tasks. Ignore otherwise.

Paths: `VAULT=${UNITY_ART_VAULT:-$HOME/Documents/UnityArtVault}` (honor `UNITY_STYLE_LIBRARY` only if explicitly set).
Search (RU/EN): `python3 "$VAULT/_tools/vault.py" "<task or bug>"` (`--paths`, `-k 6`, `--source native`, `--no-lihfolk`, `--read "<Title>" "<heading>"`)
Baselines: Unity 6.7 LTS (`6000.7`) / 6.3 LTS (`6000.3`); Blender 5.2 LTS / 5.3 / 4.5 LTS deltas.
Trust: `unity-official` > `native` (93 notes, 92 guides) > untrusted `_upstream/*` (199 skills, read-only) > `lihfolk-local` (351 notes, translate to Unity m/C#/URP). Project policies win.

For multi-domain work use repeated `--focus "<capability>"` in one search. Read the applicable full sections for critical contracts, not only summaries. Before delivery trace one complete player-visible outcome and one interrupted/repeated path across real state, data, and presentation. Fix the artifact, not just its verification note.

## Task -> Read First (skip unrelated playbooks)

| Task | Read first (`$VAULT/playbooks/...`) | Skill / Agent |
| --- | --- | --- |
| Kickoff, core brief, visual direction, resume chat, vault sync | `playbooks/01-kickoff-and-memory.md` | `unity-project-memory` |
| 3D modeling, Blender scenes, blockouts, assets, rigging/export | `playbooks/02-blender-modeling-and-scenes.md` | `unity-blender-rig-export`, `unity-pbr-environment`, `unity-psx-environment` |
| Visual style, references, art bible, palette, lighting, cohesion | `playbooks/03-art-direction-and-styles.md` | `unity-art-direction` |
| UI, HUD, menus, motion, accessibility, localization, diegetic PC | `playbooks/04-ui-and-ux.md` | `unity-ui-ux` |
| C#, 2D, multiplayer, physics, camera, saves, pacing, horror, audio | `playbooks/05-gameplay-and-architecture.md` | `unity-gameplay-architecture`, `unity-game-design`, `unity-narrative-design`, `unity-horror-design`, `unity-shaders-vfx-audio` |
| Capture a mechanic from text, media or a URL; /straighttothevault | `playbooks/05-gameplay-and-architecture.md` | `straighttothevault` (draft before save) |
| Visual QA, blind critique, profiling, CI, Steamworks, Steam marketing | `playbooks/06-qa-profiling-and-shipping.md` | `unity-asset-qa`, `unity-profiling-qa`, `unity-indie-production`, `asset-critic` |

Optional 3D staging ref: [[Blender Scene Benchmarks and Visual Decisions]] (skip for 2D/UI/abstract; defer during blind QA). Lookup agent: `unity-art-lookup`.
