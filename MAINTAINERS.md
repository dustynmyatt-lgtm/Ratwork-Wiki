# Maintainer notes (not player-facing)

Player pages describe what is **on the Steam Workshop**, not test builds. When a new version is uploaded, diff its Workshop changelog against the table below and update only the pages it touches.

## Baseline used for this draft (Dec 1 2026)

| Mod | Workshop ID | Version / last upload this wiki matches |
|---|---|---|
| Ratwork Logistics | 3831904142 | 2.8.1, update of Nov 30 2026 ~4:15 PM CST (cruise ignores tiny debris) |
| Ratwork Mining Laser | 3843173404 | Workshop description as of Dec 1 2026 |
| Ratwork Welding Laser | 3844958053 | Workshop description as of Dec 1 2026 |
| Ratwork Salvage Laser | 3845593301 | Workshop description as of Dec 1 2026 |
| Ratwork Combat Lasers | 3846195064 | Workshop description as of Dec 1 2026 |

## Pages and what they match

All pages under `docs/` match the Logistics baseline above, except the laser pages, which match their own Workshop descriptions:

- `Mining-Laser.md` → Mining Laser
- `Welding-Laser.md` → Welding Laser
- `Salvage-Laser.md` → Salvage Laser
- `Combat-Lasers.md` → Combat Lasers (Logistics hook described on `Defense.md`)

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

## Rules for edits

- Only document features that are in a Workshop upload.
- No internal build IDs or file paths on player pages.
- Don't duplicate the full command list; point at `/ratwork help`.

## Public site

The player-facing site is GitHub Pages: https://dustynmyatt-lgtm.github.io/Ratwork-Wiki/

It builds from `docs/` with Just the Docs (`docs/_config.yml`). Home is `docs/index.md`. Each topic page needs YAML front matter (`title`, `parent`, `nav_order`, `layout: default`). Section landing pages (`getting-started.md` and the other group files) are nav-only; don't put new feature claims there. Keep this file at the repo root so it stays off the public site.

After editing pages, push to `main` and Pages rebuilds automatically.
