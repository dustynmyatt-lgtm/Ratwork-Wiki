---
title: "What's new in 3.0.0"
layout: default
parent: Help
nav_order: 0
---

# What's new in 3.0.0: Rat Tap

**Ratwork Logistics 3.0.0** went up on the Workshop on December 4, 2026, around 7:46 PM CST (America/Chicago). The headline is in the name: Ratwork now has its own built-in touch engine, called **Rat Tap**. You no longer need [Touch Screen API](https://steamcommunity.com/sharedfiles/filedetails/?id=2668820525) for Ratwork.

This page is the short tour. Each section points at the topic page for the details.

## Rat Tap

Ratwork aims and clicks on its own now. Every LCD, Core, wristpad and holo works out of the box, with nothing extra to subscribe to.

- Still have Touch Screen API subscribed? That's fine. Other mods that use it keep working, and it doesn't conflict with Ratwork.
- Prefer the old aim path? Type `/ratwork touch engine tap`. The default is Rat Tap (`/ratwork touch engine rat`). `/ratwork touch` prints which one is on.
- Small labels are a bit larger, and text lines up on whole pixels, so the pad and LCDs read sharper.
- A Hub nobody is touching does less work. MAP, MUSIC and PERF still update live.
- Drag a list to scroll it. A quick tap still clicks.
- Scroll ticks and click sounds are heard only by you. Set them with `/ratwork touch sounds on|off|quiet|normal|loud`.

The "Touch API missing" nags are gone too.

See [Touch screens and LCDs](Screens-and-LCDs.md) and [Quick start](Quick-Start.md).

## Pointer

- On the wristpad and the seated holo HUD, the old round cursor is gone. You get an arrow the same size as the normal game cursor. The tip is the click point.
- If the tip ever looks off on your setup, type `/ratwork cursor calibrate` while you are aiming at a screen, put the tip on the dot, and click. `/ratwork cursor up`, `down`, `left` and `right` nudge it by hand. `/ratwork cursor reset` puts the built-in default back.
- Placed LCDs just use your normal crosshair. Nothing extra is drawn on them.
- The old pointer modes (`crosshair` / `dot` / `off`) are gone. There is just one pointer now.
- The pad **SETTINGS** page has a Pointer sensitivity control. The default is 0.5. If you already had a setting saved, it is kept.
- GPS markers hide while the pad is up, so you can actually read it. They come back when you lower it. Default is on. Toggle it with `/ratwork pad gps on|off`.

See [Wristpad and holo HUD](Wristpad-and-Holo-HUD.md).

## Quiet Radio

Nobody gets blasted with music because a faction mate hit play.

- Music is per player. What you play on your pad or holo is just for you.
- The base radio on a Hub LCD is only heard by people who turn on **Hear shared music**. It is off by default. You'll find it on the Hub **MUSIC** page and the pad **SETTINGS** page.
- **STOP** anywhere stops what *you* hear.
- **STOP RADIO FOR EVERYONE** on Hub MUSIC shuts the base radio off for everybody.
- Chat: `/ratwork music shared on|off | stop`.

See [Alarms, sound and music](Alarms-Sound-Music.md).

## Lighting

- **SHUFFLE** picks a random preset on a timer (default every 5 seconds; you can change it). It skips Blackout and White Light.
- **FLICKER** makes lights stutter on their own, each on its own rhythm. It can run with Shuffle.
- **SYNC FLICKER** is separate: the whole grid dips at once, like a real brownout (two rapid dips). Set how often it hits, every 1 to 10 seconds. It can't run at the same time as FLICKER. **CLEAR** turns both flicker modes off.
- Three new presets: **Synthwave**, **Deep Space** and **Toxic**.
- Lights voice is on by default now, and it talks from your screens.

See [Lighting](Lighting.md).

## Sound from your screens

Lighting voice, threat alarms and self-destruct warnings all play from your Ratwork LCDs. You don't need a sound block.

If you already have a sound block or a Ratwork Alarm set up, that path still takes over, so you won't hear things twice.

See [Alarms, sound and music](Alarms-Sound-Music.md).

## Night mode

When the sun goes down, night mode covers the shortfall in order: wind first, then hydrogen engines, then reactors, with batteries helping out. It steps back down when solar comes back.

- It waits a bit before switching, so it doesn't flip things on and off every few seconds.
- Wind is never switched off.
- Tag blocks **[Backup]** to limit it to just those. **[Manual]** and **[Renewable]** blocks are never touched.

See [Power](Power.md).

## Autopilot

- A new **AUTOPILOT** line on your HUD: cyan while flying, amber while waiting. Hiding the HUD hides it too.
- Tag lights **[Autopilot]** and they go green while flying and amber while waiting, then go back to how they were.
- New AP option: **Cancel with keys only**. When it's on, looking around with the mouse won't cancel AP. Off by default.
- New **Ratwork AP Log** LCD app, plus a plain-text **[AP Log]** LCD that plays nicely with HUD LCD mods.

See [Autopilot basics](Autopilot.md).

## Screens and cleanup

- Scroll fix: Craft, Priority, Power and MAP no longer draw over the Hub, and scrolling is smooth on every scroll screen.
- **HOME** got tidied up. The footer is gone, weather and uptime sit in a small corner box, and you get more alert rows (with icons). If there are too many, there's a **+n more** you can tap.
- The top line on HOME now says which Core you're linked to: "Linked to Station Core" or "Linked to Ship Core", plus its name.
- Clearer button names: **Auto Defense: On/Off**, **Defensive Mode: On/Off**, **Auto Warning**, **Pause Auto 5 min**, **Power Save**, **HUB +2 DOCKED**.
- The old "Red Alert" labels now say what they do: **Threat Alarm** (lights and alarms go red when you're under attack), **RED ALERT LIGHTS** (lights-only preset), **AUTO RED LIGHTS: DAMAGE / SELF-DESTRUCT**, and the colour theme is just **Red theme**.
- Pad **SYS > LOG** is easier to read. Events, activity and members are stacked, and rows don't run into the scrollbar.
- Buttons get a hover outline so you can see what you're about to tap.

See [Control Hub tabs](Control-Hub.md) and [Defense](Defense.md).

## Heads up

You don't need Touch Screen API for Ratwork anymore. Feel free to unsubscribe from it, unless another mod you use still needs it. After updating, do a full Space Engineers restart so the scripts recompile.

[Workshop: Ratwork Logistics](https://steamcommunity.com/sharedfiles/filedetails/?id=3831904142)

[← Back to Home](index.md)
