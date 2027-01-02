---
title: Visual Fidelity and Reference Comparison
tags: [visual-fidelity, comparison, capture, recapture, occlusion, matte, silhouette, lookdev, видимость, окклюзия, mismatch, play-mode, сравнение, скриншот]
status: local-guidance
---

<!-- tldr:start -->
- Compare the reference, baseline Play Mode capture, and revised capture under identical conditions; evaluate blind readability first, then fidelity to intent.
- Isolate geometric occlusion from material and lighting failures using a matched visible/solo matte pair.
- Log location, impact, fix, and recapture result for every material discrepancy; never confirm interactive behavior from a single static screenshot.
<!-- tldr:end -->

# Visual Fidelity and Reference Comparison

## Two Passes | Blind and Reference Review

Inspect the live gameplay frame first without captions or notes. Record the first focal point, action clarity, lost silhouettes, and misleading affordances before opening the reference. Only then compare against the reference and Art Bible. Readability and reference match are distinct checks: a clear UI can miss the style, and a faithful match can be unreadable.

## Reproducible Capture Protocol

Record scene, camera transform, FOV, resolution, UI scale, lighting state, device state, and accessibility mode. For motion, match the exact phase or capture a short frame sequence. Save originals before and after. For in-world displays, inspect both the raw screen surface and the player's viewing distance. When the reference camera angle is unknown, note the limit and compare only angle-invariant traits.

| Order | What to Compare | How to Verify |
| --- | --- | --- |
| 1 | Silhouette, framing, focal placement | Shrunk thumbnail, relative proportions |
| 2 | Value key, contrast, color accents | Identify lost forms or distracting backgrounds |
| 3 | Component ratios, row density, typography, spacing | Measure relative to panel width and row height |
| 4 | Materials, contact, texel scale, states | Close-up and gameplay distance; idle and active |

## Discrepancy Ledger | Before and After

Illustrative example (not a real test run): in the reference, the list spans 60% of usable screen width; in the build, it spans 38% and clips filenames. Narrow the sidebar, re-measure, and test both long filenames and keyboard focus. When larger type is chosen for accessibility, log it explicitly as an intentional deviation.

Fix defects that hurt scene readability and task access first, then recapture with identical camera parameters. Mark each row `fixed`, `intentional deviation`, `open`, or `unverified`. If Play Mode is unavailable, document what preview was used instead. Controls, skip flows, and audio require runtime tests beyond screenshots.

For overall scoring, use [[Asset Quality Rubric and Blind Critique]]. For UI specifics, see [[UI Art Direction, Reference Analysis and Visual Fidelity]].


## Diagnose a Missing Read With Matched Passes

Choose one actionable question, e.g. "Can a player find the gauge face on the way onto the pier?" Bind it to a target, a view and a state. A secret may need to stay hidden until the opposite state. A pale world with deliberately compressed values is not defective because a contrast score is low.

1. **Establish a reference contract.** At the viewing distance that matters, annotate two visible relationships in the reference: e.g. clear gap between the hook and post, handwheel spans about a third of its cabinet. Use fractions relative to a stable feature visible in both images. Note the camera and evidence uncertainty. Decide one protected trait and one freedom (such as palette). If FOV, pitch or pose differ, match the camera or skip the ratio; do not stretch the render to fit.
2. **Capture a test pair.** Lock camera, lens, resolution, pose, LOD, lighting, display transform, AA and time; repeat at the entry and one oblique gameplay point. Save the normal display-sRGB beauty PNG. For each viewpoint obtain opaque grayscale masks: (a) same target white with black *depth-writing* occluders; (b) target white with other geometry hidden. Background black in both. The solo mask measures the target's **in-frame** projection, not its total uncropped silhouette.
3. **Choose the cheapest discriminating pass.** A nearly empty visible mask but a large solo mask implies blockage: locate the blocker by temporarily excluding a suspected group. Small solo mask implies framing/scale; changing albedo cannot recover lost pixel area. Comparable masks with a hard-to-identify subject suggest shape, local contrast, pattern competition or an internal feature too small. Toggle *one* variable and recapture. A high visible fraction is not evidence that the object is recognizable.
4. **Separate material, light and image processing.** If the albedo-only view already merges with the background, compare adjacent materials or break up the background shape. If albedo is separable but the lit view merges, compare lighting with and without normal maps; test the direction of one broad source or the environment reflected by a metal, rather than immediately increasing saturation. If only the graded/composited frame fails, A/B fog, exposure, bloom or the HUD one at a time at the same camera. Restore debug overrides before recording.
5. **Keep the cheapest effective edit.** After changing the blocked sightline or surface read, recapture the *same* entry and oblique views and the opposite gameplay state. Record an actual frame, the diagnosis, which fix you rejected and why. If the player must read symbols or infer interactivity, test that separately with a person or interaction trace. The image comparison cannot certify either.

**How to get masks.** In Blender use an opaque-target Cryptomatte mask, then render the same view with non-target renderables excluded. A small isolated duplicate scene with unlit black/white ID materials and unchanged depth is an alternative, not a material preview. Preserve the target's cutouts and LOD in both masks. In Unity use an isolated QA scene copy/render capture with matched camera, projection, animation and depth testing; override only RGB output on a duplicate of the target shader if its vertex deformation/clip affects silhouette. URP's Rendering Debugger can isolate material properties and lighting, but albedo is not a segmentation mask. For UI occlusion compare a real HUD-on and HUD-off beauty pair separately. Glass, alpha blending, DOF, dither/transparency or temporal jitter that cannot be matched? Do not infer a precise visible fraction from a hard mask. Label the limitation.

**Optional read-only probe.** Invoke `skills/unity-art-direction/scripts/frame_probe.py beauty.png visible.png isolated.png` with Python 3 and FFmpeg. It accepts opaque 8-bit RGB/grayscale PNGs and thresholds the matte at 128; export the beauty as display-sRGB before decoding. It counts visible/isolated pixels and nearby differences across actual four-neighbor silhouette edges in linearized display luminance. Median measures a typical edge, p10 a weaker one. An empty visible matte is a legitimate hidden target; an empty solo matte is not a usable comparison. Mismatched sizes or visible pixels outside the solo mask invalidate a pair. This subset check cannot detect every misaligned pair; compare camera settings yourself. Border contact, few pixels, color-only differences, noise and transparent silhouettes can dominate the numbers. No universal thresholds, saliency score, player preference or proof of style.

**Worked capture: tidal gauge.** Two original 560x320 Blender 5.3.1 Cycles views contained a bright orange tide gauge behind a row of adjustable weather panels. The gauge was meant to read from the arrival and side approaches. The visible masks occupied just 163 of 5,565 isolated pixels and 212 of 8,065 respectively. Instead of making the enamel brighter, the panels were folded overhead as a rain roof. Both views now showed their full in-frame target. The arrival median edge difference actually *fell* from 0.100 to 0.048: the few dark fragments visible before had stronger edges than the now readable full face. Keep the spatial improvement, not the higher metric. This was an opaque Blender render check, not a Unity build or a measured player study.

**Sources, not mandatory presets:** [Unity 6 URP Rendering Debugger](https://docs.unity3d.com/6000.0/Documentation/Manual/urp/features/rendering-debugger-reference.html) for material and lighting diagnostics; [Blender render passes](https://docs.blender.org/manual/en/latest/render/layers/passes.html) for selection masks and transparency limitations. [EL4CTEO, lighting and look development](https://github.com/EL4CTEO/blender-skills/blob/164b01d081a3a45920402b527c0dddb4b02a3b14/skills/blender-lighting-lookdev/SKILL.md) (MIT) is a useful fixed-rig material comparison; [calebrisc/blender-modeler](https://github.com/calebrisc/blender-modeler) (MIT) is a multi-view critique reference. The probe, worked case, and diagnostic procedure here are original; no external add-on needs to run.

## Measure a specific shot without grading the whole image

Use this when the right objects are present but the render still looks wrong. Freeze the hero camera/aspect/FOV, pose, crop, internal and output resolution, exposure/view transform, AA and post state. Compare *opaque display-sRGB* exports at the same size, not HDR buffers, photographs of screens, thumbnails or editor overlays. If the authorized reference has a larger resolution but the exact same aspect ratio, establish the common comparison size once by proportional full-frame downsampling, with no crop or stretch; preserve the original for visual inspection. Convert to opaque sRGB PNG if necessary. Matching raster dimensions alone does not match the camera. If an unknown lens or a clipped source prevents comparison, mark the cue unverified. First compare two static landmarks on different depth planes; a mismatch on both is a camera/blockout question before it is a mesh or shader problem.

1. Choose **a few visible cues** before editing: e.g. the upper lip of an opening and its lower tip; an unobstructed patch of the body; near/mid/far samples on one diffuse receiver; two parallel dark-to-lit lines across one cast edge. If the surface moves or no longer fills a patch, record that as a framing/shape failure rather than reading a color difference. Draw no source pixels into textures, cards or geometry. All measurements stay project-local.
2. Copy `skills/unity-art-direction/examples/shot-contract.json` and `shot-observed.json`. Example coordinates/tolerances describe **a synthetic calibration board only**: replace them. Use [0,1] coordinates of pixel centers, top-left (0,0), bottom-right (1,1); rectangles are inclusive [left,top,right,bottom]. Freeze the reference contract, evidence and intentional exceptions *before* opening the baseline. For each new render mark its corresponding points unaided in the separate observations file; use null if occluded, not the reference point. In a blind A/B that gives artists only a scene brief, only the evaluator sees the still or these measurements; do not leak feedback into either arm before both are locked.
3. Run the same command against baseline and revision:
   ```bash
   SKILL="${UNITY_ART_VAULT:-$HOME/Documents/UnityArtVault}/skills/unity-art-direction"
   python3 "$SKILL/scripts/shot_delta.py" reference.png render.png contract.json render-observed.json > local-deltas.json
   ```
   Python 3 + FFmpeg, just like `frame_probe.py`; no Pillow/model/network. Use a new output file per render. Exit 2 means invalid input; exit 0 means the comparison ran, **not** a quality pass. Read `unmeasurable` before the ranked `deltas`. `delta` is render minus reference. Absolute error divided by your predeclared tolerance orders inspection, not artistic importance; a vector uses its worst component. No global quality number. Set tolerances from the project's accepted variation and genuine measurement error (re-mark the point or repeat the capture); do not change them to make a run green. For vector channels declare a tolerance in the matching units.

| Probe | What it measures | What to change or distrust |
| --- | --- | --- |
| `landmark.xy` | Manually observed normalized x/y, separate fractions of image width/height. Two points around the same hole expose gap size; compare both signs. | If stable anchors match but this contour misses, reshape its editable profile. Check another view to distinguish depth from a flat cutout. Coordinates alone do **not** verify that a pixel is a landmark. |
| `patch.value/spread/rgb` | Median linearized display luminance Y and p90-p10 spread (0-1); per-channel median encoded RGB (0-255). Local samples, no perceptual color-distance claim. | Select homogeneous material areas away from boundaries, texture holes, UI and highlights. If two materials or two light zones are mixed, split the patch. Compare flat-color, normal-only, lit and graded passes to identify the cause. |
| `patch.grain1/grain4` | p75 of mean absolute horizontal/vertical Y differences at 1 or 4 **output pixels**, over at most 1024 deterministic positions; summary, not a texture classifier. | If patches have equal values but wrong scale, render clean with grain/DOF temporarily off. If the outer contour or grazing silhouette is missing a bulge, move vertices or bevel the profile. Do not put noise on a flat mesh to simulate volume. |
| `falloff.levels` | Median 3x3 Y at 3-8 ordered near/mid/far spots, divided by the first value, result excludes the first spot. Under 0.02 at origin gives no result. | Use the *same* receiving material away from edges and shadow contacts. Add a separate patch at the near spot for absolute value: matching a normalized curve does not establish exposure. Output is appearance after tonemapping, not a physical inverse-square fit. |
| `shadow.edge/width` | On a dark-to-lit line of at least 20 px, median 3x3 Y; dark/lit medians over each end tenth. Edge = interpolated 50% crossing, width = distance between 20% and 80% crossings, both as fractions of the transect. Ambiguous steps or contrast below 0.04 Y are not scored. | Use generous dark/lit plateaus and a line roughly normal to the boundary. Use two spaced transects plus a manually located shadow tip to separate displacement, angle and softness; one line cannot identify shadow shape. Patterned receivers or overlapping shadows may need a debug pass or manual landmarks. |

Change **one** controllable quantity, then recapture both the target and a held-out oblique view (with its own contract). When measurements improve but the silhouette, readability, mood or another required view gets worse, reject the fix and log why. Do not collapse unmeasured geometry, UI legibility, motion, response or artistic quality into this report. Asset authors get an editable control and a before/after failure, not a screenshot template.

Sources: [W3C definition of sRGB relative luminance](https://www.w3.org/TR/WCAG22/#dfn-relative-luminance) for the transfer/weights only, not a WCAG or visual-quality score; [Blender Color Management](https://docs.blender.org/manual/en/latest/render/color_management.html) for the difference between scene-linear data and view/display transforms; [Unity URP Rendering Debugger](https://docs.unity3d.com/6000.0/Documentation/Manual/urp/features/rendering-debugger-reference.html) for isolating rendering stages. Comparison probes and the calibration board are original.
