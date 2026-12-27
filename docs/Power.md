---
title: Power
layout: default
parent: "Power, lights and sound"
nav_order: 1
---

# Power: grid, batteries, Power Save

**Short version:** PWR > GRID shows generation, load, batteries and fuel. Power Save turns off the extras and puts back exactly what it turned off.

- **Power LCD**: generation, load, batteries, hydrogen, uranium forecast, 30-minute graph.
- **Power Drain LCD**: what's eating your power, by group and top users. A docked ship charging off you shows as one line.
- **Batteries**: AUTO / RECHARGE / DISCHARGE. Reactors and H2 engines on/off.
- **Power Save**: turns off non-essential blocks, restores them after. Mark a block Non-essential Yes/No in its terminal if the default guess is wrong.

- **Linked power (Pipelines)**, off by default: if you use Pipelines And Powerlines, grids linked by a Dataline count in POWER (generation, load, batteries). Grids on a Powerline show their battery charge as shared. Grids with their own Ratwork Core are skipped. Sorting and autocraft stay on this construct. It's a Core terminal checkbox, **Linked power (Pipelines)**.

- **Long pylon chains**: power tracking follows long chains of power pylons.

## Night mode

Night mode is a power mix, not a clock. It's off by default. When solar can't carry the load, it covers the shortfall in order: wind first, then hydrogen engines, then reactors, with batteries helping out. It steps back down when solar comes back.

- It waits a bit before switching, so it doesn't flip things on and off every few seconds.
- Wind is never switched off.
- Batteries help down to the floor (default 30%). Below that, it brings generators on right away. You can change the floor in the Core terminal (**Night mode battery floor**).
- Tag blocks **[Backup]** to limit it to just those generators. **[Manual]** and **[Renewable]** blocks are never touched.
- It runs on stations and parked ships.

## See also

- [What's new](Whats-New.md)
- [Refineries](Refineries.md)
- [Lighting](Lighting.md)
- [Air and pressure](Air-and-Pressure.md)

[← Back to Home](index.md)
