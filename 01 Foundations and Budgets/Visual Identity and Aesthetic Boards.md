---
title: Visual Identity and Aesthetic Boards
tags: [visual-identity, style-library, Scawy Game, Gamble With Your Friends, Fears to Fathom, Paratopic, A Short Hike, Unturned, aesthetics, art-bible, palette, composition, эстетика, айдентика]
status: local-guidance
---

<!-- tldr:start -->
- Define visual identity from a project-specific Art Bible and aesthetic board (silhouettes, material language, value key, typography, lighting) - no fixed catalog ID is required.
- Enforce cross-asset cohesion by placing every candidate asset next to an approved project benchmark frame under identical camera and lighting.
- Keep optional style archetypes (*Scawy Game*, *Gamble With Your Friends*, *Fears to Fathom*, *Paratopic*, *A Short Hike*, *Unturned*) strictly as reference examples; consult `UNITY_STYLE_LIBRARY` only when explicitly supplied by the user.
<!-- tldr:end -->

# Visual Identity and Aesthetic Boards

## From Collection to Decision | Aesthetic Board

Gather curated references across mood, prop construction, lighting, and UI presentation. Attach a concrete observation and source link to each item. When a visual direction is already locked, prioritize user-provided references and approved project frames. When the brief is still open, compare two distinct treatments of the same space using identical camera framing and content.

An after-hours school corridor can read like a quiet documentary photograph under diffused daylight or like a gritty security-camera feed with harsh exposure. The first focuses attention on personal student items; the second foregrounds sightlines and blind spots. The choice follows what clues the player is meant to read.

## Optional Reference Archetypes (Not a Closed Catalog)

Any genre or aesthetic (sci-fi, anime/cel-shaded, pixel 2.5D, dark fantasy, stylized realistic, abstract, or an intentional hybrid) defines its own Art Bible directly. The six archetypes below (*Scawy Game*, *Gamble With Your Friends*, *Fears to Fathom*, *Paratopic*, *A Short Hike*, *Unturned*) are optional reference examples illustrating distinct cohesive grammar:

| Reference Archetype | Example Game | Core Cohesion Drivers |
| --- | --- | --- |
| Realistic parody / grounded | Scawy Game | Everyday scale and believable materials contrasted with absurd actions |
| Party / stylized toon | Gamble With Your Friends | Clear gestures, chunky silhouettes, player color coding, diegetic action |
| Retro / VHS domestic | Fears to Fathom | Ordinary interiors, local practical light, era-authentic devices, restrained FX |
| PSX / retro low-poly | Paratopic | Faceted angular shapes, short palette, visible texels |
| Cozy low-poly | A Short Hike | Broad color masses, soft silhouettes, readable navigation routes |
| Block / voxel | Unturned | Consistent cell pitch, stepped silhouettes, harmonized palette |

If and only if the user explicitly supplies an external reference library via `UNITY_STYLE_LIBRARY`, you may inspect its `index.html`, `library.json`, or per-folder `STYLE.md` outside Unity `Assets/` as optional candidate references. Never hardcode a personal filesystem path or force a project into a 6-ID taxonomy.

## Project Cohesion Gate (Anti-Asset-Flip Check)

- Record one primary cohesive aesthetic direction (or intentional documented hybrid) in the project Art Bible before scaling production.
- Place any candidate asset (bespoke or third-party pack) beside an approved project benchmark asset under identical camera and lighting before mass reuse. Reject or harmonize mismatches in silhouette scale, texel density, roughness response, outline treatment, or palette.
- Document intentional local exceptions (object, reason, harmonization edits) so one-off hero pieces do not cause mid-production style drift.

## Environment Review Guidelines

- Compare at least two distinct locations from any named reference to separate game-wide style grammar from single-room props.
- During pure look-dev environment tests, omit unrequested decorative signage, logos, or characters; include signage, neon, or NPCs whenever the location brief calls for them (shopfronts, cyberpunk streets, arcades, populated hubs).
- Match finish to the Art Bible: for grounded matte/cozy toon scenes, lead with silhouette, clean rounded forms, and matte painted surfaces without unrequested neon or outlines; for domestic VHS interiors, test one dominant motivated fixture before adding post-FX; for realistic spaces, confirm door purpose, hardware, and utility routing.
- Place the strongest finished asset next to hero props, stairs, and utility lines at gameplay distance. If a background chair reads sharper than the primary interactive prop, refine or replace the weaker hero asset. Inspect structural joints, pipes, cable anchors/sag, and ground contact from both gameplay camera and side/low angles (single-angle contact can hide floating or clipping).

## What to Store in the Art Bible

| Decision | How to Reproduce | Valid Deviations |
| --- | --- | --- |
| Form language | Repeat long horizontal lines on windows, plaques, and archive lists | A vertical shaft number highlights the elevator |
| Lighting and color | Neutral working-light control frame, role-mapped swatches and accents | Emergency lighting shifts the room while indicators retain meaning |
| Materials and detail | Worn paint near handles, calmer surfaces away from touch zones | Close-up inspection objects hold higher micro-detail |
| Typography and UI | Label hierarchy, numeral sample, row selection, transition feel | Accessibility text scaling and high contrast take priority |
| Boundaries | Era-breaking items and unmotivated decorative clutter | Document the reason for any intentional local break |

Include one approved example each for a character, prop, UI screen, and environment, recording source path and gameplay camera distance. Do not stamp the same visual signature onto unrelated games.

## Series Identity Check

Place three small frames side by side with the game title hidden. Note where visual kinship breaks down across detail scale, outline treatment, material finish, contrast, or lighting. Fix the shared parameter before scaling asset production. Cross-reference [[Visual Research and Reference Gathering]] and [[Color Psychology and Palette Design]].

**XKoster Examples** · [Доска с эстетикой](https://www.youtube.com/shorts/5e20sqP-94o) · [Детализация в Undertale](https://www.youtube.com/shorts/hO-hu5p6P6k) · [Работа над видом игры, 5:10](https://youtu.be/un09YfxH51Q?t=310)

The workflow and checks above are adapted for UnityArtVault. Links point to author observations rather than Unity specifications.

## Reuse a Visual Decision, Not a Mood Adjective

On a repeat task, consult **the project's own accepted examples first**, not the longest list of references. Search the local Art Bible or project ledger for the *failure plus context* ("illegible gauge on oblique approach"), not just a genre ("nautical"). Open only the closest approved capture and the counterexample it replaced. A high score or a nice thumbnail in a study folder is not a shipping approval. Separate examples authorized for reuse from private inspiration. Never publish or copy a private board into the shared Vault.

Write a small visual recipe in project memory after a consequential accepted change:

| Field | Example from the tide-gauge diagnostic |
|---|---|
| Reuse when | A functional object behind a shelter must read on two walking approaches. |
| Evidence / cause | Beauty + visible/solo mattes: front sheet occluded the instrument in both views. |
| Smallest intervention | Keep the landmark and original paint; turn the obstruction into overhead shelter. |
| Preserve / reject | Preserve the supported roof and player route. An emissive outline would not fix the blocked face. |
| Where it stops applying | A reveal intended to stay hidden, translucent fabric, or a required screen-space HUD occluder. |
| Proof to retain | Project-relative captures, camera/state, approved scope, owner or review status, and a reminder to retest if the route changes. |

Only promote the method into reusable *general* guidance if it also makes sense in a different setting. Keep the specific palette, prop shape and measured percentage with that project. If another scene arrives with the same symptom but the matte is already clear, do not replay the old fix: inspect lighting, grade or material instead.
