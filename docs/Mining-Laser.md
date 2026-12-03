---
title: Mining Laser
layout: default
parent: Lasers
nav_order: 1
---

# Ratwork Mining Laser

**Short version:** an ore turret, not a weapon. Place it, conveyor it to cargo, power it, pick your ores. It aims itself and mines.

[Workshop page](https://steamcommunity.com/sharedfiles/filedetails/?id=3843173404) · No other mods needed.

## Setup

1. Place it (large or small grid), connect to cargo, give it power.
2. Press **F** at the keypad on the base, or use the K menu.
3. Pick ores and leave **Autonomous** on (it's on by default).

## Settings

- **Mode**: DRILL collects ore and stone. CLEAR cuts a tunnel and collects nothing.
- **Range**: 5–250 m (default 80).
- **Nearest / Richest** when there's more than one deposit.
- **Target Stone** and **Filter Stone** (both off by default).
- Ore filters and ore order. Custom ores are detected automatically.

## Power

Large: 0.5 MW idle, 12 MW firing. Small: 0.1 MW idle, 2.5 MW firing.

## Cargo full

Ore overflows into other connected cargo. It only stops with CARGO FULL when there's no room anywhere.

## Server limits

`/mininglaser limit` shows caps. Admins: `/mininglaser limit <n>` (per player), `/mininglaser limit grid <n>`. 0 = unlimited.

## Joining a world: missing ships

If you joined someone else's world and a ship with a conveyor sorter set to **Drain All** was just gone, that was a setup bug on the laser's end: it added its terminal rows too early for joining players, and the game couldn't finish its own sorter controls. That's fixed. The laser itself works exactly the same. Do a full Space Engineers restart after updating.

## See also

- [Welding Laser](Welding-Laser.md)
- [Salvage Laser](Salvage-Laser.md)
- [Server admin](Server-Admin.md)

[← Back to Home](index.md)
