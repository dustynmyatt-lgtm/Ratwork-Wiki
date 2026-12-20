---
title: Terrafab & Data Center
layout: default
nav_order: 12
---

# Ratwork Terrafab & Data Center

**Short version:** etch silicon wafers in an EUV Lithography Machine, package Ratwork GPUs in a GPU Fab, and build server racks from those GPUs. Racks pool their Compute in a Data Center Controller, which cashes it out for Space Credits, Zone Chips, or a currency your server admin set up.

[Workshop page](https://steamcommunity.com/sharedfiles/filedetails/?id=3859356221) · No other mods needed. The blocks show up in the **Ratwork Logistics** G-menu category.

![Ratwork Terrafab & Data Center](images/terrafab/card_1_hero.png)

## Quick setup

1. Build an **EUV Lithography Machine** in vacuum (space, or a room pumped down to 5% oxygen or less) and conveyor it to a working **Hydrogen tank**.
2. Conveyor a **GPU Fab** to the EUV machine so wafers flow in.
3. Build **Server Racks** and a **Data Center Controller** on the same grid.
4. Give Standard racks cooling: a pressurized room with working Air Vents, or an **In-Row Chiller** plus a **Water Pump**. Sealed racks cool themselves.
5. Put **Ledger Cartridges** in the Controller's vault (or in cargo on the same grid with Auto-Pull on). Pick a **Payout Currency** in the Controller's terminal.

## Semiconductor fab supply chain

![Semiconductor fab supply chain](images/terrafab/card_2_semifab_chain.png)

### 1. EUV Lithography Machine

Large grid, 3x2x2. Draws 12 MW while working (0.5 MW standby).

- Etches **1 Ratwork EUV Wafer every 20 s** from **0.5 Silicon + 0.05 Gold + 0.05 Silver**.
- Needs **vacuum**: 5% oxygen or less at the machine. Otherwise it shows **VACUUM FAULT** and holds production.
- Needs **Hydrogen** from a working Hydrogen tank connected by conveyor. It uses **50 L/s while etching**. With no Hydrogen it shows **NO H2 GAS**.
- Queue wafers from the **Ratwork EUV Wafers** blueprint class, which only this machine has.

### 2. GPU Fab

Large grid, 2x2x2. Draws 4 MW while working (0.25 MW standby).

- Packages **4 Ratwork GPUs every 15 s** from **1 EUV Wafer + 2 Iron + 1 Nickel + 1 Cobalt + 0.1 Gold + 0.1 Silver**.
- Also crafts **Ledger Cartridges Mk1, Mk2 and Mk3**. It is the only block that makes them.
- Its blueprints are in the **Ratwork GPU Fab** class.

### 3. Build high-tier compute

| Block | Ratwork GPUs needed |
|---|---|
| Standard Server Rack | 16 |
| Sealed Server Rack (Large) | 16 |
| Sealed Server Rack (Small) | 4 |
| Overclock Module | 8 |
| Cluster Switch | 8 |
| Data Center Controller (Large) | 4 |
| Data Center Controller (Small) | 1 |

The Power Efficiency and Thermal Sink modules, cooling blocks, consoles and signs use vanilla components only.

## Block lineup

![Complete block lineup](images/terrafab/card_3_lineup.png)

23 blocks in total.

| Block | Grid | Size | Notes |
|---|---|---|---|
| EUV Lithography Machine | Large | 3x2x2 | Etches EUV Wafers. 12 MW working. |
| GPU Fab | Large | 2x2x2 | Packages GPUs, crafts Ledger Cartridges. 4 MW working. |
| Standard Server Rack | Large | 1x2x1 | Air cooled. 2.5 MW, 120 Compute/h. Only rack that takes upgrade modules. |
| Sealed Server Rack | Large | 1x2x1 | Self-contained liquid cooling, vacuum-rated. 4.0 MW, 120 Compute/h. |
| Sealed Server Rack | Small | 1x2x1 | Same as Large, smaller. 0.8 MW, 24 Compute/h. |
| Data Center Controller | Large | 1x1x1 | Pools Compute and runs payouts. |
| Data Center Controller | Small | 1x1x1 | Same as Large, smaller. |
| Cluster Switch | Large | 1x2x1 | 1.5 MW. Each powered switch adds +6 full-efficiency rack slots. No conveyor ports. |
| In-Row Chiller | Large | 1x2x1 | Liquid cooling for face-adjacent Standard racks. No conveyor ports. |
| Water Pump | Large | 1x1x1 | Melts Ice to fill the cooling loop. |
| Overclock Module | Large | 1x1x1 | Rear upgrade port of a Standard rack. |
| Power Efficiency Module | Large | 1x1x1 | Rear upgrade port of a Standard rack. |
| Thermal Sink Module | Large | 1x1x1 | Rear upgrade port of a Standard rack. |
| Ops Pedestal | Large | 1x1x1 | Floor console with a live overview screen. |
| Aisle Console | Large | 1x1x1 | Low console with two live overview screens. |
| Wall signs (4) | Large | 1x1x1 | Backlit: DATA CENTER, SERVER BAY, COOLING ZONE, HIGH VOLTAGE. Decorative. |
| Overhead signs (4) | Large | 1x1x1 | Backlit: DATA CENTER, SERVER BAY, COOLING ZONE, HIGH VOLTAGE. Decorative. |

On the Ops Pedestal and Aisle Console, switch a screen to **Text and Images** to write your own text.

## Data Center Controller

Racks on a grid stream their Compute to that grid's **Primary Data Center Controller**, which keeps it in a pooled **Compute Bank**. Racks without a working Controller on the grid pause.

- If several Controllers share a grid, the lowest-ID working one is the Primary and the others act as **mirror terminals**. Terminal actions on a mirror go to the Primary.
- **Payout Currency**: choose what the pool is cashed out into.
- **Cash Out Now**: convert banked Compute right away.
- **Auto-Payout** (on by default): cash out automatically. Off: Compute banks until you press Cash Out Now.
- **Auto-Pull Cartridges** (on by default): pull Ledger Cartridges from conveyor-connected cargo on the same grid (not across docked connectors, and not from other Controllers).
- **Auto-Push Payouts** (off by default): push payouts to cargo on the same grid. Off: payouts stay in the Controller vault.

### Grid merges

If grids merge and a Controller becomes a mirror, it folds its own uncashed Compute pool and cartridge capacity into the new Primary, so nothing is lost. If the Primary's cache cap is full, the rest stays on the mirror.

## Ledger Cartridges and payouts

![Ledger Cartridges and payouts](images/terrafab/card_5_pool_payouts.png)

Ledger Cartridges are required for payouts by default. Admins can switch that off.

| Cartridge | Holds | Recipe (GPU Fab) |
|---|---|---|
| Mk1 | 100 Compute | 10 Iron + 8 Silicon + 3 Nickel + 0.5 Silver |
| Mk2 | 500 Compute | 20 Iron + 18 Silicon + 6 Cobalt + 3 Silver + 0.5 Gold |
| Mk3 | 2,500 Compute | 30 Iron + 30 Silicon + 12 Cobalt + 8 Silver + 5 Gold + 2 Platinum |

When a cartridge is loaded, its capacity is added to the Controller's cartridge capacity, and payouts spend it. The Controller uses Mk3 first, then Mk2, then Mk1.

**Payout currencies (defaults):**

- **Space Credits**: 1 Compute each
- **Zone Chips**: 480 Compute each
- **Custom currencies**: admins can add any number of currencies by TypeId/SubtypeId, each with its own Compute-per-unit rate.

## Cooling and heat

![Cooling and upgrades](images/terrafab/card_4_cooling_upgrades.png)

### Air cooling

Standard racks want a pressurized room with working Air Vents: **1 vent per 4 Large racks** by default. A Standard rack touching a working Air Vent also counts as cooled.

Uncooled racks heat up. At **heat 80** a rack is throttled to half output, and at **heat 100** it overheats and stops until it cools below 70. Cooled racks settle toward 20% heat.

### Liquid cooling: Water Pump and In-Row Chiller

- The **Water Pump** melts Ice (5 kg/s per pump) to fill the grid's closed cooling loop: **1,000 L per pump, plus 500 L per In-Row Chiller**. Once the loop is full, coolant recirculates and no more Ice is used.
- **Auto-Pull Ice** (on by default) pulls Ice from cargo on the same grid while the loop is filling.
- A powered, running **In-Row Chiller** that shares a face with a Standard Large rack gives it **+25% Compute/h**, while the loop is full and circulating. Diagonal contact doesn't count.
- The In-Row Chiller spins its fans and the Water Pump swirls coolant bubbles while the loop is running.

### Sealed Server Rack

The Sealed rack has its own liquid chiller and runs fully cooled anywhere, including hard vacuum. It doesn't need a room, Air Vents, or the cooling loop, and it doesn't take upgrade modules or the chiller boost.

## Rack upgrade modules

Modules mount only in the **rear upgrade ports** of a **Standard Large Server Rack**, with the coupler facing the rack's back. Effects stack per module.

| Module | Compute/h | Power | Heat |
|---|---|---|---|
| Overclock | +35% | +45% | +40% |
| Power Efficiency | none | -25% | -20% |
| Thermal Sink | none | none | -35% |

The cooled heat target starts at 20%: **-8%** when chilled by an In-Row Chiller, **-5%** per Thermal Sink, **+15%** per Overclock, kept between 5% and 85%.

Example: a Standard Large rack with 2 Overclock modules and a face-adjacent In-Row Chiller reaches **255 Compute/h** at **4.75 MW**.

## Farm scaling and the Cluster Switch

Diminishing returns are on by default and use a soft curve per owner:

- **1 to 6 Large-equivalent racks:** full 1.00x efficiency (720 Compute/h at 6 base racks).
- **Above 6 racks:** output tapers gently. 8 racks 0.90x, 12 racks 0.78x, 16 racks 0.71x, 24 racks 0.62x.
- **Floor:** efficiency never drops below 0.50x (reached at 44+ racks).
- **Small racks** count as 0.2, so 30 Small racks fit in the base tier of 6.

Each powered **Cluster Switch** on the owner's farm raises the full-efficiency tier by **+6 racks**, so 1 switch keeps 12 racks at 1.00x and 2 switches keep 18 racks at 1.00x.

## Server admins

Tune the mod live with **/ratdc** chat commands, or edit **RatworkDataCenter.cfg** in the world's storage and run `/ratdc reload`. Commands need admin rights (the host in single player always counts). Settings and state sync in multiplayer.

| Command | What it does |
|---|---|
| `/ratdc help` | Lists commands. |
| `/ratdc status` | Shows current settings and currencies. |
| `/ratdc reload` | Reloads RatworkDataCenter.cfg. |
| `/ratdc enabled <on\|off>` | Turns Data Center production on or off. |
| `/ratdc power <largeMW> <smallMW> [largeIdleMW] [smallIdleMW] [minRatio]` | Standard rack power (defaults 2.5 / 0.5 MW). |
| `/ratdc datarate <largeDataPerHr> <smallDataPerHr>` | Standard rack Compute/h (defaults 120 / 24). |
| `/ratdc sealedpower <largeMW> <smallMW>` | Sealed rack power (defaults 4.0 / 0.8 MW). |
| `/ratdc sealeddatarate <largeDataPerHr> <smallDataPerHr>` | Sealed rack Compute/h (defaults 120 / 24). |
| `/ratdc chillerboost <percent>` | In-Row Chiller boost (default 25). |
| `/ratdc chillerrange <meters>` | Chiller range setting (default 2.5 m), shown on the chiller's info panel. The boost applies to face-adjacent racks. |
| `/ratdc loopcapacity <litersPerPump> <litersPerChiller>` | Cooling loop size (defaults 1000 / 500). |
| `/ratdc heat <slotsPerVent> <gain/m> <cool/m> <throttleHeat> <throttleMult> <overheatHeat> <resetHeat>` | Air cooling and heat (defaults 4, 10, 8, 80, 0.5, 100, 70). |
| `/ratdc cartridges <on\|off>` | Require Ledger Cartridges for payouts (default on). |
| `/ratdc cartcap <mk1> <mk2> <mk3>` | Cartridge capacities (defaults 100 / 500 / 2500). |
| `/ratdc cartcost [multiplier]` | Scales all cartridge recipe amounts (default 1). |
| `/ratdc cartrecipe [mk1\|mk2\|mk3] [recipe\|default]` | Override a cartridge recipe, e.g. `/ratdc cartrecipe mk1 Iron:10,Silicon:8,Nickel:3,Silver:0.5`. |
| `/ratdc dim <on\|off> [largeWeight] [smallWeight]` | Farm scaling on/off and rack weights (defaults on, 1.0 / 0.2). |
| `/ratdc cap <playerHourlyDataCap>` | Per-player Compute/h cap, 0 = unlimited (default). |
| `/ratdc cachecap <dataCacheCap>` | Uncashed Compute Bank cap, 0 = unlimited (default). |
| `/ratdc currencies` | Lists currencies. |
| `/ratdc addcurrency <id> <TypeId/SubtypeId> <dataPerUnit> <displayName...>` | Adds a custom payout currency. |
| `/ratdc setcurrency <id> <dataPerUnit> [cartridgeDataPerUnit]` | Changes a currency's rate, and optionally its cartridge cost. |
| `/ratdc togglecurrency <id> <on\|off>` | Enables or disables a currency. |
| `/ratdc delcurrency <id>` | Removes a currency. |
| `/ratdc euvvac <on\|off>` | EUV Lithography Machine requires vacuum, 5% oxygen or less (default on). |
| `/ratdc euvh2 <on\|off>` | EUV Lithography Machine requires Hydrogen while etching (default on). |

Config-only settings in RatworkDataCenter.cfg (no chat command): EUV Hydrogen use in L/s, the farm scaling free tier (6), floor (0.50x), and the Cluster Switch bonus (+6) and power (1.5 MW).

## See also

- [Server admin](Server-Admin.md)
- [Mod compatibility](Mod-Compatibility.md)

[← Back to Home](index.md)
