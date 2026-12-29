---
name: unity-indie-production
description: "Plan, validate, scope, playtest, market, pitch, and ship indie Unity games using Pillar 12 (Xkoster 151-transcript synthesis): fresh reinterpretation hooks, Outer vs Inner emotions, 7 Win Conditions, Triangle of Weirdness, ПРОГРЕВ warmup, 20-30% scope and Point of No Return, 18-Games failure taxonomy, Steam store/capsule/demo/Next Fest 2024-2026 strategy, publisher vs self-publishing economics, and anti-AI-slop craft discipline. Use for indie ideation, scope/production rescue, playtest triage, Steam/itch launches, publisher pitches, or AI usage boundaries. Apply AI execution discipline to premature simplification and scope cuts."
---

# Unity Indie Production, Steam Shipping, and AI Craft

Use Pillar 12 guides in UnityArtVault when validating game ideas, scoping timelines, rescuing stalled indie projects, running playtests, planning Steam or itch.io launches, evaluating publisher deals, or setting AI craft boundaries.

## Creative decisions

Read `${UNITY_ART_VAULT:-$HOME/Documents/UnityArtVault}/rules/AGENTS.md` before substantive work. Apply its creative production rules at the requested stage.

For each substantial creative choice compare viable options for player value and constraints. Preserve requested mechanics and completion stage. Keep prototypes explicit. Never silently lower the quality bar to save tokens. During playtests record lost control, dead travel, false affordances, placeholders and style mismatches. Verify fixes with another run. Apply the nine-question final review. The local execution policy is independent of the seven transcript-based guides.

Relevant guides: [[AI Agent Execution Discipline and Creative Quality Standards]].

For ongoing game projects, use `unity-project-memory`. Resume from current project documents, verify against the working tree and after implementation update affected facts, decisions, evidence and next action in place. If no equivalent exists, start small under GameDocumentation in the target project. No documentation writes for read-only reviews or unrelated tasks.

[[Persistent Project Memory]] · [[Living Game Design Documents]] · [[Systemic Content and Mechanics Matrices]]

## Workflow

1. Query Pillar 12 in English or Russian:
   `python3 "${UNITY_ART_VAULT:-$HOME/Documents/UnityArtVault}/_tools/vault.py" --source native "<topic in English or Russian>"`
   All 11 Pillar 12 notes:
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
2. Enforce core indie-shipping discipline:
   - **Ideation and scope**: aim for `свежий` reinterpretation (proven system + real twist) over blank-page originality; pair Outer emotions (3-second hook/capsule) with Inner emotions (gameplay); check the Triangle of Weirdness (2 familiar, 1 weird); run `ПРОГРЕВ` warmup before designing cold; scope to 20-30% of perceived capacity and schedule a `точка невозврата` (watch for `"нужно подумать"` stall loops).
   - **Playtest and retention**: audit against the 18-Games failure taxonomy (69% missing feedback, 65% style/AI mismatch, 54% unreadable affordances or first-60s death, 46% soft-locks/bugs); benchmark demo median playtime `>= 30 min` (`N >= 1,000`); remember `"player is right in emotions, wrong in design conclusions"`.
   - **Steam and business**: preserve 2024 vs 2025 vs late-2026 chronology (own channels #1 post-Slop Fest; verify late-2026 Next Fest status live rather than assuming older rules); require 3-second capsule readability and a 200 ms trailer hook (never a black-screen start); NEVER sign `30%` revshare for `$0`-funding marketing-only deals; pitch publishers before burning Announce/Next Fest beats; verify `CPW < Net_per_Sale x Conv_Rate` after Steam 30% cut, taxes, and regional pricing.
   - **AI craft**: perceived AI slop equals real slop; never ship raw AI capsules, melting upscales, default LLM prose, or unedited generated UI; keep AI for human-directed code tooling, algorithm visualizers, and grammar checks, and treat Steam's AI tag disclosure as a real review-bomb risk for unknown indies.
3. Preserve source honesty in every answer:
   - Attribute estimates, opinions, and contradictions by speaker (Xkoster vs guests), year (2024 vs 2025 vs 2026), and `[ASR?]` transcript uncertainties. Do not present one studio's anecdote as universal law.
   - Original seven research guides only. Expanded 2.2.0 examples draw from 174 available transcripts. Original corpus scope: 151 harvested Russian transcripts (497,395 words: 7/7 main Videos, 22/25 curated Streams, and 122/448 newest Shorts; 326 older Shorts stopped on YouTube HTTP 429/bot check without bypassing; 3 Streams lacked captions).
