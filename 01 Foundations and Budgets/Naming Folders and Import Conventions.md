---
title: Naming Folders and Import Conventions
tags: [naming, folders, unity6, git, conventions, addressables]
status: verified
---

<!-- tldr:start -->
- Use deterministic asset prefixes (`SM_`, `SK_`, `T_`, `M_`, `PF_`, `VFX_`, `SFX_`, `AC_`) so scripts and search filters never guess asset types.
- Separate game-owned assets under `Assets/<ProjectName>/` from third-party packs under `Assets/ThirdParty/`.
- Commit every `.meta` file alongside its asset in Git; never rename or delete assets outside the Unity Editor or without moving the `.meta`.
- Keep texture suffix semantics strict (`_Albedo`/`_BC`, `_Normal`, `_MaskMap`, `_Emissive`, `_ORM`) so automated importers configure sRGB and compression cleanly.
<!-- tldr:end -->

# Naming Folders and Import Conventions

Consistent naming lets both humans and AI agents locate dependencies, apply batch `AssetPostprocessor` presets, and prevent broken GUID references in Unity 6.

## Recommended Unity Folder Layout

```text
Assets/
  <ProjectName>/
    Art/
      Characters/
        <CharName>/
          Models/        (SK_*, FBX/GLB)
          Materials/     (M_*)
          Textures/      (T_*)
          Animations/    (A_*, AC_*)
      Environments/
        <Biome>/
          Models/        (SM_*)
          Materials/
          Textures/
          TrimSheets/
      Props/
      Shaders/           (SH_*, SG_*)
      VFX/               (VFX_*)
    Audio/
      Music/             (MUS_*)
      Ambience/          (AMB_*)
      SFX/               (SFX_*)
    Prefabs/             (PF_*)
    Scenes/              (SC_*)
    Data/                (SO_* ScriptableObject configs, event channels, audio/item tables)
    UI/
      UXML/              (UI_*.uxml layouts)
      USS/               (Theme_*.uss and Component_*.uss style sheets)
      Themes/            (Default UI Theme, PanelSettings assets)
      Fonts/             (TMP or UI Toolkit font assets)
    Scripts/
      Core/              (ProjectName.Core.asmdef - pure C# data, interfaces, no scene refs)
      Gameplay/          (ProjectName.Gameplay.asmdef - references Core)
      UI/                (ProjectName.UI.asmdef - references Core, UI Toolkit)
      Audio/             (ProjectName.Audio.asmdef - mixer, containers, event bridge)
      Editor/            (ProjectName.Editor.asmdef - Editor-only platform include)
    Tests/
      EditMode/          (ProjectName.Tests.EditMode.asmdef - Editor-only, UNITY_INCLUDE_TESTS)
      PlayMode/          (ProjectName.Tests.PlayMode.asmdef - all platforms, UNITY_INCLUDE_TESTS)
    Settings/            (URP assets, Volumes, Build Profiles, Presets)
  StreamingAssets/
    AudioCredits.txt
  ThirdParty/            (Untouched vendor imports whenever possible)
```

## Assembly Definition and ScriptableObject Conventions

Split C# scripts into focused `.asmdef` modules once a project passes prototype stage so incremental compiles stay fast and circular dependencies fail immediately at compile time.

- Keep `ProjectName.Core.asmdef` leaf-only with zero references to Gameplay, UI, or Editor assemblies.
- Keep `Editor` and `Tests/EditMode` restricted to `includePlatforms: ["Editor"]` so editor code never leaks into player builds.
- Place `SO_` ScriptableObject definitions (item stats, genre settings, event channels, runtime sets) under `Assets/<ProjectName>/Data/` with a clear domain subfolder (`Data/Audio/`, `Data/Combat/`, `Data/Events/`).
- Place UI Toolkit assets (`.uxml`, `.uss`, `PanelSettings`, theme stylesheets) under `Assets/<ProjectName>/UI/` and avoid mixing uGUI prefabs and UI Toolkit views in the same folder.
- Follow full assembly dependency rules and UI asset architecture in [[Unity 6 CSharp Architecture Assembly Definitions ScriptableObjects DI and Awaitable]] and [[Unity 6 UI Toolkit Runtime Architecture Panel Renderer and Data Binding]].

## Prefix and Texture Suffix Table

| Prefix / Suffix | Asset Type | Example |
| --- | --- | --- |
| `SM_` | Static Mesh | `SM_FenceBay_School14_LOD0.fbx` |
| `SK_` | Skeletal / Rigged Mesh | `SK_NPC_JacketBlue.fbx` |
| `T_*_BC` or `_Albedo` | Base Color / Albedo (sRGB ON) | `T_StuccoOchre_BC.png` |
| `T_*_N` | Tangent Normal Map (Normal Map type, sRGB OFF) | `T_AsphaltWet_N.png` |
| `T_*_MS` | URP Metallic+Smoothness packed (sRGB OFF) | `T_IronGate_MS.png` |
| `T_*_Mask` | HDRP / custom Mask Map: R=Met, G=AO, B=Detail, A=Smooth (sRGB OFF) | `T_BrickWet_Mask.png` |
| `T_*_E` | Emissive Map (sRGB ON) | `T_WindowWarm_E.png` |
| `M_` | Unity Material | `M_AsphaltWet_PS1.mat` |
| `PF_` | Prefab | `PF_Streetlamp_Sodium.prefab` |
| `SO_` | ScriptableObject Data / Event Channel | `SO_FootstepSurfaceTable.asset` |
| `UI_` / `Theme_` | UI Toolkit UXML Layout / USS Theme | `UI_HUD_Main.uxml`, `Theme_DarkHorror.uss` |
| `SH_` / `SG_` | HLSL Shader / Shader Graph | `SH_PS1_RainyNight.shader` |
| `VFX_` | VFX Graph or Particle Prefab | `VFX_Rain_PlayerBox.prefab` |
| `SFX_` / `AMB_` / `MUS_` | Lossless audio source clips (`.wav` / `.aiff`; avoid `.ogg`/`.mp3` sources to prevent generational re-encoding loss) | `SFX_Step_Puddle_01.wav` |
| `A_` / `AC_` | Animation Clip / Animator Controller | `A_Max_RunChase.anim` |
| `COL_` | Simple collision proxy child mesh (wired via MeshCollider or custom AssetPostprocessor) | `COL_Bench_01` |

## Automated Import Hygiene

Set up Unity Presets or an `AssetPostprocessor` keyed on suffixes:
- `*_N.png`: `TextureImporterType.NormalMap` (automatically disables sRGB decoding and selects BC5 on DX11+/Vulkan desktop or ASTC on mobile; setting `sRGBTexture = false` defensively is harmless, while `CompressedHQ` alone does not select BC5).
- `*_MS.png`, `*_Mask.png`, `*_AO.png`, `*_Rough.png`: `sRGBTexture = false`, `isReadable = false`.
- `*_BC.png`, `*_Albedo.png`: `sRGBTexture = true`, `isReadable = false`, `alphaIsTransparency` only for cutout/UI.
- PSX pixel atlases: `FilterMode.Point` (or Bilinear with mipmaps on distant 512 px panel packs to prevent shimmer), `maxTextureSize = 256` or `512`.
- Static meshes: `isReadable = false`, `importCameras = false`, `importLights = false`, `importAnimation = false`.

## Common Mistakes

- Moving or renaming textures from OS shell without `.meta` files: destroys GUID links and turns prefab materials blank.
- Using spaces, Cyrillic, or special punctuation in filenames exported to automated build scripts or Addressables keys: breaks cross-platform Linux/WebGL pipelines. Use ASCII PascalCase plus underscores.
- Leaving `Read/Write Enabled` checked on meshes and textures that never get CPU-sampled: doubles RAM/VRAM footprint.
- Editing files directly inside `ThirdParty/` packs: makes updates overwrite your tweaks. Override with variants or wrapper prefabs under `Assets/<ProjectName>/`.

## Checklist

- [ ] ASCII PascalCase filenames with consistent prefixes and suffixes.
- [ ] `.meta` files tracked in Git and never orphaned.
- [ ] Scripts split cleanly into `.asmdef` modules (`Core`, `Gameplay`, `UI`, `Audio`, `Editor`, `Tests`) (for production/multi-module projects past prototype stage; solo jams or early slices may start with 1-2 assemblies).
- [ ] ScriptableObject assets (`SO_`) isolated under `Data/` and UI Toolkit assets (`.uxml`/`.uss`/Themes) isolated under `UI/`.
- [ ] Third-party assets isolated under `Assets/ThirdParty/`.
- [ ] Texture `sRGB`, `NormalMap`, and `Read/Write` flags verified via Preset or `AssetPostprocessor`.
- [ ] `AudioCredits.txt` updated for every imported open-source audio file.

## Verified Primary References

- Unity 6.7 LTS Release Notes (DataStore folder rename, Domain Reload defaults, Build Profiles): https://docs.unity3d.com/6000.7/Documentation/Manual/WhatsNewUnity67.html
- Unity 6.7 LTS UI Toolkit Panel Renderer Manual: https://docs.unity.com/en-us/engine/6000.7/manual/uitoolkits/uielements/uie-support-for-runtime-ui/uie-render-runtime-ui/panel-renderer-component
- Unity Test Framework 1.6 Manual (Test Assembly Setup; core `1.5.x`/`1.6.x` in Unity 6.7): https://docs.unity3d.com/Packages/com.unity.test-framework@1.6/manual/index.html
- Unity 6.7 LTS `TextureImporter` API Reference: https://docs.unity3d.com/6000.7/Documentation/ScriptReference/TextureImporter.html
