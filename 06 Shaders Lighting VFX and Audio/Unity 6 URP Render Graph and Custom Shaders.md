---
title: Unity 6 URP Render Graph and Custom Shaders
tags: [shaders, hlsl, urp, render-graph, srp-batcher, gpu-resident-drawer, psx, unity6]
status: verified
---

<!-- tldr:start -->
- URP Compatibility Mode was deprecated in Unity 6.3 LTS and fully removed in Unity 6.4+. All custom URP passes in Unity 6.7 LTS must implement `RecordRenderGraph` and should be validated with `using-unity` `validate-urp-render-graph-renderer-feature`.
- Dynamic Batching was removed in Unity 6.6; cut CPU draw-call overhead using identical `CBUFFER_START(UnityPerMaterial)` blocks for SRP Batcher plus GPU Resident Drawer and GPU Occlusion Culling in `Forward+` or `Deferred+`.
- Inspect Render Graph passes in a live Unity 6.7 LTS Editor with the `render_graph` Unity CLI commands (requires `com.unity.pipeline` and an open Render Graph Viewer window), and inspect GPU batches in Frame Debugger (`Hybrid Batch Group`).
- Keep shader variant counts lean with `shader_feature_local` and `IPreprocessShaders`, and defer Shader Graph HLSL node reflection to `using-unity` `shader-graph-create-custom-node`.
<!-- tldr:end -->

# Unity 6 URP Render Graph and Custom Shaders

Unity 6.7 LTS (6000.7) and Unity 6.3 LTS (6000.3) center custom URP rendering on Render Graph and GPU-driven batching (Unity 6.0 LTS reached EOL on 2026-10-16). Compatibility Mode (`URP_COMPATIBILITY_MODE`) was deprecated in 6.3 LTS and completely deleted in Unity 6.4, so legacy `Execute` + `RTHandle` passes no longer compile on 6.7 LTS.

## 1. SRP Batcher Survival Rules and Dynamic Batching Removal

Unity deprecated Dynamic Batching in 6.5 and removed it in 6.6. Modern URP draw-call efficiency depends strictly on SRP Batcher and GPU Resident Drawer.

If even one property is missing from a pass's `UnityPerMaterial` buffer or declared in a different order, Unity silently kicks the shader out of the SRP Batcher:
- Put all scalar, vector, and color properties (never `TEXTURE2D` or `SAMPLER`) inside `CBUFFER_START(UnityPerMaterial) ... CBUFFER_END`.
- Repeat the exact same `CBUFFER` declaration in `ForwardLit`, `ShadowCaster`, `DepthOnly`, and `DepthNormals` passes via one shared `HLSLINCLUDE` block or `.hlsl` include file.
- Verify `SRP Batcher: compatible` inside the Shader Inspector and confirm batching in Frame Debugger.
- In Unity 6.7 LTS, Shader Graph exposes native Stencil and Depth overrides, reducing how often you need hand-written HLSL solely for portal or outline masks.

## 2. Unity 6 Render Graph ScriptableRenderPass Skeleton (C#)

Always validate new or migrated `ScriptableRendererFeature` code against `using-unity` `validate-urp-render-graph-renderer-feature`. For simple fullscreen blits (for example, a 480x270 Bayer quantization pass or custom outline pass), prefer `renderGraph.AddBlitPass` (`RenderGraphModule.Util`) over manual `AddRasterRenderPass` + `Blitter.BlitTexture` (and sample `_BlitTexture`, NOT `_MainTex`, inside your custom shader):

```csharp
using UnityEngine;
using UnityEngine.Rendering;
using UnityEngine.Rendering.RenderGraphModule;
using UnityEngine.Rendering.RenderGraphModule.Util;
using UnityEngine.Rendering.Universal;

public sealed class FullscreenBlitPass : ScriptableRenderPass
{
    private readonly Material _material;

    public FullscreenBlitPass(Material material, RenderPassEvent evt)
    {
        _material = material;
        renderPassEvent = evt;
        requiresIntermediateTexture = true;
    }

    public override void RecordRenderGraph(RenderGraph renderGraph, ContextContainer frameData)
    {
        if (_material == null) return;

        var resources = frameData.Get<UniversalResourceData>();
        if (resources.isActiveTargetBackBuffer) return;

        TextureHandle source = resources.activeColorTexture;
        var desc = renderGraph.GetTextureDesc(source);
        desc.name = "_CustomBlitTemp";
        desc.depthBufferBits = 0; // Color-only transient target (validate-urp-render-graph-renderer-feature Check #4)
        desc.clearBuffer = false;
        TextureHandle destination = renderGraph.CreateTexture(desc);

        // Preferred helper for simple fullscreen material blits (Check #6); shader reads _BlitTexture, not _MainTex.
        var blitParams = new RenderGraphUtils.BlitMaterialParameters(source, destination, _material, 0);
        renderGraph.AddBlitPass(blitParams, passName: "CustomFullscreenBlit");

        // Swap active color handle instead of paying a second copy-back blit
        resources.cameraColor = destination;
    }
}
```

Key Render Graph rules:
- Choose the tightest pass API: `AddRasterRenderPass` for standard fragment/fullscreen draws, `AddComputePass` for compute shaders, and `AddUnsafePass` only when legacy command buffer calls are unavoidable (unsafe passes prevent Render Graph pass merging).
- Allocate transient textures via `renderGraph.CreateTexture` (or `UniversalRenderer.CreateRenderGraphTexture`), never `new RenderTexture` inside a pass.
- In Unity 6.7 LTS, inspect culled or unmerged passes and per-camera resource lifetimes via the live-Editor Unity CLI `render_graph` commands (requires `com.unity.pipeline` and an open Render Graph Viewer window; do not assume headless `-nographics` CI execution until verified on a live `6000.7` build).
- For retro PSX quantization, run Bayer 4x4 dithering at low resolution (480x270) before upscaling so dither dots align cleanly with chunky pixels.

## 3. GPU Resident Drawer and GPU Occlusion Culling (Unity 6.3 and 6.7 LTS)

GPU Resident Drawer uses `BatchRendererGroup` instancing to collapse CPU draw-call submission overhead across dense scenes. GPU Occlusion Culling uses current and previous frame depth pyramids on the GPU to cull hidden instances without CPU baked occlusion data (note that legacy Baked Occlusion Culling was deprecated in Unity 6.7 LTS).

Mandatory prerequisites to enable both in URP:
1. Keep Render Graph enabled (mandatory in 6.4+/6.7 LTS; in 6.3 LTS ensure Compatibility Mode is OFF under `Edit > Project Settings > Graphics > URP`).
2. Set `Project Settings > Graphics > Shader Stripping > BatchRendererGroup Variants` to `Keep All`.
3. In your active Universal Renderer asset, set `Rendering Path` to `Forward+` or `Deferred+` (both support GRD and GPU Occlusion Culling in Unity 6.1+ / 6.3 LTS / 6.7 LTS).
4. In your active URP Asset (`Show All Advanced Properties`), set `GPU Resident Drawer` to `Instanced Drawing`.
5. Enable `GPU Occlusion Culling` in the URP Asset / Universal Renderer settings for dense or occluded indoor/urban scenes.
6. Verify active instanced batches in Frame Debugger (look for `Hybrid Batch Group`) and inspect culled vs visible instances in Rendering Debugger.

Notes:
- Custom shaders used with GPU Resident Drawer must support DOTS instancing / SRP Batcher compatibility; unsupported materials fall back to standard rendering.
- **Concrete GameObject-level GRD exclusions** (silently exclude objects from `Hybrid Batch Group`): `MaterialPropertyBlock` (also breaks SRP Batcher!), `Animator`/`Animation` in hierarchy, `LightProbeProxyVolume` or `Anchor Override`, `OnWillRenderObject`/`OnBecameVisible`/`OnBecameInvisible` callbacks, non-default `sortingLayerID`/`sortingOrder`, `> 128` materials on one renderer/group, and GPUs/APIs lacking Compute Shaders (OpenGL ES 3.0, visionOS).
- In Unity 6.7 LTS, Static Batching is disabled by default in new URP templates to maintain compatibility with Surface Cache GI and GPU-driven workflows.

## 4. Shader Variant Stripping and Shader Graph Custom HLSL

Uncontrolled shader keywords inflate build times, player RAM, and runtime shader-compilation hitches:
- Prefer `#pragma shader_feature_local` over global `#pragma multi_compile` for material inspector toggles so unused combinations strip automatically.
- Strip unused platform/lighting variants deterministically with an `IPreprocessShaders` build hook and warm critical runtime variants with a Shader Variant Collection.
- Never leave `Strip Debug Variants` enabled in URP Graphics Settings when building a Development Player intended for Rendering Debugger inspection; re-enable stripping for Release builds.
- When exposing custom HLSL functions inside Shader Graph, defer to `using-unity` `shader-graph-create-custom-node` for reflection-safe node authoring.

## 5. Reusable PSX Vertex Jitter and Controlled Affine UV Snippet (URP HLSL)

Declare `noperspective float2 uvAffine` directly on the varyings struct so the GPU skips perspective-correct interpolation cleanly, guard `clipPos.w` against near-zero division, and keep `_AffineBlend = 0.0` on horizontal roads and ground planes to avoid motion sickness:

```hlsl
struct Varyings
{
    float4 positionCS             : SV_POSITION;
    float2 uvPersp                : TEXCOORD0;
    noperspective float2 uvAffine : TEXCOORD1;
    half4  color                  : COLOR;
};

// Vertex stage (requires _VertexSnapRes in UnityPerMaterial CBUFFER)
Varyings Vert(Attributes input)
{
    Varyings output;
    float4 clipPos = TransformObjectToHClip(input.positionOS.xyz);
    if (_VertexSnapRes > 0.0 && clipPos.w > 1e-5)
    {
        float aspect = _ScreenParams.y / _ScreenParams.x;
        float2 grid = float2(_VertexSnapRes, _VertexSnapRes * aspect) * 0.5;
        clipPos.xy = floor(clipPos.xy / clipPos.w * grid + 0.5) / grid * clipPos.w;
    }
    output.positionCS = clipPos;
    output.uvPersp = TRANSFORM_TEX(input.uv, _BaseMap);
    output.uvAffine = output.uvPersp;
    output.color = input.color;
    return output;
}

// Fragment stage: 0.0 on horizontal roads, 0.25-0.40 on walls and props
half4 Frag(Varyings input) : SV_Target
{
    float2 uv = lerp(input.uvPersp, input.uvAffine, _AffineBlend);
    half3 albedo = SAMPLE_TEXTURE2D(_BaseMap, sampler_BaseMap, uv).rgb;
    albedo *= lerp(half3(1.0, 1.0, 1.0), input.color.rgb, _VertexColorStrength);
    return half4(albedo, 1.0);
}
```

## 6. Rainy Puddle Mask and Ripple Smoothness Snippet

Drive wet street reflections cheaply without realtime planar reflection cameras:
- Tile a `128x128` grayscale puddle mask (`R = 0` damp stone, `R = 1` standing water).
- Multiply damp albedo by `lerp(1.0, 0.65, wetFactor)` so wet stone darkens naturally.
- Set `smoothness = lerp(_DampSmoothness /*0.38*/, _PuddleSmoothness /*0.85*/, puddleMask)`.
- Perturb puddle normals with a cheap 4-frame low-res ripple flipbook fading to flat `(0,0,1)` outside puddles so only standing water ripples under rain.

## Common Mistakes

- Leaving legacy `Execute(ScriptableRenderContext, ref RenderingData)` code when upgrading from 6.3 LTS to 6.7 LTS: Unity 6.4 deleted `URP_COMPATIBILITY_MODE` completely, causing compile failures.
- Forgetting to set `BatchRendererGroup Variants = Keep All` when enabling GPU Resident Drawer: meshes vanish or fall back silently in player builds.
- Calling `Blitter.BlitTexture` with a second copy-back pass instead of reassigning `resources.cameraColor = destination`: wastes full-screen memory bandwidth every frame.
- Using global `multi_compile` instead of `shader_feature_local` for material toggles: explodes shader variants exponentially (`2^N`), spiking build times and RAM.
- Forgetting `clipPos.w` zero guard on vertex snap when vertices sit behind the camera near plane: causes exploding full-screen triangles.
- Skipping `ShadowCaster` pass in custom HLSL shaders: meshes stop casting shadows in URP.
- Using `noperspective` affine UVs on WebGL/GLES targets without testing fallback behavior across backends.

## Checklist

- [ ] `UnityPerMaterial` `CBUFFER` identical across all passes; Shader Inspector shows SRP Batcher compatible.
- [ ] All custom URP renderer features implement `RecordRenderGraph` and pass `using-unity` `validate-urp-render-graph-renderer-feature`.
- [ ] GPU Resident Drawer and GPU Occlusion Culling configured with `Forward+` or `Deferred+` and `BatchRendererGroup Variants = Keep All`, verified as `Hybrid Batch Group` in Frame Debugger.
- [ ] Local shader keywords (`shader_feature_local`) used instead of unnecessary global `multi_compile`.
- [ ] PSX `_AffineBlend` set to `0.0` on horizontal roads and `0.25-0.40` on walls/props, with `clipPos.w` guarded.
- [ ] Pass merging and resource usage verified via Frame Debugger or Unity 6.7 `render_graph` CLI. See [[Unity 6 CPU GPU Profiling Frame Debugger and RenderDoc Triage]].

## Verified Primary References

- Unity 6.7 LTS and 6.3 LTS URP Render Graph Introduction: https://docs.unity.com/en-us/engine/6000.7/manual/render-pipelines/universal-render-pipeline/customizing-urp/render-graph/introduction and https://docs.unity.com/en-us/engine/6000.3/manual/render-pipelines/universal-render-pipeline/customizing-urp/render-graph/introduction
- Unity 6.4 Release Notes and Upgrade Guide (Compatibility Mode Removal): https://docs.unity3d.com/6000.4/Documentation/Manual/WhatsNewUnity64.html and https://docs.unity3d.com/6000.4/Documentation/Manual/UpgradeGuideUnity64.html
- Unity 6.7 LTS Release Notes (`render_graph` CLI, Shader Graph Stencil/Depth, Static Batching Default): https://docs.unity3d.com/6000.7/Documentation/Manual/WhatsNewUnity67.html
- Unity 6.6 Release Notes (Dynamic Batching Removal): https://docs.unity3d.com/6000.6/Documentation/Manual/WhatsNewUnity66.html
- Unity 6.7 LTS and 6.3 LTS GPU Resident Drawer Manual: https://docs.unity.com/en-us/engine/6000.7/manual/analysis/graphics-performance-profiling/in-urp/reduce-draw-calls-urp/reduce-rendering-work-on-cpu/gpu-resident-drawer and https://docs.unity.com/en-us/engine/6000.3/manual/analysis/graphics-performance-profiling/in-urp/reduce-draw-calls-urp/reduce-rendering-work-on-cpu/gpu-resident-drawer
- Unity 6.7 LTS and 6.3 LTS GPU Occlusion Culling Manual: https://docs.unity3d.com/6000.7/Documentation/Manual/urp/gpu-culling.html and https://docs.unity3d.com/6000.3/Documentation/Manual/urp/gpu-culling.html
- Unity RenderGraph Per-Object Outline Sample (Apache 2.0, 6000.0.9f1 baseline - cross-check against 6000.3/6000.7): https://github.com/Unity-Technologies/Per-Object_Outline_RenderGraph_RendererFeature_Example
- Unity RenderGraph Webinar Sample (Unity Companion License, 6000.3.3f1, reference only): https://github.com/Unity-Technologies/RenderGraphWebinarSample01
