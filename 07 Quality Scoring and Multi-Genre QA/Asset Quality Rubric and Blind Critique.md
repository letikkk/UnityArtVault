---
title: Asset Quality Rubric and Blind Critique
tags: [qa, rubric, critique, scoring, assets, playtest, roast, xkoster, unity6]
status: verified
---

<!-- tldr:start -->
- Scope the full 10-criterion weighted rubric (`>= 8.5 / 10`) and `QA/` before/after archive to vertical-slice, storefront, and milestone hero reviews; use lightweight pass/fail checks plus N/A weight re-normalization for solo prototypes and isolated static props.
- Fail fast on automatic hard gates (missing shader, inverted normals, broken collision, console errors, uncredited assets, or forbidden `AudioClip.Create` synthesis when project policy bans it).
- Pair blind gameplay-camera captures with Xkoster's empirical 18-Games failure taxonomy (69% missing feedback, 65% style/AI-slop mismatch, 54% affordance or first-60s failures) and publisher-roast visual hygiene gates.
- Run honest anti-toxic-positivity critiques: capture before-shots -> score pixel regions -> fix the top 3 lowest-effort, highest-impact issues -> recapture matched camera angles.
<!-- tldr:end -->

Related local workflow: [[Visual Fidelity and Reference Comparison]].

# Asset Quality Rubric and Blind Critique

Saying "looks good" does not raise project quality. Use concrete, evidence-backed scoring modeled on studio art review gates and field-tested indie roast criteria so every iteration fixes real defects.

## Hard Fail Gates (Automatic Reject Regardless of Score)

An asset, level block, or playable vertical slice fails immediately and returns to work if ANY applicable gate triggers:
- Pink/magenta missing shader or broken material reference (`Hidden/InternalErrorShader`).
- Inverted backface normals visible from the player route.
- Floating ground prop (> 2 cm air gap when meant to sit grounded), unintended disconnected structural joinery (parts stopping short of their mount/support, floating fixtures lacking ceiling/wall anchors, unseated posts/foundations, furniture clipping inside solid walls), or blocked doorway impeding the player capsule.
- Non-uniform or unapplied Transform scale != `(1, 1, 1)` on root prefab causing physics/collider bugs.
- Console compilation errors or repeating Play Mode `NullReferenceException`s.
- Uncredited third-party audio/textures, copyrighted test brands/DMCA music, or `AudioClip.Create` procedural synthesis (when project policy bans procedural synthesis).

## 10-Point Scoring Rubric (Vertical-Slice and Hero-Asset Reviews)

Apply the full weighted rubric to milestone hero assets, vertical slices, and key storefront scenes (`>= 8.5 / 10` target; `>= 7.5` for background shells). For early prototypes or isolated static props, run lightweight pass/fail checks against the hard gates and re-normalize weights across applicable criteria only so a crate is never docked for missing Audio/VFX or LODs.

| # | Criterion | Weight | 4 / 10 (Weak) | 7 / 10 (Passable) | 9-10 / 10 (Studio Quality) |
| --- | --- | --- | --- | --- | --- |
| 1 | Silhouette & Shape Hierarchy | 1.5 | Primitive box/cylinder, unrecognizable in black | Clear primary form, minor secondary detail | Crisp big/medium/small hierarchy, iconic at distance |
| 2 | Proportions & Scale | 1.0 | Doorway tiny/huge vs eye height | Roughly plausible, minor mismatches | Matches locked profile scale (`1.2-1.5 m W x 2.4 m H` Pillar 09 1P baseline, or deliberate `1.0-1.2 m W x 2.1 m H` horror/realistic override; `0.15 m` curb, `1.7 m` eye) |
| 3 | Topology & Deformation | 1.0 | N-gons, stretched quads, collapsed elbows | Clean static flow or basic joint loops | Clean loops (or intentional PSX collapsible triangles), zero shading pinch or affine warp |
| 4 | UV Layout & Texel Density | 1.0 | Stretched stripes, wild density jumps | Mostly even density, visible repeats | Consistent target px/m, smart trim sheets, zero seam breaks |
| 5 | Material & Style Cohesion | 1.5 | Pure `#000`/`#fff`, plastic metal, mixed packs | Believable base response, flat wear | Grounded roughness/smoothness contrast, unified palette, dampness/wear tells story |
| 6 | Lighting & Fog Response | 1.5 | Pitch black mud or flat gray wash | Readable main light, weak depth | Clear warm/cool zones, readable grayscale tiers, crisp fog falloff |
| 7 | Unity Import Hygiene | 0.5 | Wrong sRGB, `Read/Write` on, leaf bones | Mostly clean presets | Deterministic prefixes, proper BC7/BC5/ASTC/None, clean `.meta` |
| 8 | Performance & LODs | 0.5 | Uncapped overdraw, no LODs, excessive mats | Acceptable FPS, minor draw spikes | Meets starting budget heuristic, shared trim sheets, proper LOD/far-clip |
| 9 | Audio / VFX Cohesion | 0.5 | Silent world or grating/uncredited audio | Basic ambient + footsteps | Cohesive audio/foley (real recordings when policy requires), surface-tagged steps, contained subtle rain/dust |
| 10 | In-Context Readability | 1.0 | Blends into noise; player gets lost | Findable after searching | Instant 1-second affordance from gameplay spawn camera |

Compute the weighted average using only applicable criteria:

```text
score = sum(score_i * weight_i for applicable i) / sum(weight_i for applicable i)
```

When all 10 criteria apply, `sum(weight_i) = 10.0`. Cross-check Doorway, Corridor, and Ceiling dimensions against [[Level Design Metrics ProBuilder Greyboxing and Spatial Flow]] (comfortable 1P/3P baseline) and [[Multi-Genre Art Direction Profiles]] (genre overrides such as tight claustrophobic horror).

## Blind Critique Protocol (Eliminating Confirmation Bias)

1. Capture 4-6 unedited Play Mode frames at the game's actual output resolution (for example, `480x270` upscaled for PSX, `1920x1080` for PBR):
   - Spawn / approach shot at eye height (`1.7 m`).
   - Grazing-angle shot checking reflections, wet puddles, or bevel highlights.
   - Close-up seam shot (ground plinth contact, corner UV seam, doorway frame).
   - Structural joinery and ground-contact close-up inspecting the scene's most complex joints, mounts, seams, or clearances (e.g., stair/railing sockets, ceiling/wall fixture anchors, door hinge/swing depth, sci-fi bulkhead seams, or prop-ring clearances - whatever exists in the scene).
   - High overview / grayscale readability check.
2. Inspect shots **without** reading the commit description or defending why a shortcut was taken.
3. For every criterion below `8.5`, cite a specific visible pixel region (for example: "lower wall plinth at corner lacks damp darkening and floats visually against pavement").
4. Pick the **top 3 lowest-effort, highest-impact fixes**, apply them, recapture exact same camera angles, and verify before/after improvement.

## Playtest, Storefront, and Roast Readiness Gates (Xkoster Empirical Field Data)

Visual craft inside Unity does not guarantee player retention or storefront clicks. Supplement technical asset scoring with empirical indie failure data synthesized from Xkoster's live streams (honest coverage note: 1 of 3 "18-in-180" marathon streams had captions, `cZh5YN0qjx8`, covering `N = 26` distinct submitted builds; uncaptioned streams are not fabricated).

### 18-Games Empirical Failure Frequencies (`cZh5YN0qjx8`, N = 26 Builds)

| Failure Category | Builds (/26) | Rate | What to Audit Before Any Public Build |
| --- | ---: | ---: | --- |
| Missing feedback, juice, audio, or animations | 18 / 26 | 69% | Impact audio, hit/pickup confirmation, muzzle spawns, death/win banners |
| Genre, theme, AI-slop, asset-pack, or copyright mismatch | 17 / 26 | 65% | Unified pack style, zero telltale AI/Claude UI, no copyrighted cars or DMCA tracks |
| Unreadable affordances, missing goal, or hidden stakes | 14 / 26 | 54% | Visible HP, currency, spins/stakes, core verbs, and active Continue buttons |
| First-60s onboarding or instant confusion/death | 14 / 26 | 54% | Clear early controls and stakes; no confusing/slow-recovery instant deaths (exempt intentional high-lethality instant-respawn twitch/arcade games like *Hotline Miami* / *Super Meat Boy* where `< 0.5 s` retry teaches timing) |
| Camera, controls, soft-locks, crashes, or tech bugs | 12 / 26 | 46% | Multi-monitor safety, cursor direction, platform-idiomatic Quit/Restart access, zero autosave dead-ends |
| UI clutter, tiny fonts, unreadable text, or forced CRT | 11 / 26 | 42% | Readable contrast/sizes, no debug-log combat spam, CRT/scanline OFF toggle whenever retro FX are used (`N/A` if absent) |
| Pacing dead air, tedium, slow respawn, or info dumps | 8 / 26 | 31% | Fast respawn, cut empty walking turns, zero heavy opening exposition dumps |

See [[Playtesting Critique and 18-Games Failure Taxonomy]] for the full per-build breakdown and retention thresholds (target demo median `>= 30 min`, `N >= 1,000` before pitching publishers).

### Publisher Roast and First-3-Seconds Checks

Use these falsifiable go/no-go checks on vertical slices, pitch builds, and Steam screenshots:
- **AI-Slop Perception Gate**: Reject any capsule, card, icon, character, or loading screen that reads as cheap AI slop (extra fingers, melting upscales, generic candle-hat tropes, default Claude loading UI, or bland LLM prose). In publisher roasts (`i4DFelpBalk`), *perceived* slop destroys trust just as hard as literal AI slop. See [[AI Pragmatism Craft and Avoiding AI Slop in Game Dev]].
- **Focal Point, Contact Shadows, and VFX Containment**: From Xkoster's live *Mr. Bill* screenshot teardown (`h1xl0lxzE4s`), verify every key screenshot has ONE unmistakable focal point, grounded character shadows, clean SSAO (no dirty halos on fence planks or nails), contained smoke/fire particles (never escaping barrel bounds), and cohesive store-asset palettes.
- **First-3-Seconds Capsule and 200 ms Trailer Check**: As high-conversion Steam storefront heuristics, players scan icon/capsule + title in ~3 seconds (`z_mz3VvpIsg`, `Qn0rv2aRiXM`), and cold-feed trailers benefit from hooking within 200 ms - 5 s rather than opening on a black screen (`jEFzuT2wx4A`). Prestige atmospheric teasers or festival reels may open slower when audience intent is already captured. See [[Steam Store Page Capsules Next Fest and Indie Marketing]].
- **Screenshot-vs-Motion Parity**: Ensure 3rd-person angles, inventories, and static menus match the polish bar shown in hero action GIFs (`i4DFelpBalk`). Clean and align HUD elements before capturing trailers.

### Anti-Toxic-Positivity Critique Discipline

- **Reject polite peer praise**: Friendly jam feedback ("so proud you finished!") hides fatal flaws until Steam reviews arrive (`2WEPJV0AIYA`, `h1xl0lxzE4s`). Seek blunt critique from non-friends and target-genre players.
- **Defeat developer noseblindness (`глаз замыливается`)**: After staring at a scene for weeks, you stop seeing bad contrast and dead air. Audit your own build at 5 AM (`nvCqoMoFdfc`) or immediately after scrolling 5-10 rival feeds/trailers (`0gM6ukYYTOI`) to view it like a tired buyer.

## Common Mistakes

- Scoring Blender Eevee/Cycles beauty renders instead of actual Unity URP Play Mode frames.
- Inflating scores to `8.5` when hard-gate issues (floating bench, magenta fallback, wrong normal Y flip) remain.
- Penalizing an isolated static prop for Audio/VFX or LODs instead of re-normalizing N/A rubric weights.
- Changing 12 things randomly per pass without comparing exact matched before/after camera angles.
- Trusting friends' polite praise instead of silent blind playtests and harsh storefront eye tests.
- Missing disconnected structural joints, detached hanging fixtures, wall-clipping furniture, or parallax tangents by reviewing only wide shots without a contact/joinery close-up.
- Accepting unintended shader/finish clashes against the project Art Bible (e.g., accidental glossy default sheen inside matte sets, blown-out surfaces, smooth high-poly shapes accidentally mixed into stepped voxel scenes, or un-fogged floating doorway cutouts).

## Checklist

- [ ] All applicable hard fail gates pass with zero exceptions.
- [ ] For hero/vertical-slice reviews: minimum 4 matched Play Mode screenshots captured, applicable rubric weights re-normalized cleanly, and weighted score `>= 8.5 / 10` (`>= 7.5` background shells).
- [ ] For solo prototypes/static props: lightweight hard-gate pass/fail check completed without busywork `QA/` archiving overhead.
- [ ] Vertical-slice/demo builds audited against 18-Games top blockers (feedback, style/AI-slop, affordances, first-60s clarity with instant-respawn exceptions noted, soft-locks, CRT OFF toggle when retro FX exist).
- [ ] Key screenshots checked for one clear focal point, clean SSAO/contact shadows, contained VFX, and 3-second capsule/trailer readability.
- [ ] Before/after frames saved under `QA/` for milestone regression tracking.

## Verified Primary References

- Xkoster (2025-2026), *18 Игр за 180 Минут №198* (`N = 26` submitted builds empirical teardown): https://youtu.be/cZh5YN0qjx8 (`[00:25:34]`-`[05:20:05]`)
- Xkoster, Pasha, Yaroslav (2026), *Прожариваем 10 игр за 120 минут №200* (AI-slop perception & motion parity): https://youtu.be/i4DFelpBalk (`[00:35:04]`, `[02:45:01]`, `[02:55:03]`)
- Xkoster, Dima, Danya, Pasha (2025-2026), *Прожариваем 10 игр №121* (200 ms trailer hook): https://youtu.be/jEFzuT2wx4A (`[02:10:01]`)
- Xkoster (2026), *Код ревью стрим - Slay The Spire 2 №145* (Mr. Bill screenshot roast & anti-toxic-positivity): https://youtu.be/h1xl0lxzE4s (`[00:15:02]`, `[01:35:01]`)
- Xkoster (2024), *ПУТЬ ИНДИ* (toxic positivity critique): https://youtu.be/2WEPJV0AIYA (`[35:05]`)
- Xkoster & Pavel (2024), *Dead Weight* interview (3-second eye test): https://youtu.be/z_mz3VvpIsg (`[00:15:01]`)
- Xkoster & Alexander (2024), *Steam store scanning* (visual-first buyer behavior): https://youtu.be/Qn0rv2aRiXM (`[01:10:00]`)
- Xkoster (2025-2026), *Noseblindness reset* (`5 AM` & feed scroll checks): https://youtu.be/nvCqoMoFdfc (`[02:15:00]`) and https://youtu.be/0gM6ukYYTOI (`[00:45:00]`)

**Related production guides** · [[Visual Storytelling and Composition QA]] · [[UI Game Feel and Interaction Feedback]]
