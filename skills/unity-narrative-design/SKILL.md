---
name: unity-narrative-design
description: "Design playable storytelling, environmental clues, character knowledge, optional secrets, meaningful choices and adaptive teaching. Use for сюжет, нарратив, загадки, секреты and consequences."
---

# Unity Narrative Design

Start with `${UNITY_ART_VAULT:-$HOME/Documents/UnityArtVault}/rules/AGENTS.md` and the project-specific constraints. Use the actual Unity and package versions. For API details consult unity-official through the router.

```bash
python3 ${UNITY_ART_VAULT:-$HOME/Documents/UnityArtVault}/_tools/vault.py --source native "<specific task in Russian or English>"
```

Read relevant sections using `--read "Title" "heading"`. Use the following guides as needed.

[[Narrative Through Gameplay]] · [[Sensory Storytelling and Immersion]] · [[Curiosity, Secrets and Discovery]] · [[Meaningful Choices and Consequences]] · [[Invisible Tutorials and Adaptive Hints]] · [[Systemic Content and Mechanics Matrices]] · [[Story Guidance, Player Pull and Non-Linear Discovery]] · [[Sustainable Content Stretching and Escalation Design]] · [[Boredom Breakers, Tonal Contrast and Social Pacing]]

## Fast test: would an unseen event change this line?

Pick the one line, prop, or map change that is meant to pay off a choice. Make two saves immediately before it. Change only what the character could have learned, not what the designer knows. Try both routes without playing any optional exposition. If the reply is identical, either label this as an expressive choice or give the difference an observable consequence before the next decision. If the reply differs without a plausible witness, repair who could have seen/heard it; more exposition will not fix causality. For a hand-authored finite branch, replay both input traces with the **Playable branch lab** in [[Meaningful Choices and Consequences]]. Let deliberately unresolved mysteries remain unresolved.

## Workflow

1. Identify what the player believes, does, notices, and can choose next. Ground storytelling in playable actions and consistent world/character knowledge; contrast playable beats with staged ones where appropriate.
2. Separate world facts, player observations, and NPC knowledge in state data. For investigation or mystery arcs, build a complete clue chain with recovery paths for required information and real payoff for optional secrets. For linear thematic arcs, comedy vignettes, or emergent sims, keep internal causality strong without forcing artificial detective boards or branching trees.
3. When a game includes branches, record visible tradeoff, immediate response, later consequence, reversibility, and persistence; label purely expressive dialogue choices honestly.
4. Test initial discovery, unusual arrival order, skipped dialogue, missed evidence, and reload from the same state. Report only observed playtests as observed, and update linked narrative/system decisions after edits.
