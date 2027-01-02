---
name: unity-indie-production
description: "Plan, validate, scope, playtest, market, pitch, and ship indie Unity games using Pillar 12 (Xkoster 151-transcript synthesis + Steamworks SDK + local craft guidance): fresh reinterpretation hooks, Outer vs Inner emotions, 7 Win Conditions, Triangle of Weirdness, warmup calibration, empirical velocity scoping and Point of No Return, 18-Games failure taxonomy, Steam store/capsule/demo/Next Fest 2024-2026 heuristics, Steamworks depots/cloud saves, publisher vs self-publishing economics, and anti-AI-slop craft discipline."
---

# Unity Indie Production, Steam Shipping, and AI Craft

Use Pillar 12 guides in UnityArtVault when validating game ideas, scoping timelines, rescuing stalled indie projects, running playtests, planning Steam or itch.io launches, integrating Steamworks, evaluating publisher deals, or setting AI craft boundaries.

## Creative decisions

Read `${UNITY_ART_VAULT:-$HOME/Documents/UnityArtVault}/rules/AGENTS.md` before substantive work. Apply its routing rules at the requested stage.

For each substantial creative choice compare viable options for player value and constraints. Preserve requested mechanics and completion stage. Keep prototypes explicit and never silently lower the quality bar to save tokens. During playtests record lost control, dead travel, false affordances, placeholders, and style mismatches; verify fixes with another run. Scale review depth to task size (full nine-row `Final review` for formal audits).

Relevant guides: [[AI Agent Execution Discipline and Creative Quality Standards]].

For ongoing game projects, use `unity-project-memory`. Resume from current project documents, verify against the working tree, and after implementation update affected facts, decisions, evidence, and next action in place. If no equivalent exists, start small under `GameDocumentation` in the target project. No documentation writes for read-only reviews or unrelated tasks.

[[Persistent Project Memory]] · [[Living Game Design Documents]] · [[Systemic Content and Mechanics Matrices]]

## Workflow

1. Query Pillar 12 in English or Russian:
   `python3 "${UNITY_ART_VAULT:-$HOME/Documents/UnityArtVault}/_tools/vault.py" --source native "<topic in English or Russian>"`
   All 12 Pillar 12 notes:
   - `Persistent Project Memory` (local guidance)
   - `Living Game Design Documents` (local guidance)
   - `Systemic Content and Mechanics Matrices` (local guidance)
   - `AI Agent Execution Discipline and Creative Quality Standards` (local policy)
   - `Idea Validation Hooks and Rapid Prototyping`
   - `Indie Production Discipline Warmup and Finishing Games`
   - `Playtesting Critique and 18-Games Failure Taxonomy`
   - `Steam Store Page Capsules Next Fest and Indie Marketing`
   - `Indie Business Publishers Self-Publishing and Pricing`
   - `AI Pragmatism Craft and Avoiding AI Slop in Game Dev`
   - `Xkoster Game Design Vocabulary and Mental Models`
   - `Steamworks SDK Integration Builds Depots and Cloud Saves`
2. Apply Pillar 12 frameworks as calibrated **commercial indie heuristics** (always stating genre, platform, team-maturity, and sample-size boundaries):
   - **Ideation and scope**: aim for `свежий` reinterpretation (proven system + real twist) over blank-page originality; pair Outer emotions (hook/capsule) with Inner emotions (gameplay); check the Triangle of Weirdness (2 familiar, 1 weird); treat saturated tags (e.g., 2D platformers, generic sci-fi) as higher differentiation thresholds rather than bans; calibrate solo/beginner debuts cautiously (`20-30%` of intuitive estimate as a starting heuristic) and experienced teams via empirical 2-month velocity plus buffer and a `точка невозврата`.
   - **Playtest and retention**: audit against the 18-Games failure taxonomy (69% missing feedback, 65% style/AI mismatch, 54% unreadable affordances or opening-minute friction, 46% soft-locks/bugs). Exempt instant-respawn high-lethality games (`< 1 s` restart, legible threat) from zero-early-death rules. Use `>= 30 min` demo median (`N >= 1,000`) for replayable commercial Steam demos; use completion rate and wishlist conversion for short authored horror/narrative/arcade demos.
   - **Steam and business**: preserve 2024 vs 2025 vs late-2026 chronology and verify live Steamworks rules before locking dates. Treat 3-second capsule readability and a 200 ms trailer hook (no black-screen start) as cold-traffic Steam storefront defaults (not rigid rules for atmospheric IP teasers or internal prototypes). Reject cashless `30%` revshare pitches that lack contracted itemized spend, distribution/porting deliverables, or verifiable ROI (always require lawyer review). Check `CPW < Net_per_Sale x Conv_Rate` after Steam 30% cut, taxes, and regional pricing.
   - **AI craft**: ban shipping unedited mean-averaged AI slop (raw AI capsules, melting upscales, generic LLM prose, unreviewed balance guesses, unsupervised QA). Allow human-steered AI for code tooling, simulation/Monte Carlo scripts, structural critique, red-teaming, and grammar checks. Weigh Steam's AI tag disclosure risk honestly against target audience expectations.
3. Preserve source honesty in every answer:
   - Attribute estimates, opinions, and contradictions by speaker (Xkoster vs guests), year (2024 vs 2025 vs 2026), and `[ASR?]` transcript uncertainties. Do not present one studio's anecdote as universal law.
   - Original 7 research guides synthesize 151 harvested Russian transcripts (497,395 words: 7/7 main Videos, 22/25 curated Streams, and 122/448 newest Shorts; 326 older Shorts stopped on YouTube HTTP 429/bot check without bypassing; 3 Streams lacked captions). Local-guidance notes selectively cite examples from the expanded 174-transcript pool.
