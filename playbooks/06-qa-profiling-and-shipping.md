# Playbook 06: QA, Profiling, Steamworks SDK, and Indie Shipping

Read this playbook when auditing scenes/builds, running blind Play Mode reviews, profiling performance/memory/CI, integrating Steamworks, or making Pillar 12 scope/marketing/publisher decisions. Pair with `unity-asset-qa`, `unity-profiling-qa`, `unity-indie-production`, and agent `asset-critic`.

## 1. Evidence and Placeholder Discipline

- Track visible placeholders to replacement. Prototypes may stop at the agreed prototype stage, but label them clearly.
- Compilation alone proves nothing: verify behavior with real player input and runs; verify visuals, UI states, and motion with matched Play Mode captures (or short sequences for animation/timing). Never score Blender beauty renders as proof of Unity Play Mode quality.
- Mark missing run/capture evidence explicitly as unverified rather than assuming pass.

## 2. Blind Critique and Reference Comparison

- Run the blind pass first (`asset-critic` / [[Asset Quality Rubric and Blind Critique]]):
  - Check all **6 hard fail gates** (missing shader, inverted normals, floating props > 2 cm / disconnected architectural joinery such as balusters stopping short of handrails / blocked doorways, broken scale, console errors, uncredited audio or banned `AudioClip.Create` synthesis).
  - Check the **4 Xkoster roast gates** on vertical slices, demos, and storefront visuals (AI-slop perception, focal point/SSAO/VFX hygiene, first-60s UX/soft-locks/CRT OFF toggle, first-3-seconds capsule / 200 ms trailer hook).
  - Score the **10-point weighted rubric** (`>= 8.5/10` target for heroes/vertical slices; re-normalize N/A weights for isolated props).
- After the blind pass, compare reference, baseline, and fixed captures in matching camera/light/resolution conditions ([[Visual Fidelity and Reference Comparison]]). Fix the top 3 lowest-effort, highest-impact issues and recapture.
- For environments, after locking the independent read, consult one relevant case in [[Blender Scene Benchmarks and Visual Decisions]]. Separate visible symptom, construction evidence, proposed correction and matched retest. Check a side view before declaring a hidden bracket missing (C06) or temporal evidence before diagnosing z-fighting (B06). Protect one existing strength through the fix. Respect stricter evaluation budgets and mark missing evidence unverified.
- Before final delivery on substantive creative/implementation tasks, run the relevant checks from the **nine-question `Final review`** in [[AI Agent Execution Discipline and Creative Quality Standards]], reporting statuses honestly (`проверено`, `дефект`, `не проверено`, `не применимо`).

## 3. Profiling, Memory, CI, and Steamworks SDK

- Pillar 11 engineering gates: [[Unity 6 CPU GPU Profiling Frame Debugger and RenderDoc Triage]], [[Unity 6 Memory Management GC Elimination and Addressables Budgets]], [[Unity 6 Automated Testing Performance CI Screenshot Regression and Build QA]].
- Steamworks shipping integration: SteamPipe `.vdf` app/depot builds on a `staging` branch first, Auto-Cloud vs `ISteamRemoteStorage` with machine-local config excluded, idempotent offline-safe `ISteamUserStats` achievements, Steam Input glyphs, and Steam Deck Verified checklist (`1280x800`, default playable FPS, `>= 12 px` readable UI, virtual keyboard, clean Proton launch). See [[Steamworks SDK Integration Builds Depots and Cloud Saves]].

## 4. Pillar 12 Indie Production, Marketing, and Attribution Rules

- Preserve **speaker attribution**, **2024 vs 2025 vs 2026 chronology**, **ASR uncertainties** (`[ASR?]`), and exact corpus scope:
  - The 7 core research notes synthesize **151 harvested Russian transcripts** (497,395 words: 7/7 Videos, 22/25 Streams, 122/448 newest Shorts; 326 older Shorts stopped on YouTube HTTP 429/bot check without bypassing; 3 Streams lacked captions).
  - `local-guidance` notes added in 2.2.0 are local design policy and selectively cite examples from an expanded **174-transcript pool** (19 extra Shorts, 3 Streams, 1 xk vods clip); keep local policy distinct from attributed practitioner claims.
- Version note: the Antigravity root manifest (`plugin.json`) is version `3.0.0`, while the local Codex marketplace package uses independent `2.2.0` versioning.
- Key notes: [[Idea Validation Hooks and Rapid Prototyping]], [[Indie Production Discipline Warmup and Finishing Games]], [[Playtesting Critique and 18-Games Failure Taxonomy]], [[Steam Store Page Capsules Next Fest and Indie Marketing]], [[Indie Business Publishers Self-Publishing and Pricing]], [[AI Pragmatism Craft and Avoiding AI Slop in Game Dev]], [[Xkoster Game Design Vocabulary and Mental Models]].
