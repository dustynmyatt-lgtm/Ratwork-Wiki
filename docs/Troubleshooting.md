---
title: Troubleshooting
layout: default
parent: Help
nav_order: 2
---

# Troubleshooting

**First thing to try after any update:** a full Space Engineers restart (not just reloading the world). The scripts need to recompile.

## Screens don't respond to clicks

- Is Touch Screen API subscribed and enabled?
- Is the display set to **Read only**?
- Try `/ratwork pointer crosshair`.

## Screen says CORE OFFLINE

The reason is on the screen. Usually: no power, turned off, STANDBY (another Core runs this construct), or ERROR (wrong Core type, no owner, over the Core limit).

## Wristpad won't open

- Do you have the item (if the server requires it)?
- Hands busy? It stows your tool first, give it a second.
- Suit energy above 1%?
- SIGNAL NOT FOUND = too far. Get within 25 m or use a powered, broadcasting antenna on the Core's construct.
- Key conflict? `/ratwork padkey list` and rebind.

## Sorting isn't moving stuff

- Sorting is off by default.
- Is the box Locked, `[Manual]`, or missing a conveyor path?
- "No conveyor path" means exactly that.

## Autocraft says STALLED / BLOCKED

Read the reason on the row. Usually missing ingots or no free assembler. It retries on its own.

## Autopilot HOLDs

The reason is on the status line and in OPS > LOG. Fix it, press CONTINUE. Check the Nav block faces the right way (FRONT = nose, BOTTOM = belly). A wingman also holds if it can't hover, or if its leader is gone; it rejoins when the leader is back within 25 km. See [Wingman formation](Wingman.md).

## A ship is missing for a joining player

If a ship with a conveyor sorter set to **Drain All** failed to load when someone joined the world, that was a laser terminal-setup bug. Update the Ratwork Welding, Mining and Salvage Lasers and do a full Space Engineers restart. The lasers themselves work the same.

## Server weirdness after an update

Restart the server so it loads the new Workshop version.

## Still stuck?

Come find me on Discord (link on the Workshop page) with what you did and what the screen said.

## See also

- [FAQ](FAQ.md)
- [Server admin](Server-Admin.md)
- [Quick start](Quick-Start.md)

[← Back to Home](index.md)
