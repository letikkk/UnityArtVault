# Playbook 05: Gameplay, Architecture, Spatial Metrics, Narrative, Horror, and Audio

Read this playbook when designing or implementing C# gameplay systems, 2D or multiplayer mechanics, physics, cameras, saves, levels, narrative beats, horror pacing, shaders/VFX, or audio. Pair with `unity-gameplay-architecture`, `unity-game-design`, `unity-narrative-design`, `unity-horror-design`, or `unity-shaders-vfx-audio`.

## 1. Design Decisions, Player Agency, and Pacing

- For every meaningful design choice, compare at least two viable approaches by player value, genre, camera, accessibility, and real constraints. Token savings and coding convenience alone never justify cutting promised interactions or finish level. Resolve routine details independently; surface genuine scope conflicts before dropping promised work.
- Preserve player agency in interesting actions (call, enter, operate, and exit lifts; manipulate real devices; act inside menus). Design and test curiosity, cancellation, failure, feedback, and re-entry.
- For minigames and first-person tasks, identify what the player controls, what changes on contact, how the character reacts and where control returns. Compare a successful attempt with an interrupted one in motion. See the filmed examples in [[Interaction Depth and Systemic Object Design]], [[Secondary Motion and Reactive Objects]] and [[Gameplay Pacing, Dead Time and Cinematic Transitions]].
- Audit first and repeat travel. Keep suspense and enjoyable movement; compress empty repeat stretches with a cut, montage, or skip. Justify forced control loss and test return, skip, and resulting world state.
- See [[Player Agency, Embodiment and Environmental Interactivity]], [[Interaction Depth and Systemic Object Design]], [[Gameplay Pacing, Dead Time and Cinematic Transitions]], [[Meaningful Traversal and Travel Compression]], and [[AI Agent Execution Discipline and Creative Quality Standards]].

## 2. Spatial Metrics Arbitration (Canonical Baseline vs Overrides)

- **Comfortable 1P/3P baseline** ([[Level Design Metrics ProBuilder Greyboxing and Spatial Flow]]): `1.2-1.5 m W x 2.4 m H` doors (1P), `1.8-2.4 m W x 2.8-3.2 m H` (3P), `2.5-3.5 m` corridors (1P), `3.0-3.5 m` ceilings (1P).
- **Tight 1P horror / 1:1 realistic override** ([[Multi-Genre Art Direction Profiles]], [[Asset Quality Rubric and Blind Critique]]): `1.0-1.2 m W x 2.1 m H` doors, `1.8-2.4 m` halls, `2.6-3.0 m` ceilings. NEVER apply tight horror overrides to wide third-person action cameras.
- **Workstation blockout rule**: keep Pillar 09 spatial metrics, sightlines, and pacing rules, but author blockouts in Blender (or Sculta for simple geometric solids) instead of ProBuilder on this workstation. See `playbooks/02-blender-modeling-and-scenes.md`.

## 3. Unity 6 Engineering Contracts (`using-unity` Wins for APIs)

- **C# architecture**: assembly definitions, ScriptableObject events, DI vs Service Locator, `Awaitable` (WebGL-safe), Domain Reload OFF cleanup, atomic versioned saves. See [[Unity 6 CSharp Architecture Assembly Definitions ScriptableObjects DI and Awaitable]] and [[Production Save Systems Versioned Schemas Atomic Writes and Cloud Sync]].
- **2D pipeline**: detect URP vs Built-in `PixelPerfectCamera` first (never install `com.unity.2d.pixel-perfect` in URP), use SpriteAtlas V2 via `IPreprocessBuildWithReport`, verify `RuleTile` neighbors on a 3x3 patch, and confirm Legacy `Rigidbody2D`/`Physics2D` vs Unity 6.7 `Unity.U2D.Physics` Core before writing physics code. See [[Unity 6 2D Pipeline Sprites Tilemaps and Physics]].
- **Multiplayer**: choose NGO vs `com.unity.netcode` ghosts (prediction/rollback/rewind) explicitly; enforce one writer per value, authority-assigned identity, one netcode startup owner (avoid port `7979` conflict), and MPPM two-process verification with simulated lag. See [[Unity 6 Multiplayer Netcode Authority and Replication]].
- **Input, cameras, AI**: [[Unity 6 Input System Action Maps Rebinding Prompts and Buffering]], [[Cinemachine 3 Camera Architecture and 2x Migration]], [[Unity 6 3D Gameplay Physics CharacterController Rigidbody Interpolation and Sweeps]], [[AI Navigation 2 and Decision Architecture NavMesh HFSM Behavior Utility AI and GOAP]].

## 4. Narrative, Horror, Shaders/VFX, and Project Audio Policies

- **Narrative & horror**: separate world state, player observations, and NPC knowledge; let players discover clues and earn consequences without exposition dumps. Use silence against an established ambient bed and keep accessibility cues intact. See [[Narrative Through Gameplay]], [[Meaningful Choices and Consequences]], [[Curiosity, Secrets and Discovery]], [[Sensory Storytelling and Immersion]], [[Psychological Horror and Tension Design]], [[Silence and Emotional Sound Design]], and [[Environmental Audio and Soundscapes]].
- **Shaders/lighting/VFX**: [[Unity 6 URP Render Graph and Custom Shaders]], [[Unity 6 URP Lighting APV Surface Cache GI Forward Plus and Shadows]], [[URP Atmospheric Lighting Post-Processing and Readability]], [[VFX Particle Budgets and Diegetic Effects]].
- **Audio policy**: project-specific rules override defaults. When a project bans procedural audio synthesis (`AudioClip.Create`), never generate sine/noise clips; search/fetch cleared real recordings via `_tools/fetch_audio.py` (Openverse CC0 keyless, local Sonniss/WAV packs, or Freesound API v2/OAuth2) or stay silent with one warning log naming the expected cleared recording path. See [[Real Recorded Audio Pipeline and Licensing]].
