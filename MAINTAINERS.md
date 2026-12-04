# Maintainer notes (not player-facing)

Player pages describe what is **on the Steam Workshop**, not test builds. When a new version is uploaded, diff its Workshop changelog against the table below and update only the pages it touches.

## Baseline used for this draft (Logistics: Dec 3 2026)

Steam published-file metadata has no separate version string for these uploads. Cite the Workshop change-notes title and the upload time (America/Chicago). Do not put internal build IDs on player pages.

| Mod | Workshop ID | Version / last upload this wiki matches |
|---|---|---|
| Ratwork Logistics | 3831904142 | Workshop update of Dec 3, 2026, 11:28 PM CT — "Auto-door hotfix" (also includes the earlier same-night "Mind the Gap" notes, published at 10:46 PM CT) |
| Ratwork Mining Laser | 3843173404 | Workshop update of Dec 2, 2026, 7:21 PM CT (change notes published blank; same joining-player / Drain All load fix as Welding) |
| Ratwork Welding Laser | 3844958053 | Workshop update of Dec 2, 2026, 7:21 PM CT — "Fix: joining players could lose a whole ship" |
| Ratwork Salvage Laser | 3845593301 | Workshop update of Dec 2, 2026, 7:21 PM CT (change notes published blank; same joining-player / Drain All load fix as Welding) |
| Ratwork Combat Lasers | 3846195064 | Workshop description as of Dec 1 2026 (not part of the Dec 2 or Dec 3 uploads) |

## Pages and what they match

All pages under `docs/` match the Logistics baseline above, except the laser pages, which match their own Workshop uploads:

- `Mining-Laser.md` → Mining Laser
- `Welding-Laser.md` → Welding Laser
- `Salvage-Laser.md` → Salvage Laser
- `Combat-Lasers.md` → Combat Lasers (Workshop item unchanged since Dec 1; note added that the Logistics turret LOS toggle does not apply to them)
- `Wingman.md` → Logistics wingmen (formation from the Dec 2 upload; dock, launch, Fleet LCD and hold text through the earlier Dec 3 "Open Channel 2" upload)

The later Dec 3 Logistics uploads ("Mind the Gap" at 10:46 PM CT, then "Auto-door hotfix" at 11:28 PM CT) did not include the Mining, Welding or Salvage Laser Workshop items. Those rows stay on Dec 2. Combat Lasers were not part of those uploads either; the Logistics turret LOS toggle does not apply to them.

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

## Rules for edits

- Only document features that are in a Workshop upload.
- No internal build IDs or file paths on player pages.
- Don't duplicate the full command list; point at `/ratwork help`.

## Public site

The player-facing site is GitHub Pages: https://dustynmyatt-lgtm.github.io/Ratwork-Wiki/

It builds from `docs/` with Just the Docs (`docs/_config.yml`). Home is `docs/index.md`. Each topic page needs YAML front matter (`title`, `parent`, `nav_order`, `layout: default`). Section landing pages (`getting-started.md` and the other group files) are nav-only; don't put new feature claims there. Keep this file at the repo root so it stays off the public site.

After editing pages, push to `main` and Pages rebuilds automatically.
