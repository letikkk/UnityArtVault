---
title: Visual Research and Reference Gathering
tags: [visual-research, reference-gathering, moodboard, screenshots, референсы, подбор, мудборд]
status: local-guidance
---

<!-- tldr:start -->
- Inspect actual images before claiming a style match; record exact sources and separate direct observations from hypotheses.
- Derive testable project decisions from recurring visual traits and verify one benchmark sample before producing the full series.
<!-- tldr:end -->

# Visual Research and Reference Gathering

## Reference Search Protocol

1. Clarify the exact target of comparison. An in-world desktop, gameplay HUD, and main menu inside the same game can speak distinct visual languages. Record the required screen, camera angle, state, and version when known.
2. Start with user-attached materials and approved project frames. If only a title is named, search for primary images when web access is available using queries for the title, screen type, and specific interaction. Prioritize developer materials and raw gameplay captures.
3. Open and inspect the actual images. Cross-check multiple independent frames across different angles or states. Exclude mods, fan mockups, third-party overlays, and stream scaling artifacts unless they are the explicit target. Search snippets never confirm visual appearance.
4. When only one frame exists, document strictly what is visible and leave unseen properties explicitly unknown. When no images are reachable, continue independent work on logic and rough composition and mark visual similarity unverified. Request a specific missing frame only when it cannot be obtained and it materially changes the design decision.

## Evidence Record

Fill one row per major visual decision. Below is an illustrative example for an original terminal interface:

| Source and Context | Observed | Hypothesis | Decision and Verification |
| --- | --- | --- | --- |
| Local capture A, file list, 1280x720 | 12 evenly spaced complete rows visible in a 300 px height | Row pitch is ~25 px assuming zero outer padding | Measure baseline-to-baseline spacing; test long wrapping names |
| Capture B, same screen in error state | Message occupies bottom row while list stays stationary | Bottom row is reserved for status output | Compare against idle state and test overflow behavior |

Replace A/B with exact paths, URLs, or video timestamps in real project records. Flag disputed traits and version differences. Static screenshots cannot prove animation duration, audio timing, or input order.

## From Observations to Project Rules

Write a short list of persistent visual traits, allowed variations, and choices that contradict the references. Document any change made for readability or accessibility. Build original layouts, art, and labels - visual analysis alone never grants license to copy third-party assets into a game.

For geometry, surface, and mood separation, see [[Reference Gathering and Style Bible]]. For specific screen analysis, see [[UI Art Direction, Reference Analysis and Visual Fidelity]]. Before scaling production, compare your benchmark sample using [[Visual Fidelity and Reference Comparison]].
