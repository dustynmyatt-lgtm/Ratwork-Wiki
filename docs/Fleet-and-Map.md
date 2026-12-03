---
title: Fleet status and maps
layout: default
parent: Flight and autopilot
nav_order: 5
---

# Fleet status and maps

**Short version:** your base knows about the ships homed or docked there. Their HOLDs and distress calls show up as base alerts, and the MAP shows where everyone is. When ships are flying as wingmen, the leader also gets a live formation board.

## Formation board

On the leader, **OPS > FLEET** appears while ships are following you. Pick **Ratwork Fleet** on any LCD's script list for the same board: a status strip, one row per wingman, list arrows on a 1x1 screen, and a footer that reads **N wingmen · N docked**. You can tap a row to select it. When the carrier is parked or holding, **DOCK** and **LAUNCH** are on this board. A moving carrier isn't supported yet.

Each row shows the wingman's name, slot, status and distance from its slot, with a top-down map of the formation. A hold is named here, on HOME, on the Fleet LCD and as an alert: **HOLDING: stop occupied by &lt;grid&gt;**, or **HOLDING: player in path (&lt;name&gt;)**. Your own fleet does not count as sitting on the stop, and people on your own ships do not count as in the path. See [Autopilot basics](Autopilot.md).

![OPS FLEET board](images/hub-ops-fleet.png)

*Simulated preview made from the mod's screen layout code. Not an in-game screenshot, so fonts and spacing are close but not exact. On a parked or holding carrier, the live board also has DOCK and LAUNCH.*

How to join, jump, dock and return is on [Wingman formation](Wingman.md).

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
