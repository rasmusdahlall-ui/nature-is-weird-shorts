"""Rabbit sticker illustrations (own design, drawn in code; generic brown-and-white pet bunny sitting side-on,
one ear up and one flopped; no cartoon look-alike: no grey upright rabbit, gloves, or named characters).
Modes: hero (bunny side-eyeing a carrot with a red X), gross (bunny + covered plate + '?' + EW),
candy (carrot wrapped like a candy + sugar cubes), treat (tiny carrot coin ✓ vs carrot pile ✗),
haypile (bunny beside a hay bale the same size + measuring arrows), teeth (front face, long incisors + growth
arrow + hay stalk filing), poop (bunny with soft shiny pellets + sparkles + VITAMINS badge),
quiz (carrot sign vs hay sign + bunny).
Used in #26 (2026-12-28 batch)."""
import math
from engine import *

OL = (0, 0, 0)
FUR, FUR2, BELLY = (170, 118, 78), (138, 92, 58), (248, 240, 228)
PINK, EAR_IN = (255, 150, 170), (255, 190, 200)
CARROT, CARROT2, LEAF = (255, 138, 30), (220, 100, 20), (90, 190, 70)
HAY, HAY2 = (226, 196, 96), (186, 150, 60)
REDX = (230, 40, 50)


def label(d, x, y, txt, size=60, col=WHITE, sw=7):
    d.text((x, y), txt, font=font(ANTON, max(1, int(size))), anchor="mm", fill=col, stroke_width=sw, stroke_fill=OL)


def bunny(d, cx, cy, s, t=0, look=1, chew=False):
    """side-on sitting bunny facing right; (cx, cy) = bottom centre of body, s = body radius."""
    s = max(50, s)
    lw = max(4, int(s * 0.03))
    bob = s * 0.015 * math.sin(t * 2.2)
    # tail
    d.ellipse([cx - s * 1.08, cy - s * 0.75, cx - s * 0.68, cy - s * 0.35], fill=BELLY, outline=OL, width=lw)
    # body
    d.ellipse([cx - s * 0.95, cy - s * 1.45, cx + s * 0.75, cy + s * 0.05], fill=FUR, outline=OL, width=lw)
    # back leg (big haunch)
    d.ellipse([cx - s * 0.75, cy - s * 0.75, cx + s * 0.05, cy + s * 0.05], fill=FUR2, outline=OL, width=lw)
    d.ellipse([cx - s * 0.55, cy - s * 0.1, cx + s * 0.35, cy + s * 0.12], fill=FUR, outline=OL, width=lw)
    # chest + front paw
    d.ellipse([cx + s * 0.2, cy - s * 0.95, cx + s * 0.8, cy - s * 0.1], fill=BELLY, outline=OL, width=lw)
    d.ellipse([cx + s * 0.45, cy - s * 0.2, cx + s * 0.8, cy + s * 0.06], fill=BELLY, outline=OL, width=lw)
    # head
    hx, hy = cx + s * 0.62, cy - s * 1.42 + bob
    hr = s * 0.52
    # ears: back ear upright, front ear flopped
    d.ellipse([hx - hr * 0.75, hy - hr * 2.35, hx - hr * 0.15, hy - hr * 0.45], fill=FUR, outline=OL, width=lw)
    d.ellipse([hx - hr * 0.62, hy - hr * 2.1, hx - hr * 0.3, hy - hr * 0.65], fill=EAR_IN)
    d.ellipse([hx - hr * 1.65, hy - hr * 0.95, hx - hr * 0.05, hy - hr * 0.35], fill=FUR2, outline=OL, width=lw)
    d.ellipse([hx - hr * 1.5, hy - hr * 0.82, hx - hr * 0.35, hy - hr * 0.5], fill=EAR_IN)
    d.ellipse([hx - hr, hy - hr * 0.9, hx + hr, hy + hr * 0.9], fill=FUR, outline=OL, width=lw)
    # white muzzle blaze
    d.ellipse([hx + hr * 0.2, hy - hr * 0.15, hx + hr * 1.05, hy + hr * 0.7], fill=BELLY, outline=OL, width=max(3, lw - 1))
    # nose + mouth
    nx, ny = hx + hr * 0.98, hy + hr * 0.12
    wig = s * 0.012 * math.sin(t * 14)
    d.polygon([(nx - hr * 0.14, ny - hr * 0.08 + wig), (nx + hr * 0.04, ny - hr * 0.08 + wig), (nx - hr * 0.05, ny + hr * 0.08 + wig)], fill=PINK, outline=OL)
    m = hr * (0.06 if chew and int(t * 8) % 2 else 0.0)
    d.arc([nx - hr * 0.3, ny + hr * 0.02, nx - hr * 0.02, ny + hr * 0.3 + m], 20, 160, fill=OL, width=max(3, lw // 2))
    # whiskers
    for k in (-1, 0, 1):
        d.line([(nx - hr * 0.05, ny + hr * 0.05), (nx + hr * 0.55, ny - hr * 0.1 + k * hr * 0.16)], fill=OL, width=3)
    # eye
    ex, ey, er = hx + hr * 0.25, hy - hr * 0.25, hr * 0.17
    if 2.0 < (t % 3.3) < 2.14:
        d.line([(ex - er, ey), (ex + er, ey)], fill=OL, width=5)
    else:
        d.ellipse([ex - er, ey - er, ex + er, ey + er], fill=WHITE, outline=OL, width=4)
        d.ellipse([ex - er * 0.55 + er * 0.35 * look, ey - er * 0.5, ex + er * 0.55 + er * 0.35 * look, ey + er * 0.6], fill=(40, 24, 16))
        d.ellipse([ex + er * 0.05 + er * 0.3 * look, ey - er * 0.4, ex + er * 0.3 + er * 0.3 * look, ey - er * 0.15], fill=WHITE)


def carrot(d, x, y, s, ang=0.0, col=CARROT):
    """carrot centred at (x, y), length 2s, rotated ang (radians, 0 = pointing down-right)."""
    ca, sa = math.cos(ang), math.sin(ang)
    def P(u, v): return (x + u * ca - v * sa, y + u * sa + v * ca)
    body = [P(-s, -s * 0.28), P(s, 0), P(-s, s * 0.28)]
    for k, dv in enumerate((-0.18, 0.0, 0.18)):
        a, b = P(-s * 0.95, 0), P(-s * 1.45, dv * s * 2.2)
        d.line([a, b], fill=OL, width=max(6, int(s * 0.16)))
        d.line([a, b], fill=LEAF, width=max(3, int(s * 0.1)))
    d.polygon(body, fill=col, outline=OL)
    d.line(body + [body[0]], fill=OL, width=max(4, int(s * 0.05)))
    for u in (-0.5, -0.1, 0.3):
        d.line([P(u * s, -s * 0.18 * (1 - (u + 1) / 2)), P(u * s + s * 0.15, -s * 0.05)], fill=CARROT2, width=max(3, int(s * 0.04)))


def hay_bale(d, x, y, w, h, t=0):
    """bottom-centre (x, y)."""
    d.rounded_rectangle([x - w / 2, y - h, x + w / 2, y], radius=int(h * 0.12), fill=HAY, outline=OL, width=8)
    rnd = random.Random(5)
    for k in range(int(w / 14)):
        xx = x - w / 2 + 10 + rnd.uniform(0, w - 20)
        yy = y - h + 10 + rnd.uniform(0, h - 30)
        d.line([(xx, yy), (xx + rnd.uniform(-20, 20), yy + rnd.uniform(16, 36))], fill=HAY2, width=4)
    for sx in (-0.25, 0.25):
        d.line([(x + sx * w, y - h), (x + sx * w, y)], fill=(150, 60, 40), width=12)
    for k in range(9):
        xx = x - w / 2 + k * w / 8
        d.line([(xx, y - h + 4), (xx + 8 * math.sin(t * 2 + k), y - h - 26)], fill=HAY2, width=5)


def sugar_cube(d, x, y, s):
    d.polygon([(x - s, y - s * 0.4), (x, y - s * 0.9), (x + s, y - s * 0.4), (x, y + s * 0.1)], fill=WHITE, outline=OL)
    d.polygon([(x - s, y - s * 0.4), (x, y + s * 0.1), (x, y + s), (x - s, y + s * 0.5)], fill=(225, 225, 235), outline=OL)
    d.polygon([(x + s, y - s * 0.4), (x, y + s * 0.1), (x, y + s), (x + s, y + s * 0.5)], fill=(200, 200, 215), outline=OL)


def badge(d, x, y, txt, size, fill, txtcol=WHITE):
    w = size * 0.5 * len(txt) + 70
    d.rounded_rectangle([x - w / 2, y - size * 0.7, x + w / 2, y + size * 0.7], radius=int(size * 0.4), fill=fill, outline=OL, width=8)
    label(d, x, y, txt, size, txtcol)


def sign(d, x, y, w, h, txt, col, txtcol=WHITE):
    d.line([(x, y + h * 0.5), (x, y + h * 1.4)], fill=OL, width=14)
    d.line([(x, y + h * 0.5), (x, y + h * 1.4)], fill=(170, 120, 70), width=8)
    d.rounded_rectangle([x - w / 2, y - h / 2, x + w / 2, y + h / 2], radius=16, fill=col, outline=OL, width=8)
    label(d, x, y, txt, h * 0.55, txtcol)


def sparkle(d, x, y, r, col=(255, 240, 160)):
    d.polygon([(x, y - r), (x + r * 0.25, y), (x, y + r), (x - r * 0.25, y)], fill=col, outline=OL)
    d.polygon([(x - r, y), (x, y + r * 0.25), (x + r, y), (x, y - r * 0.25)], fill=col, outline=OL)


def art_rabbit(cy=1180, s=320, mode="hero"):
    def f(fr, d, lt, t):
        p = ease_out_back((lt - 0.1) / 0.45)
        if mode == "hero":
            p = 1.0  # frame 0 must already show the subject
        if p <= 0: return
        y = cy + (1 - p) * 250 + 60
        if mode == "hero":
            bunny(d, W / 2 - 170, y + 300, 300, t, look=1)
            cx, cyy = W / 2 + 280, y - 400 + 10 * math.sin(t * 2)
            carrot(d, cx, cyy, 130, ang=0.9)
            # red "no" sign around the carrot
            r = 175
            d.ellipse([cx - r, cyy - r, cx + r, cyy + r], outline=OL, width=36)
            d.ellipse([cx - r + 4, cyy - r + 4, cx + r - 4, cyy + r - 4], outline=REDX, width=26)
            k = r * 0.7
            d.line([(cx - k, cyy - k), (cx + k, cyy + k)], fill=OL, width=36)
            d.line([(cx - k, cyy - k), (cx + k, cyy + k)], fill=REDX, width=26)
        elif mode == "gross":
            bunny(d, W / 2 - 210, y + 300, 260 * p, t, look=1)
            # covered plate (cloche) lifting a little
            px, py = W / 2 + 250, y + 150
            lift = 30 + 20 * math.sin(t * 5) if lt > 0.5 else 0
            d.ellipse([px - 190, py - 20, px + 190, py + 40], fill=(230, 230, 240), outline=OL, width=8)
            d.chord([px - 150, py - 190 - lift, px + 150, py + 110 - lift], 180, 360, fill=(200, 205, 220), outline=OL, width=8)
            d.ellipse([px - 22, py - 225 - lift, px + 22, py - 185 - lift], fill=(200, 205, 220), outline=OL, width=6)
            label(d, px, py - 380, "?", 200, YELLOW)
            if lt > 0.8:
                badge(d, W / 2 - 160, y - 450, "EW", 90, (120, 190, 80))
        elif mode == "candy":
            cx, cyy = W / 2, y - 60
            carrot(d, cx, cyy, 260 * p, ang=0.0)
            # candy wrapper twists on both ends
            for sgn in ((-1, 1) if lt > 1.8 else ()):
                ex = cx + sgn * 300 * p
                d.polygon([(ex, cyy), (ex + sgn * 110 * p, cyy - 90 * p), (ex + sgn * 110 * p, cyy + 90 * p)], fill=(255, 90, 160), outline=OL)
                d.line([(ex, cyy - 30 * p), (ex, cyy + 30 * p)], fill=OL, width=6)
            if lt > 0.5:
                for k, (sx, sy) in enumerate([(-240, 230), (-60, 270), (130, 240), (290, 280)]):
                    sugar_cube(d, cx + sx, cyy + sy + 8 * math.sin(t * 3 + k), 55)
        elif mode == "treat":
            # left: tiny carrot coin with a check
            lx = W / 2 - 250
            carrot(d, lx, y - 50, 90 * p, ang=0.6)
            check(d, lx, y + 170, 90)
            label(d, lx, y - 280, "TREAT", 90, WHITE)
            # right: carrot pile with a cross
            if lt > 0.6:
                rx = W / 2 + 230
                for k, (ox, oy, a) in enumerate([(-90, 40, 0.2), (40, 50, -0.3), (-30, -40, 0.9), (80, -50, 2.6), (0, 0, -1.3)]):
                    carrot(d, rx + ox, y + oy - 40, 110, ang=a)
                cross(d, rx, y + 170, 90)
                label(d, rx, y - 280, "DINNER", 90, WHITE)
        elif mode == "haypile":
            bunny(d, W / 2 - 230, y + 320, 210 * p, t, look=1, chew=True)
            hay_bale(d, W / 2 + 230, y + 320, 360 * p, 420 * p, t)
            if lt > 0.6:
                # equal-height arrows
                for ax in (W / 2 - 460, W / 2 + 450):
                    d.line([(ax, y - 120), (ax, y + 320)], fill=YELLOW, width=10)
                    d.polygon([(ax - 22, y - 100), (ax + 22, y - 100), (ax, y - 140)], fill=YELLOW, outline=OL)
                    d.polygon([(ax - 22, y + 300), (ax + 22, y + 300), (ax, y + 340)], fill=YELLOW, outline=OL)
                label(d, W / 2, y - 230, "=", 160, YELLOW)
                label(d, W / 2, y - 380, "EVERY DAY", 70, WHITE)
        elif mode == "teeth":
            # front face close-up
            hx, hy, hr = W / 2 - 60, y + 20, 300 * p
            for sgn in (-1, 1):
                d.ellipse([hx + sgn * hr * 0.55 - hr * 0.28, hy - hr * 2.0, hx + sgn * hr * 0.55 + hr * 0.28, hy - hr * 0.5], fill=FUR, outline=OL, width=8)
                d.ellipse([hx + sgn * hr * 0.55 - hr * 0.14, hy - hr * 1.8, hx + sgn * hr * 0.55 + hr * 0.14, hy - hr * 0.7], fill=EAR_IN)
            d.ellipse([hx - hr, hy - hr * 0.9, hx + hr, hy + hr * 0.85], fill=FUR, outline=OL, width=8)
            d.ellipse([hx - hr * 0.5, hy - hr * 0.1, hx + hr * 0.5, hy + hr * 0.75], fill=BELLY, outline=OL, width=6)
            for sgn in (-1, 1):
                ex, ey = hx + sgn * hr * 0.45, hy - hr * 0.3
                d.ellipse([ex - hr * 0.13, ey - hr * 0.15, ex + hr * 0.13, ey + hr * 0.15], fill=(40, 24, 16), outline=OL, width=4)
                d.ellipse([ex - hr * 0.02, ey - hr * 0.1, ex + hr * 0.06, ey - hr * 0.02], fill=WHITE)
            d.polygon([(hx - hr * 0.12, hy + hr * 0.1), (hx + hr * 0.12, hy + hr * 0.1), (hx, hy + hr * 0.24)], fill=PINK, outline=OL)
            grow = 1 + 0.25 * (0.5 + 0.5 * math.sin(t * 2.5))
            tl = hr * 0.42 * grow
            for sgn in (-1, 1):
                x0 = hx + sgn * hr * 0.11 - hr * 0.1
                d.rounded_rectangle([x0, hy + hr * 0.36, x0 + hr * 0.2, hy + hr * 0.36 + tl], radius=10, fill=WHITE, outline=OL, width=6)
            if lt > 0.5:
                ax = W / 2 + 330
                d.line([(ax, y + 120), (ax, y - 220)], fill=YELLOW, width=16)
                d.polygon([(ax - 40, y - 200), (ax + 40, y - 200), (ax, y - 270)], fill=YELLOW, outline=OL)
                # hay stalk filing back and forth
                fx = hx + 40 * math.sin(t * 9)
                d.line([(fx - 220, hy + hr * 0.36 + tl + 20), (fx + 220, hy + hr * 0.36 + tl - 10)], fill=OL, width=16)
                d.line([(fx - 220, hy + hr * 0.36 + tl + 20), (fx + 220, hy + hr * 0.36 + tl - 10)], fill=HAY, width=9)
        elif mode == "poop":
            bunny(d, W / 2 - 160, y + 300, 250 * p, t, look=-1)
            if lt > 0.4:
                # little cluster of soft shiny pellets (cartoon, non-graphic)
                for k, (ox, oy) in enumerate([(0, 0), (52, 6), (26, -38), (-46, 10), (78, -30)]):
                    x0, y0 = W / 2 + 280 + ox, y + 270 + oy
                    d.ellipse([x0 - 30, y0 - 26, x0 + 30, y0 + 26], fill=(96, 70, 40), outline=OL, width=5)
                    d.ellipse([x0 - 14, y0 - 16, x0 - 2, y0 - 6], fill=(190, 160, 110))
                for k in range(3):
                    a = 0.5 + 0.5 * math.sin(t * 4 + k * 2)
                    sparkle(d, W / 2 + 200 + k * 90, y + 140 - 40 * (k % 2), 22 + 18 * a)
            if lt > 0.9:
                badge(d, W / 2 + 180, y - 160, "VITAMINS", 80, (90, 150, 230))
        elif mode == "quiz":
            carrot(d, W / 2 - 250, y - 110, 120, ang=1.3)
            hay_bale(d, W / 2 + 240, y - 20, 220, 200, t)
            sign(d, W / 2 - 250, y - 420, 280, 110, "CARROT", (230, 110, 30))
            sign(d, W / 2 + 240, y - 420, 280, 110, "HAY", (170, 140, 50))
            bunny(d, W / 2, y + 300, 150, t, look=1 if int(t * 1.5) % 2 else -1)
    return f


if __name__ == "__main__":
    ims = []
    for nm in ("hero", "gross", "candy", "treat", "haypile", "teeth", "poop", "quiz"):
        fr = Image.new("RGBA", (W, H), (60, 50, 110, 255)); d = ImageDraw.Draw(fr)
        art_rabbit(mode=nm)(fr, d, 2.4, 0.4)
        ims.append(fr.convert("RGB").resize((270, 480)))
    sh = Image.new("RGB", (270 * len(ims), 480))
    for i, im in enumerate(ims): sh.paste(im, (i * 270, 0))
    sh.save("/tmp/claude-0/rabbit_art.jpg")
