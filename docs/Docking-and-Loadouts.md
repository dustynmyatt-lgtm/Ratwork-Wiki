---
title: "Docking, unloading and loadouts"
layout: default
parent: Docking
nav_order: 1
---

# Docking, unloading and loadouts

**Short version:** dock a ship to a station and the station unloads it. Set a loadout and it gets restocked while docked.

## Docking

- The station leads. The ship goes DOCKED and stops sorting.
- **Deposit** and **Load** toggles are on CARGO > DOCK.
- "Unload when docked" picks what gets taken off (Ore and Ingots by default).
- **REFUEL** fills tanks and charges batteries, then puts things back.
- **LOCK / UNLOCK** and **RESERVE** a pad by ship name.
- **DUMP ALL CARGO** is on CARGO > DUMP. See [Dumping cargo](#dumping-cargo).
- **Carriers:** when the autopilot leaves a pad, it only releases the connector docked to the station or pad, never one holding a ship docked to the carrier. Miners docked to a carrier ride along. See [Autopilot](Autopilot.md).
- **Platform connectors:** docking roll is fixed for connectors whose Up axis runs along the docking lane, such as the 5x1x5 Structural Platform Connector. The ship now lines up with the pad itself instead of spinning or drifting at the standoff.

For automatic docking on vertical, angled, wall and ceiling ports on planets, and for choosing the ship's connector with the `[dock]` tag, see [Docking on planets](Autopilot.md#docking-on-planets).

## Dumping cargo

- **DUMP ALL CARGO** on **CARGO > DUMP** moves a docked ship's cargo to the grid it is docked to. Tap it, then tap **PRESS AGAIN TO DUMP**. AutoMine uses the same dump when a miner arrives home.
- At a Ratwork base, this works even when **Sorting** is off at the base. Locked containers are left alone, and item filters are respected.
- The separate continuous **DUMP ALL** on/off toggle still waits if the base has Sorting off.
- The result shows how many items moved and how many are left. If items are left, it gives the reason: **no room** (the containers it can use are full), **no conveyor path**, **no cargo containers there**, **station did not take it**, or another reason such as an enemy grid.

## Station CARGO tab

On a **Station** Core the CARGO sub-tab is **DOCK**. Loadouts only exist on ship and rover Cores, so a station no longer shows an empty LOADOUT page. There's a short note on that page telling you to link to the ship to edit its loadout. Ships and rovers still say **LOADOUT**.

![Station CARGO > DOCK on a wide Hub](images/hub-cargo-dock-station.png)

*Simulated preview. Not an in-game screenshot, so fonts and spacing are close but not exact.*

## Loadouts

- **EDIT LOADOUT** sets exact amounts to keep aboard (ice, uranium, ammo, parts).
- **LOADOUT MULTIPLIER** on Cargo | Loadout, x1 to x20 with - and + buttons. Handy for loading components to build several of the same thing, like power poles.
- **Loadout presets**: your own library plus a server one that admins manage. Ship Cores only.
- Per-weapon ammo targets.
- If items can't get there, it warns "No conveyor path" and the picker shows which items can't route.

## Save to Loadout

**SAVE TO LOADOUT** on the Build (projector) screen asks which docked ship to save to. Pick one and the projection's full component list is merged into that ship's loadout — it raises amounts, it never lowers them. If no docked ship has a Core, you get a small note instead of the button. It works on station projectors too, and fits the 1x1 screen, the wristpad and the holo.

![SAVE TO LOADOUT ship picker](images/build-save-to-loadout.png)

*Simulated preview. Not an in-game screenshot, so fonts and spacing are close but not exact.*

## Faction ledger

On stations, **SYS > LOG** tracks each member's deposits and withdrawals. Choose what gets recorded under **SYS > GENERAL > LEDGER**. See [Station ledger](Control-Hub.md#station-ledger).

## See also

- [What's new](Whats-New.md)
- [Cargo sorting](Cargo-Sorting.md)
- [Routes and ports](Routes-and-Ports.md)
- [Fleet and map](Fleet-and-Map.md)

[← Back to Home](index.md)
