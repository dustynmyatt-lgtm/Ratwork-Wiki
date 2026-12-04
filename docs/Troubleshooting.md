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

## Wristpad won't open, or opens on LINK

On foot the pad always comes up. If it isn't on a Core you get a LINK screen (**NO CORE**) instead of NO SIGNAL. Pick a Core from the list. A row with no button tells you why: antenna off, not broadcasting, damaged, range 0, missing on both sides, or out of range. SIGNAL NOT FOUND on that screen means the remembered Core is out of local range. The list under it is still the Cores you can pick.

If it still won't open:

- Do you have the item (if the server requires it)?
- Hands busy? It stows your tool first, give it a second.
- Suit energy above 1%?
- Key conflict? `/ratwork padkey list` and rebind.

## Sorting isn't moving stuff

- Sorting is off by default.
- Is the box Locked, `[Manual]`, or missing a conveyor path?
- "No conveyor path" means exactly that.

## Autocraft says STALLED / BLOCKED

Read the reason on the row. Usually missing ingots or no free assembler. It retries on its own.

## Autopilot HOLDs

The reason is on the status line and in OPS > LOG. Fix it, press CONTINUE. Check the Nav block faces the right way (FRONT = nose, BOTTOM = belly). A wingman also holds if it can't hover, or if its leader is gone; it rejoins when the leader is back within 25 km.

**HOLDING: stop occupied by &lt;grid&gt;** means another ship is on that stop. Your own formed wingmen, ships you've docked or carried, and your own grid do not count. **HOLDING: player in path (&lt;name&gt;)** means someone is actually in the way. People standing on, mag-booted to, or seated in any ship of the same fleet do not count. After about 20 seconds the line adds **STUCK**. A wingman tries to rejoin the formation. A ship on its own keeps holding and shows the stuck alert. See [Wingman formation](Wingman.md).

## A ship is missing for a joining player

If a ship with a conveyor sorter set to **Drain All** failed to load when someone joined the world, that was a laser terminal-setup bug. Update the Ratwork Welding, Mining and Salvage Lasers and do a full Space Engineers restart. The lasers themselves work the same.

## Auto doors or an elevator mod

Auto doors should work on the game's own doors, including on a pasted-in grid. **VCZ Elevator Remastered** doors are left alone on purpose so that mod doesn't take the server down. Update Ratwork Logistics and do a full game restart (not just a world reload). See [Airlocks](Airlocks.md).

## List rows scroll up into the header on a 1x1 LCD

That's fixed. The header should stay put while you scroll, on every page and screen size. Update and do a full restart. See [Touch screens and LCDs](Screens-and-LCDs.md).

## Server weirdness after an update

Restart the server so it loads the new Workshop version.

## Still stuck?

Come find me on Discord (link on the Workshop page) with what you did and what the screen said.

## See also

- [FAQ](FAQ.md)
- [Server admin](Server-Admin.md)
- [Quick start](Quick-Start.md)

[← Back to Home](index.md)
