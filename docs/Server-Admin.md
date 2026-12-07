---
title: Server admin
layout: default
parent: Admin and servers
nav_order: 1
---

# Server admin notes

**Short version:** use the Workshop version (dedicated servers won't load local mods), restart the server after an update, and use HOME > ADMIN for world settings.

## Install on a server

- Add [Ratwork Logistics](https://steamcommunity.com/sharedfiles/filedetails/?id=3831904142) from the Workshop. Touch Screen API is not required for Ratwork from 3.0.0. Add it only if another mod on the server needs it.
- After an update, **restart the server**. If players build with a newer client version than the server has loaded, weird things happen. Restart fixes it.
- Works with in-game scripts disabled. No Programmable Blocks.
- Cores are a Programmable Block subtype, so a PB block limit may count them.

## HOME > ADMIN

Only admins see it. Server-wide, same values from any Hub.

![ADMIN server settings](images/hub-admin-settings.png)

*Simulated preview made from the mod's screen layout code. Not an in-game screenshot, so fonts and spacing are close but not exact.*

- **SETTINGS**: world config as toggles and steppers.
- **PLAYERS**: who's online. Kick, or ban/unban on dedicated. You can't hit yourself or someone at your rank or higher.

## HOME > PERF

Everyone can see it: server sim / UPS and what Ratwork itself is costing. `/ratwork perf` works too.

![PERF page](images/hub-perf.png)

*Simulated preview made from the mod's screen layout code. Not an in-game screenshot, so fonts and spacing are close but not exact.*

## Handy admin switches

- `/ratwork wristpad required on|off`: whether players need the wristpad item.
- `/ratwork lcdpopup on|off`: vanilla text popup on non-Ratwork LCDs.
- `/ratwork antennacap <metres>`: optional cap on using a Core through the antenna network (radio and laser relays count). `0` means no extra Ratwork cap, and that is the default. The antenna's own broadcast range still applies. Anyone can read the current value with `/ratwork antennacap`.
- Sort interval: the server won't sort faster than its configured minimum. The Core slider and Hub **TUNE** row start at that minimum and show the value that really runs. After you change the minimum in the config, `/ratwork reload` pushes it to players immediately.
- Core limit per player: if someone hits it, the message names the fix.
- Laser block limits: see each laser page.

See `/ratwork help` for the full admin list.

## See also

- [What's new](Whats-New.md)
- [Chat commands](Commands.md)
- [Mod compatibility](Mod-Compatibility.md)
- [Troubleshooting](Troubleshooting.md)

[← Back to Home](index.md)
