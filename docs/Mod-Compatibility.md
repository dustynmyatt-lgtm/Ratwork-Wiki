---
title: Mod compatibility
layout: default
parent: Admin and servers
nav_order: 3
---

# Mod compatibility

**Short version:** nothing else is required. Optional mods are detected automatically.

| Mod | What Ratwork does with it |
|---|---|
| **Touch Screen API** | Optional. Ratwork uses its own Rat Tap engine by default, so this is not required. Keep it subscribed if another mod needs it, or if you want `/ratwork touch engine tap`. |
| **Defense Shields** | DEF > SHIELDS console. |
| **Nerd's Shield Framework** packs | DEF > ADDL SHIELDS. |
| **Nanobot Build and Repair** | PROD > BaR page, can feed autocraft. |
| **Nanobot Drill and Fill** | PROD > DnF page. |
| **WeaponCore** | On/off only. Energy weapons are handled correctly on the defense and weapons screens (fixed in 3.0.1; extended in 3.0.4). |
| **Grabby Hands** | Pad/holo keys move to ( ' ) and ( \ ). |
| **Ratwork lasers** | Their own pages, and Combat Lasers hook into Defense. The Logistics turret line-of-sight toggle does not apply to Combat Lasers. |
| **VCZ Elevator Remastered** | Ratwork leaves those elevator doors alone so they don't crash the server. Auto doors still work on the game's own doors. |
| **Pipelines And Powerlines** | Optional **Linked power (Pipelines)** (off by default): grids linked by a Dataline count in POWER. See [Power](Power.md). |
| **WobblyHive, WobblyPrinter, WobblyHangar, WobblyVector** | Their menus keep control of left-clicks while they are open. See [Controls shared with other mods](#controls-shared-with-other-mods). |
| **AMP** | Pairs well if you want mining drones. |

Modded items show up in sorting and autocraft automatically.

As of 3.0.4, WeaponCore weapons whose magazine WeaponCore reports as **Energy** are recognized as power-only weapons and aren't flagged as missing ammo, whatever the ammunition itself is called.

Energy weapons from other mods that use a virtual energy charge bigger than the weapon's own inventory (for example **Halcyon Arc Systems: Energy Weapons**) are no longer flagged as missing ammunition, and Ratwork no longer tries to stock them with ammo.

Only one copy of Ratwork runs. A second copy stays idle.

## Controls shared with other mods

While you use a Ratwork screen, Ratwork blocks some game controls so you don't fire or act behind the screen. When you finish, Ratwork releases only the controls it blocked itself. If another mod has blocked a control, such as left-click, use or the terminal key, Ratwork leaves that block in place. This applies to the host and to multiplayer clients.

From 3.0.10, Ratwork also keeps re-applying its own click and use blocks while you aim at a Ratwork screen. If another mod releases the same control, touch on Ratwork screens (including AQD Banner LCDs) keeps working, and Ratwork still doesn't release controls blocked by other mods.

If clicks in another mod's menu close it when your hands are empty, make sure you are on Ratwork Logistics 3.0.9 or later.

## See also

- [What's new](Whats-New.md)
- [Defense](Defense.md)
- [Server admin](Server-Admin.md)

[← Back to Home](index.md)
