# Playbook 03: Art Direction, References, Palette, and Style Boundaries

Read this playbook when analyzing named games/references, writing an Art Bible, choosing lighting mood, or preventing accidental cross-style mixing. Pair with skill `unity-art-direction`.


For a real reference-match or look-development repair, use `skills/unity-art-direction/SKILL.md` for matched-view evidence and localized diagnosis of lighting versus occlusion before changing both. Do not treat a pleasing render alone as proof of the requested match.

## 1. Reference Inspection and Separating Style from Room Decor

- When a visual reference or game is named, inspect supplied images and proactively find and open real screenshots if available. Never claim a style match from search snippets or memory alone.
- Inspect **at least two different locations/states** of a reference game and split observations into two columns before designing:
  - **Persistent Style Traits**: silhouettes, edge rounding, proportion language, texture scale, contrast rules, shading model.
  - **Room-Specific Decor (Do Not Copy Globally)**: signs, neon, arcade glow, specific props, or room lighting tied to one location (for example, casino neon and wall signs belong to a casino hall, not every stylized party game).
- Record sources, observed traits, uncertain details, and version differences. Derive original designs rather than copying layouts or trademarks. See [[Visual Research and Reference Gathering]].

## 2. Single Cohesive Art Bible vs Intentional Hybrids

- Anchor the entire project to **one cohesive visual direction documented on a 1-page Art Bible** (realistic, stylized, toon, PSX, voxel, pixel 2.5D, sci-fi, fantasy, or any custom aesthetic - no fixed catalog ID is required).
- Deliberate style hybrids (for example Cozy Horror, PSX Dark Fantasy, Stylized Tactical) are first-class when documented cleanly in the Style Bible at pre-production or a planned pivot milestone, noting which trait controls silhouette, texture, shader, and lighting, and verified with a same-camera, same-light benchmark shot before scaling production.
- Never mix clashing asset packs mid-scene by accident because a free pack happened to look different.

## 3. Lighting Hierarchy and Accidental Color-Cast Isolation

- Establish clear **key-to-fill lighting hierarchy** guiding player gaze: a single dominant motivated practical works well for dark/moody interiors (e.g., screen glow or table lamp); daylight exteriors use directional sun + sky hemisphere (`2:1`-`4:1`); multi-zone sci-fi/arcade/stylized hubs may use distinct local pools when each camera sightline keeps clear luminance priority.
- Keep supporting zones subordinate; eliminate unintended blowouts and equal-brightness flat wash.
- Evaluate the **clean render first** (shrunk thumbnail + grayscale value check) before layering grain, VHS artifacts, CRT shaders, or bloom.
- Separate motivated scene lighting from neutral UI and material albedo. Treat unintended yellow/amber/cream cast as a calibration defect to diagnose against neutral gray control swatches - never copy `2200K` sodium `#ff9633` by habit from an urban-night example into unrelated scenes or UI. At the same time, **deliberate warm palettes** (golden hour, terracotta cozy, parchment fantasy, desert gold, amber CRT) are fully valid Art Bible choices when documented and contrast-checked.
- Avoid pure `#000000`/`#ffffff` in PBR albedo (use dielectric bounds `50-243` sRGB). See [[Color Psychology and Palette Design]].

For environment lighting, optionally consult [[Blender Scene Benchmarks and Visual Decisions]] to protect strong readable groups during fixes (PSX internal-res readability in `B04`/`C04`, VHS clean-vs-noise separation in `W03`). Keep numeric shadow measurements strictly diagnostic. See [[URP Atmospheric Lighting Post-Processing and Readability]] for ASC key-to-fill stop ratios set before global exposure, subordinate shadow-off fill lights, the 3-layer dark doorway depth recipe, `30/50-243 sRGB` dielectric albedo bounds, and diagnostic-only False Color bands without cross-style histogram equalization.

## 4. Series Check and Key Guides

- Place 3 small project frames side by side with UI labels hidden: check detail scale, contour character, material finish, contrast, and light consistency. Fix shared parameters before scaling production.
- Core guides: [[Visual Identity and Aesthetic Boards]], [[Reference Gathering and Style Bible]], [[Blender Scene Assembly Style Harmonization and Spatial QA]], [[Visual Storytelling and Composition QA]], [[Multi-Genre Art Direction Profiles]].
