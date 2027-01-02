---
title: Visual Fidelity and Reference Comparison
tags: [visual-fidelity, comparison, capture, recapture, mismatch, play-mode, сравнение, скриншот]
status: local-guidance
---

<!-- tldr:start -->
- Compare the reference, baseline Play Mode capture, and revised capture under identical conditions; evaluate blind readability first, then fidelity to intent.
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
