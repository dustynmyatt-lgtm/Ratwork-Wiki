---
title: Blocks and what they do
layout: default
parent: Getting started
nav_order: 2
---

# Ratwork blocks and what they do

**Short version:** you need one Core. Everything else is extra. All blocks live under the **Ratwork Logistics** tab in the G-menu.

| Block | What it's for |
|---|---|
| **Station Core** / **Ship Core** | The brain. Station Core only on static grids, Ship Core only on moving grids. Large and small. |
| **Ratwork Nav** | Autopilot reference for ships. Needed for autopilot. See [Autopilot](Autopilot.md). |
| **Control Hub LCD** | The full Hub on a screen. |
| **Other Ratwork LCDs** | Inventory, Sign, Ores & Refining, Autocraft, Utility (cargo display), Power, Power Drain, Build (projector), Alerts, Threat Board, Lighting. Each comes in Large, Large Wide, Small and Small Wide. |
| **Ratwork Alarm** | Sound block that links to your Core and plays alerts by severity. See [Alarms, sound and music](Alarms-Sound-Music.md). |
| **Radiation Detector** | Reads radiation and raises an alert above the level you set. |
| **Propaganda LCD** | Posters. Decorative, no Core needed. Live-stat posters need a Core. |
| **Conveyor Cable** | Conveyor link up to 50 m per block. |
| **Cable Winch** | Pulls hard enough to extend with real loads on the cable. Winches left at the old default are upgraded automatically, and any value you set yourself is kept. |
| **Wristpad** | A crafted item, not a block. Keep it in your inventory. |

Any LCD or cockpit screen can also run a Ratwork app from its Script list. **Ratwork Fleet** is one of them, and it shows the same board as OPS > FLEET.

## Core states

A Core shows one of these:

- **ACTIVE**: running things.
- **DOCKED**: this ship is docked to a station. It keeps its screens but stops sorting and autocraft, and the station unloads it.
- **STANDBY**: another Core already runs this construct.
- **ERROR**: no owner, foreign Core, damaged, wrong Core type, or over the Core limit. The screen tells you which.
- **OFF**: no power or turned off.

## Keep Ratwork's hands off a block

Put **[Manual]** in the block's name (exact, case matters) or tick **Ratwork: Manual** in its terminal. Automation never touches it.

## See also

- [Quick start](Quick-Start.md)
- [Control Hub tabs](Control-Hub.md)
- [Touch screens and LCDs](Screens-and-LCDs.md)

[← Back to Home](index.md)
