---
title: Cargo sorting
layout: default
parent: Cargo and sorting
nav_order: 1
---

# Cargo sorting and containers

**Short version:** turn **Sorting** on, then tell containers what they hold. Ratwork moves items to their home every few seconds. Off by default.

## Categories

Ore, Ingots, Components, Tools, Ammo, Bottles, Consumables, Other.

## Per-container settings

- **Holds categories**: pick one or more (Ctrl+click for several).
- **Fill priority** 0–9: higher fills first. Default 5.
- **Locked**: never touched. Not even pins.
- **Keep here** and **Item filter**: see [Pins and filters](Pins-and-Filters.md).
- Optional name tags show the category (and fill %) in the container name. Turning tags off only removes Ratwork's own bit.

## Storage mode

- **Manual** (default): you assign containers.
- **Suggest**: Ratwork suggests, you Apply or Undo.
- **Auto**: Ratwork assigns and rebalances.

Your own choices, Locked and pins always win.

## When a category fills up

- **Auto-add storage** (on while sorting) grabs one free, untagged, connected box when a category hits 95%. Undo gives it back.
- Otherwise items overflow into untagged cargo.

## Watching it

CARGO > INV (or an Inventory LCD) shows totals, fill bars, item lists and an "out in Xh Ym" forecast once it has a few minutes of history.

## See also

- [Pins and filters](Pins-and-Filters.md)
- [Docking and loadouts](Docking-and-Loadouts.md)
- [Troubleshooting](Troubleshooting.md)

[← Back to Home](index.md)
