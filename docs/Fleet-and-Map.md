---
title: Fleet status and maps
layout: default
parent: Flight and autopilot
nav_order: 5
---

# Fleet status and maps

**Short version:** your base knows about the ships homed or docked there. Their HOLDs and distress calls show up as base alerts, and the MAP shows where everyone is. When ships are flying as wingmen, the leader also gets a live formation board.

## Formation board

On the leader, **OPS > FLEET** and a **Ratwork Fleet** LCD appear while ships are following you. Each row shows the wingman's name, slot, status and distance from its slot, with a top-down map of the formation. You can tap a row to select it. The board is read-only for now.

![OPS FLEET board](images/hub-ops-fleet.png)

*Simulated preview made from the mod's screen layout code. Not an in-game screenshot, so fonts and spacing are close but not exact.*

How to join, jump and return is on [Wingman formation](Wingman.md).

## Fleet

- A Station Core tracks friendly ships homed on it or docked to it.
- **DISTRESS** (red), **AP HOLD** and **CAN'T DOCK** (yellow) show on Hub alerts, Alerts LCDs, the wristpad and base Alarms.
- For ships you own, the base can **CONTINUE**, **PAUSE** or **ABORT** them remotely.
- Alarm option "Fleet DISTRESS only" makes an alarm ring only for distress.

## Local map

Top-down view of your fleet, home, ports and routes. Tap a ship to centre on it.

## Planet map

3D globe with TERRAIN, BIOME and HEAT layers. Ore shows inside a working ore detector's range. **PLANET GPS** adds a GPS for every planet and moon centre.

## See also

- [Wingman formation](Wingman.md)
- [Autopilot basics](Autopilot.md)
- [Alerts and security](Alerts-and-Security.md)

[← Back to Home](index.md)
