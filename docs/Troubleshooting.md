---
title: Troubleshooting
layout: default
parent: Help
nav_order: 2
---

# Troubleshooting

**First thing to try after any update:** a full Space Engineers restart (not just reloading the world). The scripts need to recompile.

## Screens don't respond to clicks

- Is the display set to **Read only**?
- Did you do a full Space Engineers restart after updating to 3.0.0?
- Type `/ratwork touch` and check the engine. The default is Rat Tap (`rat`), which needs no extra mod. If you switched to `/ratwork touch engine tap` and Touch Screen API isn't in the world, switch back with `/ratwork touch engine rat`.

## Screen says CORE OFFLINE

The reason is on the screen. Usually: no power, turned off, STANDBY (another Core runs this construct), or ERROR (wrong Core type, no owner, over the Core limit).

## The arrow tip doesn't sit on the click

On the wristpad and holo, the tip should be the click point. If it looks off, aim at a screen and type `/ratwork cursor calibrate`. Put the tip on the yellow dot and click. `/ratwork cursor up`, `down`, `left` and `right` nudge it. `/ratwork cursor reset` restores the default. See [Wristpad and holo HUD](Wristpad-and-Holo-HUD.md).

## Camera stuck after loading with the pad up

That's fixed in 3.0.0. After a full restart, loading a save made with the pad raised should put you back in the normal camera. You shouldn't need F6.

## Wristpad won't open, or opens on LINK

On foot the pad always comes up. If it isn't on a Core you get a LINK screen (**NO CORE**) instead of NO SIGNAL. Pick a Core from the list. A row with no button tells you why: antenna off, not broadcasting, damaged, range 0, missing on both sides, or out of range. SIGNAL NOT FOUND on that screen means the remembered Core is out of local range. The list under it is still the Cores you can pick.

If it still won't open:

- Do you have the item (if the server requires it)?
- Hands busy? It stows your tool first, give it a second.
- Suit energy above 1%?
- Key conflict? `/ratwork padkey list` and rebind.

## An AutoMine miner won't launch or is waiting

- **NEEDS FOCUS LENS:** the miner has no [Focus Lenses](Automining.md#focus-lenses). Put lenses in the base storage or the miner, or check whether Focus Lenses are meant to be on in your world.
- **HOSTILES NEAR** or **HOSTILE HOLD:** the card names the hostile. See [Hostiles](Automining.md#hostiles).
- **INACTIVE:** switch the miner back to active on **AUTOMINE FLEET**.
- **Waiting to dock:** the miner is waiting for its turn or for its [home pad](Automining.md#enrolling-miners-and-home-pads) to free up. Check its antenna status and its card on **AUTOMINE FLEET**. If it keeps waiting near the pad with **DOCKING LIMIT** set to **OFF**, it moves to its own holding slot above the base and docks once its pad and path are clear. See [Launching and docking traffic](Automining.md#launching-and-docking-traffic) and [Holding slots above the base](Automining.md#holding-slots-above-the-base).
- **ENROLL refuses a ship:** check that the ship isn't already enrolled at another base, that the chosen pad isn't another miner's home, and that the base has fewer than 24 miners.

## A ship or AutoMine miner won't unload

- Use **DUMP ALL CARGO** on the ship's **CARGO > DUMP** page. At a Ratwork base this works even when Sorting is off, and AutoMine uses it too.
- The dump result says why any cargo was left aboard. Check the conveyor connection between the ship and the base, and make sure the base has unlocked containers that accept those items. See [Dumping cargo](Docking-and-Loadouts.md#dumping-cargo).
- An AutoMine miner showing **loadout refilling** waits at most 2 minutes for its loadout. On versions before 3.0.9, ice moving through O2/H2 generators could keep it waiting longer.

## Miners keep waiting above the base

- Make sure each miner has its own [home pad](Automining.md#enrolling-miners-and-home-pads) and that the pad is unoccupied.
- A miner showing **WAITING TO DOCK** on its antenna is waiting for its turn or for a clear path down. This is normal waiting and doesn't send a MAYDAY.

## Clicks close another mod's menu

Update to Ratwork Logistics 3.0.9 or later and do a full game restart. Ratwork now releases only the controls it blocked itself. See [Controls shared with other mods](Mod-Compatibility.md#controls-shared-with-other-mods).

## Clicking a Ratwork screen opens the LCD edit window

Update to Ratwork Logistics 3.0.10 or later and do a full game restart. This fixes touch failing when another mod releases left-click, including on AQD Banner LCDs. See [Touch on any screen](Screens-and-LCDs.md#touch-on-any-screen).

## Turrets on my base are switched off

If the base is static and the Threat Board is clear, **IDLE TURRETS OFF** may have switched them off to save performance. They switch back on when there's a threat or the base takes damage. To stop this, turn the option off on **SYS > WEAPONS**. See [Idle turrets off](Defense.md#idle-turrets-off).

## Sorting isn't moving stuff

- Sorting is off by default.
- Is the box Locked, `[Manual]`, or missing a conveyor path?
- "No conveyor path" means exactly that.
- On a dedicated server, sorting won't run faster than the server's minimum. The Core slider and Hub **TUNE** row now start at that minimum and show the value that really runs. If you just changed the minimum in the config, `/ratwork reload` (or a server restart) pushes it to players. See [Cargo sorting](Cargo-Sorting.md).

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

## The wrong alert sound plays in multiplayer

That was a timing issue: the Play command could go out before the new sound had synced. It's fixed in the December 6 update — update and do a full restart. There's a half-second delay before Play in multiplayer only; single player has no delay. If it still happens, note the block, the alert and roughly what the ping was. See [Alarms, sound and music](Alarms-Sound-Music.md).

## The Public Title window stays open when I press F on a Ratwork LCD

The first click on a screen that hadn't finished registering could leave the game's Public Title window open. That's fixed in the December 6 update. F on other blocks (doors, refills) and anything with a tool in hand is unchanged. See [Touch screens and LCDs](Screens-and-LCDs.md).

## A ship spins or hovers over a docking pad

Make sure you're on Ratwork Logistics 3.0.4 or later; the **OS Version** strip on the wristpad and LCDs shows the version. This release improves docking on vertical and angled planet ports. If your ship has several connectors and picks the wrong one, add `[dock]` to the name of the connector you want it to use. See [Docking on planets](Autopilot.md#docking-on-planets).

## A ship turns upside down or logs CANT DOCK on a planet pad

Make sure you're on Ratwork Logistics 3.0.5 or later. Before lining up at a planet port, the autopilot checks that the ship's lift thrusters can hold it at the docking angle, and switches to another safe connector if they can't. If no connector is safe, the ship holds position and logs **CANT DOCK** with the reason. See [Docking on planets](Autopilot.md#docking-on-planets).

## Multiplayer clients crash near a large base

If players crashed when loading or approaching a large station in multiplayer, that was fixed in 3.0.1. Core settings, ledger and workplace data now live in world storage instead of per-block storage, so large bases no longer corrupt multi-part grid streams. Existing worlds migrate automatically on load. Update the mod on the server and on clients, then restart.

## Server weirdness after an update

Restart the server so it loads the new Workshop version.

## Still stuck?

Come find me on [Discord](https://discord.gg/DkSFFa6ge) with what you did and what the screen said.

## See also

- [What's new](Whats-New.md)
- [FAQ](FAQ.md)
- [Server admin](Server-Admin.md)
- [Quick start](Quick-Start.md)

[← Back to Home](index.md)
