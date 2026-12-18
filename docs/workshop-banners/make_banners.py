#!/usr/bin/env python3
"""Ratwork Logistics Workshop banners. Usage: python3 make_banners.py [outdir]
Renders 8 looping GIFs at 680 px wide (Steam renders 680 cleanly; matches the reference banners)."""
import math, os, sys, subprocess
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageChops

HERE = os.path.dirname(os.path.abspath(__file__))
IMG = '/workspace/ratwork-wiki/repo/docs/images'
LAS = os.path.join(HERE, 'lasers')
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, 'out')
os.makedirs(OUT, exist_ok=True)
S = 2                      # supersample
W = 680
FPS = 15
N = 30                     # frames per loop (2 s)

F = '/usr/share/fonts/truetype/sand-box/google/'
def font(kind, size):
    size = int(size * S)
    if kind == 'title':
        f = ImageFont.truetype(F + 'Orbitron/Orbitron-VariableFont_wght.ttf', size)
        try: f.set_variation_by_axes([800])
        except Exception: pass
        return f
    if kind == 'head':  return ImageFont.truetype(F + 'Chakra Petch/ChakraPetch-Bold.ttf', size)
    if kind == 'semi':  return ImageFont.truetype(F + 'Chakra Petch/ChakraPetch-SemiBold.ttf', size)
    if kind == 'mono':  return ImageFont.truetype(F + 'Space Mono/SpaceMono-Regular.ttf', size)
    if kind == 'monob': return ImageFont.truetype(F + 'Space Mono/SpaceMono-Bold.ttf', size)
    return ImageFont.truetype(F + 'Chakra Petch/ChakraPetch-Medium.ttf', size)

AMBER = (255, 176, 46); AMBER_HI = (255, 214, 130)
CYAN = (64, 214, 255); CYAN_HI = (170, 240, 255)
WHITE = (232, 240, 248); MUTED = (150, 170, 190)
GREEN = (70, 230, 140); RED = (255, 80, 70)

def sc(v): return int(round(v * S))

# ---------- background ----------
def background(w, h):
    w2, h2 = sc(w), sc(h)
    y = np.linspace(0, 1, h2)[:, None]; x = np.linspace(0, 1, w2)[None, :]
    base = np.zeros((h2, w2, 3), float)
    top = np.array([16, 22, 31]); bot = np.array([7, 10, 15])
    base[:] = top * (1 - y[..., None]) + bot * y[..., None]
    # steel brushed streaks
    rng = np.random.default_rng(7)
    streak = rng.normal(0, 1, (h2, 1)) * 2.2 + rng.normal(0, 1, (1, w2)) * 1.2
    base += streak[..., None]
    # faint amber glow left, cyan glow right
    d1 = np.exp(-(((x - 0.12) / 0.35) ** 2 + ((y - 0.2) / 0.8) ** 2))
    d2 = np.exp(-(((x - 0.9) / 0.35) ** 2 + ((y - 0.85) / 0.8) ** 2))
    base += d1[..., None] * np.array([34, 20, 4]) + d2[..., None] * np.array([2, 18, 26])
    # hex/grid lines
    img = Image.fromarray(np.clip(base, 0, 255).astype(np.uint8), 'RGB')
    g = ImageDraw.Draw(img, 'RGBA')
    step = sc(24)
    for xx in range(0, w2, step): g.line([(xx, 0), (xx, h2)], fill=(90, 130, 160, 14))
    for yy in range(0, h2, step): g.line([(0, yy), (w2, yy)], fill=(90, 130, 160, 14))
    return img

def chamfer_poly(x0, y0, x1, y1, c):
    return [(x0 + c, y0), (x1 - c, y0), (x1, y0 + c), (x1, y1 - c), (x1 - c, y1), (x0 + c, y1), (x0, y1 - c), (x0, y0 + c)]

def frame(img, w, h, pulse):
    """Outer HUD frame with chamfered corners, amber top rail, cyan bottom rail, corner brackets."""
    d = ImageDraw.Draw(img, 'RGBA')
    m = sc(5); c = sc(16)
    poly = chamfer_poly(m, m, sc(w) - m, sc(h) - m, c)
    d.polygon(poly, outline=(70, 95, 115, 255), width=sc(1.2))
    # glow layer
    glow = Image.new('RGBA', img.size, (0, 0, 0, 0)); gd = ImageDraw.Draw(glow)
    L = sc(70)
    a = int(150 + 80 * pulse)
    gd.line([(m + c, m), (m + c + L, m)], fill=AMBER + (a,), width=sc(2.2))
    gd.line([(m, m + c), (m, m + c + L * 0.6)], fill=AMBER + (a,), width=sc(2.2))
    gd.line([(sc(w) - m - c - L, sc(h) - m), (sc(w) - m - c, sc(h) - m)], fill=CYAN + (a,), width=sc(2.2))
    gd.line([(sc(w) - m, sc(h) - m - c - L * 0.6), (sc(w) - m, sc(h) - m - c)], fill=CYAN + (a,), width=sc(2.2))
    # corner brackets opposite
    gd.line([(sc(w) - m - c - L * 0.5, m), (sc(w) - m - c, m)], fill=CYAN + (int(a * 0.7),), width=sc(1.6))
    gd.line([(m + c, sc(h) - m), (m + c + L * 0.5, sc(h) - m)], fill=AMBER + (int(a * 0.7),), width=sc(1.6))
    bl = glow.filter(ImageFilter.GaussianBlur(sc(3)))
    img.paste(Image.alpha_composite(img.convert('RGBA'), bl).convert('RGB'))
    img.paste(Image.alpha_composite(img.convert('RGBA'), glow).convert('RGB'))
    # hazard ticks top-right
    d = ImageDraw.Draw(img, 'RGBA')
    for i in range(5):
        xx = sc(w) - sc(30) - i * sc(9)
        d.polygon([(xx, m + sc(5)), (xx + sc(4), m + sc(5)), (xx - sc(1), m + sc(11)), (xx - sc(5), m + sc(11))], fill=AMBER + (120,))

def scanline(img, t):
    """Moving soft scan band + static fine scanlines."""
    w2, h2 = img.size
    arr = np.asarray(img).astype(np.int16)
    rows = np.arange(h2)
    fine = (rows % sc(3) == 0)[:, None, None]
    arr = arr - fine * 7
    yc = (t % 1.0) * (h2 + sc(80)) - sc(40)
    band = np.exp(-((rows - yc) / sc(14.0)) ** 2)[:, None, None]
    arr = arr + band * np.array([18, 34, 40])
    return Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8), 'RGB')

def text_glow(img, xy, s, fnt, fill, glow_col, anchor='la', glow=3.0, spacing=0):
    if spacing:
        # manual letter spacing
        d = ImageDraw.Draw(img)
        x, y = xy
        widths = [d.textlength(ch, font=fnt) + spacing * S for ch in s]
        total = sum(widths)
        if anchor[0] == 'm': x -= total / 2
        layer = Image.new('RGBA', img.size, (0, 0, 0, 0)); ld = ImageDraw.Draw(layer)
        xx = x
        for ch, wd in zip(s, widths):
            ld.text((xx, y), ch, font=fnt, fill=glow_col + (255,), anchor='l' + anchor[1])
            xx += wd
        bl = layer.filter(ImageFilter.GaussianBlur(sc(glow)))
        img.paste(Image.alpha_composite(img.convert('RGBA'), bl).convert('RGB'))
        d = ImageDraw.Draw(img); xx = x
        for ch, wd in zip(s, widths):
            d.text((xx, y), ch, font=fnt, fill=fill, anchor='l' + anchor[1]); xx += wd
        return total / S
    layer = Image.new('RGBA', img.size, (0, 0, 0, 0)); ld = ImageDraw.Draw(layer)
    ld.text(xy, s, font=fnt, fill=glow_col + (230,), anchor=anchor)
    bl = layer.filter(ImageFilter.GaussianBlur(sc(glow)))
    img.paste(Image.alpha_composite(img.convert('RGBA'), bl).convert('RGB'))
    ImageDraw.Draw(img).text(xy, s, font=fnt, fill=fill, anchor=anchor)

def led(img, x, y, col, level, r=3.2):
    layer = Image.new('RGBA', img.size, (0, 0, 0, 0)); ld = ImageDraw.Draw(layer)
    X, Y, R = sc(x), sc(y), sc(r)
    ld.ellipse([X - R * 2, Y - R * 2, X + R * 2, Y + R * 2], fill=col + (int(120 * level),))
    bl = layer.filter(ImageFilter.GaussianBlur(sc(3)))
    img.paste(Image.alpha_composite(img.convert('RGBA'), bl).convert('RGB'))
    d = ImageDraw.Draw(img)
    c = tuple(int(v * (0.45 + 0.55 * level)) for v in col)
    d.ellipse([X - R, Y - R, X + R, Y + R], fill=c, outline=(10, 12, 16))

def status_strip(img, x, y, t, labels, size=9):
    d = ImageDraw.Draw(img)
    fnt = font('monob', size)
    xx = x
    for i, (lab, col) in enumerate(labels):
        lvl = 0.5 + 0.5 * math.sin(2 * math.pi * (t * 1.0 + i * 0.27))
        led(img, xx + 3, y, col, lvl, 2.8)
        d = ImageDraw.Draw(img)
        d.text((sc(xx + 9), sc(y)), lab, font=fnt, fill=MUTED, anchor='lm')
        xx += 9 + d.textlength(lab, font=fnt) / S + 12
    return xx

# ---------- screens ----------
def load_screen(name, crop=None, src=IMG):
    im = Image.open(os.path.join(src, name)).convert('RGB')
    if crop: im = im.crop(crop)
    return im

def persp_coeffs(dst, src):
    A = []; B = []
    for (xd, yd), (xs, ys) in zip(dst, src):
        A.append([xd, yd, 1, 0, 0, 0, -xs * xd, -xs * yd]); B.append(xs)
        A.append([0, 0, 0, xd, yd, 1, -ys * xd, -ys * yd]); B.append(ys)
    return np.linalg.solve(np.array(A, float), np.array(B, float))

def screen_panel(screen, width, accent, tilt=0.06, bezel=7, label=None):
    """Screen inside a dark beveled bezel, mildly angled in perspective. Returns RGBA (supersampled)."""
    wpx = sc(width); hpx = int(round(wpx * screen.height / screen.width))
    b = sc(bezel)
    scr = screen.resize((wpx, hpx), Image.LANCZOS)
    # slight contrast lift so dark UI reads
    scr = scr.point(lambda v: min(255, int(v * 1.08)))
    pw, ph = wpx + 2 * b, hpx + 2 * b
    panel = Image.new('RGBA', (pw, ph), (0, 0, 0, 0)); d = ImageDraw.Draw(panel)
    c = sc(8)
    d.polygon(chamfer_poly(0, 0, pw - 1, ph - 1, c), fill=(28, 34, 44, 255), outline=(95, 115, 135, 255))
    d.polygon(chamfer_poly(sc(2), sc(2), pw - 1 - sc(2), ph - 1 - sc(2), c - sc(1)), outline=(50, 60, 74, 255))
    panel.paste(scr, (b, b))
    d.rectangle([b - 1, b - 1, b + wpx, b + hpx], outline=accent + (200,), width=max(1, sc(0.8)))
    # screws
    for (sx, sy) in [(c + sc(2), sc(3.5)), (pw - c - sc(2), sc(3.5)), (c + sc(2), ph - sc(3.5)), (pw - c - sc(2), ph - sc(3.5))]:
        d.ellipse([sx - sc(1.6), sy - sc(1.6), sx + sc(1.6), sy + sc(1.6)], fill=(120, 135, 150, 255))
    if tilt:
        k = tilt * ph
        dst = [(0, 0), (pw, k * 0.55), (pw, ph - k * 0.55), (0, ph)]
        src = [(0, 0), (pw, 0), (pw, ph), (0, ph)]
        co = persp_coeffs(dst, src)
        panel = panel.transform((pw, ph), Image.PERSPECTIVE, co, Image.BICUBIC)
    # glow halo
    halo = Image.new('RGBA', (pw + sc(30), ph + sc(30)), (0, 0, 0, 0))
    hd = ImageDraw.Draw(halo)
    hd.polygon([(x + sc(15), y + sc(15)) for x, y in chamfer_poly(0, 0, pw - 1, ph - 1, c)], outline=accent + (170,), width=sc(3))
    halo = halo.filter(ImageFilter.GaussianBlur(sc(7)))
    out = halo.copy(); out.alpha_composite(panel, (sc(15), sc(15)))
    return out

def paste_panel(img, panel, x, y):
    img.paste(panel, (sc(x) - sc(15), sc(y) - sc(15)), panel)

# ---------- feature banner ----------
def wrap(d, s, fnt, maxw):
    words = s.split(); lines = []; cur = ''
    for w in words:
        t = (cur + ' ' + w).strip()
        if d.textlength(t, font=fnt) / S <= maxw: cur = t
        else: lines.append(cur); cur = w
    if cur: lines.append(cur)
    return lines

def feature(name, kicker, title_lines, bullets, panels, accent=AMBER, h=290, text_w=322):
    frames = []
    base = background(W, h)
    for i in range(N):
        t = i / N
        img = base.copy()
        pulse = 0.5 + 0.5 * math.sin(2 * math.pi * t)
        d = ImageDraw.Draw(img)
        # kicker
        d.text((sc(30), sc(24)), kicker, font=font('monob', 10), fill=CYAN, anchor='lm')
        y = 44
        for j, tl in enumerate(title_lines):
            text_glow(img, (sc(30), sc(y)), tl, font('head', 27), WHITE if j == 0 else AMBER_HI, AMBER if j else CYAN, anchor='lm', glow=4)
            y += 32
        d = ImageDraw.Draw(img)
        d.line([(sc(30), sc(y - 8)), (sc(30 + 150), sc(y - 8))], fill=accent, width=sc(1.5))
        d.line([(sc(30 + 150), sc(y - 8)), (sc(30 + 190), sc(y - 8))], fill=(70, 95, 115), width=sc(1))
        by = y + 8
        fb = font('semi', 15.5)
        for b in bullets:
            lines = wrap(d, b, fb, text_w - 18)
            # bullet marker: small amber diamond
            cy = by + 9
            d.polygon([(sc(33), sc(cy - 4)), (sc(37), sc(cy)), (sc(33), sc(cy + 4)), (sc(29), sc(cy))], fill=accent)
            for ln in lines:
                d.text((sc(44), sc(by)), ln, font=fb, fill=(214, 224, 234), anchor='lt')
                by += 19
            by += 6
        # panels
        for p in panels:
            paste_panel(img, p['img'], p['x'], p['y'])
            if p.get('label'):
                d = ImageDraw.Draw(img)
                lx, ly = p['label_xy']
                d.text((sc(lx), sc(ly)), p['label'], font=font('monob', 9), fill=p.get('label_col', CYAN), anchor=p.get('label_anchor', 'lm'))
        # bottom status strip
        status_strip(img, 30, h - 20, t, [('CORE ONLINE', GREEN), ('LINK OK', CYAN), ('SYS NOMINAL', AMBER)])
        d = ImageDraw.Draw(img)
        d.text((sc(W - 30), sc(h - 20)), 'RATWORK LOGISTICS', font=font('monob', 9), fill=(110, 130, 150), anchor='rm')
        frame(img, W, h, pulse)
        img = scanline(img, t)
        frames.append(img.resize((W, h), Image.LANCZOS))
    save_gif(frames, name)

def hero():
    h = 200
    frames = []
    base = background(W, h)
    hub = screen_panel(load_screen('hub-home-wide.png', (0, 0, 1024, 160)), 250, CYAN, tilt=0.05)
    pad = screen_panel(load_screen('wristpad-home.png', (0, 0, 256, 92)), 92, AMBER, tilt=0.0, bezel=6)
    for i in range(N):
        t = i / N
        img = base.copy()
        pulse = 0.5 + 0.5 * math.sin(2 * math.pi * t)
        # right side screens, dimmed slightly behind
        paste_panel(img, hub, 372, 46)
        paste_panel(img, pad, 520, 118)
        d = ImageDraw.Draw(img)
        d.text((sc(36), sc(36)), 'RATWORK  //  INDUSTRIAL CONTROL SYSTEMS', font=font('monob', 10), fill=CYAN, anchor='lm')
        text_glow(img, (sc(34), sc(78)), 'RATWORK', font('title', 40), WHITE, CYAN, anchor='lm', glow=5, spacing=2)
        text_glow(img, (sc(34), sc(122)), 'LOGISTICS', font('title', 40), AMBER_HI, AMBER, anchor='lm', glow=6, spacing=2)
        d = ImageDraw.Draw(img)
        d.line([(sc(36), sc(148)), (sc(250), sc(148))], fill=AMBER, width=sc(1.5))
        d.line([(sc(250), sc(148)), (sc(330), sc(148))], fill=(70, 95, 115), width=sc(1))
        d.text((sc(36), sc(166)), 'Interactive Touchscreens  ·  Smart Sorting', font=font('semi', 14.5), fill=(214, 224, 234), anchor='lm')
        d.text((sc(36), sc(183)), 'Autopilot & Automining', font=font('semi', 14.5), fill=(214, 224, 234), anchor='lm')
        status_strip(img, 392, 24, t, [('HUB', GREEN), ('WRISTPAD', CYAN), ('HOLO', AMBER)], size=9)
        frame(img, W, h, pulse)
        img = scanline(img, t)
        frames.append(img.resize((W, h), Image.LANCZOS))
    save_gif(frames, 'hero_banner.gif')

def divider():
    h = 20
    frames = []
    w2, h2 = sc(W), sc(h)
    for i in range(N):
        t = i / N
        img = Image.new('RGB', (w2, h2), (8, 11, 16))
        d = ImageDraw.Draw(img, 'RGBA')
        cy = h2 // 2
        d.rectangle([0, cy - sc(3), w2, cy + sc(3)], fill=(18, 24, 32, 255))
        d.line([(sc(14), cy), (w2 - sc(14), cy)], fill=(60, 80, 100, 255), width=sc(1))
        # ticks
        for xx in range(sc(30), w2 - sc(30), sc(20)):
            d.line([(xx, cy - sc(5)), (xx, cy + sc(5))], fill=(50, 66, 82, 255), width=sc(1))
        glow = Image.new('RGBA', img.size, (0, 0, 0, 0)); gd = ImageDraw.Draw(glow)
        # two pulses travelling opposite directions
        for k, (col, dirn, off) in enumerate([(AMBER, 1, 0.0), (CYAN, -1, 0.5)]):
            p = ((t + off) * dirn) % 1.0
            xc = sc(20) + p * (w2 - sc(40))
            L = sc(90)
            for s_ in range(40):
                f = s_ / 40
                x = xc - dirn * f * L
                a = int(230 * (1 - f) ** 1.6)
                gd.line([(x, cy - sc(1.5)), (x, cy + sc(1.5))], fill=col + (a,), width=sc(3))
        # centre diamond
        cx = w2 // 2
        gd.polygon([(cx, cy - sc(7)), (cx + sc(7), cy), (cx, cy + sc(7)), (cx - sc(7), cy)], outline=AMBER_HI + (255,))
        bl = glow.filter(ImageFilter.GaussianBlur(sc(3)))
        img = Image.alpha_composite(img.convert('RGBA'), bl)
        img = Image.alpha_composite(img, glow).convert('RGB')
        d = ImageDraw.Draw(img)
        d.polygon([(cx, cy - sc(3.5)), (cx + sc(3.5), cy), (cx, cy + sc(3.5)), (cx - sc(3.5), cy)], fill=(20, 26, 34), outline=WHITE)
        # end caps
        for ex, col in [(sc(8), AMBER), (w2 - sc(8), CYAN)]:
            d.rectangle([ex - sc(3), cy - sc(6), ex + sc(3), cy + sc(6)], fill=col)
        frames.append(img.resize((W, h), Image.LANCZOS))
    save_gif(frames, 'divider.gif')

def save_gif(frames, name):
    # shared palette from sampled frames to avoid flicker
    cols = 4; rows = math.ceil(len(frames) / cols)
    w, h = frames[0].size
    sheet = Image.new('RGB', (w * cols, h * rows))
    for k, f in enumerate(frames): sheet.paste(f, ((k % cols) * w, (k // cols) * h))
    pal = sheet.quantize(colors=255, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE)
    q = [f.quantize(palette=pal, dither=Image.Dither.NONE) for f in frames]
    path = os.path.join(OUT, name)
    q[0].save(path, save_all=True, append_images=q[1:], duration=int(1000 / FPS), loop=0, optimize=True, disposal=1)
    print(name, frames[0].size, len(frames), os.path.getsize(path))

# ---------- build panels ----------
def P(img, x, y, label=None, label_xy=None, **kw):
    return dict(img=img, x=x, y=y, label=label, label_xy=label_xy, **kw)

def main():
    hero(); divider()
    hub = screen_panel(load_screen('hub-home-wide.png', (0, 0, 1024, 160)), 262, CYAN, tilt=0.06)
    pad = screen_panel(load_screen('wristpad-home.png', (0, 0, 256, 92)), 104, AMBER, tilt=0.0, bezel=6)
    feature('feat_hub_wristpad.gif', 'FEATURE 01  //  INTERFACE', ['TOUCHSCREEN HUB,', 'WRISTPAD & ANY LCD'],
            ['Works on any vanilla or modded LCD, cockpit or console screen',
             'Seated holo HUD and handheld wristpad',
             'Instant touch control: look, tap, done'],
            [P(hub, 372, 40), P(pad, 516, 156)], h=290)

    ref = screen_panel(load_screen('refinery-priority.png', (0, 0, 1024, 268)), 262, AMBER, tilt=0.05)
    ac = screen_panel(load_screen('autocraft-item.png', (0, 0, 1024, 146)), 196, CYAN, tilt=0.04)
    feature('feat_sorting_autocraft.gif', 'FEATURE 02  //  CARGO', ['SMART CARGO SORTING,', 'PINS & AUTOCRAFT'],
            ['Automatic category sorting',
             'Deposit All sweeps cockpit and cryo inventories',
             'KEEP HERE pins and FILTER tabs',
             'Refinery priority and demand-driven autocraft'],
            [P(ref, 382, 22), P(ac, 446, 192)], h=338)

    rt = screen_panel(load_screen('hub-ops-route.png', (0, 0, 1024, 162)), 262, CYAN, tilt=0.06)
    am = screen_panel(load_screen('hub-ops-automining-miners.png', (0, 0, 1024, 300)), 210, AMBER, tilt=0.04)
    feature('feat_autopilot_automine.gif', 'FEATURE 03  //  FLIGHT', ['TERRAIN-AWARE', 'AUTOPILOT & AUTOMINING'],
            ['Ground nav that climbs over mountains',
             'Automated docking and cargo loadouts',
             'Planetary drill and laser automining',
             'Asteroid mining is still a work in progress'],
            [P(rt, 372, 30), P(am, 430, 158)], h=338)

    lt = screen_panel(load_screen('lighting-rock-n-roll.png'), 270, AMBER, tilt=0.05)
    dk = screen_panel(load_screen('hub-cargo-dock-station.png', (0, 0, 1024, 355)), 200, CYAN, tilt=0.04)
    feature('feat_airlocks_base.gif', 'FEATURE 04  //  BASE SYSTEMS', ['AIRLOCKS, POWER,','LIGHTING &','STORE TRADING'],
            ['3x1 walk-in airlocks',
             'Smart power and night-mode lighting presets',
             'Food and farm reserves',
             'Automated store trading'],
            [P(lt, 372, 40), P(dk, 440, 156)], h=338)

    sh = screen_panel(load_screen('hub-addl-shields.png', (0, 0, 1024, 262)), 268, CYAN, tilt=0.05)
    feature('feat_defense_alerts.gif', 'FEATURE 05  //  DEFENSE', ['THREAT BOARD,', 'WEAPONS DECK & ALERTS'],
            ['Live threat board',
             'Missile defense and subsystem targeting',
             'EMP and jump-signature GPS alerts',
             'Custom alarms and jukebox'],
            [P(sh, 372, 60)], h=320)

    tiles = []
    for fid, lab in [('3843173404', 'MINING'), ('3844958053', 'WELDING'), ('3845593301', 'SALVAGE'), ('3846195064', 'COMBAT')]:
        im = Image.open(os.path.join(LAS, fid + '.img')).convert('RGB')
        tiles.append((im, lab))
    panels = []
    pos = [(372, 30), (520, 30), (372, 172), (520, 172)]
    for (im, lab), (x, y) in zip(tiles, pos):
        pn = screen_panel(im, 124, AMBER if lab in ('MINING', 'SALVAGE') else CYAN, tilt=0.0, bezel=5)
        panels.append(P(pn, x, y))
    feature('feat_laser_suite.gif', 'FEATURE 06  //  COMPANION MODS', ['RATWORK COMPANION', 'LASER SUITE'],
            ['Mining, Auto-Welding, Salvage and Combat Lasers',
             'Compact 3x3x3 small-grid and large-grid turrets',
             'Works together with Ratwork Logistics'],
            panels, h=320)

if __name__ == '__main__':
    main()
