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

## Settings

Autonomous, Projections, Repair (all on by default), Weld docked ships (off), Range 5–300 m, Weld speed 0.25x–4x, Component reserve, Skip and Reset.

## Power

About 2 kW idle. 15 MW (large) / 4.5 MW (small) while welding.

## Server limits

`/weldinglaser limit`, `/weldinglaser limit <n>`, `/weldinglaser limit grid <n>`. 0 = unlimited.

## See also

- [Autocraft](Autocraft.md)
- [Mining Laser](Mining-Laser.md)
- [Salvage Laser](Salvage-Laser.md)

[← Back to Home](index.md)
