---
title: Production Save Systems Versioned Schemas Atomic Writes and Cloud Sync
tags: [unity6, unity67, unity63, save-system, serialization, json, atomic-write, migration, cloud-save]
status: verified
---

<!-- tldr:start -->
- Store player saves as plain C# DTOs inside `Application.persistentDataPath` (never `PlayerPrefs`, which is strictly for tiny preferences and can hitch or truncate). Never serialize live `MonoBehaviour` references or `EntityId`/`InstanceID`.
- Guarantee crash-safe durability with **atomic writes**: serialize to a sibling `.tmp` file, flush to disk (`FileStream.Flush(flushToDisk: true)`), back up the previous good save to `.bak`, and swap into place cleanly (`File.Move(tempPath, savePath, overwrite: true)` for single-`rename(2)` atomicity on POSIX, noting `File.Replace` with backup executes two `rename(2)` syscalls on POSIX and Win32 `ReplaceFile` can throw transient `IOException` under AV/indexer locks without bounded retry).
- Wrap every save in a versioned schema envelope (`schemaVersion`, `savedUtcTicks`, payload) and run deterministic step-by-step forward migrators (`v1 -> v2 -> v3`) covered by EditMode unit tests on real archived save fixtures.
- Pick `JsonUtility` for simple fast DTOs, `System.Text.Json` for rich polymorphic/dictionary schemas (or Unity 6.6+/6.7 native `Dictionary` serialization), binary (`BinaryWriter` / `MemoryPack`) for large voxel/sandbox worlds, and UGS `com.unity.services.cloudsave@3.4` (`3.4.2`) or platform cloud APIs for cross-device sync.
<!-- tldr:end -->

# Production Save Systems Versioned Schemas Atomic Writes and Cloud Sync

A single corrupted 0-byte save file after a crash or a broken schema update after launch ruins player trust permanently. (Note: `_upstream/awesome-gamedev-agent-skills/save-systems` uses Godot GDScript examples; this guide provides the **Unity 6.7 LTS (`6000.7`)** and **Unity 6.3 LTS (`6000.3`)** C# architecture.)

## 1. Platform Paths and Storage Boundaries

Always derive save directories from `Application.persistentDataPath` via `Path.Combine`:

| Platform | `Application.persistentDataPath` Behavior | Production Caveats |
| --- | --- | --- |
| Windows / macOS / Linux | Per-user AppData / Application Support / `~/.config/unity3d` | Avoid spaces or illegal filename chars (`: * ? < > |`) in slot IDs; keep `Company Name` and `Product Name` frozen after first release or save paths shift! |
| iOS / Android | App sandbox persistent storage (survives app updates) | On iOS, mark large cache files as non-iCloud-backed if needed; respect scoped storage and never hardcode `/sdcard/` |
| Consoles (PS/Xbox/Switch) | Platform SDK save mount / quota APIs | Console TRCs forbid unrestricted `System.IO` writes; isolate storage behind an `ISaveStorageBackend` interface so PC uses `FileSaveBackend` and consoles swap in SDK mounts cleanly |
| WebGL / WebGPU | IndexedDB-backed virtual filesystem | Flush IndexedDB asynchronously (`JS` sync / `PlayerPrefs` or Cloud Save) and keep payload sizes small (`< 1 MB`) |

Separate **Slot Progress Saves** (`slot_01.json`) from **Global Settings** (`settings.json`: audio sliders, graphics, Input System rebinding JSON from [[Unity 6 Input System Action Maps Rebinding Prompts and Buffering]]). Resetting a campaign slot must never wipe accessibility settings or keybinds.

## 2. Serialization Format Selection Matrix

| Serializer | Unity 6 Compat | Speed & Size | Schema Evolution | Best Fit |
| --- | --- | --- | --- | --- |
| `UnityEngine.JsonUtility` | Built-in (`6000.3` / `6000.7`; `Dictionary` serialization added in `6000.6+`) | Fast native C++ parser, compact JSON | Missing fields get defaults; no polymorphism or nulls on structs; `6000.3` needs list wrappers for dictionaries | Small-to-medium indie saves (`< 500 KB`), settings files, fast human-readable debugging |
| `System.Text.Json` | .NET standard library (verify AOT/IL2CPP preservation or source-gen `JsonSerializerContext`) | Fast, low-alloc, full UTF-8/Dictionary/polymorphism support | Full custom `JsonConverter` & `JsonDocument` tree inspection for arbitrary structural migrations | Medium-to-large structured RPG/strategy saves needing clean version inspection before deserializing |
| Binary (`BinaryWriter` + GZip or MIT `MemoryPack`) | Unity 6 (`6000.3` / `6000.7`) | Smallest disk size (`3-10x` smaller), fastest bulk load | Strictly requires explicit `int version` header and ordered field readers | Voxel/factory/sandbox saves (`> 2 MB`), replay buffers, massive chunk grids |

Never use `BinaryFormatter` - it is obsolete, insecure against untrusted payloads, and breaks across assembly/type renames.

## 3. Crash-Safe Atomic Writes and Backup Recovery

Writing directly with `File.WriteAllText(savePath, json)` truncates the existing save first; a crash, kill signal, or full disk mid-write destroys the player's entire save. Always write to a sibling `.tmp` file on the **same filesystem volume**, flush OS buffers, and atomically swap:

```csharp
using System;
using System.IO;
using System.Text;
using UnityEngine;

[Serializable]
public sealed class SaveEnvelope
{
    public int schemaVersion = 2;
    public long savedUtcTicks;
    public string payloadJson;
}

public static class AtomicSaveStore
{
    public static bool WriteAtomic(string savePath, string content)
    {
        string dir = Path.GetDirectoryName(savePath);
        if (!string.IsNullOrEmpty(dir))
            Directory.CreateDirectory(dir);

        string tempPath = savePath + ".tmp";
        string backupPath = savePath + ".bak";

        try
        {
            byte[] bytes = Encoding.UTF8.GetBytes(content);
            using (var fs = new FileStream(
                tempPath,
                FileMode.Create,
                FileAccess.Write,
                FileShare.None,
                bufferSize: 4096,
                FileOptions.WriteThrough))
            {
                fs.Write(bytes, 0, bytes.Length);
                fs.Flush(flushToDisk: true);
            }

            if (File.Exists(savePath))
            {
                // POSIX note: File.Replace with backup issues two rename(2) syscalls (leaving a brief crash window
                // where savePath is absent, handled by TryReadWithBackup). Copying to .bak first then calling
                // File.Move(overwrite: true) gives a single atomic rename(2) on POSIX; retry briefly on Windows
                // in case AV/indexer locks trigger a transient IOException.
                File.Copy(savePath, backupPath, overwrite: true);
                using (var bakFs = new FileStream(backupPath, FileMode.Open, FileAccess.ReadWrite, FileShare.None))
                    bakFs.Flush(flushToDisk: true);
            }

            MoveWithRetry(tempPath, savePath);
            return true;
        }
        catch (Exception ex)
        {
            Debug.LogError($"Atomic save failed for {savePath}: {ex.Message}");
            TryDeleteQuietly(tempPath);
            return false;
        }
    }

    private static void MoveWithRetry(string source, string destination)
    {
        for (int attempt = 0; attempt < 3; attempt++)
        {
            try
            {
                File.Move(source, destination, overwrite: true);
                return;
            }
            catch (IOException) when (attempt < 2)
            {
                System.Threading.Thread.Sleep(25 * (attempt + 1));
            }
        }
        File.Move(source, destination, overwrite: true);
    }

    public static bool TryReadWithBackup<T>(
        string savePath,
        Func<string, T> deserializeAndMigrate,
        out T result,
        out bool recoveredFromBackup)
    {
        recoveredFromBackup = false;
        if (TryLoadSingle(savePath, deserializeAndMigrate, out result))
            return true;

        string backupPath = savePath + ".bak";
        if (TryLoadSingle(backupPath, deserializeAndMigrate, out result))
        {
            recoveredFromBackup = true;
            Debug.LogWarning($"Primary save corrupt or missing; recovered from {backupPath}.");
            return true;
        }

        result = default;
        return false;
    }

    private static bool TryLoadSingle<T>(string path, Func<string, T> parse, out T result)
    {
        result = default;
        if (!File.Exists(path)) return false;
        try
        {
            string text = File.ReadAllText(path, Encoding.UTF8);
            if (string.IsNullOrWhiteSpace(text)) return false;
            result = parse(text);
            return result != null;
        }
        catch (Exception ex)
        {
            Debug.LogWarning($"Save parse failed for {path}: {ex.Message}");
            return false;
        }
    }

    private static void TryDeleteQuietly(string path)
    {
        try { if (File.Exists(path)) File.Delete(path); } catch { }
    }
}
```

### Non-Blocking Save Execution with Unity 6 Awaitable

Serialize DTO snapshots on the main thread (takes `< 0.5 ms` for typical JSON payloads so gameplay state cannot mutate mid-snapshot). Guard background offloading with `#if !UNITY_WEBGL` because `Awaitable.BackgroundThreadAsync()` fails on single-threaded WebGL (fall back to main-thread async or `Awaitable.NextFrameAsync()` chunking on WebGL):

```csharp
#if !UNITY_WEBGL
await Awaitable.BackgroundThreadAsync();
AtomicSaveStore.WriteAtomic(path, json);
await Awaitable.MainThreadAsync();
#else
AtomicSaveStore.WriteAtomic(path, json); // Or chunk across Awaitable.NextFrameAsync() for large saves
#endif
```

See [[Unity 6 CSharp Architecture Assembly Definitions ScriptableObjects DI and Awaitable]]. Queue concurrent autosaves behind a single lock/gate so two saves never race on the same `.tmp` path!

## 4. Versioned Schema Migration Pipeline

Follow four iron rules so old saves load cleanly across every post-launch patch:
1. **Peek `schemaVersion` first**: Read the lightweight envelope (`schemaVersion`) before parsing the inner payload into the latest struct so renamed or restructured fields do not crash deserialization.
2. **Chain single-step migrators**: Write `MigrateV1ToV2`, `MigrateV2ToV3`, etc., in pure C# inside `Game.Core` rather than one giant `if/else` soup.
3. **Never reuse deleted field names or enum integer values**: Deprecate old enum IDs explicitly and give every persistent entity (items, quests, NPCs) a stable string ID or GUID rather than array index or `EntityId`.
4. **Reject newer future versions safely**: If `save.schemaVersion > CurrentSchemaVersion` (e.g., player rolled back game version or synced a newer cloud save), warn the player and refuse to overwrite instead of silently destroying progress.

## 5. Cloud Sync (`com.unity.services.cloudsave@3.4`) and Conflict Resolution

When supporting cross-device saves via Unity Gaming Services Cloud Save (`com.unity.services.cloudsave@3.4`, `3.4.2`) or Steam Cloud:
- **Local-first write**: Always finish the local atomic write first so offline players never lose progress, then upload asynchronously.
- **Metadata header**: Store `savedUtcTicks`, `playTimeSeconds`, and `checkpointLabel` alongside every slot so conflict prompts show players real human-readable timestamps and progress rather than guessing "newest system clock wins" (device clocks are frequently wrong!).
- **Size & rate discipline**: Keep Cloud Save keys compact (`< 100 KB` per slot when possible; compress large binary blobs) and sync at safe beats (checkpoint, scene exit, manual save), never inside tight gameplay loops.

See also [[Unity 6 CSharp Architecture Assembly Definitions ScriptableObjects DI and Awaitable]], [[Unity 6 Input System Action Maps Rebinding Prompts and Buffering]], and [[Unity 6 Automated Testing Performance CI Screenshot Regression and Build QA]].

## Common Mistakes

- Using `PlayerPrefs` for inventory, quest flags, or world state: hits registry/plist size limits, blocks main thread on save, and cannot perform atomic multi-key swaps.
- Overwriting `save.json` directly with `File.WriteAllText`: a crash during write produces a 0-byte file and wipes player progress permanently.
- Using `File.Replace` across different directories/drives (e.g., `Application.temporaryCachePath` -> `Application.persistentDataPath`): fails on cross-volume moves; always put `.tmp` in the **exact same folder** as the target save file.
- Changing `Project Settings > Player > Company Name` or `Product Name` after shipping a demo or Early Access build: silently moves `Application.persistentDataPath` and makes existing players appear to lose all saves.
- Serializing `EntityId` / `GetInstanceID()` or scene hierarchy sibling indices: breaks immediately when any prefab or scene is edited.
- Shipping schema changes without EditMode regression tests loading frozen `v1`/`v2` fixture JSON files.

## Checklist

- [ ] All save data is modeled as plain C# DTOs using stable string/GUID identifiers (zero `MonoBehaviour` or `EntityId` references).
- [ ] Settings (`settings.json` including input rebinds) are stored separately from campaign progress slots (`slot_XX.json`).
- [ ] Writes are atomic (same-folder `.tmp` + `Flush(true)` + flushed `.bak` copy + `File.Move(tmp, save, overwrite: true)` with bounded Windows retry) and gated against concurrent autosave races.
- [ ] Load path catches corrupt JSON/binary cleanly, falls back to `.bak`, and refuses to overwrite saves from a newer `schemaVersion`.
- [ ] Every `schemaVersion` bump has a pure C# migrator (`vN -> vN+1`) verified by EditMode tests against committed legacy save fixtures.
- [ ] Storage is abstracted behind `ISaveStorageBackend` for clean Console SDK / Cloud Save (`com.unity.services.cloudsave@3.4`) integration.

## Verified Primary References

- Unity 6 ScriptReference - `Application.persistentDataPath`: https://docs.unity.com/en-us/engine/6000.0/script-reference/unityengine/application/persistentdatapath
- Unity 6 Manual - JSON Serialization (`JsonUtility`): https://docs.unity.com/en-us/engine/6000.0/manual/programming-environment/code-reload-serialization/script-serialization/json-serialization
- Unity 6.6 What's New (`Dictionary` serialization): https://docs.unity3d.com/6000.6/Documentation/Manual/WhatsNewUnity66.html
- Unity Gaming Services Cloud Save Package Manual (`3.4.2`): https://docs.unity3d.com/Packages/com.unity.services.cloudsave@3.4/manual/index.html
- Microsoft Learn .NET API - `File.Replace` (`System.IO`, atomic swap & backup): https://learn.microsoft.com/en-us/dotnet/api/system.io.file.replace?view=net-11.0
- Microsoft Learn .NET Docs - `System.Text.Json` Overview: https://learn.microsoft.com/en-us/dotnet/standard/serialization/system-text-json/overview
