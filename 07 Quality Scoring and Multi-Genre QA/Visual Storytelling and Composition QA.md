---
title: Visual Storytelling and Composition QA
tags: [visual-storytelling, composition, framing, focal-point, staging, композиция, кадр, доминанта]
status: local-guidance
---

<!-- tldr:start -->
- Record the player's first and second visual reads; inspect the wide frame, approach route, active HUD/menus, and post-action state.
- Separate lighting and rhythm flaws from missing prop density; never let accidental contrast give away a hidden object.
<!-- tldr:end -->

# Visual Storytelling and Composition QA

## Blind Reading Without Context

Show a frame without captions or commentary. Ask a viewer to name the location, what happened there, and where they want to go next. Log answers before sharing references. Without an external viewer, label your own read strictly as a hypothesis. Secrets may stay subtle from the threshold, but required objectives need a discoverable cue.

## Three Scales of Composition

- **Thumbnail and silhouette**: find the strongest luminance edge; dial back accidental contrast and high-frequency noise around competing props.
- **Gameplay camera**: walk both directions; check occlusion, perspective, background separation behind interactables, leading lines, cropped edges, and whether open HUD/menus block world cues.
- **Close-up**: match wear to real touch zones, trail heights to the actor's scale, and shadow direction to visible sources. Inspect movable props beside static anchors before and after interaction.
- **3D contrast vs 2D framing**: solve spatial readability, calm rest zones (`70/30` heuristic), and clear sightlines across the walkable volume; apply 2D framing rules at fixed entries and thresholds. See [[Environment Set Dressing Cluttering and Relational Scene Layout]].

## Unity 6 Capture Setup

- Capture Play Mode frames at real output resolution (including `1280x800` for Steam Deck and target aspect ratios), hiding Editor gizmos, selection outlines, and temporary debug lights.
- Check both directions down key corridors, a grayscale frame (fast luminance-hierarchy test), and a frame with active HUD/menus to confirm UI does not hide leading lines or focal interactables.
- Lock camera position and exposure timing before before/after captures whenever adaptive exposure, post-processing, or animated fog runs.

## Common Failure Modes

- **Accidental focal steal**: the brightest pixel hits a decorative lamp, shiny rim, or logo instead of the route objective.
- **Moving-object contrast loss**: key silhouettes vanish into noisy backgrounds during camera turns, rain, or dust.
- **Marker band-aids**: adding arrows or bright outlines before fixing lighting, silhouette, or occlusion.

For environment staging references, see [[Blender Scene Benchmarks and Visual Decisions]]. Pick one comparable visual problem before blocking out, and defer reading benchmark breakdowns until after logging blind observations.

## Case Check and Recapture

Suppose players should spot the live monitor first, then notice wet footprints leading to the elevator. If a bright lamp over an empty chair steals focus first, test dimming its specular glare and adjusting placement before adding arrows. Re-check with menus and HUD open to confirm active panels, fills, and accents do not obscure focal sightlines or compete with world cues.

Log camera transform, intent, observed read, change made, and recapture frame. Pair with [[Visual Fidelity and Reference Comparison]] and [[Visual Identity and Aesthetic Boards]].

**XKoster Examples** · [Разбор композиции сцены, 1:39:46](https://youtu.be/h1xl0lxzE4s?t=5986) · [Контраст подвижных объектов](https://www.youtube.com/shorts/WxUA6SRWyQ4) · [Подход к месту](https://www.youtube.com/shorts/5hzVJAaysxE)

The workflow and checks above are adapted for UnityArtVault. Links point to author observations rather than Unity specifications.
