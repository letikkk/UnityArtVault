---
title: Meaningful Choices and Consequences
tags: [choices, consequences, tradeoff, выбор, последствия, развилка]
status: local-guidance
---

<!-- tldr:start -->
- Compare available options from the same save state: make costs understandable, immediate feedback clear, and delayed consequences recognizable.
- Label purely expressive roleplay choices honestly rather than disguising identical flags as mechanical dilemmas.
<!-- tldr:end -->

# Meaningful Choices and Consequences

## Choice Matrix | Choice matrix

For each non-trivial choice, record what the player knows beforehand, immediate gain, risk/cost, and reversibility. Different costs, alliances, or knowledge can still converge onto the same ending cleanly when tradeoffs feel real.

**Boundary / Exception**: Expressive dialogue or cosmetic flavor choices without systemic divergence are completely valid for character voice and tone - simply frame them honestly as expression rather than promising false branching outcomes.

Illustrative two-resource dilemma (power allocation):

| Option | Immediate Result | Delayed Consequence |
| --- | --- | --- |
| Keep cameras powered | Track patrols remotely in safety | Must take the longer stair route |
| Route power to transport | Unlocks direct transit panel immediately | Cameras go blind; encounter becomes unpredictable |
| Copy archive clip first | Brief wait to secure evidence, then reroute | Evidence persists, live feed is gone |

### Legal order, player order | Deferred decisions

Separate a prerequisite that makes an action impossible from a recommendation about which feasible action to do first. Apply real physical, resource and rule constraints when the player commits; a list's sorting rule should not silently become an eligibility rule. If the premise allows uncertainty, an incomplete result can be an honest outcome. Preserve whether a fact is unobserved, contradictory or observed rather than turning a preferred answer or an expired hint into mandatory evidence. Price deferment in the world only when time, resources or another character would actually change.

Small illustrative fixture: a puppet stage has two backdrop clips, a safe temporary support for its unfinished frame, two movable silhouettes and a performance switch. The switch requires both clips attached; silhouette layout is independent and optional. Start with both clips loose and one silhouette already arranged. Exercise both paths:

- Attach one clip, park the supported frame, rearrange the silhouettes, return and attach the second clip, then start the performance.
- Keep the original silhouette layout, attach both clips, then start. The different scene on the screen is a visible consequence, not another required task.

Attempt to start after only one clip: reject without changing the layout or consuming the incomplete attachment. Save and restore that partial state if saving is supported. Resume using ordinary controls; the player must not need a developer reset. If there is a real time budget, test ending early or with incomplete optional work using the same rules as the full sequence. A committed irreversible action can still need a genuine order constraint; the example does not require adding undo everywhere.

## Signaling Tradeoffs | Consequence signals

Trace physical conduits/lines from the control to affected equipment so players predict outcomes before flipping a switch. Echo delayed effects with recognizable callbacks (such as referencing the saved clip in later dialogue). Avoid spoiling the entire twist, and verify no single choice strictly dominates every resource and risk axis when presenting a genuine dilemma.

If a consequence is supposed to affect the next decision, make it appear there. Present the decision from the same world state and with real eligible options before commitment. A preview is an observation of the proposed action, not an early commit. On acceptance resolve against the current state; if circumstances changed, keep the old selection available with an explanation or offer a newly valid choice. On refusal or cancellation, preserve all unspent resources and prior progress. Test again after saving, after an interruption, and when one option has become unavailable. In a system whose state is intentionally uncertain, show what the character could reasonably know, including uncertainty, rather than every hidden outcome.

## Unity 6 Implementation Hooks | Implementation Hooks

- Store major decisions in versioned save schema enums/flags rather than transient scene-object states; migrate legacy saves with explicit defaults.
- Bind immediate feedback to visible world state (lights, camera feeds, journal entry) and delayed callbacks to a shared facts registry read by dialogue, NPCs, and endings.
- For irreversible choices, separate initial activation, clear point-of-no-return confirmation, and cancel cleanly.

## Failure Modes | Failure Modes

- **False fork**: multiple buttons flip the same flag with only cosmetic line swaps while promising a real dilemma.
- **Strictly dominant choice**: one option beats all others on every resource and risk axis, collapsing the decision.
- **Unconnected penalties**: consequences arrive hours later with zero recognizable tie back to the decision that caused them.

## Replay Verification | Replay

Run every branch (including inaction, cancel, and toggle-back) from one shared save. Compare reachable paths, NPC knowledge, resources, and persisted flags after reload. Confirm testers can state the tradeoff they paid. On short prototypes, demonstrate one small consequence early to prove the world remembers choices. See [[Systemic Content and Mechanics Matrices]].

**Xkoster examples** · [Meaningful choice](https://www.youtube.com/shorts/-UJ1yq-8NcA) · [Redundant options, 2:00:43](https://youtu.be/89bhqEnBrFQ?t=7243)

Methodology and checks adapted for UnityArtVault; external links point to attributed observations rather than Unity specifications.
