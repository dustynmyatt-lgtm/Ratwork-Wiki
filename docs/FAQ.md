---
title: FAQ
layout: default
parent: Help
nav_order: 1
---

# FAQ

**Do I need Programmable Blocks or scripts enabled?**
No. One Core block, no PBs. Works with scripts disabled.

**Do I need Touch Screen API?**
No. From 3.0.0, Ratwork uses its own built-in touch engine, Rat Tap. Every LCD, Core, wristpad and holo works without Touch Screen API. Keep it subscribed only if another mod needs it, or if you want `/ratwork touch engine tap`. See [What's new](Whats-New.md).

**Does SET TARGET make assemblers build that item?**
No. Inventory targets are display only. They never drive autocraft, refining or sorting. If you want the assemblers to keep a stock, set an autocraft quota. If you have a quota and no inventory target, the inventory card uses that amount and marks it *auto*. See [Cargo sorting](Cargo-Sorting.md).

**Why isn't anything happening?**
Everything starts off. Turn on Sorting, autocraft and so on yourself. See [Quick start](Quick-Start.md).

**Station Core or Ship Core?**
Station Core on stations, Ship Core on ships. Wrong one = WRONG CORE.

**Two Cores on one ship?**
One runs it, the other goes STANDBY.

**How do I stop Ratwork touching a block?**
Put `[Manual]` in its name or tick Ratwork: Manual.

**Will autopilot crash my ship?**
It tries really hard not to, and HOLDs when unsure. I still can't guarantee it. Ride along the first few times.

**How do I fly ships in formation?**
On the wingman, open **ROUTE > ASSIST > FORMATION**, pick a slot, then pick a leader within 1 km. See [Wingman formation](Wingman.md).

**Can I dock wingmen on my carrier?**
Yes, when that carrier is parked or holding. **DOCK** and **LAUNCH** are on the leader's **OPS > FLEET** board and on a **Ratwork Fleet** LCD. A moving carrier isn't supported yet. See [Wingman formation](Wingman.md).

**The wristpad used to say NO SIGNAL.**
On foot it still opens. You get a LINK screen and pick a Core. See [Wristpad and holo HUD](Wristpad-and-Holo-HUD.md).

**What happened to simple mode on the pad?**
All pad tabs always show now, same as the Hub. `/ratwork simple` just tells you that. See [Wristpad and holo HUD](Wristpad-and-Holo-HUD.md).

**Do elevator mods crash the server?**
**VCZ Elevator Remastered** shouldn't. Ratwork leaves those elevator doors alone. Auto doors still work on the game's own doors. After updating, do a full game restart. See [Airlocks](Airlocks.md).

**A ship vanished when I joined a world.**
If that ship had a conveyor sorter set to Drain All, an older Welding, Mining or Salvage Laser build could stop the game loading it for joining players. Update those mods and do a full game restart. The lasers themselves work the same.

**Where's the full command list?**
`/ratwork help` in game.

**Can I put it in a modpack?**
Link to the Workshop page in a collection. Please don't reupload it.

## See also

- [What's new](Whats-New.md)
- [Troubleshooting](Troubleshooting.md)
- [Quick start](Quick-Start.md)

[← Back to Home](index.md)
