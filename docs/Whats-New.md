---
title: "What's new"
layout: default
parent: Help
nav_order: 0
---

# What's new

**Ratwork Logistics** went up on the Workshop on December 7, 2026, at 3:00 PM CST (America/Chicago). This covers a carrier fix for docked miners on the autopilot, two new switches on the inventory screens, and a hotfix for the ore list on the Hub.

This page is the short tour. Each section points at the topic page for the details.

## Carriers keep their docked miners

When a ship leaves a pad, the autopilot unlocks the connector it is parked on and backs out. On a carrier it could grab the first locked connector it found, and that could be the one holding a miner. The miner got dropped, and the carrier could back out along the wrong direction. Now the autopilot only lets go of the connector docked to the **station or pad** you are leaving (your saved home or dock connector first), never one that holds a ship docked to you.

- **Carrier with docked miners, not docked anywhere:** nothing gets unlocked, the miners ride along, and it moves on to the next step of the route.
- **Carrier docked to a station and carrying miners:** only the station connector is released. The miners stay put.
- **A normal ship docked to a station** behaves as before.
- The same rule applies to the cargo-stop checks, rover docking and the jump check, so a carrier with miners is no longer treated as docked to another grid when you jump.

See [Autopilot](Autopilot.md) and [Docking, unloading and loadouts](Docking-and-Loadouts.md).

## Inventory screens: SHOW % and CRAFT STATUS

With a target on a lot of rows, the extra percentage made the list busy. Two new switches sit on the Inventory LCD and on the Hub **CARGO > INV** tab, under SORT / CONTAINERS on touch screens. Both are saved per screen.

- **SHOW %** turns the percentage next to *have / target* on or off. It is **off** by default, so rows read as a clean "1.2k / 2k". The thin bar under the row still shows how full the target is, and the full percentage is still in the item's detail panel.
- **CRAFT STATUS** colours the amount and the bar of an item kept stocked by AutoCraft: **green** = stocked (at or above the quota), **orange** = being crafted (queued or in an assembler), **red** = can't craft right now (missing material, no assembler for it, blocked or stalled). Paused targets, and AutoCraft being off, keep the normal colours. It is **on** by default.

Each LCD remembers its own choice, and it syncs in multiplayer like the rest of the saved screen view. Screens you already had switch to the clean look and the status colours after the update.

See [Cargo sorting](Cargo-Sorting.md).

## Hotfix: ore list scroll on the Hub

On **Hub PROD > LINE**, with a refinery open, the ore priority list at the bottom of the panel would not scroll, so ores further down stayed off the screen. The same happened on a wide (2-panel) Hub. The machine list behind the panel was still taking the scroll wheel and drag. It now leaves them alone while the panel is open, and the ore list has up / down arrows for wall LCDs that don't have a wheel.

See [Refineries and ore priority](Refineries.md).

## Heads up

Fully restart the game (or the dedicated server) after updating so the scripts recompile.

[Workshop: Ratwork Logistics](https://steamcommunity.com/sharedfiles/filedetails/?id=3831904142)

## Earlier: December 6, 2026

**Ratwork Logistics** went up on the Workshop on December 6, 2026, around 4:01 PM CST (America/Chicago). This covered inventory targets, a station cargo-tab fix, Save to Loadout on the Build screen, and three bug fixes people ran into.

### Inventory targets

On the Inventory screen, the Hub **CARGO > INV** page or the wristpad, pick any item and press **SET TARGET**. Ores, ingots, components, ammo, tools, anything.

- The number pad takes **k** (thousands) and **M** (millions), so 50k or 2M is quick to type. **CLEAR TARGET** removes it.
- The card then shows *have / target* and a percent, with a thin bar under it. Amber under 50%, normal 50 to 99%, green at 100% and up. The bar stops at 100%, but the number keeps counting if you go over.
- No target set but you have an autocraft quota? The card uses that amount and marks it *auto*.
- It is **display only**. It never drives autocraft, refining or sorting, so you can set a target without changing how anything behaves.
- Saved with the Core, carried by Core presets, and old saves just load with no targets. Fits the 1x1 screen, the wristpad and the holo.

See [Cargo sorting](Cargo-Sorting.md).

### Station cargo tab and Save to Loadout

- On a **Station** Core the CARGO sub-tab is **DOCK** again. Loadouts only exist on ship and rover Cores, so a station showed an empty LOADOUT page. There is now a short note on that page telling you to link to the ship to edit its loadout. Ships and rovers still say **LOADOUT**.
- **SAVE TO LOADOUT** on the Build (projector) screen now asks which docked ship to save to. Pick one and the projection's full component list is merged into that ship's loadout (it raises amounts, it never lowers them). No docked ship with a Core? You get a small note instead of the button. Works on station projectors too, and fits the 1x1, pad and holo.

See [Docking, unloading and loadouts](Docking-and-Loadouts.md).

### Sort interval on dedicated servers

The server was already refusing to sort faster than its minimum, but the Core screen and slider still let you pick 2 seconds, so it looked like the setting was ignored. Now the server clamps whatever a client sends (slider, Hub **TUNE**, imported Core presets), and the slider and TUNE row start at the server's minimum and show the value that really runs. If the minimum is high, the slider stretches so it still has a range. Changed the minimum in the config? **`/ratwork reload`** now pushes it to players straight away.

See [Cargo sorting](Cargo-Sorting.md) and [Server admin](Server-Admin.md).

### Wrong alert sound in multiplayer

The game syncs a sound block's selected sound slowly, but the Play command goes out instantly, so on other players' machines the block sometimes played the *previous* sound. Now the sound (and its volume and loop) are set first and Play follows half a second later in multiplayer. Single player has no delay. This covers the Alarm blocks, the self destruct and shield sirens, and the music and voice lines on sound blocks. Screen audio on LCDs sends the sound and the trigger together, so it did not have this problem.

When several different alerts first appear in the very same moment, only the most severe is voiced. That's on purpose, so you don't get a wall of speech.

See [Alarms, sound and music](Alarms-Sound-Music.md).

### Public Title window on the first click

The first time you pressed F on a Ratwork LCD that had not finished registering yet, the game's Public Title window could stay open. Cleanup now also arms from where you are looking, so that first click is covered. F on other blocks (doors, refills) and anything with a tool in hand are unchanged.

See [Touch screens and LCDs](Screens-and-LCDs.md).

## Earlier: 3.0.0 Rat Tap (December 4, 2026)

**Ratwork Logistics 3.0.0** went up on the Workshop on December 4, 2026, around 7:46 PM CST (America/Chicago). The headline is in the name: Ratwork now has its own built-in touch engine, called **Rat Tap**. You no longer need [Touch Screen API](https://steamcommunity.com/sharedfiles/filedetails/?id=2668820525) for Ratwork.

### Rat Tap

Ratwork aims and clicks on its own now. Every LCD, Core, wristpad and holo works out of the box, with nothing extra to subscribe to.

- Still have Touch Screen API subscribed? That's fine. Other mods that use it keep working, and it doesn't conflict with Ratwork.
- Prefer the old aim path? Type `/ratwork touch engine tap`. The default is Rat Tap (`/ratwork touch engine rat`). `/ratwork touch` prints which one is on.
- Small labels are a bit larger, and text lines up on whole pixels, so the pad and LCDs read sharper.
- A Hub nobody is touching does less work. MAP, MUSIC and PERF still update live.
- Drag a list to scroll it. A quick tap still clicks.
- Scroll ticks and click sounds are heard only by you. Set them with `/ratwork touch sounds on|off|quiet|normal|loud`.

The "Touch API missing" nags are gone too.

See [Touch screens and LCDs](Screens-and-LCDs.md) and [Quick start](Quick-Start.md).

### Pointer

- On the wristpad and the seated holo HUD, the old round cursor is gone. You get an arrow the same size as the normal game cursor. The tip is the click point.
- If the tip ever looks off on your setup, type `/ratwork cursor calibrate` while you are aiming at a screen, put the tip on the dot, and click. `/ratwork cursor up`, `down`, `left` and `right` nudge it by hand. `/ratwork cursor reset` puts the built-in default back.
- Placed LCDs just use your normal crosshair. Nothing extra is drawn on them.
- The old pointer modes (`crosshair` / `dot` / `off`) are gone. There is just one pointer now.
- The pad **SETTINGS** page has a Pointer sensitivity control. The default is 0.5. If you already had a setting saved, it is kept.
- GPS markers hide while the pad is up, so you can actually read it. They come back when you lower it. Default is on. Toggle it with `/ratwork pad gps on|off`.

See [Wristpad and holo HUD](Wristpad-and-Holo-HUD.md).

### Quiet Radio

Nobody gets blasted with music because a faction mate hit play.

- Music is per player. What you play on your pad or holo is just for you.
- The base radio on a Hub LCD is only heard by people who turn on **Hear shared music**. It is off by default. You'll find it on the Hub **MUSIC** page and the pad **SETTINGS** page.
- **STOP** anywhere stops what *you* hear.
- **STOP RADIO FOR EVERYONE** on Hub MUSIC shuts the base radio off for everybody.
- Chat: `/ratwork music shared on|off | stop`.

See [Alarms, sound and music](Alarms-Sound-Music.md).

### Lighting

- **SHUFFLE** picks a random preset on a timer (default every 5 seconds; you can change it). It skips Blackout and White Light.
- **FLICKER** makes lights stutter on their own, each on its own rhythm. It can run with Shuffle.
- **SYNC FLICKER** is separate: the whole grid dips at once, like a real brownout (two rapid dips). Set how often it hits, every 1 to 10 seconds. It can't run at the same time as FLICKER. **CLEAR** turns both flicker modes off.
- Three new presets: **Synthwave**, **Deep Space** and **Toxic**.
- Lights voice is on by default now, and it talks from your screens.

See [Lighting](Lighting.md).

### Sound from your screens

Lighting voice, threat alarms and self-destruct warnings all play from your Ratwork LCDs. You don't need a sound block.

If you already have a sound block or a Ratwork Alarm set up, that path still takes over, so you won't hear things twice.

See [Alarms, sound and music](Alarms-Sound-Music.md).

### Night mode

When the sun goes down, night mode covers the shortfall in order: wind first, then hydrogen engines, then reactors, with batteries helping out. It steps back down when solar comes back.

- It waits a bit before switching, so it doesn't flip things on and off every few seconds.
- Wind is never switched off.
- Tag blocks **[Backup]** to limit it to just those. **[Manual]** and **[Renewable]** blocks are never touched.

See [Power](Power.md).

### Autopilot

- A new **AUTOPILOT** line on your HUD: cyan while flying, amber while waiting. Hiding the HUD hides it too.
- Tag lights **[Autopilot]** and they go green while flying and amber while waiting, then go back to how they were.
- New AP option: **Cancel with keys only**. When it's on, looking around with the mouse won't cancel AP. Off by default.
- New **Ratwork AP Log** LCD app, plus a plain-text **[AP Log]** LCD that plays nicely with HUD LCD mods.

See [Autopilot basics](Autopilot.md).

### Screens and cleanup

- Scroll fix: Craft, Priority, Power and MAP no longer draw over the Hub, and scrolling is smooth on every scroll screen.
- **HOME** got tidied up. The footer is gone, weather and uptime sit in a small corner box, and you get more alert rows (with icons). If there are too many, there's a **+n more** you can tap.
- The top line on HOME now says which Core you're linked to: "Linked to Station Core" or "Linked to Ship Core", plus its name.
- Clearer button names: **Auto Defense: On/Off**, **Defensive Mode: On/Off**, **Auto Warning**, **Pause Auto 5 min**, **Power Save**, **HUB +2 DOCKED**.
- The old "Red Alert" labels now say what they do: **Threat Alarm** (lights and alarms go red when you're under attack), **RED ALERT LIGHTS** (lights-only preset), **AUTO RED LIGHTS: DAMAGE / SELF-DESTRUCT**, and the colour theme is just **Red theme**.
- Pad **SYS > LOG** is easier to read. Events, activity and members are stacked, and rows don't run into the scrollbar.
- Buttons get a hover outline so you can see what you're about to tap.

See [Control Hub tabs](Control-Hub.md) and [Defense](Defense.md).

### Heads up (3.0.0)

You don't need Touch Screen API for Ratwork anymore. Feel free to unsubscribe from it, unless another mod you use still needs it. After updating, do a full Space Engineers restart so the scripts recompile.

[← Back to Home](index.md)
