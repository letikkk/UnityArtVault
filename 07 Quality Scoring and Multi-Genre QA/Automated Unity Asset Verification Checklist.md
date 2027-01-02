---
title: Automated Unity Asset Verification Checklist
tags: [qa, automation, verification, unity6, editor-script, checklist, release-gate, xkoster]
status: verified
---

<!-- tldr:start -->
- Automate repetitive import checks (`Read/Write` flags, non-sRGB masks, missing shaders, unapplied scale, optional `AudioClip.Create` policy scans) so human reviewers focus strictly on visual craft.
- Skip Unity-ignored hidden dotfiles and `~`-suffixed folders (`Documentation~`, `Samples~`, `Tests~`) in `.meta` scanners, and exclude `Assets/ThirdParty/` in Editor audit scripts to prevent vendor-pack warning floods.
- Run zero-tolerance milestone checks before sharing public demos: Console errors == 0, broken prefabs == 0, explicit Quit and Restart controls, multi-monitor/21:9 UI sanity, and zero copyrighted test assets or stray AI loading screens.
- Use read-only Unity Editor validation menus or CLI checks first before mutating project assets automatically.
<!-- tldr:end -->

# Automated Unity Asset Verification Checklist

Manual eyes catch artistic flaws; tiny automated checks catch boring technical bugs across hundreds of textures, meshes, and audio clips in under a second.

## Fast Shell Pre-Flight Checks (Zero Editor Launch Needed)

Run these from the Unity project root (where `Assets/` lives; adjust `ROOT` if your Unity project sits in a subfolder such as `Unity/Assets`):

```bash
# 1. Verify no forbidden procedural audio synthesis exists (when policy prohibits it)
grep -rn "AudioClip\.Create" Assets/<ProjectName>/Scripts/

# 2. Find orphaned .meta files or missing file/directory .meta files
# Skips hidden dotfiles/dirs (.DS_Store, .git) and Unity '~'-ignored folders (Documentation~, Samples~, Tests~).
python3 -c '
import os
root = "Assets"  # Set to "Unity/Assets" if project lives inside a subdirectory
for dp, dn, fn in os.walk(root):
    # Prune hidden and tilde-suffixed directories in-place so Unity-ignored folders are never scanned
    dn[:] = [d for d in dn if not d.startswith(".") and not d.endswith("~")]
    visible_dirs = set(dn)
    visible_files = {f for f in fn if not f.startswith(".") and not f.endswith("~")}
    names = visible_dirs | visible_files
    for d in sorted(visible_dirs):
        if (d + ".meta") not in visible_files:
            print("MISSING DIR META:", os.path.join(dp, d))
    for f in sorted(visible_files):
        if f.endswith(".meta"):
            if f[:-5] not in names:
                print("ORPHAN META:", os.path.join(dp, f))
        elif (f + ".meta") not in visible_files:
            print("MISSING META:", os.path.join(dp, f))
'

# 3. Check for huge accidental uncompressed textures in Git working tree (> 16 MB)
find Assets -type f \( -name "*.png" -o -name "*.tga" -o -name "*.psd" \) -size +16M
```

## Minimal Unity Editor Validator Menu Pattern (`Assets/<ProjectName>/Editor/AssetAuditMenu.cs`)

```csharp
#if UNITY_EDITOR
using System;
using UnityEditor;
using UnityEngine;

public static class AssetAuditMenu
{
    private static readonly string[] ExcludedPrefixes = { "Assets/ThirdParty/" };
    private static readonly string[] NonSrgbSuffixes =
    {
        "_MS.", "_Mask.", "_AO.", "_R.", "_Roughness.", "_M.", "_ORM.", "_H."
    };

    [MenuItem("Tools/QA/Audit Project Textures and Materials")]
    public static void AuditAssets()
    {
        int issues = 0;

        foreach (string guid in AssetDatabase.FindAssets("t:Texture2D", new[] { "Assets" }))
        {
            string path = AssetDatabase.GUIDToAssetPath(guid);
            if (IsExcluded(path)) continue;
            if (AssetImporter.GetAtPath(path) is not TextureImporter ti) continue;

            if (path.Contains("_N.", StringComparison.OrdinalIgnoreCase) &&
                ti.textureType != TextureImporterType.NormalMap)
            {
                Debug.LogWarning($"[Audit] Normal map type missing: {path}");
                issues++;
            }
            if (HasAnySuffix(path, NonSrgbSuffixes) && ti.sRGBTexture)
            {
                Debug.LogWarning($"[Audit] Non-color map has sRGB ON: {path}");
                issues++;
            }
            if (ti.isReadable && !path.Contains("/Readable/", StringComparison.OrdinalIgnoreCase))
            {
                Debug.LogWarning($"[Audit] Read/Write enabled: {path}");
                issues++;
            }
        }

        foreach (string guid in AssetDatabase.FindAssets("t:Material", new[] { "Assets" }))
        {
            string path = AssetDatabase.GUIDToAssetPath(guid);
            if (IsExcluded(path)) continue;
            var mat = AssetDatabase.LoadAssetAtPath<Material>(path);
            if (mat != null && (mat.shader == null || mat.shader.name == "Hidden/InternalErrorShader"))
            {
                Debug.LogError($"[Audit] Missing/error shader on material: {path}");
                issues++;
            }
        }

        Debug.Log($"[Audit] Complete. Issues found: {issues}");
    }

    private static bool IsExcluded(string path)
    {
        foreach (string prefix in ExcludedPrefixes)
        {
            if (path.StartsWith(prefix, StringComparison.OrdinalIgnoreCase))
                return true;
        }
        return false;
    }

    private static bool HasAnySuffix(string path, string[] suffixes)
    {
        foreach (string suffix in suffixes)
        {
            if (path.Contains(suffix, StringComparison.OrdinalIgnoreCase))
                return true;
        }
        return false;
    }
}
#endif
```

## Integrating Asset Audits with Unity 6 CI and Quality Gates

Combine fast local asset import checks with Unity 6.7 LTS (and 6.3 LTS) built-in static analysis and CI verification before every milestone build:

1. Run Unity built-in Project Auditor (integrated into the Editor from Unity 6.4 onward, expanded in 6.6 with URP Settings Analyzer and static-state cleanup rules) to catch bad texture settings, shader compilation risks, and C# GC allocations across the entire project.
2. Run EditMode and PlayMode automated tests plus performance/soak checks and screenshot regression comparisons on every release candidate. See [[Unity 6 Automated Testing Performance CI Screenshot Regression and Build QA]].
3. Inspect the Build Analysis window (Unity 6.6+) or Build Report Inspector to verify no uncompressed textures, orphaned `Resources/` assets, or unstripped assemblies bloated the player build.
4. Capture a real hardware profile pass before locking a milestone. See [[Unity 6 CPU GPU Profiling Frame Debugger and RenderDoc Triage]] and [[Unity 6 Memory Management GC Elimination and Addressables Budgets]].

## Common Mistakes

- Running mutating auto-fix scripts directly inside an audit menu without a read-only dry-run report first: accidentally breaks deliberate per-asset overrides (such as a CPU-sampled noise map that legitimately needs `Read/Write`).
- Checking `Assets/` with `AssetDatabase.FindAssets` without skipping `Assets/ThirdParty/`: floods the console with vendor pack warnings and hides real project regressions.
- Letting `.meta` scanners walk hidden dotfiles (`.DS_Store`, `.git`) or `~`-suffixed folders (`Documentation~`, `Samples~`, `Tests~`): triggers false `MISSING META` spam while missing real missing directory `.meta` files.
- Auditing only Editor Play Mode and skipping a clean player build check: IL2CPP stripping, Build Profile Asset Import Overrides, and missing shader variants only surface in a real built player.
- Leaving `Resources/` folders unmonitored: Unity packs every asset inside any `Resources/` folder into the build even if no scene or script references it.
- Skipping `.meta` parity checks after shell file moves: leaves invisible missing-script or pink-material defects in untouched scenes.

## Complete Milestone Release Gate Checklist

### Technical and Asset Hygiene
- [ ] Unity Console shows zero errors and zero repeating Play Mode exceptions.
- [ ] All `_N` textures set to `NormalMap`; `_MS`/`_Mask`/`_AO`/`_R`/`_Roughness`/`_M`/`_ORM`/`_H` have `sRGB OFF`.
- [ ] Zero `Hidden/InternalErrorShader` (magenta) materials remain in scenes or `Resources/`.
- [ ] `Read/Write` disabled on static meshes and textures unless explicitly CPU-sampled.
- [ ] Orphaned/missing file and directory `.meta` check returns clean empty output (dotfiles and `~` folders skipped).
- [ ] Every third-party audio file logged in `StreamingAssets/AudioCredits.txt` (and zero `AudioClip.Create` if project policy bans synthesis).
- [ ] Project Auditor report reviewed with zero critical settings or asset issues.
- [ ] EditMode, PlayMode, and Build Analysis checks pass cleanly in CI (see [[Unity 6 Automated Testing Performance CI Screenshot Regression and Build QA]]).
- [ ] Player walk-through tested on stairs, doorways, slopes, and blocker edges.
- [ ] Target-resolution Play Mode screenshots captured and scored `>= 8.5 / 10` for milestone hero views (or pass/fail hard gates for prototypes; see [[Asset Quality Rubric and Blind Critique]]).

### Pre-Demo / Pre-Ship Runtime Sanity (Real Indie Build Failures)
Grounded in live failures from Xkoster's *Dicewood* Steam demo launch (`PWAOlEbDFQo`) and 18-Games teardown (`cZh5YN0qjx8`; see [[Playtesting Critique and 18-Games Failure Taxonomy]]):
- [ ] **Explicit Quit button** on Title and Pause menus for standalone PC/Steam/Linux/macOS desktop builds (never rely on `Alt+F4` only; *Dicewood* patched a missing Quit button at midnight fearing Valve review rejection, `PWAOlEbDFQo`). Exempt WebGL browser embeds and iOS/Android/console builds where platform guidelines prohibit exit buttons.
- [ ] **Multi-monitor and aspect-ratio UI sanity**: launching never wrecks desktop/multi-monitor resolution (`cZh5YN0qjx8` `#3`), and UI stays unclipped at `16:9`, `16:10` Steam Deck, `21:9` ultrawide, and `4:3` / narrow windowed sizes (`PWAOlEbDFQo`).
- [ ] **Instant Restart/Respawn without save wipe**: zero dead-end autosaved soft-locks (such as bankrupt/trapped states), instant recovery available without deleting save data (`cZh5YN0qjx8` `#11`, `#25`).
- [ ] **Clean shipping presentation and IP hygiene**: zero stray AI/Claude default loading screens (`cZh5YN0qjx8` `#18`), zero copyrighted test vehicles/logos/DMCA music (`cZh5YN0qjx8` `#11`), and no stale forgotten web builds left public with old bugs (`PWAOlEbDFQo`). See [[AI Pragmatism Craft and Avoiding AI Slop in Game Dev]].

## Verified Primary References

- Unity 6.7 LTS Release Notes (Project Auditor, Build Analysis, CI): https://docs.unity3d.com/6000.7/Documentation/Manual/WhatsNewUnity67.html
- Unity 6.6 Release Notes (Build Analysis window, Project Auditor URP analyzer): https://docs.unity3d.com/6000.6/Documentation/Manual/WhatsNewUnity66.html
- Unity Manual - Special Folder Names (`~`-suffixed ignored folders): https://docs.unity3d.com/6000.7/Documentation/Manual/SpecialFolders.html
- Unity Test Framework 1.6 Manual (core embedded in Unity 6): https://docs.unity3d.com/Packages/com.unity.test-framework@1.6/manual/index.html
- Unity Build Report Inspector 0.3 Manual: https://docs.unity3d.com/Packages/com.unity.build-report-inspector@0.3/manual/index.html
- Xkoster (2025), *Dicewood* Steam demo launch retrospective (Quit button, 21:9 UI, stale web build): https://youtu.be/PWAOlEbDFQo (`[00:25:00]`, `[01:15:00]`, `[02:40:00]`)
- Xkoster (2025-2026), *18 Игр за 180 Минут №198* (multi-monitor, soft-lock, AI screen, copyright failures): https://youtu.be/cZh5YN0qjx8 (`[00:45:01]`, `[02:15:00]`, `[03:45:00]`, `[05:10:01]`)
