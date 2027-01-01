"""Crow sticker illustrations (own design, drawn in code; generic American-style crow, generic cartoon scientist in a
generic scary mask, generic plain mask; no real person's likeness, no names or brands).
Modes: hero (crow on a lamp post glaring at the viewer, face icon in its eye), grudge (crow + spinning hourglass),
mask (cartoon scientist in a scary shaggy mask, 2006 badge), tagged (seven banded crows flying off), yelling (masked
walker mobbed by cawing crows), plain (plain-mask walker, calm crows), crowd (53 little crows, 47 cawing in red),
years (calendar pages flying, 17 YEARS, crow still glaring), quiz (crow with FORGIVE and GRUDGE tags).
Used in #33 (2027-01-02 batch)."""
import math
from engine import *

OL = (0, 0, 0)
CROW = (28, 28, 38)
SHEEN = (70, 82, 130)
BEAK = (55, 55, 62)
RED = (225, 45, 40)
POST = (70, 80, 95)
SKIN = (255, 210, 160)
COAT = (245, 245, 250)
MASK = (120, 80, 50)


def label(d, x, y, txt, size=60, col=WHITE, sw=7):
    d.text((x, y), txt, font=font(ANTON, max(1, int(size))), anchor="mm", fill=col, stroke_width=sw, stroke_fill=OL)


def crow(d, cx, cy, s, t=0, face=1, glare=True, caw=False, band=False, fly=False, bandcol=(255, 214, 10)):
    """side-view crow; (cx, cy) = body centre, s = scale (body half-length ~0.7 s)."""
    s = max(12, s)
    f = face
    lw = max(3, int(s * 0.045))
    def P(pts): return [(cx + f * x * s, cy + y * s) for x, y in pts]
    bob = 0 if fly else s * 0.02 * math.sin(t * 3)
    cy += bob
    # tail
    tail = P([(-0.45, 0.1), (-1.15, 0.45), (-1.05, 0.62), (-0.35, 0.3)])
    d.polygon(tail, fill=CROW, outline=OL); d.line(tail + [tail[0]], fill=OL, width=lw)
    if not fly:
        # legs + feet
        for dx in (-0.05, 0.15):
            d.line(P([(dx, 0.35), (dx, 0.75)]), fill=BEAK, width=max(3, lw))
            d.line(P([(dx - 0.12, 0.78), (dx + 0.14, 0.78)]), fill=BEAK, width=max(3, lw))
            if band:
                d.line(P([(dx - 0.05, 0.55), (dx + 0.05, 0.55)]), fill=bandcol, width=max(4, lw + 3))
    body = P([(0.5, -0.25), (0.2, -0.38), (-0.35, -0.2), (-0.6, 0.12), (-0.3, 0.38), (0.25, 0.4), (0.55, 0.15)])
    d.polygon(body, fill=CROW, outline=OL); d.line(body + [body[0]], fill=OL, width=lw)
    # wing
    if fly:
        fl = math.sin(t * 9) * 0.5
        wing = P([(0.2, -0.15), (-0.2, -0.75 - fl), (-0.55, -0.6 - fl), (-0.3, -0.05)])
    else:
        wing = P([(0.25, -0.15), (-0.55, 0.0), (-0.75, 0.3), (-0.1, 0.25)])
    d.polygon(wing, fill=CROW, outline=OL); d.line(wing + [wing[0]], fill=OL, width=lw)
    d.line(P([(0.1, -0.05), (-0.45, 0.12)]), fill=SHEEN, width=max(3, lw))
    if fly and band:
        d.line(P([(0.0, 0.38), (-0.05, 0.6)]), fill=BEAK, width=max(3, lw))
        d.line(P([(-0.06, 0.5), (0.04, 0.5)]), fill=bandcol, width=max(4, lw + 3))
    # head
    hx, hy = cx + f * 0.55 * s, cy - 0.45 * s
    d.ellipse([hx - 0.3 * s, hy - 0.3 * s, hx + 0.3 * s, hy + 0.3 * s], fill=CROW, outline=OL, width=lw)
    d.arc([hx - 0.22 * s, hy - 0.24 * s, hx + 0.18 * s, hy + 0.1 * s], 200, 280, fill=SHEEN, width=max(3, lw))
    # beak (open when cawing)
    bx = hx + f * 0.25 * s
    if caw:
        up = [(bx, hy - 0.12 * s), (bx + f * 0.5 * s, hy - 0.12 * s), (bx, hy + 0.02 * s)]
        lo = [(bx, hy + 0.06 * s), (bx + f * 0.42 * s, hy + 0.2 * s), (bx, hy + 0.16 * s)]
        d.polygon(up, fill=BEAK, outline=OL); d.polygon(lo, fill=BEAK, outline=OL)
    else:
        bk = [(bx, hy - 0.12 * s), (bx + f * 0.52 * s, hy + 0.02 * s), (bx, hy + 0.12 * s)]
        d.polygon(bk, fill=BEAK, outline=OL); d.line(bk + [bk[0]], fill=OL, width=max(2, lw - 1))
    # eye: white ring so it reads on black; glaring brow
    ex, ey = hx + f * 0.06 * s, hy - 0.07 * s
    r = 0.1 * s
    d.ellipse([ex - r, ey - r, ex + r, ey + r], fill=WHITE, outline=OL, width=max(2, lw - 2))
    d.ellipse([ex - r * 0.5 + f * r * 0.2, ey - r * 0.5, ex + r * 0.5 + f * r * 0.2, ey + r * 0.5], fill=OL)
    if glare:
        d.line([(ex - f * r * 1.5, ey - r * 1.7), (ex + f * r * 1.4, ey - r * 0.7)], fill=OL, width=max(4, lw + 2))


def bubble(d, x, y, txt, size=50, col=WHITE, txtcol=OL):
    w = size * 0.62 * len(txt) + 40; h = size * 1.4
    d.rounded_rectangle([x - w / 2, y - h / 2, x + w / 2, y + h / 2], radius=int(h / 2), fill=col, outline=OL, width=6)
    d.polygon([(x - 10, y + h / 2 - 3), (x + 14, y + h / 2 - 3), (x - 18, y + h / 2 + 22)], fill=col, outline=OL)
    d.text((x, y), txt, font=font(ANTON, max(1, int(size))), anchor="mm", fill=txtcol)


def walker(d, x, y, h, scary=True, t=0):
    """generic cartoon person in a lab coat wearing a mask; feet at (x, y)."""
    hw = h * 0.13
    step = math.sin(t * 6) * h * 0.05
    for dx, st in ((-0.06, step), (0.06, -step)):
        d.line([(x + dx * h, y - h * 0.42), (x + dx * h + st, y)], fill=(60, 70, 110), width=int(h * 0.07))
    d.rounded_rectangle([x - h * 0.17, y - h + hw * 2.1, x + h * 0.17, y - h * 0.38], radius=20, fill=COAT, outline=OL, width=6)
    hx, hy = x, y - h + hw
    if scary:
        # goofy green monster mask: pointy ears, one big brow, fangs (clearly a rubber mask, not a face)
        MON = (120, 170, 90)
        for sx in (-1, 1):
            d.polygon([(hx + sx * hw * 0.7, hy - hw * 0.5), (hx + sx * hw * 1.6, hy - hw * 1.3), (hx + sx * hw * 0.95, hy + hw * 0.1)], fill=MON, outline=OL)
        d.ellipse([hx - hw, hy - hw, hx + hw, hy + hw], fill=MON, outline=OL, width=6)
        d.polygon([(hx - hw * 0.85, hy - hw * 0.45), (hx, hy - hw * 0.15), (hx + hw * 0.85, hy - hw * 0.45), (hx + hw * 0.8, hy - hw * 0.6), (hx, hy - hw * 0.35), (hx - hw * 0.8, hy - hw * 0.6)], fill=(40, 60, 30))
        for sx in (-1, 1):
            d.ellipse([hx + sx * hw * 0.4 - 11, hy - hw * 0.05 - 9, hx + sx * hw * 0.4 + 11, hy - hw * 0.05 + 9], fill=(255, 230, 60), outline=OL, width=3)
        d.arc([hx - hw * 0.55, hy + hw * 0.25, hx + hw * 0.55, hy + hw * 0.85], 200, 340, fill=OL, width=6)
        for sx in (-1, 1):
            d.polygon([(hx + sx * hw * 0.35, hy + hw * 0.42), (hx + sx * hw * 0.2, hy + hw * 0.42), (hx + sx * hw * 0.27, hy + hw * 0.72)], fill=WHITE, outline=OL)
    else:
        # plain smiley mask
        d.ellipse([hx - hw, hy - hw, hx + hw, hy + hw], fill=(235, 235, 240), outline=OL, width=6)
        for sx in (-1, 1):
            d.ellipse([hx + sx * hw * 0.4 - 6, hy - hw * 0.15 - 6, hx + sx * hw * 0.4 + 6, hy - hw * 0.15 + 6], fill=OL)
        d.arc([hx - hw * 0.45, hy - hw * 0.1, hx + hw * 0.45, hy + hw * 0.55], 20, 160, fill=OL, width=6)


def lamp(d, x, top, bottom):
    d.rectangle([x - 16, top, x + 16, bottom], fill=POST, outline=OL, width=6)
    d.rounded_rectangle([x - 110, top - 30, x + 110, top + 6], radius=14, fill=POST, outline=OL, width=6)


def tag(fr, x, y, txt, size=70, ang=0.0):
    w = max(1, int(size * 0.62 * len(txt) + 60)); h = int(size * 1.5)
    im = Image.new("RGBA", (w + 40, h + 40), (0, 0, 0, 0))
    dd = ImageDraw.Draw(im)
    dd.rounded_rectangle([20, 20, 20 + w, 20 + h], radius=18, fill=(255, 248, 225), outline=OL, width=7)
    dd.text((20 + w / 2, 20 + h / 2), txt, font=font(ANTON, max(1, int(size))), anchor="mm", fill=OL)
    im = im.rotate(ang, resample=Image.BICUBIC, expand=True)
    fr.alpha_composite(im, (int(x - im.width / 2), int(y - im.height / 2)))


def art_crow(cy=1180, s=200, mode="hero"):
    def f(fr, d, lt, t):
        p = ease_out_back((lt - 0.1) / 0.45)
        if mode == "hero":
            p = 1.0  # frame 0 must already show the subject
        if p <= 0: return
        y = cy + (1 - p) * 250
        if mode == "hero":
            lamp(d, W / 2 - 60, y + 110, y + 420)
            crow(d, W / 2 - 100, y - 90, 330, t, face=1)
            # face icon reflected in a zoom bubble
            zx, zy = W / 2 + 250, y - 330
            d.ellipse([zx - 95, zy - 95, zx + 95, zy + 95], fill=WHITE, outline=OL, width=8)
            d.ellipse([zx - 45, zy - 50, zx + 45, zy + 40], fill=SKIN, outline=OL, width=5)
            for sx in (-1, 1):
                d.ellipse([zx + sx * 17 - 6, zy - 18, zx + sx * 17 + 6, zy - 6], fill=OL)
            d.arc([zx - 20, zy, zx + 20, zy + 22], 20, 160, fill=OL, width=5)
            d.line([(W / 2 + 60, y - 180), (zx - 80, zy + 50)], fill=OL, width=6)
        elif mode == "grudge":
            crow(d, W / 2 - 150, y + 80, 240 * p, t)
            hx, hy = W / 2 + 250, y - 60
            a = (lt * 90) % 180 if lt > 0.5 else 0
            im = Image.new("RGBA", (260, 360), (0, 0, 0, 0))
            dd = ImageDraw.Draw(im)
            dd.rectangle([20, 10, 240, 40], fill=(150, 100, 60), outline=OL, width=6)
            dd.rectangle([20, 320, 240, 350], fill=(150, 100, 60), outline=OL, width=6)
            dd.polygon([(40, 40), (220, 40), (135, 180), (220, 320), (40, 320), (125, 180)], fill=(220, 240, 255), outline=OL)
            dd.polygon([(70, 60), (190, 60), (130, 160)], fill=(240, 200, 100))
            dd.polygon([(130, 240), (195, 315), (65, 315)], fill=(240, 200, 100))
            im = im.rotate(a, resample=Image.BICUBIC, expand=True)
            fr.alpha_composite(im, (int(hx - im.width / 2), int(hy - im.height / 2)))
        elif mode == "mask":
            walker(d, W / 2 - 120, y + 400, 620 * p, True, 0)
            d.ellipse([W / 2 + 140, y - 380, W / 2 + 380, y - 200], fill=YELLOW, outline=OL, width=8)
            label(d, W / 2 + 260, y - 290, "2006", 80, OL, sw=0)
            if lt > 0.6:
                crow(d, W / 2 + 250, y + 150, 130, t, face=-1, glare=False)
                label(d, W / 2 + 250, y - 20, "?!", 90, YELLOW)
        elif mode == "tagged":
            for k in range(7):
                ph = lt * 0.9 + k * 0.17
                x = W / 2 - 360 + k * 110 + 60 * math.sin(k * 2.1)
                yy = y + 330 - (ph % 1.6) * 380 - (k % 3) * 60
                crow(d, x, yy, 95, t + k, face=1, fly=True, band=True, glare=False)
            label(d, W / 2 + 230, y - 350, "x7", 110, YELLOW)
        elif mode == "yelling":
            walker(d, W / 2 - 120, y + 400, 560, True, t)
            for k, (ox, oy, fc) in enumerate([(230, -260, -1), (-330, -300, 1), (250, 40, -1), (-360, 0, 1)]):
                wob = 30 * math.sin(t * 5 + k)
                crow(d, W / 2 + ox, y + oy + wob, 105 * p, t + k, face=fc, fly=True, caw=True)
                if lt > 0.3 + 0.2 * k:
                    bubble(d, W / 2 + ox + fc * 60, y + oy - 150 + wob, "CAW!", 48, RED, WHITE)
        elif mode == "plain":
            walker(d, W / 2 - 120, y + 400, 560, False, t)
            for k, (ox, oy, fc) in enumerate([(240, -40, -1), (270, 260, -1)]):
                crow(d, W / 2 + ox, y + oy, 110 * p, t + k, face=fc, glare=False)
            if lt > 0.6:
                label(d, W / 2 + 250, y - 250, "...", 110, WHITE)
        elif mode == "crowd":
            n = 0
            show = min(53, int(max(0, lt - 0.2) * 60) + 6)
            for row in range(6):
                for col in range(9):
                    if n >= 53: break
                    x = 150 + col * 90 + (row % 2) * 40
                    yy = y - 330 + row * 120
                    if n < show:
                        caw = n < 47 and lt > 1.2
                        crow(d, x, yy, 42, t + n, face=1, glare=caw, caw=caw)
                        if caw and n % 6 == 0:
                            d.ellipse([x + 40, yy - 75, x + 64, yy - 51], fill=RED, outline=OL, width=3)
                    n += 1
            if lt > 1.2:
                d.rounded_rectangle([W / 2 - 250, y + 390, W / 2 + 200, y + 390 + 10], radius=5, fill=RED)
        elif mode == "years":
            for k in range(6):
                ph = (lt * 1.3 + k * 0.4) % 2.4
                x = W / 2 + 200 + ph * 70 * math.cos(k)
                yy = y - 200 - ph * 70
                ang = ph * 90 * (1 if k % 2 else -1)
                im = Image.new("RGBA", (170, 190), (0, 0, 0, 0))
                dd = ImageDraw.Draw(im)
                dd.rectangle([5, 5, 165, 185], fill=WHITE, outline=OL, width=6)
                dd.rectangle([5, 5, 165, 50], fill=RED, outline=OL, width=6)
                dd.text((85, 115), str(2007 + k * 3), font=font(ANTON, 48), anchor="mm", fill=OL)
                im = im.rotate(ang, resample=Image.BICUBIC, expand=True)
                fr.alpha_composite(im, (int(x - im.width / 2), int(yy - im.height / 2)))
            crow(d, W / 2 - 150, y + 120, 250 * p, t)
        elif mode == "quiz":
            crow(d, W / 2 - 60, y + 150, 270 * p, t)
            tag(fr, W / 2 - 220, y - 330, "FORGIVE", 64, ang=8)
            tag(fr, W / 2 + 210, y - 330, "GRUDGE", 64, ang=-8)
    return f
