---
title: Diegetic Computers, Operating Systems and Interactive Devices
tags: [diegetic, computer, operating-system, desktop, terminal, device, компьютер, ос, программа, терминал, файл]
status: local-guidance
---

<!-- tldr:start -->
- Give the player the meaningful verbs of an in-world device. When a task involves a computer, let the player open the app, select the file, and trigger the action directly.
- Store device state outside the UI window. Verify stepping away, returning, failure recovery, repeat actions, save/load parity, and real world consequences.
- Match OS and device chrome to the setting's era; add CRT/scanline/flicker OFF toggles only when the device or scene uses retro display effects.
<!-- tldr:end -->

# Diegetic Computers, Operating Systems and Interactive Devices

## Device Scope

Start by writing down the player's task, the information available on the device, and the stakes or risk. A single toggle needs only a switch panel with a clear indicator. An investigation or simulation justifies a desktop, windows, email, file manager, and activity log. Ship one end-to-end interactive flow before adding secondary apps. Decorative windows should never look clickable if they do nothing.

Match the hardware and OS visual language strictly to the game's setting and era. Retro settings may call for 1980s monochrome CRT terminals or 2000s beveled Windows XP / Windows 2000 Classic chrome and keypad LCD phones; modern or futuristic settings should use contemporary flat/mobile interfaces or sci-fi holo-slates. Do not force retro chrome or CRT shaders onto settings that do not call for them, and provide an OFF toggle whenever screen-space CRT, scanline, or flicker effects are active.

## Desktop Walkthrough

1. The player sits at the PC. The screen, exit control, and current focus target are immediately visible. Mouse cursor or gamepad navigation drives the desktop. The input that opens the PC must not immediately click the first icon underneath.
2. An email specifies a record ID and timestamp. Inside the archive app, the player browses to a folder and compares previews of two files. Wrong selections remain reversible before confirmation.
3. Clicking Download starts a single operation keyed by file ID. Status shows the target destination and progress. A full disk or denied permission prints a specific reason and leaves an obvious exit path.
4. The player can step away. If the design lets background tasks run, progress lives inside the device state rather than the window widget. Returning displays the current status. Power loss follows an explicit resume or restart rule.
5. The finished file lands on the target storage medium. A second terminal inspects the actual medium contents. Merely opening a window never completes the objective.

## Interaction Patterns

| Device | Player Decision | Feedback |
| --- | --- | --- |
| Phone | Answer now or read the message later | Unread state persists until opened |
| Command terminal | Choose a command and argument | History, syntax hint, recoverable error. Game commands only |
| Security cameras | Switch channels and spot motion | Channel ID, frame timestamp, explicit signal-loss state |
| Equipment panel | Restore power and open the airlock | Switch, indicator lamp, and door stay synced even on failure |

## Focus and Persistence

Walk through entry, window switching, focus loss, cancel, and exit with both mouse and gamepad. The first Back/Cancel press closes the top-most dialog; the next returns the player to world control. Check legibility at real camera distance and with retro display effects turned off. Offer camera zoom and text scaling if needed.

Save midway through a download. Reload, reopen the same app, and request the same file again. Confirm the operation resumes or restarts per the design rule, only one reward instance is created, and camera control returns cleanly after exit.

See [[UI Art Direction, Reference Analysis and Visual Fidelity]] and [[Interaction Depth and Systemic Object Design]].
