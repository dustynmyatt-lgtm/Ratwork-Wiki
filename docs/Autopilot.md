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

**ROUTE** (stops and FLY ROUTE), **PORTS** (saved pads and home), **OPTIONS** (flight settings, including AUTO JUMP under Top speed), **LOG** (last 80 flight events). **LINK** lists every Core you can reach. **FLEET** shows on the leader while wingmen are following. See [Wingman formation](Wingman.md) and [Control Hub tabs](Control-Hub.md).

## What she does

- Pad to pad, planet to planet, and back to the exact connector you meant.
- Over planets she follows the terrain above a safety net, climbing early for hills.
- Steers around stations, grids and asteroids. HOLDs when the way is shut.
- Can use your jump drives for long legs. AUTO JUMP sits under Top speed in OPTIONS and is on by default. A leader with wingmen waits so the fleet can jump together.

## HOLD

HOLD always shows a reason. Fix it and press CONTINUE. Overrides can waive DAMAGE, PLAYER IN PATH, TRIP FUEL or POWER holds. Hard collision and terrain checks stay on.

Your own fleet does not count as occupying a stop. Formed wingmen, ships you've docked or carried, and your own grid are ignored. A different grid still holds the ship. You'll see **HOLDING: stop occupied by &lt;grid&gt;** on HOME, the FLEET board, the Fleet LCD and as an alert, where that line used to say only FLYING.

Anyone standing on, attached to (including mag-boots), or seated in any ship of the same fleet is ignored for player-in-path. A real player in the way shows **HOLDING: player in path (&lt;name&gt;)** in those same places. After about 20 seconds the status adds **STUCK**. A wingman tries to rejoin the formation. A ship on its own keeps holding and shows the stuck alert.

## Ground rules

- She only flies while the ship is loaded, so ride along or stay in range.
- Rover autopilot (wheeled grids) exists, but it's still being improved.
- No autopilot is perfect. I can't guarantee your ships!

## See also

- [Routes and ports](Routes-and-Ports.md)
- [Cruise control](Cruise.md)
- [Wingman formation](Wingman.md)
- [Fleet and map](Fleet-and-Map.md)
- [Troubleshooting](Troubleshooting.md)

[← Back to Home](index.md)
