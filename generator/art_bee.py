"""Bee sticker illustrations (own design, drawn in code; generic cartoon honeybee + generic fuzzy bumblebee,
no cartoon look-alike, no brand, no names).
Modes: hero (smug honeybee + 'RIP?' gravestone with a red X), skin (honeybee + generic arm, 'YOUR SKIN?' tag),
barbs (big zoom on a jagged stinger next to a fishhook), bug (bee stings a beetle, stinger slides out, bee flies off),
stuck (stinger stuck in an arm, bee tugs away, little halo; no gore), bumble (fuzzy bumblebee with x2 x3 counters),
drone (big-eyed boy bee shrugging, '0 STINGERS' badge), quiz (honeybee vs bumblebee).
Used in #29 (2026-12-30 batch)."""
import math, random
from engine import *

OL = (0, 0, 0)
BEE_Y, BEE_Y2 = (255, 200, 30), (240, 160, 20)
BUM = (255, 215, 60)
WING = (220, 240, 255, 170)
SKIN, SKIN2 = (236, 186, 140), (210, 150, 110)
BEETLE = (60, 150, 90)
RED = (230, 40, 50)


def label(d, x, y, txt, size=60, col=WHITE, sw=7):
    d.text((x, y), txt, font=font(ANTON, max(1, int(size))), anchor="mm", fill=col, stroke_width=sw, stroke_fill=OL)


def xmark(d, x, y, r, k=1.0):
    for (a, b) in [((x - r, y - r), (x + r, y + r)), ((x + r, y - r), (x - r, y + r))]:
        bx, by = a[0] + (b[0] - a[0]) * k, a[1] + (b[1] - a[1]) * k
        d.line([a, (bx, by)], fill=OL, width=34)
        d.line([a, (bx, by)], fill=RED, width=22)


def bee(d, cx, cy, s, t=0, face=1, fuzzy=False, smug=False, sad=False, stinger=True, drone=False, halo=False, flap=True):
    """side-view cartoon bee, head toward `face` (1 = right). (cx, cy) = body centre, s = body half-length."""
    s = max(30, s)
    lw = max(4, int(s * 0.04))
    bob = s * 0.04 * math.sin(t * 5)
    cy = cy + bob
    f = face
    # wings (behind)
    wf = 0.5 + 0.5 * math.sin(t * 38) if flap else 0.5
    for k, (ox, sc) in enumerate([(-0.15, 1.0), (0.2, 0.8)]):
        wx = cx + f * ox * s
        wh = s * (0.75 + 0.25 * wf) * sc
        d.ellipse([wx - s * 0.32 * sc, cy - s * 0.35 - wh * 1.3, wx + s * 0.32 * sc, cy - s * 0.35], fill=WING, outline=OL, width=lw)
    # stinger
    if stinger and not drone:
        tx = cx - f * s * 1.0
        d.polygon([(tx, cy - s * 0.12), (tx, cy + s * 0.12), (tx - f * s * 0.35, cy + s * 0.02)], fill=(40, 30, 20), outline=OL)
    col = BUM if fuzzy else BEE_Y
    bw, bh = s * (1.05 if not drone else 1.15), s * (0.62 if not fuzzy else 0.75)
    d.ellipse([cx - bw, cy - bh, cx + bw, cy + bh], fill=col, outline=OL, width=lw)
    # stripes (clipped by drawing chords inside the ellipse)
    for k in range(3):
        sx = cx - f * s * (0.65 - k * 0.42)
        w = s * 0.17
        top = cy - bh * math.sqrt(max(0.0, 1 - ((sx - cx) / bw) ** 2))
        bot = cy + (cy - top)
        d.rounded_rectangle([sx - w, top + lw, sx + w, bot - lw], radius=int(w * 0.6), fill=(30, 25, 20))
    if fuzzy:
        rnd = random.Random(5)
        for k in range(26):
            a = rnd.uniform(0, 2 * math.pi)
            px, py = cx + math.cos(a) * bw, cy + math.sin(a) * bh
            d.line([(px, py), (px + math.cos(a) * s * 0.1, py + math.sin(a) * s * 0.1)], fill=OL, width=max(3, lw - 1))
    d.ellipse([cx - bw, cy - bh, cx + bw, cy + bh], outline=OL, width=lw)
    # head
    hx, hy, hr = cx + f * s * 1.15, cy - s * 0.1, s * (0.5 if not drone else 0.55)
    d.ellipse([hx - hr, hy - hr, hx + hr, hy + hr], fill=(40, 32, 26), outline=OL, width=lw)
    # antennae
    for k in (-1, 1):
        ax, ay = hx + f * hr * (0.2 + 0.25 * k), hy - hr * 0.8
        ex, ey = ax + f * s * 0.35, ay - s * (0.55 + 0.1 * k) + s * 0.05 * math.sin(t * 4 + k)
        d.line([(ax, ay), (ex, ey)], fill=OL, width=lw)
        d.ellipse([ex - s * 0.07, ey - s * 0.07, ex + s * 0.07, ey + s * 0.07], fill=OL)
    # eye
    er = hr * (0.42 if not drone else 0.62)
    ex, ey = hx + f * hr * 0.35, hy - hr * 0.15
    d.ellipse([ex - er, ey - er, ex + er, ey + er], fill=WHITE, outline=OL, width=max(3, lw - 1))
    pr = er * 0.5
    d.ellipse([ex + f * er * 0.2 - pr, ey - pr * 0.6, ex + f * er * 0.2 + pr, ey + pr * 1.2], fill=(20, 20, 20))
    d.ellipse([ex + f * er * 0.25, ey - pr * 0.5, ex + f * er * 0.25 + pr * 0.5, ey], fill=WHITE)
    if smug:
        d.line([(ex - er * 1.1, ey - er * 0.25), (ex + er * 1.1, ey - er * 0.25)], fill=OL, width=lw + 2)
    if sad:
        d.line([(ex - er, ey - er * 1.1), (ex + er, ey - er * 1.5 if f > 0 else ey - er * 0.7)], fill=OL, width=lw)
    # mouth
    mx, my = hx + f * hr * 0.55, hy + hr * 0.5
    if sad:
        d.arc([mx - hr * 0.25, my, mx + hr * 0.25, my + hr * 0.3], 200, 340, fill=WHITE, width=max(3, lw - 1))
    else:
        d.arc([mx - hr * 0.25, my - hr * 0.25, mx + hr * 0.25, my + hr * 0.1], 20, 160, fill=WHITE, width=max(3, lw - 1))
    # legs
    for k in range(3):
        lx = cx + f * s * (0.4 - k * 0.38)
        d.line([(lx, cy + bh * 0.85), (lx - f * s * 0.08, cy + bh + s * 0.25)], fill=OL, width=lw)
    if halo:
        d.ellipse([hx - hr * 0.8, hy - hr * 1.9, hx + hr * 0.8, hy - hr * 1.45], outline=(255, 230, 120), width=lw + 4)


def gravestone(d, x, y, s):
    d.rounded_rectangle([x - s * 0.6, y - s * 1.2, x + s * 0.6, y], radius=int(s * 0.5), fill=(170, 170, 180), outline=OL, width=8)
    d.rectangle([x - s * 0.8, y - s * 0.12, x + s * 0.8, y + s * 0.05], fill=(110, 170, 90), outline=OL, width=6)
    label(d, x, y - s * 0.65, "RIP?", s * 0.42, (70, 70, 80), sw=0)


def arm(d, x0, y, x1, h=150):
    """generic forearm entering from the left edge to x1."""
    d.rounded_rectangle([x0, y - h / 2, x1, y + h / 2], radius=int(h / 2), fill=SKIN, outline=OL, width=8)
    for k in range(4):
        hx = x0 + 120 + k * (x1 - x0 - 200) / 4
        d.line([(hx, y - h * 0.2), (hx + 14, y - h * 0.32)], fill=SKIN2, width=4)


def stinger_zoom(d, x, y, L, t):
    """big jagged stinger pointing right, tip at (x + L/2, y)."""
    x0, x1 = x - L / 2, x + L / 2
    d.polygon([(x0, y - 50), (x1, y), (x0, y + 50)], fill=(60, 45, 30), outline=OL)
    n = 7
    for k in range(n):
        u = (k + 1) / (n + 1)
        px = x0 + (x1 - x0) * u
        half = 50 * (1 - u)
        for sgn in (-1, 1):
            d.polygon([(px, y + sgn * half), (px - 50, y + sgn * (half + 34)), (px - 26, y + sgn * half)], fill=(60, 45, 30), outline=OL)
    d.line([(x0, y - 50), (x1, y), (x0, y + 50)], fill=OL, width=6)


def fishhook(d, x, y, s):
    d.line([(x, y - s * 1.2), (x, y + s * 0.4)], fill=(160, 170, 185), width=int(s * 0.16))
    d.arc([x - s * 0.6, y - s * 0.2, x + s * 0.02, y + s * 0.8], 0, 190, fill=(160, 170, 185), width=int(s * 0.16))
    d.polygon([(x - s * 0.62, y + s * 0.25), (x - s * 0.82, y + s * 0.0), (x - s * 0.5, y + s * 0.05)], fill=(160, 170, 185), outline=OL)
    d.ellipse([x - s * 0.15, y - s * 1.45, x + s * 0.15, y - s * 1.15], outline=(160, 170, 185), width=int(s * 0.1))


def beetle(d, x, y, s, t):
    lw = 6
    for k in range(3):
        lx = x - s * 0.5 + k * s * 0.5
        d.line([(lx, y + s * 0.3), (lx - 20, y + s * 0.7)], fill=OL, width=lw)
    d.ellipse([x - s, y - s * 0.6, x + s, y + s * 0.6], fill=BEETLE, outline=OL, width=lw)
    d.line([(x, y - s * 0.6), (x, y + s * 0.6)], fill=OL, width=lw)
    d.ellipse([x + s * 0.8, y - s * 0.35, x + s * 1.35, y + s * 0.3], fill=(30, 40, 35), outline=OL, width=lw)
    d.ellipse([x + s * 1.02, y - s * 0.2, x + s * 1.22, y], fill=WHITE)


def art_bee(cy=1180, s=200, mode="hero"):
    def f(fr, d, lt, t):
        p = ease_out_back((lt - 0.1) / 0.45)
        if mode == "hero":
            p = 1.0  # frame 0 must already show the subject
        if p <= 0: return
        y = cy + (1 - p) * 250
        if mode == "hero":
            gravestone(d, W / 2 + 260, y + 340, 260)
            xmark(d, W / 2 + 260, y + 160, 150)
            bee(d, W / 2 - 190, y + 60, 230, t, face=1, smug=True)
        elif mode == "skin":
            bee(d, W / 2 - 170, y - 40, 190 * p, t, face=1)
            label(d, W / 2 - 170, y - 330, "HONEYBEE", 80, YELLOW)
            arm(d, 40, y + 330, W / 2 + 330)
            if lt > 0.8:
                label(d, W / 2 + 250, y - 200, "MOST LIVE", 70, YELLOW)
            if lt > 2.6:
                ax = W / 2 + 280
                d.line([(ax, y + 220), (ax + 10, y + 120)], fill=YELLOW, width=14)
                d.polygon([(ax - 25, y + 210), (ax + 30, y + 210), (ax + 2, y + 255)], fill=YELLOW, outline=OL)
                label(d, ax - 20, y + 60, "YOUR SKIN?", 64, WHITE)
        elif mode == "barbs":
            stinger_zoom(d, W / 2 - 120, y + 30, 640 * max(0.2, p), t)
            label(d, W / 2 - 120, y - 200, "BARBS", 90, YELLOW)
            if lt > 0.9:
                fishhook(d, W / 2 + 330, y + 120, 170)
                label(d, W / 2 + 290, y + 380, "HOOK", 70, WHITE)
        elif mode == "bug":
            beetle(d, W / 2 - 150, y + 300, 130, t)
            if lt < 1.0:
                bx = W / 2 + 160
                bee(d, bx, y + 150, 150 * p, t, face=-1)
            else:
                k = min(1.0, (lt - 1.0) / 1.0)
                bee(d, W / 2 + 160 + 200 * k, y + 150 - 320 * k, 150, t, face=1, smug=True)
                label(d, W / 2 - 150, y + 60, "SLIDES OUT", 70, WHITE)
            label(d, W / 2 - 150, y - 300, "BUG? FINE", 86, YELLOW)
        elif mode == "stuck":
            arm(d, 40, y + 300, W / 2 + 40)
            sx = W / 2 - 80
            k = min(1.0, max(0.0, (lt - 0.6) / 1.0))
            # stinger stays in the arm
            d.polygon([(sx, y + 230), (sx + 18, y + 300), (sx - 18, y + 300)], fill=(40, 30, 20), outline=OL)
            label(d, sx, y + 160, "STUCK", 60, WHITE)
            bee(d, sx + 190 + 60 * k, y + 60 - 220 * k, 140 * p, t, face=1, stinger=False, sad=k > 0.4, halo=k > 0.8)
            if k > 0.2:
                d.line([(sx + 10, y + 240), (sx + 30 + 60 * k, y + 70 - 220 * k)], fill=OL, width=4)
            label(d, W / 2 - 200, y - 300, "SKIN GRABS", 86, YELLOW)
        elif mode == "bumble":
            bee(d, W / 2 - 120, y + 120, 210 * p, t, face=1, fuzzy=True)
            label(d, W / 2 - 120, y - 280, "BUMBLEBEE", 86, YELLOW)
            if lt > 0.5:
                label(d, W / 2 + 280, y - 60, "x2", 110, WHITE)
            if lt > 1.0:
                label(d, W / 2 + 280, y + 120, "x3", 110, WHITE)
        elif mode == "drone":
            bee(d, W / 2 - 100, y + 120, 210 * p, t, face=1, drone=True)
            d.ellipse([W / 2 + 180, y - 330, W / 2 + 380, y - 130], fill=YELLOW, outline=OL, width=8)
            label(d, W / 2 + 280, y - 230, "0", 120, OL, sw=0)
            label(d, W / 2 - 100, y - 300, "BOY BEE", 86, YELLOW)
            label(d, W / 2 - 100, y + 330, "NO STINGER", 64, WHITE)
        elif mode == "quiz":
            bee(d, W / 2 - 260, y + 110, 140 * p, t, face=1)
            bee(d, W / 2 + 230, y + 110, 140 * p, t, face=-1, fuzzy=True)
            label(d, W / 2 - 260, y - 140, "HONEY", 76, YELLOW)
            label(d, W / 2 + 230, y - 140, "BUMBLE", 76, YELLOW)
            label(d, W / 2, y + 330, "VS", 100, WHITE)
    return f
