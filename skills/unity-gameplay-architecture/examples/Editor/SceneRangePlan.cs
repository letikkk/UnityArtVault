using System;
using System.Collections.Generic;
using System.Linq;
using UnityEditor;
using UnityEditor.SceneManagement;
using UnityEngine;
using UnityEngine.SceneManagement;

public sealed class SceneRangePlan
{
    const string Label = "Set point-light range on scene instances";
    readonly GameObject[] roots;
    readonly float desired;
    readonly Scene owner;
    readonly Dictionary<Light, float> before;

    SceneRangePlan(GameObject[] roots, float desired)
    {
        if (float.IsNaN(desired) || float.IsInfinity(desired) || desired <= 0f)
            throw new ArgumentOutOfRangeException(nameof(desired));
        if (roots == null || roots.Length == 0)
            throw new InvalidOperationException("Select at least one scene GameObject.");
        this.roots = (GameObject[])roots.Clone();
        this.desired = desired;
        owner = SceneManager.GetActiveScene();
        before = Inspect();
    }

    public static SceneRangePlan Preview(GameObject[] roots, float desired) =>
        new SceneRangePlan(roots, desired);

    public int TargetCount => before.Count;
    public int Changes => before.Count(kv => kv.Value != desired);
    public string Describe() => string.Join("\n", before
        .OrderBy(kv => GlobalObjectId.GetGlobalObjectIdSlow(kv.Key).ToString())
        .Select(kv => $"{GlobalObjectId.GetGlobalObjectIdSlow(kv.Key)} {kv.Key.name}: {kv.Value} -> {desired}"));

    Dictionary<Light, float> Inspect()
    {
        var scene = SceneManager.GetActiveScene();
        if (EditorApplication.isPlayingOrWillChangePlaymode || !scene.isLoaded ||
            scene != owner || string.IsNullOrEmpty(scene.path) || EditorSceneManager.IsPreviewScene(scene) ||
            PrefabStageUtility.GetCurrentPrefabStage() != null)
            throw new InvalidOperationException("Use Edit Mode in the original saved, active scene.");
        var state = new Dictionary<Light, float>();
        var unique = new HashSet<Transform>();
        foreach (var root in roots)
        {
            if (!root || EditorUtility.IsPersistent(root) || root.scene != scene)
                throw new InvalidOperationException("Mixed, removed or non-scene root.");
            unique.Add(root.transform);
        }
        foreach (var root in unique)
        {
            bool covered = false;
            for (var t = root.parent; t != null && !covered; t = t.parent)
                covered = unique.Contains(t);
            if (covered) continue;
            foreach (var light in root.GetComponentsInChildren<Light>(true))
            {
                if (light.type != LightType.Point) continue;
                if ((light.hideFlags & HideFlags.NotEditable) != 0)
                    throw new InvalidOperationException("A target component is not editable.");
                for (Transform t = light.transform; t != null; t = t.parent)
                    if ((t.gameObject.hideFlags & HideFlags.NotEditable) != 0)
                        throw new InvalidOperationException("A target hierarchy is not editable.");
                state[light] = light.range;
            }
        }
        return state;
    }

    public int Apply()
    {
        var now = Inspect();
        if (now.Count != before.Count ||
            before.Any(kv => !kv.Key || !now.TryGetValue(kv.Key, out float value) || value != kv.Value))
            throw new InvalidOperationException("Scope or values changed. Preview again.");
        int n = Changes;
        if (n == 0) return 0;
        Undo.IncrementCurrentGroup();
        int group = Undo.GetCurrentGroup();
        Undo.SetCurrentGroupName(Label);
        try
        {
            foreach (var kv in before)
            {
                if (kv.Value == desired) continue;
                Undo.RecordObject(kv.Key, Label);
                kv.Key.range = desired;
                if (kv.Key.range != desired)
                    throw new InvalidOperationException("Editor clamped the value.");
                if (PrefabUtility.IsPartOfPrefabInstance(kv.Key))
                    PrefabUtility.RecordPrefabInstancePropertyModifications(kv.Key);
            }
            Undo.FlushUndoRecordObjects();
            Undo.CollapseUndoOperations(group);
            return n;
        }
        catch
        {
            Undo.FlushUndoRecordObjects();
            Undo.RevertAllDownToGroup(group);
            throw;
        }
        finally { Undo.IncrementCurrentGroup(); }
    }
}

[InitializeOnLoad]
public static class SceneRangeMenu
{
    static SceneRangePlan pending;
    static SceneRangeMenu()
    {
        EditorApplication.playModeStateChanged += _ => pending = null;
        Undo.undoRedoPerformed += () => pending = null;
    }

    [MenuItem("Tools/Vault/Preview selected point lights at 8 m")]
    public static void Preview()
    {
        pending = null;
        var roots = Selection.objects.Select(o => o as GameObject).ToArray();
        pending = SceneRangePlan.Preview(roots, 8f);
        Debug.Log($"{pending.Changes} changes / {pending.TargetCount} targets\n{pending.Describe()}");
    }

    [MenuItem("Tools/Vault/Apply last point-light preview")]
    public static void Apply()
    {
        var p = pending;
        pending = null;
        if (p == null) throw new InvalidOperationException("Preview before applying.");
        Debug.Log($"Applied {p.Apply()} changes. Review, then save the scene explicitly.");
    }
}
