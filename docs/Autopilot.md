---
title: Autopilot basics
layout: default
parent: Flight and autopilot
nav_order: 1
---

# Autopilot basics

**Short version:** build a **Ratwork Nav** on a ship with a Ship Core, plot a route on **OPS**, hit **FLY ROUTE**. She flies it and docks herself. You can ABORT or grab the stick anytime.

![OPS route page](images/hub-ops-route.png)

*Simulated preview made from the mod's screen layout code. Not an in-game screenshot, so fonts and spacing are close but not exact.*

## Placing the Nav block

- **FRONT** faces the nose.
- **TOP** faces the roof.
- **BOTTOM** is the belly, the side that points at the ground when you land.
- The Core can face any way. Docking uses your connectors.

## OPS tabs

**ROUTE** (stops and FLY ROUTE), **PORTS** (saved pads and home), **OPTIONS** (flight settings, including AUTO JUMP under Top speed, and **Cancel with keys only**), **LOG** (last 80 flight events). **LINK** lists every Core you can reach. **FLEET** shows on the leader while wingmen are following. See [Wingman formation](Wingman.md) and [Control Hub tabs](Control-Hub.md).

## HUD, lights and the AP Log

- A new **AUTOPILOT** line on your HUD: cyan while flying, amber while waiting. Hiding the HUD hides it too.
- Tag lights **[Autopilot]** and they go green while flying and amber while waiting, then go back to how they were.
- **Cancel with keys only** sits in OPTIONS. When it's on, looking around with the mouse won't cancel AP. Off by default.
- **Ratwork AP Log** is an app on any LCD's script list: a scrolling flight log that follows the newest events. Name a plain LCD **[AP Log]** and it shows the same log as text, which plays nicely with HUD LCD mods.

## What she does

- Pad to pad, planet to planet, and back to the exact connector you meant.
- Over planets she follows the terrain above a safety net, climbing early for hills. She looks at the ground ahead and climbs over it in time even with **Ride the net** and **Terrain follow** switched off, and the AP log says how much it's climbing for ("terrain ahead needs +N m").
- On short trips, such as a quick hop home or heading down to a dig site, the terrain lift only gives the clearance the ground actually needs, so ships are no longer pushed hundreds of metres straight up. The terrain look-ahead stops at the end of the trip, so a ridge behind your destination isn't treated as an obstacle.
- **Fast descents:** coming out of a fast FREE-FALL, she keeps braking with full lift until the descent is slow enough for travel height holding, instead of handing over while still dropping fast. When she has to climb over terrain while sinking, she uses the upward thrust she really has spare instead of stopping at 6 m/s².
- **Ride the net** (terrain riding) is on by default for new setups. Saved setups keep your choice, and you can still switch it off.
- Steers around stations, grids and asteroids. HOLDs when the way is shut.
- Can use your jump drives for long legs. AUTO JUMP sits under Top speed in OPTIONS and is on by default. A leader with wingmen waits so the fleet can jump together.

## Docking on planets

On planets, the autopilot docks at vertical and angled ports, including ports tilted up to 60° from straight up. During the last few metres the ship holds a steady heading and moves onto the point in front of the port. After lining up its connector, it waits for the turn to finish before checking its position. If the turn moved it off that point, it slides back without changing its connector's orientation and then docks.

- **Choosing a connector:** on a ship with several connectors, the autopilot uses a downward-facing connector when needed to dock level on an upward-facing port. This choice applies to that docking attempt and doesn't change your saved home or port.
- **Pick your own connector:** put `[dock]` in a compatible connector's name, for example **Belly Connector [dock]**. The autopilot prefers that connector on upward-facing planet ports. Use a connector on the same grid as the **Ratwork Nav** block.
- **Lift check:** before lining up at a planet port, the ship checks whether its lift thrusters can hold it at the docking angle. If they can't, the autopilot uses another connector that docks safely.
- **CANT DOCK:** if no connector can dock safely, the ship holds position and logs **CANT DOCK** with the reason, instead of turning upside down and falling.
- **Clearance for big turns:** before a big turn near a pad, the ship checks that its hull will clear the ground and nearby grids. If it won't, the ship backs away from the port first.
- **Wall and ceiling ports:** the first approach is unchanged. If the ship has to back out and try again (**REACQUIRE** in the AP log), it uses the same improved alignment for the retry.
- **Space and carriers:** docking in space and docking to carriers are unchanged.

See also [Docking, unloading and loadouts](Docking-and-Loadouts.md).

## Carriers and docked miners

When a ship leaves a pad, the autopilot unlocks the connector it is parked on and backs out. On a carrier it could grab the first locked connector it found, and that could be one holding a miner. Now it only lets go of the connector docked to the **station or pad** you are leaving (your saved home or dock connector first), never one that holds a ship docked to you.

- **Carrier with docked miners, not docked anywhere:** nothing gets unlocked, the miners ride along, and it moves on to the next step of the route.
- **Carrier docked to a station and carrying miners:** only the station connector is released. The miners stay put.
- **A normal ship docked to a station** behaves as before.
- The same rule applies to the cargo-stop checks, rover docking and the jump check, so a carrier with miners is no longer treated as docked to another grid when you jump.

A ship pasted from a blueprint made in another world used to show a red "Saved nav came from another world" banner that only CLEAR would remove. The server now clears the old route, home pad and ports by itself and leaves a small note, "Old route cleared (came from another world)".

Miners that dig on their own are covered in [Automining](Automining.md). While a ship is automining, the regular autopilot is locked so the two don't fight.

## HOLD

HOLD always shows a reason. Fix it and press CONTINUE.

A ship in space that takes a long time to turn toward its heading shows **turning to heading** and writes the reason to the AP log. If the turn makes no progress for 60 seconds, the autopilot holds instead of waiting forever. Check the gyros and press **CONTINUE** to retry. Overrides can waive DAMAGE, PLAYER IN PATH, TRIP FUEL or POWER holds. Hard collision and terrain checks stay on.

Your own fleet does not count as occupying a stop. Formed wingmen, ships you've docked or carried, and your own grid are ignored. A different grid still holds the ship. You'll see **HOLDING: stop occupied by &lt;grid&gt;** on HOME, the FLEET board, the Fleet LCD and as an alert, where that line used to say only FLYING.

Anyone standing on, attached to (including mag-boots), or seated in any ship of the same fleet is ignored for player-in-path. A real player in the way shows **HOLDING: player in path (&lt;name&gt;)** in those same places. After about 20 seconds the status adds **STUCK**. A wingman tries to rejoin the formation. A ship on its own keeps holding and shows the stuck alert.

## Ground rules

- She only flies while the ship is loaded, so ride along or stay in range.
- Rover autopilot (wheeled grids) exists, but it's still being improved.
- A grid with wheels and no thrusters is recognized as a rover, so the wristpad won't call your rover a ship.
- No autopilot is perfect. I can't guarantee your ships!

## See also

- [What's new](Whats-New.md)
- [Routes and ports](Routes-and-Ports.md)
- [Cruise control](Cruise.md)
- [Wingman formation](Wingman.md)
- [Fleet and map](Fleet-and-Map.md)
- [Troubleshooting](Troubleshooting.md)

[← Back to Home](index.md)
