---
title: Control Hub tabs
layout: default
parent: Hub and screens
nav_order: 1
---

# Control Hub tabs: where everything lives

**Short version:** seven groups along the top: **HOME, OPS, PROD, CARGO, PWR, DEF, SYS**. Each has its own row of sub-tabs. Anything is two taps away.

![Control Hub tab bar](images/hub-home-wide.png)

*Simulated preview made from the mod's screen layout code. Not an in-game screenshot, so fonts and spacing are close but not exact.*

| Group | What's in it |
|---|---|
| **HOME** | Overview of the grid, plus SETTINGS (including your personal [screen brightness](Screens-and-LCDs.md#screen-brightness)), PERF and (admins only) ADMIN. The top line says which Core you're linked to ("Linked to Station Core" or "Linked to Ship Core", plus its name). Weather and uptime sit in a small corner box. Alert rows have icons; if there are too many, tap **+n more** for the full list. There's no footer on HOME. |
| **OPS** | Autopilot routes, ports, flight options and log on ships. **AUTO-MINING** for miners that dig on their own, with **AUTOMINE OPTIONS** and **AUTOMINE FLEET** on a base (see [Automining](Automining.md#base-pages)). Map. **LINK** to reach another Core. **FLEET** on a leader while wingmen are following. |
| **PROD** | Refineries, autocraft, food, store trading. Nanobot Build and Repair / Drill and Fill if you run them. |
| **CARGO** | Inventory (including targets), docking and loadouts, dump. On a Station Core the cargo sub-tab is **DOCK**; ships and rovers say **LOADOUT**. |
| **PWR** | Power grid, lights, music, life support (rooms, airlocks, purge, environment). |
| **DEF** | Weapons, Threat Board, damage, security, shields. |
| **SYS** | General stuff, comms, log, **TUNE**, **WEAPONS** (including [idle turrets off](Defense.md#idle-turrets-off) on a base). On stations, **GENERAL** also holds the [ledger setting](#station-ledger). |

Some tabs only show up when they make sense. No food processor, no FOOD tab. No Defense Shields mod, no SHIELDS tab. Autopilot only shows on Ship Cores. **AUTO-MINING** shows on a base, and on any ship with drills.

Button names say what they do. Examples: **Auto Defense: On/Off**, **Defensive Mode: On/Off**, **Auto Warning**, **Pause Auto 5 min**, **Power Save**, **HUB +2 DOCKED**. The old "Red Alert" labels are now **Threat Alarm** (lights and alarms go red when you're under attack), **RED ALERT LIGHTS** (a lights-only preset), **AUTO RED LIGHTS: DAMAGE / SELF-DESTRUCT**, and **Red theme** for the colour theme. See [Defense](Defense.md) and [Alerts and security](Alerts-and-Security.md).

## CARGO > INV and DOCK

On **CARGO > INV** (or an Inventory LCD, or the wristpad) you can set a display-only target on any item. The **SHOW %** and **CRAFT STATUS** switches on this tab control the percentage and the AutoCraft status colours on the rows. See [Cargo sorting](Cargo-Sorting.md).

On a Station Core, **CARGO** shows **DOCK** rather than an empty LOADOUT page, with a note to link to the ship to edit its loadout. **SAVE TO LOADOUT** on the Build (projector) screen asks which docked ship to save to. See [Docking, unloading and loadouts](Docking-and-Loadouts.md).

## OPS > LINK

**OPS > LINK** lists every Core you have access to, with its distance. Docked Cores are on the list. So is any Core a broadcasting antenna can reach, on your side or theirs. A hop counts when either antenna reaches the other. Relays and laser hops count. A fighter with a Core and no antenna of its own can still connect to a mothership whose broadcasting antenna covers it.

A Core that can't be linked stays on the list with the reason where the button would be. Reasons include the antenna being off, not broadcasting, damaged, set to range 0, missing on both sides, or out of range. **ALL CORES** opens the full list. On this page the button for a Core you can reach is **CONNECT**.

The wristpad uses the same list when it isn't on a Core. See [Wristpad and holo HUD](Wristpad-and-Holo-HUD.md).

Ratwork does not add its own range cap by default. The antenna's broadcast range still applies. Admins can set a cap with `/ratwork antennacap <metres>` (`0` means no cap, and that is the default).

![Link list on the holo Hub](images/hub-ops-link.png)

*Simulated preview made from the mod's screen layout code. Not an in-game screenshot, so fonts and spacing are close but not exact.*

## Station ledger

On a Station Core, **SYS > LOG** records deposits, withdrawals and other item movements. To choose what the ledger records, open **SYS > GENERAL** and tap the **LEDGER** button to switch between modes.

| Mode | What it records |
|---|---|
| **FULL** | All ledger activity. This is the default. |
| **ERRORS** | Only problem entries, such as a ship moving items when the owner of the ship couldn't be determined. Routine deposits, withdrawals, drill collection and store sales are skipped. |
| **OFF** | No new ledger entries. |

Switching modes keeps entries that were already recorded. The setting is saved on that Station Core.

## Same Hub everywhere

The Control Hub LCD, the wristpad and the cockpit holo HUD all show the same Hub for the same Core. Learn it once.

## Disruptive buttons ask twice

Stuff like turning off a generator or locking doors needs a second tap within a few seconds (**CONFIRM?**). In the terminal, tick **Unlock disruptive actions** first.

## See also

- [What's new](Whats-New.md)
- [Touch screens and LCDs](Screens-and-LCDs.md)
- [Wristpad and holo HUD](Wristpad-and-Holo-HUD.md)
- [Server admin](Server-Admin.md)

[← Back to Home](index.md)
