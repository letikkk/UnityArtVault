---
title: Encounter Pacing Enemy Roles and Arena Geometry
tags: [encounter-design, pacing, combat-director, enemy-roles, arena, level-design, difficulty, xkoster, unity6]
status: verified
---

<!-- tldr:start -->
- Scope Valve's Left 4 Dead sawtooth waves, figure-8 arenas, 2-4 s observation perches, and 1-2 melee attacker tokens explicitly as **3D action-shooter / brawler encounter patterns** (horror corridors, stealth, bosses, turn-based tactics, and bullet-heaven hordes deliberately invert them).
- Use a centralized **Combat Director** (Arkham / *Spider-Man* attack-ticket manager) so crowds never dogpile the player simultaneously (`40` enemies on `6 s` cooldowns = `6.67` raw attacks/s without gating).
- Mirror player rules onto enemies, add a dedicated Pac-Man chaser to ban corner camping, keep enemy silhouettes symmetry-matched to behavior, and weave player power above and below difficulty ramps in bullet-heaven hordes.
- Frame brutal challenge transparently ("hard leveling"): *Quasimorph*'s explicit **"Unfair" (`Нечестный`)** difficulty mode became its #1 choice without nerfing the game.
<!-- tldr:end -->

Related local workflow: [[Gameplay Pacing, Dead Time and Cinematic Transitions]].

# Encounter Pacing Enemy Roles and Arena Geometry

Even crisp combat mechanics grow monotonous when every room runs at identical stress against identical enemy blobs. Encounter design binds **enemy role composition**, **spatial arena geometry**, **attacker orchestration**, and **tension-release pacing** (`пейсинг`; see [[Xkoster Game Design Vocabulary and Mental Models]]). All Unity AI references align with **Unity 6.7 LTS (`6000.7`)** and **Unity 6.3 LTS (`6000.3`)** (see [[AI Navigation 2 and Decision Architecture NavMesh HFSM Behavior Utility AI and GOAP]]).

## 1. Sawtooth Curves and Alternative Pacing Models

In GDC 2009 *Left 4 Dead*, Michael Booth (Valve) showed that nonstop peak intensity numbs tension. For **3D action-shooters, brawlers, and co-op missions**, use a four-phase sawtooth curve:

| Pacing Phase | Typical Duration | Gameplay Characteristics | Emotional State |
| --- | --- | --- | --- |
| 1. Build Up | `20 - 60 s` | Rising audio tension, scouts/skirmishers, foreshadowing, tightening resources | Anticipation and positioning |
| 2. Sustain Peak | `15 - 45 s` | Full enemy role mix, flank pressure, threat spikes | Adrenaline, rapid execution |
| 3. Peak Fade | `10 - 20 s` | Final stragglers cleared, no new reinforcements | Relief, cleanup focus |
| 4. Relax / Recovery | `30 - 90 s` | Exploration, scavenging, quiet traversal, storytelling | Cognitive reset, reward appreciation |

- **3D action-shooter macro structure**: Arrange 15-20 minute missions as `3-4` escalating sawtooth waves rather than linear room-1-to-10 slog.
- **Bullet-heaven / survivors-like inversion (`cZh5YN0qjx8`, `[04:55:02]`-`[05:00:01]`)**: Keep enemy pressure rising smoothly while **player power weaves above and below the curve** (pressured -> XP evolution spike -> dominate -> pressured again), avoiding flat boredom or sudden unwinnable walls.
- **Momentum reversals from cinema (`yNw_4vDUj8U`)**: Alternate who holds the advantage (`player winning -> enemy winning -> player winning`) so players cannot predict when tension resolves.
- **Genre inversions**: Stealth levels center on observation + single explosive escapes; claustrophobic horror corridors sustain slow dread with rare spikes; turn-based tactics replace real-time waves with discrete puzzle tempo.

## 2. Enemy Roles, Mirrored Rules, and Readability Symmetry

Compose enemies like chess pieces that react with each other and geometry:

| Enemy Archetype | Core Spatial Job | Forces Player To... | Example Pairing Dilemma |
| --- | --- | --- | --- |
| Rusher / Flusher | Closes fast or throws area denial | Leave static cover and rotate | Pushes player into Marksman lane |
| Anchor / Tank | Slow, durable frontline / shield | Flank, break posture, or kite | Blocks choke while Flankers circle |
| Marksman / Area Control | Holds long sightlines / high ground | Break LOS via pillars; prioritize | Locks main lane while Rusher closes |
| Flanker / Skirmisher | Uses side lanes / elevation drops | Keep moving; track spatial audio | Punishes Anchor tunnel vision |
| Disruptor / Support | Buffs, summons, or restricts a verb | Dive into risk for high-value kill | Push-forward risk vs attrition |

### Practitioner Rules from Xkoster and *REPLACED*
- **Rule of 2-3 active archetypes per fight**: Introduce 1 new role safely in isolation before pairing it with 1-2 learned roles.
- **Visual/mechanical readability symmetry (`cZh5YN0qjx8`, `[01:35:01]`)**: Pair distinct enemy combat roles with distinct silhouettes/colors for instant tactical readability (two sprites sharing identical behavior confuse players just as badly as two behaviors sharing one sprite). Exception: deliberate disguise, mimic, or paranoia mechanics (*Prey*, *The Thing*, *Among Us*) intentionally subvert visual identity, substituting subtle behavioral, audio, or investigative tells.
- **Mirrored player rules (`cQIXAOPGdV4`, `[10:00]`-`[11:00]`)**: Mirror player mechanics onto enemies - in LD52, a bug inspired enemies that harvest resources, grow visually larger as priority targets, shoot back, and burst accumulated loot on death.
- **Anti-camping Pac-Man chaser & auto-aim balance (`cQIXAOPGdV4`, `[11:00]`-`[15:01]`)**: Add one dedicated player-chasing archetype (inspired by Pac-Man's ghosts) to ban standing still in a safe corner. If nearest-target auto-aim makes defending one side trivial, pair randomized target spread across the screen with a resource-charged AoE release valve.

## 3. Combat Director (Attack-Ticket Manager)

From the *REPLACED* interview citing Batman Arkham / Insomniac *Spider-Man* GDC talks (`P43KvvisBp0`, `[02:20:02]`-`[02:25:00]`):
- **Why gating is mandatory**: With `40` surrounding enemies on `6 s` individual attack cooldowns, raw uncoordinated attacks average **`40 / 6 = 6.67` attacks/second** (note: correcting the speaker's spoken "3.6/s" slip) - guaranteed unreadable dogpiling.
- **Ticket-budget pattern**: Issue explicit attack tickets from a central `CombatDirector` (for 3D action-shooters/brawlers, start with `1-2` committed melee tickets plus `1-2` ranged harassers; relax intentionally for horde/bullet-heaven games). Non-ticketed enemies circle menacingly, telegraph taunts, and keep the *Batman fantasy* readable without unfair simultaneous off-screen hits.

## 4. Arena Geometry Rules (3D Action-Shooter / Brawler Pattern)

For **3D action-shooters and brawlers**, apply these *Level Design Book* layouts during blockout (choosing ProBuilder, Blender, or Sculta by workflow fit; see [[Level Design Metrics ProBuilder Greyboxing and Spatial Flow]]). **Do NOT force these rules onto cramped horror corridors, stealth rooms, boss set-pieces, or turn-based grids**:
1. **Entry Observation Perch (Safe Preview)**: Let players scan silhouettes, patrols, and high-ground threats for `2-4 s` from a doorway or balcony before triggering aggro.
2. **Circulation Loops (No Dead-End Boxes)**: Build ring or figure-8 loops with `3.5 - 5.0 m` flanking lanes so players and `NavMesh` agents kite and flank without corner-trapping.
3. **Flankable Cover (`4 - 8 m` spacing)**: Place cover one sprint/dodge interval apart, always leaving at least one vulnerable flank angle to punish camping.
4. **Contested Risk-Reward Pickups**: Place emergency ammo/health in contested mid-arena lanes rather than behind the entry door.
5. **`NavMesh` Clearance Parity**: Validate every lane and jump link against actual AI capsule radius in `com.unity.ai.navigation@2.0`.

## 5. Configurable Difficulty and "Hard Leveling"

When HypeTrain suggested making *Quasimorph* easier to address negative EA reviews, Sergey rejected a blanket nerf and shipped explicit difficulty modes (`QcIICaYjTbg`, `[01:45:00]`): **"Unfair" (`Нечестный`)** immediately became the **#1 most popular mode**. Explicit framing ("hard leveling") aligns expectations - turning unfair-feeling frustration into chosen pride (pair with `чистые руки` optional risk bets in [[Core Loops Systems and Risk-Reward Tuning]]).

## Common Mistakes

- **Forcing L4D arena rules onto every genre**: Wide figure-8 rooms kill claustrophobic horror dread; 1-2 melee token caps cripple bullet-heaven power fantasy.
- **No Combat Director on large brawls**: 10-40 uncoordinated agents stack inside doorways and sync unavoidable off-screen hits.
- **Distinct enemy sprites with identical AI (or vice versa)**: Destroys instant tactical target prioritization.
- **Invisible rear spawns and unflankable god-spots**: Always telegraph spawns via doors/vents/audio, and pair cover with flankers or a Pac-Man chaser.
- **Blanket-nerfing tough games instead of framing difficulty**: Offer explicit difficulty modes/optional risk bets before flattening core tension.

## Checklist

- [ ] Pacing model matches genre (L4D sawtooth for 3D action-shooters/brawlers; oscillating power curve for bullet-heaven; sustained tension for horror/stealth).
- [ ] New enemy archetypes introduce cleanly in isolation, keep distinct silhouettes matching distinct behaviors, and combine `2-3` synergistic roles per encounter.
- [ ] Large brawls use a central `CombatDirector` ticket budget (1-2 melee slots baseline for 3D action) rather than uncoordinated pile-ups.
- [ ] Mirrored rules or anti-camping chasers eliminate passive corner cheeses; arena pickups reward bold positioning.
- [ ] Action-shooter/brawler arenas include `2-4 s` entry previews, figure-8/ring loops, flankable cover (`4-8 m`), and verified `NavMeshSurface` clearance.
- [ ] Difficulty/risk is communicated transparently ("hard leveling" labels) and tested at low HP/ammo, not only full designer loadout.

## Verified Primary References

- Michael Booth, Valve (GDC 2009), *Replayable Cooperative Game Design: Left 4 Dead*: https://gdcvault.com/play/1422/From-COUNTER-STRIKE-to-LEFT and https://cdn.fastly.steamstatic.com/apps/valve/2009/GDC2009_ReplayableCooperativeGameDesign_Left4Dead.pdf
- Robert Yang and contributors, *The Level Design Book* (CC BY-NC-SA 4.0): https://book.leveldesignbook.com/
- Xkoster & Alexander "Sasha" Barabanov (2026), *REPLACED* interview (Combat Director attack tickets; `40/6 = 6.67/s` corrected): https://youtu.be/P43KvvisBp0 (`[02:20:02]`-`[02:25:00]`)
- Xkoster (2023), *15 часов в день* (mirrored enemy rules, Pac-Man chaser, randomized targeting + AoE valve): https://youtu.be/cQIXAOPGdV4 (`[10:00]`-`[15:01]`)
- Xkoster (2025-2026), *18 Игр за 180 Минут №198* (visual/mechanical symmetry, oscillating bullet-heaven curve): https://youtu.be/cZh5YN0qjx8 (`[01:35:01]`, `[04:55:02]`-`[05:00:01]`)
- Xkoster & Sergey (2026), *Quasimorph* interview ("Unfair" difficulty mode & hard leveling): https://youtu.be/QcIICaYjTbg (`[01:45:00]`)
- Xkoster Short: cinema momentum reversals (https://youtu.be/yNw_4vDUj8U)
