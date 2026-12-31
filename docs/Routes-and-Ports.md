---
title: "Routes, ports, home and LOOP"
layout: default
parent: Flight and autopilot
nav_order: 2
---

# Routes, ports, home and LOOP

**Short version:** save pads in the **PORT LIBRARY**, set one as **HOME**, add stops to a route, and press **FLY ROUTE**. Save routes you like as presets.

## Ports and home

- Dock at a connector and save it to the port library.
- **SET HOME** marks your home connector. **RETURN HOME** takes you there.
- The Route page (**OPS > ROUTE**) has its own **RETURN HOME** button. One tap sends the ship home to dock. It's greyed out if no home is set.
- A connector on another ship, such as a carrier, can be a home too, and it follows the carrier. **RETURN HOME** then waits beside the carrier while it moves and docks once it stops. **ADD PORT** accepts carrier connectors as well. If SET HOME fails, it tells you the reason.
- An [autominer](Automining.md#enrolling-miners-and-home-pads) at home only docks at its own enrolled pad. If that pad is occupied, it waits and its Fleet card shows which ship is using the pad.
- **Travel to Port** flies to any saved port and docks.
- For how the autopilot lines up on planet ports and picks which of the ship's connectors to use, see [Docking on planets](Autopilot.md#docking-on-planets).
- A plain GPS is just a fly-to. If someone's parked on the pad she holds off and tells you.

## Routes

- Stops can be `@PORT` (dock), `@JUMP` (use jump drives), or a GPS.
- **FLY ROUTE** flies the whole route. The highlighted stop is only for editing.
- Each stop can carry cargo and gas actions.
- Any GPS stop can be a **MINE** stop, with its own pattern, depth and cargo-full setting. See [Automining](Automining.md).

## LOOP

Repeats the route with a dock wait and a start timer. Pair it with loadouts and gas delivery for hands-off supply runs. Cargo drones on a LOOP in space cycle correctly (fixed in 3.0.1).

## Route presets

![Route presets](images/hub-route-presets.png)

*Simulated preview made from the mod's screen layout code. Not an in-game screenshot, so fonts and spacing are close but not exact.*

Save a route under a name (with its tags, cargo actions and LOOP) and load it onto any Ship Core later. There's a personal library and a server one admins manage. If a saved port isn't on this ship, it stays in the preset and gets flagged.

## Jump

**AUTO JUMP** sits under Top speed in OPTIONS and is on by default. She climbs out of the gravity well, jumps (chaining jumps if needed), and flies the rest. Turn it off mid-leg and she flies the rest of that leg right away. Use `@JUMP` in a GPS name to force a jump. A leader with wingmen waits so the fleet can jump together — see [Wingman formation](Wingman.md).

## Return to formation

A ship that has left a formation still remembers its leader and slot. Add **ADD STOP > RETURN TO FORMATION** as the last stop of a dock or refuel run and it flies back (Auto jump included if it's far) and slots into its old place.

## See also

- [Autopilot basics](Autopilot.md)
- [Wingman formation](Wingman.md)
- [Docking and loadouts](Docking-and-Loadouts.md)
- [Fleet and map](Fleet-and-Map.md)

[← Back to Home](index.md)
