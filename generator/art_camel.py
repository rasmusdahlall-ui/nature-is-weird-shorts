"""Dromedary camel sticker illustration (side view, facing left): sandy body, one big hump, long curved neck,
droopy lips, long-lashed eye, knobby knees. Poses: stand, drink (head down to a pool).
Modes: hero, nowater, fat, droop, drink, cells (round blood cell bursting vs oval camel cell swelling), quiz.
Used in #14 (2026-12-15 batch). Own work, drawn in code."""
import math
from engine import *

FUR, FUR2, HUMP_FAT, OL = (214, 160, 92), (182, 128, 66), (255, 226, 120), (0, 0, 0)
LIP, WATER, WATER2, RED = (196, 140, 90), (80, 170, 235), (40, 120, 200), (220, 50, 60)


def tube(d, pts, w, col):
    ow = w + 14
    d.line(pts, fill=OL, width=int(ow), joint="curve")
    for x, y in (pts[0], pts[-1]):
        d.ellipse([x - ow / 2, y - ow / 2, x + ow / 2, y + ow / 2], fill=OL)
    d.line(pts, fill=col, width=int(w), joint="curve")
    for x, y in (pts[0], pts[-1]):
        d.ellipse([x - w / 2, y - w / 2, x + w / 2, y + w / 2], fill=col)


def head(d, x, y, s, t=0, down=False):
    """x, y = centre of skull; snout points left"""
    hw, hh = s * 0.22, s * 0.15
    # ear
    d.ellipse([x + hw * 0.3, y - hh * 1.5, x + hw * 0.75, y - hh * 0.6], fill=FUR2, outline=OL, width=6)
    # skull + long snout
    d.ellipse([x - hw, y - hh, x + hw, y + hh], fill=FUR, outline=OL, width=7)
    d.rounded_rectangle([x - hw * 2.0, y - hh * 0.55, x - hw * 0.2, y + hh * 0.85], radius=int(hh * 0.6), fill=FUR, outline=OL, width=7)
    d.ellipse([x - hw * 0.95, y - hh * 0.75, x + hw * 0.6, y + hh * 0.8], fill=FUR)
    # droopy lips + nostril
    chew = math.sin(t * 6) * hh * 0.08
    d.ellipse([x - hw * 2.1, y + hh * 0.35 + chew, x - hw * 1.2, y + hh * 1.05 + chew], fill=LIP, outline=OL, width=6)
    d.line([(x - hw * 1.85, y - hh * 0.15), (x - hw * 1.65, y - hh * 0.05)], fill=OL, width=6)
    # eye with heavy lashes
    ex, ey, er = x - hw * 0.15, y - hh * 0.25, hh * 0.38
    blink = 2.0 < (t % 3.4) < 2.12
    if blink:
        d.line([(ex - er, ey), (ex + er, ey)], fill=OL, width=7)
    else:
        d.ellipse([ex - er, ey - er, ex + er, ey + er], fill=(255, 255, 255), outline=OL, width=5)
        pr = er * 0.6
        d.ellipse([ex - pr - er * 0.15, ey - pr, ex + pr - er * 0.15, ey + pr], fill=(40, 25, 15))
        d.ellipse([ex - er * 0.45, ey - er * 0.5, ex - er * 0.15, ey - er * 0.2], fill=(255, 255, 255))
    for k in range(4):
        a = -math.pi / 2 - 0.55 + 0.37 * k
        d.line([(ex + math.cos(a) * er, ey + math.sin(a) * er), (ex + math.cos(a) * er * 1.6, ey + math.sin(a) * er * 1.6)], fill=OL, width=5)


def hump(d, cx, cy, s, kind="full", t=0):
    col = HUMP_FAT if kind == "fat" else FUR
    hx, hy = cx + s * 0.05, cy - s * 0.32
    if kind == "droop":
        # sagging, floppy hump that flops over to one side
        wob = math.sin(t * 3) * s * 0.03
        pts = [(hx - s * 0.36, hy + s * 0.3), (hx - s * 0.26, hy - s * 0.12), (hx + s * 0.02, hy - s * 0.2 + wob),
               (hx + s * 0.3 + wob, hy - s * 0.02), (hx + s * 0.52 + wob, hy + s * 0.28), (hx + s * 0.44, hy + s * 0.36)]
        d.polygon(pts, fill=FUR2, outline=OL, width=8)
        return
    d.ellipse([hx - s * 0.44, hy - s * 0.42, hx + s * 0.44, hy + s * 0.35], fill=col, outline=OL, width=8)
    if kind == "fat":
        for k in range(5):  # fat globules
            gx = hx - s * 0.2 + (k % 3) * s * 0.18; gy = hy - s * 0.12 + (k // 3) * s * 0.16
            d.ellipse([gx - s * 0.05, gy - s * 0.05, gx + s * 0.05, gy + s * 0.05], fill=(255, 245, 190), outline=(200, 160, 60), width=4)


def camel(d, cx, cy, s, t=0, pose="stand", hump_kind="full"):
    """cx, cy = body centre; camel spans ~cx-1.3s..cx+0.75s, cy-1.0s..cy+1.3s"""
    hump(d, cx, cy, s, hump_kind, t)
    # legs (back ones darker), knobby knees
    for k, lx in enumerate((-0.42, 0.42, -0.25, 0.28)):
        col = FUR2 if k < 2 else FUR
        sw = math.sin(t * 2 + k) * s * 0.01
        top = (cx + lx * s, cy + s * 0.15)
        knee = (cx + lx * s + sw, cy + s * 0.75)
        foot = (cx + lx * s, cy + s * 1.25)
        tube(d, [top, knee, foot], s * 0.1, col)
        d.ellipse([knee[0] - s * 0.075, knee[1] - s * 0.06, knee[0] + s * 0.075, knee[1] + s * 0.06], fill=col, outline=OL, width=5)
        d.ellipse([foot[0] - s * 0.12, foot[1] - s * 0.04, foot[0] + s * 0.1, foot[1] + s * 0.07], fill=FUR2, outline=OL, width=5)
    # body
    d.ellipse([cx - s * 0.68, cy - s * 0.32, cx + s * 0.68, cy + s * 0.32], fill=FUR, outline=OL, width=8)
    # tail
    d.line([(cx + s * 0.64, cy - s * 0.1), (cx + s * 0.76, cy + s * 0.3)], fill=OL, width=12)
    d.ellipse([cx + s * 0.7, cy + s * 0.25, cx + s * 0.84, cy + s * 0.42], fill=FUR2, outline=OL, width=5)
    if pose == "drink":
        neck = [(cx - s * 0.55, cy - s * 0.05), (cx - s * 0.85, cy + s * 0.25), (cx - s * 0.95, cy + s * 0.75)]
        tube(d, neck, s * 0.2, FUR)
        head(d, cx - s * 0.92, cy + s * 0.88, s, t, down=True)
        return
    bob = math.sin(t * 1.5) * s * 0.03
    neck = [(cx - s * 0.55, cy - s * 0.05), (cx - s * 0.9, cy - s * 0.3), (cx - s * 0.92, cy - s * 0.75 + bob)]
    tube(d, neck, s * 0.2, FUR)
    head(d, cx - s * 0.88, cy - s * 0.85 + bob, s, t)


def drop(dr, cx, cy, s, col=WATER):
    dr.polygon([(cx, cy - s * 1.3), (cx - s * 0.75, cy), (cx + s * 0.75, cy)], fill=col, outline=OL)
    dr.ellipse([cx - s * 0.8, cy - s * 0.7, cx + s * 0.8, cy + s * 0.8], fill=col, outline=OL, width=7)
    dr.polygon([(cx, cy - s * 1.25), (cx - s * 0.7, cy - s * 0.1), (cx + s * 0.7, cy - s * 0.1)], fill=col)
    dr.line([(cx, cy - s * 1.3), (cx - s * 0.72, cy - s * 0.15)], fill=OL, width=7)
    dr.line([(cx, cy - s * 1.3), (cx + s * 0.72, cy - s * 0.15)], fill=OL, width=7)
    dr.ellipse([cx - s * 0.45, cy - s * 0.3, cx - s * 0.2, cy - s * 0.05], fill=(220, 240, 255))


def cell(d, cx, cy, rx, ry, col=(225, 45, 60)):
    d.ellipse([cx - rx, cy - ry, cx + rx, cy + ry], fill=col, outline=OL, width=7)
    d.ellipse([cx - rx * 0.55, cy - ry * 0.5, cx + rx * 0.55, cy + ry * 0.5], fill=(180, 25, 40))


def art_camel(cy=1150, s=300, mode="hero"):
    def f(fr, d, lt, t):
        p = ease_out_back((lt - 0.1) / 0.45)
        if p <= 0: return
        y = cy + (1 - p) * 250
        cx = W / 2 + 0.3 * s
        if mode == "hero":
            camel(d, cx, y, s * p, t)
        elif mode == "nowater":
            camel(d, cx + 40, y + 40, s * 0.85 * p, t)
            drop(d, W / 2 + 330, y - 300, 85 * p)
            cross(d, W / 2 + 400, y - 230, 45 * p)
        elif mode == "fat":
            camel(d, cx, y, s * p, t, hump_kind="fat")
            fb = font(ANTON, max(1, int(80 * p)))
            d.text((cx + s * 0.05 * p, y - s * 0.75 * p), "FAT", font=fb, anchor="mm", fill=YELLOW, stroke_width=7, stroke_fill=OL)
        elif mode == "droop":
            camel(d, cx, y, s * p, t, hump_kind="droop")
        elif mode == "drink":
            hxx, hyy = cx + 40 - 0.92 * 0.9 * s * p, y - 30 + 0.88 * 0.9 * s * p
            py = hyy + 45 * p
            d.ellipse([hxx - s * 0.85 * p, py - s * 0.18 * p, hxx + s * 0.5 * p, py + s * 0.2 * p], fill=WATER, outline=OL, width=8)
            camel(d, cx + 40, y - 30, s * 0.9 * p, t, pose="drink")
            for k in range(4):  # gulp bubbles rising
                by = py - ((t * 160 + k * 70) % 260)
                bx = hxx - s * 0.45 * p + 18 * math.sin(t * 4 + k)
                d.ellipse([bx - 14, by - 14, bx + 14, by + 14], outline=(255, 255, 255), width=5)
        elif mode == "cells":
            fb = font(POP, 54)
            # left: round cell that cracks
            hx, hy = W / 2 - 250, y - 120
            cell(d, hx, hy, 140 * p, 140 * p)
            for k in range(6):
                a = k * math.pi / 3 + 0.3
                d.line([(hx + math.cos(a) * 100 * p, hy + math.sin(a) * 100 * p), (hx + math.cos(a) * 190 * p, hy + math.sin(a) * 190 * p)], fill=YELLOW, width=10)
            cross(d, hx, hy + 260, 55 * p)
            d.text((hx, hy + 370), "NORMAL", font=fb, anchor="mm", fill=(255, 255, 255), stroke_width=6, stroke_fill=OL)
            # right: oval camel cell swelling to ~double and back
            sw = 1 + 0.45 * (0.5 + 0.5 * math.sin(lt * 2.4 - 1.5))
            cx2 = W / 2 + 240
            cell(d, cx2, hy, 105 * sw * p, 62 * sw * p)
            check(d, cx2, hy + 260, 55 * p)
            d.text((cx2, hy + 370), "CAMEL", font=fb, anchor="mm", fill=(255, 255, 255), stroke_width=6, stroke_fill=OL)
        elif mode == "quiz":
            camel(d, cx - 20, y, s * 0.95 * p, t)
            q = font(ANTON, max(1, int(220 * p)))
            d.text((W / 2 + 230, y - 560), "?", font=q, fill=YELLOW, stroke_width=10, stroke_fill=OL)
    return f


if __name__ == "__main__":
    ims = []
    for nm in ("hero", "nowater", "fat", "droop", "drink", "cells", "quiz"):
        fr = Image.new("RGBA", (W, H), (70, 40, 90, 255)); d = ImageDraw.Draw(fr)
        art_camel(mode=nm)(fr, d, 1.8, 0.4)
        ims.append(fr.convert("RGB").resize((270, 480)))
    sh = Image.new("RGB", (270 * len(ims), 480))
    for i, im in enumerate(ims): sh.paste(im, (i * 270, 0))
    sh.save("/tmp/claude-0/camel_art.jpg")
