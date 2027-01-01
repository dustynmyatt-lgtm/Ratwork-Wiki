---
title: Wristpad and holo HUD
layout: default
parent: Hub and screens
nav_order: 3
---

# Wristpad and cockpit holo HUD

**Short version:** press **R** on foot for the wristpad, **R** in a seat for the holo HUD. On foot the pad always opens. Same Hub once a Core is linked.

## Wristpad

- Craft a **Ratwork Wristpad**: 2 Computers, 1 Display, 2 Small Steel Tubes. Keep it in your inventory.
- Press your pad key (**R** by default). If you're holding a tool, it stows it first. Nothing gets dropped.
- Saving the world, including autosaves, doesn't close your wristpad.
- It locks onto the Core of the grid you're looking at, or reopens to the last one.
- Aim at an assembler, refinery, reactor or battery to open that block's screen.
- The pad shows the same tabs as the Hub, and all of them stay visible. `/ratwork simple` no longer hides any tabs; it just tells you that.
- Inventory targets work here too: pick an item on INV and press **SET TARGET**. Same number pad, same display-only bar as on the Hub. See [Cargo sorting](Cargo-Sorting.md).
- **SAVE TO LOADOUT** on the Build screen fits the pad and the holo, and asks which docked ship to save to. See [Docking, unloading and loadouts](Docking-and-Loadouts.md).
- The wristpad screen and the seated holo screen are brighter, so they stay readable in shadow and at night with dark lighting mods such as *Space Just Got Real*. To adjust this for yourself, see [Screen brightness](Screens-and-LCDs.md#screen-brightness).
- When linked to a base, **OPS > AUTO-MINING** on the wristpad and holo HUD shows **AUTOMINE OPTIONS** and **AUTOMINE FLEET**. See [Base pages](Automining.md#base-pages).

## LINK screen

On foot the pad always opens. If it isn't connected to a Core, you get a **LINK** screen (the corner reads **NO CORE**) instead of NO SIGNAL. It tells you to pick a Core. Every Core you have access to is listed, with distance. **LINK** is on a Core you can reach. A Core you can't reach stays on the list with the reason: antenna off, not broadcasting, damaged, range 0, missing on both sides, or out of range. Tap one and the normal Hub opens. From the Hub you can get back to that list. **OPS > LINK** has **ALL CORES** for the same list.

If the remembered Core is out of local range, the screen can say SIGNAL NOT FOUND above the list. Pick another Core.

![Wristpad LINK screen with no Core linked](images/wristpad-link.png)

*Simulated preview made from the mod's screen layout code. Not an in-game screenshot, so fonts and spacing are close but not exact.*

## Signal

- **LOCAL**: within 25 m of the Core's grid.
- **ANT**: a powered, broadcasting antenna covers the hop. Either ship can be the one whose antenna reaches. Relays and laser hops count. Bars show how good the link is, and you can use a Core on another loaded grid this way. Ratwork does not add its own range cap by default; admins can set one with `/ratwork antennacap`.

If you use **Steady wristpad**, the pad sits higher in your view so it's out of the way of whatever's in front of you, like the seated holo. Same size; the click area moved up with it. The normal (non-steady) pad and the seated holo are unchanged.

## Holo HUD

Sit in a cockpit, flight seat or passenger seat and press your holo key (**R**). The Hub floats in front of you. The mouse drives the cursor, and you can still fly with WASD. Close it with the holo key, Tilde ( ` ), or by getting up.

It uses the ship's own Core, never a docked station's. The seated holo **ROUTE** screen keeps **FLY ROUTE**, **LOOP** and **ASSIST** at the bottom, and the bottom-right text isn't cut off. **OPS > LINK** on the holo is the same Core list as on the wall Hub.

## Pointer

On the wristpad and the seated holo, you get an arrow the same size as the normal game cursor. It is dark orange with a dark outline, so it's easy to see on every theme. The tip is the click point. Placed LCDs just use your crosshair.

If the tip ever looks off on your setup, aim at a screen and type `/ratwork cursor calibrate`. Put the arrow tip on the yellow dot and click. ESC or the same command cancels. `/ratwork cursor up`, `down`, `left` and `right` nudge it in small steps. `/ratwork cursor reset` restores the built-in default. The offset is only visual — clicks still use the real aim point — and it's saved on this computer.

The pad **SETTINGS** page has a Pointer sensitivity row (`-` / `+` / `RESET`). The default is 0.5 (range 0.2–2.0). If you'd already saved a setting, it's kept.

## GPS markers while the pad is up

GPS markers (and Unknown Signal / encounter markers) hide while the pad is raised, so you can actually read it. Your HUD comes back the way it was when you lower the pad. Toolbar and health stay. This is on by default. Toggle it with `/ratwork pad gps on|off`.

## Rebinding keys

- `/ratwork padkey <key>` and `/ratwork holokey <key>`, or Hub **SETTINGS**.
- Not sure what the key is called? `/ratwork padkey list` (and `list 2`) shows every valid name and copies the list to your clipboard. Same for `/ratwork holokey list`.
- Running Grabby Hands? The keys move to ( ' ) and ( \ ) unless you set your own.

## Servers

Admins choose whether the wristpad item is needed at all: `/ratwork wristpad required on|off`. Anyone can type `/ratwork wristpad required` to check.

## See also

- [What's new](Whats-New.md)
- [Touch screens and LCDs](Screens-and-LCDs.md)
- [Control Hub tabs](Control-Hub.md)
- [Chat commands](Commands.md)
- [Troubleshooting](Troubleshooting.md)

[← Back to Home](index.md)
