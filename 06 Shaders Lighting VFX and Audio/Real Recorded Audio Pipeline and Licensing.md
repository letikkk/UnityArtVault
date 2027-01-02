---
title: Real Recorded Audio Pipeline and Licensing
tags: [audio, sfx, licensing, cc0, loudness, lufs, mixer, fmod, wwise, unity6, policy]
status: verified
---

<!-- tldr:start -->
- Match audio sourcing to project policy and genre: never substitute accidental procedural synthesis (`AudioClip.Create`, sine/noise buffers) when a project mandates authentic recorded audio; ship silence plus one warning log until a cleared recording is imported. (Chiptune, synthwave, arcade, and procedural-DSP games may intentionally use synthesis.)
- Audit every library license before import: free BBC Sound Effects use the non-commercial RemArc license (prohibited in commercial games unless licensed via Pro Sound Effects), and Sonniss GDC bans AI/ML training and raw redistribution.
- Target Sony ASWG-R001 and EBU R128 game loudness: `-24 LKFS +/-2 LU` integrated for console/PC and `-18 LKFS +/-2 LU` for mobile/handheld, with `-1.0 dBTP` max true peak (browser/WebGL `itch.io` and loud mobile arcade builds may legitimately target `-18` to `-14 LUFS` to match browser volume).
- Use Unity 6 Audio Random Container for SFX variation, Audio Mixer Send + Duck Volume for sidechain ducking, strict Max Real/Virtual Voices limits, and Unity 6.7 LTS Scriptable Audio Processors / EAF when native audio replaces middleware.
<!-- tldr:end -->

# Real Recorded Audio Pipeline and Licensing

Authentic recorded audio delivers half the immersion of grounded, realistic, or atmospheric games. Thin placeholder beeps make polished 3D scenes feel cheap, while uncleared recordings create immediate legal ship blockers. Conversely, when synthesis IS the aesthetic - such as 8-bit/16-bit chiptune, synthwave/arcade UI, generative audio puzzles, or custom DSP via Unity 6.7 Scriptable Audio Processors - intentional synthesis is valid and should be documented in the project's audio policy.

## 1. Real-Recording Policy (When Project Policy Mandates Recorded Foley)

For projects that mandate authentic recorded audio:
- Forbidden APIs (when project policy bans procedural synthesis): `AudioClip.Create`, hand-filled PCM float arrays, runtime sine/square/white-noise wave generators.
- Valid exceptions (outside strict recorded-only projects): intentional chiptune/retro-electronic soundtracks, synth/arcade UI, generative music/audio puzzles, dynamic DSP via Unity 6.7 Scriptable Audio Processors, or explicitly marked throwaway whitebox prototypes.
- Allowed recorded sources: verified real recordings cleared for commercial use (`CC0 1.0`, `CC BY 4.0`, Sonniss GDC, Pro Sound Effects, or custom field recordings).
- Missing clip fallback: stay silent (never synthesize a placeholder beep), log one concise warning stating the expected clip path, and continue safely.
- Pre-commit audit check:

```bash
grep -rn "AudioClip\.Create" Assets/Scripts/
```

## 2. Recorded Audio Library Licensing Hygiene Matrix

Log every imported clip in `Assets/StreamingAssets/AudioCredits.txt` using the TASL format (`Title | Author | Source URL | License | Edits`).

| Library / License | Commercial Games Allowed | Attribution Required | Critical Traps and Restrictions |
| --- | --- | --- | --- |
| `CC0 1.0` (Public Domain) | Yes | No (still log source in ledger for audit trail) | Safest default; confirm uploader actually owned the source recording |
| `CC BY 4.0` (Freesound, indie packs) | Yes | Yes (mandatory TASL credit in game credits and `AudioCredits.txt`) | Must state edits made; never drop author or license link |
| `CC BY-SA` | Conditional | Yes + Share-Alike obligation | Derivative share-alike terms can complicate proprietary DLC/soundtracks; avoid unless legally vetted |
| Freesound (`CC BY-NC` or legacy `Sampling+`) | **No** | N/A | Inspect every Freesound file individually; reject `CC BY-NC` and `Sampling+` for commercial games |
| Sonniss GDC Game Audio Bundles | Yes (unlimited commercial projects) | No | Strictly prohibits redistributing/reselling raw files as a library and prohibits AI/ML training |
| BBC Sound Effects (Free Rewind Archive) | **NO (RemArc License)** | N/A | **Major legal trap:** Free archive is strictly personal, educational, and research only. Commercial use requires purchasing a commercial sync license via Pro Sound Effects |
| Pro Sound Effects (PSE) | Yes (worldwide commercial sync) | No | Purchased libraries and credit purchases grant perpetual single-user commercial sync; paid SoundQ subscriptions were discontinued on `2024-10-01` (legacy active subscribers received Hybrid Library access); multi-seat requires team license; no raw redistribution |
| Soundly Pro Cloud | Yes (commercial sync per license) | No | Subscription cloud catalog (`250,000+` real studio/field recordings at `96 kHz / 24-bit+`); confirm seat and license terms before shipping; no raw redistribution |
| Epidemic Sound | Conditional (Business/Enterprise for downloadable games) | No | Standard Creator/Pro plans target online video/podcasts, not standalone PC/console games; embedded assets can trigger streamer Content ID claims unless cleared directly with Epidemic Sound |
| BOOM Library / A Sound Effect / Sonniss Store | Yes (per-pack commercial sync) | No | Perpetual single-user/studio licenses bought per pack; no raw redistribution or AI/ML training where restricted; verify seat count and EULA per vendor |

### Automated Agent Sourcing CLI (`_tools/fetch_audio.py`)

Before falling back to silence (and never substituting `AudioClip.Create` synthesis when synthesis is banned), agents can search and download real cleared recordings directly with the stdlib CLI:

```bash
# 1. Keyless search via Openverse (Freesound CC0 by default; add --allow-cc-by for CC BY with credit)
python3 "${UNITY_ART_VAULT:-$HOME/Documents/UnityArtVault}/_tools/fetch_audio.py" search "footstep wet" --json

# 2. Local archive search first (Sonniss GDC / purchased WAV packs / field recordings)
python3 "${UNITY_ART_VAULT:-$HOME/Documents/UnityArtVault}/_tools/fetch_audio.py" search "rain" --local-dir /path/to/SonnissGDC --lossless-only

# 3. Direct Freesound API v2 search (set FREESOUND_API_KEY; add FREESOUND_OAUTH_TOKEN for lossless WAV/AIFF/FLAC originals)
python3 "${UNITY_ART_VAULT:-$HOME/Documents/UnityArtVault}/_tools/fetch_audio.py" search "door creak" --backend freesound --max-duration 5 --json

# 4. Download remote clip (auto-appends TASL row to Assets/StreamingAssets/AudioCredits.txt)
python3 "${UNITY_ART_VAULT:-$HOME/Documents/UnityArtVault}/_tools/fetch_audio.py" download --id "<id>" --backend openverse --out-dir Assets/Audio/SFX --name wood_step

# 5. Import a local WAV from Sonniss GDC or a purchased pack with credits logging
python3 "${UNITY_ART_VAULT:-$HOME/Documents/UnityArtVault}/_tools/fetch_audio.py" download --local-file /path/to/rain.wav --out-dir Assets/Audio/Ambience --license "Sonniss GDC" --source-url "https://gdc.sonniss.com/"
```

Behavior and guardrails:
- Default license filter is `CC0 1.0` only; `--allow-cc-by` enables `CC BY`. `CC BY-NC`, `CC BY-SA`, `CC BY-ND`, `Sampling+`, `RemArc`, and unknown licenses are always blocked.
- Without `FREESOUND_OAUTH_TOKEN`, Openverse/Freesound downloads are real `MP3`/`OGG` previews flagged with `is_preview: true` and an explicit warning to swap in lossless `.wav`/`.aiff` before shipping. Pass `--lossless-only` to enforce original lossless files only (Freesound OAuth2 or local archives).
- Remote downloads enforce `https://`, strip `Authorization` on cross-origin redirects, cap file size (`--max-mb`), reject HTML/JSON error pages, write atomically, and never print API tokens.

### Real Recorded SFX Tools and Sourcing Catalogs

Desktop tools and catalogs for real recorded audio (no synthesis):

| Tool | OS Support | Model / Pricing (checked Dec 2026) | Library & Workflow | Key Caveats |
| --- | --- | --- | --- | --- |
| Soundly | Windows, macOS, Linux (official beta: AppImage, `.deb`, `.rpm`, `.tar.gz`) | Free tier (`3,000+` cloud SFX, up to `10,000` local files) or Pro (`$19.99/mo` monthly, `$14.99/mo` annual, excl. VAT) | `250,000+` Pro cloud SFX (`96 kHz / 24-bit+`), fast local search, drag-and-drop, built-in Freesound search | Linux client is experimental beta; verify VAT and current Pro/team licensing |
| SoundQ (Pro Sound Effects) | Windows, macOS (no native Linux desktop client) | Free desktop app; paid SoundQ cloud subscriptions discontinued `2024-10-01` (buy PSE packs/credits outright) | Connects to `1.2M+` PSE catalog across `650+` categories, unlimited local indexing, built-in Freesound CC0 access; product page also lists `2,000+` free curated SFX | Check current free-library status in-app (Oct 2024 notice retired legacy SoundQ Free/Subscriber cloud plans); web-based SoundQ Studio exists for cues |
| BaseHead | Windows (x64/ARM64), macOS | Free Edition (`$0`, capped `48 kHz / 24-bit` single-file transfers) or perpetual license (`~$129-$449`, no subscription) | High-speed local/server WAV database manager with UCS metadata and direct DAW spotting | Primarily manages your own purchased/recorded libraries; no Linux client |
| Soundminer | Windows, macOS | Paid perpetual tiers (heavyweight post-production pricing, up to `$800+` Pro) | Industry-standard local database, deep UCS metadata, built-in DSP/batch tools, DAW spotting | Overkill and expensive for small indie projects; no Linux client |
| Sononym | Linux, Windows, macOS | Paid perpetual license (30-day trial, no subscription) | Offline local sample browser with acoustic similarity search (spectrum, timbre, pitch, amplitude) and duplicate detection | Manages local files only (no built-in cloud SFX catalog) |

Where teams source the underlying real recordings:
- **Freesound.org** (free community archive, `700,000+` sounds; integrated directly inside Soundly, SoundQ, and Openverse): audit license per clip (`CC0 1.0` or `CC BY 4.0` with TASL credit; reject `CC BY-NC` and `Sampling+`; avoid `CC BY-SA` unless legally vetted).
- **Sonniss GDC Game Audio Bundles** (free annual commercial-grade WAV packs): cumulative `2015-2026` archive exceeds `200 GB`; GDC `2026` adds `7.47 GB` (`347` WAV files; no standalone `2025` bundle). Unlimited commercial projects, no attribution required; strictly bans AI/ML training and raw redistribution.
- **BBC Sound Effects (free Rewind archive)**: **non-commercial RemArc trap**; requires a paid commercial license via Pro Sound Effects before shipping in any paid or ad-monetized game.
- **Epidemic Sound**: `250,000+` SFX and variations (partially partnered with Soundly) widely used for video/YouTube; confirm Business/Enterprise game clearance and streamer Content ID handling before embedding in downloadable builds.
- **Paid perpetual stores**: Pro Sound Effects (`1.2M+` catalog), BOOM Library, A Sound Effect, and the Sonniss marketplace sell owned WAV packs without recurring subscriptions.
- **Custom field recordings**: handheld recorder plus minimal cleanup for unique footsteps, doors, and room tones with clean ownership and zero third-party licensing risk.

Mandatory credits ledger template (`Assets/StreamingAssets/AudioCredits.txt`):

```text
# Audio Credits (Title | Author | Source URL | License | Edits)
# Import lossless .wav / .aiff sources into Assets/; let AudioImporter transcode on build.
rain_autumn_loop.wav | example_author | https://freesound.org/s/... | CC0 1.0 | Trimmed to 42s seamless crossfade, 80Hz high-pass
step_puddle_01.wav   | example_author | https://freesound.org/s/... | CC BY 4.0 | Mono downmix, normalized -3 dBFS
```

## 3. Unity 6 Audio Import Settings Matrix

Pair with official `using-unity` skills `optimize-audio` and `route-audio-to-mixer-groups`.

| Audio Role | Channels | Format | Sample Rate | Load Type | Preload |
| --- | --- | --- | --- | --- | --- |
| Short SFX (< 1 s: footsteps, clicks, impacts) | **Mono** (`Force To Mono = ON` where 2D/stereo width unused) | `Vorbis` (Q 60-80) or `ADPCM` | `22.05 - 44.1 kHz` | `Decompress On Load` (`Load In Background = ON` to avoid main-thread stalls) | ON |
| Medium SFX (1-5 s: doors, glass shatter, zap) | **Mono** (for point 3D spatial) | `Vorbis` (Q 70) | `44.1 kHz` | `Compressed In Memory` (`Load In Background = ON` optional) | ON |
| Long Ambience / Music (> 5 s: rain, wind, drones) | **Stereo** | `Vorbis` (Q 55-75) | `44.1 kHz` | `Streaming` (`Load In Background` has NO effect; `Preload Audio Data` inapplicable) | N/A |
| Dialogue / Voice | **Mono** (3D) or Stereo (phone/narration) | `Vorbis` (Q 65-75) | `24 - 44.1 kHz` | `Streaming` or `Compressed In Memory` | Context-dependent |

Notes on import flags:
- **`Streaming` vs `Load In Background`**: `Streaming` clips already stream asynchronously from disk; `Load In Background` has **NO effect** on `Streaming` clips (and `Preload Audio Data` is inapplicable). Enable `Load In Background = ON` only on `Decompress On Load` or `Compressed In Memory` clips to prevent main-thread loading stalls.
- **`Force To Mono` nuance**: At `Spatial Blend = 1, Spread = 0`, Unity plays both stereo channels from one point (wasting 2x memory, rather than "breaking" panning). When `Spread > 0` or `0 < Spatial Blend < 1`, stereo channels intentionally provide 3D stereo width. Keep in mind `Force To Mono` is a global per-clip import setting across all usages and platforms.
- **Lossless source files**: Store `.wav` (or `.aiff`) source clips inside `Assets/` rather than lossy `.ogg`/`.mp3`, letting Unity's `AudioImporter` transcode to platform Vorbis/ADPCM on build without generational quality loss.

## 4. Unity 6.7 LTS and 6.3 LTS Native Audio Features

### Audio Random Container (Unity 6.3 LTS and 6.7 LTS)
Replace custom random-clip boilerplate scripts with Unity's native `Audio Random Container` asset:
- Assign 3-5 surface or impact recordings (`WetAsphalt`, `PuddleSplash`, `ConcretePlitka`) into the container's Audio Cycle.
- Configure built-in volume and pitch randomization bounds (typical footsteps: pitch `0.94 - 1.06`, volume `0.90 - 1.00`), non-repeating shuffle order, and trigger timing directly in the Inspector, including live tuning in Play Mode.
- Assign the `Audio Random Container` directly to an `AudioSource` resource slot (`Manual` trigger for one-shot footsteps/impacts vs `Automatic` for ambient loops).

### Audio Mixer Routing, Send + Duck Volume, and Voice Limiting
- Route every `AudioSource` through a clean `AudioMixer` bus hierarchy: `Master -> Music, Ambience, SFX, UI, Voice` (verify with `using-unity` `route-audio-to-mixer-groups`).
- Expose bus volume parameters (`MasterVol`, `MusicVol`, `SfxVol`) mapped using the finite-checked conversion below.
- Implement sidechain ducking without custom scripts: add a `Send` effect on `Voice` (or heavy explosion SFX) targeting a `Duck Volume` effect on `Music` and `Ambience`. Typical dialogue ducking: `-4 to -8 dB` reduction, `Attack 20 - 50 ms`, `Release 250 - 500 ms`.
- Configure `Edit > Project Settings > Audio` voice budgets deliberately:
  - `Max Real Voices`: active hardware/DSP mixing channels (`32` mobile, `48 - 64` PC/console).
  - `Max Virtual Voices`: tracked silent/distant sources (`128 - 512`), promoted dynamically by audibility and `AudioSource.priority` (`0` = highest for player/dialogue, `128` default, `200+` distant ambience).
  - Enable `Virtualize Effects` on non-critical 3D sources so distant effects stop burning DSP CPU.

### One-shot voices and managed loops

Build a routing table keyed by every active `MixerBus` enum value. During initialization reject duplicate keys, missing mixer groups, empty one-shot pools on buses that accept one-shots, and voices assigned to more than one owner. A loop-only bus still needs a group and a declared allocation policy. Assign group, gain, priority and spatial settings while its voice is idle. Set `AudioSource.resource` from a Unity 6 `AudioResource` (an `AudioClip` or an authored `AudioRandomContainer`) and call `Play()` to start one controllable voice.

On a one-shot request, scan the bus's preallocated voices for the first idle, unreserved source. `!source.isPlaying` also matches a paused source; track paused and scheduled leases explicitly. If all are busy, apply the bus policy: drop the incoming cue or steal the oldest eligible active voice using its start sequence. Stop that voice, replace its settings and resource, advance its generation, then play. A stale completion or stop handle must match the current generation before touching the slot.

Keep sustained beds, machine hums, and continuous signal blends on dedicated **managed loop handles** outside the stealable one-shot pool. A handle owns its source, routing, fade target and generation until stopped. Crossfade two owned voices when the outgoing tail must outlive the incoming start. Releasing a scene stops its loops and clears its leases; restarting an existing keyed loop updates its parameters without stacking another copy. Test saturation, paused voices, repeated starts, interrupted fades and scene teardown.

```csharp
private static float LinearToDecibels(float linear)
{
    const float floorDb = -80f;
    if (!float.IsFinite(linear) || linear <= 0f) return floorDb;
    return Mathf.Max(floorDb, 20f * Mathf.Log10(Mathf.Min(linear, 1f)));
}
```

This example maps a normalized volume setting to a finite mixer value. Apply preferences in `Start()` or later and check the return value of `AudioMixer.SetFloat` (missing exposed parameter or an edit in progress can return false).

### Unity 6.7 LTS Scriptable Audio Pipeline and EAF
- Unity 6.7 LTS introduces **Scriptable Audio Processors** (author custom C# DSP effects directly inside the native audio pipeline), **Enhanced Audio Foundation (EAF)** for asynchronous low-latency audio device handling, and a **Quad+ Ambisonic Decoder**.
- Projects remaining on Unity 6.3 LTS use the standard `AudioMixer` + `Audio Random Container` pipeline (or external middleware for complex adaptive DSP).

## 5. Loudness Standards (Sony ASWG-R001 and EBU R128)

For PC and console titles, follow Sony ASWG-R001 (ITU-R BS.1770) and EBU R128 rather than music-streaming loudness. Browser/WebGL (`itch.io`) and loud mobile arcade builds may legitimately target `-18` to `-14 LUFS` so they match surrounding browser media volume:

| Platform / Playback Environment | Integrated Loudness Target | Measurement Window | True Peak Ceiling |
| --- | --- | --- | --- |
| Console and PC (TV / living room / headphones) | `-24 LKFS +/-2 LU` (EBU R128: `-23 LUFS`) | Representative `>= 30 min` gameplay capture | `<= -1.0 dBTP` (or `-2.0 dBTP` conservative) |
| Handheld and Mobile (noisy environments) | `-18 LKFS +/-2 LU` | Representative gameplay session | `<= -1.0 dBTP` |
| WebGL / Browser (`itch.io`) / Loud Mobile Arcade | `-18` to `-14 LUFS` (optional) | Representative gameplay session | `<= -1.0 dBTP` |

- Place a True Peak limiter capped at `-1.0 dBTP` on the `Master` bus to prevent inter-sample DAC clipping.
- Keep continuous stereo rain/wind beds lower (`-30 to -26 LUFS` relative, roughly `-18 to -14 dB` under lead dialogue/SFX) and apply a subtle indoor low-pass (`~4.5 kHz`) when entering shelter.

## 6. Native Unity Audio vs FMOD Studio vs Audiokinetic Wwise

| Criterion | Unity 6 Native Audio | FMOD Studio | Audiokinetic Wwise |
| --- | --- | --- | --- |
| Best Fit | Solo/small indies, clean SFX/ambience, projects avoiding third-party C++ SDKs | Sound-designer-led indies/AA needing live mixing, adaptive music, and low setup friction | Large AA/AAA audio teams needing complex interactive states, RTPC graphs, profiling, and spatial acoustics |
| Verified Indie Licensing | Included in Unity | **Free Indie** requires BOTH project dev budget `< $600k USD` AND developer annual gross revenue/funding `< $200k USD` (registration + attribution required; check `fmod.com/licensing` for commercial tiers above either cap) | **Free Indie Plan**: `< $250K USD` production budget, **unlimited media assets**, `0%` royalty (the 200-asset cap applies only to the unregistered non-commercial Free Trial). Paid commercial per-title, per-platform tiers: **Pro** (`<= $2M`): `$8,000` first / `$4,000` extra; **Premium** (`> $2M`): `$25,000` first / `$17,000` extra; **Platinum** (`> $2M`, plug-ins + 12-mo DLC): `$45,000` first / `$23,000` extra |
| Unity 6 Workflow | Audio Random Container, Mixer Duck Volume, 6.7 Scriptable Audio Processors/EAF | Native Unity 6 plugin (**FMOD Studio `2.03.x` stable production line**; **`2.04`**, launched `2026-09-29`, is Early Access), live profiler, built-in LUFS/True Peak meters | Verified Unity integration, Loudness Meter view, bank streaming (see upstream `tools-unity-wwise` for C# event/bank patterns) |
| Memory / Build Overhead | Lowest (built-in engine code only) | Moderate native DSP + bank memory management | Higher runtime footprint and bank pipeline setup; strict `UnloadBank` hygiene required |

## 7. Unity 6 Runtime Audio Pitfalls and Mix Clarity

1. **Mixer initialization order**: Unity advises against calling `AudioMixer.SetFloat` in `MonoBehaviour.Awake()`, `MonoBehaviour.OnEnable()`, or `RuntimeInitializeLoadType.AfterSceneLoad`. These calls can produce unexpected results during initialization. Load persisted volume preferences in `Awake()`, then call `AudioMixer.SetFloat` in `Start()` or later.
2. **Never mutate `.pitch` or `.outputAudioMixerGroup` on a shared playing `AudioSource`**: `AudioSource.PlayOneShot(clip, volumeScale)` overlaps voices with no per-shot pitch or mixer-group argument. Changing `.pitch` dynamically bends every already-ringing tail on that `AudioSource`, and changing `.outputAudioMixerGroup` reroutes the entire component bus. Maintain a small pool of dedicated `AudioSource` voices per `AudioMixerGroup` so per-shot pitch jitter and bus routing never corrupt active tails.
3. **`AudioRandomContainer` ignores `AudioSource.pitch`**: when `AudioSource.resource` holds an `AudioRandomContainer` instead of an `AudioClip`, `AudioSource.pitch` is ignored (and assigning values outside `0.0001` to `3.0` logs a warning because pause/reverse playback via pitch is unsupported). Author pitch randomization inside the container asset itself.
4. **4-band frequency separation for VOIP and hazard clarity**: human voice intelligibility concentrates in `300 Hz - 3 kHz`, with consonant articulation near `3 - 4 kHz`. Separate mix energy into four intentional bands instead of raising master loudness:
   - **Sub / low rumble (`< ~250 Hz`)**: environmental weight, engines, and distant thunder; high-pass non-bass clutter so low-mids stay clean.
   - **Voice pocket (`300 Hz - 3 kHz`)**: reserve for VOIP, dialogue, and callouts; route Voice `Send` into `AudioMixer` `Duck Volume` on Music/SFX buses and apply `Audio Param EQ Effect` (`20 Hz - 22,000 Hz`, `0.20 - 5.00` octave bandwidth) to notch competing mid-range beds during active voice traffic.
   - **Consonant articulation (`3 - 4 kHz`)**: keep continuous ambience and heavy SFX beds recessed here so speech stays intelligible over chaos.
   - **Alert transients (`> 4 kHz`)**: give urgent hazards and pings distinct rhythmic or upper-frequency signatures, backed by independent Speech/Effects/Music volume sliders and visual cue redundancy per Game Accessibility Guidelines.

## Common Mistakes

- Calling `AudioMixer.SetFloat` in `Awake()`, `OnEnable()`, or `AfterSceneLoad`: initialization can produce unexpected results; defer to `Start()`.
- Reusing one `AudioSource` for overlapping `PlayOneShot` calls while mutating `.pitch` or `.outputAudioMixerGroup`: bends or reroutes ringing tails (and `AudioSource.pitch` is ignored on `AudioRandomContainer`).

- Shipping free BBC Sound Effects clips from the BBC Rewind archive in a paid or ad-monetized game: violates the non-commercial RemArc license.
- Mastering a PC or console living-room game to `-14 LUFS`: crushes dynamic range, fatigues players, and fails console loudness expectations (`-24 LKFS +/-2 LU`; reserve `-18` to `-14 LUFS` for browser/WebGL or loud mobile arcade builds).
- Leaving a 4-minute rain loop on `Decompress On Load`: inflates RAM by 40+ MB for one background track. Always use `Streaming` (and do not rely on `Load In Background`, which has no effect on `Streaming` clips).
- Importing stereo point-3D footsteps when `Spread = 0`: wastes 2x memory (use `Force To Mono` unless you intentionally use `Spread > 0` for stereo width, and remember `Force To Mono` applies globally to that clip).
- Leaving dead silence at the start of footstep `.wav` source clips (or importing lossy `.ogg`/`.mp3` sources into `Assets/`): introduces audible heel-strike latency and generational re-encoding loss. Trim tightly to the transient.
- Letting 80 simultaneous gunshots or rain splashes fight over `Max Real Voices = 32` without setting `AudioSource.priority`: drops dialogue or player footsteps randomly.

## Checklist

- [ ] Zero `AudioClip.Create` procedural synthesis when project policy forbids it.
- [ ] Every imported clip logged in `StreamingAssets/AudioCredits.txt` with cleared commercial license (zero BBC RemArc, zero Freesound `CC BY-NC`/`Sampling+`, Sonniss AI/resale rules respected).
- [ ] 3D spatial clips forced to Mono, trimmed to transient, and configured with duration-matched `Load Type`.
- [ ] All `AudioSource` components routed through `AudioMixer` groups (`using-unity` `route-audio-to-mixer-groups`), with `Send` + `Duck Volume` configured for dialogue clarity.
- [ ] Repeated SFX banks authored with Unity 6 `Audio Random Container` (3-5 variations, non-repeat pitch/volume jitter).
- [ ] `Max Real Voices`, `Max Virtual Voices`, and `Priority` tiers configured in Project Settings > Audio.
- [ ] Integrated gameplay mix verified against `-24 LKFS +/-2 LU` (PC/Console) or `-18 LKFS +/-2 LU` (Mobile) with `-1.0 dBTP` true peak ceiling.

## Verified Primary References

- Unity 6.7 LTS and 6.3 LTS Audio Random Container Manual: https://docs.unity.com/en-us/engine/6000.7/manual/audio/random-container/fundamentals and https://docs.unity.com/en-us/engine/6000.3/manual/audio/random-container/fundamentals
- Unity 6.7 LTS and 6.3 LTS Audio Mixer Inspector (Send and Duck Volume): https://docs.unity.com/en-us/engine/6000.7/manual/audio/mixer/inspectors and https://docs.unity.com/en-us/engine/6000.3/manual/audio/mixer/inspectors
- Unity 6.7 LTS and 6.3 LTS Audio Manager (Max Real and Virtual Voices): https://docs.unity.com/en-us/engine/6000.7/manual/unity-editor/editor-settings-reference/comp-manager-group/class-audio-manager and https://docs.unity.com/en-us/engine/6000.3/manual/unity-editor/editor-settings-reference/comp-manager-group/class-audio-manager
- Unity 6.7 LTS Release Notes (Scriptable Audio Processors, EAF, Ambisonic Decoder): https://docs.unity3d.com/6000.7/Documentation/Manual/WhatsNewUnity67.html
- Sony ASWG-R001 Loudness Specification (v1.2, reference only): https://github.com/Sony-ASWG/Loudness
- Sonniss GDC Game Audio Bundles: https://gdc.sonniss.com/
- Openverse Audio API: https://api.openverse.org/v1/audio/
- Soundly: https://getsoundly.com/
- Pro Sound Effects SoundQ: https://www.prosoundeffects.com/soundq
- BaseHead: https://baseheadinc.com/
- Soundminer: https://www.soundminer.com/
- Sononym: https://www.sononym.net/
- Epidemic Sound: https://www.epidemicsound.com/
- BOOM Library: https://www.boomlibrary.com/
- A Sound Effect: https://www.asoundeffect.com/
- BBC Sound Effects FAQs (RemArc Non-Commercial Terms): https://sound-effects.bbcrewind.co.uk/faqs
- Pro Sound Effects BBC Commercial Licensing Guide: https://blog.prosoundeffects.com/how-to-license-bbc-sound-effects-to-use-in-your-commercial-productions
- Freesound Terms of Use: https://freesound.org/help/tos_web/
- FMOD Studio Licensing and Unity Integration Docs (`2.03.x` stable production line; `2.04` Early Access launched `2026-09-29`): https://www.fmod.com/licensing , https://www.fmod.com/docs/2.03/unity/welcome.html , and https://www.fmod.com/docs/2.04/unity/welcome.html
- Unity 6000.0 ScriptReference - `AudioMixer.SetFloat`, `AudioSource.PlayOneShot`, `AudioSource.pitch`, `AudioSource.outputAudioMixerGroup`: https://docs.unity.com/en-us/engine/6000.0/script-reference/unityengine/audio/audiomixer/setfloat , https://docs.unity.com/en-us/engine/6000.0/script-reference/unityengine/audiosource/playoneshot , https://docs.unity.com/en-us/engine/6000.0/script-reference/unityengine/audiosource/pitch , and https://docs.unity.com/en-us/engine/6000.0/script-reference/unityengine/audiosource/outputaudiomixergroup
- Unity 6000.0 Manual - Audio Param EQ Effect: https://docs.unity.com/en-us/engine/6000.0/manual/audio/reference/effects/class-audio-param-eqeffect
- Game Accessibility Guidelines - Separate volume controls and audio-to-visual replication: https://gameaccessibilityguidelines.com/provide-separate-volume-controls-or-mutes-for-effects-speech-and-background-music/ and https://gameaccessibilityguidelines.com/ensure-that-all-important-supplementary-information-eg-the-direction-you-are-being-shot-from-conveyed-by-audio-is-replicated-in-text-visuals/
- Audiokinetic Wwise Pricing and Loudness Metering Docs (2025.1.3): https://www.audiokinetic.com/en/wwise/pricing/ and https://www.audiokinetic.com/library/2025.1.3_9037/?source=Help&id=monitoring_signal_level

**Related production guides** · [[Environmental Audio and Soundscapes]] · [[Silence and Emotional Sound Design]]
- Unity [AudioResource](https://docs.unity.com/en-us/engine/6000.0/script-reference/unityengine/audio/audioresource), [AudioSource.resource](https://docs.unity.com/en-us/engine/6000.0/script-reference/unityengine/audiosource/resource), [isPlaying](https://docs.unity.com/en-us/engine/6000.0/script-reference/unityengine/audiosource/isplaying), and [SetFloat](https://docs.unity.com/en-us/engine/6000.0/script-reference/unityengine/audio/audiomixer/setfloat); Microsoft [Single.IsFinite](https://learn.microsoft.com/en-us/dotnet/api/system.single.isfinite?view=netstandard-2.1).
