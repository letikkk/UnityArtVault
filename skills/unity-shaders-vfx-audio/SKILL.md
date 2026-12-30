---
name: unity-shaders-vfx-audio
description: "Author Unity 6 URP Render Graph passes (AddBlitPass) and SRP Batcher HLSL shaders, tune atmospheric lighting (6.7 AgX Tonemapping) and readability, budget CPU/GPU VFX and rain particles, and implement licensed real recorded audio pipelines (.wav sources, Sony ASWG-R001 loudness, zero procedural synthesis when restricted). Use for look-dev, shading, weather VFX, and game audio."
---

# Unity Shaders, VFX, and Real Audio Workflow

Pair `06 Shaders Lighting VFX and Audio/` with the official Unity plugin skills (`using-unity`: `validate-urp-render-graph-renderer-feature`, `shader-graph-create-custom-node`, `urp-postprocessing`, `optimize-audio`, `route-audio-to-mixer-groups`).

Map ambience and silence to actual world state. Test listening paths with music muted. Isolate post-processing, lighting and material tint before recoloring UI.

[[Environmental Audio and Soundscapes]] · [[Silence and Emotional Sound Design]] · [[Color Psychology and Palette Design]]

## Workflow

1. Pull exact guidance:
   `python3 "${UNITY_ART_VAULT:-$HOME/Documents/UnityArtVault}/_tools/vault.py" -k 5 "<shader, lighting, vfx, or audio query>"`
2. Shaders and Render Graph:
   - Keep `CBUFFER_START(UnityPerMaterial)` identical across every pass so SRP Batcher stays compatible (avoid `MaterialPropertyBlock`, which breaks SRP Batcher and GPU Resident Drawer).
   - Prefer `shader_feature_local` over global `multi_compile`.
   - Use `RecordRenderGraph` for Unity 6 custom renderer features and validate via the official Unity validator skill. For simple fullscreen blits, use `renderGraph.AddBlitPass(new RenderGraphUtils.BlitMaterialParameters(source, destination, _material, 0), ...)` (`UnityEngine.Rendering.RenderGraphModule.Util`), set `desc.depthBufferBits = 0`, and sample `_BlitTexture`.
   - Guard `clipPos.w > 1e-5` (never `abs(clipPos.w)`) before PSX vertex snapping; use `noperspective` affine UVs only on walls/props (`0.0` on ground roads).
3. Lighting and VFX:
   - Enable `HDR = ON` on the URP Asset whenever using Tonemapping (including **Unity 6.7 LTS `AgX`** + `Fixed Exposure` alongside `ACES` and `Neutral`) or `Bloom Threshold >= 1.0`. Restrain stacked post-processing and verify dark scenes in grayscale for 3-tier navigation readability.
   - Use compact player-attached emitter boxes (`18x12x18 m`, `World` simulation space, slate `15-22%` alpha) for rain; verify overdraw in **URP Rendering Debugger (`Window > Analysis > Rendering Debugger -> Overdraw`)**, not the legacy built-in overdraw view.
4. Real Recorded Audio:
   - Check project audio policy first; when procedural synthesis is banned, NEVER use `AudioClip.Create` (stay silent and log expected file path).
   - Search and fetch real cleared recordings with `python3 "${UNITY_ART_VAULT:-$HOME/Documents/UnityArtVault}/_tools/fetch_audio.py"` (`search` uses keyless Openverse CC0 by default, `--local-dir` for Sonniss/purchased WAV packs, or Freesound API v2 with `FREESOUND_API_KEY`; `FREESOUND_OAUTH_TOKEN` enables lossless WAV/AIFF/FLAC originals). Without OAuth2/local WAVs, remote previews are labeled `MP3`/`OGG` warnings to replace with lossless `.wav` before ship.
   - Store lossless `.wav` (or `.aiff`) source files in `Assets/` (never ship lossy `.ogg`/`.mp3` sources). Record every imported clip (title, author, URL, license `CC0` / `CC BY` / commercially cleared - avoid `CC BY-SA` unless legally vetted for proprietary DLC/soundtracks, edits) in `StreamingAssets/AudioCredits.txt` (`fetch_audio.py download` appends TASL rows automatically).
   - Set `Force To Mono` thoughtfully (global per-clip setting; saves 2x memory for pure point-source SFX at `Spread = 0`, optional when stereo `Spread > 0`), match `Load Type` to length (`Decompress`/`Compressed`/`Streaming`; note `Load In Background` has NO effect on `Streaming` clips), route via `AudioMixer` groups, and master to **`-24 LKFS +/-2 LU` (EBU R128 `-23 LUFS`) for PC/Console**, **`-18 LKFS +/-2 LU` for Mobile/Handheld**, **`-1.0 dBTP` true peak** (WebGL/browser builds may target `-18` to `-14 LUFS`).
