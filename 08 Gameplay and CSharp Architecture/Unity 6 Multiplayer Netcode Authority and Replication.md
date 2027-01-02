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
- **NGO**: let the default session network handler (`WithRelayNetwork`/`WithDirectNetwork`) start NGO; do NOT also call `NetworkManager.StartHost`/`StartClient`. NGO 2.x `UnityTransport` defaults to direct UDP port `7777`; read the actual connection data before diagnosing a bind collision.
- **Direct ECS ghosts**: let the default handler own startup; in Netcode for Entities 1.8, `ClientServerBootstrap.AutoConnectPort` starts at `0` (automatic connect/listen disabled). The connection manual sets `7979` in a custom bootstrap example. Check the installed package and the project bootstrap.
- **GhostObject**: start manually with `Netcode.StartAsHost` (single world) rather than letting the default handler spin up separate client and server worlds, and do not also install NGO.

NGO 2.x client-server listen hosting ends when the host exits. Relay forwards traffic and by itself cannot transfer the authoritative simulation. Choose a dedicated server for host-independent simulation, Distributed Authority for a game designed around transferable object ownership and `IsSessionOwner`, or implement explicit recovery: commit a versioned checkpoint and roster, elect a successor, obtain a fresh Relay allocation, reconnect, restore once, and reject commands from the previous session epoch. Show the checkpoint/rejoin result to players.

## 4. Replication Invariants

For every gameplay property, document: writer, client input/request, replicated state, prediction vs interpolation, local presentation, relevance/send rate, and late-join/reconnect behavior.
1. **One writer per value**: clients send inputs or requests; the authority validates and writes authoritative state.
2. **Authority assigns identity**: slots, teams, and spawn points come from the authority on join, not local device order.
3. **State vs one-shot remotes**: persistent and late-join facts live in state (`NetworkVariable` or `[GhostField]`/`GhostField<T>`); transient cues use RPCs/remotes.
4. **Replicate causes, not presentation**: trigger animation, VFX, audio, and UI locally from state changes.
5. **Determinism caveat**: cross-CPU floating-point drift and non-seeded RNG break naive lockstep; validate authoritative outcomes rather than trusting client-side physics results.

### Publish one coherent snapshot

When a transition updates several fields, publish one `NetworkVariable<T>` containing an `INetworkSerializable` value. The server validates and constructs the entire value, then assigns `State.Value = next` once. The receiver renders one complete value per callback. A client can miss intermediate writes between replication ticks; do not use revision deltas to reconstruct one-shot effects. A separate list or another variable still has its own delivery boundary; if consistency spans them, include a revision and stage the presentation until the matching revision is present.

```csharp
using Unity.Netcode;

// Game.Networking assembly. The wire order is part of the protocol.
public struct DeviceSnapshot : INetworkSerializable
{
    public uint Revision;
    public byte Mode;
    public ushort Charge;

    public void NetworkSerialize<T>(BufferSerializer<T> serializer) where T : IReaderWriter
    {
        serializer.SerializeValue(ref Revision);
        serializer.SerializeValue(ref Mode);
        serializer.SerializeValue(ref Charge);
    }
}

public sealed class DeviceWireState : NetworkBehaviour
{
    private NetworkVariable<DeviceSnapshot> state = new NetworkVariable<DeviceSnapshot>();
    public event System.Action<DeviceSnapshot> Presented;

    public override void OnNetworkSpawn()
    {
        state.OnValueChanged += OnStateChanged;
        OnStateChanged(default, state.Value); // Initial sync is not a change callback.
    }

    public override void OnNetworkDespawn() => state.OnValueChanged -= OnStateChanged;
    private void OnStateChanged(DeviceSnapshot previous, DeviceSnapshot current) =>
        Presented?.Invoke(current);

    public DeviceSnapshot Current => state.Value; // Views mounting later pull once.

    // Call after domain validation, on the server that owns the simulation.
    public void PublishValidated(DeviceSnapshot next)
    {
        if (IsServer && IsSpawned) state.Value = next;
    }
}
```

Keep rules, state transitions and roster selection in a pure-C# `Game.Core` assembly with `noEngineReferences` enabled. Place `using Unity.Netcode;`, RPCs, network IDs, `NetworkBehaviour`, and conversions between wire and domain types in `Game.Networking`. Core tests should build and run without NGO or Unity assemblies.

For a reproducible catalog draw, validate unique permanent IDs, sort by ordinal ID, then partition that canonical sequence into fresh and previously picked lists. Fisher-Yates shuffle each list independently (for `i = Count - 1` down to 1, swap with a uniform index in `[0, i]`), then append the previous pool after the fresh pool. Keep a versioned PRNG and seed or replicate the selected IDs. Sorting shuffled entries by freshness loses the random order among equal keys with an unstable sort. A dictionary's iteration order also cannot serve as a shared seed order. Test the same seed with reversed import order, exhausted fresh entries, and duplicates.

## 5. Verification Budgets and MPPM Testing

Propose four concrete budgets before coding: max players, relevant networked objects per client, tick/send rate, and per-client bandwidth ceiling.

Verify with two real processes using Multiplayer Play Mode (MPPM):
1. Main Editor hosts and a virtual player clone joins (proves serialization and replication across process boundaries, not just single-process state).
2. Run the stack's `audit` before `start_scenario` so clone instances do not inherit stray Editor writes.
3. Drive real gameplay inputs on both host and clone, advance simulation, and read back authoritative state on both instances.
4. Repeat with latency injected (`netcode.simulator set` or `netcode.gameobjects.simulator set`) to expose jitter, rubber-banding, and hit-registration defects before building standalone players.

## 6. NGO 2.x Runtime Footguns and Server Authority Checklist

Verified directly against `com.unity.netcode.gameobjects` `v2.14.0` runtime source and NGO `2.2.0` API documentation:

1. **`NetworkList<T>` unmanaged memory and `base.OnDestroy()`**: `NetworkList<T>` constrains `where T : unmanaged, IEquatable<T>` and allocates `Allocator.Persistent` `NativeList` buffers (`m_List`, `m_DirtyEvents`, `m_LastSentList`). Declare the field without inline instantiation, construct `new NetworkList<T>()` inside `Awake()`, subscribe to `OnListChanged` in `OnNetworkSpawn()`, unsubscribe in `OnNetworkDespawn()`, and **ALWAYS call `base.OnDestroy()`** when overriding `OnDestroy()` (or call `Dispose()` explicitly if stored outside a discovered `NetworkBehaviour` field) to avoid leaking persistent native memory. Any subclass overriding `NetworkList.Dispose()` must also call `base.Dispose()`.
2. **Synchronous local `OnListChanged` during `Clear()` / `Add()`**: in `v2.14.0` `NetworkList.cs`, both `Clear()` and `Add(T)` mutate `m_List` locally and immediately invoke `HandleAddListEvent(listEvent)` -> `OnListChanged?.Invoke(listEvent)` synchronously before returning on the server/host (remote peers receive batched deltas asynchronously on tick). **Never share a single `_scratchIds` buffer between the writer loop and the `OnListChanged` handler**, and do not rebuild UI or assert full-collection invariants mid-loop; set a dirty flag inside `OnListChanged` and reconcile once per tick or `LateUpdate()`.
3. **`NetworkManager.ServerClientId == 0` (Host `LocalClientId == 0`)**: `NetworkManager.cs` defines `public const ulong ServerClientId = 0;`. When running as Host, `LocalClientId` equals `0` (`ServerIsHost` checks `ConnectedClientIds.Contains(ServerClientId)`). **Never use `0` as an uninitialized or "no owner" sentinel** - use `ulong.MaxValue` (or a separate `bool hasOwner` flag).
4. **`OnClientDisconnectCallback` teardown safety**: in `v2.14.0` `NetworkConnectionManager.cs`, `OnClientDisconnectFromServer` skips normal player-object cleanup for `ServerClientId` during `ShutdownInProgress`, yet **still invokes `InvokeOnClientDisconnectCallback(clientId)`**. Cache the `NetworkManager` reference when subscribing, unsubscribe in `OnNetworkDespawn()` / `OnDestroy()`, and guard handlers with `if (cachedManager == null || cachedManager.ShutdownInProgress) return;` before mutating `NetworkVariable`/`NetworkList` state or spawned objects. Prefer migrating toward `OnConnectionEvent` (`OnClientDisconnectCallback` is planned for future deprecation).
5. **Full server RPC validation and targeted replies**: validate every client-to-server RPC on authority for (a) current round/match phase, (b) caller alive/active state, (c) proximity/interaction range, (d) authoritative ownership transfer (never trust client-supplied target IDs), and (e) shift/round-epoch idempotency so delayed RPCs from the previous round cannot mutate the new round. Return private confirmations or rejection reasons via targeted `RpcTarget.Single(senderClientId)` instead of broadcasting to every peer.
6. **Behavioral modifier hooks and `Debrief` teardown sync**: model difficulty/round modifiers as explicit server-side behavioral hooks (not merely scalar multipliers bolted onto one formula), and synchronize/clear transient `NetworkList` contents plus detach `OnListChanged` listeners cleanly on `Debrief` transitions so late teardown events cannot resurrect stale HUD entries.

```csharp
using System.Collections.Generic;
using Unity.Netcode;

public sealed class ActiveTargetsNetState : NetworkBehaviour
{
    private const ulong NoOwnerClientId = ulong.MaxValue; // Never use 0 (Host/ServerClientId == 0).

    private NetworkList<ulong> activeIds; // Allocate in Awake(), not inline.
    private NetworkManager cachedManager;
    private ulong currentOwnerClientId = NoOwnerClientId;
    private bool listDirty;
    private readonly List<ulong> localIds = new List<ulong>();
    public IReadOnlyList<ulong> LocalIds => localIds;

    private void Awake()
    {
        activeIds = new NetworkList<ulong>();
    }

    public override void OnNetworkSpawn()
    {
        cachedManager = NetworkManager;
        activeIds.OnListChanged += OnActiveIdsChanged;
        if (IsServer && cachedManager != null)
            cachedManager.OnClientDisconnectCallback += OnClientDisconnected;
        ReconcileIds(); // NGO has synchronized initial values before OnNetworkSpawn.
    }

    public override void OnNetworkDespawn()
    {
        if (activeIds != null)
            activeIds.OnListChanged -= OnActiveIdsChanged;
        if (cachedManager != null)
        {
            cachedManager.OnClientDisconnectCallback -= OnClientDisconnected;
            cachedManager = null;
        }
        localIds.Clear();
        listDirty = false;
        currentOwnerClientId = NoOwnerClientId;
    }

    public override void OnDestroy()
    {
        // Mandatory: base.OnDestroy() disposes NetworkVariableFields including NetworkList NativeLists.
        base.OnDestroy();
    }

    private void OnActiveIdsChanged(NetworkListEvent<ulong> evt)
    {
        // Fires synchronously per Clear()/Add() on server/host; defer full rebuild without shared scratch buffers.
        listDirty = true;
    }

    // Called after the server's interaction checks have accepted a connected sender.
    public bool TryClaim(ulong validatedClientId)
    {
        if (!IsSpawned || !IsServer || cachedManager == null || cachedManager.ShutdownInProgress ||
            currentOwnerClientId != NoOwnerClientId || !cachedManager.ConnectedClients.ContainsKey(validatedClientId))
            return false;
        currentOwnerClientId = validatedClientId;
        return true;
    }

    private void OnClientDisconnected(ulong clientId)
    {
        if (cachedManager == null || cachedManager.ShutdownInProgress) return;
        if (IsServer && clientId == currentOwnerClientId)
            currentOwnerClientId = NoOwnerClientId;
    }

    private void LateUpdate()
    {
        if (IsSpawned && listDirty) ReconcileIds();
    }

    private void ReconcileIds()
    {
        listDirty = false;
        localIds.Clear();
        for (int i = 0; i < activeIds.Count; i++)
            localIds.Add(activeIds[i]);
    }
}
```

## Checklist

- [ ] Stack and topology justified against responsiveness, cheat risk, and host-loss requirements.
- [ ] Single netcode startup owner enforced; verify each bound address and port.
- [ ] Every replicated value has one writer, compact state, and defined late-join/reconnect behavior.
- [ ] NGO 2.x `NetworkList<T>` initialized in `Awake()`, `base.OnDestroy()` called, no shared scratch buffer with synchronous `OnListChanged`, `ulong.MaxValue` used instead of `0` for "no owner", and `OnClientDisconnectCallback` guarded by cached manager + `ShutdownInProgress`.
- [ ] Server RPCs validate phase, alive state, proximity, ownership transfer, shift-epoch idempotency, and reply via `RpcTarget.Single` where private.
- [ ] Four budgets set (players, relevant objects, tick/send rate, per-client bandwidth).
- [ ] Host + MPPM virtual player verified both cleanly and with simulated lag.

## Verified Primary References

- Official Unity `using-unity` reference `build-multiplayer-game` (Unity Multiplayer Services sessions, NGO vs `com.unity.netcode` ghosts, invariants, MPPM verification)
- NGO `v2.14.0` `NetworkList.cs`: https://github.com/Unity-Technologies/com.unity.netcode.gameobjects/blob/v2.14.0/com.unity.netcode.gameobjects/Runtime/NetworkVariable/Collections/NetworkList.cs
- NGO `v2.14.0` `NetworkBehaviour.cs`: https://github.com/Unity-Technologies/com.unity.netcode.gameobjects/blob/v2.14.0/com.unity.netcode.gameobjects/Runtime/Core/NetworkBehaviour.cs
- NGO `v2.14.0` `NetworkManager.cs`: https://github.com/Unity-Technologies/com.unity.netcode.gameobjects/blob/v2.14.0/com.unity.netcode.gameobjects/Runtime/Core/NetworkManager.cs
- NGO `v2.14.0` `NetworkConnectionManager.cs`: https://github.com/Unity-Technologies/com.unity.netcode.gameobjects/blob/v2.14.0/com.unity.netcode.gameobjects/Runtime/Connection/NetworkConnectionManager.cs
- NGO `2.2.0` API Reference - `NetworkList<T>` and `NetworkManager`: https://docs.unity3d.com/Packages/com.unity.netcode.gameobjects@2.2/api/Unity.Netcode.NetworkList-1.html and https://docs.unity3d.com/Packages/com.unity.netcode.gameobjects@2.2/api/Unity.Netcode.NetworkManager.html
- UnityArtVault note [[Production Save Systems Versioned Schemas Atomic Writes and Cloud Sync]] (cloud conflict and schema versioning discipline)
- UnityArtVault note [[Unity 6 CSharp Architecture Assembly Definitions ScriptableObjects DI and Awaitable]] (idempotency and cross-CPU float drift notes)
- Unity NGO 2.9 [custom serialization](https://docs.unity3d.com/Packages/com.unity.netcode.gameobjects@2.9/manual/advanced-topics/serialization/inetworkserializable.html), [NetworkVariable synchronization](https://docs.unity3d.com/Packages/com.unity.netcode.gameobjects@2.9/manual/basics/networkvariable.html), and [distributed authority](https://docs.unity3d.com/Packages/com.unity.netcode.gameobjects@2.9/manual/terms-concepts/distributed-authority.html).
- [NGO transport source](https://raw.githubusercontent.com/Unity-Technologies/com.unity.netcode.gameobjects/develop/com.unity.netcode.gameobjects/Runtime/Transports/UTP/UnityTransport.cs), [Entities 1.8 bootstrap API](https://docs.unity3d.com/Packages/com.unity.netcode@1.8/api/Unity.NetCode.ClientServerBootstrap.html), and [Entities connection example](https://docs.unity3d.com/Packages/com.unity.netcode@1.8/manual/network-connection.html). The 1.8.0 package initializer is in `Runtime/ClientServerWorld/ClientServerBootstrap.cs`.
