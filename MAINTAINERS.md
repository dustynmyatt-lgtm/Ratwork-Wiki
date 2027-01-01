# Maintainer notes (not player-facing)

Player pages describe what is **on the Steam Workshop**, not test builds. When a new version is uploaded, diff its Workshop changelog against the table below and update only the pages it touches.

## Baseline used for this draft (Logistics: Jan 1 2027, 4:25 PM CT, 3.1.2; Mining Laser: Dec 29 2026, 5:23 PM CT; Welding Laser: Dec 29 2026, 5:23 PM CT; Salvage Laser: Dec 29 2026, 5:24 PM CT)

Steam published-file metadata has no separate version string for these uploads. Cite the Workshop change-notes title and the upload time (America/Chicago). Do not put internal build IDs on player pages.

| Mod | Workshop ID | Version / last upload this wiki matches |
|---|---|---|
| Ratwork Logistics | 3831904142 | Workshop update of Jan 1, 2027, 4:25 PM CT — 3.1.2: fleet lights, base subgrids ignored by miners, separate miner lanes, holding slots above the base, docking deadlock recovery, quieter arrival queue log, wristpad stays open during world saves. This includes the changes staged for 3.1.1, which was not a separate upload. Previous baseline: Workshop update of Dec 31, 2026, 4:55 AM CT — 3.1.0: mining fleet enrollment and home pads, active/inactive, remove and locate controls, hostile hold, mute miners, deposit sharing, launch and docking limits, Focus Lens restocking, laser range and returns. Previous baseline: Workshop update of Dec 30, 2026, 7:31 PM CT — 3.0.10: AUTOMINE OPTIONS and AUTOMINE FLEET pages, split demand, duplicate miner listing fix, idle turret shutdown, per-player screen brightness, touch fix. Previous baseline: Workshop update of Dec 30, 2026, 5:04 PM CT — 3.0.9: asteroid AutoMine zero-gravity drilling and detour planning time limit, input blocks shared with other mods, AutoMine refill wait, dumping cargo with Sorting off, dump result reasons. 3.0.8 was not a separate upload; its changes are in 3.0.9. Previous baseline: Workshop update of Dec 29, 2026, 3:24 PM CT — 3.0.7: asteroid AutoMine approach and path planning, Mining Laser tiers recognized by AutoMine, AutoMine setting fixes, slow-turn hold, dark orange pointer. 3.0.6 was not a separate upload; its changes are in 3.0.7. Previous baseline: Workshop update of Dec 29, 2026, 6:49 AM CT — 3.0.5: automining ground clearance and planet docking lift check. Previous baseline: Workshop update of Dec 29, 2026, 5:26 AM CT — 3.0.4: planet docking, automining scans, DEPOSITS ore filter and grouping, station ledger setting, WeaponCore Energy magazine fix. Previous baseline: Dec 27, 2026, 7:57 AM CT — 3.0.1: MP grid-streaming crash fix (world storage), per-player 7-language UI, refinery ORE / INGOTS tab, assembler QUEUE DEPTH, WeaponCore energy weapons, space LOOP cargo drone and long pylon chain fixes, larger Setup screens (previous baseline: Dec 22, 2026, 2:13 AM CT — AUTO DEMAND automine mode, Sweep cockpits & cryo, pit / MAYDAY / asteroid status fixes, wristpad and holo brightness, energy weapon ammo compat, fast descent braking, platform connector roll (previous baseline: Dec 17, 2026, 7:53 AM CT — ground nav on short trips, automine terrain climb off near the dig site and base (after the Dec 17, 7:02 AM CT upload: autopilot climbs over mountains, touch on any screen, inventory CRAFT STATUS legend; and the Dec 17, 7:28 AM CT upload: laser miner pause fix, automine battery reserve, shallow ore first, safe radius, connector tip). Previous baseline: Dec 16, 2026, 4:41 PM CT |
| Ratwork Mining Laser | 3843173404 | Workshop update of Dec 29, 2026, 5:23 PM CT — "Ratwork Mining Laser": Ore storage containers list shows only conveyor-connected containers. Previous baseline: Workshop update of Dec 29, 2026, 3:23 PM CT — "Fixed Ships Drifting": drift fix, fixed head collision shell. Previous baseline: Workshop update of Dec 29, 2026, 1:52 AM CT — "Ratwork Mining Laser Update": Giant Mining Laser, optional tiers, Focus Lens and new controls. Previous baseline: Workshop update of Dec 27, 2026, 12:25 AM CT — "Stronger Voxel Cleanup" (previous baseline: Dec 17, 2026, 2:14 PM CT — "Clean Sweep II + Compact Small-Grid Model" (previous baseline: Dec 16, 2026, 7:02 AM CT — Clean Up Leftovers, Ore Priority Fix) |
| Ratwork Welding Laser | 3844958053 | Workshop update of Dec 29, 2026, 5:23 PM CT — "Ratwork Welding Laser": head collision from the afternoon update removed, components from any working conveyor-reachable inventory, waiting text lists only missing components, small-grid research fix. The afternoon head collision upload (3:23 PM CT) was reverted at 4:22 PM CT ("If it aint broke, don't fix it. xD"). Previous baseline: Workshop update of Dec 29, 2026, 1:52 AM CT — "Ratwork Welding Laser Update": optional tiers, Focus Lens and new controls. Previous baseline: Workshop update of Dec 27, 2026, 12:22 AM CT — "Better Overlapping Laser Coverage" (previous baseline: Dec 17, 2026, 2:15 PM CT — "Compact Small-Grid Model" (previous upload: Dec 2, 2026, 7:21 PM CT — "Fix: joining players could lose a whole ship"; nothing in between) |
| Ratwork Salvage Laser | 3845593301 | Workshop update of Dec 29, 2026, 5:24 PM CT — "Ratwork Salvage Laser": armed-ship guard, connected-only component storage including subgrids, head collision from the afternoon update removed. The afternoon head collision upload (3:24 PM CT) was reverted at 4:22 PM CT ("If it aint broke, don't fix it. xD"). Previous baseline: Workshop update of Dec 29, 2026, 1:53 AM CT — "Ratwork Salvage Laser Update": optional tiers, Focus Lens and new controls. Previous baseline: Workshop update of Dec 27, 2026, 12:19 AM CT — "Auto-Disassemble Salvage + Part Filter" and zero-push salvaging (previous baseline: Dec 17, 2026, 2:14 PM CT — "Compact Small-Grid Model" (previous upload: Dec 2, 2026, 7:21 PM CT, change notes published blank, same joining-player / Drain All load fix as Welding; nothing in between) |
| Ratwork Combat Lasers | 3846195064 | Workshop description as of Dec 1 2026 (not part of the Dec 2, Dec 3, Dec 4, Dec 6 or Dec 7 uploads) |
| Ratwork Terrafab & Data Center | 3859356221 | First Workshop publication, Dec 19, 2026 |

## Pages and what they match

All pages under `docs/` match the Logistics baseline above, except the laser pages, which match their own Workshop uploads:

- `Mining-Laser.md` → Mining Laser
- `Welding-Laser.md` → Welding Laser
- `Salvage-Laser.md` → Salvage Laser
- `Combat-Lasers.md` → Combat Lasers (Workshop item unchanged since Dec 1; note added that the Logistics turret LOS toggle does not apply to them)
- `Terrafab-Data-Center.md` → Ratwork Terrafab & Data Center (Workshop cards copied to `docs/images/terrafab/` so Pages serves them)
- `Wingman.md` → Logistics wingmen (formation from the Dec 2 upload; dock, launch, Fleet LCD and hold text through the earlier Dec 3 "Open Channel 2" upload)

The Dec 17 afternoon laser uploads (compact small-grid models on all three, Clean Sweep II on the Mining Laser) moved those three rows to Dec 17. The Dec 16 Logistics upload came with a Mining Laser upload (leftover clean-up and ore priority), so that row moves to Dec 16. The Welding and Salvage Laser rows stay on Dec 2. Combat Lasers were not part of that upload either; the Logistics turret LOS toggle does not apply to them. Earlier Logistics notes (Open Channel 2, Mind the Gap, Auto-door hotfix, and 3.0.0 Rat Tap) are still current unless a later page supersedes them. Existing Wingman pages were left as they are.

## Images

Everything in `docs/images/` is a **simulated** preview from the mod's screen preview tooling, not an in-game capture. Replace with real screenshots when available and drop the "Simulated preview" caption on that page.

| Image | Source | Used on |
|---|---|---|
| hub-home-wide.png | simulated | Quick-Start, Control-Hub |
| wristpad-home.png | simulated | Quick-Start |
| hub-ops-route.png | simulated | Autopilot |
| hub-route-presets.png | simulated | Routes-and-Ports |
| refinery-priority.png | simulated | Refineries |
| autocraft-item.png | simulated | Autocraft |
| autocraft-settings.png | simulated | Autocraft |
| hub-addl-shields.png | simulated | Defense |
| hub-admin-settings.png | simulated | Server-Admin |
| hub-perf.png | simulated | Server-Admin |
| hub-ops-fleet.png | simulated (from the mod's Fleet board layout; banners and internal IDs removed) | Fleet-and-Map, linked from Wingman |
| hub-ops-link.png | simulated (link list; annotation bar and version stamp removed) | Control-Hub |
| wristpad-link.png | simulated (on-foot LINK screen with no Core; annotation bar and version stamp removed) | Wristpad-and-Holo-HUD |
| lighting-rock-n-roll.png | simulated (one ROCK N ROLL loop; title bar removed) | Lighting |
| hub-cargo-inv-targets.png | simulated (Inventory cards with targets on a wide Hub; annotation bar removed) | Cargo-Sorting |
| inv-set-target.png | simulated (SET TARGET number pad on a 1x1; annotation bar removed) | Cargo-Sorting |
| hub-ops-automine-fleet.png | simulated (layout from the automining screen code; example miner and scan values) | Automining |
| hub-ops-automine-options.png | simulated (layout from the automining screen code; example settings) | Automining |
| hub-ops-automine-deposits.png | simulated (layout from the automining screen code; example deposits) | Automining |
| hub-home-settings-brightness.png | simulated (layout from the settings screen code) | Screens-and-LCDs |
| hub-sys-weapons-idle-turrets.png | simulated (layout from the weapons screen code; example turret count) | Defense |
| hub-cargo-dock-station.png | simulated (Station CARGO > DOCK on a wide Hub; annotation bar removed) | Docking-and-Loadouts |
| build-save-to-loadout.png | simulated (SAVE TO LOADOUT ship picker on a 1x1; annotation bar removed) | Docking-and-Loadouts |

## Rules for edits

- Only document features that are in a Workshop upload.
- No internal build IDs or file paths on player pages.
- Don't duplicate the full command list; point at `/ratwork help`.

## Public site

The player-facing site is GitHub Pages: https://dustynmyatt-lgtm.github.io/Ratwork-Wiki/

It builds from `docs/` with Just the Docs (`docs/_config.yml`). Home is `docs/index.md`. Each topic page needs YAML front matter (`title`, `parent`, `nav_order`, `layout: default`). Section landing pages (`getting-started.md` and the other group files) are nav-only; don't put new feature claims there. Keep this file at the repo root so it stays off the public site.

After editing pages, push to `main` and Pages rebuilds automatically.
