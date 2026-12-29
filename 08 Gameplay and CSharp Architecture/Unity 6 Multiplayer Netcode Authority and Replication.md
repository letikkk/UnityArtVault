---
title: Unity 6 Multiplayer Netcode Authority and Replication
tags: [multiplayer, netcode, ngo, ghosts, prediction, authority, relay, lobby, mppm, unity6]
status: verified
---

<!-- tldr:start -->
- Separate the session layer (Unity Multiplayer Services: create, join, matchmake, Relay/direct networking) from realtime netcode (`com.unity.netcode.gameobjects` NGO vs `com.unity.netcode` ghosts with prediction and rollback).
- Enforce one writer per replicated value, authority-assigned player identity/slots/spawns, and compact cause-based state replication (never replicate VFX, audio, or UI directly; derive them locally).
- Choose listen server only for trusted short sessions (for example up to 4 friends); require dedicated server authority for ranked or cheat-sensitive play, and verify replication across two real processes using Multiplayer Play Mode (MPPM) plus simulated latency.
<!-- tldr:end -->

# Unity 6 Multiplayer Netcode Authority and Replication

Online multiplayer breaks when teams pick a netcode stack before clarifying responsiveness, cheat risk, and host-loss requirements, or when they test only one local Editor process. Record the stack and authority choice up front in the project decision record.

## 1. Choosing the Netcode Stack

Check `Packages/manifest.json` direct dependencies (not `packages-lock.json`, because NGO 3.x pulls in `com.unity.netcode` transitively).

| Requirement | Recommended Stack | Why |
| --- | --- | --- |
| Existing multiplayer stack in repo | Keep existing stack | Avoid gratuitous rewrites |
| Instant local response on lag, rollback, or server-side hit rewind | `com.unity.netcode` (Unity Netcode / ghosts) | Supports prediction, rollback-and-replay, and lag compensation |
| Trusted co-op or casual game without rollback/prediction needs | `com.unity.netcode.gameobjects` (NGO) | Simpler `NetworkObject` / `NetworkBehaviour` / `NetworkVariable` model |
| Turn-based or async progression only | Backend services, no realtime netcode | Realtime tick sync adds needless complexity |

Authoring rules by stack:
- **NGO**: registered `NetworkObject` prefabs, `NetworkVariable` for persistent/late-join state, RPCs for one-shot requests. NGO has no built-in rollback-and-replay loop.
- **Unity Netcode**: GameObject projects can author via the `GhostObject` layer (`GhostObject`, `GhostBehaviour`, `GhostField<T>`); ECS-native or high-scale games use direct ECS ghosts (`GhostAuthoringComponent`, `[GhostField]`).
- **GhostObject file rule**: declare every `GhostBehaviour` in its own file named after the class (a second class in a shared file saves onto the prefab as a missing script without warning). Never name a namespace segment `Netcode`, as it shadows the `Netcode` facade.

## 2. Authority and Topology Matrix

| Scenario | Topology and Authority | Tradeoff |
| --- | --- | --- |
| Trusted co-op session (for example 2-4 players) | Client-hosted listen server (`WithRelayNetwork`) | Zero dedicated-server hosting cost; session ends if host leaves |
| Casual/social game surviving host loss, no prediction | NGO distributed authority | No single host failure point; not cheat-safe |
| Ranked or cheat-sensitive competitive game | Dedicated server (`UNITY_SERVER`) | Cheating mitigated via server authority; requires hosting/backfill |
| Single-host ghost game on GameObjects | Single-world host mode | Lowest host CPU cost; binary worlds are for direct ECS ghosts only |

Note on Steam co-op: Unity Multiplayer Services (`com.unity.services.multiplayer`) requires a linked Unity Cloud project for Sessions and Relay. If a Steam game instead uses Steam Networking Sockets / Steam Lobby transport via Steamworks, keep that transport choice explicit and avoid mixing two session owners.

## 3. Session Layer and Single Startup Owner

Prefer Unity Multiplayer Services sessions (`CreateSessionAsync`, `JoinSessionByCodeAsync`, `QuerySessionsAsync`, `MatchmakeSessionAsync` with `QuickJoinOptions` or `MatchmakerOptions`) over hand-wiring raw `Lobbies`, `Matchmaker`, or `Relay` directly. Raw Unity Transport is not a gameplay layer.

Assign exactly ONE owner for netcode startup so two worlds do not collide:
- **NGO**: let the default session network handler (`WithRelayNetwork`/`WithDirectNetwork`) start NGO; do NOT also call `NetworkManager.StartHost`/`StartClient` or leave Unity Netcode's automatic bootstrap enabled (port `7979` conflict).
- **Direct ECS ghosts**: let the default handler own startup; keep `ClientServerBootstrap.AutoConnectPort` at `0`.
- **GhostObject**: start manually with `Netcode.StartAsHost` (single world) rather than letting the default handler spin up separate client and server worlds, and do not also install NGO.

## 4. Replication Invariants

For every gameplay property, document: writer, client input/request, replicated state, prediction vs interpolation, local presentation, relevance/send rate, and late-join/reconnect behavior.
1. **One writer per value**: clients send inputs or requests; the authority validates and writes authoritative state.
2. **Authority assigns identity**: slots, teams, and spawn points come from the authority on join, not local device order.
3. **State vs one-shot remotes**: persistent and late-join facts live in state (`NetworkVariable` or `[GhostField]`/`GhostField<T>`); transient cues use RPCs/remotes.
4. **Replicate causes, not presentation**: trigger animation, VFX, audio, and UI locally from state changes.
5. **Determinism caveat**: cross-CPU floating-point drift and non-seeded RNG break naive lockstep; validate authoritative outcomes rather than trusting client-side physics results.

## 5. Verification Budgets and MPPM Testing

Propose four concrete budgets before coding: max players, relevant networked objects per client, tick/send rate, and per-client bandwidth ceiling.

Verify with two real processes using Multiplayer Play Mode (MPPM):
1. Main Editor hosts and a virtual player clone joins (proves serialization and replication across process boundaries, not just single-process state).
2. Run the stack's `audit` before `start_scenario` so clone instances do not inherit stray Editor writes.
3. Drive real gameplay inputs on both host and clone, advance simulation, and read back authoritative state on both instances.
4. Repeat with latency injected (`netcode.simulator set` or `netcode.gameobjects.simulator set`) to expose jitter, rubber-banding, and hit-registration defects before building standalone players.

## Checklist

- [ ] Stack and topology justified against responsiveness, cheat risk, and host-loss requirements.
- [ ] Single netcode startup owner enforced; no duplicate bootstrap or port `7979` collision.
- [ ] Every replicated value has one writer, compact state, and defined late-join/reconnect behavior.
- [ ] Four budgets set (players, relevant objects, tick/send rate, per-client bandwidth).
- [ ] Host + MPPM virtual player verified both cleanly and with simulated lag.

## Verified Primary References

- Official Unity `using-unity` reference `build-multiplayer-game` (Unity Multiplayer Services sessions, NGO vs `com.unity.netcode` ghosts, invariants, MPPM verification)
- UnityArtVault note [[Production Save Systems Versioned Schemas Atomic Writes and Cloud Sync]] (cloud conflict and schema versioning discipline)
- UnityArtVault note [[Unity 6 CSharp Architecture Assembly Definitions ScriptableObjects DI and Awaitable]] (idempotency and cross-CPU float drift notes)
