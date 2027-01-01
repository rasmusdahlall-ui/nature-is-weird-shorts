"""Hippo sticker illustrations (own design, drawn in code; generic cartoon hippo, generic milk carton/bottle, generic
unbranded sunscreen bottle, generic whale; no characters, brands or names).
Modes: hero (yawning hippo + pink milk carton that gets a NOPE stamp), white (white milk bottle with check, then a
'cousin ?' silhouette card), sweat (hippo with goo droplets, BLOOD? sweat tag), colors (droplets cycle clear -> red ->
brown with a swatch strip), river (hippo soaking, clock 16 H), sunscreen (sun rays bounce off, germs flee), you
(split: plain sunscreen bottle vs smug leaking hippo), whale (hippo + whale on one family-tree branch), quiz (hippo
with SWEAT and MILK tags).
Used in #32 (2027-01-02 batch)."""
import math
from engine import *

OL = (0, 0, 0)
HIP = (150, 126, 168)
HIP2 = (186, 160, 196)
MUZ = (206, 170, 196)
PINK = (255, 120, 180)
MOUTH = (150, 30, 60)
TUSK = (255, 250, 235)
RED = (225, 45, 40)
CLEAR = (210, 240, 255)
BROWN = (130, 80, 40)
WATER = (40, 140, 150)
WHALE = (70, 110, 170)


def label(d, x, y, txt, size=60, col=WHITE, sw=7):
    d.text((x, y), txt, font=font(ANTON, max(1, int(size))), anchor="mm", fill=col, stroke_width=sw, stroke_fill=OL)


def E(d, cx, cy, rx, ry, fill, w=7):
    d.ellipse([cx - rx, cy - ry, cx + rx, cy + ry], fill=fill, outline=OL, width=w)


def hippo(d, cx, cy, s, t=0, mouth=0.0, body=True, smug=False, drops=0, dropcol=CLEAR, blink=True):
    """front-view cartoon hippo; (cx, cy) = centre of the head, s = scale (head half-width ~0.75 s)."""
    s = max(20, s)
    lw = max(4, int(s * 0.04))
    bob = s * 0.02 * math.sin(t * 2.5)
    cy += bob
    if body:
        # stubby legs + barrel body behind the head
        for dx in (-0.75, -0.3, 0.3, 0.75):
            d.rounded_rectangle([cx + dx * s - 0.2 * s, cy + 0.9 * s, cx + dx * s + 0.2 * s, cy + 1.45 * s], radius=int(0.08 * s), fill=HIP, outline=OL, width=lw)
        E(d, cx, cy + 0.75 * s, 1.25 * s, 0.62 * s, HIP, lw)
    # ears
    for sx in (-1, 1):
        E(d, cx + sx * 0.62 * s, cy - 0.78 * s, 0.16 * s, 0.13 * s, HIP, lw)
        E(d, cx + sx * 0.62 * s, cy - 0.78 * s, 0.07 * s, 0.06 * s, PINK, 0)
    # head
    E(d, cx, cy - 0.3 * s, 0.75 * s, 0.6 * s, HIP, lw)
    # eye bumps on top
    for sx in (-1, 1):
        ex, ey = cx + sx * 0.36 * s, cy - 0.72 * s
        E(d, ex, ey, 0.2 * s, 0.17 * s, HIP, lw)
        closed = blink and (t % 3.7) < 0.12
        if smug or closed:
            d.arc([ex - 0.12 * s, ey - 0.08 * s, ex + 0.12 * s, ey + 0.1 * s], 200, 340, fill=OL, width=lw)
        else:
            E(d, ex, ey, 0.12 * s, 0.11 * s, WHITE, max(3, lw - 2))
            px = ex + 0.03 * s * math.sin(t * 0.9)
            d.ellipse([px - 0.055 * s, ey - 0.055 * s, px + 0.055 * s, ey + 0.055 * s], fill=OL)
    if mouth > 0.05:
        # lower jaw hangs open: dark mouth, tongue, four tusks
        jaw = 0.55 * s * mouth
        top = cy + 0.15 * s
        d.rounded_rectangle([cx - 0.95 * s, top, cx + 0.95 * s, top + jaw + 0.5 * s], radius=int(0.35 * s), fill=MUZ, outline=OL, width=lw)
        d.rounded_rectangle([cx - 0.78 * s, top + 0.02 * s, cx + 0.78 * s, top + jaw + 0.3 * s], radius=int(0.3 * s), fill=MOUTH, outline=OL, width=lw)
        E(d, cx, top + jaw + 0.18 * s, 0.45 * s, 0.16 * s, PINK, max(3, lw - 2))
        for sx in (-1, 1):
            bx = cx + sx * 0.6 * s
            d.polygon([(bx - 0.07 * s, top + jaw + 0.3 * s), (bx + 0.07 * s, top + jaw + 0.3 * s), (bx, top + jaw - 0.05 * s)], fill=TUSK, outline=OL)
            d.polygon([(bx - 0.06 * s, top + 0.02 * s), (bx + 0.06 * s, top + 0.02 * s), (bx, top + 0.25 * s)], fill=TUSK, outline=OL)
        # upper muzzle lifted
        E(d, cx, cy + 0.05 * s, 0.98 * s, 0.38 * s, MUZ, lw)
        noy = cy - 0.05 * s
    else:
        # closed wide muzzle + smile
        E(d, cx, cy + 0.2 * s, 1.0 * s, 0.55 * s, MUZ, lw)
        sm = 0.35 if smug else 0.25
        d.arc([cx - 0.6 * s, cy + 0.05 * s, cx + 0.6 * s, cy + (0.5 + sm) * s], 20, 160, fill=OL, width=lw)
        noy = cy + 0.02 * s
    # nostrils + cheeks
    for sx in (-1, 1):
        d.ellipse([cx + sx * 0.42 * s - 0.1 * s, noy - 0.07 * s, cx + sx * 0.42 * s + 0.1 * s, noy + 0.07 * s], fill=(90, 60, 90))
        d.ellipse([cx + sx * 0.78 * s - 0.11 * s, noy + 0.12 * s, cx + sx * 0.78 * s + 0.11 * s, noy + 0.26 * s], fill=(240, 140, 170))
    # goo droplets on the head/back
    for k in range(drops):
        side = -1 if k % 2 == 0 else 1
        j = k // 2
        x = cx + side * (1.02 + 0.08 * j) * s
        y = cy + (0.05 + 0.32 * j) * s
        y += (t * 18 + k * 13) % (0.15 * s)
        drop(d, x, y, 0.09 * s, dropcol)


def carton(d, x, y, h, col, txt="MILK"):
    w = h * 0.55
    d.polygon([(x - w / 2, y - h * 0.62), (x, y - h * 0.85), (x + w / 2, y - h * 0.62)], fill=col, outline=OL)
    d.line([(x - w / 2, y - h * 0.62), (x, y - h * 0.85), (x + w / 2, y - h * 0.62)], fill=OL, width=7)
    d.rectangle([x - w / 2, y - h * 0.62, x + w / 2, y], fill=col, outline=OL, width=7)
    label(d, x, y - h * 0.3, txt, h * 0.2, WHITE, 5)


def bottle(d, x, y, h, col=WHITE, txt=""):
    w = h * 0.42
    d.rounded_rectangle([x - w * 0.18, y - h, x + w * 0.18, y - h * 0.82], radius=8, fill=(255, 200, 80), outline=OL, width=6)
    d.rounded_rectangle([x - w / 2, y - h * 0.82, x + w / 2, y], radius=int(w * 0.3), fill=col, outline=OL, width=7)
    if txt:
        label(d, x, y - h * 0.4, txt, h * 0.16, OL, 0)


def stamp(fr, x, y, txt, size=90, ang=-14, col=RED):
    w = max(1, int(size * 0.6 * len(txt) + 50)); h = int(size * 1.45)
    im = Image.new("RGBA", (w + 30, h + 30), (0, 0, 0, 0))
    dd = ImageDraw.Draw(im)
    dd.rounded_rectangle([15, 15, 15 + w, 15 + h], radius=14, outline=col, width=10, fill=(255, 255, 255, 210))
    dd.text((15 + w / 2, 15 + h / 2), txt, font=font(ANTON, max(1, int(size))), anchor="mm", fill=col)
    im = im.rotate(ang, resample=Image.BICUBIC, expand=True)
    fr.alpha_composite(im, (int(x - im.width / 2), int(y - im.height / 2)))


def tag(fr, x, y, txt, size=70, ang=0.0):
    w = max(1, int(size * 0.62 * len(txt) + 60)); h = int(size * 1.5)
    im = Image.new("RGBA", (w + 40, h + 40), (0, 0, 0, 0))
    dd = ImageDraw.Draw(im)
    dd.rounded_rectangle([20, 20, 20 + w, 20 + h], radius=18, fill=(255, 248, 225), outline=OL, width=7)
    dd.text((20 + w / 2, 20 + h / 2), txt, font=font(ANTON, max(1, int(size))), anchor="mm", fill=OL)
    im = im.rotate(ang, resample=Image.BICUBIC, expand=True)
    fr.alpha_composite(im, (int(x - im.width / 2), int(y - im.height / 2)))


def whale(d, cx, cy, s, t=0):
    s = max(20, s)
    lw = max(4, int(s * 0.035))
    def P(pts): return [(cx + x * s, cy + y * s) for x, y in pts]
    fl = 0.1 * math.sin(t * 3)
    tail = P([(-0.9, 0.0), (-1.25, -0.3 + fl), (-1.12, 0.0), (-1.25, 0.3 + fl)])
    d.polygon(tail, fill=WHALE, outline=OL); d.line(tail + [tail[0]], fill=OL, width=lw)
    body = P([(1.0, 0.05), (0.85, -0.25), (0.3, -0.34), (-0.4, -0.2), (-0.95, -0.03), (-0.95, 0.04), (-0.3, 0.2), (0.5, 0.3), (0.95, 0.22)])
    d.polygon(body, fill=WHALE, outline=OL); d.line(body + [body[0]], fill=OL, width=lw)
    belly = P([(0.95, 0.15), (0.5, 0.28), (-0.2, 0.18), (0.2, 0.12), (0.7, 0.12)])
    d.polygon(belly, fill=(200, 220, 240))
    for k in range(4):
        d.line(P([(0.75 - k * 0.12, 0.16), (0.55 - k * 0.12, 0.24)]), fill=(120, 150, 190), width=max(2, lw - 2))
    d.ellipse([cx + 0.62 * s - 0.05 * s, cy - 0.1 * s, cx + 0.62 * s + 0.05 * s, cy], fill=OL)
    d.line(P([(0.98, 0.08), (0.78, 0.12)]), fill=OL, width=lw)
    # spout
    for k in range(3):
        a = -math.pi / 2 + (k - 1) * 0.5
        d.line([(cx + 0.3 * s, cy - 0.34 * s), (cx + 0.3 * s + math.cos(a) * 0.3 * s, cy - 0.34 * s + math.sin(a) * 0.3 * s)], fill=(200, 235, 255), width=lw)


def germ(d, x, y, r, t):
    pts = []
    for k in range(16):
        a = k * math.pi / 8 + t
        rr = r * (1.25 if k % 2 else 0.9)
        pts.append((x + math.cos(a) * rr, y + math.sin(a) * rr))
    d.polygon(pts, fill=(120, 200, 80), outline=OL)
    d.ellipse([x - r * 0.35, y - r * 0.3, x - r * 0.05, y], fill=WHITE, outline=OL)
    d.ellipse([x + r * 0.05, y - r * 0.3, x + r * 0.35, y], fill=WHITE, outline=OL)
    d.arc([x - r * 0.3, y + r * 0.1, x + r * 0.3, y + r * 0.5], 200, 340, fill=OL, width=4)


def art_hippo(cy=1180, s=200, mode="hero"):
    def f(fr, d, lt, t):
        p = ease_out_back((lt - 0.1) / 0.45)
        if mode == "hero":
            p = 1.0  # frame 0 must already show the subject
        if p <= 0: return
        y = cy + (1 - p) * 250
        if mode == "hero":
            hippo(d, W / 2 - 90, y + 20, 300, t, mouth=0.75 + 0.2 * math.sin(t * 1.6))
            carton(d, W / 2 + 250, y - 130, 300, PINK)
            if lt > 2.0:
                stamp(fr, W / 2 + 240, y - 230, "NOPE", 80)
        elif mode == "white":
            hippo(d, W / 2 - 180, y + 120, 200 * p, t, smug=True)
            bottle(d, W / 2 + 220, y + 150, 330 * p, WHITE, "MILK")
            if lt > 0.5:
                check(d, W / 2 + 220, y - 250, 80)
            if lt > 1.6:
                d.rounded_rectangle([W / 2 - 370, y - 420, W / 2 - 30, y - 170], radius=30, fill=(40, 40, 60), outline=OL, width=8)
                label(d, W / 2 - 200, y - 330, "COUSIN", 66, WHITE)
                label(d, W / 2 - 200, y - 240, "???", 70, YELLOW)
        elif mode == "sweat":
            hippo(d, W / 2, y + 40, 300 * p, t, drops=6, dropcol=RED)
            tag(fr, W / 2 + 250, y - 330, "BLOOD?", 66, ang=-8)
            if lt > 0.9:
                d.line([(W / 2 + 130, y - 330), (W / 2 + 370, y - 330)], fill=RED, width=12)
        elif mode == "colors":
            stage = min(2, int(max(0, lt - 0.3) / 0.75))
            col = [CLEAR, RED, BROWN][stage]
            hippo(d, W / 2, y + 90, 270 * p, t, drops=6, dropcol=col)
            for k, c in enumerate([CLEAR, RED, BROWN]):
                x = W / 2 - 280 + k * 260
                on = k <= stage
                d.rounded_rectangle([x - 95, y - 420, x + 95, y - 290], radius=22, fill=c if on else (90, 90, 100), outline=OL, width=8)
                if k < 2:
                    d.polygon([(x + 110, y - 370), (x + 150, y - 355), (x + 110, y - 340)], fill=WHITE, outline=OL)
        elif mode == "river":
            hippo(d, W / 2 - 60, y + 80, 260 * p, t, body=False, blink=True)
            d.rectangle([40, y + 130, W - 150, y + 380], fill=WATER)
            for k in range(6):
                xx = 80 + k * 140 + 20 * math.sin(t * 2 + k)
                d.arc([xx, y + 110, xx + 110, y + 160], 200, 340, fill=(200, 240, 240), width=7)
            cx_, cy_ = W / 2 + 220, y - 250
            E(d, cx_, cy_, 120, 120, WHITE, 9)
            a = t * 4
            d.line([(cx_, cy_), (cx_ + math.cos(a) * 85, cy_ + math.sin(a) * 85)], fill=OL, width=9)
            d.line([(cx_, cy_), (cx_, cy_ - 60)], fill=OL, width=11)
            label(d, cx_, cy_ + 175, "16 H", 80, YELLOW)
        elif mode == "sunscreen":
            sx, sy = W / 2 + 280, y - 330
            E(d, sx, sy, 95, 95, (255, 214, 10), 8)
            hippo(d, W / 2 - 80, y + 120, 240 * p, t, drops=5, dropcol=RED, smug=True)
            for k in range(3):
                ph = (lt * 1.2 + k * 0.33) % 1
                x0, y0 = sx - 70, sy + 70
                x1, y1 = W / 2 - 60, y - 90
                bx, by = x0 + (x1 - x0) * min(1, ph * 2), y0 + (y1 - y0) * min(1, ph * 2)
                d.line([(x0, y0), (bx, by)], fill=(255, 230, 90), width=12)
                if ph > 0.5:
                    q = (ph - 0.5) * 2
                    d.line([(x1, y1), (x1 - 300 * q, y1 - 120 * q)], fill=(255, 230, 90), width=12)
            if lt > 0.9:
                for k in range(3):
                    gx = W / 2 - 360 + k * 110 - (lt - 0.9) * 120
                    germ(d, gx, y + 330 + 40 * k, 38, t * 2)
        elif mode == "you":
            d.line([(W / 2 - 60, y - 380), (W / 2 - 60, y + 360)], fill=WHITE, width=10)
            bottle(d, W / 2 - 280, y + 200, 360 * p, (255, 170, 70), "SPF")
            label(d, W / 2 - 280, y + 290, "YOU", 80, YELLOW)
            hippo(d, W / 2 + 210, y + 40, 150 * p, t, smug=True, drops=4, dropcol=RED)
            label(d, W / 2 + 210, y + 290, "HIPPO", 80, YELLOW)
        elif mode == "whale":
            d.line([(W / 2, y + 380), (W / 2, y + 120)], fill=BROWN, width=22)
            d.line([(W / 2, y + 130), (W / 2 - 250, y - 60)], fill=BROWN, width=18)
            d.line([(W / 2, y + 130), (W / 2 + 230, y - 60)], fill=BROWN, width=18)
            hippo(d, W / 2 - 270, y - 160, 150 * p, t)
            whale(d, W / 2 + 250, y - 180, 190 * p, t)
            if lt > 0.8:
                heart(d, W / 2, y - 330, 5, (255, 90, 120))
                label(d, W / 2, y + 250, "COUSINS", 84, YELLOW)
        elif mode == "quiz":
            hippo(d, W / 2, y + 90, 250 * p, t, drops=4, dropcol=RED)
            tag(fr, W / 2 - 230, y - 330, "SWEAT", 70, ang=8)
            tag(fr, W / 2 + 200, y - 330, "MILK", 70, ang=-8)
    return f
