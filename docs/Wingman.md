---
title: Wingman formation
layout: default
parent: Flight and autopilot
nav_order: 4
---

# Wingman formation

**Short version:** on the ship you want as a wingman, open **ROUTE > ASSIST > FORMATION**, pick a slot, then pick a leader within 1 km. Fly the leader however you like — by hand, cruise, or a route — and the wingman keeps station.

## Slots

There are six slot groups: **FRONT-LEFT**, **FRONT-RIGHT**, **LEFT-REAR**, **RIGHT-REAR**, and **FAR-LEFT** / **FAR-RIGHT** out to the sides. Put several ships on the same side and they line up in a staggered echelon, in the order they joined. If one leaves, the rest close the gap.

The fleet board shortens the rear slots to **LEFT** and **RIGHT**, and a second ship on the same side shows as **RIGHT #2** (or LEFT #2).

## How they fly

- Wingmen may use the world's top speed so they can keep up, even if their own Top speed setting is lower, and they'll chase a leader up to 25 km.
- They watch ahead for small asteroids, steer around them, and catch back up at full speed. Wingmen of the same leader also keep out of each other's way.
- Formation works on planets as well as in space. The slots stay level and keep a safe height above the ground. A wingman always flies under power: it never free-falls or glides, and it never changes your dampeners. If a ship doesn't have the lift to hover where it is, it holds and tells you why.
- When the leader docks, its escorts hold back out of the pad lanes and wait. They rejoin once the leader is undocked and clear.
- Formations survive a save and reload. If the leader is lost (destroyed, gone, or out of range), the wingman holds and sends you a private note. When the leader is back and within 25 km, it rejoins on its own.
- **LEAVE**, **ABORT**, or grabbing the wingman's controls ends it.
- The leader ignores its own healthy wingmen, and anything docked to them, so it doesn't try to dodge the front slots. Asteroids, other grids, and a wingman that has stopped on a hold still count, and the leader steers around those as before.

## Fleet jumps

A leader with wingmen jumps with them.

- Auto jump and JUMP stops work as usual, except the leader only jumps when every wingman has the charge and range for its own hop, and everyone aboard every ship is sitting down.
- While it waits, the leader keeps flying normally and checks again every second. The status line tells you what it's waiting on, such as which ship is still charging or who isn't sitting down.
- Your faction gets one chat message from the lead ship per jump: `Preparing fleet jump! All hands to your stations! Remain seated!`
- Every ship jumps on the same countdown, and the wingmen arrive in their own slots around the leader. A wingman is only moved if its slot would land inside rock or another grid. Docked wingmen stay where they are.
- If you jump the leader by hand, the wingmen spot its countdown and jump with it, landing a moment before it does. A wingman that isn't ready jumps after, holds with one note if it can't, and keeps checking so it can follow as soon as it's able.
- A heavy wingman whose drives can't quite cover the whole distance jumps as far as it can toward its slot and flies the rest. It only holds back when the gap left over would be too big to fly.

**Staggered jump** is a toggle in **OPTIONS** (under FLIGHT), off by default. It's the leader's setting. Turn it on and each wingman jumps at a random 0–5 second offset, so the fleet arrives in a ragged wave instead of all at once.

## Fleet board

On the leader, **OPS > FLEET** (and a **Ratwork Fleet** LCD) only show up while ships are following you. Each wingman gets a row with its name, slot, status (following, catching up, detour, dock wait, hold with the reason, or jump ready with its charge) and how far it is from its slot. A small top-down map shows where everyone sits around you.

You can tap rows to select them. The board is read-only for now.

See [Fleet status and maps](Fleet-and-Map.md) for a preview of the board.

## Return to formation

A wingman remembers its leader and slot when it leaves the formation. Send it off on a route to dock, unload, refuel or re-arm, then add **ADD STOP > RETURN TO FORMATION** as the last stop. It flies back with normal autopilot travel (Auto jump included if it's far) and slots back into its old place. The leader doesn't have to do anything.

## See also

- [Autopilot basics](Autopilot.md)
- [Routes, ports, home and LOOP](Routes-and-Ports.md)
- [Fleet status and maps](Fleet-and-Map.md)

[← Back to Home](index.md)
