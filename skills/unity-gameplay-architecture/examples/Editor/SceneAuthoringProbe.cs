using System;
using System.IO;
using System.Linq;
using UnityEditor;
using UnityEditor.SceneManagement;
using UnityEngine;
using UnityEngine.SceneManagement;
using Object = UnityEngine.Object;

// Run only in a new disposable batch project as described in the guide.
[InitializeOnLoad]
public static class SceneAuthoringProbe
{
    const string Key = "Vault.SceneAuthoringProbe.phase";
    const string Asset = "Assets/FixtureRig.prefab";
    const string ScenePath = "Assets/FixtureRigScene.unity";
    static string Marker => Path.Combine(Directory.GetParent(Application.dataPath).FullName, ".vault-authoring-probe");
    static bool IsScratch() => Application.isBatchMode && File.Exists(Marker) &&
        File.ReadAllText(Marker).Trim() == "disposable-authoring-probe";
    static SceneAuthoringProbe() { EditorApplication.playModeStateChanged += OnPlay; }

    static void Check(bool condition, string name)
    {
        if (!condition) throw new Exception("FAIL " + name);
        Debug.Log("VAULT_AUTHORING_PASS " + name);
    }
    static void Refuses(Action action, string name)
    {
        try { action(); }
        catch (InvalidOperationException) { Check(true, name); return; }
        throw new Exception("FAIL did not refuse: " + name);
    }
    static Light Add(GameObject root, string name, LightType type, float range, bool active)
    {
        var g = new GameObject(name);
        g.transform.SetParent(root.transform, false);
        var l = g.AddComponent<Light>();
        l.type = type; l.range = range; g.SetActive(active);
        return l;
    }
    static Light Lamp(GameObject g, string name) => g.transform.Find(name).GetComponent<Light>();
    static bool Ranges(GameObject g, float first, float second) =>
        Lamp(g, "Key").range == first && Lamp(g, "Fill").range == second &&
        Lamp(g, "Sun").type == LightType.Directional && !Lamp(g, "Fill").gameObject.activeSelf;
    static GameObject Source() => AssetDatabase.LoadAssetAtPath<GameObject>(Asset);
    static void Stop(Exception ex)
    {
        SessionState.EraseString(Key); Debug.LogError(ex.ToString()); EditorApplication.Exit(2);
    }

    public static void Run()
    {
        try
        {
            if (!IsScratch() || File.Exists(Asset) || File.Exists(ScenePath) ||
                EditorSceneManager.GetSceneManagerSetup().Any(x => !string.IsNullOrEmpty(x.path)))
                throw new InvalidOperationException("Run only in a new, empty, explicitly marked batch project.");
            var scene = EditorSceneManager.NewScene(NewSceneSetup.EmptyScene, NewSceneMode.Single);
            var template = new GameObject("Rig");
            Add(template,"Key", LightType.Point, 3f, true);
            Add(template,"Fill", LightType.Point, 2f, false);
            Add(template,"Sun", LightType.Directional, 17f, true);
            var prefab = PrefabUtility.SaveAsPrefabAsset(template, Asset, out bool ok);
            Check(ok && prefab, "fixture prefab authored");
            var sourceBytes = File.ReadAllBytes(Asset);
            string sourceGuid = AssetDatabase.AssetPathToGUID(Asset);
            Object.DestroyImmediate(template);
            var a = (GameObject)PrefabUtility.InstantiatePrefab(prefab, scene);
            var b = (GameObject)PrefabUtility.InstantiatePrefab(prefab, scene);
            a.name = "Rig A"; b.name = "Rig B";
            Check(EditorSceneManager.SaveScene(scene, ScenePath), "initial scene saved");
            var key = Lamp(a,"Key");
            var roots = new[] {a, key.gameObject};
            var p = SceneRangePlan.Preview(roots, 8f);
            Check(p.TargetCount == 2 && p.Changes == 2 && Ranges(a,3,2) && !scene.isDirty, "preview deduplicates, includes inactive, does not dirty scene");
            Refuses(() => SceneRangePlan.Preview(new[]{a,prefab}, 8f), "mixed asset selection refused");
            var other = EditorSceneManager.NewScene(NewSceneSetup.EmptyScene, NewSceneMode.Additive);
            var foreign = new GameObject("Other");
            SceneManager.MoveGameObjectToScene(foreign, other); SceneManager.SetActiveScene(scene);
            Refuses(() => SceneRangePlan.Preview(new[]{a,foreign}, 8f), "cross-scene selection refused");
            EditorSceneManager.CloseScene(other, true);
            key.hideFlags |= HideFlags.NotEditable;
            Refuses(() => p.Apply(), "locked target refuses entire edit");
            key.hideFlags &= ~HideFlags.NotEditable;
            key.range = 4;
            Refuses(() => p.Apply(), "stale property value refused");
            Check(key.range == 4 && Lamp(a,"Fill").range == 2, "stale refusal left both targets alone"); key.range = 3;
            var extra = Add(a,"Temporary", LightType.Point, 7f, true);
            Refuses(() => p.Apply(), "stale target set refused");
            Object.DestroyImmediate(extra.gameObject);
            Undo.IncrementCurrentGroup();
            Undo.RecordObject(b.transform,"Unrelated prior edit");
            b.transform.localScale = Vector3.one * 1.25f;
            PrefabUtility.RecordPrefabInstancePropertyModifications(b.transform);
            Undo.FlushUndoRecordObjects();
            Selection.objects = new Object[]{a,key.gameObject};
            Check(EditorApplication.ExecuteMenuItem("Tools/Vault/Preview selected point lights at 8 m"), "preview menu invoked");
            Selection.activeGameObject = b;
            Check(EditorApplication.ExecuteMenuItem("Tools/Vault/Apply last point-light preview"), "apply menu invoked");
            Check(Ranges(a,8,8) && Lamp(a,"Sun").range == 17 && Ranges(b,3,2) && Ranges(Source(),3,2), "only reviewed scene targets changed");
            var property = new SerializedObject(key).FindProperty("m_Range");
            Check(property != null && property.prefabOverride && scene.isDirty, "serialized instance override and scene dirty");
            Undo.PerformUndo(); Check(Ranges(a,3,2), "one undo restores both");
            Check(b.transform.localScale == Vector3.one * 1.25f, "undo did not absorb an unrelated prior operation");
            Undo.PerformRedo(); Check(Ranges(a,8,8), "one redo restores both changes");
            Check(SceneRangePlan.Preview(roots,8).Apply() == 0, "repeat is a no-op");
            Check(EditorSceneManager.SaveScene(scene), "authored scene saved");
            EditorSceneManager.OpenScene(ScenePath, OpenSceneMode.Single);
            Check(Ranges(GameObject.Find("Rig A"),8,8) && Ranges(GameObject.Find("Rig B"),3,2) && Ranges(Source(),3,2), "scene reload preserves only intended overrides");
            Check(AssetDatabase.AssetPathToGUID(Asset) == sourceGuid && File.ReadAllBytes(Asset).SequenceEqual(sourceBytes), "prefab asset bytes and GUID unchanged");
            SessionState.SetString(Key,"play"); EditorApplication.EnterPlaymode();
        }
        catch (Exception ex) { Stop(ex); }
    }

    static void OnPlay(PlayModeStateChange state)
    {
        string phase = SessionState.GetString(Key, "");
        if (phase == "" || !IsScratch()) return;
        try
        {
            if (state == PlayModeStateChange.EnteredPlayMode && phase == "play")
            {
                var a = GameObject.Find("Rig A"); var b = GameObject.Find("Rig B");
                Check(Application.isPlaying && Ranges(a,8,8) && Ranges(b,3,2), "Play Mode loaded serialized ranges");
                Refuses(() => SceneRangePlan.Preview(new[]{a},5f), "authoring refuses Play Mode");
                SessionState.SetString(Key,"exit"); EditorApplication.ExitPlaymode();
            }
            else if (state == PlayModeStateChange.EnteredEditMode && phase == "exit")
            {
                Check(Ranges(Source(),3,2), "source prefab remains unchanged after Play Mode");
                SessionState.EraseString(Key); Debug.Log("VAULT_AUTHORING_SUCCESS");
                EditorApplication.Exit(0);
            }
        }
        catch (Exception ex) { Stop(ex); }
    }
}
