---
title: Refineries
layout: default
parent: Production
nav_order: 1
---

# Refineries and ore priority

**Short version:** set an ore priority list on the Core and Ratwork feeds and balances your refineries from it.

![Refinery priority page](images/refinery-priority.png)

*Simulated preview made from the mod's screen layout code. Not an in-game screenshot, so fonts and spacing are close but not exact.*

## Ore priority

- An ordered on/off list. Top goes first.
- Each refinery can have its own order (PROD, single refinery page), or use the base list.
- **REFINE FIRST** puts one ore first everywhere.
- **Scrolling:** on **Hub PROD > LINE**, with a refinery open, the ore priority list at the bottom of the panel scrolls with the wheel or by dragging, on a single or wide (2-panel) Hub. It has up / down arrows for wall LCDs that don't have a wheel.

## ORE SLICE

Optional, off by default. Instead of grinding one ore forever, each refinery gets a short run of each ore in turn, round-robin. The priority page shows the slice queue. A custom order or REFINE FIRST skips slicing on that refinery.

## Conveyors

**Control refinery conveyors** (off by default) lets Ratwork take over "Use conveyor system" so vanilla doesn't refill behind it. It hands it back if a refinery starves, and when you turn it off.

## Emergency halt

**EMERGENCY HALT** turns refineries and assemblers off, remembers which were on, and pauses feeding and autocraft.

## Ice and uranium

"Keep ice blocks fed" tops up O2/H2 generators (and irrigation on large grids). Reactors get uranium too.

## See also

- [Autocraft](Autocraft.md)
- [Power](Power.md)
- [Pins and filters](Pins-and-Filters.md)

[← Back to Home](index.md)
