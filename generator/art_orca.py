"""Orca sticker illustrations (own design, drawn in code; generic black-and-white orca, generic dolphins, generic
cars and person, generic sailing-ship silhouette; no marine park, film, brand or names).
Modes: hero (orca breaching diagonally + 'KILLER WHALE' tag with WHALE scribbled out), flip (ship silhouette, name tag
flips), lineup (small dolphin, bigger dolphin, giant orca with #1 badge), cars (orca over two cars + tape),
fin (male dorsal fin next to a person, fin wins), accent (three pods with different sound waves), grandma (old orca
with glasses leads the pod to a salmon), payoff ('WHALE KILLER' sign spins into 'KILLER WHALE'), quiz (orca with
WHALE and DOLPHIN tags).
Used in #31 (2026-12-31 batch)."""
import math
from engine import *

OL = (0, 0, 0)
BLACK = (24, 26, 34)
WHITE2 = (245, 248, 255)
GREY = (120, 140, 165)
GREY2 = (150, 170, 190)
RED = (230, 40, 50)
SALMON = (250, 140, 110)


def label(d, x, y, txt, size=60, col=WHITE, sw=7):
    d.text((x, y), txt, font=font(ANTON, max(1, int(size))), anchor="mm", fill=col, stroke_width=sw, stroke_fill=OL)


def orca(d, cx, cy, s, t=0, face=1, finh=0.55, glasses=False, col=BLACK, belly=WHITE2, patch=True):
    """side-view orca; (cx, cy) = body centre, s = half length."""
    s = max(30, s)
    f = face
    lw = max(4, int(s * 0.035))
    bob = s * 0.025 * math.sin(t * 3)
    cy += bob
    def P(pts): return [(cx + f * x * s, cy + y * s) for x, y in pts]
    # tail flukes
    flap = 0.08 * math.sin(t * 4)
    fl = P([(-0.95, 0.0), (-1.3, -0.28 + flap), (-1.18, 0.0), (-1.3, 0.28 + flap)])
    d.polygon(fl, fill=col, outline=OL); d.line(fl + [fl[0]], fill=OL, width=lw)
    body = P([(1.0, 0.02), (0.85, -0.2), (0.4, -0.3), (-0.3, -0.24), (-0.95, -0.05), (-0.95, 0.05), (-0.3, 0.22), (0.45, 0.3), (0.9, 0.2)])
    # dorsal fin
    fin = P([(0.05, -0.27), (-0.12, -0.27 - finh), (-0.3, -0.24)])
    d.polygon(fin, fill=col, outline=OL); d.line(fin + [fin[0]], fill=OL, width=lw)
    d.polygon(body, fill=col, outline=OL); d.line(body + [body[0]], fill=OL, width=lw)
    # belly
    bl = P([(0.95, 0.1), (0.5, 0.27), (-0.1, 0.22), (-0.45, 0.1), (0.1, 0.12), (0.6, 0.12)])
    d.polygon(bl, fill=belly)
    # saddle
    sd = P([(-0.05, -0.24), (-0.4, -0.22), (-0.35, -0.14), (-0.05, -0.17)])
    d.polygon(sd, fill=GREY2)
    # eye patch
    if patch:
        ex, ey = cx + f * 0.62 * s, cy - 0.1 * s
        d.ellipse([ex - s * 0.13, ey - s * 0.055, ex + s * 0.13, ey + s * 0.055], fill=belly)
        kx = cx + f * 0.76 * s
        d.ellipse([kx - s * 0.03, cy - 0.04 * s - s * 0.03, kx + s * 0.03, cy - 0.04 * s + s * 0.03], fill=WHITE, outline=OL, width=2)
    # pectoral fin
    pf = P([(0.45, 0.2), (0.25, 0.48), (0.15, 0.42), (0.3, 0.18)])
    d.polygon(pf, fill=col, outline=OL)
    # smile
    sm = P([(0.98, 0.04), (0.75, 0.09)])
    d.line(sm, fill=OL, width=lw)
    if glasses:
        gx, gy = cx + f * 0.76 * s, cy - 0.04 * s
        for dx in (-0.06, 0.06):
            d.ellipse([gx + dx * s - s * 0.05, gy - s * 0.05, gx + dx * s + s * 0.05, gy + s * 0.05], outline=(255, 214, 10), width=max(3, lw - 1))


def car(d, x, y, w, col):
    d.rounded_rectangle([x, y - w * 0.22, x + w, y], radius=int(w * 0.06), fill=col, outline=OL, width=7)
    d.polygon([(x + w * 0.22, y - w * 0.22), (x + w * 0.35, y - w * 0.4), (x + w * 0.68, y - w * 0.4), (x + w * 0.8, y - w * 0.22)], fill=col, outline=OL)
    d.line([(x + w * 0.22, y - w * 0.22), (x + w * 0.35, y - w * 0.4), (x + w * 0.68, y - w * 0.4), (x + w * 0.8, y - w * 0.22)], fill=OL, width=7)
    for wx in (0.22, 0.78):
        d.ellipse([x + w * wx - w * 0.09, y - w * 0.09, x + w * wx + w * 0.09, y + w * 0.09], fill=(40, 40, 40), outline=OL, width=6)


def person(d, x, y, h):
    """generic standing person silhouette, feet at (x, y)."""
    hw = h * 0.12
    d.ellipse([x - hw, y - h, x + hw, y - h + hw * 2], fill=(255, 210, 160), outline=OL, width=6)
    d.rounded_rectangle([x - h * 0.15, y - h + hw * 2.1, x + h * 0.15, y - h * 0.45], radius=20, fill=(80, 140, 230), outline=OL, width=6)
    for dx in (-0.07, 0.07):
        d.line([(x + dx * h, y - h * 0.46), (x + dx * h * 1.2, y)], fill=OL, width=int(h * 0.07))


def tag(d, x, y, txt, size=70, ang=0.0, scribble=None):
    w = max(1, int(size * 0.62 * len(txt) + 60)); h = int(size * 1.5)
    im = Image.new("RGBA", (w + 40, h + 40), (0, 0, 0, 0))
    dd = ImageDraw.Draw(im)
    dd.rounded_rectangle([20, 20, 20 + w, 20 + h], radius=18, fill=(255, 248, 225), outline=OL, width=7)
    dd.text((20 + w / 2, 20 + h / 2), txt, font=font(ANTON, max(1, int(size))), anchor="mm", fill=OL)
    if scribble is not None:
        x0 = 20 + w * scribble[0]; x1 = 20 + w * scribble[1]
        for k in range(5):
            yy = 20 + h * 0.3 + k * h * 0.1
            dd.line([(x0, yy), (x1, yy + (12 if k % 2 else -12))], fill=RED, width=9)
    im = im.rotate(ang, resample=Image.BICUBIC, expand=True)
    return im, (int(x - im.width / 2), int(y - im.height / 2))


def ship(d, x, y, s):
    d.polygon([(x - s, y), (x + s, y), (x + s * 0.75, y + s * 0.3), (x - s * 0.8, y + s * 0.3)], fill=(60, 40, 30), outline=OL)
    d.line([(x, y), (x, y - s * 1.3)], fill=OL, width=10)
    d.polygon([(x + 8, y - s * 1.25), (x + s * 0.7, y - s * 0.3), (x + 8, y - s * 0.3)], fill=(240, 230, 210), outline=OL)
    d.polygon([(x - 8, y - s * 1.1), (x - s * 0.6, y - s * 0.3), (x - 8, y - s * 0.3)], fill=(240, 230, 210), outline=OL)


def salmon(d, x, y, s):
    d.ellipse([x - s, y - s * 0.35, x + s * 0.6, y + s * 0.35], fill=SALMON, outline=OL, width=6)
    d.polygon([(x - s * 0.9, y), (x - s * 1.4, y - s * 0.35), (x - s * 1.4, y + s * 0.35)], fill=SALMON, outline=OL)
    d.ellipse([x + s * 0.25, y - s * 0.1, x + s * 0.4, y + s * 0.05], fill=OL)


def art_orca(cy=1180, s=200, mode="hero"):
    def f(fr, d, lt, t):
        p = ease_out_back((lt - 0.1) / 0.45)
        if mode == "hero":
            p = 1.0  # frame 0 must already show the subject
        if p <= 0: return
        y = cy + (1 - p) * 250
        if mode == "hero":
            lay = Image.new("RGBA", fr.size, (0, 0, 0, 0))
            orca(ImageDraw.Draw(lay), W / 2, y, 420, t, face=1)
            lay = lay.rotate(24 + 3 * math.sin(t * 1.5), resample=Image.BICUBIC, center=(W / 2, y))
            fr.alpha_composite(lay)
            for k in range(7):
                a = math.pi * (0.15 + 0.7 * k / 6)
                sx, sy = W / 2 - 230 + math.cos(a) * 150, y + 260 - math.sin(a) * 120
                d.ellipse([sx - 26, sy - 26, sx + 26, sy + 26], fill=(220, 240, 255), outline=OL, width=5)
            im, pos = tag(d, W / 2 + 120, y + 330, "KILLER WHALE", 64, ang=-6, scribble=(0.56, 0.95))
            fr.alpha_composite(im, pos)
        elif mode == "flip":
            ship(d, W / 2 - 200, y + 130, 200 * p)
            ang = min(180, max(0, (lt - 0.8) * 240))
            im, pos = tag(d, W / 2 + 110, y - 140, "KILLER WHALE", 56, ang=ang)
            fr.alpha_composite(im, pos)
            d.rectangle([60, y + 200, W - 140, y + 230], fill=(60, 110, 170))
        elif mode == "lineup":
            orca(d, W / 2 - 330, y + 260, 90 * p, t, col=GREY, belly=GREY2, patch=False, finh=0.35)
            orca(d, W / 2 - 160, y + 60, 130 * p, t, col=GREY, belly=GREY2, patch=False, finh=0.35)
            orca(d, W / 2 + 140, y + 230, 300 * p, t)
            if lt > 0.8:
                d.ellipse([W / 2 + 150, y - 310, W / 2 + 330, y - 130], fill=YELLOW, outline=OL, width=8)
                label(d, W / 2 + 240, y - 220, "#1", 96, OL, sw=0)
            label(d, W / 2 - 210, y - 230, "DOLPHINS", 80, YELLOW)
        elif mode == "cars":
            orca(d, W / 2 - 20, y - 60, 400 * p, t)
            car(d, W / 2 - 410, y + 330, 380, (230, 70, 60))
            car(d, W / 2 - 10, y + 330, 380, (60, 140, 230))
            if lt > 0.6:
                d.line([(W / 2 - 430, y + 160), (W / 2 + 380, y + 160)], fill=YELLOW, width=10)
                for xx in (W / 2 - 430, W / 2 + 380):
                    d.line([(xx, y + 130), (xx, y + 190)], fill=YELLOW, width=10)
                label(d, W / 2 - 25, y + 95, "9 M", 90, YELLOW)
        elif mode == "fin":
            k = min(1.0, max(0.0, lt / 0.9))
            fx, fy, fh = W / 2 - 170, y + 330, 520 * (0.3 + 0.7 * k)
            d.rectangle([60, fy - 10, W - 140, fy + 130], fill=(40, 90, 150))
            d.polygon([(fx + 150, fy), (fx - 40, fy - fh), (fx - 150, fy)], fill=BLACK, outline=OL)
            d.line([(fx + 150, fy), (fx - 40, fy - fh), (fx - 150, fy), (fx + 150, fy)], fill=OL, width=9)
            if lt > 0.9:
                person(d, W / 2 + 230, fy, 380)
                d.line([(W / 2 + 350, fy - 520), (W / 2 + 350, fy)], fill=YELLOW, width=8)
                label(d, W / 2 - 200, y - 280, "~2 M FIN", 84, YELLOW)
        elif mode == "accent":
            for k, (ox, oy) in enumerate([(-260, -40), (230, 80), (-120, 330)]):
                orca(d, W / 2 + ox, y + oy, 130 * p, t + k, face=1 if k != 1 else -1)
                if lt > 0.4 + k * 0.3:
                    wx, wy = W / 2 + ox + (-200 if k == 1 else 150), y + oy - 140
                    pts = [(wx + i * 10, wy + (25 if k == 0 else 15 + 10 * k) * math.sin(i * (0.6 + 0.5 * k) + t * 6)) for i in range(14)]
                    d.line(pts, fill=YELLOW, width=8)
        elif mode == "grandma":
            salmon(d, W / 2 + 330, y - 40, 70)
            orca(d, W / 2 + 40, y + 20, 200 * p, t, glasses=True)
            orca(d, W / 2 - 290, y + 250, 110 * p, t + 1)
            orca(d, W / 2 - 210, y - 170, 95 * p, t + 2)
            label(d, W / 2 + 40, y + 300, "GRANDMA", 84, YELLOW)
        elif mode == "payoff":
            ang = min(180, max(0, (lt - 1.6) * 200))
            txt = "WHALE KILLER" if ang < 90 else "KILLER WHALE"
            im, pos = tag(d, W / 2, y - 110, txt, 84, ang=0)
            sq = abs(math.cos(math.radians(ang)))
            im = im.resize((im.width, max(1, int(im.height * max(0.05, sq)))))
            fr.alpha_composite(im, (int(W / 2 - im.width / 2), int(y - 110 - im.height / 2)))
            orca(d, W / 2 - 60, y + 240, 260 * p, t)
            ship(d, W / 2 + 290, y + 300, 110)
        elif mode == "quiz":
            orca(d, W / 2 - 40, y + 220, 330 * p, t)
            im, pos = tag(d, W / 2 - 230, y - 140, "WHALE", 70, ang=8)
            fr.alpha_composite(im, pos)
            im, pos = tag(d, W / 2 + 200, y - 140, "DOLPHIN", 70, ang=-8)
            fr.alpha_composite(im, pos)
    return f
