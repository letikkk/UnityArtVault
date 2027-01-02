---
title: Production Save Systems Versioned Schemas Atomic Writes and Cloud Sync
tags: [unity6, unity67, unity63, save-system, serialization, json, atomic-write, migration, cloud-save]
status: verified
---

<!-- tldr:start -->
- Store player saves as plain C# DTOs inside `Application.persistentDataPath` (never `PlayerPrefs`, which is strictly for tiny preferences and can hitch or truncate). Never serialize live `MonoBehaviour` references or `EntityId`/`InstanceID`.
- Use the target filesystem's supported **atomic writes** compilable under Unity 6 default `.NET Standard 2.1` (do NOT call 3-arg `File.Move(src, dst, bool)`, which fails with `CS1501` outside .NET Core 3.0+ / .NET 5+): serialize to a sibling `.tmp` file with `WriteThrough` + `Flush(flushToDisk: true)`, verify the staged `.tmp` bytes (header + payload SHA-256) **before** touching `.bak` or primary, then use `File.Replace(tempPath, savePath, backupPath, ignoreMetadataErrors: true)` when primary exists (passing `null` backup if primary is corrupt so `.bak` stays healthy) with bounded `IOException`/`UnauthorizedAccessException` retry, else 2-arg `File.Move(tempPath, savePath)`.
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
| `System.Text.Json` | Supply a compatible library and its dependencies; test source generation or AOT/IL2CPP preservation in the target player | Fast, low-alloc, full UTF-8/Dictionary/polymorphism support | Full custom `JsonConverter` & `JsonDocument` tree inspection for arbitrary structural migrations | Medium-to-large structured RPG/strategy saves needing clean version inspection before deserializing |
| Binary (`BinaryWriter` + GZip or MIT `MemoryPack`) | Unity 6 (`6000.3` / `6000.7`) | Smallest disk size (`3-10x` smaller), fastest bulk load | Strictly requires explicit `int version` header and ordered field readers | Voxel/factory/sandbox saves (`> 2 MB`), replay buffers, massive chunk grids |

Never use `BinaryFormatter` - it is obsolete, insecure against untrusted payloads, and breaks across assembly/type renames.

## 3. Crash-Safe Atomic Writes and Backup Recovery

Writing directly with `File.WriteAllText(savePath, json)` truncates the existing save first; a crash, kill signal, or full disk mid-write destroys the player's entire save. Always write to a sibling `.tmp` file on the **same filesystem volume**, flush OS buffers, verify the staged file before swapping, and use **`.NET Standard 2.1`-compilable** `System.IO` calls:

- **`File.Move(string, string, bool overwrite)` is NOT in `.NET Standard 2.0` or `.NET Standard 2.1`**: it ships only in .NET Core 3.0+ and .NET 5+, so calling it under Unity 6's default `.NET Standard 2.1` API Compatibility Level fails compilation with `CS1501`.
- **`File.Replace(tempPath, savePath, backupPath, ignoreMetadataErrors: true)` IS in `.NET Standard 2.0/2.1`**, but throws `FileNotFoundException` if either source or destination is missing and fails across different volumes. Branch to 2-arg `File.Move(tempPath, savePath)` when no primary file exists yet.
- **Check integrity of the full frame**: include `schemaVersion`, `savedUtcTicks`, `payloadLength`, and `payloadBytes` together inside a single SHA-256 checksum (using `SHA256.Create()`, which is in `.NET Standard 2.1`; avoid .NET 5+-only `SHA256.HashData`), and read back + verify `.tmp` before touching `.bak` or primary.
- **Distinguish transient I/O locks from corruption**: never silently serve a stale `.bak` when AV/indexers temporarily locked the primary file with `IOException` or `UnauthorizedAccessException`.

```csharp
using System;
using System.IO;
using System.Security.Cryptography;
using System.Text;
using System.Threading;
using UnityEngine;

[Serializable]
public sealed class SaveEnvelope
{
    public int schemaVersion = 2;
    public long savedUtcTicks;
    public string payloadJson;
}

public enum SaveReadStatus
{
    Loaded,
    RecoveredFromBackup,
    NotFound,
    Corrupt,
    FutureSchemaVersion,
    TransientIoError
}

public static class AtomicSaveStore
{
    private const uint FrameMagic = 0x56415355; // "USAV" little-endian
    private const int HeaderBytes = 4 + 4 + 8 + 4; // magic + schemaVersion + savedUtcTicks + payloadLength
    private const int HashBytes = 32; // SHA-256
    private const int MaxPayloadBytes = 64 * 1024 * 1024;
    private const int MaxIoAttempts = 3;
    private static readonly UTF8Encoding StrictUtf8 = new UTF8Encoding(false, true);

    public static bool WriteAtomic(string savePath, int schemaVersion, long savedUtcTicks, string payloadJson,
        Func<SaveEnvelope, bool> canRestore)
    {
        if (string.IsNullOrEmpty(savePath) || canRestore == null) return false;

        string dir = Path.GetDirectoryName(savePath);

        string tempPath = savePath + ".tmp";
        string backupPath = savePath + ".bak";

        try
        {
            if (!string.IsNullOrEmpty(dir)) Directory.CreateDirectory(dir);
            payloadJson ??= string.Empty;
            if (StrictUtf8.GetByteCount(payloadJson) > MaxPayloadBytes) return false;
            byte[] payloadBytes = StrictUtf8.GetBytes(payloadJson);
            byte[] frame = BuildAuthenticatedFrame(schemaVersion, savedUtcTicks, payloadBytes);

            using (var fs = new FileStream(
                tempPath,
                FileMode.Create,
                FileAccess.Write,
                FileShare.None,
                bufferSize: 4096,
                FileOptions.WriteThrough))
            {
                fs.Write(frame, 0, frame.Length);
                fs.Flush(flushToDisk: true);
            }

            // Verify checksum, migrate, and validate domain invariants on isolated DTOs.
            SaveEnvelope Validate(SaveEnvelope envelope) => canRestore(envelope) ? envelope : null;
            if (TryLoadSingle<SaveEnvelope>(tempPath, schemaVersion, Validate, out _) != SaveReadStatus.Loaded)
                throw new InvalidDataException("Staged .tmp save failed read-back SHA-256 verification.");

            // The caller serializes all reads/writes for this slot, including cloud restores.
            var primary = TryLoadSingle<SaveEnvelope>(savePath, schemaVersion, Validate, out _);
            var backup = TryLoadSingle<SaveEnvelope>(backupPath, schemaVersion, Validate, out _);
            if (BlocksReplacement(primary) || BlocksReplacement(backup))
                throw new IOException("Slot is inaccessible or belongs to a newer game version.");

            string rotateTo = primary == SaveReadStatus.Loaded ? backupPath : null;
            SwapWithRetry(tempPath, savePath, rotateTo, primary != SaveReadStatus.NotFound);

            return true;
        }
        catch (Exception ex)
        {
            Debug.LogError($"Atomic save failed for {savePath}: {ex.Message}");
            TryDeleteQuietly(tempPath);
            return false;
        }
    }

    public static SaveReadStatus TryReadWithBackup<T>(
        string savePath,
        int currentSchemaVersion,
        Func<SaveEnvelope, T> deserializeAndMigrate,
        out T result)
    {
        result = default;
        SaveReadStatus primaryStatus = TryLoadSingle(savePath, currentSchemaVersion, deserializeAndMigrate, out result);
        if (primaryStatus == SaveReadStatus.Loaded)
            return SaveReadStatus.Loaded;

        // Do NOT silently serve a stale .bak when the primary file is only temporarily locked.
        if (BlocksReplacement(primaryStatus)) return primaryStatus;

        string backupPath = savePath + ".bak";
        SaveReadStatus backupStatus = TryLoadSingle(backupPath, currentSchemaVersion, deserializeAndMigrate, out result);
        if (backupStatus == SaveReadStatus.Loaded)
        {
            Debug.LogWarning($"Primary save ({primaryStatus}); recovered from {backupPath}.");
            return SaveReadStatus.RecoveredFromBackup;
        }

        if (BlocksReplacement(backupStatus)) return backupStatus;

        return primaryStatus == SaveReadStatus.NotFound ? backupStatus : SaveReadStatus.Corrupt;
    }

    private static bool BlocksReplacement(SaveReadStatus status) =>
        status == SaveReadStatus.FutureSchemaVersion || status == SaveReadStatus.TransientIoError;

    private static byte[] BuildAuthenticatedFrame(int schemaVersion, long savedUtcTicks, byte[] payloadBytes)
    {
        int authenticatedLength = HeaderBytes + payloadBytes.Length;
        byte[] frame = new byte[authenticatedLength + HashBytes];

        using (var ms = new MemoryStream(frame, writable: true))
        using (var bw = new BinaryWriter(ms, Encoding.UTF8, leaveOpen: true))
        {
            bw.Write(FrameMagic);
            bw.Write(schemaVersion);
            bw.Write(savedUtcTicks);
            bw.Write(payloadBytes.Length);
            bw.Write(payloadBytes);
            bw.Flush();
        }

        using (var sha = SHA256.Create())
        {
            byte[] digest = sha.ComputeHash(frame, 0, authenticatedLength);
            Buffer.BlockCopy(digest, 0, frame, authenticatedLength, HashBytes);
        }

        return frame;
    }

    private static SaveReadStatus TryVerifyFrameFile(
        string path,
        int currentSchemaVersion,
        out int schemaVersion,
        out long savedUtcTicks,
        out byte[] payloadBytes)
    {
        schemaVersion = 0;
        savedUtcTicks = 0;
        payloadBytes = null;

        byte[] raw = null;
        for (int attempt = 0; attempt < MaxIoAttempts; attempt++)
        {
            try
            {
                using var fs = new FileStream(path, FileMode.Open, FileAccess.Read, FileShare.Read);
                if (!fs.CanSeek) throw new NotSupportedException("A seekable slot file is required.");
                long length = fs.Length;
                if (length < HeaderBytes + HashBytes || length > (long)HeaderBytes + MaxPayloadBytes + HashBytes)
                    return SaveReadStatus.Corrupt;
                // Check cheap structural fields before allocating a payload-sized buffer.
                byte[] header = new byte[HeaderBytes];
                if (!TryFill(fs, header, 0, HeaderBytes)) return SaveReadStatus.Corrupt;
                using (var hr = new BinaryReader(new MemoryStream(header, writable: false)))
                {
                    if (hr.ReadUInt32() != FrameMagic) return SaveReadStatus.Corrupt;
                    schemaVersion = hr.ReadInt32();
                    savedUtcTicks = hr.ReadInt64();
                    int declared = hr.ReadInt32();
                    if (declared < 0 || declared > MaxPayloadBytes ||
                        length != (long)HeaderBytes + declared + HashBytes) return SaveReadStatus.Corrupt;
                }
                raw = new byte[(int)length];
                Buffer.BlockCopy(header, 0, raw, 0, HeaderBytes);
                if (!TryFill(fs, raw, HeaderBytes, raw.Length - HeaderBytes)) return SaveReadStatus.Corrupt;
                if (fs.ReadByte() != -1) return SaveReadStatus.Corrupt;
                break;
            }
            catch (FileNotFoundException) { return SaveReadStatus.NotFound; }
            catch (DirectoryNotFoundException) { return SaveReadStatus.NotFound; }
            catch (Exception ex) when (IsTransientIo(ex))
            {
                if (attempt == MaxIoAttempts - 1)
                {
                    Debug.LogWarning($"Transient I/O lock reading {path}: {ex.Message}");
                    return SaveReadStatus.TransientIoError;
                }
                Thread.Sleep(25 * (attempt + 1));
            }
        }

        if (raw == null || raw.Length < HeaderBytes + HashBytes)
            return SaveReadStatus.Corrupt;

        int payloadLength = raw.Length - HeaderBytes - HashBytes;
        int authenticatedLength = HeaderBytes + payloadLength;
        using (var sha = SHA256.Create())
        {
            byte[] expected = sha.ComputeHash(raw, 0, authenticatedLength);
            int diff = 0;
            for (int i = 0; i < HashBytes; i++)
                diff |= expected[i] ^ raw[authenticatedLength + i];
            if (diff != 0) return SaveReadStatus.Corrupt;
        }

        // The frame format is stable across schema versions. Trust the version after checksum validation.
        if (schemaVersion > currentSchemaVersion) return SaveReadStatus.FutureSchemaVersion;
        payloadBytes = new byte[payloadLength];
        Buffer.BlockCopy(raw, HeaderBytes, payloadBytes, 0, payloadLength);
        return SaveReadStatus.Loaded;
    }

    private static bool TryFill(Stream stream, byte[] buffer, int offset, int count)
    {
        while (count > 0)
        {
            int read = stream.Read(buffer, offset, count);
            if (read == 0) return false;
            offset += read;
            count -= read;
        }
        return true;
    }

    private static SaveReadStatus TryLoadSingle<T>(string path, int currentSchemaVersion, Func<SaveEnvelope, T> parse, out T result)
    {
        // Parsers signal invalid data by returning null or throwing a format/data exception.
        result = default;
        SaveReadStatus status = TryVerifyFrameFile(path, currentSchemaVersion, out int schemaVersion, out long savedUtcTicks, out byte[] payloadBytes);
        if (status != SaveReadStatus.Loaded) return status;

        try
        {
            var envelope = new SaveEnvelope
            {
                schemaVersion = schemaVersion,
                savedUtcTicks = savedUtcTicks,
                payloadJson = StrictUtf8.GetString(payloadBytes)
            };
            result = parse(envelope);
            return result != null ? SaveReadStatus.Loaded : SaveReadStatus.Corrupt;
        }
        catch (Exception ex) when (ex is InvalidDataException || ex is FormatException || ex is DecoderFallbackException)
        {
            Debug.LogWarning($"Save parse failed for {path}: {ex.Message}");
            return SaveReadStatus.Corrupt;
        }
    }

    private static void SwapWithRetry(string source, string destination, string backupPath, bool replaceExisting)
    {
        for (int attempt = 0; attempt < MaxIoAttempts; attempt++)
        {
            try
            {
                if (replaceExisting)
                    File.Replace(source, destination, backupPath, ignoreMetadataErrors: true);
                else
                    File.Move(source, destination);
                return;
            }
            catch (PlatformNotSupportedException) when (replaceExisting)
            {
                // Recoverable rename sequence for backends that support same-directory moves.
                // A failed step propagates. Do not retry this partially completed sequence.
                if (backupPath != null)
                {
                    File.Delete(backupPath); // The verified primary still exists.
                    File.Move(destination, backupPath);
                }
                else
                {
                    File.Delete(destination); // Corrupt primary; keep any existing backup.
                }
                File.Move(source, destination);
                return;
            }
            catch (Exception ex) when (IsTransientIo(ex) && attempt < MaxIoAttempts - 1)
            {
                Thread.Sleep(25 * (attempt + 1));
            }
        }
    }

    private static bool IsTransientIo(Exception ex) =>
        ex is IOException || ex is UnauthorizedAccessException;

    private static void TryDeleteQuietly(string path)
    {
        try { if (File.Exists(path)) File.Delete(path); } catch { }
    }
}
```

### Non-Blocking Save Execution with Unity 6 Awaitable

Read `Application.persistentDataPath` on the main thread and capture a consistent snapshot. Unity permits the string-based `JsonUtility.ToJson`, `FromJson` and `FromJsonOverwrite` APIs on background threads. For worker serialization, hand off a private, deep-copied plain `[Serializable]` DTO with no `UnityEngine.Object` references and no concurrent access. Keep scene capture and reading `TextAsset.text` on the main thread. Alternatively serialize there once and pass an immutable string or exclusively owned UTF-8 bytes to the worker. Measure capture time on the target device with real saves if the frame budget is tight. Guard background offloading with `#if !UNITY_WEBGL` because `Awaitable.BackgroundThreadAsync()` fails on single-threaded WebGL, and ALWAYS wrap worker-thread execution in `try { ... } finally { await Awaitable.MainThreadAsync(); }` (without passing a potentially canceled token into `finally`) so cancellation never strands callers off the main thread:

```csharp
// Capture path and snapshot bytes/JSON on the main thread before hopping threads.
string path = Path.Combine(Application.persistentDataPath, "slot_01.sav");
long savedUtcTicks = DateTime.UtcNow.Ticks;
string json = JsonUtility.ToJson(snapshot); // Caller supplied a stable plain DTO.

#if !UNITY_WEBGL
bool saved;
try
{
    await Awaitable.BackgroundThreadAsync();
    saved = AtomicSaveStore.WriteAtomic(path, schemaVersion: 2, savedUtcTicks, json, canRestore);
}
finally
{
    // No CancellationToken here: cancellation inside the worker must still return to main thread.
    await Awaitable.MainThreadAsync();
}
#else
bool saved = AtomicSaveStore.WriteAtomic(path, schemaVersion: 2, savedUtcTicks, json, canRestore); // Or chunk across Awaitable.NextFrameAsync()
#endif
```

`canRestore` is the same pure migration and semantic validator used on load. Return false for invalid data; let unexpected implementation faults abort the write and preserve the slot.

See [[Unity 6 CSharp Architecture Assembly Definitions ScriptableObjects DI and Awaitable]]. Queue concurrent autosaves behind a single lock/gate so two saves never race on the same `.tmp` path!

The replacement fallback has a window with no primary. If a valid primary existed, its verified predecessor remains at `.bak` during that window. Test process termination between each rename and the first save on the target backend. A denied `UnauthorizedAccessException` is an access error: surface it after bounded retries. Use a platform save backend when the filesystem cannot provide the required rename or durability guarantees. An unkeyed checksum detects accidental damage.

## 4. Versioned Schema Migration Pipeline

Follow four iron rules so old saves load cleanly across every post-launch patch:
1. **Peek `schemaVersion` first**: Read the lightweight envelope (`schemaVersion`) before parsing the inner payload into the latest struct so renamed or restructured fields do not crash deserialization.
2. **Chain single-step migrators**: Write `MigrateV1ToV2`, `MigrateV2ToV3`, etc., in pure C# inside `Game.Core` rather than one giant `if/else` soup.
3. **Never reuse deleted field names or enum integer values**: Deprecate old enum IDs explicitly and give every persistent entity (items, quests, NPCs) a stable string ID or GUID rather than array index or `EntityId`.
4. **Reject newer future versions safely**: If `save.schemaVersion > CurrentSchemaVersion` (e.g., player rolled back game version or synced a newer cloud save), warn the player and refuse to overwrite instead of silently destroying progress.

Validate relationships across persisted modules before applying any state: for an in-progress transaction, resolve its stable owner, verify that its reservation and phase agree, and reconstruct any deterministic derived resource occupancy from persisted facts. Enumerate legal phase values; independently valid ranges and a valid checksum do not prove a reachable world. Load into a fresh isolated aggregate, reject impossible combinations, then swap complete state. Where practical, compare a restored checkpoint's next commands/ticks and effect counters against an uninterrupted run; include each nonterminal waiting state and retry of a completed transaction. See the executable state ownership example in [[Unity 6 CSharp Architecture Assembly Definitions ScriptableObjects DI and Awaitable]].

Recompute derived access flags, lockouts, and available transitions from the migrated facts plus the matching campaign/rule configuration. Persist the configuration revision if it affects restoration. Test an archived save against the expected legal actions twice, including threshold and mutually exclusive states. Return `FutureSchemaVersion` to the caller before any fallback or quarantine and disable autosave for that slot.

## 5. Cloud Sync (`com.unity.services.cloudsave@3.4`) and Conflict Resolution

When supporting cross-device saves via Unity Gaming Services Cloud Save (`com.unity.services.cloudsave@3.4`, `3.4.2`) or Steam Cloud:
- **Local-first write**: Always finish the local atomic write first so offline players never lose progress, then upload asynchronously.
- **Concurrent devices**: for Unity Cloud Save items, retain the returned write lock with the local base revision. Update the same item with that lock. On conflict, fetch the remote value and fresh lock; keep the local branch and compare against the common base or ask the player. Do not retry unconditionally with a null lock: that bypasses conflict detection. On first creation omit the lock. See [Unity Cloud Save write locks](https://docs.unity.com/en-us/cloud-save/concepts/write-locks).
- **Metadata header**: Store `savedUtcTicks`, `playTimeSeconds`, and `checkpointLabel` alongside every slot so conflict prompts show players real human-readable timestamps and progress rather than guessing "newest system clock wins" (device clocks are frequently wrong!).
- **Size & rate discipline**: Keep Cloud Save keys compact (`< 100 KB` per slot when possible; compress large binary blobs) and sync at safe beats (checkpoint, scene exit, manual save), never inside tight gameplay loops.

See also [[Unity 6 CSharp Architecture Assembly Definitions ScriptableObjects DI and Awaitable]], [[Unity 6 Input System Action Maps Rebinding Prompts and Buffering]], and [[Unity 6 Automated Testing Performance CI Screenshot Regression and Build QA]].

## Common Mistakes

- Calling 3-arg `File.Move(src, dst, overwrite: true)` under Unity 6 default `.NET Standard 2.1`: fails compilation with `CS1501`. Use `File.Replace` (with `ignoreMetadataErrors: true`) when primary exists, else 2-arg `File.Move`.
- Hashing payload bytes alone instead of authenticating `schemaVersion` + `savedUtcTicks` + `payloadLength` + `payloadBytes` together, or rotating a corrupt primary over a healthy `.bak`.
- Falling back to a stale `.bak` on transient `IOException`/`UnauthorizedAccessException` file locks instead of surfacing a retryable transient I/O state.
- Dropping `try/finally { await Awaitable.MainThreadAsync(); }` around `Awaitable.BackgroundThreadAsync()`, stranding callers off the main thread on cancellation.
- Using `readonly` fields or `readonly struct` with `JsonUtility` (silently ignored without throwing; serialize mutable DTOs instead).
- Using `PlayerPrefs` for inventory, quest flags, or world state: hits registry/plist size limits, blocks main thread on save, and cannot perform atomic multi-key swaps.
- Overwriting `save.json` directly with `File.WriteAllText`: a crash during write produces a 0-byte file and wipes player progress permanently.
- Using `File.Replace` across different directories/drives (e.g., `Application.temporaryCachePath` -> `Application.persistentDataPath`): fails on cross-volume moves; always put `.tmp` in the **exact same folder** as the target save file.
- Changing `Project Settings > Player > Company Name` or `Product Name` after shipping a demo or Early Access build: silently moves `Application.persistentDataPath` and makes existing players appear to lose all saves.
- Serializing `EntityId` / `GetInstanceID()` or scene hierarchy sibling indices: breaks immediately when any prefab or scene is edited.
- Shipping schema changes without EditMode regression tests loading frozen `v1`/`v2` fixture JSON files.

## Checklist

- [ ] All save data is modeled as plain C# DTOs using stable string/GUID identifiers (zero `MonoBehaviour` or `EntityId` references).
- [ ] Settings (`settings.json` including input rebinds) are stored separately from campaign progress slots (`slot_XX.json`).
- [ ] Writes use an atomic replacement where supported or a tested recoverable fallback and are `.NET Standard 2.1`-compilable (same-folder `.tmp` + `WriteThrough` + `Flush(true)` + read-back SHA-256 verification of `schemaVersion` + timestamp + length + payload + `File.Replace` when primary exists with `null` backup if primary is corrupt, else 2-arg `File.Move`, bounded `IOException`/`UnauthorizedAccessException` retry) and gated against concurrent autosave races.
- [ ] Load path distinguishes transient I/O locks (`TransientIoError`) from corruption, falls back to `.bak` only on `NotFound`/`Corrupt`, and refuses to overwrite saves from a newer `schemaVersion`.
- [ ] Background saves are guarded by `#if !UNITY_WEBGL` and wrapped in `try { ... } finally { await Awaitable.MainThreadAsync(); }` (without passing a canceled token into `finally`).
- [ ] Every `schemaVersion` bump has a pure C# migrator (`vN -> vN+1`) verified by EditMode tests against committed legacy save fixtures.
- [ ] Storage is abstracted behind `ISaveStorageBackend` when targeting consoles, WebGL IndexedDB, or Cloud Save (`com.unity.services.cloudsave@3.4`) (PC-only indie prototypes may call `AtomicSaveStore` directly until multi-platform needs arise).

## Verified Primary References

- Unity 6 ScriptReference - `Application.persistentDataPath`: https://docs.unity.com/en-us/engine/6000.0/script-reference/unityengine/application/persistentdatapath
- Unity 6 Manual - JSON Serialization (`JsonUtility`): https://docs.unity.com/en-us/engine/6000.0/manual/programming-environment/code-reload-serialization/script-serialization/json-serialization
- Unity 6.6 What's New (`Dictionary` serialization): https://docs.unity3d.com/6000.6/Documentation/Manual/WhatsNewUnity66.html
- Unity Gaming Services Cloud Save Package Manual (`3.4.2`): https://docs.unity3d.com/Packages/com.unity.services.cloudsave@3.4/manual/index.html
- Unity 6000.0 Manual - API compatibility levels for .NET: https://docs.unity.com/en-us/engine/6000.0/manual/programming-environment/overview-of-dot-net-in-unity/dotnet-profile-support
- Unity 6 Manual - Script serialization rules (`readonly` / `readonly struct`): https://docs.unity.com/en-us/engine/6000.0/manual/programming-environment/code-reload-serialization/script-serialization/rules
- Microsoft Learn .NET API - `File.Move` (`System.IO`): https://learn.microsoft.com/en-us/dotnet/api/system.io.file.move?view=net-9.0
- Microsoft Learn .NET API - `File.Replace` (`System.IO`, atomic swap & backup): https://learn.microsoft.com/en-us/dotnet/api/system.io.file.replace?view=net-9.0
- `dotnet/dotnet-api-docs` XML metadata - `System.IO/File.xml`: https://raw.githubusercontent.com/dotnet/dotnet-api-docs/main/xml/System.IO/File.xml
- Microsoft Learn .NET Docs - `System.Text.Json` Overview: https://learn.microsoft.com/en-us/dotnet/standard/serialization/system-text-json/overview
- Microsoft Learn - bounded reads using [FileStream.Length](https://learn.microsoft.com/en-us/dotnet/api/system.io.filestream.length?view=netstandard-2.1).
