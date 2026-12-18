#!/usr/bin/env python3
"""Ratwork Logistics Workshop info cards (960 px). Usage: python3 make_cards.py [outdir]"""
import sys, os, math
sys.argv = [sys.argv[0]] + sys.argv[1:]
import importlib.util
spec = importlib.util.spec_from_file_location('mb', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'make_banners.py'))
mb = importlib.util.module_from_spec(spec); spec.loader.exec_module(mb)
from PIL import Image, ImageDraw, ImageFilter
from make_banners import (W, S, N, sc, font, background, frame, scanline, text_glow, led, status_strip, wrap,
                chamfer_poly, save_gif, AMBER, AMBER_HI, CYAN, CYAN_HI, WHITE, MUTED, GREEN)

def panel(img, x0, y0, x1, y1, accent, fill=(16, 22, 31, 235)):
    d = ImageDraw.Draw(img, 'RGBA')
    d.polygon(chamfer_poly(sc(x0), sc(y0), sc(x1), sc(y1), sc(10)), fill=fill, outline=(70, 95, 115, 255))
    d.line([(sc(x0 + 10), sc(y0)), (sc(x0 + 70), sc(y0))], fill=accent + (255,), width=sc(2))

def header(img, kicker, title, accent=AMBER, center=False):
    d = ImageDraw.Draw(img)
    if center:
        d.text((sc(W / 2), sc(30)), kicker, font=font('monob', 12), fill=CYAN, anchor='mm')
        text_glow(img, (sc(W / 2), sc(60)), title, font('head', 34), WHITE, accent, anchor='mm', glow=4)
        d = ImageDraw.Draw(img)
        d.line([(sc(W / 2 - 150), sc(84)), (sc(W / 2 - 20), sc(84))], fill=(70, 95, 115), width=sc(1))
        d.line([(sc(W / 2 - 20), sc(84)), (sc(W / 2 + 20), sc(84))], fill=accent, width=sc(2))
        d.line([(sc(W / 2 + 20), sc(84)), (sc(W / 2 + 150), sc(84))], fill=(70, 95, 115), width=sc(1))
    else:
        d.text((sc(40), sc(30)), kicker, font=font('monob', 12), fill=CYAN, anchor='lm')
        text_glow(img, (sc(40), sc(60)), title, font('head', 34), WHITE, accent, anchor='lm', glow=4)
        d = ImageDraw.Draw(img)
        d.line([(sc(40), sc(86)), (sc(230), sc(86))], fill=accent, width=sc(1.8))
        d.line([(sc(230), sc(86)), (sc(280), sc(86))], fill=(70, 95, 115), width=sc(1))

def footer(img, h, t, labels=None):
    status_strip(img, 40, h - 26, t, labels or [('CORE ONLINE', GREEN), ('LINK OK', CYAN), ('SYS NOMINAL', AMBER)], size=11)
    ImageDraw.Draw(img).text((sc(W - 40), sc(h - 26)), 'RATWORK LOGISTICS', font=font('monob', 11), fill=(110, 130, 150), anchor='rm')

def render(name, h, draw_static, draw_anim=None):
    base = background(W, h)
    draw_static(base)
    frames = []
    for i in range(N):
        t = i / N
        img = base.copy()
        if draw_anim: draw_anim(img, t)
        pulse = 0.5 + 0.5 * math.sin(2 * math.pi * t)
        frame(img, W, h, pulse)
        img = scanline(img, t)
        frames.append(img.resize((W, h), Image.LANCZOS))
    save_gif(frames, name)

# ---------- 1. getting started ----------
def getting_started():
    h = 320
    steps = [
        ('01', 'SUBSCRIBE & ENABLE', ['Subscribe to Ratwork Logistics', 'and enable it in your world.'], CYAN),
        ('02', 'BUILD A CORE', ['Build a Ratwork Ship Core on a', 'ship or a Station Core on a base.'], AMBER),
        ('03', 'TAP ANY LCD', ['Look at any LCD, tap a tab, and', 'let Ratwork run your ship or base.'], GREEN),
    ]
    boxes = []
    def st(img):
        header(img, 'SETUP  //  THREE STEPS', 'GETTING STARTED')
        d = ImageDraw.Draw(img)
        d.text((sc(W - 40), sc(60)), 'NO PROGRAMMABLE BLOCKS NEEDED', font=font('monob', 12), fill=AMBER_HI, anchor='rm')
        bw, gap, x0 = 280, 20, 40
        for k, (num, title, lines, col) in enumerate(steps):
            x = x0 + k * (bw + gap)
            panel(img, x, 108, x + bw, 262, col)
            d = ImageDraw.Draw(img)
            text_glow(img, (sc(x + 20), sc(146)), num, font('title', 38), col, col, anchor='lm', glow=4)
            d = ImageDraw.Draw(img)
            d.text((sc(x + 96), sc(146)), title, font=font('head', 21), fill=WHITE, anchor='lm')
            d.line([(sc(x + 20), sc(178)), (sc(x + bw - 20), sc(178))], fill=(60, 80, 100), width=sc(1))
            yy = 198
            for ln in lines:
                d.text((sc(x + 20), sc(yy)), ln, font=font('semi', 18), fill=(214, 224, 234), anchor='lm'); yy += 26
            boxes.append((x + bw - 22, 128, col))
            if k < 2:
                ax = x + bw + gap / 2
                d.polygon([(sc(ax - 4), sc(180)), (sc(ax + 4), sc(185)), (sc(ax - 4), sc(190))], fill=AMBER)
    def an(img, t):
        for k, (x, y, col) in enumerate(boxes):
            led(img, x, y, col, 0.5 + 0.5 * math.sin(2 * math.pi * (t + k * 0.33)))
        footer(img, h, t)
    render('card_getting_started.gif', h, st, an)

# ---------- 2. compatibility ----------
def compatibility():
    h = 352
    items = [
        ('ANY SCREEN', 'Touch works on vanilla and modded LCDs, cockpits and consoles.', CYAN),
        ('SERVERS & MULTIPLAYER', 'Runs on dedicated servers and works in multiplayer.', AMBER),
        ('MOD SUPPORT', 'Modded items are detected automatically. Optional WeaponCore support.', CYAN),
        ('NO SCRIPTS', 'No Programmable Blocks needed. Works on servers with scripts disabled.', AMBER),
    ]
    leds = []
    def st(img):
        header(img, 'SYSTEMS  //  WORKS WITH YOUR WORLD', 'COMPATIBILITY & MULTIPLAYER', CYAN)
        d = ImageDraw.Draw(img)
        bw, bh, gx, gy = 430, 92, 20, 14
        for k, (title, body, col) in enumerate(items):
            x = 40 + (k % 2) * (bw + gx); y = 106 + (k // 2) * (bh + gy)
            panel(img, x, y, x + bw, y + bh, col)
            d = ImageDraw.Draw(img)
            d.text((sc(x + 36), sc(y + 28)), title, font=font('head', 21), fill=col, anchor='lm')
            yy = y + 56
            for ln in wrap(d, body, font('semi', 17.5), bw - 56):
                d.text((sc(x + 36), sc(yy)), ln, font=font('semi', 17.5), fill=(214, 224, 234), anchor='lm'); yy += 23
            leds.append((x + 20, y + 28, col))
    def an(img, t):
        for k, (x, y, col) in enumerate(leds):
            led(img, x, y, col, 0.5 + 0.5 * math.sin(2 * math.pi * (t + k * 0.25)))
        footer(img, h, t)
    render('card_compatibility.gif', h, st, an)

# ---------- 3. with respect ----------
def with_respect():
    h = 270
    def st(img):
        header(img, 'CREDITS  //  STANDING ON THE SHOULDERS OF GIANTS', 'WITH RESPECT', center=True)
        panel(img, 60, 104, W - 60, 222, AMBER)
        d = ImageDraw.Draw(img)
        lines = ['Inspired by Isy\'s classic LCD mods.',
                 'Thanks to Adriano for Touch Screen API inspiration,',
                 'and to Chip for the Wristpad animation.']
        yy = 132
        for ln in lines:
            d.text((sc(W / 2), sc(yy)), ln, font=font('semi', 21), fill=(222, 230, 238), anchor='mm'); yy += 32
    def an(img, t):
        led(img, 84, 122, AMBER, 0.5 + 0.5 * math.sin(2 * math.pi * t))
        led(img, W - 84, 122, CYAN, 0.5 + 0.5 * math.sin(2 * math.pi * (t + 0.5)))
        footer(img, h, t)
    render('card_with_respect.gif', h, st, an)

# ---------- 4. links footer ----------
def links():
    h = 280
    btns = [('RATWORK WIKI', 'Full guides & reference', CYAN),
            ('LASER SUITE', 'Mining, Welding, Salvage, Combat', AMBER),
            ('FEEDBACK & BUGS', 'Join the Discord', GREEN)]
    leds = []
    def st(img):
        header(img, 'LINKS  //  GO DEEPER', 'FULL WIKI, GUIDES & LASER SUITE', center=True)
        d = ImageDraw.Draw(img)
        bw, gap = 280, 20
        for k, (title, sub, col) in enumerate(btns):
            x = 40 + k * (bw + gap)
            panel(img, x, 108, x + bw, 206, col, fill=(18, 26, 36, 240))
            d = ImageDraw.Draw(img)
            d.text((sc(x + bw / 2), sc(146)), title, font=font('head', 25), fill=col, anchor='mm')
            d.text((sc(x + bw / 2), sc(178)), sub, font=font('semi', 17), fill=(214, 224, 234), anchor='mm')
            leds.append((x + 18, 124, col))
        d = ImageDraw.Draw(img)
        d.text((sc(W / 2), sc(228)), 'Report bugs, share ideas, and a rating goes a long way!', font=font('semi', 17), fill=MUTED, anchor='mm')
    def an(img, t):
        for k, (x, y, col) in enumerate(leds):
            led(img, x, y, col, 0.5 + 0.5 * math.sin(2 * math.pi * (t + k * 0.33)))
        footer(img, h, t)
    render('card_links_wiki.gif', h, st, an)

if __name__ == '__main__':
    getting_started(); compatibility(); with_respect(); links()
