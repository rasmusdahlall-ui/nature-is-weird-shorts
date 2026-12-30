"""Clownfish sticker illustrations (own design, drawn in code; generic orange-white-black striped reef fish in a
purple sea anemone; deliberately NOT any film's character design: no names, no logos, rounder 'sticker' body,
no film look-alike).
Modes: hero (clownfish in anemone + film clapper 'MOVIE' with a '?' stamp), dadtag (fish with a wobbling DAD tag),
fry (row of tiny fry, all tagged 'M'), boss (size ladder, biggest wears a crown, 'FEMALE'), line (queue of
shrinking fish with ticket numbers), switch (crown floats to the male, tag flips DAD -> MOM, greyed 'UNDO'),
payoff (DAD struck out, MOM written in; film strip with scissors), slime (anemone zaps a passing fish with sparks,
clownfish glows with a slime shield), quiz (two fish, DAD tag vs MOM tag).
Used in #28 (2026-12-30 batch)."""
import math, random
from engine import *

OL = (0, 0, 0)
ORANGE, ORANGE2 = (255, 120, 30), (230, 90, 20)
ANEM, ANEM2 = (175, 90, 200), (215, 140, 235)
BLUE, PINKT = (80, 160, 240), (250, 120, 170)
RED = (230, 40, 50)
SLIME = (150, 255, 220, 90)


def label(d, x, y, txt, size=60, col=WHITE, sw=7):
    d.text((x, y), txt, font=font(ANTON, max(1, int(size))), anchor="mm", fill=col, stroke_width=sw, stroke_fill=OL)


def fish(d, cx, cy, s, t=0, face=1, eyebrow=False, happy=True, crown=False, glow=False):
    """side-view clownfish; (cx, cy) = body centre, s = half body length."""
    s = max(20, s)
    lw = max(3, int(s * 0.045))
    f = face
    cy = cy + s * 0.05 * math.sin(t * 2.2 + cx * 0.01)
    if glow:
        g = s * (1.35 + 0.05 * math.sin(t * 4))
        d.ellipse([cx - g * 1.1, cy - g * 0.85, cx + g * 1.1, cy + g * 0.85], fill=SLIME, outline=(120, 240, 200, 160), width=6)
    # tail
    wag = s * 0.12 * math.sin(t * 6)
    tx = cx - f * s * 0.95
    tail = [(tx, cy), (tx - f * s * 0.5, cy - s * 0.45 + wag), (tx - f * s * 0.4, cy + wag * 0.2), (tx - f * s * 0.5, cy + s * 0.45 + wag)]
    d.polygon(tail, fill=ORANGE, outline=OL)
    d.line(tail + [tail[0]], fill=OL, width=lw)
    d.line([(tail[1][0], tail[1][1]), (tail[2][0], tail[2][1]), (tail[3][0], tail[3][1])], fill=OL, width=lw * 2)
    # fins
    d.chord([cx - s * 0.6, cy - s * 0.95, cx + s * 0.5, cy - s * 0.25], 180, 360, fill=ORANGE2, outline=OL, width=lw)
    d.chord([cx - s * 0.4, cy + s * 0.25, cx + s * 0.3, cy + s * 0.85], 0, 180, fill=ORANGE2, outline=OL, width=lw)
    # body
    bh = s * 0.62
    d.ellipse([cx - s, cy - bh, cx + s, cy + bh], fill=ORANGE, outline=OL, width=lw)
    # white bands with black edges
    for u, wfrac in ((0.45, 0.09), (-0.05, 0.11), (-0.62, 0.07)):
        bx = cx + f * s * u
        half = bh * math.sqrt(max(0.0, 1 - u * u)) - lw
        w = s * wfrac
        d.rounded_rectangle([bx - w - lw, cy - half, bx + w + lw, cy + half], radius=int(w), fill=OL)
        d.rounded_rectangle([bx - w, cy - half + lw, bx + w, cy + half - lw], radius=int(w), fill=WHITE)
    d.ellipse([cx - s, cy - bh, cx + s, cy + bh], outline=OL, width=lw)
    # eye
    ex, ey, er = cx + f * s * 0.68, cy - bh * 0.25, s * 0.16
    d.ellipse([ex - er, ey - er, ex + er, ey + er], fill=WHITE, outline=OL, width=lw)
    d.ellipse([ex + f * er * 0.15 - er * 0.55, ey - er * 0.45, ex + f * er * 0.15 + er * 0.55, ey + er * 0.6], fill=(20, 20, 20))
    d.ellipse([ex + f * er * 0.2, ey - er * 0.35, ex + f * er * 0.2 + er * 0.3, ey - er * 0.05], fill=WHITE)
    if eyebrow:
        d.line([(ex - er * 1.2, ey - er * 1.5), (ex + er * 1.2, ey - er * 2.1 if f > 0 else ey - er * 1.0)], fill=OL, width=lw + 2)
    mx, my = cx + f * s * 0.9, cy + bh * 0.2
    if happy:
        d.arc([mx - s * 0.12, my - s * 0.1, mx + s * 0.06, my + s * 0.08], 0 if f > 0 else 90, 120 if f > 0 else 200, fill=OL, width=lw)
    if crown:
        kx, ky = cx + f * s * 0.1, cy - bh - s * 0.05
        cw = s * 0.4
        pts = [(kx - cw, ky), (kx - cw, ky - cw * 0.9), (kx - cw * 0.5, ky - cw * 0.45), (kx, ky - cw * 1.1),
               (kx + cw * 0.5, ky - cw * 0.45), (kx + cw, ky - cw * 0.9), (kx + cw, ky)]
        d.polygon(pts, fill=YELLOW, outline=OL)
        d.line(pts + [pts[0]], fill=OL, width=lw)


def tag(d, x, y, txt, col, s=1.0, wob=0.0):
    w, h = 170 * s, 82 * s
    d.line([(x - w * 0.6, y + wob), (x - w * 0.95, y + h * 0.9)], fill=OL, width=5)
    d.rounded_rectangle([x - w / 2, y - h / 2 + wob, x + w / 2, y + h / 2 + wob], radius=int(18 * s), fill=col, outline=OL, width=6)
    label(d, x, y + wob, txt, 56 * s, WHITE, sw=5)


def anemone(d, x, y, w, t, n=13):
    """purple anemone; (x, y) = base centre."""
    for k in range(n):
        u = (k / (n - 1)) * 2 - 1
        bx = x + u * w * 0.45
        sway = 18 * math.sin(t * 1.6 + k * 0.7)
        tx, ty = bx + u * w * 0.15 + sway, y - 260 - 40 * (1 - abs(u))
        d.line([(bx, y), (tx, ty)], fill=OL, width=46)
        d.line([(bx, y), (tx, ty)], fill=ANEM, width=34)
        d.ellipse([tx - 24, ty - 24, tx + 24, ty + 24], fill=ANEM2, outline=OL, width=5)
    d.chord([x - w * 0.55, y - 70, x + w * 0.55, y + 80], 180, 360, fill=(140, 60, 170), outline=OL, width=8)


def clapper(d, x, y, s, t):
    d.rounded_rectangle([x - s, y - s * 0.55, x + s, y + s * 0.6], radius=14, fill=(40, 40, 50), outline=OL, width=8)
    a = -0.35 + 0.2 * abs(math.sin(t * 2))
    hx, hy = x - s, y - s * 0.55
    p2 = (hx + math.cos(a) * s * 2, hy + math.sin(a) * s * 2)
    p3 = (p2[0] - math.sin(a) * s * 0.35 * -1, p2[1] - math.cos(a) * s * 0.35)
    p4 = (hx, hy - s * 0.35)
    d.polygon([(hx, hy), p2, p3, p4], fill=WHITE, outline=OL)
    label(d, x, y + s * 0.05, "MOVIE", s * 0.42, WHITE, sw=0)


def art_clownfish(cy=1180, s=200, mode="hero"):
    def f(fr, d, lt, t):
        p = ease_out_back((lt - 0.1) / 0.45)
        if mode == "hero":
            p = 1.0  # frame 0 must already show the subject
        if p <= 0: return
        y = cy + (1 - p) * 250
        if mode == "hero":
            anemone(d, W / 2 - 110, y + 400, 620, t)
            fish(d, W / 2 - 110, y + 30, 265, t, face=1, eyebrow=True)
            clapper(d, W / 2 + 220, y - 280, 130, t)
            d.ellipse([W / 2 + 250, y - 230, W / 2 + 390, y - 90], fill=RED, outline=OL, width=7)
            label(d, W / 2 + 320, y - 160, "?", 100, WHITE, sw=5)
            if lt > 2.0:
                label(d, W / 2 + 220, y - 410, "SKIPPED", 64, RED)
        elif mode == "dadtag":
            anemone(d, W / 2 - 60, y + 420, 520, t, n=10)
            fish(d, W / 2 - 80, y + 60, 220 * p, t, face=1)
            wob = 14 * math.sin(t * 7) if lt > 0.6 else 0
            tag(d, W / 2 + 230, y - 220, "DAD", BLUE, 1.3, wob)
            if lt > 1.4:
                label(d, W / 2 + 230, y - 90, "...FOR NOW", 60, YELLOW)
        elif mode == "fry":
            for k in range(5):
                fx = 170 + k * 180
                fy = y + 120 + 30 * math.sin(t * 2 + k)
                if lt > 0.15 * k:
                    fish(d, fx, fy, 78, t + k, face=1)
                    tag(d, fx, fy - 150, "BOY", BLUE, 0.75)
            label(d, W / 2 - 30, y - 250, "ALL BOYS", 96, YELLOW)
        elif mode == "boss":
            sizes = [(W / 2 - 330, 70), (W / 2 - 130, 110), (W / 2 + 140, 190)]
            for k, (fx, sz) in enumerate(sizes):
                if lt > 0.25 * k:
                    fish(d, fx, y + 180 - sz * 0.3, sz, t + k, face=1, crown=(k == 2 and lt > 1.0))
            label(d, W / 2 + 140, y - 230, "BIGGEST = BOSS", 76, YELLOW)
            if lt > 1.2:
                tag(d, W / 2 + 160, y + 300, "FEMALE", PINKT, 1.0)
        elif mode == "line":
            sizes = [160, 105, 75, 55, 40]
            xs = [800, 520, 330, 195, 95]
            for k, sz in enumerate(sizes):
                fx = xs[k]
                fish(d, fx, y + 120, sz * (p if k else 1), t + k, face=1, crown=(k == 0))
                if k >= 1:
                    tag(d, fx, y + 120 - sz - 70, str(k + 1) if k > 1 else "MATE", (90, 90, 110) if k > 1 else BLUE, 0.6 if k > 1 else 0.85)
            label(d, W / 2 - 40, y - 280, "WAIT IN LINE", 86, YELLOW)
        elif mode == "switch":
            fish(d, W / 2 - 80, y + 120, 210 * p, t, face=1, crown=lt > 1.6)
            if lt < 1.6:
                ky = y - 330 + (lt / 1.6) * 230
                d.polygon([(W / 2 - 160, ky), (W / 2 - 160, ky - 70), (W / 2 - 120, ky - 35), (W / 2 - 80, ky - 85),
                           (W / 2 - 40, ky - 35), (W / 2, ky - 70), (W / 2, ky)], fill=YELLOW, outline=OL)
            txt, col = ("DAD", BLUE) if lt < 1.1 else ("MOM", PINKT)
            tag(d, W / 2 + 250, y - 190, txt, col, 1.25, 8 * math.sin(t * 9) if 0.9 < lt < 1.3 else 0)
            if lt > 2.0:
                d.rounded_rectangle([W / 2 - 300, y + 290, W / 2 + 120, y + 380], radius=40, fill=(130, 130, 140), outline=OL, width=6)
                label(d, W / 2 - 90, y + 335, "UNDO", 60, (200, 200, 205), sw=3)
                d.line([(W / 2 - 280, y + 380), (W / 2 + 100, y + 290)], fill=RED, width=12)
        elif mode == "payoff":
            fish(d, W / 2 - 90, y + 140, 200 * p, t, face=1, eyebrow=True)
            tag(d, W / 2 + 230, y - 230, "DAD", BLUE, 1.2)
            if lt > 0.8:
                d.line([(W / 2 + 120, y - 230), (W / 2 + 340, y - 230)], fill=RED, width=18)
            if lt > 1.5:
                tag(d, W / 2 + 230, y - 80, "MOM", PINKT, 1.3)
            # film strip getting cut
            fy = y + 320
            for k in range(6):
                fx = 120 + k * 150
                if lt > 2.2 and k == 3:
                    continue
                d.rectangle([fx, fy - 50, fx + 140, fy + 50], fill=(40, 40, 50), outline=OL, width=5)
                d.rectangle([fx + 25, fy - 30, fx + 115, fy + 30], fill=(120, 190, 230))
            if lt > 1.8:
                sx = 120 + 3 * 150 + 70
                for sgn in (-1, 1):
                    d.line([(sx, fy - 120), (sx + sgn * 50, fy + 10)], fill=(180, 180, 190), width=18)
                    d.ellipse([sx + sgn * 30 - 26, fy - 170, sx + sgn * 30 + 26, fy - 118], outline=RED, width=10)
        elif mode == "slime":
            anemone(d, W / 2 - 40, y + 420, 600, t)
            fish(d, W / 2 - 120, y + 30, 170 * p, t, face=1, glow=lt > 0.6)
            if lt > 0.8:
                fx = W / 2 + 300 - ((lt - 0.8) * 120) % 90
                rnd = random.Random(int(t * 8))
                d.ellipse([fx - 70, y + 120, fx + 70, y + 210], fill=(140, 150, 170), outline=OL, width=6)
                for k in range(6):
                    a = rnd.uniform(0, 2 * math.pi)
                    d.line([(fx + math.cos(a) * 80, y + 165 + math.sin(a) * 60), (fx + math.cos(a) * 120, y + 165 + math.sin(a) * 90)], fill=YELLOW, width=7)
                label(d, fx - 20, y + 50, "ZAP", 60, YELLOW)
            label(d, W / 2 - 120, y - 300, "SLIME ARMOR", 86, YELLOW)
        elif mode == "quiz":
            fish(d, W / 2 - 250, y + 100, 140 * p, t, face=1)
            fish(d, W / 2 + 250, y + 100, 140 * p, t, face=-1)
            tag(d, W / 2 - 250, y - 120, "DAD", BLUE, 1.0)
            tag(d, W / 2 + 250, y - 120, "MOM", PINKT, 1.0)
            label(d, W / 2, y + 330, "VS", 100, WHITE)
    return f
