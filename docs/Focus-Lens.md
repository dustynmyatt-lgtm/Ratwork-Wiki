---
title: Focus Lens
layout: default
parent: Lasers
nav_order: 5
---

# Focus Lens

<img src="images/lasers/focus_lens_icon.png" alt="Focus Lens item icon" width="128">

**Short version:** an optional consumable for the Ratwork Mining, Salvage and Welding Lasers. It's **off by default**. When it's on, lasers use up Focus Lenses while they work.

Each laser mod includes the Focus Lens, so it works with any one of them on its own. If you use more than one laser mod, they share the same lens setting.

## Turning it on

Admins can use the shared command, or the command of any installed laser mod:

| Command | What it does |
|---|---|
| `/rwlasers lens on` | Turns lens use on. `/mininglaser lens on`, `/salvagelaser lens on` and `/weldinglaser lens on` do the same. |
| `/rwlasers lens off` | Turns lens use off again. |
| `/rwlasers lens status` | Shows the current lens settings. |
| `/rwlasers lens rate <x>` | Multiplies how fast every laser uses lenses. 0.1–10, default 1. |
| `/rwlasers lens seconds <n>` | Sets how many seconds of work one lens lasts for a Standard or original laser. 1–86400, default 120. |

Turning lens use on or off changes whether the lens can be crafted. **Reload the world** after switching it on or off. While it's off, the lens can't be crafted.

## How fast lenses are used

- A laser only uses lenses while it's actually working: cutting, grinding or welding. Idle, scanning and sweeping time is free.
- By default, a Standard or original laser uses **one Focus Lens per 120 seconds** of work.
- Each tier uses lenses at its own rate:

| Laser | Lens use | One lens lasts (default settings) |
|---|---|---|
| Basic | 0.75x | about 160 s of work |
| Standard | 1x | 120 s of work |
| Original laser | 1x | 120 s of work |
| Advanced | 1.5x | about 80 s of work |
| Giant Mining Laser | 4x | about 30 s of work |

- The **rate** multiplier applies on top. For example, with `lens rate 2`, a Standard laser uses one lens per 60 seconds of work.

## Where lenses come from

- The laser takes lenses from its own inventory first, then from connected cargo.
- If no lens can be found, the laser pauses and shows **NEEDS FOCUS LENS**. It carries on by itself once a lens is available.

## Focus Lenses on automining miners

With Focus Lenses turned on, Ratwork Logistics automining miners top up spare lenses from the base before launch, take spares from their own cargo during a run, and return home when they run out. Set the amount with **SPARE LENSES** on **AUTOMINE OPTIONS**. See [Focus Lenses in Automining](Automining.md#focus-lenses).

## Building a Focus Lens

- The Focus Lens is on the **Components** tab of every assembler, including the Basic Assembler and Survival Kit.
- Its recipe needs a Superconductor. Superconductors still need a full assembler, so the Basic Assembler and Survival Kit can't make the lens from raw materials on their own.
- Recipe for one Focus Lens: 2 Bulletproof Glass, 4 Silicon ingots, 1 Platinum ingot and 1 Superconductor.

## See also

- [Mining Laser](Mining-Laser.md)
- [Welding Laser](Welding-Laser.md)
- [Salvage Laser](Salvage-Laser.md)

[← Back to Home](index.md)
