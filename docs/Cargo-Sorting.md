---
title: Cargo sorting
layout: default
parent: Cargo and sorting
nav_order: 1
---

# Cargo sorting and containers

**Short version:** turn **Sorting** on, then tell containers what they hold. Ratwork moves items to their home every few seconds. Off by default.

Even with **Sorting** off, a docked ship can use **DUMP ALL CARGO** to unload at your Ratwork base. AutoMine miners unload the same way. See [Dumping cargo](Docking-and-Loadouts.md#dumping-cargo).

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

## Cockpits and cryo chambers

**Sweep cockpits & cryo** is on by default. While **Sorting** is on, leftovers from **Deposit All** (Alt + MMB) that end up in cockpits, cryo chambers and other ship controllers are moved into your cargo containers on the next sort.

To keep items in a seat, tag it **[Manual]**, lock it, or give it KEEP HERE pins. Special-purpose inventories such as reactors, gas generators and weapons are never swept, and neither are seats on a docked ship.

The switch is in the Core's terminal settings, next to **Auto-add storage**, and on Hub **SYS > TUNE**.

## Watching it

CARGO > INV (or an Inventory LCD) shows totals, fill bars, item lists and an "out in Xh Ym" forecast once it has a few minutes of history.

## Inventory targets

On the Inventory screen, Hub **CARGO > INV**, or the wristpad, pick any item (ores, ingots, components, ammo, tools, anything) and press **SET TARGET**. The number pad takes **k** (thousands) and **M** (millions), so 50k or 2M is quick to type. **CLEAR TARGET** removes it.

![Inventory cards with targets on a wide Hub](images/hub-cargo-inv-targets.png)

*Simulated preview. Not an in-game screenshot, so fonts and spacing are close but not exact.*

The card then shows *have / target*, with a thin bar under it. By default no percentage is printed next to it. The bar is amber under 50%, normal from 50 to 99%, and green at 100% and up. The bar stops at 100%, but the number keeps counting if you go over.

Two switches sit on the Inventory LCD and on Hub **CARGO > INV**, under SORT / CONTAINERS on touch screens. Each LCD saves its own choice, and it syncs in multiplayer like the rest of the saved screen view.

- **SHOW %** (off by default) prints the percentage next to *have / target*. The full percentage is always in the item's detail panel.
- **CRAFT STATUS** (on by default) colours the amount and the bar of an item kept stocked by AutoCraft:
  - **Green**: stocked, at or above the quota.
  - **Orange**: being crafted, queued or in an assembler.
  - **Red**: can't craft right now (missing material, no assembler for it, blocked or stalled).

  Paused targets, and AutoCraft being off, keep the normal colours.

  A small legend under the switches shows what the colours mean (STOCKED / CRAFTING / CAN'T CRAFT). CRAFT STATUS only colours items you have an autocraft quota on.

![SET TARGET number pad](images/inv-set-target.png)

*Simulated preview. Not an in-game screenshot, so fonts and spacing are close but not exact.*

No target set but you have an autocraft quota? The card uses that amount and marks it *auto*. That *auto* tag is hidden while **CRAFT STATUS** colours are on, because the colour already shows it's an autocraft item.

Targets are **display only**. They never drive autocraft, refining or sorting, so you can set one without changing how anything behaves. They're saved with the Core and carried by Core presets. Old saves load with no targets. Fits the 1x1 screen, the wristpad and the holo.

## Sort interval

Sorting runs on an interval you set on the Core or on Hub **SYS > TUNE**. On a dedicated server, the slider and the TUNE row start at the server's minimum and show the value that really runs. The server clamps whatever a client sends, including imported Core presets, so you can't pick a time faster than the server will actually sort. If the minimum is high, the slider stretches so it still has a range. After changing the minimum in the server config, `/ratwork reload` pushes it to players immediately. See [Server admin](Server-Admin.md).

## See also

- [What's new](Whats-New.md)
- [Pins and filters](Pins-and-Filters.md)
- [Docking and loadouts](Docking-and-Loadouts.md)
- [Autocraft](Autocraft.md)
- [Troubleshooting](Troubleshooting.md)

[← Back to Home](index.md)
