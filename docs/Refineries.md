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

## ORE / INGOTS tab

The Ores & Refining screen (Hub **PROD** or an Ores LCD) has the tabs **OVERVIEW**, **ORE / INGOTS**, **REFINERIES**, **PRIORITY** and **CONTROL**. **ORE / INGOTS** lists every ore in storage with its amount and, on the same line, how much of the matching ingot you have (Stone shows gravel). Ice and ores with no matching ingot show only the ore amount. On a wide screen the list uses two columns. Tap an ore to see its total, refinery priority and which refineries are processing it, with **REFINE FIRST**, **MOVE TO TOP** and **REFINING ON / SKIPPED**.

## Ore priority

- An ordered on/off list. Top goes first.
- Each refinery can have its own order (PROD, single refinery page), or use the base list.
- **REFINE FIRST** puts one ore first everywhere. Tap it again (**REFINING FIRST - STOP**) to switch it off from the Hub.
- With **REFINE FIRST**, the ore is shared out evenly across the refineries that can take it, instead of the first refinery taking the whole pile.
- **Ore order AUTO (demand)**, off by default: refineries look at what your assemblers actually need, and the ore that would take longest to cover goes first. REFINE FIRST and ores you switched off still win. Set it in Hub **SYS > TUNE** or the Core terminal (**Ore order: auto (demand)**). While it's on, the priority page shows "Ore order AUTO (demand)" and which ore is short.
- **Scrolling:** on **Hub PROD > LINE**, with a refinery open, the ore priority list at the bottom of the panel scrolls with the wheel or by dragging, on a single or wide (2-panel) Hub. It has up / down arrows for wall LCDs that don't have a wheel.

## ORE SLICE

Optional, off by default. Instead of grinding one ore forever, each refinery gets a short run of each ore in turn, round-robin. The priority page shows the slice queue. A custom order skips slicing on that refinery. **REFINE FIRST** no longer turns slicing off: refineries take one slice at a time with your chosen ore first, and each refinery queues its own slices without taking more than it needs.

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
