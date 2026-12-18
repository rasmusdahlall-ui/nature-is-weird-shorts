"""Reindeer sticker illustration (front view): brown head, cream muzzle, big dark nose, branching antlers, pale neck ruff.
Eyes can be gold (summer), blue (winter) or split gold|blue (tease). Generic Santa-style hat only (no characters).
Modes: hero (girl reindeer + hat, split eyes), eyes (head close-up, eye glint), pair (BOY + GIRL, both antlered),
drop (boy's antlers fall off), team (row of antlered girls + 'GIRL POWER'), summer (gold eye, sun, tundra),
winter (blue eye, wide pupil, moon), dark (finds lichen in snow, red bulb nose pops off), quiz (split eye GOLD | BLUE).
Used in #17 (2026-12-19 batch). Own work, drawn in code."""
import math
from engine import *

FUR, FUR2, CREAM, RUFF, ANT, OL = (150, 98, 62), (112, 70, 42), (236, 214, 180), (240, 232, 214), (214, 190, 150), (0, 0, 0)
NOSE = (40, 30, 30)
GOLD, BLUE = (240, 182, 40), (60, 140, 235)
RED, HATW = (205, 40, 50), (250, 250, 250)
LICHEN = (190, 220, 150)


def antler(d, x, y, s, side, scale=1.0):
    """one antler rooted at (x, y), branching outward/up. side = -1 left, 1 right."""
    s = s * scale
    w = max(1, int(s * 0.12))
    main = [(x, y), (x + side * s * 0.25, y - s * 0.45), (x + side * s * 0.55, y - s * 0.8), (x + side * s * 0.7, y - s * 1.2)]
    tines = [((x + side * s * 0.25, y - s * 0.45), (x + side * s * 0.05, y - s * 0.8)),
             ((x + side * s * 0.55, y - s * 0.8), (x + side * s * 0.35, y - s * 1.15)),
             ((x + side * s * 0.55, y - s * 0.8), (x + side * s * 0.95, y - s * 0.9)),
             ((x + side * s * 0.12, y - s * 0.2), (x - side * s * 0.05, y - s * 0.38))]
    for col, ww in ((OL, w + 10), (ANT, w)):
        d.line(main, fill=col, width=ww, joint="curve")
        for a, b in tines:
            d.line([a, b], fill=col, width=ww)
    for px, py in [main[-1]] + [b for _, b in tines]:
        d.ellipse([px - w * 0.5, py - w * 0.5, px + w * 0.5, py + w * 0.5], fill=ANT)


def eye(d, ex, ey, er, kind="gold", pupil=0.3, t=0):
    d.ellipse([ex - er, ey - er, ex + er, ey + er], fill=WHITE, outline=OL, width=6)
    ir = er * 0.78
    if kind == "split":
        d.pieslice([ex - ir, ey - ir, ex + ir, ey + ir], 90, 270, fill=GOLD)
        d.pieslice([ex - ir, ey - ir, ex + ir, ey + ir], 270, 450, fill=BLUE)
    else:
        d.ellipse([ex - ir, ey - ir, ex + ir, ey + ir], fill=GOLD if kind == "gold" else BLUE)
    pr = ir * pupil
    d.ellipse([ex - pr, ey - pr, ex + pr, ey + pr], fill=(10, 10, 10))
    g = 0.5 + 0.5 * math.sin(t * 3)
    d.ellipse([ex - ir * 0.55, ey - ir * 0.6, ex - ir * 0.2, ey - ir * 0.25], fill=WHITE)
    if g > 0.8:
        d.ellipse([ex + ir * 0.25, ey + ir * 0.2, ex + ir * 0.4, ey + ir * 0.35], fill=WHITE)


def head(d, cx, cy, r, t=0, eyes="gold", antlers=True, hat=False, nose=NOSE, pupil=0.3, ant_scale=1.0, girl=False):
    if antlers:
        for side in (-1, 1):
            antler(d, cx + side * r * 0.35, cy - r * 0.75, r * 1.25, side, ant_scale * (0.82 if girl else 1.0))
    # ears
    for side in (-1, 1):
        ex = cx + side * r * 0.95
        d.ellipse([ex - r * 0.42, cy - r * 0.62, ex + r * 0.42, cy - r * 0.32], fill=FUR, outline=OL, width=7)
        d.ellipse([ex - r * 0.26, cy - r * 0.55, ex + r * 0.26, cy - r * 0.39], fill=(230, 160, 150))
    # head (long face)
    d.ellipse([cx - r * 0.75, cy - r * 0.9, cx + r * 0.75, cy + r * 0.55], fill=FUR, outline=OL, width=8)
    d.rounded_rectangle([cx - r * 0.5, cy - r * 0.1, cx + r * 0.5, cy + r * 0.95], radius=int(r * 0.4), fill=CREAM, outline=OL, width=8)
    # nose
    d.ellipse([cx - r * 0.3, cy + r * 0.35, cx + r * 0.3, cy + r * 0.72], fill=nose, outline=OL, width=6)
    d.ellipse([cx - r * 0.15, cy + r * 0.4, cx - r * 0.02, cy + r * 0.5], fill=(255, 255, 255, 160))
    # smile
    d.arc([cx - r * 0.2, cy + r * 0.62, cx + r * 0.2, cy + r * 0.88], 20, 160, fill=OL, width=6)
    # eyes
    blink = 2.6 < (t % 4.1) < 2.72
    for side in (-1, 1):
        ex, ey, er = cx + side * r * 0.4, cy - r * 0.3, r * 0.24
        if blink:
            d.arc([ex - er, ey - er * 0.5, ex + er, ey + er * 0.5], 200, 340, fill=OL, width=max(1, int(r * 0.06)))
        else:
            eye(d, ex, ey, er, eyes, pupil, t)
        if girl:  # lashes
            for k in (-1, 0, 1):
                d.line([(ex + k * er * 0.5, ey - er * 0.95), (ex + k * er * 0.75, ey - er * 1.35)], fill=OL, width=5)
    if hat:
        hx, hy = cx + r * 0.1, cy - r * 0.85
        d.polygon([(hx - r * 0.55, hy), (hx + r * 0.55, hy), (hx + r * 0.95, hy - r * 0.75)], fill=RED, outline=OL)
        d.ellipse([hx + r * 0.82, hy - r * 0.9, hx + r * 1.12, hy - r * 0.6], fill=HATW, outline=OL, width=5)
        d.rounded_rectangle([hx - r * 0.65, hy - r * 0.14, hx + r * 0.65, hy + r * 0.14], radius=int(r * 0.14), fill=HATW, outline=OL, width=6)


def deer(d, cx, cy, s, t=0, **kw):
    """body centre (cx, cy); head above. spans ~cy-1.9s (antler tips) .. cy+0.9s"""
    for side in (-1, 1):  # legs
        lx = cx + side * s * 0.28
        d.rounded_rectangle([lx - s * 0.1, cy + s * 0.3, lx + s * 0.1, cy + s * 0.9], radius=int(s * 0.08), fill=FUR2, outline=OL, width=6)
        d.ellipse([lx - s * 0.13, cy + s * 0.8, lx + s * 0.13, cy + s * 0.95], fill=(60, 40, 30), outline=OL, width=5)
    d.ellipse([cx - s * 0.6, cy - s * 0.45, cx + s * 0.6, cy + s * 0.6], fill=FUR, outline=OL, width=8)
    d.ellipse([cx - s * 0.4, cy - s * 0.6, cx + s * 0.4, cy + s * 0.05], fill=RUFF, outline=OL, width=7)  # neck ruff
    head(d, cx, cy - s * 0.85, s * 0.62, t, **kw)


def label(d, x, y, txt, size=60, col=WHITE):
    d.text((x, y), txt, font=font(ANTON, max(1, int(size))), anchor="mm", fill=col, stroke_width=7, stroke_fill=OL)


def art_reindeer(cy=1200, s=330, mode="hero"):
    def f(fr, d, lt, t):
        p = ease_out_back((lt - 0.1) / 0.45)
        if mode == "hero":
            p = 1.0  # frame 0 must already show the reindeer
        if p <= 0: return
        y = cy + (1 - p) * 250
        if mode == "hero":
            deer(d, W / 2, y + 60, s, t, eyes="split", hat=True, girl=True)
            if lt > 3.0:
                q = ease_out_back((lt - 3.0) / 0.35)
                label(d, W / 2 + 330, y - 230, "?!", max(1, 110 * q), YELLOW)
        elif mode == "eyes":
            head(d, W / 2, y - 40, s * 0.95 * p, t, eyes="split", girl=True, ant_scale=0.8, pupil=0.3 + 0.15 * math.sin(t * 2))
            if lt > 0.6:
                label(d, W / 2, y + s * 1.05, "?!", 120, YELLOW)
        elif mode == "pair":
            deer(d, W / 2 - 240, y + 120, s * 0.62 * p, t, eyes="gold")
            deer(d, W / 2 + 240, y + 120, s * 0.62 * p, t, eyes="gold", girl=True)
            if lt > 0.3: label(d, W / 2 - 240, y + s * 0.85, "BOY")
            if lt > 1.0: label(d, W / 2 + 240, y + s * 0.85, "GIRL")
            if lt > 2.0: label(d, W / 2, y - s * 0.2, "BOTH!", 90, YELLOW)
        elif mode == "drop":
            k = max(0.0, min(1.0, (lt - 0.9) / 0.5))
            deer(d, W / 2, y + 80, s * 0.8 * p, t, eyes="gold", antlers=(k == 0))
            if k > 0:  # antlers fall
                hy = y + 80 - s * 0.8 * 0.85
                r = s * 0.8 * 0.62
                fall = ease_out(k) * 560
                for side in (-1, 1):
                    antler(d, W / 2 + side * (r * 0.35 + k * 120), hy - r * 0.75 + fall, r * 1.25, side)
                label(d, W / 2 + 280, y - s * 1.0, "CLUNK!", 80, YELLOW)
                label(d, W / 2 - 280, y - s * 0.9, "oops", 60)
        elif mode == "team":
            for k in range(4):
                x = 190 + k * 235
                deer(d, x, y + 160 + (k % 2) * 30, s * 0.38 * p, t + k, eyes="gold", girl=True)
            if lt > 1.0:
                q = ease_out_back((lt - 1.0) / 0.35)
                label(d, W / 2, y - s * 0.95, "GIRL POWER", max(1, 110 * q), YELLOW)
        elif mode == "summer":
            d.ellipse([W - 260, y - 560, W - 90, y - 390], fill=(255, 220, 80), outline=OL, width=7)
            d.rounded_rectangle([60, y + 380, W - 60, y + 450], radius=35, fill=(120, 190, 90), outline=OL, width=7)
            eye(d, W / 2, y - 60, s * 0.95 * p, "gold", 0.22, t)
            label(d, W / 2, y + 320, "SUMMER SHINE", 76, GOLD)
        elif mode == "winter":
            d.ellipse([80, y - 560, 230, y - 410], fill=(235, 240, 255), outline=OL, width=7)
            d.ellipse([120, y - 575, 270, y - 425], fill=(24, 30, 70))  # crescent
            wide = 0.22 + 0.5 * min(1.0, lt / 1.6)
            kind = "gold" if lt < 1.4 else "blue"
            eye(d, W / 2, y - 60, s * 0.95 * p, kind, wide, t)
            label(d, W / 2, y + 320, "WINTER SHINE", 76, BLUE if kind == "blue" else WHITE)
        elif mode == "mirror":
            eye(d, W / 2, y - 60, s * 0.95 * p, "blue", 0.62, t)
            if lt > 0.5:
                label(d, W / 2, y + 320, "PUPILS WIDE OPEN", 70, WHITE)
            if lt > 1.8:
                q = ease_out_back((lt - 1.8) / 0.35)
                label(d, W / 2 + 250, y - 420, "MIRROR = BLUE", max(1, 66 * q), BLUE)
        elif mode == "dark":
            d.rounded_rectangle([60, y + 330, W - 60, y + 430], radius=40, fill=(230, 238, 250), outline=OL, width=7)
            for k in range(3):  # lichen tufts in the snow
                lx = W / 2 + 180 + k * 70
                d.ellipse([lx - 40, y + 300, lx + 40, y + 350], fill=LICHEN, outline=OL, width=5)
            bulb = lt > 1.6
            deer(d, W / 2 - 150, y + 40, s * 0.7 * p, t, eyes="blue", pupil=0.6, girl=True, nose=(RED if not bulb else NOSE))
            if bulb:  # the red bulb pops off
                k = min(1.0, (lt - 1.6) / 0.6)
                bx, by = W / 2 - 150 + k * 380, y - 300 - math.sin(k * math.pi) * 260
                d.ellipse([bx - 40, by - 40, bx + 40, by + 40], fill=RED, outline=OL, width=6)
                if k >= 1:
                    label(d, W / 2 + 230, y - 470, "NOT NEEDED", 64, YELLOW)
        elif mode == "quiz":
            ex, ey, er = W / 2, y - 60, s * 0.9 * p
            for side, kind, txt in ((-1, "gold", "GOLD"), (1, "blue", "BLUE")):
                x = W / 2 + side * 225
                eye(d, x, ey, er * 0.6, kind, 0.3 if kind == "gold" else 0.55, t)
                label(d, x, ey + er * 0.85, txt, 90, GOLD if kind == "gold" else BLUE)
            label(d, W / 2, ey, "or", 70)
    return f


if __name__ == "__main__":
    ims = []
    for nm in ("hero", "eyes", "pair", "drop", "team", "summer", "winter", "dark", "quiz"):
        fr = Image.new("RGBA", (W, H), (24, 30, 70, 255)); d = ImageDraw.Draw(fr)
        art_reindeer(mode=nm)(fr, d, 2.4, 0.4)
        ims.append(fr.convert("RGB").resize((270, 480)))
    sh = Image.new("RGB", (270 * len(ims), 480))
    for i, im in enumerate(ims): sh.paste(im, (i * 270, 0))
    sh.save("/tmp/claude-0/reindeer_art.jpg")
