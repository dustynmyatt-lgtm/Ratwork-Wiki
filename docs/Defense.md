---
title: "Defense, Threat Board and shields"
layout: default
parent: Defense and security
nav_order: 1
---

# Defense, Threat Board and shields

**Short version:** DEF has the Threat Board radar, your weapons, AUTO defense, and shield controls if you run a shield mod.

- **Threat Board**: radar plus contact list. Also as its own LCD. **Threat Alarm** (lights and alarms go red when you're under attack) and **Auto Warning** toggles. The alert state is listed once (no doubled-up line). The radar sits in a centred square so it stays round and inside its panel on every screen size.
- **Auto Defense: On/Off** and **Defensive Mode: On/Off**.
- **Turret line-of-sight check**: a row on the main **DEF > ARMS** view. Only on grids with a Ratwork Core. No Core, vanilla turrets. This toggle does not apply to [Ratwork Combat Lasers](Combat-Lasers.md).
- **Auto Flares**, ammo cycling, force reload. With WeaponCore, weapons that use an **Energy** magazine are treated as power-only and aren't flagged as missing ammo. See [Mod compatibility](Mod-Compatibility.md).
- **Shields**: Defense Shields gets its own SHIELDS tab. Nerd's Shield Framework packs (O-yoroi, Midnight Shield Systems, others) get **ADDL SHIELDS**. Both show if you run both. Turning a generator off drops the field and it recharges from empty.

![ADDL SHIELDS tab](images/hub-addl-shields.png)

*Simulated preview made from the mod's screen layout code. Not an in-game screenshot, so fonts and spacing are close but not exact.*

Running [Ratwork Combat Lasers](Combat-Lasers.md)? They show up here too.

## Idle turrets off

On a static base, **IDLE TURRETS OFF** switches the base's turrets off to save performance when nothing is threatening it. It applies to vanilla turrets and WeaponCore turrets. It is **on by default for static bases** and doesn't switch off turrets on ships.

![SYS > WEAPONS on a base with IDLE TURRETS OFF and IDLE DELAY](images/hub-sys-weapons-idle-turrets.png)

*Simulated preview made from the mod's screen layout code. Not an in-game screenshot, so fonts and spacing are close but not exact.*

Find it on the base's **SYS > WEAPONS** page. When the Threat Board has been **CLEAR** for the **IDLE DELAY**, the eligible turrets switch off. The default delay is **30 seconds**. Use **-** and **+** next to **IDLE DELAY** to change it in steps of 5 seconds, from 5 to 600 seconds. The toggle also shows how many turrets are currently switched off by Ratwork.

The turrets switch back on immediately when:

- the Threat Board goes to **ALERT**, **ENGAGED** or **MISSILE**;
- the base takes damage (turrets stay awake for at least 30 seconds after a hit); or
- you turn **IDLE TURRETS OFF** off.

Only turrets that Ratwork switched off are switched back on. Turrets you switched off yourself stay off. If you switch a turret back on while the base is idle, it stays on. Turrets with a range longer than the Threat Board's 2.5 km detection range stay on. Ratwork's own mining, welding and salvaging tool turrets are not affected.

If the server's Threat Board is disabled, Ratwork does not switch turrets off for being idle. The setting and the list of switched-off turrets are saved on the Core.

## See also

- [What's new](Whats-New.md)
- [Combat Lasers](Combat-Lasers.md)
- [Alerts and security](Alerts-and-Security.md)
- [Mod compatibility](Mod-Compatibility.md)

[← Back to Home](index.md)
