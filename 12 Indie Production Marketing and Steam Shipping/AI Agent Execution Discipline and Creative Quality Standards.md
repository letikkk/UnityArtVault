---
title: AI Agent Execution Discipline and Creative Quality Standards
tags: [ai-agent, execution, creative-quality, scope-cutting, shortcuts, упрощение, халтура, недоделки]
status: local-guidance
---

<!-- tldr:start -->
- Protect the requested player experience and finish level: token savings and coding convenience never justify silently downgrading promised work.
- Compare at least two viable options on substantive design or architecture choices, verify behavior and visuals from the live gameplay camera, and report evidence honestly in English.
<!-- tldr:end -->

# AI Agent Execution Discipline and Creative Quality Standards

This note defines local execution standards for AI coding and design agents. It is distinct from Xkoster's attributed research notes and sets no rigid genre quotas.

## Before Implementation | Decision record

State what the player will be able to do, notice, and feel, factoring in genre, camera, accessibility, platform, constraints, and milestone stage. For substantive decisions, compare at least two viable options against the same criteria in a concise working note:

| Option | Player Value | Tradeoff | Verification Check |
| --- | --- | --- | --- |
| Forced transition or auto-play | Tight framing and predictable timing | Removes hesitation, inspection, and retreat | Does the story truly require losing control? |
| Full interactive control | Curiosity, spatial agency, and tension | Player might look away from a subtle cue | Is the arrival/cue legible from multiple angles? |
| Interactive control + repeat compression | Keeps first-run agency while trimming routine chores | Drops part of repeat traversal wait | Does anything meaningful happen mid-route? |

Do not ask the user to micromanage routine details. When a real constraint blocks part of the request, explain its impact, preserve the core mechanic, and proceed on independent work. Major cuts to promised scope require explicit confirmation.

## During Execution | Evidence

- Deliver one clean, verifiable end-to-end slice (action, feedback, cancel, retry) before expanding outward. Never pass a single slice off as the entire requested game.
- Inspect real visual references proactively; check style cohesion from the live gameplay camera; label temporary placeholders at creation and track them to replacement.
- Keep scope focused on the task rather than building speculative subsystems to appear thorough.
- Verify from the live gameplay camera. Compilation proves only syntax; behavioral claims require executed tests or input runs, and visual/UI/motion claims require matched Play Mode captures or short frame sequences.

If the deliverable has a large design and implementation scope, reserve time and room for the authored data, scene/input bindings, and actual normal/interrupted walkthrough before expanding supporting systems. Establish the baseline through the real player entry point; a unit test that writes a completion flag does not demonstrate the promised experience. Keep one small playable data fixture in the same source of truth as the authored examples, and use it to prove the actual input, eligibility, state change, visible/audio or alternative output, and continuation. Then implement the remaining requested paths rather than extrapolating completion from a single slice. If a runtime is unavailable, supply runnable fixture data and invocation steps and state which result is only reasoned or unit-tested.

## Organic Domain Synthesis and Anti-Checklist Overfitting

Principles in this Vault are engineering and craft tools, not boilerplate to parrot verbatim. Before delivering any design doc or implementation:

- **Translate into the game's authentic world vocabulary**: Never leak internal Vault taxonomy labels (such as `"Curve 1/2/3"`, `"Framework A/B/C"`, `"BuildUp/SustainPeak/PeakFade/Relax"`, or raw note filenames) into player-facing copy, fiction, or domain-named systems where in-world terminology belongs.
- **Cite only what is actually wired in**: Never recite unused engine preset numbers (for example, AgX contrast defaults, sRGB bounds, or audio loudness/sample-rate specs) inside preambles or specs unless the delivered assets or code actually configure and enforce them.
- **Zero dead scaffolding**: Remove unwired event channels, unused config structs, speculative interfaces, and hollow stub methods rather than leaving them behind to look thorough.
- **Cross-check Part 1 design against Part 2 code**: Reconcile every design table, color palette hex code, scaling formula, tolerance band, named escalation ladder, and state transition directly against the delivered C# code and data assets so constants, units, and labels match 1-for-1.

Let the scene carry the decision. Describe how a player hears the relay settle or sees the gauge move. Cut defensive sentences about absent filters, tints and timers. A source ledger belongs with asset provenance. Reserve values such as `50-243 sRGB`, the `30 sRGB` floor, `Threshold >= 1.1`, or a project rule such as `ListView > 25` for the look-dev or UI contract that enforces and tests them. A collection size alone does not establish a performance threshold.

### Single-Artifact Pre-Delivery Invariant Audit

1. Step each simulation through entry, normal operation, interruption, recovery and a long idle period. Trace the actual curve with inputs, time units and outputs. Check state ownership and mutually exclusive states at each transition.
2. Measure the final composite. For required non-text bars, compare the state cue with each adjacent track or backdrop using `(Llight + 0.05) / (Ldark + 0.05) >= 3:1`, with linear relative luminance. Check normal text at 4.5:1 and large text at 3:1. Record the worst pair without rounding a failure up. [WCAG 2.2 non-text contrast](https://www.w3.org/WAI/WCAG22/Understanding/non-text-contrast.html)
3. Trace each Part 1 constant, unit and consequence to its Part 2 consumer. Remove dead enum members and fields. Apply corrections to the tables, code and worked examples in the same artifact before delivery. Re-run the failing example and report any remaining runtime verification gap.

### Five-minute contract rehearsal

For a substantial mixed-discipline task, reserve final working time for the artifact itself. A correctness claim is not a test plan. Prefer one small, real, configured end-to-end fixture exercising the hardest requested interaction to several attractive but disconnected snippets. This is a working method, not a mandatory report format.

1. Start with the defining player verb and outcome for which the work was requested. Allocate implementation and verification time to that visible behavior before spending it on optional setup, abstractions or exhaustive support systems. List only the other promised capabilities that could materially fail. Fetch complete applicable sections for risky contracts in one or a few focused calls; a general summary or a famous game example does not settle a code API or state transition.
2. Choose a representative initial state that is actually constructible from the submitted assets/data. Trace the player input into the owner, the state transition, and a visible or audible consequence. Derive time, resource costs and displayed values from the same authoritative data. Check failure and recovery as well as success.
3. Interrupt just before irreversible commitment, then deliver a late callback, replay the input, or remove and recreate the owner. For persistent systems, restore a nontrivial in-flight state and continue it; check the *joint* relations across participating objects. Individual field validity does not prove a valid composed state. Terminal cleanup should be safe to repeat and should not undo newer work.
4. Execute the actual slice and assertions when tools allow. If not, hand-step exact expressions and concrete input sequences, label the result as a static walkthrough, and provide a small fixture a reader can run. Fix the found defect in the delivered implementation, data and UI, then recheck. Keep test scaffolding and generic framework expansion subordinate to the requested feature.

Worked rehearsal examples (local craft methods, not required game mechanics):

- In a pigment-mixing toy, a player chooses a blue and yellow ingredient, reviews cost before mixing, and receives one new green swatch. Seed the fixture with two blue and one yellow portions; successful mixing leaves one blue, no yellow, one swatch and an updated visible palette. Next run: cancel during an animated pour, switch to another batch, and deliver the old animation completion twice. The old job must not spend any pigment or write to the new palette. Use a real batch identity, not only a Boolean animation lock. A save/load fixture should restore both the ingredient inventory and any in-flight reservation, or intentionally discard the reservation and return its ingredients; never combine one policy's inventory with the other's job state.
- For a lighting-only improvement, choose a fixed gameplay camera, matching exposure and identical prop placement. Capture the old and new state plus a second view in which the player's next action is harder to read. A pretty first capture is not proof of improved navigation. If reduced-motion mode also suppresses the signal, provide and test a static substitute rather than hiding critical feedback.

Use the primary behavior as the composition root. For example, a small plant-growing toy promises crossed varieties, not just a working inventory. Begin with two compatible plant varieties and a third incompatible one; show the names and visible traits in the actual preview; commit the first pair and render the new distinct leaf shape and retained parent traits from its returned result. Try the rejected pair, return to editing, and select another compatible pair. The fixture reveals if the scene and actual rule disagree. A well-tested inventory framework alone is not evidence that the crossbreeding works. A decorative leaf always showing the same color is not proof of the promised genetic rule.

Only add a uniform ordering, interaction duration or signal when its constraint has a reason within the game. A particular action may be unsafe or illegal; another may merely be less profitable or less convenient. Do not prohibit the second to simplify code. If two viable alternatives are promised, make both available and trace their distinct consequences, not just accepted labels. Show what happens when the player defers a choice and returns to it. Use genre-appropriate physical, graphic or sensory cues; augment ambiguous cases rather than marking every surface the same way.

If the task asks for design only, these become concrete authored content and explicit acceptance cases, not invented execution evidence. If it asks for a full implementation, do not imply those cases passed simply by listing future integration steps.

### Domain-Authentic Recall-Only Deduction

When a project deliberately asks players to make a deduction themselves, a recall-only log can preserve the observations needed to do it. Build clues from consistent rules the player can discover and test. Match real units and tolerances when simulating a real instrument. A fictional instrument can teach its own rules through repeatable behavior. Choose the assistance level for the project and its players, including optional comparisons, progressive hints or explicit solutions where appropriate.

- **Return of the Obra Dinn** (Lucas Pope, devlogs [tig-28](https://dukope.com/devlogs/obra-dinn/tig-28/) and [tig-30](https://dukope.com/devlogs/obra-dinn/tig-30/), [index](https://dukope.com/devlogs/obra-dinn/)): Standardizes fates into Subject-Verb-Object clauses and validates strictly in batches of three ("Cheating one fate is easy but cheating three fates requires just enough work, intent, or both that you'd be better off solving it the right way."). The crew sketch stays visible from the start as a recall aid, while every deduction rests on authentic 19th-century maritime clues (manifest roles, hammock numbers, uniforms, accents, nautical glossary, deck layout).
- **Signalis** ([rose-engine](https://rose-engine.org/signalis/)): Grounds puzzle friction in diegetic retro-tech instrumentation - a manual radio module tuning live in-world frequencies and a rigid 6-slot inventory rooted in the world's Replika doctrine instead of HUD tutorials.
- **Outer Wilds** (Kelsey Beachum [GDC](https://www.youtube.com/watch?v=QaGu9tGCNbI); Alex Beachum [Game Camp France 2024](https://www.youtube.com/watch?v=z_wFM7eDvd0)): Uses knowledge as the sole progression gate inside real-time orbital mechanics. Its Ship Log Rumor Mode is strictly recall-only, clustering discovered facts and flagging `"There's more to explore here"` without solving puzzles or issuing quest markers.
- **Tunic** (Andrew Shouldice [Noclip breakdown](https://www.youtube.com/watch?v=A5A7uoJAOvY); [GDC 2023 overview](https://gdconf.com/article/unlock-the-secrets-of-tunic-in-this-gdc-2023-design-session/)): Replaces UI tutorial popups with a scattered physicalized manual written mostly in Trunic glyph script that progressively reframes mechanics and landmarks present from minute one.

For unassisted deductions, derive discrepancy feedback from the evidence that the player inspected or entered. In an assisted mode, distinguish the player's recorded observations from interpretations supplied by the game.

### Unity 6 and .NET Standard 2.1 Code Self-Audit

Run this pass before handing off Unity 6 C# code (default API Compatibility Level is `.NET Standard 2.1`, per [Unity 6000.0 docs](https://docs.unity.com/en-us/engine/6000.0/manual/programming-environment/overview-of-dot-net-in-unity/dotnet-profile-support)):

1. **`.NET Standard 2.1` file I/O**. Open the slot once. Check `FileStream.Length` against the byte cap before allocation, then cap cumulative reads on that handle and detect truncation or growth. A newer valid schema returns `FutureSchemaVersion`. Preserve the slot, suspend automatic writes and surface the version to the player. A first commit uses a same-directory temp and two-argument `File.Move`. Replace an existing slot with `File.Replace` where supported. Test recovery from an interrupted replacement or fallback on the target filesystem. [FileStream.Length](https://learn.microsoft.com/en-us/dotnet/api/system.io.filestream.length?view=netstandard-2.1) and [File.Replace](https://learn.microsoft.com/en-us/dotnet/api/system.io.file.replace?view=netstandard-2.1)
2. **Serialization & `readonly`**: Unity's [script serialization rules](https://docs.unity.com/en-us/engine/6000.0/manual/programming-environment/code-reload-serialization/script-serialization/rules) and `JsonUtility` ignore `readonly` fields and all fields of a `readonly struct` (silently emitting empty JSON or leaving defaults). Serialize mutable `[Serializable]` DTOs mapped at boundaries, or use `Newtonsoft.Json` for immutable constructors.
   Unity permits string-based JSON work on a background thread. For a save, use a plain `[Serializable]` object graph free of `UnityEngine.Object` references and exclusive to its serializer during the call. Snapshot live state and serialize on the main thread before `Awaitable.BackgroundThreadAsync()`. Hand the writer an immutable JSON string or a privately owned UTF-8 `byte[]` whose contents stay fixed until the write completes. [Unity JSON serialization](https://docs.unity.com/en-us/engine/6000.0/manual/programming-environment/code-reload-serialization/script-serialization/json-serialization)
3. **Zero-GC verification**: Do not rely on `GC.GetAllocatedBytesForCurrentThread()` deltas ([UUM-100690](https://issuetracker.unity.com/issues/5660/crash-on-runtimefieldinforesolvetype-with-il2cpp-and-returns-0-with-mono-when-calling-gcgetallocatedbytesforcurrentthread-method) crashes IL2CPP and returns `0` under Mono across Unity 2022.3 / 6000.0-6000.2). Use Unity Test Framework [`Is.Not.AllocatingGCMemory()`](https://docs.unity3d.com/Packages/com.unity.test-framework@1.4/manual/reference-custom-constraints.html) (aliased to avoid colliding with NUnit `Is`). With `ProfilerRecorder("GC Allocated In Frame")`, check `Valid`, call `Dispose()`, and note it is unavailable in non-development release players.
4. **Audio timing and voice pooling**. Set exposed mixer parameters in `Start()` or later. Reject non-finite slider values with `float.IsFinite`, clamp the linear gain to a positive mute floor before `20f * Mathf.Log10(gain)`, and check the dB result before `SetFloat`. In each mixer group use an unreserved `!isPlaying` voice first. Track paused or scheduled voices and managed loops separately. On saturation, steal only an eligible lower-priority transient, breaking ties by age, or drop the request. Stop and reset the chosen voice before changing its pitch or route. [AudioSource.isPlaying](https://docs.unity.com/en-us/engine/6000.0/script-reference/unityengine/audiosource/isplaying), [Single.IsFinite](https://learn.microsoft.com/en-us/dotnet/api/system.single.isfinite?view=netstandard-2.1) and [AudioMixer.SetFloat](https://docs.unity.com/en-us/engine/6000.0/script-reference/unityengine/audio/audiomixer/setfloat)
5. **NGO 2.x lifecycle & re-entrancy**: Instantiate [`NetworkList<T>`](https://github.com/Unity-Technologies/com.unity.netcode.gameobjects/blob/v2.14.0/com.unity.netcode.gameobjects/Runtime/NetworkVariable/Collections/NetworkList.cs) inside `Awake()` (not inline), always call `base.OnDestroy()` (and `base.Dispose()` if overriding), reconcile `OnListChanged` via dirty flag because `Clear()` and `Add()` invoke it synchronously mid-batch, never treat `clientId == 0` as invalid (`ServerClientId = 0` is Host), and guard `OnClientDisconnectCallback` with `NetworkManager.Singleton == null || NetworkManager.Singleton.ShutdownInProgress` (prefer `OnConnectionEvent` / `OnServerStopped`).
6. **UI Toolkit (`Unity 6000.0`)**: Replace deprecated `EventBase.PreventDefault()` with `StopPropagation()` + [`focusController.IgnoreEvent(e)`](https://docs.unity.com/en-us/engine/6000.0/script-reference/unityengine/uielements/focuscontroller/ignoreevent) (applies to `PointerDownEvent`, `MouseDownEvent`, `NavigationMoveEvent`); attach global focus/nav interceptors to `panel.visualTree` (`TrickleDown` only when intercepting before controls); avoid nonexistent CSS `outline` / `border-style` properties in [USS](https://docs.unity.com/en-us/engine/6000.0/manual/uitoolkits/uielements/uie-uss/properties/reference) (pre-allocate transparent `border-width` or use an overlay child); step UI animations with `.Every(0)` and `TimerState.deltaTime * 0.001f` (not hardcoded `Every(16)`); read `resolvedStyle.display` in `GeometryChangedEvent`, scheduled items, or `LateUpdate()`; clone [`PanelSettings`](https://docs.unity.com/en-us/engine/6000.0/script-reference/unityengine/uielements/panelsettings) via `Object.Instantiate` (and destroy in `OnDestroy`) before mutating per-panel properties at runtime.

   For native binding, declare a `[UxmlElement]` partial control and expose its bound C# properties through `[CreateProperty]` where property-bag generation requires it. Register panel-root callbacks on attachment and remove them on detachment. When a modal opens, focus an eligible child and contain Tab, Shift+Tab and all four directional moves, including missing neighbors, disabled controls and the single-child case. Block background pointer interaction, guard programmatic focus changes, and restore the opener on close (or a live fallback). Verify every edge in a two-dimensional layout with keyboard and gamepad. [Custom controls](https://docs.unity.com/en-us/engine/6000.0/manual/uitoolkits/uielements/uie-structure-ui/uie-custom-controls/uie-create-custom-controls), [binding properties](https://docs.unity.com/en-us/engine/6000.0/manual/uitoolkits/uielements/uie-data-binding/uie-runtime-binding/define-data-source) and [navigation events](https://docs.unity.com/en-us/engine/6000.0/manual/uitoolkits/uielements/uie-events/reference/uie-navigation-events)
7. **Domain Reload OFF**. Each closed generic `Channel<T>` registers its static reset callback once. On every `SubsystemRegistration`, a non-generic registry invokes all registered callbacks to clear subscribers and pending dispatch state. Retain the reset delegates themselves across entries. Run the same subscription and publish sequence through three Play Mode sessions with multiple payload types and expect one delivery per live listener each time. [Unity domain reloading](https://docs.unity.com/en-us/engine/6000.0/manual/programming-environment/code-reload-serialization/code-reloading-editor/domain-reloading) and [C# static constructors](https://learn.microsoft.com/en-us/dotnet/csharp/programming-guide/classes-and-structs/static-constructors)

## Nine-Point Review Reference | Final review

Scale depth proportionally to task size: use a short verification note (`verified`, `defect`, `unverified`, `not applicable`) for focused bug fixes or C# refactors, and run the full nine-row table below for formal multi-discipline creative audits:

| Check | Question | Evidence |
| --- | --- | --- |
| Agency | What did the player expect to do directly, and did they keep control? | Live input test and outcome |
| Pacing | Where does the player wait without experiential payoff? | First-run and repeat timing notes |
| Interactivity | What looks interactive yet stays silent or broken? | Exercised affordances and refusal cues |
| Immersion | Do world state, devices, clues, and consequences stay consistent? | Leave, return, and reload checks |
| Art direction | Do key silhouette, value, palette, and material rules hold together? | Matched captures and delta list |
| References | Which actual reference images were opened and analyzed? | Source, observation, and applied decision |
| Asset quality | Do assets meet license, cohesion, placeholder-tracking, and gameplay-camera readability standards (bespoke or vetted packs)? | License/source log, cohesion check, Play Mode framing |
| Creative effort | What choice was made solely because it was easier to code? | Option comparison and genuine constraints |
| Verification | What was personally re-tested after the final edit? | Re-run log, capture, or explicit gap |

Report explicit English statuses: `verified`, `defect`, `unverified`, `not applicable`. Never treat missing evidence as a pass. Fix actionable defects within scope, re-verify affected paths, and state remaining gaps clearly.

See [[Player Agency, Embodiment and Environmental Interactivity]], [[From Blockout to Production-Ready Assets]], [[Visual Fidelity and Reference Comparison]], and [[AI Pragmatism Craft and Avoiding AI Slop in Game Dev]].

**Related production guides** · [[Persistent Project Memory]] · [[Living Game Design Documents]] · [[UI Game Feel and Interaction Feedback]]
