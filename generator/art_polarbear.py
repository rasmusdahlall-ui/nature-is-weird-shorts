"""Polar bear sticker illustrations (own design, drawn in code; generic bear, no brand look-alike).
Polar bear: side-on cream-white bear, long neck, small round ears, black nose/eye, chunky paws, on an ice floe.
Modes: hero (bear + magnifier showing black skin under clear hairs + struck-out WHITE tag), science (bear holds a
'SCIENCE FACT' card that gets a WRONG stamp), skin (fur parts like a curtain -> black skin, tiny sunglasses),
hair (one giant see-through hollow hair, like a straw), light (light rays zig-zag inside the hair and leave white),
beam (sun beam travels down a hair, stops halfway, big X), green (same bear tinted green in a warm zoo pool),
quiz (split: black skin card vs green bear, SKIN / GREEN signs).
Used in #24 (2026-12-27 batch)."""
import math
from engine import *

OL = (0, 0, 0)
FUR, FUR2 = (246, 244, 232), (214, 216, 206)
GFUR, GFUR2 = (170, 214, 140), (130, 182, 104)
SKIN = (30, 30, 36)
ICE, ICE2, SEA = (220, 244, 255), (170, 214, 236), (30, 70, 90)
REDX = (230, 40, 50)


def label(d, x, y, txt, size=60, col=WHITE, sw=7):
    d.text((x, y), txt, font=font(ANTON, max(1, int(size))), anchor="mm", fill=col, stroke_width=sw, stroke_fill=OL)


def bear(d, cx, cy, s, t=0, green=False, shades=False, look=1):
    """side-on polar bear facing right, body centre (cx, cy), s ~ body half-length."""
    f1, f2 = (GFUR, GFUR2) if green else (FUR, FUR2)
    lw = max(4, int(s * 0.03))
    breathe = 1 + 0.015 * math.sin(t * 2.0)
    # legs (back pair darker)
    for k, lx in enumerate((-0.62, 0.48)):
        x = cx + lx * s
        d.rounded_rectangle([x - s * 0.16, cy + s * 0.05, x + s * 0.12, cy + s * 0.74], radius=int(s * 0.1), fill=f2, outline=OL, width=lw)
    for k, lx in enumerate((-0.42, 0.68)):
        x = cx + lx * s
        d.rounded_rectangle([x - s * 0.16, cy + s * 0.1, x + s * 0.14, cy + s * 0.78], radius=int(s * 0.1), fill=f1, outline=OL, width=lw)
        for c in range(3):  # claws
            d.line([(x - s * 0.1 + c * s * 0.09, cy + s * 0.76), (x - s * 0.08 + c * s * 0.09, cy + s * 0.82)], fill=OL, width=max(2, lw // 2))
    # body
    d.ellipse([cx - s, cy - s * 0.44 * breathe, cx + s * 0.95, cy + s * 0.42], fill=f1, outline=OL, width=lw)
    d.ellipse([cx + s * 0.05, cy - s * 0.56, cx + s * 0.75, cy - s * 0.05], fill=f1, outline=OL, width=lw)
    d.ellipse([cx - s * 0.6, cy - s * 0.4, cx + s * 0.7, cy + s * 0.3], fill=f1)
    d.ellipse([cx - s * 1.08, cy - s * 0.2, cx - s * 0.88, cy], fill=f1, outline=OL, width=lw)  # tail
    # neck + head
    hx, hy = cx + s * 1.05, cy - s * 0.42 + s * 0.02 * math.sin(t * 1.6)
    d.polygon([(cx + s * 0.55, cy - s * 0.42), (hx - s * 0.1, hy - s * 0.2), (hx + s * 0.05, hy + s * 0.22), (cx + s * 0.75, cy + s * 0.15)], fill=f1)
    d.line([(cx + s * 0.55, cy - s * 0.44), (hx - s * 0.1, hy - s * 0.2)], fill=OL, width=lw)
    d.line([(hx + s * 0.05, hy + s * 0.22), (cx + s * 0.8, cy + s * 0.12)], fill=OL, width=lw)
    d.ellipse([hx - s * 0.3, hy - s * 0.26, hx + s * 0.22, hy + s * 0.24], fill=f1, outline=OL, width=lw)
    d.ellipse([hx + s * 0.05, hy - s * 0.1, hx + s * 0.48, hy + s * 0.2], fill=f1, outline=OL, width=lw)  # snout
    for ex in (-0.22, -0.06):  # ears
        d.ellipse([hx + ex * s - s * 0.08, hy - s * 0.32, hx + ex * s + s * 0.08, hy - s * 0.16], fill=f1, outline=OL, width=lw)
    d.ellipse([hx + s * 0.38, hy - s * 0.06, hx + s * 0.52, hy + s * 0.06], fill=SKIN, outline=OL, width=3)  # nose
    d.arc([hx + s * 0.22, hy + s * 0.02, hx + s * 0.42, hy + s * 0.18], 20, 140, fill=OL, width=max(3, lw // 2))
    ex, ey, er = hx + s * 0.04, hy - s * 0.06, s * 0.055
    if shades:
        d.rounded_rectangle([ex - s * 0.12, ey - s * 0.06, ex + s * 0.14, ey + s * 0.07], radius=int(s * 0.04), fill=(20, 20, 24), outline=OL, width=3)
        d.line([(ex - s * 0.12, ey - s * 0.02), (ex - s * 0.26, ey - s * 0.06)], fill=OL, width=max(3, lw // 2))
        d.line([(ex - s * 0.06, ey - s * 0.03), (ex, ey - s * 0.04)], fill=WHITE, width=3)
    else:
        blink = 2.1 < (t % 3.4) < 2.24
        if blink:
            d.line([(ex - er, ey), (ex + er, ey)], fill=OL, width=4)
        else:
            d.ellipse([ex - er, ey - er, ex + er, ey + er], fill=SKIN)
            d.ellipse([ex - er * 0.2 + er * 0.3 * look, ey - er * 0.6, ex + er * 0.3 + er * 0.3 * look, ey - er * 0.1], fill=WHITE)
    # fur tufts
    for k in range(5):
        x = cx - s * 0.6 + k * s * 0.3
        d.arc([x - s * 0.08, cy + s * 0.32, x + s * 0.08, cy + s * 0.5], 20, 160, fill=f2, width=max(3, lw // 2))


def floe(d, cx, cy, w):
    d.polygon([(cx - w, cy), (cx - w * 0.85, cy - 40), (cx + w * 0.9, cy - 40), (cx + w, cy), (cx + w * 0.8, cy + 70), (cx - w * 0.9, cy + 70)], fill=ICE, outline=OL)
    d.line([(cx - w, cy), (cx + w, cy)], fill=ICE2, width=10)
    for k in range(3):
        x = cx - w * 0.6 + k * w * 0.6
        d.arc([x - 60, cy + 90, x + 60, cy + 130], 0, 180, fill=(150, 210, 230), width=6)


def hair(d, x0, y0, x1, y1, wd, fill_alpha=70):
    """see-through hollow hair from (x0,y0) to (x1,y1), width wd."""
    d.line([(x0, y0), (x1, y1)], fill=OL, width=int(wd + 16))
    d.line([(x0, y0), (x1, y1)], fill=(235, 250, 255), width=int(wd))
    d.line([(x0, y0), (x1, y1)], fill=(120, 170, 190), width=max(2, int(wd * 0.42)))  # hollow core
    d.line([(x0, y0), (x1, y1)], fill=(200, 235, 250), width=max(2, int(wd * 0.3)))


def magnifier(d, x, y, r, t):
    d.line([(x + r * 0.7, y + r * 0.7), (x + r * 1.4, y + r * 1.4)], fill=OL, width=int(r * 0.32))
    d.line([(x + r * 0.7, y + r * 0.7), (x + r * 1.4, y + r * 1.4)], fill=(150, 90, 50), width=int(r * 0.2))
    d.ellipse([x - r, y - r, x + r, y + r], fill=SKIN, outline=OL, width=14)
    for k in range(6):  # clear hairs standing on black skin
        hx = x - r * 0.65 + k * r * 0.26
        hair(d, hx, y + r * 0.6, hx + r * 0.18 + 6 * math.sin(t * 2 + k), y - r * 0.55, r * 0.09)
    d.ellipse([x - r, y - r, x + r, y + r], outline=(200, 220, 230), width=8)
    d.arc([x - r * 0.75, y - r * 0.75, x - r * 0.1, y - r * 0.1], 190, 260, fill=WHITE, width=10)


def stamp(d, x, y, txt, p, size=110, col=REDX, ang=0):
    if p <= 0: return
    w = size * 0.42 * len(txt) * p + 40
    h = size * 0.75 * p + 20
    d.rounded_rectangle([x - w / 2, y - h / 2, x + w / 2, y + h / 2], radius=18, outline=col, width=14)
    label(d, x, y, txt, size * p, col, sw=5)


def sign(d, x, y, w, h, txt, col, txtcol=WHITE):
    d.line([(x, y + h * 0.5), (x, y + h * 1.4)], fill=OL, width=14)
    d.line([(x, y + h * 0.5), (x, y + h * 1.4)], fill=(170, 120, 70), width=8)
    d.rounded_rectangle([x - w / 2, y - h / 2, x + w / 2, y + h / 2], radius=16, fill=col, outline=OL, width=8)
    label(d, x, y, txt, h * 0.55, txtcol)


def art_polarbear(cy=1180, s=320, mode="hero"):
    def f(fr, d, lt, t):
        p = ease_out_back((lt - 0.1) / 0.45)
        if mode == "hero":
            p = 1.0  # frame 0 must already show the subject
        if p <= 0: return
        y = cy + (1 - p) * 250
        if mode == "hero":
            floe(d, W / 2 - 40, y + 230, 440)
            bear(d, W / 2 - 150, y + 20, 270, t)
            magnifier(d, W - 290, y - 330, 140, t)
            tx, ty = W / 2 - 250, y - 290
            d.rounded_rectangle([tx - 150, ty - 55, tx + 150, ty + 55], radius=14, fill=(200, 200, 205), outline=OL, width=7)
            label(d, tx, ty, "WHITE", 80, (90, 90, 100), sw=0)
            d.line([(tx - 170, ty + 40), (tx + 170, ty - 40)], fill=REDX, width=18)
        elif mode == "science":
            floe(d, W / 2 - 40, y + 230, 440)
            bear(d, W / 2 - 230, y + 20, 240 * p, t)
            cx0, cy0 = W / 2 + 230, y - 260
            d.rounded_rectangle([cx0 - 210, cy0 - 150, cx0 + 210, cy0 + 150], radius=20, fill=(250, 246, 225), outline=OL, width=8)
            label(d, cx0, cy0 - 85, "SCIENCE", 66, (40, 80, 140), sw=0)
            label(d, cx0, cy0 - 25, "FACT!", 66, (40, 80, 140), sw=0)
            for k in range(3):
                d.line([(cx0 - 150, cy0 + 40 + k * 32), (cx0 + 150 - k * 50, cy0 + 40 + k * 32)], fill=(160, 150, 130), width=10)
            d.line([(cx0 - 20, cy0 + 150), (W / 2 + 10, y - 40)], fill=OL, width=12)
            stamp(d, cx0, cy0 + 70, "WRONG", ease_out_back((lt - 0.8) / 0.3), 100)
        elif mode == "skin":
            # big bear head-on chest patch: fur curtains part to show black skin
            q = max(0.0, min(1.0, (lt - 0.4) / 0.8))
            bx0, bx1, by0, by1 = W / 2 - 360, W / 2 + 360, y - 380, y + 300
            d.rounded_rectangle([bx0, by0, bx1, by1], radius=60, fill=SKIN, outline=OL, width=10)
            for k in range(12):
                x = bx0 + 60 + k * 54
                d.line([(x, by0 + 40), (x + 10, by1 - 40)], fill=(55, 55, 62), width=4)
            half = (bx1 - bx0) / 2 * (1 - q * 0.82)
            for sd in (-1, 1):
                edge = W / 2 + sd * ((bx1 - bx0) / 2 - half)
                outer = bx0 if sd < 0 else bx1
                xa, xb = (outer, edge) if sd < 0 else (edge, outer)
                if xb - xa > 4:
                    d.rounded_rectangle([xa, by0, xb, by1], radius=50, fill=FUR, outline=OL, width=8)
                    for k in range(5):
                        yy = by0 + 80 + k * 120
                        d.arc([xa + 10, yy, xb - 10, yy + 60], 20, 160, fill=FUR2, width=6)
            bear(d, W / 2 + 70, by0 - 70, 110 * p, t, shades=lt > 1.0)
            if q >= 1:
                label(d, W / 2, y - 40, "GOTH", 150, (190, 120, 255))
        elif mode == "hair":
            q = min(1.0, lt / 0.8)
            hair(d, W / 2 - 420 * q, y + 260, W / 2 + 420 * q, y - 330, 130 * p)
            label(d, W / 2 - 280, y - 260, "CLEAR", 100, WHITE)
            if lt > 0.9:
                label(d, W / 2 + 260, y + 220, "HOLLOW", 100, YELLOW)
                d.line([(W / 2 + 150, y + 150), (W / 2 + 40, y + 20)], fill=YELLOW, width=12)
        elif mode == "light":
            hair(d, W / 2 - 440, y + 200, W / 2 + 440, y - 270, 150)
            q = max(0.0, min(1.0, (lt - 0.2) / 1.2))
            n = 7
            pts = []
            for k in range(n + 1):
                u = k / n
                bx = W / 2 - 440 + 880 * u
                by = y + 200 - 470 * u + (40 if k % 2 else -40)
                pts.append((bx, by))
            m = max(1, int(q * n))
            d.line([(W / 2 - 560, y - 300), pts[0]], fill=(255, 230, 120), width=10)
            for k in range(m):
                d.line([pts[k], pts[k + 1]], fill=(255, 230, 120), width=10)
            if q >= 1:
                for k in range(5):
                    a = -0.9 + k * 0.45
                    d.line([pts[-1], (pts[-1][0] + 160 * math.cos(a), pts[-1][1] - 160 * math.sin(a) - 60)], fill=WHITE, width=10)
                label(d, W / 2 - 180, y + 300, "LOOKS WHITE", 96, WHITE)
        elif mode == "beam":
            sx, sy = W / 2 - 330, y - 360
            for k in range(10):
                a = k / 10 * 2 * math.pi + t * 0.5
                d.line([(sx + 95 * math.cos(a), sy + 95 * math.sin(a)), (sx + 135 * math.cos(a), sy + 135 * math.sin(a))], fill=(255, 200, 60), width=10)
            d.ellipse([sx - 80, sy - 80, sx + 80, sy + 80], fill=(255, 214, 60), outline=OL, width=7)
            hair(d, W / 2 - 120, y - 200, W / 2 + 120, y + 260, 110)
            d.rectangle([W / 2 - 300, y + 250, W / 2 + 300, y + 330], fill=SKIN, outline=OL, width=8)
            label(d, W / 2, y + 290, "SKIN", 60, (200, 200, 210), sw=0)
            q = max(0.0, min(1.0, (lt - 0.2) / 0.9))
            ex, ey = W / 2 - 120 + 120 * q, y - 200 + 230 * q
            d.line([(sx + 60, sy + 60), (W / 2 - 120, y - 200), (ex, ey)], fill=(255, 230, 120), width=14)
            if q >= 1:
                cross(d, W / 2 + 230, y - 80, 110)
                label(d, W / 2 + 230, y + 70, "NOPE", 110, REDX)
        elif mode == "green":
            d.rounded_rectangle([W / 2 - 470, y + 90, W / 2 + 470, y + 330], radius=40, fill=(70, 150, 120), outline=OL, width=10)
            for k in range(4):
                xx = W / 2 - 380 + k * 250
                d.arc([xx - 60, y + 130, xx + 60, y + 170], 0, 180, fill=(120, 200, 160), width=6)
            bear(d, W / 2 - 80, y - 40, 260 * p, t, green=lt > 0.5)
            if lt > 0.5:
                for k in range(3):
                    label(d, W / 2 + 300 + 30 * k, y - 300 - 40 * k, "~", 70, (190, 255, 160))
            label(d, W / 2 + 180, y - 420, "HOT ZOO", 80, (255, 170, 80))
        elif mode == "quiz":
            magnifier(d, W / 2 - 250, y - 120, 170, t)
            bear(d, W / 2 + 230, y - 60, 170, t, green=True)
            sign(d, W / 2 - 250, y - 420, 260, 110, "SKIN", (40, 40, 48))
            sign(d, W / 2 + 250, y - 420, 260, 110, "GREEN", (90, 170, 80))
    return f


if __name__ == "__main__":
    ims = []
    for nm in ("hero", "science", "skin", "hair", "light", "beam", "green", "quiz"):
        fr = Image.new("RGBA", (W, H), (16, 30, 34, 255)); d = ImageDraw.Draw(fr)
        art_polarbear(mode=nm)(fr, d, 2.4, 0.4)
        ims.append(fr.convert("RGB").resize((270, 480)))
    sh = Image.new("RGB", (270 * len(ims), 480))
    for i, im in enumerate(ims): sh.paste(im, (i * 270, 0))
    sh.save("/tmp/claude-0/polarbear_art.jpg")
