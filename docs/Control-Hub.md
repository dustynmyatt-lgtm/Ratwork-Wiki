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
| **HOME** | Overview of the grid, plus SETTINGS, PERF and (admins only) ADMIN. |
| **OPS** | Autopilot routes, ports, flight options and log on ships. Map. **LINK** to reach another Core. **FLEET** on a leader while wingmen are following. |
| **PROD** | Refineries, autocraft, food, store trading. Nanobot Build and Repair / Drill and Fill if you run them. |
| **CARGO** | Inventory, docking and loadouts, dump. |
| **PWR** | Power grid, lights, music, life support (rooms, airlocks, purge, environment). |
| **DEF** | Weapons, Threat Board, damage, security, shields. |
| **SYS** | General stuff, comms, log, tuning. |

Some tabs only show up when they make sense. No food processor, no FOOD tab. No Defense Shields mod, no SHIELDS tab. Autopilot only shows on Ship Cores.

## OPS > LINK

**OPS > LINK** lists every Core you have access to, with its distance. Docked Cores are on the list. So is any Core a broadcasting antenna can reach, on your side or theirs. A hop counts when either antenna reaches the other. Relays and laser hops count. A fighter with a Core and no antenna of its own can still connect to a mothership whose broadcasting antenna covers it.

A Core that can't be linked stays on the list with the reason where the button would be. Reasons include the antenna being off, not broadcasting, damaged, set to range 0, missing on both sides, or out of range. **ALL CORES** opens the full list. On this page the button for a Core you can reach is **CONNECT**.

The wristpad uses the same list when it isn't on a Core. See [Wristpad and holo HUD](Wristpad-and-Holo-HUD.md).

Ratwork does not add its own range cap by default. The antenna's broadcast range still applies. Admins can set a cap with `/ratwork antennacap <metres>` (`0` means no cap, and that is the default).

![Link list on the holo Hub](images/hub-ops-link.png)

*Simulated preview made from the mod's screen layout code. Not an in-game screenshot, so fonts and spacing are close but not exact.*

## Same Hub everywhere

The Control Hub LCD, the wristpad and the cockpit holo HUD all show the same Hub for the same Core. Learn it once.

## Disruptive buttons ask twice

Stuff like turning off a generator or locking doors needs a second tap within a few seconds (**CONFIRM?**). In the terminal, tick **Unlock disruptive actions** first.

## See also

- [Touch screens and LCDs](Screens-and-LCDs.md)
- [Wristpad and holo HUD](Wristpad-and-Holo-HUD.md)
- [Server admin](Server-Admin.md)

[← Back to Home](index.md)
