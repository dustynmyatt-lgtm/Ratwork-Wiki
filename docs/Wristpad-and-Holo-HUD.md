---
title: Wristpad and holo HUD
layout: default
parent: Hub and screens
nav_order: 3
---

# Wristpad and cockpit holo HUD

**Short version:** press **R** on foot for the wristpad, **R** in a seat for the holo HUD. Same Hub either way.

## Wristpad

- Craft a **Ratwork Wristpad**: 2 Computers, 1 Display, 2 Small Steel Tubes. Keep it in your inventory.
- Press your pad key (**R** by default). If you're holding a tool, it stows it first. Nothing gets dropped.
- It locks onto the Core of the grid you're looking at, or reopens to the last one.
- Aim at an assembler, refinery, reactor or battery to open that block's screen.

## Signal

- **LOCAL**: within 25 m of the Core's grid.
- **ANT**: through a powered, broadcasting antenna on the Core's construct. Bars show how good it is. Radio and laser relays count, and you can use a Core on another loaded grid this way. Ratwork does not add its own range cap by default; admins can set one with `/ratwork antennacap`.
- Nothing? You'll see SIGNAL NOT FOUND.

If you use **Steady wristpad**, the pad sits higher in your view so it's out of the way of whatever's in front of you, like the seated holo. Same size; the click area moved up with it. The normal (non-steady) pad and the seated holo are unchanged.

## Holo HUD

Sit in a cockpit, flight seat or passenger seat and press your holo key (**R**). The Hub floats in front of you. The mouse drives the cursor, and you can still fly with WASD. Close it with the holo key, Tilde ( ` ), or by getting up.

It uses the ship's own Core, never a docked station's.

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
