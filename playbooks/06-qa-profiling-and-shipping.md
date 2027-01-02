# Playbook 06: QA, Profiling, Steamworks SDK, and Indie Shipping

Read this playbook when auditing scenes/builds, running blind Play Mode reviews, profiling performance/memory/CI, integrating Steamworks, or evaluating Pillar 12 scope/marketing/publisher tradeoffs. Pair with `unity-asset-qa`, `unity-profiling-qa`, `unity-indie-production`, and agent `asset-critic`.

## 1. Evidence and Placeholder Discipline

- Track visible placeholders to replacement. Prototypes may stop at the agreed prototype stage, but label them clearly.
- Compilation alone proves nothing: verify behavior with real player input and runs; verify visuals, UI states, and motion with matched Play Mode captures (or short sequences for animation/timing). Never score Blender beauty renders as proof of Unity Play Mode quality.
- Mark missing run/capture evidence explicitly as `unverified` rather than assuming pass.
- For work crossing multiple systems, read the "Five-minute contract rehearsal" in [[AI Agent Execution Discipline and Creative Quality Standards]]. Run a composed fixture through normal play and interruption/re-entry; use a static walkthrough only when execution is unavailable. Correct the actual artifact, then retest.

## 2. Blind Critique and Reference Comparison

- Run the blind pass first (`asset-critic` / [[Asset Quality Rubric and Blind Critique]]):
  - Check **universal hard fail gates** (missing shader, inverted normals, floating props > 2 cm / disconnected architectural joinery / blocked doorways, broken scale, console errors, uncredited/unlicensed audio). Treat `AudioClip.Create` procedural synthesis as a hard fail **only when banned by explicit project policy** or when raw unstyled beeps masquerade as realistic foley (intentional synth/chiptune/DSP games are exempt).
  - Check **contextual launch/slice quality gates** (anti-AI-slop tells, focal hierarchy/SSAO/VFX hygiene, first-minute UX comprehension and zero soft-locks). Apply these conditionally: require `CRT OFF` / scanline / flash / shake comfort toggles **only when those effects exist**; allow fast intentional deaths in instant-respawn high-lethality games (*Hotline Miami*, *Super Meat Boy*, *Celeste*); apply 3-second capsule and 200 ms trailer hook guidance strictly to cold-traffic commercial Steam assets (not atmospheric IP teasers or internal prototypes).
  - Score the **10-point weighted rubric** (`>= 8.5/10` target for heroes/vertical slices; re-normalize N/A weights for isolated props).
- After the blind pass, compare reference, baseline, and fixed captures in matching camera/light/resolution conditions ([[Visual Fidelity and Reference Comparison]]). Fix the top 3 lowest-effort, highest-impact issues and recapture.
- For 3D environments, after locking independent observations, optionally consult a matching case in [[Blender Scene Benchmarks and Visual Decisions]]. Verify occluded geometry from a second angle before diagnosing missing attachments, and verify z-fighting across motion or multiple frames. Protect one existing strength through the fix.
- Scale delivery review depth proportionally to task size: use the concise English verification summary (`verified`, `defect`, `unverified`, `not applicable`) for focused fixes, and run the full **nine-row `Final review`** in [[AI Agent Execution Discipline and Creative Quality Standards]] for formal multi-discipline creative audits.

## 3. Profiling, Memory, CI, and Steamworks SDK

- Pillar 11 engineering gates: [[Unity 6 CPU GPU Profiling Frame Debugger and RenderDoc Triage]], [[Unity 6 Memory Management GC Elimination and Addressables Budgets]], [[Unity 6 Automated Testing Performance CI Screenshot Regression and Build QA]].
- Steamworks shipping integration: SteamPipe `.vdf` app/depot builds on a `staging` branch first, Auto-Cloud vs `ISteamRemoteStorage` with machine-local config excluded, idempotent offline-safe `ISteamUserStats` achievements, Steam Input glyphs, and Steam Deck Verified checks when targeting Deck Verified (`1280x800`, default playable FPS, `>= 12 px` readable UI, virtual keyboard, clean Proton launch). See [[Steamworks SDK Integration Builds Depots and Cloud Saves]].

## 4. Pillar 12 Indie Production, Marketing, and Attribution Rules

- Treat Pillar 12 scope, retention, and marketing benchmarks as calibrated **commercial indie heuristics** (never universal laws), preserving **speaker attribution**, **2024 vs 2025 vs 2026 chronology**, **ASR uncertainties** (`[ASR?]`), and exact corpus scope:
  - The 7 core research notes synthesize **151 harvested Russian transcripts** (497,395 words: 7/7 Videos, 22/25 Streams, 122/448 newest Shorts; 326 older Shorts stopped on YouTube HTTP 429/bot check without bypassing; 3 Streams lacked captions).
  - The `local-guidance` notes represent local design policy and selectively cite examples from an expanded **174-transcript pool** (19 extra Shorts, 3 Streams, 1 xk vods clip); keep local policy distinct from attributed practitioner claims.
- Version parity: both `plugin.json` and `.codex-plugin/plugin.json` share synchronized version `3.0.0` (verified by `test_mit_license_and_manifest_parity`).
- Key notes: [[Idea Validation Hooks and Rapid Prototyping]], [[Indie Production Discipline Warmup and Finishing Games]], [[Playtesting Critique and 18-Games Failure Taxonomy]], [[Steam Store Page Capsules Next Fest and Indie Marketing]], [[Indie Business Publishers Self-Publishing and Pricing]], [[AI Pragmatism Craft and Avoiding AI Slop in Game Dev]], [[Xkoster Game Design Vocabulary and Mental Models]].
