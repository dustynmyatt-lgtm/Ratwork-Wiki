---
title: Automining
layout: default
parent: Flight and autopilot
nav_order: 6
---

# Automining: miners that dig on their own

**Short version:** dock a ship with drills (or a Ratwork Mining Laser) and a Ratwork Nav block at your base. On the base Hub, open **OPS > AUTO-MINING > AUTOMINE FLEET** and tap **AUTOMINE** on that miner. The base scans for ore, the miner flies out, digs, comes home to unload, and goes again.

**On this page:** [Getting started](#getting-started) · [AUTOMINE OPTIONS](#automine-options) · [AUTOMINE FLEET](#automine-fleet) · [Enrollment and home pads](#enrolling-miners-and-home-pads) · [Launching and docking](#launching-and-docking-traffic) · [Fleet lights](#fleet-lights) · [Hostiles](#hostiles) · [Focus Lenses](#focus-lenses) · [Sharing deposits](#miners-sharing-deposits) · [Laser mining](#mining-with-a-mining-laser)

![OPS > AUTO-MINING, AUTOMINE FLEET page on the base Hub](images/hub-ops-automine-fleet.png)

*Simulated preview made from the mod's screen layout code. Not an in-game screenshot, so fonts and spacing are close but not exact.*

## Getting started

1. Build a miner: a ship with drills, or with a Ratwork [Mining Laser](Mining-Laser.md), plus a Ship Core and a Ratwork **Nav** block.
2. Dock it at your base.
3. On the base Hub, go to **OPS > AUTO-MINING > AUTOMINE FLEET**. Your docked miner is listed there.
4. Tap **AUTOMINE** on that miner, or use [**ENROLL**](#enrolling-miners-and-home-pads) to add a nearby ship first.

The base scans for ore around itself, with no ore detector needed. Any ore can be the target, Ice included. The miner flies out, digs, comes back to the same pad, unloads everything, refills, charges up and goes again.

## Base pages

On a base, **OPS > AUTO-MINING** has two main pages. Both are available on the Control Hub, wristpad, holo HUD and LCDs.

| Page | What it's for |
|---|---|
| [**AUTOMINE OPTIONS**](#automine-options) | Base-wide mining settings, no-mine zones and defaults for new miners. Opens the [DEPOSITS](#the-deposits-view) list and the MINING SURVEY map. |
| [**AUTOMINE FLEET**](#automine-fleet) | Control every miner of the base, all at once or one by one, whether it's docked or out mining. |

These replace the earlier **MINERS** and **BASE** tabs. DEPOSITS and MINING SURVEY are now opened from AUTOMINE OPTIONS.

## AUTOMINE OPTIONS

![OPS > AUTO-MINING, AUTOMINE OPTIONS page on the base Hub](images/hub-ops-automine-options.png)

*Simulated preview made from the mod's screen layout code. Not an in-game screenshot, so fonts and spacing are close but not exact.*

- **Scan status and SCAN NOW:** shows the latest scan and how many deposits it found. Every miner of the base uses this same deposit list. **SCAN NOW** starts a fresh scan.
- **SCAN RANGE:** how far the base scans for ore, measured from the base Core.
- **ON-DEMAND (all miners mine what the base is short of):** turns on-demand mining on or off for all of the base's miners. See [AUTO DEMAND](#auto-demand).
- **SPLIT DEMAND:** on by default. Shares the ores the base is short of among your on-demand miners. See [SPLIT DEMAND](#split-demand).
- **DOCKING LIMIT** and **LAUNCH LIMIT:** how many miners can dock or launch at the same time. Both default to 1. See [Launching and docking traffic](#launching-and-docking-traffic).
- **HOSTILE HOLD:** on by default. Keeps miners at the base while hostiles are near. See [Hostiles](#hostiles).
- **SPARE LENSES** (under **BASE (all miners)**): spare [Focus Lenses](#focus-lenses) each laser carries, 3 by default.
- **DEPOSITS** and **MINING SURVEY:** open the deposit list or the survey map. Use `< BACK TO AUTOMINE OPTIONS` to return.
- **BASE (all miners)**, **NO-MINE ZONES:** the safe radius and areas where miners shouldn't dig. See [Zones](#zones).
- **DEFAULTS FOR NEW MINERS:** **DEFAULT ORE**, **COME HOME AT CARGO**, and the battery and hydrogen levels before leaving the pad.

Scroll down to see the rest of the page on smaller screens.

<a id="the-miners-view"></a>

## AUTOMINE FLEET

Lists each miner of the base once, docked or out mining. A base can run up to **24 miners**. A ship with two Cores still appears only once. Each miner is a card with its name, drill count, home pad, status, cargo, battery, current ore list and on-demand setting, plus a badge: **RUNNING**, **STOPPED**, **RECALLING**, **HOME** or **INACTIVE**. Tap a card outside its buttons to open that miner's settings.

Commands on this page work while miners are away from the base. Fleet-wide commands include every miner assigned to that base, except inactive miners (see **ACTIVE / INACTIVE** below). A base doesn't control miners that belong to another base.

| Top bar | What it does |
|---|---|
| **SEND ALL** | Starts automining on every eligible miner docked at the base that you may control. Reports how many miners couldn't start and why. |
| **SET ORE ALL** | Opens ore choices under the top bar to change the ore list for all miners. |
| **RECALL ALL** | Calls the base's miners home, including inactive ones. |
| **ON-DEMAND ALL** | Turns on-demand mining on for all miners, or off if every miner already has it on. |
| **HOSTILE HOLD** | Turns waiting at the base because of hostiles on or off. See [Hostiles](#hostiles). |
| **MUTE MINERS** | Silences the Ratwork voice lines and alert sounds of automining miners. Off by default, so sounds play. It's saved on your own PC and only affects you. |
| **FLEET LIGHTS** | Sets the same [lighting preset](Lighting.md) on the base's miners. Default **OWN**. See [Fleet lights](#fleet-lights). |
| **ENROLL** | Lists nearby ships that aren't enrolled. The number in brackets is how many are available. See [Enrolling miners and home pads](#enrolling-miners-and-home-pads). |

| Miner button | What it does |
|---|---|
| **AUTOMINE** | Shown on a docked miner that isn't automining yet. Starts it. |
| **START** | Starts or resumes an autominer. |
| **ABORT** | Ends the mining job and sends the miner home. If it's already docked, it just clears the job. |
| **RECALL** | Climb out, fly home, dock, unload and stay. |
| **ORE** | Opens ore choices right under that miner. |
| **ON-DEMAND** | Turns [AUTO DEMAND](#auto-demand) on or off for that miner. When it's on and the base has assigned an ore, the card shows it, for example `DEMAND: Iron`. |

Below those buttons, each miner has three more:

| Miner button | What it does |
|---|---|
| **ACTIVE · SET INACTIVE** / **INACTIVE · SET ACTIVE** | Switches the miner between active and inactive. An inactive miner stays on the list but fleet-wide commands skip it, except **RECALL ALL**. Making a docked miner inactive keeps it docked; making an out-mining miner inactive sends it home. Set it back to **ACTIVE** before starting it again. |
| **REMOVE** | Removes the miner from the base and ends its mining job, even if it's away. Tap **REMOVE**, then tap **CONFIRM REMOVE** within 6 seconds. |
| **LOCATE** | Adds a GPS marker at the miner's current position, only for the player who tapped the button. |

If a miner refuses a Fleet action, its row shows the reason. The row also explains when the miner's Core is in standby, off or has an error. Miners whose Core no longer exists are removed from the list after 2 minutes. Miners that are only unloaded or out of range stay on the list.

In the ore choices, tap an ore to add or remove it. The numbers show the priority order. Tap **ANY** to clear the list so the miner can mine anything, and **CLOSE** when you're done. Narrow screens shorten some ON-DEMAND labels to **DEMAND**.

Use **SORT: NAME** / **SORT: HAULED** to change the order of the list. The combined **MINE LOG** for all miners is at the bottom.

### Fleet lights

On **AUTOMINE FLEET**, tap **FLEET LIGHTS** to cycle through the [lighting presets](Lighting.md). The first tap after **OWN** selects **HAZARD**. Every tap applies the displayed preset to the base's active miners that you have permission to control. Miners you don't have access to are skipped, and a message tells you how many were skipped.

- The choice is saved with the base. Miners that load later or are newly enrolled also get the fleet preset.
- Inactive miners are skipped. Setting a miner to inactive or removing it from the base restores its previous lighting.
- A fleet preset turns the miner's lights on and suspends its lighting schedule, weather lighting and shuffle.
- To undo it, keep tapping until the button shows **FLEET LIGHTS: OWN** again. Each light returns to its previous preset, and the miner's previous lighting settings are restored. Miners that are unloaded get their previous lighting back when they load.

## Enrolling miners and home pads

1. Dock the miner at the base pad you want it to use. Give each miner its own pad.
2. On the base Hub, open **OPS > AUTO-MINING > AUTOMINE FLEET** and tap **ENROLL**.
3. Find the ship in the list and tap **ENROLL** beside it. The list shows ships available to you that are docked at the base, connected to it, or within 300 m of the base Core.
4. Tap **START** on the miner, or use **SEND ALL**, when you want it to go mining.

Enrolling a docked miner saves the pad it's on as its operating pad. The miner launches from that pad, unloads there, and returns there when recalled. **DELIVER TO** is set to the same pad, and the miner's Fleet row shows it. If another miner already uses that pad as its home, dock the new ship on a different pad. If the fleet is already full, the miner isn't added and the base tells you why.

At its home base, each miner docks only at its own enrolled pad. If its pad is occupied, the miner waits and its card shows which ship is using the pad.

**To change a miner's home pad:** recall the miner, **REMOVE** it from the fleet, dock it on the new pad and enroll it again.

## Launching and docking traffic

Set these on **AUTOMINE OPTIONS**. Tap a button to cycle through **1, 2, 3, 4, 6, 8** and **OFF** (no limit). Both default to **1**, and both are saved for that base.

| Setting | What it does |
|---|---|
| **LAUNCH LIMIT** | How many miners can climb out at once. At 1, each miner climbs to its own departure height and the next one launches after the previous one clears. |
| **DOCKING LIMIT** | How many returning miners can fly in to dock at once. Other miners wait at separate holding points near the base. Miners whose landing paths conflict still take turns. With **OFF**, each miner flies directly to its own pad, but moves to a [holding slot above the base](#holding-slots-above-the-base) if it keeps waiting for or yielding to other miners. |

- When flying to and from the base, a miner doesn't treat the base as an obstacle, including parts attached to it by rotors, pistons or hinges. Other docked ships still count as obstacles.
- Miners that keep running into each other take separate lanes instead of yielding back and forth.
- **Low fuel:** a waiting miner that's low on fuel gets priority to land. If too many are low, every waiting miner is cleared to fly straight to its own pad.
- **Antenna status:** while a miner waits, its antenna shows its place in line, for example `WAITING TO DOCK · #3 in line`. The number changes as the line moves. The antenna can also show `PRIORITY LANDING` or `CLEARED TO LAND`, and it goes back to its normal name once the miner docks.
- Waiting or making way for another miner doesn't count as stalled and doesn't send a MAYDAY.

### Holding slots above the base

With **DOCKING LIMIT** set to **OFF**, or when several low-fuel miners are all cleared to land, a miner that keeps waiting or yielding near its pad moves to its own holding slot above the base. This happens after about 20 seconds of waiting or yielding, or after it yields repeatedly within a minute.

- The slots are arranged around and above the base, at different heights and well apart from each other.
- If a miner in its docking approach hasn't moved for about a minute because another miner is in the way, it also goes to its holding slot instead of stopping in **HOLD**.
- The miner leaves its slot and docks at its own pad once that pad and the way down are clear. The lowest miner in its slot leaves first, and the miner lowest in its descent has priority when paths conflict.
- Waiting in a holding slot doesn't count as stalled and never sends a MAYDAY. The antenna shows **WAITING TO DOCK** and the miner's place in line.

## Hostiles

**HOSTILE HOLD** is on both **AUTOMINE OPTIONS** and **AUTOMINE FLEET**. It's on by default and saved with the base.

- **On:** miners that are waiting because of hostiles stay at the base. They use the base's threat board, so their cards agree with the base threat status. A waiting miner's card shows the hostile's name and distance under **HOSTILES NEAR**.
- After the threat is gone, the miner waits another 90 seconds. During that time the card says **HOSTILE HOLD** and names the last hostile.
- **Off:** miners waiting at the base because of hostiles launch right away. This only changes waiting at the base; miners out in the field still retreat if their own **RETREAT ON HOSTILES** setting is on.

## The DEPOSITS view

Open **AUTOMINE OPTIONS > DEPOSITS**.

![OPS > AUTO-MINING, DEPOSITS list opened from AUTOMINE OPTIONS](images/hub-ops-automine-deposits.png)

*Simulated preview made from the mod's screen layout code. Not an in-game screenshot, so fonts and spacing are close but not exact.*

Lists what the scan found, with distance, rough size and status (for example **NEW**, **MINING**, **DEPLETED** or **EXCLUDED**).

- Tap a deposit to put a **GPS** marker on it.
- Tap a miner on **AUTOMINE FLEET** first, then open **AUTOMINE OPTIONS > DEPOSITS** and tap **SEND** on a deposit to send that miner there.
- **ALLOW** shows on a deposit that is excluded because it sits inside the safe radius, if you want it mined anyway.
- **Grouped deposits:** patches of the same ore within 180 m of each other on the same planet or asteroid are shown as one entry, with the number of patches. The list shows up to 24 entries and shares them across different ores, so common ores such as Ice don't hide the others.
- **SCAN NOW** starts a fresh scan. The sort toggle switches between **SORT: PRIORITY** and **SORT: DISTANCE**.

**MINING SURVEY**, also opened from **AUTOMINE OPTIONS**, shows the base, deposits, miners and no-mine zones from above, up to 150 deposits.

### ORE FILTER

1. On **DEPOSITS**, tap **ORE FILTER**.
2. Tap an ore to switch it between **SHOWN** and **HIDDEN**, then tap **BACK**.

Hidden ores are left out of the scan and the list. For example, hide Ice to make other ores easier to see. The **ORE FILTER** button shows how many ores are hidden, and the names are listed below it. The filter is saved on that Core.

To show everything again, tap **SHOW ALL ORES**. Tap **SCAN NOW** to include a previously hidden ore in a fresh scan. The ore filter is separate from a miner's own ore list; see [Ore scan and ore picks](#ore-scan-and-ore-picks).

## Ore scan and ore picks

- **Shared scan:** all miners of a base use the base's deposit scan and choose from the same deposit list.
- **Scan range:** the ore scan covers the widest range set on the base or on any miner, out to 5 km. It samples more finely than before, so far deposits aren't missed.
- **Scan length:** the scan covers the full scan range, including when Ore Priority is set to **ANY**, so ores farther away are found even when there is a lot of Ice nearby.
- **Depth check:** on planets, the survey checks ore and ice at the same level of detail the miner uses when digging. A deposit that appeared too deep is moved to its real depth, or dropped if the ore isn't there.
- **A miner's ore list is exclusive.** If you set a miner to Gold > Magnesium, it only goes after Gold or Magnesium. Ore that isn't on its list is never picked, even if nothing on the list is close. Leave the list empty and the miner mines anything. Miner screens spell out the order, for example "Gold > Magnesium only".

### Miners sharing deposits

- Miners of the same base keep apart when picking deposits. A miner won't take a spot too close to another miner's target or ship, so fleet-mates don't set off the laser safety pause (which happens when another ship is within 30 m of the beam).
- Miners spread out across separate deposits. They share a deposit only when both ships and both laser paths can stay clear of each other.
- If nearby deposits are taken, a miner goes to another available deposit farther away. An airborne miner that finds no available deposit returns home.
- A miner blocked by another miner for 20–35 seconds resumes, or returns home if it's still blocked.
- A miner whose laser stays paused because of another miner moves to a different deposit.

### AUTO DEMAND

**AUTO DEMAND** is a per-miner switch, off by default. Turn it on in that miner's own settings: on the miner, open **OPS > AUTO-MINING > AUTOMINER SETTINGS** (the page is titled **THIS MINER**), or tap the miner on the base **AUTOMINE FLEET** page. You can also use the **ON-DEMAND** button on the miner's card there, or **ON-DEMAND ALL** to switch all miners together. In the miner's settings, the button reads **AUTO DEMAND (mine what the base is short of): ON/OFF**.

- When it's on, the miner goes after the ores your base is short of first. The shortage comes from what your assemblers have queued and your autocraft quotas, minus the ingots in stock. Raw ore already sitting in base cargo or the refineries counts as the ingots it will make, so miners don't go after ore you already have.
- After the needed ores, the miner falls back to its own ore priority list (or mines anything, if its list is empty).
- If nothing is short, or no deposit of a needed ore is known, it uses its normal ore priority list.
- The miner's status says why it picked a deposit, for example `DEMAND: Cobalt (need 1.2k)`, `DEMAND: no Cobalt site · using ORE PRIORITY` or `DEMAND: nothing short · using ORE PRIORITY`. While it's on, the miner's AUTOMINE tab also shows a line like `AUTO DEMAND: ON · Cobalt 1.2k > Silicon 300`.
- **No ore in range:** if there's no ore for a miner in range, it stays docked and writes why in its automining log.
- **Before launch:** on planets, the base checks for a spot over the deposit where the miner is allowed to dig and can reach the ore. If there is no ore the miner can dig, it doesn't launch to that deposit.
- **Empty deposits:** if a miner reaches a deposit and finds nothing worth digging, that deposit is blacklisted and skipped from then on. After two empty trips in a row, the miner rests for 10 minutes instead of burning fuel.

### SPLIT DEMAND

**SPLIT DEMAND** on **AUTOMINE OPTIONS** is on by default. When two or more miners have **ON-DEMAND** on, the base gives each one a different ore it is short of, starting with the biggest shortage. If there are more on-demand miners than shortages, the extra miners are shared across the shortages, with the bigger shortages getting more of them.

- **AUTOMINE FLEET** shows each on-demand miner's assigned ore, for example `DEMAND: Iron`.
- A miner keeps its assigned ore until it picks its next deposit. If that ore is no longer needed, or miners are added or removed, it can get a new ore at that point.
- Turn **SPLIT DEMAND** off and each on-demand miner chooses from the base's shortages on its own, as before. A single on-demand miner also works as before.

## How a miner digs

- The scan draws a box around the ore and splits it into one grid of shafts, spaced by how wide the drills cut, so the cuts overlap a little and no ribs are left.
- **Choosing where to dig (PICK CELL):** on large areas the miner makes a quick sweep first, then checks only the shafts near the ore it wants. It shows scan progress while doing this. Small wobbles after lining up don't pause the scan. If it can't line up, the log suggests checking that the gyroscopes are on and powered, that all drills face the same way, and that nothing is touching the ship.
- The grid is square to the box. The ship turns square to the box edges and keeps that heading in every shaft, so the holes line up.
- It starts in the top-left corner of the box, inset by half the cut, and sweeps back and forth row by row.
- The centre of the ship lines up on each shaft. Each shaft reads its own ground height and ore depth, so uneven ground is fine, and it digs down through all of its ore, stone above it included.
- A shaft only counts as done when its ore is gone, and a half-dug shaft is always finished first.
- Every time it leaves a shaft it climbs straight out first, then moves across.
- When cargo is full, or it's too heavy to climb out with a good margin, it climbs out right away, flies home, unloads and comes back to the same shaft. It never throws ore away out in the field. Progress is saved across trips and reloads. An unfinished stop is only resumed for the same ore.
- If a miner sits still or digs without getting deeper, it writes a "no progress" line in its automining log with what it's doing. After a while it gives up on that shaft, climbs out and tries again later.
- When some shafts have the ore at or near the surface, miners start on those instead of shafts where the ore is buried under stone.
- Miners keep enough battery for the climb straight out of the shaft plus what they're using right now, so they shouldn't run flat down in a hole. Short trips close to base get a sensible battery estimate.
- Other ships and bases in the way make it skip that shaft. A player standing nearby doesn't stop it. If the hull is wider than the drill cut, it warns you.
- **Deposits in old pits:** on planets, a deposit sitting in a pit that was already dug out (for example by other mining drones) gets its approach point lifted above the surrounding ground, so the miner comes in from above the pit instead of heading for a spot the autopilot treats as underground. If the pit is deeper than the miner's max dig depth, the deposit is skipped. If a miner does end up in the underground HOLD ("Target was underground"), it now skips that deposit and returns home instead of hovering until it calls MAYDAY.

### Approaching a shaft

A drill miner stays clear of the ground until it starts boring.

- **Mining stop:** the planned stop is always on real ground, never at a point in the air. This keeps the yellow mining box from floating above the ground, for example over an ice lake.
- **Ground clearance:** the lowest point of the whole ship, not just its centre, stays at least **12 m** above the real surface during the approach.
- **Too low?** The ship climbs straight up first, then moves across to the shaft without descending. It starts boring only once it is over the shaft with enough clearance.
- **Resuming an old hole:** the miner measures the ground around the hole, not the bottom of the hole, so an existing hole doesn't lower the approach.
- **Nose drills:** miners that tip forward to bore keep their nose clear of the ground during the approach.
- **Big ships:** they get enough height to turn safely before picking a shaft.

## Mining with a Mining Laser

A miner with a Ratwork **Mining Laser** can automine too, and it skips the digging. Laser-only ships (no drills) are recognized as miners, so the Auto Mining menu, the **AUTOMINE** button, the wristpad and the Hub all work with them. AutoMine recognizes all Basic, Standard and Advanced Mining Lasers, on both large and small grids, as well as the Giant Ratwork Mining Laser.

**Getting there and hovering**

- It flies to a spot straight above the mining position, then comes straight down. On asteroids it works over the open face.
- It hovers about 20 m above the original ground level.
- The miner uses the range of its own lasers. If the ore below is out of reach from the hover height, the ship moves down toward it as far as is safe. If it's still out of reach, the miner logs **OUT OF LASER RANGE** and moves to the next cell.
- If a laser miner gets no ore after 8 positions, it skips that spot and tries another deposit.
- The **MINE** plan line shows how deep the miner's laser can reach below the surface.
- The laser only turns on once the ship is in position and holding still. It stays off for takeoff, travel, docking and everything else, and goes back to how you had it set afterward.

**Aiming and cutting**

- The laser goes after the same ore the miner's ore list (or the base list) picked.
- Full attitude aiming: the miner yaws, pitches and rolls so the side your lasers are on faces the ore, and picks the pose that gets the most lasers on target, whether they're on the front, a side or anywhere else.
- Tilt is limited by your thrust. A ship with plenty of lift leans in hard, and a heavy ship stays closer to level so it never drops.
- **No clear shot?** If the hull is in the way or the laser can't reach, the ship turns, tilts or slides over a bit until it finds an angle that works. If it loses its shot because of angle or line of sight, it repositions instead of calling the deposit finished.
- When the rest of the ore is out of laser reach, it moves on to the next shaft.
- Rock, ice or other ore sitting on top of your target gets cut through and collected, then it goes back to the target ore.
- The beam no longer pauses when a player is nearby, so you can ride along or stand next to it.
- The grid safety pause ignores your own ship, anything docked or connected to it, projections, tiny debris and the Mining Laser's own hidden cutting drill, so the miner no longer pauses over and over for an "unnamed grid" that isn't really there. If something else is in the way it waits, and it resumes after a few seconds of clear space. If it does pause for a grid, the automining log shows that grid's block count, owner and first block.
- When the laser switches to a new target, the miner re-checks its poses right away and moves to the best one, instead of waiting out the old pose timer.

**Leaving and coming home**

- Every exit, recall included, switches the laser off and climbs straight up while leveling out. It checks clearance under the whole hull and only flies off once it's level at travel height. If it gets stuck low it keeps trying, and after 2 minutes it holds so you can take over.
- When its cargo is full, it shuts the laser off and returns home right away, including when the Mining Laser pauses because the cargo is full. A laser miner that gets no ore for 60 seconds also returns home, and its AP log shows the real reason.
- If a Mining Laser fills up because it can't empty into your ship's cargo, the automining log says so and tells you to check its conveyor connection.
- A laser miner no longer reports "drills lost". If it really loses its lasers, it says "lasers lost".
- Ships with regular drills mine exactly like before.

Asteroid mining is still a work in progress; see below.

## Focus Lenses

These checks only apply when the [Mining Laser](Mining-Laser.md) mod's optional [Focus Lens](Focus-Lens.md) world setting is on. When it's off, miners don't load or check for lenses.

- **Before launch:** the miner tops up spare lenses from the base. **SPARE LENSES** on **AUTOMINE OPTIONS** sets the amount from 0 to 10 per laser. The default is 3 for a Standard laser. Other tiers get a matching amount, rounded up, so every laser carries about the same mining time.

| Laser | Spares at the default setting of 3 |
|---|---|
| Basic | 3 |
| Standard or original | 3 |
| Advanced | 5 |
| Giant Mining Laser | 12 |

- The amount taken is shown on the miner row and in the AP log, for example `lenses +10 (Advanced x2)`.
- Miners only take enough to reach that amount. They don't keep taking more lenses from the base during a run, and any extra lenses go back to the base when they unload.
- If the base has no spares, a miner that still has a lens launches with a warning. A miner with no lenses at all stays docked and shows **NEEDS FOCUS LENS**.
- If a laser runs out during a run, it takes a spare from its own ship's cargo. If there are no spares left, the miner logs **NEEDS FOCUS LENS** and returns home.

## Asteroids and space (work in progress)

Automining on asteroids is new and **still a work in progress**, and it hasn't been tested in game yet. With no gravity, the miner picks the "top" as an open face of the ore box: one that is clear of rock and has room to hover, with the least rock above the ore. It digs straight in from that face and climbs back out the same way. Planets are unaffected.

An asteroid deposit that is refused because it has no open face now says **no open face** in the deposit list, instead of "under a grid / no surface".

Flying to and around an asteroid in space:

- Miners flying to an asteroid deposit come in through an approach point further out from the rock, then head straight in, so they don't skim sideways across the surface.
- Path planning checks the actual shape of the asteroid being mined instead of its whole bounding box, which cuts down false **NO WAY** results.
- If a deposit is on the far side of an asteroid, the miner can plan a route around the rock to reach it.
- Miners starting close to rock can plan a way out instead of getting stuck.
- Near the deposit, miners scan a wider area for ridges and overhangs, steer away from nearby rock and slow down as they get closer.
- Planning detours around asteroids has a time limit, which cuts down lag spikes near large asteroids and dead-end pockets.
- These changes only apply to AutoMine in space. Planet mining and normal autopilot flight are unchanged.

Drilling into an asteroid in space:

- **Drilling push:** in zero gravity, the miner pushes into the rock with up to 50% of its downward thrust, capped at 2 m/s², so small ion miners can get past minor friction. It eases off as it speeds up and brakes above 1 m/s.
- **Deep ore:** asteroids often have a thick layer of stone over the ore. If the miner knows there is ore deeper in the shaft, it keeps drilling through slow progress up to the normal stuck limit (about 50 seconds), instead of giving up on the shaft as barren after about 8 seconds.
- **Depth:** if the miner hovers over a ledge before touching rock, the depth reading stays within a normal range.
- These drilling changes apply only in zero gravity. Planet mining is unchanged.

## Drill check

Ships with most of their drills on the side, top or back, plus a few on the front or bottom, are recognized correctly and no longer report "no working drills".

## On the miner itself

Any ship with drills or a Mining Laser has **OPS > AUTO-MINING** on its wristpad, holo and Hub. While it's automining, the regular autopilot is locked so the two don't fight. **ABORT** ends the mining job and sends the miner home.

## Miner settings

Each miner keeps its own settings: ore picks, range, **COME HOME AT CARGO**, battery and H2 levels, **LIFT MARGIN**, dig face, **DELIVER TO** pad, **RETREAT ON HOSTILES** (on by default) and **CHAT UPDATES**. [**AUTOMINE OPTIONS**](#automine-options) holds defaults for new miners.

The - and + buttons work on every Auto Mining setting, including **Laser: Filter Stone** and **LIFT MARGIN**. **DIG FACE** on the miner's own **MINE** tab shows the miner's saved setting, and **LIFT MARGIN** and **LASER: FILTER STONE** opened from the base Hub show that miner's saved settings rather than the defaults. "Dump stone when too heavy" has been removed: auto mining never throws anything out, it just heads home when it's full.

## Zones

- **SAFE RADIUS (own grids)**, the exclusion range, keeps miners from digging near your own or your faction's grids, including your base's own grid. The default is 175 m.
- Add your own no-mine zones on **AUTOMINE OPTIONS** with **+ ZONE HERE** or **+ ZONE AT GPS**, and remove one with **X**.
- To mine a deposit inside the safe radius anyway, tap **ALLOW** on it in **AUTOMINE OPTIONS > DEPOSITS**. The miner honors this when it chooses where to dig, for Ice as well as other ores. You can't use **ALLOW** to dig inside a no-mine zone you added yourself.
- The miner checks the top layers of the ground closely, so thin layers of ice or ore near the surface aren't missed.

## Terrain on the way

The flight out to a mine keeps its terrain clearance, in proportion to the trip. Once a miner gets near the dig site and starts heading down, the terrain climb shuts off completely. Drill miners still keep their [clearance while approaching a shaft](#approaching-a-shaft). Coming home, the climb also shuts off as the miner closes on the base, so the dock approach takes over cleanly. This applies to drill and laser miners alike. See [Autopilot basics](Autopilot.md).

## Logs and distress

- Each miner keeps its own automining log: **OPS > LOG** on the miner, or **AUTOMINING LOG** on **SYS > LOG**.
- If a dig scan finds none of the target ore, the log says which ore the miner looked for and what it found instead. Check the miner's ore list if it was looking for the wrong ore.
- While a miner waits, the automining log doesn't repeat the "arrival queue" message over and over.
- Routine automining messages stay in the AP log and on the Fleet row instead of being posted to chat. Only rare, serious events are posted to chat. If a miner stops, its AP log says why.
- To silence miner voice lines and alert sounds for yourself, turn on **MUTE MINERS** on **AUTOMINE FLEET**.
- **DISTRESS**: a really stuck miner broadcasts a MAYDAY and puts a red GPS marker on itself. The marker clears once it's moving, docked or recalled.
- **Blocked deposits after a reload:** blocked deposits keep their mining progress after a world reload.
- **After a reload:** a miner no longer calls a false "drills lost" MAYDAY while its blocks are still loading. The drill check waits until the block list is ready, and "drills lost" only goes out after the miner has really had no drills for 5 seconds.
- **Antenna restore:** when a MAYDAY ends, the miner's antennas and beacons go back to their original settings. A MAYDAY name or the 20 km distress range is never saved as the "original", so it can't be restored by mistake.
- **Stuck MAYDAY from older saves:** an antenna or beacon left showing `MAYDAY · ...` when no distress is active is cleaned up on its own. Its name goes back to the block's name, and a leftover 20 km range drops to 5 km.

## Pads and carrier homes

- When you enrol a miner or set its home, the log gives you a tip if its home connector doesn't face down. Down-facing connectors dock most reliably on floor pads.
- Miners coming home finish turning to line up their connector, move back to their spot, and then dock. On planets this applies to regular autopilot docking too. See [Docking on planets](Autopilot.md#docking-on-planets).
- At home, a miner only docks at its own enrolled pad. If that pad is occupied, it waits and its card names the ship using it. See [Enrolling miners and home pads](#enrolling-miners-and-home-pads).
- A connector on another ship can be a home and follows the carrier. **RETURN HOME** waits beside the carrier while it moves, then docks once it stops. **ADD PORT** accepts carrier connectors too. See [Routes, ports, home and LOOP](Routes-and-Ports.md).

## Unloading and refilling at home

- The miner unloads at a Ratwork base even when **Sorting** is off at that base. Locked containers and item filters are respected. See [Dumping cargo](Docking-and-Loadouts.md#dumping-cargo).
- If some cargo stays aboard, the dump result says why, for example **no conveyor path** or **station did not take it**.
- While the ship restocks, it can show **DOCKED · loadout refilling**. Ice slowly filling or burning in O2/H2 generators no longer keeps the miner waiting. The refill wait lasts at most 2 minutes; the miner may still wait to finish charging or refueling before it leaves.

## MINE stops on a route

Any GPS stop on a normal route can be a **MINE** stop too, with its own pattern, depth and cargo-full setting.

## See also

- [What's new](Whats-New.md)
- [Mining Laser](Mining-Laser.md)
- [Focus Lens](Focus-Lens.md)
- [Autopilot basics](Autopilot.md)
- [Routes, ports, home and LOOP](Routes-and-Ports.md)
- [Control Hub tabs](Control-Hub.md)

[← Back to Home](index.md)
