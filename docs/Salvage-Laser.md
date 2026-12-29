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
- Enemy, neutral or ownerless ships that still have a working weapon are not ground. See [Armed ships](#armed-ships).
- Free-floating and undocked grids are salvaged with no push force, so loose wrecks don't bounce or spin away while being cut. Static grids and anchored stations work as before.

## Armed ships

- Salvage Lasers no longer grind enemy, neutral or ownerless ships that still have a working weapon. A weapon counts as working when it is built, switched on and powered.
- Ships joined by rotors, pistons or hinges count together, so a working weapon on any of them protects the whole ship.
- Once a ship's weapons are destroyed, switched off or unpowered, it can be salvaged again.
- Ships with **SALVAGE** in their name are still salvaged, even with working weapons.
- This is **on by default**. Admins can turn it off with **/rsl armed off**. **/rsl status** shows the current setting.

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

## Laser tiers

### Turning tiers on

- Tiers are **off by default**. With tiers off, the build menu and the lasers work as before.
- Admins turn them on with **/salvagelaser tiers on**, then **reload the world**. Turn them off again with /salvagelaser tiers off, then reload.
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
| Max range, large | 300 m | 240 m | 300 m | 420 m |
| Max range, small | 300 m | about 214 m | 300 m | about 386 m |
| Grind speed | 100% | 50% | 100% | 140% |
| Power | 100% | 1/3 | 100% | 5/3 |
| Recipe cost | 100% | 60% | 100% | 150% |
| Beam color | Red | Red | Blue | Violet |

The original Salvage Laser draws 0.5 MW idle and 12 MW salvaging (large), or 0.1 MW idle and 2.5 MW salvaging (small). So Basic draws a third of that, and Advanced about 1.67 times. 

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

## Salvage storage containers

- The **Salvage storage containers** list in the terminal lets you pick which containers this laser sends salvaged items to.
- The list shows only cargo containers with a conveyor connection to the laser, including ones on rotor, piston and hinge subgrids.
- Salvaged components go only into cargo containers connected to the laser by conveyor.
- If you don't pick any, items go to any connected cargo, same as before.
- If no connected container can be reached, the laser reports **no connected storage**.

## Idle sweep

Lasers slowly look around while they have no target, like vanilla turrets. It's visual only and **on by default**. Turn it off with the **Idle sweep** switch in the terminal.

## Range slider and range multiplier

- The **Range** slider in the terminal sets how far this laser reaches.
- Admins can scale the range of every Salvage Laser with **/salvagelaser range <x>**, from 0.1 to 5 (1 = normal). It applies right away. /salvagelaser range shows the current value.

## Focus Lens

The optional [Focus Lens](Focus-Lens.md) is shared by the Mining, Salvage and Welding Lasers and is off by default. When it's on, this laser uses lenses while it grinds. See [Focus Lens](Focus-Lens.md) for commands and rates.

## New look

Updated models with animated cooling vents and longer barrels.

## See also

- [Welding Laser](Welding-Laser.md)
- [Mining Laser](Mining-Laser.md)
- [Focus Lens](Focus-Lens.md)

[← Back to Home](index.md)
