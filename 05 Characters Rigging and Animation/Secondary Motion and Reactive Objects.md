---
title: Secondary Motion and Reactive Objects
tags: [secondary-motion, inertia, follow-through, reactive-props, инерция, жидкость, предметы, анимация взаимодействия, анимация рук, first-person interaction animation]
status: local-guidance
---

<!-- tldr:start -->
- Identify impulse source, pivot anchor, and lagging element; convey mass through response timing, damping, and crisp contact.
- Test rest state, sudden direction reversal, interrupted actions, teleport/reload, and object-pool reuse so secondary motion settles cleanly without runaway energy or duplicate events.
<!-- tldr:end -->

# Secondary Motion and Reactive Objects

## Motion Breakdown

Start with actions the player triggers often or views up close. Split each action into primary gesture, contact event, secondary follow-through, and settle. Define the axis, clamp limits, and resting pose for each part. Author geometry, rigs, and pivots cleanly in your DCC tool (Blender / Sculta as appropriate).

| Object | Impulse Cause | Visible Response | Invariant to Protect |
| --- | --- | --- | --- |
| Bottle | Hand acceleration and stop | Liquid surface lags and levels out | Container mask and fill level |
| Door | Push and release | Handle returns before leaf; closer damps shut | Latch alignment and clear passage |
| Hanging cable | Elevator or lift stop | Brief residual sway along free span | End anchors and zero clipping |
| Character | Landing impact | Knees compress, then clothing/hair follows | Ground contact timing and input responsiveness |

## Technique Selection and Budget

Use authored clips for repeatable gestures, damped spring/acceleration response for variable impulses, and full physics only when the outcome changes gameplay decisions. Stylized games allow expressive squash-and-stretch; rigid metal convinces more through hinged sub-parts. (In the bottle example below, XKoster offers a design hypothesis rather than reverse-engineered game source.)

## Settle and Reset Review

Capture from both the side and gameplay camera. Halt abruptly after a sharp turn: secondary parts must return to rest without gaining energy or firing false contact triggers. On teleport, scene reload, or pool dequeue, zero accumulated velocity/offset. Compare behavior across varying frame rates. See [[Character Presence and Microanimations]].

**XKoster Examples** · [Бутылка в Backpack Battles](https://www.youtube.com/shorts/oo-d6urEm9Q) · [Приземление](https://www.youtube.com/shorts/H0rxxkB038k)

The workflow and checks above are adapted for UnityArtVault. Links point to author observations rather than Unity specifications.

## Worked Stylized 1P Example: First-Person Interaction Animation

Frame breakdown from [*Scawy Game* cat feeding, 06:59](https://www.youtube.com/watch?v=2zg36zPj1Fk&t=419s): as the player switches gaze between cats, the highlight jumps cleanly to the active recipient. The food box stays recognizable on the right, the cat opens its mouth, kibble arcs visibly from box to mouth, the head settles back, and heart icons appear afterward. Major motion happens right where the player is already looking, so even minimal 1P framing communicates who received the item.

### Structuring Reliable Transfer Contact in Unity

One implementation pattern for transferring an item/portion to an actor (internal techniques of the original game are unknown):

| Phase | State Logic | Readable Motion |
| --- | --- | --- |
| Aim | Pick valid recipient; check range and line of sight | Held item sits off-center; highlight and prompt belong to one target; aiming alone does not commit |
| Anticipation | Lock recipient and reserve portion | Wrist starts rotating on input; recipient looks toward the item and prepares |
| Contact | Verify target at transfer point and commit result once | Leading edge meets support/stream reaches target; pose, item state, and local audio trigger together |
| Recovery | Release input once next gesture is safe | Hand pulls back; contents settle; recipient retains a visible result cue after the player turns away |

Author repeatable wrist/hand arcs as short Blender clips; on variable reach distances, blend IK gently toward the grip point during approach and release after drop-off. Reject out-of-range targets before launch so arms never over-stretch. Preserve world-space transform during hand-to-world reparenting. Verify contact both from the side and eye-level camera, especially near screen edges.

Separate three motion drivers: keyframed clip for the main gesture, direct input-driven travel for player-pulled levers (rigid handle visuals must match logical state), and damped lag only for loose straps/tassels. For soft plush items (as in [*Scawy Game* cellar clip, 1:02:37](https://www.youtube.com/watch?v=2zg36zPj1Fk&t=3757s)), deform the toy beneath the fingers and restore its silhouette on release without squishing the hand or forearm.

**Abort and edge-case checks**: step back before contact (portion stays with player, reservation freed); step back after contact (portion belongs to recipient); whip aim rapidly between targets (only the locked target receives reward); double-tap, skip animation, or reload (never duplicate awards - drive completion from task state, never the final clip frame).

See [[Character Presence and Microanimations]], [[Animation Clip Compression Retargeting and State Machines]], and [[Interaction Depth and Systemic Object Design]].
