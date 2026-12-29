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

## Laser tiers

### Turning tiers on

- Tiers are **off by default**. With tiers off, the build menu and the lasers work as before.
- Admins turn them on with **/weldinglaser tiers on**, then **reload the world**. Turn them off again with /weldinglaser tiers off, then reload.
- With tiers on, the Basic, Standard and Advanced lasers replace the original lasers in the build menu. Originals you already placed keep working with their original stats.
- Tier icons have colored borders (red for Basic, blue for Standard, violet for Advanced), and the tiers are grouped in order in the build menu.

### Progression unlocks

- This only matters in worlds with **progression on**.
- Basic is available from the start. Building a Basic unlocks Standard, and building a Standard unlocks Advanced.
- You have to **finish the block by hand** for the unlock to count. A block finished by a welder or a Welding Laser doesn't unlock the next tier.
- Building either the large or small laser of a tier unlocks the next tier for both sizes. The progression tree shows the large-grid chain.

### Tier stats

| | Original | Basic | Standard | Advanced |
|---|---|---|---|---|
| Max range, large | 300 m | 240 m | 300 m | 420 m |
| Max range, small | 300 m | about 214 m | 300 m | about 386 m |
| Weld speed | 100% | 50% | 100% | 140% |
| Power | 100% | 1/3 | 100% | 5/3 |
| Recipe cost | 100% | 60% | 100% | 150% |
| Beam color | Red | Red | Blue | Violet |

The original Welding Laser draws about 2 kW idle, and 15 MW (large) or 4.5 MW (small) while welding. So Basic draws about a third of that, and Advanced about 1.67 times.

The tier ranges above are before the range multiplier. A range multiplier scales every tier.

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

## Component source containers

- The **Component source containers** list in the terminal lets you pick which containers this laser pulls building components from.
- If you don't pick any, it pulls from any working inventory it can reach by conveyor, including cargo containers, assembler outputs and Build and Repair systems.
- If a component is missing, the "waiting for parts" text lists the missing components. It doesn't name containers the laser can't reach.
- If a Welding Laser shows as not connected to conveyors after the afternoon update of December 29, 2026, grind it down and place it again.

## Idle sweep

Lasers slowly look around while they have no target, like vanilla turrets. It's visual only and **on by default**. Turn it off with the **Idle sweep** switch in the terminal.

## Range slider and range multiplier

- The **Range** slider in the terminal sets how far this laser reaches.
- Admins can scale the range of every Welding Laser with **/weldinglaser range <x>**, from 0.1 to 5 (1 = normal). It applies right away. /weldinglaser range shows the current value.

## Focus Lens

The optional [Focus Lens](Focus-Lens.md) is shared by the Mining, Salvage and Welding Lasers and is off by default. When it's on, this laser uses lenses while it welds. See [Focus Lens](Focus-Lens.md) for commands and rates.

## New look

Updated models with animated cooling vents and longer barrels.

## See also

- [Autocraft](Autocraft.md)
- [Mining Laser](Mining-Laser.md)
- [Focus Lens](Focus-Lens.md)
- [Salvage Laser](Salvage-Laser.md)

[← Back to Home](index.md)
