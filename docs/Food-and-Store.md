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
