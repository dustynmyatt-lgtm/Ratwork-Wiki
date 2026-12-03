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

**ROUTE** (stops and FLY ROUTE), **PORTS** (saved pads and home), **OPTIONS** (flight settings, including AUTO JUMP under Top speed), **LOG** (last 80 flight events). **FLEET** shows on the leader while wingmen are following — see [Wingman formation](Wingman.md).

## What she does

- Pad to pad, planet to planet, and back to the exact connector you meant.
- Over planets she follows the terrain above a safety net, climbing early for hills.
- Steers around stations, grids and asteroids. HOLDs when the way is shut.
- Can use your jump drives for long legs. AUTO JUMP sits under Top speed in OPTIONS and is on by default. A leader with wingmen waits so the fleet can jump together.

## HOLD

HOLD always shows a reason. Fix it and press CONTINUE. Overrides can waive DAMAGE, PLAYER IN PATH, TRIP FUEL or POWER holds. Hard collision and terrain checks stay on.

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
