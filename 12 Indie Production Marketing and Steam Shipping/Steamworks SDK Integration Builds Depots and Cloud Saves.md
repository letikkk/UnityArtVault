---
title: Steamworks SDK Integration Builds Depots and Cloud Saves
tags: [steam, steamworks, steampipe, depots, vdf, steam-cloud, auto-cloud, achievements, steam-input, steam-deck, стим, депоты, облачные, сохранения, ачивки]
status: verified
---

<!-- tldr:start -->
- Upload builds through SteamPipe (`ContentBuilder` / `steamcmd`) using version-controlled `app_build_<AppID>.vdf` and `depot_build_<DepotID>.vdf` scripts split cleanly by OS/architecture/language/DLC depots; never store Steam passwords or Guard tokens in Git.
- Choose Steam Auto-Cloud (web-configured folder/pattern sync, zero SDK code) for straightforward save folders, or `ISteamRemoteStorage` for explicit programmatic sync and quota control; pair either option with atomic local saves and schema versioning.
- Implement `ISteamUserStats` achievements safely across online/offline sessions, route controller glyphs cleanly via Steam Input (or consistent Input System bindings), and validate Steam Deck criteria (`1280x800`/`1280x720`, >= 9 px minimum text with 12 px+ recommended, out-of-the-box playable FPS, virtual keyboard for text fields, no mouse-only launchers).
<!-- tldr:end -->

# Steamworks SDK Integration Builds Depots and Cloud Saves

Storefront marketing brings wishlists, but broken SteamPipe uploads, corrupted cloud saves, missing offline achievements, or failed Steam Deck reviews trigger refunds and bad reviews on launch day. This guide covers the core technical Steamworks integration workflow documented on `partner.steamgames.com`.

## 1. SteamPipe, Depots, and `.vdf` Build Scripts

SteamPipe is Valve's build delivery system (`steamcmd` inside the Steamworks SDK `ContentBuilder` folder). Organize content logically into Depots:
- Separate depots per OS (`Windows`, `macOS`, `Linux`), optional architecture, heavy language voice packs, or DLC.
- Exclude debug artifacts, `.pdb` symbols (unless intentionally archived separately), temporary `QA/` captures, and unused editor output from shipped depots via `FileExclusion`.

Minimum script layout (keep credentials out of source control):
- `app_build_<AppID>.vdf`: declares `AppID`, build description, `ContentRoot`, `BuildOutput`, optional `SetLive` target branch (use a private staging/beta branch first, never push unverified builds straight to `default`), and the list of included `DepotID` scripts.
- `depot_build_<DepotID>.vdf`: declares `DepotID`, `ContentRoot`, `FileMapping` (`LocalPath`, `DepotPath`, `recursive`), and `FileExclusion` rules.

Branch discipline:
- Maintain at least `default` (public), `staging` (release candidate verification), and `playtest` or `internal` (daily/QA builds).
- Smoke-test the actual **downloaded Steam depot build** on a clean machine or VM (not just your local Unity `Builds/` folder) to catch missing redistributables, wrong launch executable paths, or case-sensitivity bugs on Linux/SteamOS.

## 2. Steam Cloud: Auto-Cloud vs `ISteamRemoteStorage`

| Option | When to Use | Implementation |
| --- | --- | --- |
| Steam Auto-Cloud | Standard local save directory with atomic files | Configured on `partner.steamgames.com` via root path + file pattern rules; zero API code |
| `ISteamRemoteStorage` | Fine-grained cloud quota, per-file control, or custom conflict/sync UI | Programmatic read/write/quota calls inside game code |

Save hygiene rules:
- Write saves atomically (write temp file, flush, replace target) before letting Auto-Cloud sync them; never leave half-written JSON during quit or crash.
- Separate **machine-local hardware settings** (resolution, monitor index, graphics preset, audio output device) from **cloud-synced progression/profile data**, so launching on Steam Deck (`1280x800`) never overwrites a desktop `2560x1440` config.
- Follow versioned schema migrations from [[Production Save Systems Versioned Schemas Atomic Writes and Cloud Sync]].

## 3. Achievements and Stats (`ISteamUserStats`)

- Define API names cleanly in the Steamworks backend and keep a single typed constant map in C# (avoid typos across scattered strings).
- Call `SetAchievement` followed by `StoreStats` at meaningful commit checkpoints; handle offline play gracefully (Steam caches unlocks locally and syncs on reconnect).
- Never unlock achievements on every frame or inside noisy update loops; check cached unlocked state and make triggers idempotent.
- Note: achievements are NOT a mandatory gate for Steam Deck Verified status, though broken offline handling creates player complaints.

## 4. Steam Input and Controller Glyphs

- Steam Input abstracts Xbox, PlayStation, Switch Pro, generic gamepads, and custom Steam Controller/Deck layouts through Valve's overlay.
- If using Unity Input System directly with Steam Input off/pass-through, test Xbox, DualSense, and Steam Deck layouts plus live hot-plugging and glyph switching.
- Never show keyboard/mouse glyphs (`Press E`) when the player is actively holding a controller or Steam Deck.

## 5. Steam Deck Compatibility Review Checklist

Based on Valve's `partner.steamgames.com/doc/steamdeck/compat` review criteria:
1. **Input**: full controller support with default bindings (no manual mapping required), matching on-screen glyphs, and automatic Steam on-screen virtual keyboard trigger for text entry fields.
2. **Display and legibility**: native `1280x800` (preferred) or `1280x720` support, default graphics profile running stably (`>= 30 FPS` baseline at 800p out of the box), and crisp text legibility (Valve's hard minimum is `9 px` character height at `1280x800`; target `12 px+` for comfortable reading).
3. **Seamlessness**: zero compatibility/runtime warnings on launch, and any pre-game launcher must be fully controller-navigable.
4. **System/Proton**: game binaries, middleware, and any anti-cheat must run cleanly under Proton/SteamOS.

Verify UI legibility and Steam Input early in vertical slice testing, not the week before release. For storefront positioning, capsules, Next Fest, and pricing strategy, see [[Steam Store Page Capsules Next Fest and Indie Marketing]] and [[Indie Business Publishers Self-Publishing and Pricing]].

## Checklist

- [ ] `app_build_<AppID>.vdf` and `depot_build_<DepotID>.vdf` tested on a `staging` branch and downloaded cleanly via Steam.
- [ ] Zero passwords, API secrets, or Steam Guard tokens committed to Git or depots.
- [ ] Machine-local graphics/display config excluded from Steam Cloud / Auto-Cloud sync.
- [ ] `ISteamUserStats` achievement calls tested online, offline, and on reconnect (idempotent, no spam).
- [ ] Steam Deck check passed: `1280x800`, default playable FPS, `>= 12 px` readable UI, controller glyphs, virtual keyboard, and clean Proton launch.

## Verified Primary References

- Valve Steamworks Partner Docs - SteamPipe and Depots: https://partner.steamgames.com/doc/sdk/uploading
- Valve Steamworks Partner Docs - Steam Cloud / Auto-Cloud / `ISteamRemoteStorage`: https://partner.steamgames.com/doc/features/cloud
- Valve Steamworks Partner Docs - Steam Input: https://partner.steamgames.com/doc/features/steam_controller
- Valve Steamworks Partner Docs - Steam Deck Compatibility: https://partner.steamgames.com/doc/steamdeck/compat
- Valve Steamworks Partner Docs - Stats and Achievements (`ISteamUserStats`): https://partner.steamgames.com/doc/features/achievements
- UnityArtVault note [[Production Save Systems Versioned Schemas Atomic Writes and Cloud Sync]]
- UnityArtVault note [[Steam Store Page Capsules Next Fest and Indie Marketing]]
