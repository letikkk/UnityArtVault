---
title: AI Navigation 2 and Decision Architecture NavMesh HFSM Behavior Utility AI and GOAP
tags: [unity6, unity67, unity63, ai, navmesh, navigation, hfsm, behavior-tree, utility-ai, goap]
status: verified
---

<!-- tldr:start -->
- Unity 6 (`6000.3` and `6000.7` LTS) uses component-based `com.unity.ai.navigation@2.0` (`2.0.17`): bake per-agent-type `NavMeshSurface` components (the legacy `Navigation Static` flag is gone), replace deprecated `OffMeshLink` with `NavMeshLink`, and throttle runtime `UpdateNavMesh` rebuilds to keep main-thread spikes under budget.
- Pick the lightest AI architecture that matches behavior complexity: **MIT `Inspiaaa/UnityHFSM`** for crisp player/boss/game-flow states, **Unity 6 `com.unity.behavior@1.0`** (`1.0.17`) for designer-authored squad/enemy behavior graphs, **Utility AI** (Dave Mark response curves) for dynamic prioritization across many needs, and **Apache-2.0 `crashkonijn/GOAP`** for emergent multi-step planners.
- Decouple AI decision ticks (`5 - 10 Hz` staggered across frames) from `NavMeshAgent` steering (`60 Hz`), and verify `agent.isOnNavMesh` before every path call.
- For automated live-Editor NavMesh surface, agent, obstacle, or link setup, route directly to the official `using-unity` skill `initialize-ai-navigation`.
<!-- tldr:end -->

# AI Navigation 2 and Decision Architecture NavMesh HFSM Behavior Utility AI and GOAP

Convincing game AI fails for two predictable reasons: broken navigation setups (carving spikes, agents stuck off-mesh, legacy `OffMeshLink` components) or over-engineered decision systems that designers cannot tune. This guide pairs **AI Navigation 2.x** runtime budgets with an honest **HFSM vs Behavior Tree vs Utility AI vs GOAP** architecture rubric for **Unity 6.7 LTS (`6000.7`)** and **Unity 6.3 LTS (`6000.3`)**.

## 1. AI Navigation 2.0 (`com.unity.ai.navigation@2.0`) Production Setup

Legacy scene-wide `Navigation Static` flags are removed in Unity 6. All navigation meshes live on `NavMeshSurface` components (`Unity.AI.Navigation`):

1. **Agent Types**: Create one Agent Type per distinct body class (e.g., `Humanoid` radius `0.4 m` / height `1.8 m`, `Brute` radius `0.85 m` / height `2.6 m`, `Crawler` radius `0.3 m` / height `0.7 m`), each backed by its own `NavMeshSurface`.
2. **Collection Scope & Geometry**: Set `Collect Objects = Children` (displays as **`Current Object Hierarchy`** in the Unity 6 `NavMeshSurface` Inspector) or `Volume` and `Use Geometry = Physics Colliders` (avoids baking high-poly visual meshes!) with an explicit `Include Layers` mask excluding props, triggers, and characters.
3. **NavMeshLink (replaces deprecated `OffMeshLink`)**: Connect ledges, ladders, vault rails, and jump pads via `NavMeshLink` with custom `Area Type` costs so heavy enemies avoid leaps that agile stalkers take eagerly. Set `agent.autoTraverseOffMeshLink = false` whenever you drive custom jump/vault animations across links!
4. **Obstacles vs Carving**:
   - Moving dynamic blockers (patrol crates, vehicles): `NavMeshObstacle` with `Carve = OFF` (cheap local steering avoidance).
   - Semi-static barricades, closed doors, fallen pillars: `Carve = ON` with `Carve Only Stationary = ON`, `Move Threshold >= 0.25 m`, and `Time To Stationary >= 0.5 s` so sliding physics crates do not trigger continuous NavMesh re-carving every frame.

### Runtime NavMesh Baking and Streaming Budgets

Synchronous `surface.BuildNavMesh()` stalls the main thread (`5 - 80 ms` depending on voxel count). For procedural levels, destructible arenas, or streamed open worlds:

| Technique | Main-Thread Cost | Use Case |
| --- | --- | --- |
| Pre-baked `NavMeshData` asset per additive scene chunk | `< 0.5 ms` load | Handcrafted levels, additive streaming sectors |
| Async `surface.UpdateNavMesh(surface.navMeshData)` | Background thread build; `0.5 - 2.0 ms` swap | Destructible bridges, opened security shutters, procedural room generation |
| Local `Collect Objects = Volume` around player (`40 x 20 x 40 m`) | `1 - 3 ms` async update every `10 - 15 m` traveled | Large open worlds where full-map baking is infeasible |

Budget rules for runtime baking:
- Keep `Voxel Size` at `agentRadius / 3` (never unnecessarily tiny); doubling voxel resolution quadruples bake time and memory.
- Queue at most **1** async `UpdateNavMesh` operation at a time and debounce structural changes by `0.25 - 0.5 s`.
- Always guard agent commands (`if (agent.isActiveAndEnabled && agent.isOnNavMesh)`), and throttle `agent.SetDestination()` to `4 - 10 Hz` (or when target moved `> 0.75 m`) rather than every frame.

### Routing Live NavMesh Editor Setup

When configuring `NavMeshSurface`, `NavMeshAgent`, `NavMeshObstacle`, or `NavMeshLink` components inside an open Unity project via Unity CLI, route to the official `using-unity` skill `initialize-ai-navigation`.

## 2. AI Decision Architecture Selection Matrix

Never default every enemy to a complex planner or a 60-node behavior tree. Match architecture to actual gameplay needs (paired with combat roles in [[Encounter Pacing Enemy Roles and Arena Geometry]]):

| Architecture | Recommended Unity 6 Tool / Reference | Strengths | Weaknesses | Best Fit |
| --- | --- | --- | --- | --- |
| **Hierarchical FSM (HFSM)** | `Inspiaaa/UnityHFSM` (`MIT`, `v2.3.0`) or plain C# state classes | Zero-GC transitions, deterministic, crystal-clear debugging, nested sub-states & ghost states | State transition explosion if > 15 mutually reachable behaviors | Player controllers, boss phase machines, turret/patrol grunts, game-flow state machines |
| **Behavior Tree / Graph** | Unity 6 `com.unity.behavior@1.0` (`1.0.17`, requires `6000.0.16f1+`) | First-party visual graph + Blackboard, clean Sequence/Selector/Parallel reuse, designer-editable | Rigid priority ordering can feel robotic without Utility selectors; avoid paid Opsive lock-in unless already adopted | Squad soldiers, stealth guards, companion NPCs, multi-step combat archetypes |
| **Utility AI** | Custom C# scorer + response curves (Dave Mark GDC *Building a Better Centaur*) | Smooth continuous tradeoffs (distance, health, ammo, cover, cooldown) without hard if/else cliffs | Harder to author strict multi-step sequences; requires curve tuning and hysteresis/inertia bonus | Tactical combatants, survival sims, faction/ecosystem AI, adaptive boss move selection |
| **GOAP** | `crashkonijn/GOAP` (`Apache-2.0`, `v3.1.2`, multi-threaded) | Emergent multi-step plans from world state, goals, preconditions, and effects | Highest engineering setup; plan debugging requires clear state inspectors | Systemic immersive sims, colony/worker sims, smart flank/supply-chain enemies |

### Hybrid Architecture (Industry Sweet Spot)

Most production Unity 6 games combine two layers cleanly:
- **Strategic layer (`2 - 5 Hz`)**: Utility AI scorer (or `com.unity.behavior` top-level selector) picks the best intent (`Attack`, `TakeCover`, `Flank`, `Retreat`) with a `+15% to +25%` **momentum / hysteresis bonus** on the current intent to prevent frame-to-frame oscillation.
- **Execution layer (`60 Hz` / event-driven)**: HFSM or `com.unity.behavior` sub-graph runs the exact animation, aim, `NavMeshAgent` pathing, and attack recovery states cleanly.

## 3. Staggered AI Tick & Minimal Utility Scorer Pattern

Never run 80 enemies' perception casts and path updates on the same frame. Assign each agent a bucket `agentIndex % tickStride` (e.g., `tickStride = 6` at 60 fps = `10 Hz` decision cadence):

```csharp
using UnityEngine;
using UnityEngine.AI;

public sealed class StaggeredAiBrain : MonoBehaviour
{
    [SerializeField] private NavMeshAgent agent;
    [SerializeField] private float repathDistanceSq = 0.56f; // 0.75 m squared
    [SerializeField] private int tickStride = 6;

    private int tickOffset;
    private Vector3 lastTargetPos;

    private void Awake()
    {
        // Deterministic stagger; unsigned cast avoids Math.Abs(int.MinValue) overflow and negative offsets.
        tickOffset = (int)((uint)GetHashCode() % (uint)Mathf.Max(1, tickStride));
    }

    public void TickToward(Vector3 targetPos, int frameCount)
    {
        if (frameCount % tickStride != tickOffset) return;
        if (agent == null || !agent.isActiveAndEnabled || !agent.isOnNavMesh) return;

        if ((targetPos - lastTargetPos).sqrMagnitude >= repathDistanceSq || !agent.hasPath)
        {
            agent.SetDestination(targetPos);
            lastTargetPos = targetPos;
        }
    }
}
```

### Coupling NavMeshAgent with Animator

When using root-motion or blended locomotion with [[Animation Clip Compression Retargeting and State Machines]]:
- Set `agent.updatePosition = false;` (let Animator root motion move the character, then pull `agent.nextPosition` back within `0.25 m` if drift occurs) OR keep `agent.updatePosition = true;` and feed `agent.desiredVelocity` into your Animator 2D Blend Tree for crisp non-root-motion steering. Never let both Animator root motion and `NavMeshAgent` write `transform.position` blindly on the same frame.

See also [[Encounter Pacing Enemy Roles and Arena Geometry]], [[Animation Clip Compression Retargeting and State Machines]], and [[Unity 6 CSharp Architecture Assembly Definitions ScriptableObjects DI and Awaitable]].

## Common Mistakes

- Calling `agent.SetDestination(player.position)` every `Update()` frame for dozens of enemies: saturates NavMesh pathfinding queues and causes agent jitter.
- Leaving `NavMeshObstacle.carveOnlyStationary = false` on dynamic physics objects: continuously rebuilds NavMesh tiles and spikes frame time to `20+ ms`.
- Mixing deprecated `OffMeshLink` components or legacy scene-static baking into Unity 6 instead of `NavMeshSurface` + `NavMeshLink`.
- Calling `agent.SetDestination()` or `agent.ResetPath()` when an agent spawns slightly off-mesh without calling `NavMesh.SamplePosition()` first: spams thousands of `SetDestination can only be called on an active agent that has been placed on a NavMesh` errors.
- Using Utility AI without a hysteresis/commitment bonus (`+15-25%`) or minimum state lock (`0.5-1.5 s`): agents oscillate rapidly between "Attack" and "Take Cover" on every decision tick.
- Leaving opposing agents without a yield/sidestep rule when paths cross head-on: causes mutual deadlock (Xkoster, https://youtu.be/z9ite0Z0E-c). For custom grid pathfinding outside `NavMesh`, use an admissible A* heuristic rather than Dijkstra full-grid floods (Red Blob Games reference cited in https://youtu.be/4siNjQAzqik).
- Adopting paid third-party behavior or pathfinding assets by reflex before checking Unity 6's first-party `com.unity.ai.navigation@2.0` and `com.unity.behavior@1.0`.

## Checklist

- [ ] Navigation uses `com.unity.ai.navigation@2.0` (`NavMeshSurface` per agent class, `NavMeshLink` replacing `OffMeshLink`, `Use Geometry = Physics Colliders`).
- [ ] Runtime baking uses async `UpdateNavMesh`, debounced and limited to 1 active rebuild at a time.
- [ ] Every agent validates `NavMesh.SamplePosition()` on spawn and checks `agent.isOnNavMesh` before path queries.
- [ ] AI decision updates and repathing run staggered (`4 - 10 Hz`) rather than every frame on every agent.
- [ ] Decision architecture matches complexity (`UnityHFSM`, `com.unity.behavior`, Utility AI, or `crashkonijn/GOAP`) with hysteresis/cooldowns preventing thrashing.
- [ ] Live Editor NavMesh wiring routes through `using-unity` `initialize-ai-navigation`.

## Verified Primary References

- Unity AI Navigation 2.0 Package Manual (`2.0.17`, Unity 6): https://docs.unity3d.com/Packages/com.unity.ai.navigation@2.0/manual/index.html
- Unity AI Navigation - Create a NavMesh (`NavMeshSurface`): https://docs.unity3d.com/Packages/com.unity.ai.navigation@2.0/manual/CreateNavMesh.html
- Unity AI Navigation - NavMesh Link Component Reference: https://docs.unity3d.com/Packages/com.unity.ai.navigation@2.0/manual/NavMeshLink.html
- Unity Behavior 1.0 Package Manual (`1.0.17`, requires `6000.0.16f1+`): https://docs.unity3d.com/Packages/com.unity.behavior@1.0/manual/index.html
- UnityHFSM (MIT, `v2.3.0`): https://github.com/Inspiaaa/UnityHFSM
- CrashKonijn GOAP (Apache-2.0, `v3.1.2`): https://github.com/crashkonijn/GOAP
- Dave Mark & Mike Lewis, GDC Vault - Building a Better Centaur: AI at Massive Scale (Utility AI): https://www.gdcvault.com/play/1021848/Building-a-Better-Centaur-AI
- Xkoster - Opposing-agent deadlock & A* pathfinding heuristic (`z9ite0Z0E-c`, `4siNjQAzqik`): https://youtu.be/z9ite0Z0E-c and https://youtu.be/4siNjQAzqik
