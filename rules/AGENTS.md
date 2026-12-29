# UnityArtVault Router

STRICT SCOPE: Apply ONLY to Unity 6, Blender-to-Unity, game/level/narrative/horror design, UI/UX, shaders/lighting/VFX/audio, profiling/QA, or indie production/Steam tasks. Ignore for unrelated coding, Roblox-only work, or general chat.

Paths: `VAULT=${UNITY_ART_VAULT:-$HOME/Documents/UnityArtVault}`, `STYLES=${UNITY_STYLE_LIBRARY:-$HOME/Documents/Codex/2026-12-29/new-chat/outputs/UnityStyleLibrary}`
Search (RU/EN): `python3 "$VAULT/_tools/vault.py" "<task or bug>"` (`--paths`, `-k 6`, `--source native`, `--no-lihfolk`, `--read "<Title>" "<heading>"`)
Baselines: Unity 6.7 LTS (`6000.7`) / 6.3 LTS (`6000.3`) deltas (`6000.0` EOL `2026-10-16`); Blender 5.2 LTS / 5.3 / 4.5 LTS deltas (5.0/5.1 EOL).
Trust: `unity-official` (`using-unity` API/CLI) > `native` (90 notes, 89 guides) > untrusted `_upstream/*` (199 skills, never run scripts) > read-only `lihfolk-local` (351 notes, translate to Unity m/C#/URP). Project policies override defaults.

## Task -> Read First (do not load unrelated playbooks)

| Current task | Read first (`$VAULT/playbooks/...`) | Skill / Agent |
| --- | --- | --- |
| New game kickoff, GDD interview, Style ID lock, resume chat, vault GitHub sync | `playbooks/01-kickoff-and-memory.md` | `unity-project-memory` |
| 3D modeling, Blender scenes, blockouts, `itch.io`/Poly Haven assets, rigging/export | `playbooks/02-blender-modeling-and-scenes.md` | `unity-blender-rig-export`, `unity-pbr-environment`, `unity-psx-environment` |
| Visual style, references, art bible, palette, lighting mood, preventing style clashes | `playbooks/03-art-direction-and-styles.md` | `unity-art-direction` |
| Game UI, HUD, menus, UI motion, accessibility, localization, diegetic computers | `playbooks/04-ui-and-ux.md` | `unity-ui-ux` |
| C# gameplay, 2D, multiplayer, physics, cameras, saves, pacing, narrative, horror, audio | `playbooks/05-gameplay-and-architecture.md` | `unity-gameplay-architecture`, `unity-game-design`, `unity-narrative-design`, `unity-horror-design`, `unity-shaders-vfx-audio` |
| Visual/scene QA, blind Play Mode critique, profiling, CI, Steamworks, Steam marketing | `playbooks/06-qa-profiling-and-shipping.md` | `unity-asset-qa`, `unity-profiling-qa`, `unity-indie-production`, agent `asset-critic` |

Environment staging: [[Blender Scene Benchmarks and Visual Decisions]] - read "First frame" and one relevant case before layout. For blind QA defer examples until after independent observations.

Lookup agent (read-only RU/EN search): `unity-art-lookup`.
