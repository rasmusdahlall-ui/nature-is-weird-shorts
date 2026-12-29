"""Pig sticker illustrations (own design, drawn in code; generic round pink farm pig seen from the front:
big snout with two nostrils, floppy triangle ears, tiny hooves; no cartoon look-alike, no names, no food/pork).
Modes: hero (bone-dry smug pig on a mud patch vs generic human dripping sweat), dirty (muddy pig with a 'DIRTY'
tag that gets an X stamp), sweat (magnifier on pig skin, then desert + tumbleweed 'bone dry'), cool (sun; pant ->
flop -> puddle, three poses), mud (pig wallowing + thermometer dropping), sunscreen (mud pig in sunglasses vs a
sunburned clean pig), bugs (flies bouncing off a mud crust), clean (straw bed left, toilet corner far right; then a
messy sock pile), quiz (pig vs sweaty human).
Used in #27 (2026-12-29 batch)."""
import math, random
from engine import *

OL = (0, 0, 0)
PINK, PINK2, SNOUT, EARIN = (255, 170, 185), (235, 130, 150), (255, 140, 160), (230, 110, 135)
BURN = (240, 70, 70)
MUD, MUD2 = (120, 78, 42), (88, 54, 28)
SKIN, SHIRT = (236, 186, 140), (70, 140, 230)
SWEAT = (120, 200, 255)
STRAW, STRAW2 = (236, 200, 100), (190, 150, 60)
SAND = (238, 200, 130)


def label(d, x, y, txt, size=60, col=WHITE, sw=7):
    d.text((x, y), txt, font=font(ANTON, max(1, int(size))), anchor="mm", fill=col, stroke_width=sw, stroke_fill=OL)


def pig(d, cx, cy, s, t=0, col=PINK, col2=PINK2, mud=0.0, tongue=False, shades=False, smug=False, flop=False):
    """front-facing pig; (cx, cy) = ground point under the body, s = head radius."""
    s = max(40, s)
    lw = max(4, int(s * 0.035))
    bob = s * 0.02 * math.sin(t * 2.4)
    if flop:
        # lying on its side: wide low body, head on the right
        d.ellipse([cx - s * 1.5, cy - s * 0.95, cx + s * 0.9, cy], fill=col, outline=OL, width=lw)
        for k in range(4):
            lx = cx - s * 1.1 + k * s * 0.5
            d.rounded_rectangle([lx, cy - s * 0.25, lx + s * 0.3, cy + s * 0.12], radius=int(s * 0.08), fill=col2, outline=OL, width=lw)
        hx, hy = cx + s * 0.95, cy - s * 0.55
        d.ellipse([hx - s * 0.7, hy - s * 0.6, hx + s * 0.7, hy + s * 0.6], fill=col, outline=OL, width=lw)
        d.polygon([(hx - s * 0.5, hy - s * 0.4), (hx - s * 0.9, hy - s * 0.95), (hx - s * 0.1, hy - s * 0.6)], fill=col2, outline=OL)
        d.ellipse([hx + s * 0.25, hy - s * 0.15, hx + s * 0.85, hy + s * 0.3], fill=SNOUT, outline=OL, width=lw)
        for nx in (0.42, 0.66):
            d.ellipse([hx + s * nx, hy, hx + s * (nx + 0.1), hy + s * 0.14], fill=(120, 40, 60))
        d.arc([hx - s * 0.2, hy - s * 0.35, hx + s * 0.15, hy - s * 0.1], 200, 340, fill=OL, width=lw)  # happy closed eye
        return
    # body
    d.ellipse([cx - s * 1.2, cy - s * 1.75, cx + s * 1.2, cy - s * 0.05], fill=col, outline=OL, width=lw)
    # legs / hooves
    for lx in (-0.75, -0.3, 0.3, 0.75):
        x0 = cx + lx * s - s * 0.17
        d.rounded_rectangle([x0, cy - s * 0.45, x0 + s * 0.34, cy + s * 0.05], radius=int(s * 0.1), fill=col2, outline=OL, width=lw)
        d.rectangle([x0 + lw, cy - s * 0.06, x0 + s * 0.34 - lw, cy + s * 0.02], fill=(90, 50, 50))
    # head
    hx, hy = cx, cy - s * 1.75 + bob
    # ears (floppy triangles)
    for sgn in (-1, 1):
        flap = s * 0.05 * math.sin(t * 3 + sgn)
        pts = [(hx + sgn * s * 0.35, hy - s * 0.75), (hx + sgn * s * 1.05, hy - s * 1.05 + flap), (hx + sgn * s * 0.85, hy - s * 0.25 + flap)]
        d.polygon(pts, fill=col2, outline=OL)
        d.line(pts + [pts[0]], fill=OL, width=lw)
        inner = [(hx + sgn * s * 0.48, hy - s * 0.7), (hx + sgn * s * 0.92, hy - s * 0.92 + flap), (hx + sgn * s * 0.8, hy - s * 0.42 + flap)]
        d.polygon(inner, fill=EARIN)
    d.ellipse([hx - s, hy - s * 0.95, hx + s, hy + s * 0.85], fill=col, outline=OL, width=lw)
    # mud splotches
    if mud > 0:
        rnd = random.Random(7)
        for k in range(int(10 * mud)):
            mx = cx + rnd.uniform(-1.0, 1.0) * s
            my = cy - rnd.uniform(0.2, 1.6) * s
            r = s * rnd.uniform(0.15, 0.3)
            d.ellipse([mx - r, my - r * 0.7, mx + r, my + r * 0.7], fill=MUD)
        for k in range(5):
            mx = cx - s * 0.95 + k * s * 0.47
            d.ellipse([mx - s * 0.22, cy - s * 0.62, mx + s * 0.22, cy - s * 0.3], fill=MUD)
    # eyes
    for sgn in (-1, 1):
        ex, ey, er = hx + sgn * s * 0.42, hy - s * 0.3, s * 0.13
        if shades:
            continue
        if smug:
            d.ellipse([ex - er, ey - er, ex + er, ey + er], fill=WHITE, outline=OL, width=4)
            d.ellipse([ex - er * 0.5 + sgn * er * 0.2, ey - er * 0.1, ex + er * 0.5 + sgn * er * 0.2, ey + er * 0.8], fill=(30, 20, 20))
            d.line([(ex - er * 1.2, ey - er * 0.2), (ex + er * 1.2, ey - er * 0.2)], fill=OL, width=lw)  # half-closed lid
        elif 2.1 < (t % 3.1) < 2.24:
            d.line([(ex - er, ey), (ex + er, ey)], fill=OL, width=5)
        else:
            d.ellipse([ex - er, ey - er, ex + er, ey + er], fill=WHITE, outline=OL, width=4)
            d.ellipse([ex - er * 0.55, ey - er * 0.5, ex + er * 0.55, ey + er * 0.6], fill=(30, 20, 20))
            d.ellipse([ex - er * 0.1, ey - er * 0.4, ex + er * 0.25, ey - er * 0.1], fill=WHITE)
    if shades:
        gy = hy - s * 0.32
        for sgn in (-1, 1):
            d.rounded_rectangle([hx + sgn * s * 0.42 - s * 0.27, gy - s * 0.17, hx + sgn * s * 0.42 + s * 0.27, gy + s * 0.17], radius=int(s * 0.08), fill=(20, 20, 30), outline=OL, width=lw)
        d.line([(hx - s * 0.15, gy - s * 0.05), (hx + s * 0.15, gy - s * 0.05)], fill=OL, width=lw)
        d.line([(hx + s * 0.3, gy - s * 0.1), (hx + s * 0.45, gy - s * 0.02)], fill=WHITE, width=4)
    # snout
    sy = hy + s * 0.25
    d.ellipse([hx - s * 0.45, sy - s * 0.28, hx + s * 0.45, sy + s * 0.28], fill=SNOUT, outline=OL, width=lw)
    for sgn in (-1, 1):
        d.ellipse([hx + sgn * s * 0.18 - s * 0.08, sy - s * 0.11, hx + sgn * s * 0.18 + s * 0.08, sy + s * 0.11], fill=(120, 40, 60))
    # mouth
    my = hy + s * 0.62
    if tongue:
        d.ellipse([hx - s * 0.18, my - s * 0.05, hx + s * 0.18, my + s * (0.35 + 0.05 * math.sin(t * 12))], fill=(240, 90, 110), outline=OL, width=lw)
    d.arc([hx - s * 0.3, my - s * 0.15, hx + s * 0.3, my + s * 0.1], 20, 160, fill=OL, width=lw)


def human(d, cx, cy, s, t=0, sweat=True, red=False):
    """generic cartoon person (no likeness); (cx, cy) = feet."""
    lw = max(4, int(s * 0.05))
    d.rounded_rectangle([cx - s * 0.32, cy - s * 0.9, cx - s * 0.08, cy], radius=int(s * 0.1), fill=(60, 60, 90), outline=OL, width=lw)
    d.rounded_rectangle([cx + s * 0.08, cy - s * 0.9, cx + s * 0.32, cy], radius=int(s * 0.1), fill=(60, 60, 90), outline=OL, width=lw)
    d.rounded_rectangle([cx - s * 0.45, cy - s * 1.9, cx + s * 0.45, cy - s * 0.8], radius=int(s * 0.2), fill=SHIRT, outline=OL, width=lw)
    if sweat:  # dark sweat patches
        for sgn in (-1, 1):
            d.ellipse([cx + sgn * s * 0.3 - s * 0.12, cy - s * 1.7, cx + sgn * s * 0.3 + s * 0.12, cy - s * 1.35], fill=(40, 95, 180))
    hx, hy, hr = cx, cy - s * 2.35, s * 0.45
    d.ellipse([hx - hr, hy - hr, hx + hr, hy + hr], fill=(250, 120, 110) if red else SKIN, outline=OL, width=lw)
    d.chord([hx - hr, hy - hr, hx + hr, hy + hr * 0.2], 180, 360, fill=(70, 45, 30), outline=OL, width=lw)
    for sgn in (-1, 1):
        d.ellipse([hx + sgn * hr * 0.38 - hr * 0.1, hy, hx + sgn * hr * 0.38 + hr * 0.1, hy + hr * 0.22], fill=OL)
    d.arc([hx - hr * 0.35, hy + hr * 0.35, hx + hr * 0.35, hy + hr * 0.75], 200, 340, fill=OL, width=lw)  # frown
    if sweat:
        for k in range(5):
            ph = (t * 1.4 + k * 0.23) % 1.0
            ang = -2.6 + k * 0.55
            r = hr * (1.1 + ph * 1.4)
            drop(d, hx + math.cos(ang) * r, hy + math.sin(ang) * r + ph * 60, max(10, s * 0.11), SWEAT)


def mud_patch(d, x, y, w, h):
    d.ellipse([x - w / 2, y - h / 2, x + w / 2, y + h / 2], fill=MUD, outline=OL, width=8)
    d.ellipse([x - w * 0.35, y - h * 0.3, x - w * 0.05, y + h * 0.05], fill=MUD2)
    d.ellipse([x + w * 0.1, y - h * 0.15, x + w * 0.3, y + h * 0.2], fill=MUD2)


def sun(d, x, y, r, t):
    for k in range(12):
        a = k * math.pi / 6 + t * 0.6
        d.line([(x + math.cos(a) * r * 1.2, y + math.sin(a) * r * 1.2), (x + math.cos(a) * r * 1.6, y + math.sin(a) * r * 1.6)], fill=OL, width=22)
        d.line([(x + math.cos(a) * r * 1.2, y + math.sin(a) * r * 1.2), (x + math.cos(a) * r * 1.6, y + math.sin(a) * r * 1.6)], fill=YELLOW, width=12)
    d.ellipse([x - r, y - r, x + r, y + r], fill=(255, 200, 40), outline=OL, width=8)


def thermometer(d, x, y, h, level):
    d.rounded_rectangle([x - 30, y - h, x + 30, y], radius=30, fill=WHITE, outline=OL, width=8)
    d.ellipse([x - 55, y - 30, x + 55, y + 80], fill=(230, 50, 50), outline=OL, width=8)
    top = y - 20 - (h - 40) * level
    d.rectangle([x - 14, top, x + 14, y + 10], fill=(230, 50, 50))


def fly(d, x, y, s, t):
    d.ellipse([x - s, y - s * 0.6, x + s, y + s * 0.6], fill=(40, 40, 50), outline=OL, width=3)
    wf = 0.5 + 0.5 * math.sin(t * 40)
    for sgn in (-1, 1):
        d.ellipse([x + sgn * s * 0.2 - s * 0.5, y - s * (1.4 + 0.3 * wf), x + sgn * s * 0.2 + s * 0.5, y - s * 0.3], fill=(220, 235, 255), outline=OL, width=3)


def tumbleweed(d, x, y, r, t):
    a0 = t * 3
    d.ellipse([x - r, y - r, x + r, y + r], outline=(150, 110, 60), width=10)
    for k in range(7):
        a = a0 + k * 0.9
        d.arc([x - r * 0.8, y - r * 0.8, x + r * 0.8, y + r * 0.8], math.degrees(a), math.degrees(a) + 120, fill=(170, 130, 70), width=8)


def art_pig(cy=1180, s=200, mode="hero"):
    def f(fr, d, lt, t):
        p = ease_out_back((lt - 0.1) / 0.45)
        if mode == "hero":
            p = 1.0  # frame 0 must already show the subject
        if p <= 0: return
        y = cy + (1 - p) * 250
        if mode == "hero":
            mud_patch(d, W / 2 - 160, y + 330, 560, 110)
            pig(d, W / 2 - 160, y + 330, 205, t, smug=True)
            label(d, W / 2 - 160, y - 300, "DRY", 90, YELLOW)
            human(d, W / 2 + 300, y + 330, 180, t, sweat=True)
        elif mode == "dirty":
            pig(d, W / 2 - 40, y + 330, 200 * p, t, mud=1.0)
            # tag on a string
            tx, ty = W / 2 + 250, y - 200 + 10 * math.sin(t * 2)
            d.line([(W / 2 + 120, y - 60), (tx - 60, ty + 30)], fill=OL, width=6)
            d.rounded_rectangle([tx - 150, ty - 60, tx + 150, ty + 60], radius=20, fill=(250, 240, 220), outline=OL, width=8)
            label(d, tx, ty, "DIRTY", 80, (90, 60, 30), sw=0)
            if lt > 1.3:
                k = min(1.0, (lt - 1.3) / 0.2)
                d.line([(tx - 130, ty - 90), (tx - 130 + 260 * k, ty - 90 + 180 * k)], fill=OL, width=34)
                d.line([(tx - 130, ty - 90), (tx - 130 + 260 * k, ty - 90 + 180 * k)], fill=(230, 40, 50), width=22)
                if k >= 1:
                    d.line([(tx + 130, ty - 90), (tx - 130, ty + 90)], fill=OL, width=34)
                    d.line([(tx + 130, ty - 90), (tx - 130, ty + 90)], fill=(230, 40, 50), width=22)
        elif mode == "sweat":
            if lt < 2.4:
                # magnifier over pink skin with a few tiny pores
                d.rounded_rectangle([W / 2 - 420, y - 250, W / 2 + 380, y + 420], radius=60, fill=PINK, outline=OL, width=10)
                mx, my, mr = W / 2 - 30 + 40 * math.sin(t * 1.5), y + 80, 210 * p
                d.ellipse([mx - mr, my - mr, mx + mr, my + mr], fill=(255, 200, 210), outline=OL, width=16)
                for k, (ox, oy) in enumerate([(-60, -40), (50, 30), (-10, 90)]):
                    d.ellipse([mx + ox - 10, my + oy - 10, mx + ox + 10, my + oy + 10], fill=PINK2)
                d.line([(mx + mr * 0.7, my + mr * 0.7), (mx + mr * 1.35, my + mr * 1.35)], fill=OL, width=44)
                d.line([(mx + mr * 0.72, my + mr * 0.72), (mx + mr * 1.33, my + mr * 1.33)], fill=(150, 90, 50), width=30)
                label(d, mx, my - mr - 60, "SWEAT GLANDS?", 70, WHITE)
                label(d, mx, my, "...", 120, OL, sw=0)
            else:
                # desert gag: dry pig, sand, tumbleweed rolling past
                d.rectangle([60, y + 300, W - 60, y + 360], fill=SAND)
                pig(d, W / 2 - 120, y + 330, 190, t, smug=True)
                tx = W - 160 - ((lt - 2.4) * 300) % 860
                tumbleweed(d, tx, y + 230, 95, t)
                label(d, W / 2 - 120, y - 300, "BONE DRY", 90, YELLOW)
        elif mode == "cool":
            sun(d, W / 2 + 280, y - 330, 90, t)
            pose = 0 if lt < 1.8 else (1 if lt < 3.3 else 2)
            if pose == 0:
                pig(d, W / 2 - 100, y + 330, 190 * p, t, tongue=True)
                label(d, W / 2 - 100, y - 250, "PANT", 90, YELLOW)
            elif pose == 1:
                d.rectangle([60, y + 300, W - 60, y + 340], fill=(110, 150, 170))
                pig(d, W / 2 - 60, y + 320, 210, t, flop=True)
                label(d, W / 2 - 100, y - 250, "FLOP", 90, YELLOW)
            else:
                d.ellipse([W / 2 - 400, y + 250, W / 2 + 300, y + 400], fill=(90, 170, 230), outline=OL, width=8)
                pig(d, W / 2 - 60, y + 340, 185, t)
                label(d, W / 2 - 100, y - 250, "PUDDLE", 90, YELLOW)
        elif mode == "mud":
            mud_patch(d, W / 2 - 60, y + 320, 760, 200)
            pig(d, W / 2 - 60, y + 330, 200 * p, t, mud=1.0)
            lvl = max(0.25, 0.9 - 0.4 * max(0.0, lt - 0.6))
            thermometer(d, W / 2 + 330, y + 120, 380, lvl)
            if lt > 1.0:
                d.polygon([(W / 2 + 200, y - 160), (W / 2 + 260, y - 160), (W / 2 + 230, y - 100)], fill=(90, 170, 255), outline=OL)
        elif mode == "sunscreen":
            sun(d, W / 2 + 330, y - 380, 75, t)
            pig(d, W / 2 - 220, y + 330, 165 * p, t, mud=1.0, shades=True)
            if lt > 0.6:
                c = BURN if lt > 1.3 else PINK
                pig(d, W / 2 + 230, y + 330, 150, t, col=c, col2=(200, 50, 60) if lt > 1.3 else PINK2)
                if lt > 1.3:
                    label(d, W / 2 + 230, y - 200, "OUCH", 80, WHITE)
        elif mode == "bugs":
            pig(d, W / 2 - 60, y + 330, 200 * p, t, mud=1.0)
            for k in range(6):
                ph = (t * 0.9 + k / 6) % 1.0
                a = k * 1.05
                r = 330 + 120 * abs(math.sin(ph * math.pi))  # come close, bounce off
                fx, fy = W / 2 - 60 + math.cos(a) * r, y + 20 + math.sin(a) * r * 0.75
                fly(d, fx, fy, 22, t)
                if ph > 0.45 and ph < 0.6:
                    label(d, (fx + W / 2 - 60) / 2, (fy + y + 20) / 2, "BOINK", 44, WHITE, sw=5)
            badge_y = y - 330
            d.rounded_rectangle([W / 2 - 250, badge_y - 55, W / 2 + 130, badge_y + 55], radius=30, fill=MUD, outline=OL, width=8)
            label(d, W / 2 - 60, badge_y, "MUD SHIELD", 64, WHITE)
        elif mode == "clean":
            if lt < 3.2:
                # pen: straw bed left with sleeping pig, toilet corner far right
                d.rounded_rectangle([70, y - 160, W - 90, y + 380], radius=30, outline=(150, 100, 60), width=14)
                d.ellipse([110, y + 180, 560, y + 360], fill=STRAW, outline=OL, width=6)
                rnd = random.Random(3)
                for k in range(30):
                    xx, yy = rnd.uniform(140, 520), rnd.uniform(200, 330)
                    d.line([(xx, yy), (xx + rnd.uniform(-25, 25), yy + rnd.uniform(-12, 12))], fill=STRAW2, width=4)
                pig(d, 340, y + 320, 150 * p, t, flop=True)
                label(d, 330, y - 80, "BED", 80, WHITE)
                d.rounded_rectangle([700, y + 120, 900, y + 360], radius=12, fill=(150, 110, 70), outline=OL, width=6)
                label(d, 800, y + 60, "WC", 80, YELLOW)
                if lt > 0.7:
                    d.line([(560, y - 10), (690, y - 10)], fill=YELLOW, width=14)
                    d.polygon([(690, y - 35), (690, y + 15), (730, y - 10)], fill=YELLOW, outline=OL)
                    d.line([(560, y - 10), (520, y - 10)], fill=YELLOW, width=14)
                    d.polygon([(520, y - 35), (520, y + 15), (480, y - 10)], fill=YELLOW, outline=OL)
                    label(d, 610, y - 70, "FAR!", 60, YELLOW)
            else:
                # messy room gag: sock pile + happy clean pig
                rnd = random.Random(11)
                for k in range(14):
                    sx, sy = W / 2 + 120 + rnd.uniform(-220, 220), y + 300 - rnd.uniform(0, 170) * (1 - abs(rnd.uniform(-1, 1)) * 0.5)
                    col = rnd.choice([(230, 80, 80), (80, 160, 230), (250, 250, 250), (90, 200, 120)])
                    a = rnd.uniform(0, math.pi)
                    d.line([(sx, sy), (sx + 110 * math.cos(a), sy + 110 * math.sin(a) * 0.5)], fill=OL, width=50)
                    d.line([(sx, sy), (sx + 110 * math.cos(a), sy + 110 * math.sin(a) * 0.5)], fill=col, width=38)
                for k in range(3):
                    wy = y + 60 - ((t * 60 + k * 50) % 150)
                    d.arc([W / 2 + 80 + k * 40, wy, W / 2 + 140 + k * 40, wy + 60], 180, 360, fill=(140, 200, 90), width=8)
                pig(d, W / 2 - 280, y + 330, 140, t, smug=True)
                label(d, W / 2 + 140, y - 140, "ROOMMATE", 70, WHITE)
        elif mode == "quiz":
            pig(d, W / 2 - 270, y + 330, 150 * p, t, mud=0.6)
            human(d, W / 2 + 270, y + 330, 150 * p, t, sweat=True)
            label(d, W / 2 - 270, y - 160, "MUD", 80, YELLOW)
            label(d, W / 2 + 270, y - 160, "SWEAT", 80, YELLOW)
            label(d, W / 2, y + 120, "VS", 100, WHITE)
    return f
