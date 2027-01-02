---
name: unity-horror-design
description: "Design psychological horror, liminal spaces, suspense, silence, soundscapes and body reactions in Unity. Use for страх, хоррор, бекрумс, нагнетание, тревога and atmosphere."
---

# Unity Horror Design

Start with `${UNITY_ART_VAULT:-$HOME/Documents/UnityArtVault}/rules/AGENTS.md` and the project-specific constraints. Use the actual Unity and package versions. For API details consult unity-official through the router.

```bash
python3 ${UNITY_ART_VAULT:-$HOME/Documents/UnityArtVault}/_tools/vault.py --source native "<specific task in Russian or English>"
```

Read relevant sections using `--read "Title" "heading"`. Use the following guides as needed.

[[Psychological Horror and Tension Design]] · [[Environmental Audio and Soundscapes]] · [[Silence and Emotional Sound Design]] · [[Sensory Storytelling and Immersion]] · [[Character Presence and Microanimations]]

## Diagnose before increasing fear

At the same doorway/state, compare listening and advancing with stopping and backing away. Write down what the threat can know after each input. A cue that plays from the same world location after retreat can build anticipation; a sting that follows the camera through a closed door might instead reveal a trigger volume. Reproduce the disputed moment with the existing ambient mix, then omit only that cue. Can a player still find the exit when sound is unavailable? Can they explain why they were caught without learning the safe route by rote? Keep ambiguity around the threat if intended; remove ambiguity around the controls. This is a contrast test, not a mandate for hunting AI or jump scares.

## Workflow

1. Match horror structure to the sub-genre: for liminal/anomaly horror, define the ordinary rule of the space, the breach, and a safe way to investigate; for survival, stealth/chase, cosmic, or gothic horror, plan resource pressure, vulnerability, sightlines, anticipation, escalation, and release. Separate fear of what waits behind a door from confusion about how to open it.
2. Treat silence and grounded environmental room tone as primary tension levers, using music deliberately and sparingly rather than drowning dread in nonstop generic loops. Map each sound to a location, state, transition, and muted-play fallback. Respect project audio licensing rules; fetch or integrate cleared, license-verified sparse drones, ambient beds, diegetic music sources, or themes when they match the horror direction or user request.
3. Test the scene with music muted to verify spatial audio, pacing, and environmental cues carry dread on their own. Verify approach, retreat, waiting, re-entry, and respectful retry pacing after failure. Keep danger cues accessible with captions, disabled shake, and reduced flashes.
4. Capture the route, the source of each cue, what was heard, and what the player could actually do. Flag missing audio evidence explicitly and refine cues before escalating intensity.
