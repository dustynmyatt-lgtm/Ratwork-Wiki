---
title: Chat commands
layout: default
parent: Admin and servers
nav_order: 2
---

# Chat commands

**Short version:** type `/ratwork help` in game. That's the real, current list. Admin commands only show for admins.

- `/ratwork help`, `/ratwork help 2`, `/ratwork help <command>` for details.
- `/ratwork padkey <key>` / `/ratwork holokey <key>`, and `list` to see valid key names.
- `/ratwork touch` — status. `/ratwork touch engine rat|tap` switches the touch engine (Rat Tap is the default). `/ratwork touch sounds on|off|quiet|normal|loud` sets scroll-tick and click volume (only you hear them).
- `/ratwork cursor calibrate` — put the arrow tip on the dot and click. `up|down|left|right` nudge it; `reset` restores the default.
- `/ratwork pad gps on|off` — hide GPS markers while the pad is up (on by default).
- `/ratwork music shared on|off | stop` — hear the base radio, or stop what you hear. See [Alarms, sound and music](Alarms-Sound-Music.md).
- `/ratwork tips off|hover|key|both` — hover tips on Ratwork screens (off by default, saved on this PC). `/ratwork tips key ctrl|alt|shift` picks the key. See [Touch screens and LCDs](Screens-and-LCDs.md).
- `/ratwork screens on` / `off` — lag finder (off by default, auto-off after 10 minutes)
- `/ratwork perf`
- `/ratwork antennacap` — read the optional antenna control cap. Admins: `/ratwork antennacap <metres>` (`0` = no cap, the default)
- `/ratwork reload` — admins: re-sends the server config to players (for example after changing the minimum sort interval)
- `/ratwork simple` — all pad tabs always show; this just tells you that

Laser mods have their own: `/mininglaser help`, `/weldinglaser limit`.

I'm not copying the full list here on purpose. `/ratwork help` is always up to date, this page might not be.

## See also

- [What's new](Whats-New.md)
- [Server admin](Server-Admin.md)
- [Wristpad and holo HUD](Wristpad-and-Holo-HUD.md)
- [Touch screens and LCDs](Screens-and-LCDs.md)

[← Back to Home](index.md)
