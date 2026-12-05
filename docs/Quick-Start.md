---
title: Quick start
layout: default
parent: Getting started
nav_order: 1
---

# Quick start: Ratwork Logistics in 5 minutes

**Short version:** subscribe to Ratwork Logistics, enable it, build a Core, put up a Ratwork LCD, open the Control Hub. That's it. Everything else is optional. You don't need Touch Screen API.

## 1. Install

1. Subscribe to [Ratwork Logistics](https://steamcommunity.com/sharedfiles/filedetails/?id=3831904142).
2. Add it to your world (or server) mod list.
3. Load the world. If you're updating, do a full Space Engineers restart so the scripts recompile.

From 3.0.0, Ratwork uses its own built-in touch engine, **Rat Tap**. Every LCD, Core, wristpad and holo works out of the box. If you still have [Touch Screen API](https://steamcommunity.com/sharedfiles/filedetails/?id=2668820525) subscribed for another mod, that's fine — it doesn't conflict. You can unsubscribe from it if nothing else needs it.

No Programmable Blocks needed. It works on servers with in-game scripts turned off.

## 2. Build a Core

- **Station Core** goes on a station (static grid).
- **Ship Core** goes on a ship (moving grid).

Put the wrong one on the wrong grid and it'll tell you (WRONG CORE). Both come in large and small, under the Ratwork Logistics tab in the G-menu.

One Core runs a whole construct, meaning everything connected by rotors, pistons and hinges. Connectors don't count, docked ships keep their own Core.

## 3. Put up a screen

Build a **Control Hub** LCD (or any Ratwork LCD) on the same grid. Your crosshair is the mouse. Look at a button, click it.

![Control Hub HOME, wide LCD](images/hub-home-wide.png)

*Simulated preview made from the mod's screen layout code. Not an in-game screenshot, so fonts and spacing are close but not exact.*

## 4. Turn things on

Every automatic feature starts **off**. That's on purpose. Nothing moves your stuff around until you say so.

Good first steps:

1. **Sorting:** turn it on, then tell a few containers what they hold. See [Cargo sorting](Cargo-Sorting.md).
2. **Refineries:** set your ore priority. See [Refineries](Refineries.md).
3. **Autocraft:** set a stock target for the parts you always run out of. See [Autocraft](Autocraft.md).

## 5. Grab a wristpad

Craft a **Ratwork Wristpad** (2 Computers, 1 Display, 2 Small Steel Tubes). Press **R** (your pad key). On foot the pad always opens. If it's already on a Core, that Hub comes up on your arm. If it isn't, you get a LINK screen and pick one. Sitting in a seat? R gives you the holo HUD instead. More on [Wristpad and holo HUD](Wristpad-and-Holo-HUD.md).

![Wristpad HOME](images/wristpad-home.png)

*Simulated preview made from the mod's screen layout code. Not an in-game screenshot, so fonts and spacing are close but not exact.*

## See also

- [What's new in 3.0.0](Whats-New.md)
- [Control Hub tabs](Control-Hub.md)
- [Blocks and what they do](Blocks.md)
- [Wristpad and holo HUD](Wristpad-and-Holo-HUD.md)
- [Troubleshooting](Troubleshooting.md)

[← Back to Home](index.md)
