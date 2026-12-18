#!/usr/bin/env python3
"""Ratwork Logistics Workshop cards, calm redesign. Usage: python3 make_calm.py [outdir]
Renders hero_banner.gif (gentle pulse) + 11 lossless PNG cards at 960 px wide."""
import os, sys, math
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__))
IMG = '/workspace/ratwork-wiki/repo/docs/images'
LAS = os.path.join(HERE, 'lasers')
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, 'out_calm')
os.makedirs(OUT, exist_ok=True)

W = 960
M = 44                      # outer margin
S = 3                       # supersample for shapes
GF = '/usr/share/fonts/truetype/sand-box/google/'

BG_TOP = (0x10, 0x15, 0x1d); BG_BOT = (0x14, 0x1b, 0x24)
BORDER = (0x25, 0x32, 0x44)
PANEL = (0x17, 0x1f, 0x2a); PANEL_LINE = (0x27, 0x35, 0x47)
TITLE = (0xf0, 0xf4, 0xf8); BODY = (0xb8, 0xc5, 0xd6)
CYAN = (0x48, 0xb8, 0xe0); AMBER = (0xe5, 0xa9, 0x4c)
RULE = (0x2c, 0x3b, 0x4e)

def F(kind, size):
    p = {'bold': 'Inter', 'semi': 'Inter', 'med': 'Inter', 'reg': 'Inter'}[kind]
    f = ImageFont.truetype(GF + 'Inter/Inter-VariableFont_opsz,wght.ttf', int(round(size)))
    w = {'bold': 700, 'semi': 600, 'med': 500, 'reg': 400}[kind]
    try: f.set_variation_by_axes([min(32, max(14, size)), w])
    except Exception: f.set_variation_by_axes([w])
    return f

def background(w, h):
    y = np.linspace(0, 1, h)[:, None, None]
    arr = np.array(BG_TOP) * (1 - y) + np.array(BG_BOT) * y
    arr = np.repeat(arr, w, axis=1)
    img = Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8), 'RGB').convert('RGBA')
    d = ImageDraw.Draw(img)
    d.rounded_rectangle([0, 0, w - 1, h - 1], radius=10, outline=BORDER + (255,), width=1)
    return img

def rrect(img, box, radius, fill=None, outline=None, width=1):
    """Supersampled rounded rectangle for smooth corners."""
    x0, y0, x1, y1 = box
    lay = Image.new('RGBA', (img.width * S, img.height * S), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    d.rounded_rectangle([x0 * S, y0 * S, x1 * S - 1, y1 * S - 1], radius=radius * S,
                        fill=fill, outline=outline, width=width * S if outline else 1)
    img.alpha_composite(lay.resize(img.size, Image.LANCZOS))

def wrap(d, s, fnt, maxw):
    out, cur = [], ''
    for wd in s.split():
        t = (cur + ' ' + wd).strip()
        if d.textlength(t, font=fnt) <= maxw: cur = t
        else:
            if cur: out.append(cur)
            cur = wd
    if cur: out.append(cur)
    return out

def tracked(d, xy, s, fnt, fill, track=1.6, anchor='lm'):
    x, y = xy
    total = sum(d.textlength(c, font=fnt) + track for c in s) - track
    if anchor[0] == 'm': x -= total / 2
    for c in s:
        d.text((x, y), c, font=fnt, fill=fill, anchor='l' + anchor[1])
        x += d.textlength(c, font=fnt) + track
    return total

def load(name, crop=None, src=IMG):
    im = Image.open(os.path.join(src, name)).convert('RGB')
    return im.crop(crop) if crop else im

def screen(src, width):
    """Screen at 1x output scale: LANCZOS + gentle sharpen, subtle 1px frame."""
    w = int(round(width)); h = int(round(w * src.height / src.width))
    s = src if (w, h) == src.size else src.resize((w, h), Image.LANCZOS)
    s = s.filter(ImageFilter.UnsharpMask(radius=0.8, percent=70, threshold=2)).convert('RGBA')
    pad = 1
    fr = Image.new('RGBA', (w + 2 * pad, h + 2 * pad), (0, 0, 0, 0))
    rrect(fr, (0, 0, fr.width, fr.height), 4, fill=(0x2a, 0x3a, 0x4e, 255))
    mask = Image.new('L', (w * S, h * S), 0)
    ImageDraw.Draw(mask).rounded_rectangle([0, 0, w * S - 1, h * S - 1], radius=3 * S, fill=255)
    fr.paste(s, (pad, pad), mask.resize((w, h), Image.LANCZOS))
    return fr

def save_png(img, name):
    p = os.path.join(OUT, name)
    img.convert('RGB').save(p, optimize=True)
    print(name, img.size, os.path.getsize(p))

# ---------- feature card: left text, right screen ----------
def feature(name, tag, title_lines, bullets, previews, accent=CYAN, min_h=330):
    """previews: list of (image, width) stacked vertically, or a 2x2 grid spec."""
    tx = M; text_w = 356
    rx = 436                      # preview column start
    rw = W - M - rx               # preview column width (480)
    # build previews
    pans = []
    if isinstance(previews, tuple) and previews[0] == 'grid':
        _, tiles, tw = previews
        ps = [screen(t, tw) for t in tiles]
        gap = 14
        gw = 2 * ps[0].width + gap; gh = 2 * ps[0].height + gap
        grid = Image.new('RGBA', (gw, gh), (0, 0, 0, 0))
        for k, p in enumerate(ps):
            grid.alpha_composite(p, ((k % 2) * (ps[0].width + gap), (k // 2) * (ps[0].height + gap)))
        pans = [grid]
    else:
        pans = [screen(im, w) for im, w in previews]
    ph = sum(p.height for p in pans) + 16 * (len(pans) - 1)

    # measure text block
    ft = F('bold', 31); fb = F('reg', 18)
    tmp = ImageDraw.Draw(Image.new('RGB', (10, 10)))
    tl_h = 40 * len(title_lines)
    bl = [wrap(tmp, b, fb, text_w - 22) for b in bullets]
    bl_h = sum(len(l) * 26 + 10 for l in bl) - 10
    text_h = 16 + 22 + tl_h + 18 + bl_h
    h = int(max(min_h, ph + 2 * 40, text_h + 2 * 40))
    img = background(W, h)
    d = ImageDraw.Draw(img)

    y = (h - text_h) / 2
    tracked(d, (tx, y + 8), tag.upper(), F('semi', 13), accent, track=1.8)
    y += 16 + 22
    for j, tl in enumerate(title_lines):
        d.text((tx, y + 20), tl, font=ft, fill=TITLE, anchor='lm'); y += 40
    y += 2
    d.line([(tx, y), (tx + 56, y)], fill=accent, width=2)
    y += 16
    for lines in bl:
        cy = y + 13
        d.ellipse([tx + 2, cy - 3, tx + 8, cy + 3], fill=accent)
        for ln in lines:
            d.text((tx + 22, y + 13), ln, font=fb, fill=BODY, anchor='lm'); y += 26
        y += 10
    # previews
    py = (h - ph) / 2
    for p in pans:
        px = rx + (rw - p.width) / 2
        img.alpha_composite(p, (int(round(px)), int(round(py))))
        py += p.height + 16
    save_png(img, name)
    return h

# ---------- section header used by info cards ----------
def section_head(img, tag, title, center=False, accent=CYAN):
    d = ImageDraw.Draw(img)
    if center:
        tracked(d, (W / 2, 46), tag.upper(), F('semi', 13), accent, track=1.8, anchor='mm')
        d.text((W / 2, 82), title, font=F('bold', 32), fill=TITLE, anchor='mm')
    else:
        tracked(d, (M, 46), tag.upper(), F('semi', 13), accent, track=1.8)
        d.text((M, 82), title, font=F('bold', 32), fill=TITLE, anchor='lm')

# ---------- feature list ----------
def feature_list():
    items = [
        ('Touchscreen Hub & Wristpad', 'Control your ship or base from any vanilla or modded LCD, cockpit screen or handheld wristpad.'),
        ('Smart Cargo Sorting & Pins', 'Auto-sort containers by category, with KEEP HERE pins, filter tabs and cockpit or cryo Deposit All.'),
        ('Autocraft & Refinery Priority', 'Keep target component quotas filled automatically and prioritize which ores get refined first.'),
        ('Terrain-Aware Autopilot & Automining', 'Ground-hugging nav, automated docking and loadouts, and planetary drill or laser automining. Asteroid mining is a work in progress.'),
        ('3x1 Airlocks & Base Automation', 'Walk-in pressurizing airlocks, smart power and night lighting presets, and food and farm reserves.'),
        ('Defense, Threat Board & Alerts', 'Live threat scoring, missile defense, subsystem targeting, EMP and jump-signature GPS alerts, and a jukebox.'),
        ('Automated Store Trading', 'Auto-buy and auto-sell through connected Store blocks with configurable rules.'),
        ('Conveyor Cable', 'A conveyor link that reaches up to 50 m per block, with a Cable Head at the far end.'),
        ('Companion Laser Suite', 'Optional Mining, Auto-Welding, Salvage and Combat Laser turrets built to pair with Ratwork.'),
    ]
    cols, rows, gap = 3, 3, 14
    cw = (W - 2 * M - gap * (cols - 1)) / cols
    ftt = F('semi', 18); fbd = F('reg', 15.5)
    tmp = ImageDraw.Draw(Image.new('RGB', (10, 10)))
    pad = 18
    tw = [wrap(tmp, t, ftt, cw - 2 * pad - 40) for t, _ in items]
    bw = [wrap(tmp, b_, fbd, cw - 2 * pad) for _, b_ in items]
    rh = []
    for r in range(rows):
        ks = range(r * cols, r * cols + cols)
        rh.append(max(20 + max(len(tw[k]) for k in ks) * 24 + 10 + max(len(bw[k]) for k in ks) * 22 + 18 for _ in [0]))
    top = 128
    h = int(top + sum(rh) + gap * (rows - 1) + 40)
    img = background(W, h)
    section_head(img, 'Full feature list', 'What You Get')
    y = top
    for r in range(rows):
        for c in range(cols):
            k = r * cols + c
            x = M + c * (cw + gap)
            rrect(img, (x, y, x + cw, y + rh[r]), 8, fill=PANEL + (255,), outline=PANEL_LINE + (255,))
            d = ImageDraw.Draw(img)
            rrect(img, (x + pad, y + 18, x + pad + 30, y + 48), 6, fill=(0x1d, 0x2a, 0x38, 255), outline=(0x33, 0x4a, 0x60, 255))
            d = ImageDraw.Draw(img)
            d.text((x + pad + 15, y + 33), f'{k + 1:02d}', font=F('semi', 14), fill=CYAN, anchor='mm')
            ty = y + 33 - (len(tw[k]) - 1) * 12
            for ln in tw[k]:
                d.text((x + pad + 40, ty), ln, font=ftt, fill=TITLE, anchor='lm'); ty += 24
            yy = y + 20 + len(tw[k]) * 24 + 10
            for ln in bw[k]:
                d.text((x + pad, yy + 11), ln, font=fbd, fill=BODY, anchor='lm'); yy += 22
        y += rh[r] + gap
    save_png(img, 'card_feature_list.png')

# ---------- getting started ----------
def getting_started():
    steps = [
        ('01', 'Subscribe & enable', ['Subscribe to Ratwork Logistics', 'and enable it in your world.']),
        ('02', 'Build a Core', ['Build a Ratwork Ship Core on a', 'ship, or a Station Core on a base.']),
        ('03', 'Tap any LCD', ['Look at any LCD, tap a tab, and', 'let Ratwork run your ship or base.']),
    ]
    h = 318
    img = background(W, h)
    section_head(img, 'Setup in three steps', 'Getting Started')
    d = ImageDraw.Draw(img)
    d.text((W - M, 82), 'No Programmable Blocks needed', font=F('med', 16), fill=BODY, anchor='rm')
    cw = (W - 2 * M - 2 * 18) / 3
    for k, (num, title, lines) in enumerate(steps):
        x = M + k * (cw + 18)
        rrect(img, (x, 128, x + cw, 278), 8, fill=PANEL + (255,), outline=PANEL_LINE + (255,))
        d = ImageDraw.Draw(img)
        d.text((x + 24, 162), num, font=F('bold', 30), fill=CYAN, anchor='lm')
        d.text((x + 74, 163), title, font=F('semi', 20), fill=TITLE, anchor='lm')
        d.line([(x + 24, 192), (x + cw - 24, 192)], fill=RULE, width=1)
        yy = 214
        for ln in lines:
            d.text((x + 24, yy), ln, font=F('reg', 16.5), fill=BODY, anchor='lm'); yy += 25
    save_png(img, 'card_getting_started.png')

# ---------- compatibility ----------
def compatibility():
    items = [
        ('Any screen', 'Touch works on vanilla and modded LCDs, cockpits and consoles. Touch is built in.'),
        ('Servers & multiplayer', 'Runs on dedicated servers and works in multiplayer.'),
        ('Mod support', 'Modded items are detected automatically. Optional WeaponCore support.'),
        ('No scripts', 'No Programmable Blocks needed. Works on servers with scripts disabled.'),
    ]
    h = 346
    img = background(W, h)
    section_head(img, 'Works with your world', 'Compatibility & Multiplayer')
    cw = (W - 2 * M - 20) / 2
    fbd = F('reg', 17)
    tmp = ImageDraw.Draw(Image.new('RGB', (10, 10)))
    for k, (title, body) in enumerate(items):
        x = M + (k % 2) * (cw + 20); y = 128 + (k // 2) * (96 + 14)
        rrect(img, (x, y, x + cw, y + 96), 8, fill=PANEL + (255,), outline=PANEL_LINE + (255,))
        d = ImageDraw.Draw(img)
        d.rounded_rectangle([x + 22, y + 25, x + 26, y + 43], radius=2, fill=CYAN)
        d.text((x + 40, y + 34), title, font=F('semi', 20), fill=TITLE, anchor='lm')
        yy = y + 62
        for ln in wrap(d, body, fbd, cw - 64):
            d.text((x + 40, yy), ln, font=fbd, fill=BODY, anchor='lm'); yy += 23
    save_png(img, 'card_compatibility.png')

# ---------- with respect ----------
def with_respect():
    h = 262
    img = background(W, h)
    section_head(img, 'Credits', 'With Respect', center=True)
    rrect(img, (M + 40, 124, W - M - 40, 224), 8, fill=PANEL + (255,), outline=PANEL_LINE + (255,))
    d = ImageDraw.Draw(img)
    lines = ["Inspired by Isy's classic LCD mods.",
             'Thanks to Adriano for Touch Screen API inspiration,',
             'and to Chip for the Wristpad animation.']
    yy = 148
    for ln in lines:
        d.text((W / 2, yy), ln, font=F('reg', 19), fill=BODY, anchor='mm'); yy += 28
    save_png(img, 'card_with_respect.png')

# ---------- links ----------
def links():
    btns = [('Ratwork Wiki', 'Full guides and reference'),
            ('Laser Suite', 'Mining, Welding, Salvage, Combat'),
            ('Feedback & Bugs', 'Join the Discord')]
    h = 276
    img = background(W, h)
    section_head(img, 'Links', 'Full Wiki, Guides & Laser Suite', center=True)
    cw = (W - 2 * M - 2 * 18) / 3
    for k, (title, sub) in enumerate(btns):
        x = M + k * (cw + 18)
        rrect(img, (x, 124, x + cw, 208), 8, fill=PANEL + (255,), outline=(0x33, 0x4a, 0x60, 255))
        d = ImageDraw.Draw(img)
        d.text((x + cw / 2, 154), title, font=F('semi', 23), fill=CYAN, anchor='mm')
        d.text((x + cw / 2, 184), sub, font=F('reg', 16), fill=BODY, anchor='mm')
    d = ImageDraw.Draw(img)
    d.text((W / 2, 236), 'Report bugs, share ideas, and a rating goes a long way.', font=F('reg', 16), fill=BODY, anchor='mm')
    save_png(img, 'card_links_wiki.png')


# ---------- conveyor cable (animated card) ----------
def conveyor_cable():
    h = 416
    src = Image.open(os.path.join(HERE, 'arty_conveyor_cable.gif'))
    frames_src, durs = [], []
    try:
        while True:
            frames_src.append(src.convert('RGB').crop((128, 0, 352, 320)).copy()); durs.append(src.info.get('duration', 70)); src.seek(src.tell() + 1)
    except EOFError:
        pass
    tag, titles = 'FEATURE 06  /  TRANSFER', ['Conveyor Cable']
    bullets = ['Conveyor link up to 50 m per block',
               'Cable Head at the far end pays out the cable',
               'Moves items through the cable like a conveyor',
               'Listed in the Ratwork Logistics G-menu tab']
    tx, text_w = M, 356
    ft, fb = F('bold', 31), F('reg', 18)
    tmp = ImageDraw.Draw(Image.new('RGB', (10, 10)))
    bl = [wrap(tmp, b_, fb, text_w - 22) for b_ in bullets]
    text_h = 16 + 22 + 40 * len(titles) + 18 + sum(len(l) * 26 + 10 for l in bl) - 10
    base = background(W, h)
    d = ImageDraw.Draw(base)
    y = (h - text_h) / 2
    tracked(d, (tx, y + 8), tag.upper(), F('semi', 13), CYAN, track=1.8)
    y += 38
    for tl in titles:
        d.text((tx, y + 20), tl, font=ft, fill=TITLE, anchor='lm'); y += 40
    y += 2
    d.line([(tx, y), (tx + 56, y)], fill=CYAN, width=2)
    y += 16
    for lines in bl:
        cy = y + 13
        d.ellipse([tx + 2, cy - 3, tx + 8, cy + 3], fill=CYAN)
        for ln in lines:
            d.text((tx + 22, y + 13), ln, font=fb, fill=BODY, anchor='lm'); y += 26
        y += 10
    # render frame: subtle rounded border, animation at native 480x320
    aw, ah = frames_src[0].size
    rx, rw = 436, W - M - 436
    fx = int(round(rx + (rw - aw) / 2)) - 5; fy = int((h - ah) / 2) - 5
    rrect(base, (fx, fy, fx + aw + 10, fy + ah + 10), 8, fill=(0x12, 0x18, 0x21, 255), outline=BORDER + (255,))
    out = []
    for fr in frames_src:
        img = base.copy()
        mask = Image.new('L', (aw * S, ah * S), 0)
        ImageDraw.Draw(mask).rounded_rectangle([0, 0, aw * S - 1, ah * S - 1], radius=5 * S, fill=255)
        img.paste(fr, (fx + 5, fy + 5), mask.resize((aw, ah), Image.LANCZOS))
        out.append(img.convert('RGB'))
    # shared palette from several frames, no dither
    pick = [out[i] for i in range(0, len(out), 4)]
    sheet = Image.new('RGB', (W, h * len(pick)))
    for k, f in enumerate(pick): sheet.paste(f, (0, k * h))
    pal = sheet.quantize(colors=256, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE)
    q = [f.quantize(palette=pal, dither=Image.Dither.NONE) for f in out]
    p = os.path.join(OUT, 'feat_conveyor_cable.gif')
    q[0].save(p, save_all=True, append_images=q[1:], duration=durs, loop=0, optimize=False, disposal=1)
    print('feat_conveyor_cable.gif', out[0].size, len(out), os.path.getsize(p))

# ---------- hero ----------
def hero():
    h = 280
    base = background(W, h)
    # top accent bar
    scr = screen(load('wristpad-link.png', (0, 0, 640, 322)), 470)
    sx = W - M - scr.width; sy = int((h - scr.height) / 2)
    base.alpha_composite(scr, (sx, sy))
    d = ImageDraw.Draw(base)
    tracked(d, (M, 62), 'INDUSTRIAL CONTROL SYSTEMS', F('semi', 13), CYAN, track=1.8)
    d.text((M, 112), 'Ratwork', font=F('bold', 50), fill=TITLE, anchor='lm')
    d.text((M, 168), 'Logistics', font=F('bold', 50), fill=AMBER, anchor='lm')
    d.line([(M, 204), (M + 56, 204)], fill=CYAN, width=2)
    d.text((M, 232), 'Touchscreen control, smart sorting,', font=F('reg', 18), fill=BODY, anchor='lm')
    d.text((M, 256 - 0), 'autopilot and automining', font=F('reg', 18), fill=BODY, anchor='lm')
    frames = []
    N = 30
    for i in range(N):
        t = i / N
        p = 0.5 + 0.5 * math.sin(2 * math.pi * t)      # 0..1 slow breath
        img = base.copy()
        lay = Image.new('RGBA', img.size, (0, 0, 0, 0)); ld = ImageDraw.Draw(lay)
        a = int(120 + 110 * p)
        ld.rounded_rectangle([M, 16, M + 120, 19], radius=1, fill=CYAN + (a,))
        glow = lay.filter(ImageFilter.GaussianBlur(3 + 2 * p))
        img = Image.alpha_composite(img, glow)
        img = Image.alpha_composite(img, lay)
        frames.append(img.convert('RGB'))
    sheet = Image.new('RGB', (W, h * 3))
    for k in (0, N // 4, N // 2): sheet.paste(frames[[0, N // 4, N // 2].index(k)], (0, h * [0, N // 4, N // 2].index(k)))
    pal = sheet.quantize(colors=256, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE)
    q = [f.quantize(palette=pal, dither=Image.Dither.NONE) for f in frames]
    pth = os.path.join(OUT, 'hero_banner.gif')
    q[0].save(pth, save_all=True, append_images=q[1:], duration=100, loop=0, optimize=True)
    print('hero_banner.gif', frames[0].size, len(frames), os.path.getsize(pth))

def main():
    hero()
    feature_list(); getting_started()
    feature('feat_hub_wristpad.png', 'Feature 01  /  Interface', ['Touchscreen Hub,', 'Wristpad & Any LCD'],
            ['Works on any vanilla or modded LCD, cockpit or console screen',
             'Seated holo HUD and handheld wristpad',
             'Look, tap, done: touch is built in'],
            [(load('hub-home-wide.png', (0, 0, 1024, 512)), 480)])
    feature('feat_sorting_autocraft.png', 'Feature 02  /  Cargo', ['Smart Cargo Sorting,', 'Pins & Autocraft'],
            ['Automatic category sorting',
             'Deposit All sweeps cockpit and cryo inventories',
             'KEEP HERE pins and FILTER tabs',
             'Refinery priority and demand-driven autocraft'],
            [(load('hub-cargo-inv-targets.png', (0, 0, 1024, 250)), 480)])
    feature('feat_autopilot_automine.png', 'Feature 03  /  Flight', ['Terrain-Aware', 'Autopilot &', 'Automining'],
            ['Ground nav that climbs over mountains',
             'Automated docking and cargo loadouts',
             'Planetary drill and laser automining',
             'Asteroid mining is still a work in progress'],
            [(load('hub-ops-automining-miners.png', (0, 0, 1024, 440)), 480)])
    feature('feat_airlocks_base.png', 'Feature 04  /  Base Systems', ['Airlocks, Power,', 'Lighting &', 'Store Trading'],
            ['3x1 walk-in airlocks',
             'Smart power and night-mode lighting presets',
             'Food and farm reserves',
             'Automated store trading'],
            [(load('hub-cargo-dock-station.png', (0, 0, 1024, 346)), 480)])
    feature('feat_defense_alerts.png', 'Feature 05  /  Defense', ['Threat Board,', 'Weapons Deck', '& Alerts'],
            ['Live threat board',
             'Missile defense and subsystem targeting',
             'EMP and jump-signature GPS alerts',
             'Custom alarms and jukebox'],
            [(load('hub-addl-shields.png', (0, 0, 1024, 255)), 480)])
    tiles = [Image.open(os.path.join(LAS, f + '.img')).convert('RGB') for f in
             ['3843173404', '3844958053', '3845593301', '3846195064']]
    feature('feat_laser_suite.png', 'Feature 07  /  Companion Mods', ['Ratwork Companion', 'Laser Suite'],
            ['Mining, Auto-Welding, Salvage and Combat Lasers',
             'Compact 3x3x3 small-grid and large-grid turrets',
             'Works together with Ratwork Logistics'],
            ('grid', tiles, 222))
    conveyor_cable()
    compatibility(); with_respect(); links()

if __name__ == '__main__':
    main()
