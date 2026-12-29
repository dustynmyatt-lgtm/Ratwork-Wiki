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
- **Range**: 5–250 m. A newly placed laser starts at its maximum range.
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

## Giant Mining Laser

<img src="images/lasers/giant_mining_laser_icon.png" alt="Giant Mining Laser build icon" width="128">

The Giant Ratwork Mining Laser is a capital-scale large-grid mining laser, the biggest in the family.

- **Always available** in the build menu, whether tiers are on or off. Large grid only, 7x7x7 blocks.
- **Range**: 300 m by default. Admins can change the longest range its Range slider allows with **MaxRangeM** in the giant's world config (5–2000 m). The range multiplier below doesn't affect the giant.
- **Power**: 15 MW idle, 150 MW firing.
- With the [Focus Lens](Focus-Lens.md) on, the giant uses lenses 4 times as fast as a Standard laser.
- It has the same ore storage container list and idle sweep as the regular Mining Laser.

## Laser tiers

### Turning tiers on

- Tiers are **off by default**. With tiers off, the build menu and the lasers work as before.
- Admins turn them on with **/mininglaser tiers on**, then **reload the world**. Turn them off again with /mininglaser tiers off, then reload.
- With tiers on, the Basic, Standard and Advanced lasers replace the original lasers in the build menu. Originals you already placed keep working with their original stats.
- Tier icons have colored borders (red for Basic, blue for Standard, violet for Advanced), and the tiers are grouped in order in the build menu.

### Progression unlocks

- This only matters in worlds with **progression on**.
- Basic is available from the start. Building a Basic unlocks Standard, and building a Standard unlocks Advanced.
- You have to **finish the block by hand** for the unlock to count. A block finished by a welder or a Welding Laser doesn't unlock the next tier.
- Large and small grid unlock separately. The progression tree shows the large-grid chain.

### Tier stats

| | Original | Basic | Standard | Advanced |
|---|---|---|---|---|
| Max range, large | 250 m | 80 m | 100 m | 140 m |
| Max range, small | 250 m | 50 m | 70 m | 90 m |
| Mining rate | 100% | 50% | 100% | 140% |
| Ore yield | 100% | 75% | 100% | 125% |
| Power, large (idle / firing) | 0.5 / 12 MW | 0.1 / 2 MW | 0.3 / 6 MW | 0.5 / 10 MW |
| Power, small (idle / firing) | 0.1 / 2.5 MW | 0.05 / 1 MW | 0.15 / 3 MW | 0.25 / 5 MW |
| Recipe cost | 100% | 60% | 100% | 150% |
| Beam color | Red | Red | Blue | Violet |

Mining rate changes how much rock each bite cuts. Ore yield changes how much ore you get from what it cuts.

Recipe cost, large grid (small grid in brackets):

| Component | Original / Standard | Basic | Advanced |
|---|---|---|---|
| Steel Plate | 100 (25) | 60 (15) | 150 (37) |
| Construction Component | 40 (15) | 24 (9) | 60 (22) |
| Metal Grid | 30 (8) | 18 (5) | 45 (12) |
| Large Steel Tube | 16 (3) | 10 (2) | 24 (4) |
| Small Steel Tube | – (10) | – (6) | – (15) |
| Motor | 24 (8) | 14 (5) | 36 (12) |
| Computer | 40 (15) | 24 (9) | 60 (22) |
| Superconductor | 30 (8) | 18 (5) | 45 (12) |
| Power Cell | 20 (6) | 12 (4) | 30 (9) |
| Detector | 4 (1) | 2 (1) | 6 (2) |

## Ore storage containers

- The **Ore storage containers** list in the terminal lets you pick which containers this laser sends ore to.
- The list shows only cargo containers that have a conveyor connection to the Mining Laser.
- If you don't pick any, ore goes to any connected cargo, same as before.
- If the chosen containers are full, the laser stops cutting and shows **DESIGNATED CARGO FULL**. It carries on when one of them has room again.
- The Giant Mining Laser has the same list.

## Faster target search

- Autonomous lasers start mining much sooner. Most turrets used to wait about 10 seconds before their first scan even began, and that delay is gone.
- A laser now starts on the first good target it finds and finishes the rest of its scan in the background, instead of waiting for the whole scan. Ore priority still decides what it mines.
- The Giant Mining Laser got the same speedup.

## Ore detector boost

- Admins can raise every ore detector (large and small grid) to at least 500 m with **/mininglaser oredetector on**. It's **off by default**.
- Pick another minimum with **/mininglaser oredetector <metres>** (10–5000 m). Turn it off with /mininglaser oredetector off.
- **Reload the world** to apply it.

## Idle sweep

Lasers slowly look around while they have no target, like vanilla turrets. It's visual only and **on by default**. Turn it off with the **Idle sweep** switch in the terminal. The Giant Mining Laser has the same switch.

## Range slider and range multiplier

- The **Range** slider in the terminal sets how far this laser reaches. A newly placed Mining Laser starts at its maximum range.
- Admins can scale the range of every Mining Laser with **/mininglaser range <x>**, from 0.1 to 5 (1 = normal). It applies right away. /mininglaser range shows the current value. The Giant Mining Laser isn't affected; it has its own MaxRangeM setting.

## Focus Lens

The optional [Focus Lens](Focus-Lens.md) is shared by the Mining, Salvage and Welding Lasers and is off by default. When it's on, this laser uses lenses while it cuts. See [Focus Lens](Focus-Lens.md) for commands and rates.

## New look

Updated models with animated cooling vents and longer barrels. The swivel and the main body of the head have collision, so players and ships no longer pass through them. This collision is a fixed shell that is part of the block itself, so it can't push the ship the laser is mounted on. The shell doesn't turn with the head, and the outer barrel has no collision. The laser's line of sight is no longer blocked by its own body, though other blocks and neighbouring lasers in the way still block it. These changes apply to every Mining Laser, including the Basic, Standard and Advanced tiers and the Giant Mining Laser.

## See also

- [Welding Laser](Welding-Laser.md)
- [Salvage Laser](Salvage-Laser.md)
- [Focus Lens](Focus-Lens.md)
- [Server admin](Server-Admin.md)

[← Back to Home](index.md)
