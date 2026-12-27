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
- **Nearest / Richest** decides between spots of the same ore. It doesn't override the ore order.
- **Target Stone** and **Filter Stone** (both off by default).
- Ore filters and ore order. Custom ores are detected automatically.
- **Clean up leftovers** (on by default): while cutting, the laser removes loose chunks of rock left hanging around its cut. See [Clean up leftovers](#clean-up-leftovers).

## Ore priority

The laser follows your ore order. The top ore on the list always wins when it's in reach, and **Nearest / Richest** only decides between spots of the same ore. If a higher-priority ore comes into reach while it's mining something lower, it switches within a couple of seconds. (Earlier, if the ore list had never been rearranged, the laser ignored the order and went for the nearest or richest spot.)

## Clean up leftovers

While cutting, the laser looks around its cut for loose chunks of rock left hanging and removes them. Ore from them goes into the turret like normal mining, and it does one last sweep right after the beam stops.

- It also catches floating chunks that were only held on by invisible dust, so those get cleaned up too.
- Thin spikes and slivers left sticking out of the hole walls get shaved off.
- It looks further back up the pit and along the beam, so ice floating high above the hole gets removed too.
- Cleanup reaches 48 m back up the beam (it was 24 m), so deeper craters stay clear of floating rock and ice.
- Angled beams no longer skip cleanup higher up the pit. Each pass scans its own centered section along the beam.
- Bigger floating chunks get cleaned up (the size limit is doubled), and so do thin 2-block-thick fins and rock bridges. Solid crater walls and flat ground are still left alone.
- After the beam stops, the laser runs a short multi-section sweep back up the hole instead of a single pass.
- Pieces still attached to the ground or asteroid are left alone.
- **Filter Stone** still works on cleaned-up bits, and **CLEAR** mode clears them without collecting.
- Turn it off with the **Clean up leftovers** switch in the terminal.
- The info panel shows whether clean-up is on and how many leftover bits it has cleared.

## Automining

A miner with a Mining Laser can be sent out by Ratwork Logistics auto mining. See [Automining](Automining.md#mining-with-a-mining-laser).

## Small-grid model

The small-grid Mining Laser uses a compact 3x3x3 model instead of the old 5x5x5 one, so it fits on small ships much more easily. It has a third build stage to match the new model. The large-grid laser is unchanged.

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
