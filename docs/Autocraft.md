---
title: Autocraft
layout: default
parent: Production
nav_order: 2
---

# Autocraft: stock targets and batches

**Short version:** set how many of an item you want in stock. Free assemblers build the rest. Your own queue is never touched.

![Autocraft item page](images/autocraft-item.png)

*Simulated preview made from the mod's screen layout code. Not an in-game screenshot, so fonts and spacing are close but not exact.*

## Targets

- Set a target per item on PROD > CRAFT or an Autocraft LCD.
- Inventory targets on **CARGO > INV** are a different thing: they're display only and never drive autocraft. If you have an autocraft quota and no inventory target, the inventory card uses that amount and marks it *auto*. See [Cargo sorting](Cargo-Sorting.md).
- Batches only go to free assemblers (empty queue, not [Manual]).
- Modded items show up because the list comes from your assemblers' blueprints. The list also includes anything the game itself says one of your assemblers can build, so a mix of Basic and regular assemblers doesn't hide items.

## Batch size and dials

- Per item: **AUTO / ALL / NEVER / MAX N**.
- **STOCK %** scales every target. **BATCH %** scales batch sizes. Both default to 100%.
- **QUEUE DEPTH** (1 to 4, default 2) is how many autocraft batches Ratwork keeps queued on one assembler. At 2 or more, the next batch is already waiting when the current one finishes, so the assembler doesn't sit idle in between. At 1, each assembler gets one batch at a time. Batches are spread across assemblers first, then filled up to the depth. It's on the autocraft settings page and as **Autocraft queue depth** in **SYS > TUNE**. Your own queue is still never touched.

![Autocraft settings dials](images/autocraft-settings.png)

*Simulated preview made from the mod's screen layout code. Not an in-game screenshot, so fonts and spacing are close but not exact.*

## Auto-disassembly

Set a **MAX** next to a target. Anything above it gets taken apart in one idle assembler. Never below the max. Off unless you set one.

## Other handy bits

- **BUILD FIRST** focuses one part. While it's on, the button reads **BUILDING FIRST**; tap it again to stop.
- **Auto Ammo** keeps a reserve per weapon.
- Projections: the Build LCD's **AUTO** follows the projector shortfall.
- Running Nanobot Build and Repair or the Welding Laser? They can tell autocraft what's missing.

## When it stalls

Rows show **STALLED** or **BLOCKED** with the reason, like "<part> needs <ingot>". It retries later on its own. Rows that say **NEEDS MATERIAL** name the material and how much is short, like "needs Silicon -1.2k".

## See also

- [What's new](Whats-New.md)
- [Cargo sorting](Cargo-Sorting.md)
- [Refineries](Refineries.md)
- [Welding Laser](Welding-Laser.md)
- [Troubleshooting](Troubleshooting.md)

[← Back to Home](index.md)
