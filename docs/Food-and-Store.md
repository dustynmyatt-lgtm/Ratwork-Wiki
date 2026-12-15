---
title: Food and store trading
layout: default
parent: Production
nav_order: 3
---

# Food and store trading

**Short version:** PROD > FOOD handles food stock and auto-cooking. PROD > STORE sells your surplus and buys ore, with limits.

## Food

Shows up when you have a Food Processor. You get queues, stock, days left, food targets and **Auto food**. Irrigation gets ice on large grids. **Refill bottles** lives under PWR > LIFE SUPPORT > EXTRAS.

### Reserve

Every row on the **FOOD** tab, on the Hub and on the wristpad, has a **RESERVE** setting next to Target, with **−10** and **+10** buttons. The header reads **HAVE · TARGET · RESERVE**. Reserve starts at 0, so nothing changes until you set one.

- **Auto food** won't use an ingredient below its reserve. You can keep a stock of veggies, fruit or mushrooms for yourself, and meals are only made from the extra.
- A row held back by a reserve shows a **RESERVE LOW** tag, so you can see why nothing is being made.
- Raw crops have their own rows now, so you can set a target and a reserve on them too.

### Seeds

- Seeds are queued first, in small batches of 5. Meals are still queued in batches of 100.
- Seeds are counted across your whole base, including planters, sorters and other inventories. Before, seeds sitting in planters, farm plots and sorters weren't counted, so auto food kept queueing huge seed batches that blocked everything else.
- Limits: farm plot storage that isn't a normal block inventory isn't counted, and seeds are recognised by "Seed" in the item name.

## Store trading

Put a `[Ratwork]` section in your Store block's Custom Data:

```
[Ratwork]
sell <item> <price> <floor> <dailycap>
buy <ore> <price> <keep>
```

Off by default. The STORE page under PROD shows what it's doing.

## See also

- [Autocraft](Autocraft.md)
- [Power](Power.md)

[← Back to Home](index.md)
