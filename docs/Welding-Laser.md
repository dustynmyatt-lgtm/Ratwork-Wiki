---
title: Welding Laser
layout: default
parent: Lasers
nav_order: 2
---

# Ratwork Welding Laser

**Short version:** point it at your base and walk away. It finds what needs building or fixing within 300 m and welds it, one block at a time.

[Workshop page](https://steamcommunity.com/sharedfiles/filedetails/?id=3844958053) · No other mods needed.

## Setup

Place it, connect to cargo, give it power. Parts must be in cargo you own or share, with a conveyor path. **F** at the keypad or the K menu.

## What it does

- Repairs its own grid first (including rotor/piston/hinge subgrids), then your and your faction's grids.
- Builds your projections, nearest block first.
- Missing parts? It shows **NEED** (like NEED: 3 Motor), moves on, comes back later.
- Keeps a component reserve so it doesn't drain your stock.
- Never touches neutral or enemy blocks, other players' projections, or no-weld safe zones.
- Several turrets share the work.

## Overlapping lasers

When several Welding Lasers cover the same area:

- A laser doesn't waste its scan limit on blocks another laser already claimed, or on blocks that are skipped, blocked, being hand-ground or held by a Salvage Laser, so extra lasers don't sit idle when their zones overlap.
- Each laser starts scanning a grid from its own offset instead of all starting in the same corner.
- They spread out across different parts of a ship or projection instead of bunching up on the same spot, while still following block priority, and team up once only one area is left.

A single laser works the same as before.

## Settings

Autonomous, Projections, Repair (all on by default), Weld docked ships (off), Range 5–300 m, Weld speed 0.25x–4x, Component reserve, Skip and Reset.

## Small-grid model

The small-grid Welding Laser uses a compact 3x3x3 model instead of the old 5x5x5 one, so it fits on small ships much more easily. It has a third build stage to match the new model. The large-grid laser is unchanged.

## Power

About 2 kW idle. 15 MW (large) / 4.5 MW (small) while welding.

## Server limits

`/weldinglaser limit`, `/weldinglaser limit <n>`, `/weldinglaser limit grid <n>`. 0 = unlimited.

## Joining a world: missing ships

If you joined someone else's world and a ship with a conveyor sorter set to **Drain All** was just gone, that was a setup bug on the laser's end: it added its terminal rows too early for joining players, and the game couldn't finish its own sorter controls. That's fixed. The laser itself works exactly the same. Do a full Space Engineers restart after updating.

## See also

- [Autocraft](Autocraft.md)
- [Mining Laser](Mining-Laser.md)
- [Salvage Laser](Salvage-Laser.md)

[← Back to Home](index.md)
