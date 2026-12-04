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
- It locks onto the Core of the grid you're looking at, or reopens to the last one.
- Aim at an assembler, refinery, reactor or battery to open that block's screen.
- The pad shows the same tabs as the Hub, and all of them stay visible. `/ratwork simple` no longer hides any tabs; it just tells you that.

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

It uses the ship's own Core, never a docked station's. **OPS > LINK** on the holo is the same Core list as on the wall Hub.

## Rebinding keys

- `/ratwork padkey <key>` and `/ratwork holokey <key>`, or Hub **SETTINGS**.
- Not sure what the key is called? `/ratwork padkey list` (and `list 2`) shows every valid name and copies the list to your clipboard. Same for `/ratwork holokey list`.
- Running Grabby Hands? The keys move to ( ' ) and ( \ ) unless you set your own.

## Servers

Admins choose whether the wristpad item is needed at all: `/ratwork wristpad required on|off`. Anyone can type `/ratwork wristpad required` to check.

## See also

- [Control Hub tabs](Control-Hub.md)
- [Chat commands](Commands.md)
- [Troubleshooting](Troubleshooting.md)

[← Back to Home](index.md)
