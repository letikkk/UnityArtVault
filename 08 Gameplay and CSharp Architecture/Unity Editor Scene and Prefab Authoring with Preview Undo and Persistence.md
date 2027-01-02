---
title: Unity Editor Scene and Prefab Authoring with Preview Undo and Persistence
tags: [unity6, unity-editor, authoring, prefab, editor-tool, serializedobject, scene, undo, scene-wiring, batchmode]
status: verified
---

<!-- tldr:start -->
- For "set these objects", identify the write owner: current scene instance, reusable prefab asset, or runtime instance. A correct-looking Play Mode change can disappear at restart or leak to every sibling.
- Run a no-write preview, edit only the reviewed targets, then prove one Undo, one Redo, save/reopen, unchanged prefab source and a real Play Mode read. The runnable light-rig example includes the menu operation and a disposable probe.
<!-- tldr:end -->

# Unity Editor Scene and Prefab Authoring with Preview Undo and Persistence

Use this when an agent must **ship configured scene content**, not just compile a C# class. Example: two gallery rooms use the same light rig. Room A's two point lights need an 8 m range, including its inactive fill; Room B, the directional sun and the reusable prefab must keep their settings. Seeing 8 in the Inspector does not establish who owns it or whether it survives reopening.

## Pick the write owner before calling a tool

| Intent | Where the change belongs | Fast negative control |
|---|---|---|
| Change only this room | Override the relevant component on the scene instance. For a custom Inspector prefer `SerializedObject` / `SerializedProperty` / `ApplyModifiedProperties`. For direct property writes use the Undo and prefab-recording sequence below. | A second instance of the same prefab and its source asset still have the old value. |
| Change all uses of a reusable prefab | Inspect source vs nested prefab vs variant; choose the smallest source that owns the requested default. Use `LoadPrefabContents`, validate in its isolated scene, call `SaveAsPrefabAsset` only after successful validation, unload in `finally`. | Reopen the source; an inherited instance changes, while an intentional conflicting instance override remains. Never "Apply All" as a substitute for finding the owner. |
| Change runtime behavior only | Edit the runtime owner or its intended configuration; trigger a player action against an instantiated object. Do not write live session values back into assets merely to keep them visible. | Leave Play Mode and reopen; the authored starting state returns. |
| Editing imported model geometry | Change import settings or source content, or use a wrapper prefab/variant for Unity-side additions. Keep the original `.meta` with its asset. | Reimport the source and verify the wrapper references still resolve. |

Record the project's `ProjectVersion.txt`, the affected package versions from `Packages/packages-lock.json`, and the actual target scene or asset path. A tool installed on a workstation is not evidence that the project uses that package or version. Do not automatically install a bridge: use an already-authorized live Editor integration if available, otherwise a reviewed Editor script and an isolated batch project.

## Implement a bounded scene edit

1. **Make the scope executable.** Snapshot explicit roots once. Validate every selected object before filtering ancestors. Refuse mixed assets/scenes, an unsaved or wrong active scene, a Prefab Stage, Play Mode, or a non-editable target. Remove roots covered by an ancestor, deduplicate component targets, and decide whether inactive children count. Here they do. A nested prefab *instance* under an included root is in scope, never its source file.
2. **Preview values, not just a count.** Print component identity, old range, new range and the number of real changes. Do not save, dirty, rename or register Undo. Inspect a conspicuous target and one neighbor. The example pins the reviewed roots even if the user later selects something else; a new preview replaces the old one.
3. **Revalidate just before applying.** Compare live scene, target identities and previous values against the preview. If any target vanished, became locked, entered scope or changed value, make zero edits and require a fresh preview. An unchanged plan produces no history item. Do not insert asynchronous work into the commit section.
4. **Open one owned Undo group.** For scalar property changes, call `Undo.RecordObject` **before** assigning and `PrefabUtility.RecordPrefabInstancePropertyModifications` **after** assigning on a prefab instance. Group and flush the operation; on failure revert that group before returning. Creation, destruction, reparenting and added components require their dedicated Undo APIs; this scalar example is not a transaction for arbitrary filesystem writes.
5. **Leave the user's scene unsaved until reviewed.** One Undo must restore all targets without undoing unrelated work. Redo, save the specific scene, reload it and enter Play Mode. A file diff should show only expected scene overrides, not a rewritten prefab. Test a build/device separately if the user asked for player/platform evidence.

## Executable example: preview and apply a room's light ranges

The original [SceneRangePlan.cs](../skills/unity-gameplay-architecture/examples/Editor/SceneRangePlan.cs) is a small Editor-only tool. Place **only that file** under an Editor-only folder/assembly in a disposable copy of a project, not in runtime/player code. Select the room root (selecting a parent and a child together is supported), choose **Tools > Vault > Preview selected point lights at 8 m**, review the Console list, then **Apply last point-light preview**. It changes point lights only; it does not choose lighting aesthetics, change intensity, save the scene or touch source assets.

The [probe](../skills/unity-gameplay-architecture/examples/Editor/SceneAuthoringProbe.cs) runs the actual menu commands with two instances of one prefab. It rejects a source asset and a different loaded scene, changes selection between preview and apply, exercises stale and locked targets, checks the serialized override, Undo/Redo, a no-op repeat, saved/reloaded objects and the values after entering Play Mode. The second instance and prefab are negative controls. The probe expects a dedicated empty marked batch project. Never add its marker to a real project.

To reproduce on Linux with an existing licensed Editor, set `UNITY_EDITOR` to that Editor's executable and `EDITOR_VERSION` to its exact version (tested: `6000.6.12f1`). The commands create a fresh temporary directory and do not open the user's working project. Set `VAULT` to the checkout; adapt path quoting and timeout for another shell.

```bash
set -eu
: "${VAULT:?set the UnityArtVault checkout}" "${UNITY_EDITOR:?set the Unity Editor executable}" "${EDITOR_VERSION:?set the exact installed version}"
p=$(mktemp -d)
mkdir -p "$p/Assets/Editor" "$p/Packages" "$p/ProjectSettings"
printf '%s\n' disposable-authoring-probe > "$p/.vault-authoring-probe"
printf '%s\n' '{"dependencies": {}}' > "$p/Packages/manifest.json"
printf 'm_EditorVersion: %s\n' "$EDITOR_VERSION" > "$p/ProjectSettings/ProjectVersion.txt"
cp "$VAULT/skills/unity-gameplay-architecture/examples/Editor/SceneRangePlan.cs" "$p/Assets/Editor/"
cp "$VAULT/skills/unity-gameplay-architecture/examples/Editor/SceneAuthoringProbe.cs" "$p/Assets/Editor/"
printf 'Evidence directory: %s\n' "$p"
timeout 240 "$UNITY_EDITOR" -batchmode -nographics -projectPath "$p" \
  -logFile "$p/editor.log" -executeMethod SceneAuthoringProbe.Run
grep '^VAULT_AUTHORING_' "$p/editor.log"
grep -qx 'VAULT_AUTHORING_SUCCESS' "$p/editor.log"
```

Observed on Unity Editor `6000.6.12f1`, Linux, in a fresh project: 23 checks passed, including Undo isolation, identical source prefab bytes/GUID, scene reload and Play Mode. This is not a render comparison or a player build.

Do not add `-quit` to this asynchronous Play Mode probe; it exits itself after returning to Edit Mode. The log marker and a zero exit status are both required. In CI, a timeout is an incomplete run, not a pass. Inspect the first compiler error before changing project dependencies.

## Debug from symptom to evidence

| Observation | First discriminating check | Next action |
|---|---|---|
| Inspector shows the value; reload loses it | Check whether the scene is dirty and whether the specific serialized field on that prefab instance has an override before saving. | Repair the serialized-property or direct-recording path; repeat save/reopen in Edit Mode. |
| Every room changed | Compare the source prefab and its GUID/bytes against the pre-edit snapshot; inspect a sibling with no override. | Restore the accidentally changed source through version control/backup and apply a scene override only to the intended instance. |
| Undo restores only some objects, or undoes a previous user action | Reproduce once with a parent and child both selected and an unrelated prior operation in the Undo history. | Normalize the selection before writes, own one group, flush and close that group. Do not rely on one Undo per component. |
| The code compiles but the device never responds | In the active scene inspect the concrete component instance and serialized target, confirm the callback ran, then inspect one actual output property before and after the triggering action. | Repair the first broken link: missing instance/reference, unsubscribed listener, disabled component, wrong active scene, or presentation reading a different owner. Do not rewrite the entire state machine. |
| Preview stalls on large selections | Count unique roots, visited components and changed components. Time preview enumeration separately from label formatting and write time. | Avoid traversing selected descendants twice; cache only within a preview; page long identity reports instead of re-querying the active scene on every repaint. Do not carry scene object caches across reload. |

Store a small project-specific handoff: *owner and path; source-to-instance rule; one reproduction; observed negative control; exact evidence or untested platform*. This lets the next agent repeat the work without inferring conventions from a screenshot.

## Provenance and boundaries

- [Unity: authoring scenes and prefabs with version control](https://unity.com/blog/author-scenes-and-prefabs-with-verson-control): source-vs-instance ownership and preserving asset identity.
- [Unity: prefab override recording](https://docs.unity3d.com/6000.0/Documentation/ScriptReference/PrefabUtility.RecordPrefabInstancePropertyModifications.html), [Undo grouping](https://docs.unity3d.com/6000.0/Documentation/ScriptReference/Undo.CollapseUndoOperations.html), [Undo rollback](https://docs.unity3d.com/6000.0/Documentation/ScriptReference/Undo.RevertAllDownToGroup.html), and [isolated prefab loading](https://docs.unity3d.com/6000.0/Documentation/ScriptReference/PrefabUtility.LoadPrefabContents.html): primary API references.
- [nowsprinting's edit-scene skill](https://github.com/nowsprinting/unity-coding-skills/blob/master/skills/edit-scene/SKILL.md) ([Unlicense](https://github.com/nowsprinting/unity-coding-skills/blob/master/LICENSE)) uses Editor-backed authoring; its Rider integration is not a prerequisite for this independent batch fixture. [Unity's official skills](https://github.com/Unity-Technologies/skills) use live tooling where available and are [Unity Companion Licensed](https://github.com/Unity-Technologies/skills/blob/main/LICENSE.md). Consulted for workflow comparison; neither pack is bundled or required.
- The example verifies a specific serialized authoring operation. It does not evaluate rendered appearance, bake lighting, validate all nested prefab/variant cases, or establish platform build performance. For runtime ownership see [[Unity 6 CSharp Architecture Assembly Definitions ScriptableObjects DI and Awaitable]]; for player-facing visual evidence see [[Visual Fidelity and Reference Comparison]].
