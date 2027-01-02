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

## Playable branch lab | Prototype, playtest, развилки, софтлок

**Question.** Does changing one's mind before commitment leave both practical options available? An original no-score microgame gives a ferryman a single rope: run it through the fog bell or hitch a seedling skiff. The affordable previews change what the player sees before the knot is tied. After casting off, one route lets them ring the arriving passengers; the other lets them guide the skiff into the empty landing. This is not a request to add a morality meter or a special ending to every interaction.

Run the included model; no package installation or Unity license is required. The commands in the skill also work from the canonical Vault checkout:

```bash
D="${UNITY_ART_VAULT:-$HOME/Documents/UnityArtVault}/skills/unity-game-design/scripts"
python3 -B "$D/choice_probe.py" --play
python3 -B "$D/choice_probe.py" --replay ask back bell back tow lash hand
python3 -B "$D/test_choice_probe.py"
```

**Use it on your game.** Start with 4-12 observable situations, not every variable in your save format. Make a separate scene ID for a state that changes what the player can do, even if it uses the same Unity scene. Each move contains a player-facing label and the next scene. Ending labels are distinct acceptable stopping results, including failure or a graceful partial result if intended. Keep the promised endings in an independent assertion; removing an ending from *both* model and design cannot be detected by the model itself.

```json
{"start":"queue","scenes":{
  "queue":{"read":"Someone holds the lift for you.","moves":{"ride":["Step into the lift.","inside"],"leave":["Take the public stairs.","stairs"]}},
  "inside":{"read":"The lift stops above the lobby.","end":"upstairs_by_lift"},
  "stairs":{"read":"You climb past the open landing.","end":"upstairs_on_foot"}
}}
```

Save the candidate in your project scratch area, then run `python3 -B "$D/choice_probe.py" path/to/model.json`. Read the shortest input chain for each ending, not just the count. If a location can never reach any declared stopping result, the report gives a shortest route *into* that region, even if every room has a working exit back into the same trap. It also reports actions from one scene with the same immediate successor. Those can be legitimate expressions; different successor IDs are not proof that the choices feel different. Exit 0 = all declared outcomes reachable and no trapped reachable scenes, 1 = structural failure, 2 = invalid model/input. Unused scenes and identical successors are review findings, not automatic failures.

**Counterfactual comparison.** Run `python3 -B "$D/choice_probe.py" --compare at_bell at_skiff`. Both previews offer `back` and `lash`; one shared input (`lash`) exposes different next verbs (`ring` versus `hand`). This finds a shortest distinguishing trace even when the difference is delayed; it can also recognize two differently named scenes with the same future actions and endings. Assign input keys by functional action, not cosmetic title. The comparison intentionally ignores wording, timing, animation, and feel; identical mechanics can support different expressive goals. A bounded comparison that hits its cap reports inconclusive, never equality.

**Ablation.** Point the initial tow action at the bell preview in a disposable copy. The program still runs, but it now identifies an alias and a missing delivery. Make a pair of rooms lead exclusively into each other and the return-path audit finds the trap even though no button is disabled. Compare this against an intentional wait loop that can still exit. For timer races or continuous physics this model is the wrong tool: use timed or physics-engine trials.

**Transfer the result to production.** Drive the shortest distinguishing pair through the real bindings from the same clean save. Check the actor, its visible feedback, and one later decision, not just a state ID. Replay after one interruption. If paper and build disagree, amend the rule or the implementation before adding branches. Have a player who has not read the intended solution try it without hints; separate their report from simulated input.

**Sources, not dependencies.** [ABA Games' game-design exploration skill](https://github.com/abagames/agentic-gamedev-skills/blob/main/.agents/skills/exploring-game-design-space/SKILL.md) prompted the decision-structure comparison; [Game Design Reality Check](https://github.com/qiuaoru-coder/game-design-agent-skills/tree/main/game-design-reality-check) motivated a cheap contradictory test; [prototype-fast](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/blob/main/skills/workflows/prototype-fast/SKILL.md) distinguishes a playable question from a polished production build. [ink's author guide](https://github.com/inkle/ink/blob/master/Documentation/WritingWithInk.md) is a useful implementation alternative for authored branching text. The ferry example and checker are original; no source is installed or executed.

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
