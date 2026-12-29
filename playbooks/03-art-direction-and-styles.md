# Playbook 03: Art Direction, References, Palette, and Style Boundaries

Read this playbook when analyzing named games/references, writing an Art Bible, choosing lighting mood, or preventing cross-style mixing. Pair with skill `unity-art-direction`.

## 1. Reference Inspection and Separating Style from Room Decor

- When a visual reference or game is named, inspect supplied images and proactively find and open real screenshots if available. Never claim a style match from search snippets or memory alone.
- Inspect **at least two different locations/states** of a reference game and split observations into two columns before designing:
  - **Persistent Style Traits**: silhouettes, edge rounding, proportion language, texture scale, contrast rules, shading model.
  - **Room-Specific Decor (Do Not Copy Globally)**: signs, neon, arcade glow, specific props, or room lighting tied to one location (for example, casino neon and wall signs belong to a casino hall, not to `02_Party_Toon` as a genre default).
- Record sources, observed traits, uncertain details, and version differences. Derive original designs rather than copying layouts or trademarks. See [[Visual Research and Reference Gathering]].

## 2. Single Style ID vs Intentional Hybrids

- One primary `Style ID` governs the entire project by default (`01_Realistic_Parody`, `02_Party_Toon`, `03_VHS_Domestic`, `04_PSX`, `05_Cozy_LowPoly`, or `06_Block_Voxel`).
- Hybrids noted in [[Multi-Genre Art Direction Profiles]] (for example Cozy Horror, PSX Dark Fantasy) are allowed ONLY when **approved by the user upfront in the GDD/Art Bible** with:
  1. Documented purpose and adaptation rules (which column controls silhouette, texture, shader, and lighting).
  2. A dedicated folder if introducing a new direction.
  3. A same-camera AND same-light side-by-side comparison before mass production.
- Never improvise a hybrid mid-scene because a downloaded pack looks different.

## 3. Lighting Hierarchy and Anti-Yellow Default Rule

- Lock **one clear primary light** motivated by player action or the scene focal point (for example, TV screen glow in a VHS basement or a single table lamp in a cozy game room).
- Keep supporting zones quieter and shadowed; eliminate competing side-by-side bright lamps and accidental blowouts on walls or prop casings.
- Evaluate the **clean render first** (shrunk thumbnail + grayscale value check) before layering grain, VHS artifacts, CRT shaders, or bloom.
- Separate motivated scene lighting from neutral UI and material albedo. Never copy `2200K` sodium `#ff9633` by habit from the rainy-night urban example in [[Reference Gathering and Style Bible]] into unrelated interiors, cozy scenes, or UI palettes.
- Verify neutral gray samples, avoid pure `#000000`/`#ffffff` in PBR albedo (use dielectric bounds `50-243` sRGB), and document any deliberate warm palette exception in the Art Bible. See [[Color Psychology and Palette Design]].

For environment lighting use [[Blender Scene Benchmarks and Visual Decisions]]. Protect the strongest readable group during the fix. For PSX inspect the path and supports at internal resolution (B04, C04). For VHS separate the CRT casing, warm task light and window before adding noise (W03). Compare the same affected region in clean and final frames. Keep numeric shadow measurements diagnostic. See [[URP Atmospheric Lighting Post-Processing and Readability]] for ASC key-to-fill stop ratios set before global exposure, subordinate shadow-off fill lights, the 3-layer dark doorway depth recipe (keeping deep interior darkness), `30/50-243 sRGB` dielectric albedo bounds, and diagnostic-only False Color bands without cross-style histogram equalization.

## 4. Series Check and Key Guides

- Place 3 small project frames side by side with UI labels hidden: check detail scale, contour character, material finish, contrast, and light consistency. Fix shared parameters before scaling production.
- Core guides: [[Visual Identity and Aesthetic Boards]], [[Reference Gathering and Style Bible]], [[Blender Scene Assembly Style Harmonization and Spatial QA]], [[Visual Storytelling and Composition QA]], [[Multi-Genre Art Direction Profiles]].
