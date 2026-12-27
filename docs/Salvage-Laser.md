---
title: Salvage Laser
layout: default
parent: Lasers
nav_order: 3
---

# Ratwork Salvage Laser

**Short version:** point it at a wreck and walk away. It finds wrecks within 300 m, cuts them apart, and sends the parts to your cargo.

[Workshop page](https://steamcommunity.com/sharedfiles/filedetails/?id=3845593301) · No other mods needed.

## What it salvages

- Unowned wrecks, out of the box.
- Enemy and neutral grids (both on by default, each has its own toggle).
- Your own grids **only** if you put `SALVAGE` in the grid name.
- Empties containers before cutting and picks up loose parts nearby.
- Won't grind a block someone's sitting in or standing next to.
- Free-floating and undocked grids are salvaged with no push force, so loose wrecks don't bounce or spin away while being cut. Static grids and anchored stations work as before.

## Small-grid model

The small-grid Salvage Laser uses a compact 3x3x3 model instead of the old 5x5x5 one, so it fits on small ships much more easily. Its conveyor port is now a small conveyor port, so it connects properly to small-grid conveyors. It has a third build stage to match the new model. The large-grid laser is unchanged.

## Status

SCANNING, SALVAGING, LOOTING, FULL, NO POWER, BLOCKED, NO TARGETS. A piece it can't finish gets skipped (NO PROGRESS).

## Settings (K menu)

Autonomous salvage, Salvage enemy grids, Salvage neutral grids, Range 5–300 m, Sound.

## Auto-disassemble salvage

**Auto-Disassemble Salvage** is off by default. Turn it on and components the laser salvages are queued for disassembly in a conveyor-connected assembler, so they break back down into raw ingots.

- **Disasm Filter Mode**: **Blacklist** (default) melts everything except the listed parts. **Whitelist** melts only the listed parts.
- The **Disasm Component Filter** list shows **[MELT]** or **[KEEP]** for each part, with toggle and clear buttons.
- You can also edit it in the laser's Custom Data under an `[AutoDisassemble]` section. It stays in sync with the terminal and works in multiplayer.
- It uses a conveyor-connected assembler that is already in Disassembly mode first, or switches an idle assembler with an empty queue and nothing producing. Busy, queued and cooperative assemblers are never touched.

## Power

Large: 0.5 MW idle, 12 MW salvaging. Small: 0.1 MW idle, 2.5 MW salvaging.

## Limits

Rock between the turret and a block stops it. Connect it to cargo, it pauses with FULL rather than dump parts on the floor.

## Joining a world: missing ships

If you joined someone else's world and a ship with a conveyor sorter set to **Drain All** was just gone, that was a setup bug on the laser's end: it added its terminal rows too early for joining players, and the game couldn't finish its own sorter controls. That's fixed. The laser itself works exactly the same. Do a full Space Engineers restart after updating.

## See also

- [Welding Laser](Welding-Laser.md)
- [Mining Laser](Mining-Laser.md)

[← Back to Home](index.md)
