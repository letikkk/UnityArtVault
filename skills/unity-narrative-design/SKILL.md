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

[[Narrative Through Gameplay]] · [[Sensory Storytelling and Immersion]] · [[Curiosity, Secrets and Discovery]] · [[Meaningful Choices and Consequences]] · [[Invisible Tutorials and Adaptive Hints]] · [[Systemic Content and Mechanics Matrices]]

## Workflow

1. Identify what the player believes, does, notices and can choose next. Preserve opportunities to investigate. Contrast a playable beat with a staged one. Keep control where it supports discovery.
2. Build one complete clue chain. Separate world facts, player knowledge and NPC knowledge. Provide a recovery path for required information. Give optional secrets an actual payoff. Teach the first simple case in context.
3. For each branch record the visible tradeoff, immediate response, later consequence, reversibility and persistence. Let small choices matter. Reuse an existing system when it supports the intended experience.
4. Test initial discovery, unusual order, skipped dialogue, missed evidence and reload from the same start. Ask what prompted the player's hypothesis. Only report observed playtests as observed. Update related narrative and system decisions after edits.
