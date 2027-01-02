---
title: Player Onboarding FTUE Diegetic Feedback and HUD Clarity
tags: [ux, onboarding, ftue, tutorials, diegetic-ui, hud, cognitive-load, 18-games, xkoster, unity6]
status: verified
---

<!-- tldr:start -->
- Scope `<= 6 word` inline prompts, `<= 3-4 HUD clusters`, and `3-Click Settings` as **action and narrative UX targets**; dense systemic genres (4X, strategy, CRPG, deckbuilders) legitimately use richer HUDs, tooltips, and multi-sentence rules boxes.
- Follow Celia Hodent's working-memory cap (~3-4 chunks) and the 4-beat onboarding loop (Safe Intro -> Guided Practice -> Combined Twist -> Mastery Test), choosing deliberately among Diegetic (`диегетический`), Spatial, Meta, and Non-Diegetic UI layers.
- Xkoster's 18-Games teardown (`cZh5YN0qjx8`, `N = 26` builds) found **54% failed first-60s onboarding or affordances** and **42% suffered UI clutter/tiny fonts/forced CRT** - avoid confusing or slow-recovery instant deaths in `3-5 s` before controls are readable (exempting high-lethality instant-respawn twitch/arcade games where `< 0.5 s` retry teaches timing), and never bury core verbs in vanishing text.
- Enforce the **Golden Rule of In-Game Text**: meaningless filler or generic LLM chatter trains players to skip ALL text - every single line must carry character, lore, mechanics, or genuine humor.
<!-- tldr:end -->

Related local workflow: [[Diegetic Computers, Operating Systems and Interactive Devices]].

# Player Onboarding FTUE Diegetic Feedback and HUD Clarity

Many players decide whether to continue or refund a game within the first 10 minutes. Losing `80%-90%` of players early turns word-of-mouth from a bucket into a sieve (`nvCqoMoFdfc`, `[01:50:04]`). All Unity UI pointers align with **Unity 6.7 LTS (`6000.7`)** (`PanelRenderer` and built-in World-Space UI) and **Unity 6.3 LTS (`6000.3`)** (see [[Unity 6 UI Toolkit Runtime Architecture Panel Renderer and Data Binding]] and `диегетический` / `телеграфирование` in [[Xkoster Game Design Vocabulary and Mental Models]]).

## 1. Cognitive Load and Action/Narrative FTUE Targets

Cognitive psychologist Celia Hodent notes working memory holds roughly **3 to 4 new chunks** under active motor load. Use the budgets below as **targets for action, platformer, horror, and narrative games** (for **4X, grand strategy, CRPG, city-builder, or deckbuilder** games, structured tooltips, keyword hovers, and dense informational dashboards are legitimate strengths when readable and scannable):

- **Time-to-first-meaningful-input**: Aim for **`<= 30 - 60 s`** from clicking New Game (after brief optional presets on commercial builds).
- **One verb per beat**: Teach Move, Interact, Jump, and Primary Combat separately; never explain a crafting/upgrade tree before players feel the shortage it solves.
- **Inline prompt length (action/narrative target)**: `1 action icon + <= 6 words` (e.g., `[RT] Heavy Strike - breaks shields`). Use structured non-blocking expandable popups for deeper rules instead of forced walls of text.
- **Dynamic device prompts**: Swap glyphs automatically for Keyboard/Mouse vs Xbox vs PlayStation vs Switch via Unity Input System bindings (see [[Unity 6 Input System Action Maps Rebinding Prompts and Buffering]]).

## 2. Four-Beat Playable Onboarding Pattern

Design early spaces to teach mechanics through play (see [[Level Design Metrics ProBuilder Greyboxing and Spatial Flow]]):
1. **Beat 1 - Safe Introduction (Zero Fail-State)**: Present the obstacle or enemy in isolation where mistakes cost zero progress (low gap over soft floor, slow single enemy).
2. **Beat 2 - Guided Practice**: Require executing the verb twice; show an inline glyph **only** after `3-5 s` of hesitation, and dismiss it once executed (never hide tutorials permanently with no replay access).
3. **Beat 3 - Combined Twist**: Pair the new verb with one learned verb under moderate stakes.
4. **Beat 4 - Mastery Verification**: Test inside a real encounter with zero tutorial overlays.

## 3. Diegetic vs Spatial vs Meta vs Screen-Space HUD Matrix

| UI Layer | Exists In-World? | Exists In Fiction? | Best Used For | Unity 6 Implementation & Pitfall |
| --- | --- | --- | --- | --- |
| Diegetic | Yes | Yes | Ammo on weapon, lantern oil glow, stamina posture, elevator floor | Mesh shader / `PanelRenderer` (6.7) or World-Space UI Toolkit; **Pitfall**: illegible at oblique angles/low res -> offer HUD fallback |
| Spatial (World-Space) | Yes | No | Enemy stagger/HP bars, `[E] Open` prompts, waypoints | World-Space UI Toolkit (`PanelInputConfiguration`) or pooled Canvas; **Pitfall**: icon overlap soup -> cap nearest 3-5 |
| Meta | No | Yes | Low-HP edge pulse, frost rim, directional hit arcs | Subtle URP shader / UI overlay; **Pitfall**: heavy red vignettes blind center -> keep center 70% clear |
| Non-Diegetic HUD | No | No | Exact HP/ammo, cooldowns, subtitles, minimap, Pause/Settings | `PanelRenderer` (6.7) / `UIDocument` (6.3) inside safe area; **Pitfall**: corner scatter forces eye travel |

- **Unity 6.7 LTS**: Mount runtime/diegetic UI with `PanelRenderer` + `RegisterUIReloadCallback` and built-in Localization for multi-language prompt sizing.
- **Unity 6.3 LTS**: Mount with `UIDocument` and World-Space UI Toolkit; align framework choice with [[UI Toolkit vs uGUI Decision Matrix and Gamepad Focus Navigation]].

## 4. HUD Clarity, Signifiers, and Menu Ergonomics

- **Action/narrative HUD cluster target**: Keep **`<= 3-4` persistent clusters** during active combat (group HP+Stamina together, Ammo together; auto-hide idle full meters with an "Always Show HUD" option). Exempt strategy/4X/CRPG/deckbuilder panels where simultaneous resource clarity IS gameplay - focus there on clean hierarchy, icons, and scannable spacing instead.
- **Signifiers match affordances**: Interactive objects advertise themselves clearly (rim highlight, sheen, `[E]` prompt within `<= 2.5 m`). Disabled actions visibly explain **why** they are locked (cooldown sweep, greyed badge, dull click sound).
- **3-Click Settings target**: Reach Audio, Controls/Rebinding, Display/Graphics, and Accessibility in `<= 3` clicks from Title and Pause menus.
- **Event-driven UI & logarithmic volume**: Update via Runtime Data Binding / C# events (zero per-frame `Update()` polling). Map volume slider `v in [0.0001, 1.0]` to dB via `Mathf.Log10(v) * 20f`.

## 5. Empirical Indie Onboarding and HUD Failure Modes (Xkoster 18-Games Field Data)

Grounded in Xkoster's live *18-in-180* marathon (`cZh5YN0qjx8`, `N = 26` submitted builds; 1 of 3 marathon streams had captions; see [[Playtesting Critique and 18-Games Failure Taxonomy]]):

- **First 60 seconds and zero instant death (`54%`, `14/26` builds)**:
  - Avoid confusing, unfair, or slow-recovery deaths in `3-5 s` before players can read controls (`#1 Save Black Cat` bounced in 6 seconds!). **Genre exception**: intentional high-lethality instant-respawn twitch/arcade/precision games (*Hotline Miami*, *Super Meat Boy*, *Super Hexagon*, *Geometry Dash*) are exempt when sub-second (`< 0.5 s`) frictionless restart makes failure teach cause-and-effect directly.
  - Never bury the core verb behind boring 5-minute exposition dumps (`#26`) or slow unrelated platforming intros before an FPS (`#21`).
  - Never flash **vanishing tutorial popups** without time-freeze or replayable tutorial access (`#6 Backwat` cut 48 steps to 3 disappearing prompts that required wiping the save to reread).
- **Bucket vs sieve churn (`nvCqoMoFdfc`, `[01:50:04]`)**: Losing `80%-90%` of players in the first 10 minutes destroys word-of-mouth regardless of how clever minute 40 is.
- **Non-blocking Zelda popups & minimal diegetic tutorials**: Prefer skippable, recallable **non-blocking mechanic popups** (`pJ6xh_dYfEU`) or 1-2 ultra-short in-world prompts (*KLETKA*, built on Unreal Engine, `YhdpZ66Ijo4`, `[01:00:00]`).
- **Readable fonts, affordances, and visible stakes (`54%` affordance / `42%` UI clutter failures)**:
  - Never hide core verbs (like a merge mechanic in `#5`) inside tiny corner hints.
  - Never place UI text on busy graph paper (`#2`) or ant-scale grids (`#12`).
  - Always make HP, currency, spins/stakes, active-looking Continue buttons (`#13`), and shooter crosshairs (`#15`) unmistakably visible.
  - Remove raw debug-log combat spam (`#8`).
- **Golden Rule of In-Game Text (`cZh5YN0qjx8`, `[02:10:00]`)**: Meaningless filler or generic AI/LLM chatter trains players to stop reading ALL text in your game. Every single line must carry character, plot, mechanics, or genuine humor.
- **The extreme-depth exception (`w2q_gHAG4o8`, `[02:00:01]`)**: Clunky or brutal UX is forgiven ONLY when emergent systemic depth scales exponentially (*Dwarf Fortress*, *Space Station 13*, *Fear & Hunger*) - for 99% of indies, bad UX just causes refunds.

## Common Mistakes

- **3-5 second instant-death openings or vanishing unreplayable prompts**: Instant rage-quit / confusion in `54%` of reviewed indie builds.
- **Front-loaded tutorial walls or generic LLM dialogue filler**: Triggers instant spam-skipping and kills trust in later crucial mechanical hints.
- **Tiny unreadable fonts, graph-paper backdrops, debug-log spam, or hidden stakes**: Leaves players guessing how to win or why they lost.
- **Unreadable pure-diegetic vanity gauges** or **missing shooter crosshairs**.
- **Forcing a 3-cluster action HUD onto a 4X/strategy/CRPG** (hide critical decision data and players stall) instead of organizing dense data clearly.

## Checklist

- [ ] Action/narrative New Game reaches meaningful player input in `<= 30-60 s` without confusing 3-5 s instant-death traps (or uses `< 0.5 s` instant respawn when lethality is the core teaching loop).
- [ ] Core verbs teach via Safe Intro -> Guided Practice -> Twist -> Mastery, using skippable/recallable non-blocking popups (never disappearing-once text).
- [ ] Prompt/cluster density matches genre (`<= 6 words` & `<= 3-4 clusters` for action/narrative; cleanly organized scannable panels/tooltips for 4X/strategy/CRPG/deckbuilders).
- [ ] Every stake is unmistakable: HP, currency, spins/win condition, active Continue buttons, and shooter crosshairs visible; zero debug-log spam or graph-paper text backdrops.
- [ ] Every line of in-game text passes the Golden Rule (carries character, lore, mechanics, or humor; zero LLM filler).
- [ ] Settings (`Audio`, `Controls`, `Display`, `Accessibility`) reachable within `<= 3` clicks with logarithmic dB sliders; cross-checked against [[Game Accessibility WCAG XAG and Unity Accessibility Module]].
- [ ] Silent blind playtest run on the first 10 minutes with zero verbal coaching from developers.

## Verified Primary References

- Celia Hodent, *Brains, UX, and Games*: https://celiahodent.com/
- Microsoft, *Xbox Accessibility Guidelines (XAGs) v3.2*: https://docs.xbox.com/build/game-principles/accessibility/xbox-accessibility-guidelines
- Unity 6.7 LTS Manual, *World-Space UI & PanelRenderer*: https://docs.unity.com/en-us/engine/6000.7/manual/uitoolkits/uielements/uie-support-for-runtime-ui/world-space-ui/create and https://docs.unity.com/en-us/engine/6000.7/manual/uitoolkits/uielements/uie-support-for-runtime-ui/uie-render-runtime-ui/panel-renderer-component
- Xkoster (2025-2026), *18 Игр за 180 Минут №198* (`54%` onboarding/affordance, `42%` UI clutter, Golden Rule of Text): https://youtu.be/cZh5YN0qjx8 (`[00:25:34]`-`[05:20:05]`)
- Xkoster (2026), *Bucket vs sieve churn*: https://youtu.be/nvCqoMoFdfc (`[01:50:04]`)
- Xkoster Short: non-blocking Zelda tooltip pop-ups (https://youtu.be/pJ6xh_dYfEU)
- Xkoster, Oleg & Kirill (2025), *KLETKA* interview (minimal diegetic onboarding; Unreal Engine context): https://youtu.be/YhdpZ66Ijo4 (`[01:00:00]`)
- Xkoster (2026), *Extreme-depth UX exception* (*Dwarf Fortress*, *SS13*): https://youtu.be/w2q_gHAG4o8 (`[02:00:01]`)

**Related production guides** · [[Invisible Tutorials and Adaptive Hints]]
