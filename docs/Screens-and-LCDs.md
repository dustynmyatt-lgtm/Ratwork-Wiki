---
title: Touch screens and LCDs
layout: default
parent: Hub and screens
nav_order: 2
---

# Touch screens and LCDs

**Short version:** your crosshair is the pointer. Look at a button, click. Scroll lists with the wheel or by dragging. Needs Touch Screen API.

## Pointer

`/ratwork pointer crosshair` (default), `/ratwork pointer dot`, or `/ratwork pointer off`.

## Lag finder

`/ratwork screens on` starts a client-side lag finder. `/ratwork screens` shows a table of each screen's draw time, redraws per second, and what keeps triggering them. `/ratwork screens off` stops it. It's off by default, shuts itself off after 10 minutes, and doesn't change how anything looks or behaves. See `/ratwork help` for the full command.

## Screens remember where you were

Each Ratwork LCD keeps its tab, page, sort and scroll across saves, relogs and multiplayer. Scrolling keeps list rows below the header and tabs, and off the page art. The header should stay put while you scroll, on every page and screen size. That covers the standalone apps (Autocraft, Inventory, Power, Power Drain, Ores, Alerts, Threat, Airlock, Lighting and Fleet) and the Hub, wristpad and holo pages that use the same list. A 1x1 Autocraft is the tightest of these. **OPS > FLEET** opens on a wall Hub, and a saved LOG page comes back as LOG after a reload.

## Ratwork Fleet LCD

**Ratwork Fleet** is an app on any LCD's script list. It shows the same board as **OPS > FLEET**: a status strip, the wingman list, list arrows on a 1x1 screen, a footer of **N wingmen · N docked**, and **DOCK** / **LAUNCH** when the carrier is parked or holding. See [Fleet status and maps](Fleet-and-Map.md).

## Read only

Tick **Read only** on a display and nobody can press its buttons. Handy for public screens.

## One block per screen

Mount an Ores, Autocraft, Power (and so on) LCD on a refinery, assembler, reactor, battery or generator and it can show just that block, with an on/off button. Set it under **Dedicated block** in the LCD terminal.

## Corner and odd-shaped LCDs

Each Ratwork display has **Screen frame** (Auto / On / Off) and **Safe margin** (0–15%) in its terminal. Auto already handles corner, sloped and curved LCDs. Bump the margin if text hits the edge.

## Other mods' LCDs

By default, clicking a non-Ratwork LCD doesn't pop open the vanilla text window. Admins can switch that with `/ratwork lcdpopup on|off`.

## No touch?

If Touch Screen API is missing or out of date, screens go read-only. Everything still has a terminal (K menu) fallback.

## See also

- [Control Hub tabs](Control-Hub.md)
- [Blocks](Blocks.md)
- [Troubleshooting](Troubleshooting.md)

[← Back to Home](index.md)
