---
title: Touch screens and LCDs
layout: default
parent: Hub and screens
nav_order: 2
---

# Touch screens and LCDs

**Short version:** Rat Tap is built in, so there's nothing extra to subscribe to. On a placed LCD, your crosshair is the pointer. Look at a button, click. Scroll lists with the wheel or by dragging.

## Language

Ratwork screens can be shown in 7 languages: English, Español, Deutsch, Русский, Français, Português (Brasil) and Türkçe.

- Pick your language on the Setup screen, at the top of **HOME > SETTINGS** (the **LANGUAGE** picker), or with **Language** in **SYS > TUNE**.
- The choice is saved on your own PC, not on the Core, so it only changes your screens. It follows you across ships and servers, and other players keep their own language.
- It covers the Control Hub, standalone LCD apps, the wristpad, Options/Settings, alerts, menus, scroll lists, and ore, ingot and component names.
- Automining messages are translated too. Ship and grid names stay as you set them.
- The Setup screens, their buttons and the language picker tiles and flags are sized to be easy to read on LCDs.

## Screen brightness

Open **HOME > SETTINGS** and go to the **Brightness** row, below **Holo opacity**. Tap **-** or **+** to lower or raise the brightness in steps of 10 percentage points, from **50%** to **200%**.

![HOME > SETTINGS with the Brightness row and - and + buttons](images/hub-home-settings-brightness.png)

*Simulated preview made from the mod's screen layout code. Not an in-game screenshot, so fonts and spacing are close but not exact.*

- The default is **100%**, which leaves the screens looking the same as before this setting was added.
- It changes the wristpad, holo HUD, ship pad and Ratwork LCD apps.
- It is saved on your own PC and only changes your screens. Other players keep their own brightness.

## Rat Tap

From 3.0.0, Ratwork uses its own touch engine, called **Rat Tap**. It does the aiming and clicking itself. Every LCD, Core, wristpad and holo works out of the box.

- Still have Touch Screen API subscribed? No conflict. Other mods that use it keep working like before.
- If you really want the old way back, type `/ratwork touch engine tap`. The default is Rat Tap (`/ratwork touch engine rat`). `/ratwork touch` prints which engine is on.
- Scroll ticks and click sounds are heard only by you. Set them with `/ratwork touch sounds on|off|quiet|normal|loud`.
- Small labels are a bit larger, and text lines up on whole pixels, so screens read sharper.
- A Hub nobody is touching does less work. MAP, MUSIC and PERF still update live.
- Buttons get a hover outline so you can see what you're about to tap.

## Pointer

On a placed LCD, your normal crosshair is the pointer. Nothing extra is drawn on the screen.

The wristpad and seated holo HUD use a dark orange arrow with a dark outline, the same size as the game cursor. The tip is the click point. If it looks off, calibrate it — see [Wristpad and holo HUD](Wristpad-and-Holo-HUD.md). The old `/ratwork pointer` modes are gone.

## Hover tips

Off by default, saved on your own PC.

- `/ratwork tips hover`: rest your crosshair on a row and a small popup shows the details, like every missing material on a craft row.
- `/ratwork tips key`: rows with more info show a (!) while you hold CTRL.
- `/ratwork tips both` turns both on, `/ratwork tips off` turns them off. The key can be CTRL, ALT or SHIFT (`/ratwork tips key ctrl|alt|shift`).

## Coming back into range

If you flew away from the base and came back, Ratwork LCDs could show only the header with no data until a game restart. Screens now notice missing or old data and ask the server for a fresh copy once you're back in range.

## Lag finder

`/ratwork screens on` starts a client-side lag finder. `/ratwork screens` shows a table of each screen's draw time, redraws per second, and what keeps triggering them. `/ratwork screens off` stops it. It's off by default, shuts itself off after 10 minutes, and doesn't change how anything looks or behaves. See `/ratwork help` for the full command.

## Screens remember where you were

Each Ratwork LCD keeps its tab, page, sort and scroll across saves, relogs and multiplayer. Scrolling keeps list rows below the header and tabs, and off the page art. The header should stay put while you scroll, on every page and screen size. That covers the standalone apps (Autocraft, Inventory, Power, Power Drain, Ores, Alerts, Threat, Airlock, Lighting and Fleet) and the Hub, wristpad and holo pages that use the same list, including Craft, Priority, Power and MAP, and the ore priority list in a Hub **PROD > LINE** refinery panel. A 1x1 Autocraft is the tightest of these. **OPS > FLEET** opens on a wall Hub, and a saved LOG page comes back as LOG after a reload.

## Ratwork Fleet LCD

**Ratwork Fleet** is an app on any LCD's script list. It shows the same board as **OPS > FLEET**: a status strip, the wingman list, list arrows on a 1x1 screen, a footer of **N wingmen · N docked**, and **DOCK** / **LAUNCH** when the carrier is parked or holding. See [Fleet status and maps](Fleet-and-Map.md).

## Read only

Tick **Read only** on a display and nobody can press its buttons. Handy for public screens.

## One block per screen

Mount an Ores, Autocraft, Power (and so on) LCD on a refinery, assembler, reactor, battery or generator and it can show just that block, with an on/off button. Set it under **Dedicated block** in the LCD terminal.

## Touch on any screen

- Touch works on every vanilla screen: inset LCDs, corner, curved and transparent LCDs, cockpits, seats, consoles and button panels.
- Modded screens, such as banner LCDs, learn their touch area from the block itself the first time you aim at them, so they should just work.
- Really tiny screens, like button-panel keys and small console panels, show a clean little card with the app name, its status and a fill bar instead of a squished app. Use a bigger LCD for the full app.

As of 3.0.10, while you aim at a Ratwork screen, Ratwork keeps its own left-click and F blocks active. This fixes touch failing on Ratwork screens, such as AQD Banner LCDs, when another mod released left-click: the click could open the LCD's edit window instead of pressing the screen. Other mods' controls are not affected. See [Controls shared with other mods](Mod-Compatibility.md#controls-shared-with-other-mods).

## Corner and odd-shaped LCDs

Each Ratwork display has **Screen frame** (Auto / On / Off) and **Safe margin** (0–15%) in its terminal. Auto already handles corner, sloped and curved LCDs. Bump the margin if text hits the edge.

## First click on a new LCD

The first time you press F on a Ratwork LCD that hasn't finished registering yet, the game's Public Title window used to be able to stay open. Cleanup now also arms from where you are looking, so that first click is covered. F on other blocks (doors, refills) and anything with a tool in hand are unchanged.

## Other mods' LCDs

By default, clicking a non-Ratwork LCD doesn't pop open the vanilla text window. Admins can switch that with `/ratwork lcdpopup on|off`.

## See also

- [What's new](Whats-New.md)
- [Control Hub tabs](Control-Hub.md)
- [Blocks](Blocks.md)
- [Troubleshooting](Troubleshooting.md)

[← Back to Home](index.md)
