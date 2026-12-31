"""Chicken sticker illustrations (own design, drawn in code; generic brown hen-style chicken + generic blocky
T-rex silhouette, no film/franchise look-alike, no brand, no names).
Modes: hero (chicken in a roar pose, big T-rex shadow behind), kitchen (chicken + drawer with '?'),
equal (bird = dino, 'LIKE' crossed out), branch (one twig: T-rex + chicken), asteroid (asteroid, big dinos poof,
small bird hops out; no gore), road (chicken struts over a zebra crossing), wishbone (chest X-ray wishbone next to a
T-rex outline with the same V bone), quiz (chicken vs T-rex).
Used in #30 (2026-12-31 batch)."""
import math, random
from engine import *

OL = (0, 0, 0)
BROWN, BROWN2 = (176, 104, 52), (140, 74, 34)
CREAM = (250, 236, 205)
COMB = (222, 40, 46)
BEAK = (255, 186, 40)
LEG = (240, 160, 40)
DINO = (90, 140, 80)
SHADOW = (60, 20, 20, 120)
RED = (230, 40, 50)


def label(d, x, y, txt, size=60, col=WHITE, sw=7):
    d.text((x, y), txt, font=font(ANTON, max(1, int(size))), anchor="mm", fill=col, stroke_width=sw, stroke_fill=OL)


def xmark(d, x, y, r):
    for a, b in [((x - r, y - r), (x + r, y + r)), ((x + r, y - r), (x - r, y + r))]:
        d.line([a, b], fill=OL, width=30); d.line([a, b], fill=RED, width=18)


def chicken(d, cx, cy, s, t=0, face=1, roar=False, xray=False, step=0.0):
    """side-view cartoon chicken; (cx, cy) = body centre, s = body radius."""
    s = max(30, s)
    lw = max(4, int(s * 0.05))
    f = face
    bob = s * 0.03 * math.sin(t * 6)
    cy = cy + bob
    # tail feathers
    for k, a in enumerate([-0.9, -0.6, -0.3]):
        tx = cx - f * s * 0.85
        ty = cy - s * 0.2
        ex, ey = tx - f * s * 0.7 * math.cos(a), ty + s * 0.9 * math.sin(a)
        d.polygon([(tx, ty - s * 0.18), (ex, ey), (tx, ty + s * 0.25)], fill=BROWN2 if k % 2 else (60, 50, 40), outline=OL)
    # legs
    for k, ph in enumerate((0, math.pi)):
        lx = cx + f * s * (-0.15 + 0.35 * k)
        sw_ = s * 0.18 * math.sin(step * 8 + ph) if step else 0
        fx, fy = lx + sw_, cy + s * 1.35
        d.line([(lx, cy + s * 0.75), (fx, fy)], fill=OL, width=lw + 6)
        d.line([(lx, cy + s * 0.75), (fx, fy)], fill=LEG, width=lw + 1)
        for dx in (-0.22, 0.0, 0.25):
            d.line([(fx, fy), (fx + f * s * dx + f * s * 0.05, fy + s * 0.06)], fill=LEG, width=lw)
    # body
    d.ellipse([cx - s, cy - s * 0.85, cx + s, cy + s * 0.85], fill=BROWN, outline=OL, width=lw)
    # wing
    wy = cy - s * (0.15 if not roar else 0.35)
    d.chord([cx - s * 0.6, wy - s * 0.35, cx + s * 0.45, wy + s * 0.5], 0, 180, fill=BROWN2, outline=OL, width=lw)
    if xray:
        d.ellipse([cx - s * 0.1, cy - s * 0.75, cx + f * s * 0.95, cy + s * 0.55], fill=(30, 40, 70), outline=(160, 220, 255), width=lw)
    # neck + head
    hx, hy, hr = cx + f * s * 0.85, cy - s * (0.95 if not roar else 1.05), s * 0.45
    d.polygon([(cx + f * s * 0.45, cy - s * 0.55), (hx - f * hr * 0.6, hy), (hx + f * hr * 0.4, hy + hr * 0.4), (cx + f * s * 0.95, cy - s * 0.05)], fill=BROWN, outline=None)
    # comb
    for k in range(3):
        bx = hx - f * hr * 0.45 + f * k * hr * 0.42
        d.ellipse([bx - hr * 0.26, hy - hr * 1.35, bx + hr * 0.26, hy - hr * 0.7], fill=COMB, outline=OL, width=lw - 1)
    d.ellipse([hx - hr, hy - hr, hx + hr, hy + hr], fill=BROWN, outline=OL, width=lw)
    # beak
    bx = hx + f * hr * 0.85
    if roar:
        d.polygon([(bx, hy - hr * 0.35), (bx + f * hr * 0.9, hy - hr * 0.45), (bx, hy - hr * 0.02)], fill=BEAK, outline=OL)
        d.polygon([(bx, hy + hr * 0.12), (bx + f * hr * 0.75, hy + hr * 0.45), (bx, hy + hr * 0.4)], fill=BEAK, outline=OL)
    else:
        d.polygon([(bx, hy - hr * 0.25), (bx + f * hr * 0.75, hy), (bx, hy + hr * 0.25)], fill=BEAK, outline=OL)
    # wattle
    d.ellipse([bx - f * hr * 0.05 - hr * 0.2, hy + hr * 0.3, bx - f * hr * 0.05 + hr * 0.2, hy + hr * 0.95], fill=COMB, outline=OL, width=lw - 1)
    # eye
    ex, ey, er = hx + f * hr * 0.25, hy - hr * 0.2, hr * 0.3
    d.ellipse([ex - er, ey - er, ex + er, ey + er], fill=WHITE, outline=OL, width=max(3, lw - 2))
    d.ellipse([ex + f * er * 0.1 - er * 0.45, ey - er * 0.45, ex + f * er * 0.1 + er * 0.45, ey + er * 0.45], fill=OL)
    if roar:
        d.line([(ex - er * 1.2, ey - er * 1.5), (ex + er * 1.2, ey - er * (0.9 if f > 0 else 2.1))], fill=OL, width=lw)
    return (cx + f * s * 0.35, cy - s * 0.15)  # wishbone spot


def trex(d, cx, cy, s, face=1, fill=DINO, outline=OL, roar=False):
    """blocky generic T-rex silhouette; (cx, cy) = hip, s = scale."""
    f = face
    lw = max(4, int(s * 0.05)) if outline else 0
    def P(pts): return [(cx + f * x * s, cy + y * s) for x, y in pts]
    tail = P([(-0.3, -0.35), (-1.9, -0.05), (-1.95, 0.05), (-0.3, 0.35)])
    body = P([(-0.5, -0.4), (0.4, -0.75), (0.75, -1.2), (1.05, -1.25), (0.95, -0.55), (0.55, 0.3), (-0.4, 0.4)])
    head = P([(0.7, -1.55), (1.55, -1.5), (1.65, -1.25), (1.3, -1.05) if not roar else (1.55, -0.95), (0.8, -1.05)])
    legs = P([(-0.25, 0.25), (0.15, 0.25), (0.1, 1.0), (0.35, 1.05), (0.35, 1.15), (-0.2, 1.15), (-0.2, 0.9)])
    arm = P([(0.8, -0.65), (1.15, -0.5), (1.12, -0.4), (0.8, -0.5)])
    for poly in (tail, legs, body, head, arm):
        d.polygon(poly, fill=fill, outline=outline)
        if outline: d.line(poly + [poly[0]], fill=outline, width=lw)
    if outline:
        ex, ey = cx + f * 1.1 * s, cy - 1.38 * s
        d.ellipse([ex - s * 0.07, ey - s * 0.07, ex + s * 0.07, ey + s * 0.07], fill=WHITE, outline=OL)
    return (cx + f * 0.75 * s, cy - 0.6 * s)  # chest


def wishbone(d, x, y, s, col=(255, 245, 220)):
    d.line([(x - s * 0.5, y - s * 0.6), (x, y + s * 0.5), (x + s * 0.5, y - s * 0.6)], fill=OL, width=int(s * 0.22) + 8, joint="curve")
    d.line([(x - s * 0.5, y - s * 0.6), (x, y + s * 0.5), (x + s * 0.5, y - s * 0.6)], fill=col, width=int(s * 0.22), joint="curve")


def asteroid(d, x, y, r):
    d.polygon([(x - r * 0.7, y - r * 0.7), (x - r * 3.2, y - r * 3.0), (x - r * 0.2, y - r * 1.0)], fill=(255, 150, 40, 200))
    d.ellipse([x - r, y - r, x + r, y + r], fill=(120, 100, 90), outline=OL, width=8)
    for dx, dy in [(-0.3, -0.2), (0.35, 0.25), (0.1, -0.45)]:
        d.ellipse([x + dx * r - r * 0.18, y + dy * r - r * 0.18, x + dx * r + r * 0.18, y + dy * r + r * 0.18], fill=(90, 75, 70))


def poof(d, x, y, r):
    for dx, dy, k in [(-0.6, 0, 0.7), (0.6, 0, 0.7), (0, -0.4, 0.9), (0, 0.3, 0.8)]:
        d.ellipse([x + dx * r - r * k, y + dy * r - r * k, x + dx * r + r * k, y + dy * r + r * k], fill=(210, 200, 190), outline=OL, width=6)


def art_chicken(cy=1180, s=200, mode="hero"):
    def f(fr, d, lt, t):
        p = ease_out_back((lt - 0.1) / 0.45)
        if mode == "hero":
            p = 1.0  # frame 0 must already show the subject
        if p <= 0: return
        y = cy + (1 - p) * 250
        if mode == "hero":
            sh = Image.new("RGBA", fr.size, (0, 0, 0, 0))
            trex(ImageDraw.Draw(sh), W / 2 - 60, y - 40, 300, fill=SHADOW, outline=None, roar=True)
            fr.alpha_composite(sh)
            chicken(d, W / 2 - 90, y + 170, 200, t, face=1, roar=True)
        elif mode == "kitchen":
            chicken(d, W / 2 - 170, y + 120, 180 * p, t, face=1)
            dx, dy = W / 2 + 220, y + 200
            d.ellipse([dx - 200, dy - 70, dx + 200, dy + 70], fill=(245, 245, 250), outline=OL, width=8)
            d.ellipse([dx - 140, dy - 45, dx + 140, dy + 45], outline=(200, 205, 215), width=5)
            wishbone(d, dx, dy - 25, 110 * p)
            if lt > 0.7:
                label(d, dx, dy - 230, "?", 170, YELLOW)
            label(d, W / 2 - 170, y - 230, "CHICKEN", 90, YELLOW)
        elif mode == "equal":
            chicken(d, W / 2 - 250, y + 160, 130 * p, t, face=1)
            trex(d, W / 2 + 160, y + 150, 150 * p, face=-1)
            label(d, W / 2 - 40, y + 120, "=", 170, WHITE)
            if lt > 0.3:
                label(d, W / 2 - 10, y - 170, "LIKE", 120, WHITE)
                if lt > 0.9:
                    d.line([(W / 2 - 150, y - 120), (W / 2 + 130, y - 220)], fill=OL, width=30)
                    d.line([(W / 2 - 150, y - 120), (W / 2 + 130, y - 220)], fill=RED, width=18)
        elif mode == "branch":
            bx0, by0 = W / 2 - 380, y + 330
            d.line([(bx0, by0), (W / 2 + 320, y - 120)], fill=(110, 70, 40), width=40)
            d.line([(W / 2 - 30, y + 105), (W / 2 - 160, y - 140)], fill=(110, 70, 40), width=26)
            trex(d, W / 2 + 120, y - 10, 120 * p, face=1)
            chicken(d, W / 2 - 220, y - 190, 85 * p, t, face=1)
            label(d, W / 2 + 120, y - 300, "SAME BRANCH", 84, YELLOW)
        elif mode == "asteroid":
            k = min(1.0, max(0.0, lt / 0.8))
            if k < 1:
                asteroid(d, W / 2 + 380 - 380 * k, y - 380 + 380 * k, 90)
                trex(d, W / 2 - 220, y + 150, 120, face=1)
                trex(d, W / 2 + 230, y + 170, 110, face=-1)
            else:
                fade = max(0, int(150 * (1 - (lt - 0.8) / 1.2)))
                if fade > 0:
                    gh = Image.new("RGBA", fr.size, (0, 0, 0, 0))
                    trex(ImageDraw.Draw(gh), W / 2 - 160, y + 60, 160, face=1, fill=(90, 140, 80, fade), outline=None)
                    fr.alpha_composite(gh)
                asteroid(d, W / 2 + 330, y - 380, 70)
                poof(d, W / 2 - 160, y + 140, 120)
                poof(d, W / 2 + 270, y + 160, 110)
                h = min(1.0, (lt - 0.8) / 0.6)
                chicken(d, W / 2 + 40, y + 250 - 140 * math.sin(h * math.pi), 90, t, face=1)
                label(d, W / 2, y - 260, "SMALL ONES LIVED", 76, YELLOW)
        elif mode == "road":
            ry = y + 160
            d.rectangle([0, ry - 30, W, ry + 200], fill=(70, 70, 78))
            for k in range(6):
                zx = 90 + k * 170
                d.rectangle([zx, ry + 10, zx + 90, ry + 170], fill=(240, 240, 240))
            k = min(1.0, lt / 2.5)
            chicken(d, 170 + 560 * k, y - 60, 150, t, face=1, step=lt)
        elif mode == "wishbone":
            spot = chicken(d, W / 2 - 290, y + 100, 140 * p, t, face=1, xray=True)
            if lt > 0.3:
                wishbone(d, spot[0] + 50, spot[1], 90 * min(1, (lt - 0.3) / 0.3))
            if lt > 1.0:
                c = trex(d, W / 2 + 260, y + 150, 115, face=-1, fill=(30, 40, 70), outline=(160, 220, 255))
                wishbone(d, c[0], c[1] - 10, 70)
                label(d, W / 2 + 200, y - 250, "T-REX TOO", 84, YELLOW)
            label(d, W / 2 - 290, y - 160, "WISHBONE", 84, YELLOW)
        elif mode == "quiz":
            chicken(d, W / 2 - 250, y + 160, 140 * p, t, face=1)
            trex(d, W / 2 + 170, y + 130, 140 * p, face=-1)
            label(d, W / 2 - 250, y - 110, "CHICKEN", 76, YELLOW)
            label(d, W / 2 + 170, y - 160, "T-REX", 76, YELLOW)
            label(d, W / 2 - 30, y + 80, "VS", 100, WHITE)
    return f
