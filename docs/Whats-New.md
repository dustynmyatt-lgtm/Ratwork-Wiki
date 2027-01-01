---
title: "What's new"
layout: default
parent: Help
nav_order: 0
---

# What's new

## Ratwork Logistics 3.1.2: January 1, 2027 (4:25 PM)

**Ratwork Logistics 3.1.2** was updated on the Workshop on January 1, 2027, at 4:25 PM CST (America/Chicago). It adds fleet-wide lighting and improves traffic between miners, especially when returning to the base.

### Automine fleet
- New **FLEET LIGHTS** button on **AUTOMINE FLEET** applies one lighting preset, such as **HAZARD** or **POLICE**, to the base's active miners. **OWN** restores each light's previous preset. See [Fleet lights](Automining.md#fleet-lights).
- Miners no longer treat parts of the base attached by rotors, pistons or hinges as obstacles while flying to and from the base.
- Miners that keep running into each other now take separate lanes instead of yielding back and forth.
- Fixed miners getting stuck over the base and blocking each other when **DOCKING LIMIT** is **OFF**. A miner that keeps waiting or yielding near its pad moves to its own holding slot above the base, at a separate height and position from the others.
- A miner leaves its holding slot and docks at its own pad once the pad and the way down are clear. Miners lower in their descent go first.
- A miner in its docking approach that hasn't moved for about a minute because another miner is in the way now goes to its holding slot instead of stopping in **HOLD**.
- Waiting in a holding slot doesn't count as stalled and never sends a MAYDAY. The miner's antenna shows **WAITING TO DOCK** and its place in line.
- The automining log no longer repeats the "arrival queue" message while miners wait.

See [Launching and docking traffic](Automining.md#launching-and-docking-traffic) and [Holding slots above the base](Automining.md#holding-slots-above-the-base).

### Fixes
- Saving the world, including autosaves, no longer closes your [wristpad](Wristpad-and-Holo-HUD.md#wristpad).

### Version
- Wristpad and LCD headers now show **OS Version: 3.1.2**.

## Ratwork Logistics 3.1.0: December 31, 2026 (4:55 AM)

**Ratwork Logistics 3.1.0** was updated on the Workshop on December 31, 2026, at 4:55 AM CST (America/Chicago). It adds fleet enrollment and management for up to 24 miners per base, adjustable launch and docking limits, and automatic Focus Lens restocking.

### Mining fleet
- New **ENROLL** button on **AUTOMINE FLEET** lists nearby ships you can add. A docked miner saves its pad as its home pad, and at home it docks only at that pad.
- Each Fleet row has **ACTIVE / INACTIVE**, **REMOVE** (tap twice to confirm) and **LOCATE**. Rows explain why an action was refused and when a miner Core is in standby, off or has an error.
- Fleet-wide buttons include every miner assigned to the base, skipping inactive miners except for **RECALL ALL**. A base no longer controls another base's miners. Miners whose Core is gone are removed after 2 minutes.
- **ABORT** now ends the job and sends the miner home.
- Miners spread out across deposits and keep clear of each other's ships and laser beams.
- New **HOSTILE HOLD** switch, on by default, and more detailed cards for miners waiting because of hostiles.
- New personal **MUTE MINERS** switch, off by default.

See [AUTOMINE FLEET](Automining.md#automine-fleet) and [Enrolling miners and home pads](Automining.md#enrolling-miners-and-home-pads).

### Launching, docking and returning
- New **LAUNCH LIMIT** and **DOCKING LIMIT** settings: 1, 2, 3, 4, 6, 8 or **OFF**. Both default to 1.
- Returning miners wait at holding points and show their place in line on their antenna. Miners low on fuel get priority to land.
- Waiting or making way for another miner no longer counts as stalled or sends a MAYDAY.
- Miners return home as soon as their cargo is full. A laser miner that gets no ore for 60 seconds also returns home.
- A miner climbing out of the base no longer detours around the base itself.
- Routine automining messages stay in the log and on the Fleet row, instead of repeating chat sounds.

See [Launching and docking traffic](Automining.md#launching-and-docking-traffic).

### Laser mining and Focus Lenses
- Laser miners use their own laser range and move down when the ore is out of reach, as far as is safe. The **MINE** plan line shows how deep the laser can reach.
- When Focus Lenses are enabled, miners top up spare lenses before launch (**SPARE LENSES**, 0–10, default 3 per laser, adjusted by laser tier). They use spares from their own cargo and return home when none are left.

See [Mining with a Mining Laser](Automining.md#mining-with-a-mining-laser) and [Focus Lenses](Automining.md#focus-lenses).

### Screens
- New and changed automining messages are translated into Spanish, Russian, German, French, Portuguese and Turkish.
- On **AUTOMINE FLEET**, only the button under the cursor is highlighted on an expanded miner card, instead of the whole card lighting up.
- **RECALL ALL** and the row **RECALL** buttons are readable again.

### Version
- Wristpad and LCD headers now show **OS Version: 3.1.0**.

## Ratwork Logistics 3.0.10: December 30, 2026 (7:31 PM)

**Ratwork Logistics 3.0.10** was updated on the Workshop on December 30, 2026, at 7:31 PM CST (America/Chicago). It reorganizes the base automining screens, shares mining demand among miners, switches off idle turrets on static bases, and adds a personal screen brightness setting.

### Automining: two pages
- **OPS > AUTO-MINING** on a base now has two main pages, **AUTOMINE OPTIONS** and **AUTOMINE FLEET**, on the Control Hub, wristpad, holo HUD and LCDs.
- **AUTOMINE OPTIONS** holds the scan status, **SCAN NOW**, scan range, safe radius, no-mine zones and defaults for new miners, including the default ore. **DEPOSITS** and **MINING SURVEY** open from this page.
- **AUTOMINE FLEET** lists every miner, docked or out mining. Use the top bar to send, set ores, recall or switch on-demand mining for all miners, or use the buttons on each miner's row. Commands work while miners are away from the base.
- New **SPLIT DEMAND** option, on by default: two or more on-demand miners are given different ores the base is short of, starting with the biggest shortage. Extra miners join the same shortages.
- Fixed a miner showing up twice when its ship has two Cores.

See [Base pages](Automining.md#base-pages) and [SPLIT DEMAND](Automining.md#split-demand).

### Base defense
- New **IDLE TURRETS OFF** option on **SYS > WEAPONS**, on by default for static bases. After the Threat Board has been **CLEAR** for 30 seconds (adjustable from 5 to 600 seconds), turrets switch off to save performance.
- Turrets switch back on immediately on a threat or damage, or when you turn the option off. Only turrets Ratwork switched off are restored. Turrets that reach beyond the Threat Board's 2.5 km range stay on.

See [Idle turrets off](Defense.md#idle-turrets-off).

### Screens
- New **Brightness** row on **HOME > SETTINGS**. Use **-** and **+** to set it between 50% and 200% in steps of 10 percentage points. The default, 100%, keeps the current look. It is saved on your own PC and only changes your screens.

See [Screen brightness](Screens-and-LCDs.md#screen-brightness).

### Touch fix
- Fixed touch on Ratwork screens, such as AQD Banner LCDs, failing when another mod releases left-click. Ratwork keeps its own click and F blocks active while you aim at a screen, without affecting other mods.

See [Touch on any screen](Screens-and-LCDs.md#touch-on-any-screen).

### Version
- Wristpad and LCD headers now show **OS Version: 3.0.10**.

## Ratwork Logistics 3.0.9: December 30, 2026 (5:04 PM)

**Ratwork Logistics 3.0.9** was updated on the Workshop on December 30, 2026, at 5:04 PM CST (America/Chicago). It improves asteroid automining, fixes a control conflict with other mods, and makes unloading at your base more reliable.

### Asteroid AutoMine
- **Stronger drilling push:** miners push harder while drilling in zero gravity, using up to 50% of their downward thrust, capped at 2 m/s². Small ion miners no longer stall on minor friction. Stronger ships are limited by the cap, and miners still brake when they move faster than 1 m/s into the rock.
- **Deep ore:** if the miner knows there is ore deeper in a shaft, it no longer gives up on that shaft as barren after about 8 seconds of slow progress. It keeps drilling up to the normal stuck limit.
- **Ledges:** fixed a huge negative depth reading when an asteroid miner hovered over a ledge before touching rock.
- **Performance:** planning detours around asteroids now has a time limit, which cuts down lag spikes near large asteroids and dead-end pockets.
- These changes only apply to AutoMine in space. Planet mining is unchanged.

See [Asteroids and space](Automining.md#asteroids-and-space-work-in-progress).

### Mod compatibility
- While you use a Ratwork screen, Ratwork blocks some game controls. It now releases only the controls it blocked itself and leaves blocks set by other mods alone.
- This fixes left-clicks with empty hands closing menus in mods such as **WobblyHive**, **WobblyPrinter**, **WobblyHangar** and **WobblyVector**.
- The same fix applies to the use and terminal keys and to multiplayer clients.

See [Controls shared with other mods](Mod-Compatibility.md#controls-shared-with-other-mods).

### Unloading at base
- Fixed AutoMine ships waiting at the dock for a long time, showing **loadout refilling**, while ice slowly filled or burned in their O2/H2 generators.
- The wait for the loadout to finish refilling is now limited to 2 minutes.
- **DUMP ALL CARGO**, which AutoMine also uses, now unloads at a Ratwork base even when **Sorting** is off there. Locked containers and item filters are respected.
- When a base doesn't take your cargo, the dump result now gives the real reason instead of always saying **no room**.

See [Dumping cargo](Docking-and-Loadouts.md#dumping-cargo) and [Unloading and refilling at home](Automining.md#unloading-and-refilling-at-home).

### Version
- Wristpad and LCD headers now show **OS Version: 3.0.9**.

## Laser updates: December 29, 2026 (5:23 to 5:24 PM)

**Ratwork Mining Laser** and **Ratwork Auto-Welding Laser** (5:23 PM) and **Ratwork Salvage Laser** (5:24 PM) were updated on the Workshop on December 29, 2026 (CST, America/Chicago). Earlier that afternoon, the Mining Laser also got a drift fix and a fixed head collision shell (3:23 PM).

### Mining Laser
- **Ore storage containers:** the list in the terminal now shows only cargo containers that have a conveyor connection to the Mining Laser.
- **Drifting ships:** fixed ships with a Mining Laser drifting on their own or refusing to move in some directions. The separate collision on the laser's moving swivel and head was pushing against the ship it was mounted on, so that collision was removed.
- **Head collision:** the swivel and the main body of the head now have a fixed collision shell that is part of the block itself, so it can't push the ship. The shell doesn't turn with the head, and the outer barrel has no collision.
- **Line of sight:** the laser's line of sight is no longer blocked by its own body. Other blocks and neighbouring lasers in the way still block it.
- The collision changes apply to every Mining Laser, including the Basic, Standard and Advanced tiers and the Giant Mining Laser.

See [Ore storage containers](Mining-Laser.md#ore-storage-containers) and [New look](Mining-Laser.md#new-look).

### Welding Laser
- **Where components come from:** Welding Lasers now take components from any working inventory they can reach by conveyor, including Build and Repair systems, not only cargo containers and assembler outputs.
- **Waiting for parts:** the "waiting for parts" text no longer names containers the laser can't reach. It just lists the missing components.
- **Progression:** fixed the small-grid Standard and Advanced Welding Lasers pointing to research groups the game could not find. Building either the large or small laser of a tier now unlocks the next tier for both sizes.
- **Head collision removed:** the head collision added in a short-lived afternoon update was removed, because it interfered with aiming at projections. Models and aiming are back to how they were before that update.
- If a Welding Laser placed during that afternoon update shows as not connected to conveyors, grind it down and place it again.

See [Component source containers](Welding-Laser.md#component-source-containers).

### Salvage Laser
- **Armed ships:** Salvage Lasers no longer grind enemy, neutral or ownerless ships that still have a working weapon. Working means built, switched on and powered. Ships joined by rotors, pistons or hinges count together.
- Once a ship's weapons are destroyed, switched off or unpowered, it can be salvaged again.
- Ships with **SALVAGE** in their name are still salvaged, even with working weapons.
- This is on by default. Admins can turn it off with **/rsl armed off**, and **/rsl status** shows the current setting.
- **Salvage storage:** salvaged components now go only into cargo containers with a conveyor connection to the laser, including ones on rotor, piston and hinge subgrids. The storage list shows only connected containers, and the laser reports **no connected storage** if none can be reached.
- **Head collision removed:** the head collision added in a short-lived afternoon update was removed.

See [Armed ships](Salvage-Laser.md#armed-ships) and [Salvage storage containers](Salvage-Laser.md#salvage-storage-containers).

## Ratwork Logistics 3.0.7: December 29, 2026 (3:24 PM)

**Ratwork Logistics 3.0.7** was updated on the Workshop on December 29, 2026, at 3:24 PM CST (America/Chicago). It improves how AutoMine miners fly to and around asteroids, makes AutoMine recognize the new Mining Laser tiers, and fixes several AutoMine settings and a slow turn in space.

### Asteroid AutoMine
- **Approach:** miners flying to an asteroid deposit now come in through an approach point further out from the rock, then head straight in. This stops them skimming sideways across the surface.
- **Path planning:** planning now checks the actual shape of the asteroid being mined instead of its whole bounding box, which cuts down false **NO WAY** results.
- **Far side:** if a deposit is on the far side of an asteroid, the miner can now plan a route around the rock to reach it.
- **Starting near rock:** miners starting close to rock can now plan a way out instead of getting stuck.
- **Near the deposit:** miners scan a wider area for ridges and overhangs, steer away from nearby rock and slow down as they get closer.
- These changes only apply to AutoMine in space. Planet mining and normal autopilot flight are unchanged.

See [Asteroids and space](Automining.md#asteroids-and-space-work-in-progress).

### AutoMine
- **Mining Laser tiers:** AutoMine now recognizes all Basic, Standard and Advanced Mining Lasers, on both large and small grids, as well as the Giant Ratwork Mining Laser.
- **No working drills:** fixed ships with most of their drills on the side, top or back, plus a few on the front or bottom, reporting "no working drills".
- **DIG FACE:** fixed the **DIG FACE** setting on the miner's own **MINE** tab always showing **AUTO**.
- **Settings from the base Hub:** fixed **LIFT MARGIN** and **LASER: FILTER STONE** showing default values when opened from the base Hub. They now show that miner's saved settings.
- **Blocked deposits:** fixed blocked deposits losing their mining progress after a world reload.
- **Leftover stops:** fixed drill tip depth and rock contact checks used when a leftover AutoMine stop is flown by a ship that is no longer enrolled.

See [Automining](Automining.md).

### Autopilot
- A ship in space that takes a long time to turn toward its heading now shows **turning to heading** and writes the reason to the AP log.
- If the turn makes no progress for 60 seconds, the autopilot holds instead of waiting forever. Check the gyros and press **CONTINUE** to retry.

See [HOLD](Autopilot.md#hold).

### Pointer
- The wristpad and seated hologram pointer is now dark orange with a dark outline, making it easier to see on every theme. Its size and click point are unchanged.

See [Pointer](Wristpad-and-Holo-HUD.md#pointer).

### Version
- Wristpad and LCD headers now show **OS Version: 3.0.7**.

## Ratwork Logistics 3.0.5: December 29, 2026 (6:49 AM)

**Ratwork Logistics 3.0.5** was updated on the Workshop on December 29, 2026, at 6:49 AM CST (America/Chicago). Drill miners now keep clear of the ground on their way to a shaft, and the autopilot checks lift thrust before docking on planets so ships don't turn upside down and fall.

### Automining
- **Mining box:** the planned mining stop is always placed on real ground, fixing a yellow mining box that sometimes floated high above the ground, for example over an ice lake.
- **Ground clearance:** while approaching a shaft, the lowest point of the whole ship stays at least 12 m above the real surface. If the ship is too low, it climbs straight up first, then moves across without descending.
- **Starting to drill:** the miner only starts boring once it is over the shaft with enough clearance.
- **Old holes:** when resuming an open hole, the miner measures the ground around the hole, not the hole floor.
- **Nose drills and big ships:** miners that tip forward to bore keep their nose clear of the ground during the approach. Big ships get enough height to turn safely before picking a shaft.

See [Approaching a shaft](Automining.md#approaching-a-shaft).

### Autopilot docking
- **Lift check:** before lining up at a planet port, the ship checks whether its lift thrusters can hold it at the docking angle. If they can't, it uses another connector that docks safely.
- **No safe connector:** the ship holds position and logs **CANT DOCK** with the reason, instead of flipping.
- **Clearance for turns:** before a big turn near a pad, the ship checks that its hull will clear the ground and nearby grids. If it won't, the ship backs away from the port first.
- Space docking and carrier docking are unchanged.

See [Docking on planets](Autopilot.md#docking-on-planets).

### Version
- Wristpad and LCD headers now show **OS Version: 3.0.5**.

## Ratwork Logistics 3.0.4: December 29, 2026 (5:26 AM)

**Ratwork Logistics 3.0.4** was updated on the Workshop on December 29, 2026, at 5:26 AM CST (America/Chicago). It improves autopilot docking on planets and automining, and adds an ore filter for the **DEPOSITS** list and a setting for the station ledger.

### Autopilot docking
- **Planet ports:** fixed ships spinning and hovering over vertical or angled planet connectors instead of docking. Every ship uses the improved approach on planet ports tilted up to 60° from straight up.
- **Lining up:** the ship waits for its turn to finish before checking its position, then moves back into place. The turn itself no longer makes it back out and start over.
- **Choosing a connector:** ships with several connectors pick one that lets them dock level on an upward-facing port. Add `[dock]` to a connector's name to choose that connector yourself.
- **Wall and ceiling ports:** if a docking attempt has to back out and try again, the ship recovers the same way. Normal docks on those ports, space docking and carrier docking are unchanged.

See [Docking on planets](Autopilot.md#docking-on-planets).

### Automining
- **PICK CELL:** fixed miners getting stuck while choosing where to dig over large areas. On large areas the miner sweeps the area quickly and only checks shafts near the ore it wants, showing scan progress along the way. Small wobbles while lining up no longer pause the scan.
- **Ice and allowed deposits:** the miner now takes Ice and deposits marked **ALLOW** into account correctly when it decides where it may dig.
- **Deposit depth:** survey hits are checked in detail and moved to their real depth or dropped, so ore and ice no longer appear deeper than they really are.
- **Before launch:** a miner no longer launches to a deposit that has no ore it can dig.
- **Resuming a stop:** a miner resuming an unfinished stop only goes back for the same ore.
- **Logs:** when a dig scan finds no target ore, the log names the ore it was looking for and what was there.

See [Automining](Automining.md).

### Deposits list
- **Full-range scan:** with Ore Priority set to **ANY**, the deposit scan covers the full range, so farther ores are no longer skipped after a few Ice deposits.
- **Grouped entries:** nearby patches of the same ore appear as one entry, and the list shares its rows across ores instead of filling up with the nearest Ice.
- **ORE FILTER:** tap an ore to hide or show it. Hidden ores are left out of the scan and the list.

See [The DEPOSITS view](Automining.md#the-deposits-view).

### Station ledger
- A new **LEDGER** setting under **SYS > GENERAL** offers **FULL** (default), **ERRORS** (only problem entries are recorded) or **OFF**.

See [Station ledger](Control-Hub.md#station-ledger).

### Weapons
- WeaponCore energy weapons whose magazine WeaponCore reports as **Energy** are no longer treated as missing ammo.

See [Mod compatibility](Mod-Compatibility.md).

### Version
- Wristpad and LCD headers now show **OS Version: 3.0.4**.

## Laser updates: December 29, 2026 (1:52 to 1:53 AM)

**Ratwork Mining Laser** and **Ratwork Auto-Welding Laser** (1:52 AM) and **Ratwork Salvage Laser** (1:53 AM) were updated on the Workshop early on December 29, 2026 (CST, America/Chicago).

### Giant Mining Laser
- The Ratwork Mining Laser mod now includes the **Giant Mining Laser**, a capital-scale large-grid mining laser with a 300 m range.
- It is always available in the build menu, whether tiers are on or off. Admins can change its range with **MaxRangeM** in its world config.

See [Giant Mining Laser](Mining-Laser.md#giant-mining-laser).

### Optional laser tiers
- All three laser mods add **Basic**, **Standard** and **Advanced** lasers for large and small grids. Basic has a red beam, Standard a blue beam and Advanced a violet beam.
- Tiers are **off by default**. Admins turn them on with the commands below, then reload the world. Use **off** instead of **on** to turn them off again.
- With tiers on, the tier lasers replace the originals in the build menu. Original lasers already placed keep working with their original stats.
- In worlds with progression, building a Basic unlocks Standard, and building a Standard unlocks Advanced. Finish the block by hand for the unlock to count. For the Mining and Salvage Lasers, large and small grids unlock separately. For the Welding Laser, building either the large or small laser of a tier unlocks the next tier for both sizes.

| Laser | Admin command | Containers you can choose in the terminal |
|---|---|---|
| [Mining Laser](Mining-Laser.md#laser-tiers) | **/mininglaser tiers on** | **Ore storage containers**: where the laser sends ore |
| [Welding Laser](Welding-Laser.md#laser-tiers) | **/weldinglaser tiers on** | **Component source containers**: where the laser takes building components |
| [Salvage Laser](Salvage-Laser.md#laser-tiers) | **/salvagelaser tiers on** | **Salvage storage containers**: where the laser sends salvaged items |

- If you don't choose any containers, the laser uses any connected cargo, as before.
- If a Mining Laser's chosen containers are full, it waits and shows **DESIGNATED CARGO FULL**.

### Optional Focus Lens
- The Mining, Welding and Salvage Lasers share an optional consumable, the **Focus Lens**. It is **off by default**. Admins turn it on with **/rwlasers lens on** and off with **/rwlasers lens off**.
- A laser takes lenses from its own inventory first, then from connected cargo. If none are available, it pauses and shows **NEEDS FOCUS LENS**, then continues once a lens is available.
- Focus Lenses are built on the **Components** tab of every assembler, including the Basic Assembler and Survival Kit. The recipe needs a Superconductor, which still needs a full assembler.

See [Focus Lens](Focus-Lens.md).

### Other laser changes
- **Faster mining target search:** autonomous Mining Lasers start mining much sooner. They start on the first good target and finish the rest of the scan in the background, while still following ore priority.
- **Idle sweep:** lasers slowly look around when they have no target. This is visual only and on by default; turn it off with **Idle sweep** in the terminal.
- **Range multiplier:** admins can scale the range of all lasers in a mod with `/mininglaser range <x>`, `/weldinglaser range <x>` or `/salvagelaser range <x>`, from 0.1 to 5 (1 = normal). The change applies right away. The Giant Mining Laser isn't affected by the Mining Laser multiplier.
- **Ore detector boost:** admins can raise every ore detector to at least 500 m with **/mininglaser oredetector on**, or choose another distance with `/mininglaser oredetector <metres>`. It is off by default. Reload the world to apply it.
- **New look:** updated models with animated cooling vents and longer barrels. The Mining Laser's swivel and head now have collision (a fixed shell since the [afternoon Mining Laser update](#laser-updates-december-29-2026-523-to-524-pm)).

## Ratwork Logistics 3.0.1: December 27, 2026 (7:57 AM)

**Ratwork Logistics 3.0.1** was updated on the Workshop on December 27, 2026, at 7:57 AM CST (America/Chicago). It fixes multiplayer client crashes on large bases, adds a per-player language choice with 7 languages, and brings production upgrades and a few fixes.

### Multiplayer crash fix

- **Large bases in multiplayer:** Core settings, ledger and workplace data moved out of per-block storage into world storage, so large stations no longer corrupt multi-part grid streams when players load or approach them. Existing worlds migrate automatically on load.

### Languages (per player)

- **7 languages:** English, Español, Deutsch, Русский, Français, Português (Brasil) and Türkçe.
- **Per-player setting:** pick your language on the Setup screen, at the top of **HOME > SETTINGS**, or under **SYS > TUNE**. It saves on your own PC, so it only changes your screens and follows you across ships and servers. Nobody else's language changes.
- **Coverage:** the Control Hub, standalone LCD apps, wristpad, Options/Settings, alerts, menus, scroll lists, and ore, ingot and component names.

See [Touch screens and LCDs](Screens-and-LCDs.md#language).

### Production

- **Refinery ORE / INGOTS tab:** a new tab on the Ores & Refining screen lists every ore with its amount and the matching ingot total on the same line. Tap an ore for details and its refinery controls.
- **Assembler QUEUE DEPTH:** choose how many autocraft batches Ratwork keeps queued on one assembler, from 1 to 4 (default 2), so the next batch is ready before the current one finishes.

See [Refineries](Refineries.md#ore--ingots-tab) and [Autocraft](Autocraft.md#batch-size-and-dials).

### Fixes

- **WeaponCore energy weapons:** fixed energy weapon handling on the defense and weapons screens.
- **Space LOOP cargo drones:** fixed cargo drone cycling on a LOOP in space.
- **Long power-pylon chains:** fixed power tracking across long chains of power pylons.

### Screens

- **Bigger Setup screens:** the Setup wizard text, buttons and language picker tiles and flags are larger and easier to read on LCDs.
- **OS Version strip:** wristpad and LCD headers now show **OS Version: 3.0.1**.

## Laser updates: December 27, 2026 (12:19 to 12:25 AM)

**Ratwork Salvage Laser** (12:19 AM), **Ratwork Welding Laser** (12:22 AM) and **Ratwork Mining Laser** (12:25 AM) were updated on the Workshop early on December 27, 2026 (CST, America/Chicago). After updating, reload the world, or restart the game if a reload doesn't pick it up.

### Mining Laser: stronger voxel cleanup

- Angled beams no longer silently skip cleanup higher up the pit. Each pass scans its own centered section along the beam.
- Cleanup reaches twice as far back up the beam (24 m to 48 m), so deeper craters stay clear of floating rock and ice.
- The floating-chunk size limit is doubled, and thin 2-block-thick fins and rock bridges get cleaned up too. Solid crater walls and flat ground are still left alone.
- After the beam stops, the laser runs a short multi-section sweep back up the hole instead of a single pass.
- **Clean up leftovers**, **Filter Stone**, **CLEAR** mode and ore collection work as before.

### Welding Laser: better overlapping coverage

- Overlapping Welding Lasers no longer waste their scan limit on blocks another laser already claimed, or on blocks that are skipped, blocked, being hand-ground or held by a Salvage Laser. Extra lasers no longer sit idle when their zones overlap.
- Each laser starts scanning a grid from its own offset instead of all starting in the same corner.
- Overlapping lasers spread out across different parts of a ship or projection instead of bunching up on the same spot, while still following block priority, and they team up once only one area is left.
- A single laser behaves the same as before.

### Salvage Laser: auto-disassemble and zero-push salvaging

- **Auto-Disassemble Salvage** (new terminal switch, off by default): components the laser salvages are queued for disassembly in a conveyor-connected assembler, so they break back down into raw ingots.
- **Disasm Filter Mode**: Blacklist (default) melts everything except the listed parts; Whitelist melts only the listed parts. The **Disasm Component Filter** list shows **[MELT]** or **[KEEP]** for each part, with toggle and clear buttons.
- You can also edit it in the laser's Custom Data under an `[AutoDisassemble]` section. It stays in sync with the terminal and works in multiplayer.
- It uses a conveyor-connected assembler that is already in Disassembly mode first, or switches an idle assembler with an empty queue and nothing producing. Busy, queued and cooperative assemblers are never touched.
- **Zero-push salvaging:** free-floating and undocked grids are salvaged with no push force, so loose wrecks stop bouncing or spinning away while being cut. Static grids and anchored stations work as before, and the shield, safe-zone, line-of-sight, player keep-out and Welding Laser truce rules are unchanged.

See [Mining Laser](Mining-Laser.md), [Welding Laser](Welding-Laser.md) and [Salvage Laser](Salvage-Laser.md).

## Ratwork Logistics: December 22, 2026 (2:13 AM)

**Ratwork Logistics** was updated on the Workshop on December 22, 2026, at 2:13 AM CST (America/Chicago). Automining gets an AUTO DEMAND mode and fixes for old pits and stuck MAYDAYs, Deposit All leftovers get swept out of cockpits and cryo chambers, and there are autopilot, docking, display and mod compatibility fixes.

This page is the short tour. Each section points at the topic page for the details.

### Automining

- **AUTO DEMAND:** a per-miner switch, off by default, in the miner's **AUTOMINER SETTINGS**. When it's on, the miner goes after the ores your base's assemblers and autocraft are short of, counting raw ore you already have, and falls back to its normal ore priority when nothing is short or no matching deposit is known.
- **Old pits on planets:** approach points are lifted above the ground around a pit that was already dug out, so miners no longer get stuck in the underground HOLD. Pits deeper than the max dig depth are skipped, and a miner that does hit an underground HOLD skips that deposit and returns home.
- **Reload and MAYDAY:** miners no longer call a false "drills lost" MAYDAY right after a reload. Antennas go back to their original settings when a MAYDAY ends, and antennas left stuck on MAYDAY from older saves clean themselves up.
- **Asteroids:** a deposit refused for having no open face now says "no open face" instead of "under a grid / no surface".

See [Automining](Automining.md).

### Cargo sorting

- **Sweep cockpits & cryo:** on by default. While sorting is on, Deposit All (Alt + MMB) leftovers in cockpits, cryo chambers and other ship controllers are moved into cargo. Tag a seat [Manual] to keep items in it.

See [Cargo sorting](Cargo-Sorting.md).

### Autopilot and docking

- **Fast descents:** after a fast FREE-FALL, the autopilot keeps braking with full lift until the descent is slow enough for travel, and uses its real spare upward thrust when climbing over terrain while sinking.
- **Platform connectors:** fixed the docking roll for connectors whose Up axis runs along the docking lane, such as the 5x1x5 Structural Platform Connector.

See [Autopilot basics](Autopilot.md) and [Docking, unloading and loadouts](Docking-and-Loadouts.md).

### Displays and mod compatibility

- **Wristpad and holo screens:** brighter, so they stay readable in shadow and at night with dark lighting mods such as *Space Just Got Real*.
- **Energy weapon mods:** weapons that use a virtual energy charge bigger than their own inventory (for example *Halcyon Arc Systems: Energy Weapons*) are no longer flagged as missing ammo.

See [Wristpad and cockpit holo HUD](Wristpad-and-Holo-HUD.md) and [Mod compatibility](Mod-Compatibility.md).

## Laser updates: December 17, 2026 (2:14 PM)

**Ratwork Mining Laser**, **Ratwork Salvage Laser** and **Ratwork Welding Laser** were updated on the Workshop on December 17, 2026, between 2:14 and 2:15 PM CST (America/Chicago).

### Compact small-grid model (all three lasers)

- The small-grid Mining, Welding and Salvage Lasers now use a compact 3x3x3 model instead of the old 5x5x5 one, so they fit on small ships much more easily.
- Each one got a third build stage to match the new model.
- The small-grid Salvage Laser's conveyor port is now a small conveyor port, so it connects properly to small-grid conveyors.
- The large-grid lasers are unchanged, and so is how the Welding Laser welds.

### Mining Laser: Clean Sweep II

- Leftover cleanup now catches floating chunks that were only held on by invisible dust.
- Thin spikes and slivers left sticking out of the hole walls get shaved off.
- Cleanup looks further back up the pit and along the beam, so ice floating high above the hole gets removed too.

See [Mining Laser](Mining-Laser.md), [Welding Laser](Welding-Laser.md) and [Salvage Laser](Salvage-Laser.md).

## Ratwork Logistics: December 17, 2026 (7:53 AM)

**Ratwork Logistics** was updated on the Workshop three times on December 17, 2026, most recently at 7:53 AM CST (America/Chicago). The autopilot now climbs over mountains in time, Ratwork apps work on every screen, and there are laser miner, automine battery and ground-nav fixes.

This page is the short tour. Each section points at the topic page for the details.

## Autopilot and terrain

- **Mountains:** the autopilot now looks at the ground ahead and climbs over it in time, even with **Ride the net** and **Terrain follow** switched off. When terrain ahead needs more height it climbs harder than before, and the AP log says how much it's climbing for.
- **Ride the net** (terrain riding) is now ON by default for new setups. Saved setups keep whatever you had, and you can still switch it off.
- **Short trips:** miners and ships no longer get shoved 250-400 m straight up on short trips, like a quick hop home or heading down to a dig site. On short legs the lift only gives the clearance the terrain actually needs.
- **Look-ahead:** the terrain look-ahead stops at the end of the trip, so a ridge behind your destination doesn't count as something in the way.

See [Autopilot basics](Autopilot.md) and [Cruise control](Cruise.md).

## Screens and inventory

- **Any screen:** touch now works on every vanilla screen: inset LCDs, corner, curved and transparent LCDs, cockpits, seats, consoles and button panels. Modded screens, such as banner LCDs, learn their touch area from the block itself the first time you aim at them.
- **Tiny screens:** button-panel keys and small console panels show a clean little card with the app name, its status and a fill bar instead of a squished app.
- **Inventory:** the "auto" tag on item rows is hidden when **CRAFT STATUS** colours are on, since the colour already says it's an autocraft item. CRAFT STATUS now shows a small legend (STOCKED / CRAFTING / CAN'T CRAFT). It only colours items you have an autocraft quota on.

See [Touch screens and LCDs](Screens-and-LCDs.md) and [Cargo sorting](Cargo-Sorting.md).

## Laser miners

- Laser miners no longer pause over and over for an "unnamed grid" that isn't really there. That was the Mining Laser's own hidden cutting drill, and the laser now ignores it.
- If a laser miner does pause for a grid, the log shows that grid's block count, owner and first block, so it's easy to tell what it was.
- When the laser switches to a new target, the miner re-checks its poses right away and moves to the best one, instead of waiting out the old pose timer.

See [Automining](Automining.md#mining-with-a-mining-laser).

## Automine

- **Battery:** miners keep enough battery for the climb straight out of the shaft plus what they're using right now, so they shouldn't run flat down in a hole. Short trips close to base get a sensible battery estimate instead of counting as zero.
- **Shallow ore first:** when some shafts have the ore at or near the surface, miners start on those instead of shafts where the ore is buried under stone.
- **Safe radius:** the safe radius around your own grids now includes your base's own grid too.
- **Connector tip:** when you enrol a miner or set its home, you get a tip if its home connector doesn't face down. Down-facing connectors dock most reliably on floor pads.
- **Terrain climb:** the flight out to a mine still keeps its terrain clearance, in proportion to the trip. Once a miner gets near the dig site and starts heading down, the terrain climb shuts off completely, so nothing pushes it back up. Coming home, it also shuts off as the miner closes on the base, so the dock approach takes over cleanly. Drill and laser miners are handled the same way.

Asteroid mining is still a work in progress. Planet mining is the solid one for now.

See [Automining](Automining.md).

## Earlier: December 16, 2026 (4:41 PM)

**Ratwork Logistics** was updated on the Workshop on December 16, 2026, most recently at 4:41 PM CST (America/Chicago). Laser auto mining got a big rework, autominers dock more reliably, and there are new route, loadout, refinery, rover and winch changes since the 7:01 AM upload.

This page is the short tour. Each section points at the topic page for the details.

## Laser auto mining

- **Hovering:** the ship flies to a spot straight above the mining position and comes straight down. It hovers about 20 m above the original ground level and keeps that height even when the lasers cut a deep hole. If the ground below can't be found, it no longer slowly backs up higher and higher.
- **Aiming:** full attitude aiming. The miner yaws, pitches and rolls so the side your lasers are on faces the ore, and picks the pose that gets the most lasers on target. Tilt is limited by your thrust, so a heavy ship stays closer to level.
- **No shot?** If it loses its shot because of angle or line of sight, it repositions instead of calling the deposit finished. When the rest of the ore is out of laser reach, it moves on to the next shaft.
- **Overburden:** rock, ice or other ore sitting on top of your target gets cut through and collected, then it goes back to the target ore.
- **No player pause:** the beam no longer pauses when a player is nearby. The grid safety pause ignores your own ship, anything docked or connected to it, projections and tiny debris, and waits a few seconds of clear space before resuming.
- **Exits:** every exit, recall included, switches the laser off and climbs straight up while leveling out, checks clearance under the whole hull, and only flies off once it's level at travel height. If it gets stuck low it keeps trying, and after 2 minutes it holds so you can take over.
- **Full cargo:** laser ships with full cargo head home to unload instead of getting stuck in HOLD.
- **Laser-only ships** (no drills) are recognized as miners, so the Auto Mining menu, AUTOMINE button, wristpad and Hub all work with them.
- **Logs:** a laser miner says "lasers lost" instead of "drills lost" if it really loses its lasers. If a Mining Laser fills up because it can't empty into your ship's cargo, the log says so and tells you to check its conveyor connection. Log state names are cleaned up, so no more mystery "STATE 24".
- Ships with regular drills mine exactly like before. Asteroid mining is still a work in progress.

See [Automining](Automining.md#mining-with-a-mining-laser).

## Auto mining docking and settings

- **Docking:** miners coming home no longer spin and give up at the pad. If the ship has to roll or flip to line up its connector, it finishes turning, moves back to its spot, and then docks. Regular autopilot docking is unchanged.
- **Settings:** fixed the - and + buttons doing nothing on some Auto Mining settings, including Laser: Filter Stone and Lift Margin.
- **Dump stone removed:** "Dump stone when too heavy" is gone. Auto mining never throws anything out; it just heads home when it's full.

See [Automining](Automining.md).

## Routes, production and other changes

- **Routes:** new **RETURN HOME** button on the Route page. One tap sends the ship home to dock. It's greyed out if no home is set. See [Routes and ports](Routes-and-Ports.md).
- **Refineries:** REFINE FIRST no longer turns off ore slicing. Refineries take one slice at a time with your chosen ore first, and each one queues its own slices without overgrabbing. See [Refineries](Refineries.md).
- **Cargo Loadout:** new **LOADOUT MULTIPLIER** on Cargo | Loadout, x1 to x20, for loading components to build several of the same thing. See [Docking and loadouts](Docking-and-Loadouts.md).
- **Rovers:** a grid with wheels and no thrusters is recognized as a rover, so the wristpad stops saying your rover looks like a ship. See [Autopilot](Autopilot.md).
- **Cable Winch:** winches pull much harder, so they can extend with real loads on the cable. Existing winches left at the old default are upgraded automatically, and any value you set yourself is kept. See [Blocks](Blocks.md).

[Workshop: Ratwork Logistics](https://steamcommunity.com/sharedfiles/filedetails/?id=3831904142)

## Earlier: December 16, 2026 (7:01 AM)

**Ratwork Logistics** went up on the Workshop on December 16, 2026, at 7:01 AM CST (America/Chicago), and **Ratwork Mining Laser** followed a minute later at 7:02 AM CST. Auto mining now works with the Mining Laser, and the Mining Laser cleans up loose leftovers and follows your ore priority.

This page is the short tour. Each section points at the topic page for the details.

### Laser mining for auto mine

- **Auto mining works with the Mining Laser.** Put one on a miner and it skips the digging. It flies out, hovers over the deposit (the open face on asteroids), and lets the laser do the work.
- **The laser only runs in place.** It turns on once the ship is in position and holding still. It stays off for takeoff, travel, docking and everything else, and goes back to how you had it set afterward.
- **Same ore picks.** The laser goes after the same ore the miner's ore list (or the base list) picked.
- **No clear shot?** If the hull is in the way or the laser can't reach, the ship turns, tilts or slides over a bit until it finds an angle that works. If nothing works, it skips that deposit and moves on.
- **Full? Laser off first.** When it's full, it shuts the laser off first, then heads home like normal.
- Ships with regular drills mine exactly like before.

Asteroid mining is still a work in progress.

See [Automining](Automining.md#mining-with-a-mining-laser).

### Mining Laser

- **Clean up leftovers.** While cutting, the laser looks around its cut for loose chunks of rock left hanging and removes them. Ore from them goes into the turret like normal mining, and it does one last sweep right after the beam stops. Only fully loose pieces are removed, and only right around where it's cutting. Filter Stone still works on cleaned-up bits, and CLEAR mode clears them without collecting. There's a new terminal switch, **Clean up leftovers**, on by default, and the info panel shows whether it's on and how many leftover bits it has cleared.
- **Ore priority fix.** The laser follows your ore order. If the ore list was never rearranged, it used to ignore the order and go for the nearest or richest spot. Now the top ore always wins when it's in reach, and Nearest / Richest only decides between spots of the same ore. If a higher-priority ore comes into reach while it's mining something lower, it switches within a couple of seconds.

See [Mining Laser](Mining-Laser.md).

[Workshop: Ratwork Logistics](https://steamcommunity.com/sharedfiles/filedetails/?id=3831904142) · [Workshop: Ratwork Mining Laser](https://steamcommunity.com/sharedfiles/filedetails/?id=3843173404)

## Earlier: December 15, 2026

**Ratwork Logistics** went up on the Workshop on December 15, 2026, at 4:29 PM CST (America/Chicago). Long range ore scans reach further, a miner's ore list is now strict, and the FOOD tab has a new RESERVE setting.

This page is the short tour. Each section points at the topic page for the details.

### Auto mining

- **Long range scans actually reach.** The ore scan covers the widest range set on the base or on any miner, out to 5 km, and it samples more finely, so far deposits don't slip through the gaps anymore.
- **The scan doesn't quit early.** It used to stop after finding a few deposits. Now it keeps going until every miner has a few good deposits of its own top ore to pick from.
- **A miner's ore list is strict.** Set a miner to Gold > Magnesium and it only goes after Gold or Magnesium. It won't wander off to ice or stone. Leave the list empty if you want it to mine anything.
- **No ore in range? It stays home.** Instead of flying to the wrong deposit, the miner stays docked and logs why.
- **No more empty-deposit loops.** If a miner gets to a deposit and finds nothing worth digging, that deposit is skipped from then on. After two empty trips in a row, the miner rests for 10 minutes instead of burning fuel.
- The survey radar shows up to 150 deposits, and miner screens spell out the ore order, for example "Gold > Magnesium only".

See [Automining](Automining.md).

### Food and farming

- **New: Reserve.** Every row on the FOOD tab (Hub and wristpad) has a **RESERVE** setting next to Target, with −10 and +10. Auto food won't use an ingredient below its reserve, so you can keep a stock of veggies, fruit or mushrooms for yourself and meals only get made from the extra.
- Reserve starts at 0, so nothing changes until you set one.
- Raw crops get their own rows now, so you can set a target and reserve on them too.
- Rows held back by a reserve show a **RESERVE LOW** tag, so you know why nothing is cooking.
- **Seed overproduction fixed.** Auto food wasn't counting seeds sitting in planters, farm plots and sorters, so it kept queueing huge seed batches that blocked everything else. It counts seeds across your whole base now and makes them in small batches of 5, still first in line. Meals stay in batches of 100.

See [Food and store trading](Food-and-Store.md).

### Thanks

Thanks to KeithFromCanada for the mining reports and Enstain for catching the seed problem.

[Workshop: Ratwork Logistics](https://steamcommunity.com/sharedfiles/filedetails/?id=3831904142)

## Earlier: December 14, 2026

**Ratwork Logistics** went up on the Workshop on December 14, 2026, at 4:18 PM CST (America/Chicago). Your miners can now go out and dig on their own, and there are new screen and production options plus a batch of fixes since the December 7 upload.

This page is the short tour. Each section points at the topic page for the details.

### Automining

Dock a ship with drills and a Ratwork Nav block at your base. Open the base Hub, go to **OPS > AUTO-MINING** and tap **AUTOMINE**. The base scans for ore around itself, with no ore detector needed, and any ore can be the target, Ice included. The miner flies out, digs, comes back to the same pad, unloads, refills, charges up and goes again.

- Each miner has **START**, **ABORT** (drills off, climb out, hold right there) and **RECALL** (climb out, fly home, dock, unload and stay), plus a RUNNING / STOPPED / RECALLING / HOME badge.
- The **DEPOSITS** view lists what the scan found, with distance, rough size and status. Tap one for a GPS marker or hit **SEND**. **SCAN NOW** starts a fresh scan.
- It digs a grid of shafts square to the ore box, starting in the top-left corner and sweeping back and forth row by row. Each shaft is dug through its own ore, and every exit climbs straight out first.
- When cargo is full, or it's too heavy to climb out with a good margin, it climbs out, flies home, unloads and comes back to the same shaft. It never throws ore away out in the field.
- Each miner has its own settings, exclusion range and no-mine zones, an automining log, and a **DISTRESS** MAYDAY with a red GPS marker if it gets really stuck.
- Any GPS stop on a normal route can be a **MINE** stop too.

**Asteroids and space:** automining on asteroids is new and **still a work in progress**, and it hasn't been tested in game yet. The miner digs in from an open face of the ore box and climbs back out the same way. Planets are unaffected.

See [Automining](Automining.md).

### Carrier homes and ports

Thanks to Enstain for reporting that **SET HOME** did nothing for a miner docked to a carrier. A connector on another ship now works as a home and follows the carrier. **RETURN HOME** waits beside the carrier while it moves, then docks once it stops. **ADD PORT** accepts carrier connectors too, and a failed SET HOME tells you the reason. If a home pad stays busy for 3 minutes, an autominer tries another saved port, and the MY PORTS list on a docked ship is tidied up.

See [Routes, ports, home and LOOP](Routes-and-Ports.md).

### Refineries and assemblers

- Thanks to Keith for reporting that **REFINE FIRST** put all 5,000 gold ore into one refinery and left the other fifteen empty. Ore is now shared out evenly across the refineries that can take it.
- Keith also couldn't set a target for Superconductors and other components on a grid with a Basic Assembler plus regular ones. That couldn't be reproduced, but the item list now also includes anything the game itself says one of your assemblers can build.
- **Ore order AUTO (demand):** refineries look at what your assemblers actually need, and the ore that would take longest to cover goes first. REFINE FIRST and ores you switched off still win. Off by default, in Hub **SYS > TUNE** or the Core terminal.
- **REFINE FIRST** can be switched off from the Hub now. The button reads **REFINING FIRST - STOP**, and **BUILDING FIRST** works the same way.
- Assembler rows that say **NEEDS MATERIAL** now name the material and how much is short, like "needs Silicon -1.2k".

See [Refineries](Refineries.md) and [Autocraft](Autocraft.md).

### Screens and other fixes

- Thanks to Sadevon27 for reporting that after flying away from the base and coming back, every Ratwork LCD showed only the header with no data until a game restart. Screens now notice missing or old data and ask the server for a fresh copy once you're back in range.
- **Hover tips:** type `/ratwork tips hover`. Rest your crosshair on a row and a small popup shows the details, like every missing material on a craft row. `/ratwork tips key` shows a (!) on rows with more info while you hold CTRL. Off by default, saved on your own PC.
- **Linked power (Pipelines):** if you use Pipelines And Powerlines, grids hooked up with a Dataline now count in POWER. Off by default.
- A ship pasted from a blueprint made in another world showed a red "Saved nav came from another world" banner that only CLEAR would remove. The server now clears the old route, home pad and ports by itself and leaves a small note.
- The seated holo **ROUTE** screen keeps **FLY ROUTE**, **LOOP** and **ASSIST** at the bottom, and the bottom-right text isn't cut off anymore.

See [Touch screens and LCDs](Screens-and-LCDs.md), [Power](Power.md) and [Autopilot](Autopilot.md).

### Heads up

Fully restart the game (or the dedicated server) after updating so the scripts recompile. If a miner does something odd, send its automining log.

[Workshop: Ratwork Logistics](https://steamcommunity.com/sharedfiles/filedetails/?id=3831904142)

## Earlier: December 7, 2026

**Ratwork Logistics** went up on the Workshop on December 7, 2026, at 3:00 PM CST (America/Chicago). This covers a carrier fix for docked miners on the autopilot, two new switches on the inventory screens, and a hotfix for the ore list on the Hub.

This page is the short tour. Each section points at the topic page for the details.

### Carriers keep their docked miners

When a ship leaves a pad, the autopilot unlocks the connector it is parked on and backs out. On a carrier it could grab the first locked connector it found, and that could be the one holding a miner. The miner got dropped, and the carrier could back out along the wrong direction. Now the autopilot only lets go of the connector docked to the **station or pad** you are leaving (your saved home or dock connector first), never one that holds a ship docked to you.

- **Carrier with docked miners, not docked anywhere:** nothing gets unlocked, the miners ride along, and it moves on to the next step of the route.
- **Carrier docked to a station and carrying miners:** only the station connector is released. The miners stay put.
- **A normal ship docked to a station** behaves as before.
- The same rule applies to the cargo-stop checks, rover docking and the jump check, so a carrier with miners is no longer treated as docked to another grid when you jump.

See [Autopilot](Autopilot.md) and [Docking, unloading and loadouts](Docking-and-Loadouts.md).

### Inventory screens: SHOW % and CRAFT STATUS

With a target on a lot of rows, the extra percentage made the list busy. Two new switches sit on the Inventory LCD and on the Hub **CARGO > INV** tab, under SORT / CONTAINERS on touch screens. Both are saved per screen.

- **SHOW %** turns the percentage next to *have / target* on or off. It is **off** by default, so rows read as a clean "1.2k / 2k". The thin bar under the row still shows how full the target is, and the full percentage is still in the item's detail panel.
- **CRAFT STATUS** colours the amount and the bar of an item kept stocked by AutoCraft: **green** = stocked (at or above the quota), **orange** = being crafted (queued or in an assembler), **red** = can't craft right now (missing material, no assembler for it, blocked or stalled). Paused targets, and AutoCraft being off, keep the normal colours. It is **on** by default.

Each LCD remembers its own choice, and it syncs in multiplayer like the rest of the saved screen view. Screens you already had switch to the clean look and the status colours after the update.

See [Cargo sorting](Cargo-Sorting.md).

### Hotfix: ore list scroll on the Hub

On **Hub PROD > LINE**, with a refinery open, the ore priority list at the bottom of the panel would not scroll, so ores further down stayed off the screen. The same happened on a wide (2-panel) Hub. The machine list behind the panel was still taking the scroll wheel and drag. It now leaves them alone while the panel is open, and the ore list has up / down arrows for wall LCDs that don't have a wheel.

See [Refineries and ore priority](Refineries.md).

### Heads up

Fully restart the game (or the dedicated server) after updating so the scripts recompile.

[Workshop: Ratwork Logistics](https://steamcommunity.com/sharedfiles/filedetails/?id=3831904142)

### Earlier: December 6, 2026

**Ratwork Logistics** went up on the Workshop on December 6, 2026, around 4:01 PM CST (America/Chicago). This covered inventory targets, a station cargo-tab fix, Save to Loadout on the Build screen, and three bug fixes people ran into.

### Inventory targets

On the Inventory screen, the Hub **CARGO > INV** page or the wristpad, pick any item and press **SET TARGET**. Ores, ingots, components, ammo, tools, anything.

- The number pad takes **k** (thousands) and **M** (millions), so 50k or 2M is quick to type. **CLEAR TARGET** removes it.
- The card then shows *have / target* and a percent, with a thin bar under it. Amber under 50%, normal 50 to 99%, green at 100% and up. The bar stops at 100%, but the number keeps counting if you go over.
- No target set but you have an autocraft quota? The card uses that amount and marks it *auto*.
- It is **display only**. It never drives autocraft, refining or sorting, so you can set a target without changing how anything behaves.
- Saved with the Core, carried by Core presets, and old saves just load with no targets. Fits the 1x1 screen, the wristpad and the holo.

See [Cargo sorting](Cargo-Sorting.md).

### Station cargo tab and Save to Loadout

- On a **Station** Core the CARGO sub-tab is **DOCK** again. Loadouts only exist on ship and rover Cores, so a station showed an empty LOADOUT page. There is now a short note on that page telling you to link to the ship to edit its loadout. Ships and rovers still say **LOADOUT**.
- **SAVE TO LOADOUT** on the Build (projector) screen now asks which docked ship to save to. Pick one and the projection's full component list is merged into that ship's loadout (it raises amounts, it never lowers them). No docked ship with a Core? You get a small note instead of the button. Works on station projectors too, and fits the 1x1, pad and holo.

See [Docking, unloading and loadouts](Docking-and-Loadouts.md).

### Sort interval on dedicated servers

The server was already refusing to sort faster than its minimum, but the Core screen and slider still let you pick 2 seconds, so it looked like the setting was ignored. Now the server clamps whatever a client sends (slider, Hub **TUNE**, imported Core presets), and the slider and TUNE row start at the server's minimum and show the value that really runs. If the minimum is high, the slider stretches so it still has a range. Changed the minimum in the config? **`/ratwork reload`** now pushes it to players straight away.

See [Cargo sorting](Cargo-Sorting.md) and [Server admin](Server-Admin.md).

### Wrong alert sound in multiplayer

The game syncs a sound block's selected sound slowly, but the Play command goes out instantly, so on other players' machines the block sometimes played the *previous* sound. Now the sound (and its volume and loop) are set first and Play follows half a second later in multiplayer. Single player has no delay. This covers the Alarm blocks, the self destruct and shield sirens, and the music and voice lines on sound blocks. Screen audio on LCDs sends the sound and the trigger together, so it did not have this problem.

When several different alerts first appear in the very same moment, only the most severe is voiced. That's on purpose, so you don't get a wall of speech.

See [Alarms, sound and music](Alarms-Sound-Music.md).

### Public Title window on the first click

The first time you pressed F on a Ratwork LCD that had not finished registering yet, the game's Public Title window could stay open. Cleanup now also arms from where you are looking, so that first click is covered. F on other blocks (doors, refills) and anything with a tool in hand are unchanged.

See [Touch screens and LCDs](Screens-and-LCDs.md).

### Earlier: 3.0.0 Rat Tap (December 4, 2026)

**Ratwork Logistics 3.0.0** went up on the Workshop on December 4, 2026, around 7:46 PM CST (America/Chicago). The headline is in the name: Ratwork now has its own built-in touch engine, called **Rat Tap**. You no longer need [Touch Screen API](https://steamcommunity.com/sharedfiles/filedetails/?id=2668820525) for Ratwork.

### Rat Tap

Ratwork aims and clicks on its own now. Every LCD, Core, wristpad and holo works out of the box, with nothing extra to subscribe to.

- Still have Touch Screen API subscribed? That's fine. Other mods that use it keep working, and it doesn't conflict with Ratwork.
- Prefer the old aim path? Type `/ratwork touch engine tap`. The default is Rat Tap (`/ratwork touch engine rat`). `/ratwork touch` prints which one is on.
- Small labels are a bit larger, and text lines up on whole pixels, so the pad and LCDs read sharper.
- A Hub nobody is touching does less work. MAP, MUSIC and PERF still update live.
- Drag a list to scroll it. A quick tap still clicks.
- Scroll ticks and click sounds are heard only by you. Set them with `/ratwork touch sounds on|off|quiet|normal|loud`.

The "Touch API missing" nags are gone too.

See [Touch screens and LCDs](Screens-and-LCDs.md) and [Quick start](Quick-Start.md).

### Pointer

- On the wristpad and the seated holo HUD, the old round cursor is gone. You get an arrow the same size as the normal game cursor. The tip is the click point.
- If the tip ever looks off on your setup, type `/ratwork cursor calibrate` while you are aiming at a screen, put the tip on the dot, and click. `/ratwork cursor up`, `down`, `left` and `right` nudge it by hand. `/ratwork cursor reset` puts the built-in default back.
- Placed LCDs just use your normal crosshair. Nothing extra is drawn on them.
- The old pointer modes (`crosshair` / `dot` / `off`) are gone. There is just one pointer now.
- The pad **SETTINGS** page has a Pointer sensitivity control. The default is 0.5. If you already had a setting saved, it is kept.
- GPS markers hide while the pad is up, so you can actually read it. They come back when you lower it. Default is on. Toggle it with `/ratwork pad gps on|off`.

See [Wristpad and holo HUD](Wristpad-and-Holo-HUD.md).

### Quiet Radio

Nobody gets blasted with music because a faction mate hit play.

- Music is per player. What you play on your pad or holo is just for you.
- The base radio on a Hub LCD is only heard by people who turn on **Hear shared music**. It is off by default. You'll find it on the Hub **MUSIC** page and the pad **SETTINGS** page.
- **STOP** anywhere stops what *you* hear.
- **STOP RADIO FOR EVERYONE** on Hub MUSIC shuts the base radio off for everybody.
- Chat: `/ratwork music shared on|off | stop`.

See [Alarms, sound and music](Alarms-Sound-Music.md).

### Lighting

- **SHUFFLE** picks a random preset on a timer (default every 5 seconds; you can change it). It skips Blackout and White Light.
- **FLICKER** makes lights stutter on their own, each on its own rhythm. It can run with Shuffle.
- **SYNC FLICKER** is separate: the whole grid dips at once, like a real brownout (two rapid dips). Set how often it hits, every 1 to 10 seconds. It can't run at the same time as FLICKER. **CLEAR** turns both flicker modes off.
- Three new presets: **Synthwave**, **Deep Space** and **Toxic**.
- Lights voice is on by default now, and it talks from your screens.

See [Lighting](Lighting.md).

### Sound from your screens

Lighting voice, threat alarms and self-destruct warnings all play from your Ratwork LCDs. You don't need a sound block.

If you already have a sound block or a Ratwork Alarm set up, that path still takes over, so you won't hear things twice.

See [Alarms, sound and music](Alarms-Sound-Music.md).

### Night mode

When the sun goes down, night mode covers the shortfall in order: wind first, then hydrogen engines, then reactors, with batteries helping out. It steps back down when solar comes back.

- It waits a bit before switching, so it doesn't flip things on and off every few seconds.
- Wind is never switched off.
- Tag blocks **[Backup]** to limit it to just those. **[Manual]** and **[Renewable]** blocks are never touched.

See [Power](Power.md).

### Autopilot

- A new **AUTOPILOT** line on your HUD: cyan while flying, amber while waiting. Hiding the HUD hides it too.
- Tag lights **[Autopilot]** and they go green while flying and amber while waiting, then go back to how they were.
- New AP option: **Cancel with keys only**. When it's on, looking around with the mouse won't cancel AP. Off by default.
- New **Ratwork AP Log** LCD app, plus a plain-text **[AP Log]** LCD that plays nicely with HUD LCD mods.

See [Autopilot basics](Autopilot.md).

### Screens and cleanup

- Scroll fix: Craft, Priority, Power and MAP no longer draw over the Hub, and scrolling is smooth on every scroll screen.
- **HOME** got tidied up. The footer is gone, weather and uptime sit in a small corner box, and you get more alert rows (with icons). If there are too many, there's a **+n more** you can tap.
- The top line on HOME now says which Core you're linked to: "Linked to Station Core" or "Linked to Ship Core", plus its name.
- Clearer button names: **Auto Defense: On/Off**, **Defensive Mode: On/Off**, **Auto Warning**, **Pause Auto 5 min**, **Power Save**, **HUB +2 DOCKED**.
- The old "Red Alert" labels now say what they do: **Threat Alarm** (lights and alarms go red when you're under attack), **RED ALERT LIGHTS** (lights-only preset), **AUTO RED LIGHTS: DAMAGE / SELF-DESTRUCT**, and the colour theme is just **Red theme**.
- Pad **SYS > LOG** is easier to read. Events, activity and members are stacked, and rows don't run into the scrollbar.
- Buttons get a hover outline so you can see what you're about to tap.

See [Control Hub tabs](Control-Hub.md) and [Defense](Defense.md).

### Heads up (3.0.0)

You don't need Touch Screen API for Ratwork anymore. Feel free to unsubscribe from it, unless another mod you use still needs it. After updating, do a full Space Engineers restart so the scripts recompile.

[← Back to Home](index.md)
