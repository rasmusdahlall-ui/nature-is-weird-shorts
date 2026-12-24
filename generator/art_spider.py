"""Spider + generic sleeper sticker illustrations (own design, drawn in code).
Spider: round fuzzy brown house-spider body, 8 jointed legs, 8 shiny eyes (2 big + 6 small), friendly smile.
Sleeper: generic cartoon person (no likeness) in a bed, open-mouthed snore, blanket.
Modes: hero (sleeper in bed + big spider + 'x8' struck out), tilt (spider head tilt + '?'),
rock (tiny spider vs huge snoring blanket mountain), vibes (pulse rings from sleeper, spider backs off with NOPE sign),
plate (spider with an empty plate on a pillow, shrug), magazine (old fake-fact page with byline, 'TEST?' stamp),
anagram (letter tiles LISA BIRGIT HOLST fly into THIS IS A BIG TROLL), quiz (spider holds YES / NO signs, sleeper behind).
Used in #23 (2026-12-25 batch)."""
import math
from engine import *

OL = (0, 0, 0)
BODY, BODY2, LEG = (120, 84, 60), (92, 62, 44), (80, 54, 38)
SKIN, HAIR = (240, 196, 160), (70, 50, 40)
BLANKET, BLANKET2, PILLOW = (90, 150, 220), (60, 110, 180), (240, 240, 250)
REDX = (230, 40, 50)


def label(d, x, y, txt, size=60, col=WHITE, sw=7):
    d.text((x, y), txt, font=font(ANTON, max(1, int(size))), anchor="mm", fill=col, stroke_width=sw, stroke_fill=OL)


def spider(d, cx, cy, r, t=0, tilt=0.0, shrug=False, back=0.0, smile=True):
    """front-view spider centred at (cx, cy), body radius r."""
    lw = max(4, int(r * 0.09))
    for sd in (-1, 1):
        for k in range(4):
            a = (-0.55 + k * 0.42) + 0.06 * math.sin(t * 6 + k + sd)
            kx = cx + sd * r * (1.25 + 0.1 * k) * math.cos(a)
            ky = cy - r * 0.9 * math.sin(-a) - r * 0.35
            if shrug and k == 0:
                ky -= r * 0.4
            fx = kx + sd * r * 0.45
            fy = cy + r * (0.55 + 0.32 * k) + back * r * 0.1
            sx, sy = cx + sd * r * 0.55, cy + r * 0.05 * k
            d.line([(sx, sy), (kx, ky), (fx, fy)], fill=OL, width=lw + 6, joint="curve")
            d.line([(sx, sy), (kx, ky), (fx, fy)], fill=LEG, width=lw, joint="curve")
    d.ellipse([cx - r * 0.75, cy + r * 0.1, cx + r * 0.75, cy + r * 1.35], fill=BODY2, outline=OL, width=lw)  # abdomen
    d.ellipse([cx - r, cy - r * 0.85, cx + r, cy + r * 0.75], fill=BODY, outline=OL, width=lw)
    # fuzz
    for k in range(14):
        a = k / 14 * 2 * math.pi
        x0, y0 = cx + math.cos(a) * r * 0.98, cy - r * 0.05 + math.sin(a) * r * 0.78
        d.line([(x0, y0), (x0 + math.cos(a) * r * 0.1, y0 + math.sin(a) * r * 0.1)], fill=OL, width=max(2, int(r * 0.04)))
    tx = tilt * r * 0.15
    blink = 1.7 < (t % 3.1) < 1.84
    # 2 big eyes + 6 small
    for sd in (-1, 1):
        ex, ey, er = cx + sd * r * 0.3 + tx, cy - r * 0.2 + sd * tilt * r * 0.05, r * 0.22
        if blink:
            d.line([(ex - er, ey), (ex + er, ey)], fill=OL, width=max(3, int(r * 0.06)))
        else:
            d.ellipse([ex - er, ey - er, ex + er, ey + er], fill=(20, 16, 20), outline=OL, width=4)
            d.ellipse([ex - er * 0.6, ey - er * 0.65, ex - er * 0.1, ey - er * 0.15], fill=WHITE)
        for j, (ox, oy, rr) in enumerate(((0.62, -0.42, 0.1), (0.78, -0.15, 0.09), (0.14, -0.55, 0.09))):
            x, y, q = cx + sd * r * ox + tx, cy + r * oy, r * rr
            d.ellipse([x - q, y - q, x + q, y + q], fill=(20, 16, 20), outline=OL, width=3)
            d.ellipse([x - q * 0.5, y - q * 0.6, x, y - q * 0.1], fill=WHITE)
    my = cy + r * 0.25
    if smile:
        d.arc([cx - r * 0.3 + tx, my - r * 0.15, cx + r * 0.3 + tx, my + r * 0.2], 15, 165, fill=OL, width=max(3, int(r * 0.06)))
    else:
        d.line([(cx - r * 0.2 + tx, my + r * 0.05), (cx + r * 0.2 + tx, my + r * 0.05)], fill=OL, width=max(3, int(r * 0.06)))
    for sd in (-1, 1):  # little fangs (cute)
        d.polygon([(cx + sd * r * 0.12 + tx, my + r * 0.12), (cx + sd * r * 0.04 + tx, my + r * 0.12), (cx + sd * r * 0.08 + tx, my + r * 0.24)], fill=WHITE, outline=OL)


def bed(d, cx, cy, s, t=0, snore=True, huge=False):
    """sleeper in a bed seen from the foot end-ish; centred at (cx, cy); s ~ width/2."""
    breathe = 1 + 0.03 * math.sin(t * 2.2)
    if not huge:
        d.rounded_rectangle([cx - s, cy - s * 0.2, cx + s, cy + s * 0.55], radius=int(s * 0.08), fill=(150, 100, 70), outline=OL, width=8)
    # pillow + head
    px, py = cx - s * 0.55, cy - s * 0.3
    d.rounded_rectangle([px - s * 0.38, py - s * 0.2, px + s * 0.38, py + s * 0.2], radius=int(s * 0.12), fill=PILLOW, outline=OL, width=6)
    hr = s * 0.22
    hx, hy = px, py - s * 0.05
    d.ellipse([hx - hr, hy - hr, hx + hr, hy + hr], fill=SKIN, outline=OL, width=6)
    d.chord([hx - hr, hy - hr, hx + hr, hy + hr * 0.6], 180, 360, fill=HAIR, outline=OL, width=5)
    for sd in (-1, 1):
        d.arc([hx + sd * hr * 0.42 - hr * 0.18, hy - hr * 0.02, hx + sd * hr * 0.42 + hr * 0.18, hy + hr * 0.25], 200, 340, fill=OL, width=max(3, int(s * 0.015)))
    mo = hr * (0.18 + (0.08 * math.sin(t * 2.2) if snore else 0))
    d.ellipse([hx - hr * 0.18, hy + hr * 0.45 - mo, hx + hr * 0.18, hy + hr * 0.45 + mo], fill=(90, 30, 40), outline=OL, width=4)
    # blanket hill
    bh = s * 0.45 * breathe
    d.chord([cx - s * 0.95, cy - bh, cx + s * 0.98, cy + bh * 0.9], 180, 360, fill=BLANKET, outline=OL, width=8)
    d.rectangle([cx - s * 0.95, cy - 2, cx + s * 0.98, cy + s * 0.25], fill=BLANKET, outline=OL, width=8)
    for k in range(3):
        x = cx - s * 0.5 + k * s * 0.5
        d.line([(x, cy - bh * 0.7), (x + s * 0.1, cy + s * 0.2)], fill=BLANKET2, width=max(4, int(s * 0.02)))
    if snore:
        for k in range(3):
            ph = (t * 0.8 + k * 0.33) % 1.0
            label(d, hx + s * 0.1 + ph * s * 0.5, hy - hr - ph * s * 0.5, "z", s * (0.12 + 0.06 * k), (255, 255, 255))


def bedroom(d, y, t):
    """moon window (top-right of the scene band)."""
    wx, wy = W - 270, y - 520
    d.rounded_rectangle([wx - 120, wy - 120, wx + 120, wy + 120], radius=20, fill=(30, 30, 80), outline=OL, width=8)
    d.ellipse([wx - 55, wy - 55, wx + 55, wy + 55], fill=(250, 230, 140), outline=OL, width=5)
    d.ellipse([wx - 25, wy - 70, wx + 75, wy + 35], fill=(30, 30, 80))
    d.line([(wx, wy - 120), (wx, wy + 120)], fill=OL, width=6)


def sign(d, x, y, w, h, txt, col, txtcol=WHITE):
    d.line([(x, y + h * 0.5), (x, y + h * 1.4)], fill=OL, width=14)
    d.line([(x, y + h * 0.5), (x, y + h * 1.4)], fill=(170, 120, 70), width=8)
    d.rounded_rectangle([x - w / 2, y - h / 2, x + w / 2, y + h / 2], radius=16, fill=col, outline=OL, width=8)
    label(d, x, y, txt, h * 0.55, txtcol)


SRC, DST = "LISA BIRGIT HOLST", "THIS IS A BIG TROLL"


def tile_pos(s, i, cy, size):
    """x, y of char i in string s laid out in rows split at spaces (max 2 words per row)."""
    words = s.split(" ")
    rows = [" ".join(words[k:k + 2]) for k in range(0, len(words), 2)] if len(s) > 12 else [s]
    if s == SRC:
        rows = ["LISA", "BIRGIT", "HOLST"]
    if s == DST:
        rows = ["THIS IS", "A BIG", "TROLL"]
    k = 0
    for ri, row in enumerate(rows):
        for ci, ch in enumerate(row):
            if ch == " ": continue
            if k == i:
                x = W / 2 + (ci - (len(row) - 1) / 2) * size * 1.08
                return x, cy + (ri - 1) * size * 1.25
            k += 1
    return W / 2, cy


def anagram_map():
    src = [c for c in SRC if c != " "]; dst = [c for c in DST if c != " "]
    used = [False] * len(dst); m = []
    for c in src:
        j = next(j for j in range(len(dst)) if not used[j] and dst[j] == c)
        used[j] = True; m.append(j)
    return src, m


def art_spider(cy=1180, s=320, mode="hero"):
    def f(fr, d, lt, t):
        p = ease_out_back((lt - 0.1) / 0.45)
        if mode == "hero":
            p = 1.0  # frame 0 must already show the subject
        if p <= 0: return
        y = cy + (1 - p) * 250
        if mode == "hero":
            bed(d, W / 2 + 170, y + 260, 340, t)
            spider(d, 300, y - 150, 145, t)
            # x8 struck out
            hx, hy = W / 2 + 40, y - 330
            label(d, hx, hy, "x8", 150, WHITE)
            d.ellipse([hx - 120, hy - 120, hx + 120, hy + 120], outline=REDX, width=18)
            d.line([(hx - 85, hy + 85), (hx + 85, hy - 85)], fill=REDX, width=18)
        elif mode == "tilt":
            spider(d, W / 2, y - 20, 230 * p, t, tilt=math.sin(min(1.0, lt / 0.5) * 1.57) * 1.4)
            if lt > 0.5:
                label(d, W / 2 + 280, y - 320, "?", 200, YELLOW)
        elif mode == "rock":
            bed(d, W / 2 + 30, y + 160, 440, t, huge=True)
            spider(d, W / 2 - 360, y + 290, 55 * p, t)
            if lt > 0.6:
                label(d, W / 2 + 120, y - 330, "BIG ROCK", 90, YELLOW)
        elif mode == "vibes":
            bed(d, W / 2 + 160, y + 220, 330, t)
            for k in range(4):
                ph = (lt * 0.9 + k * 0.25) % 1.0
                rr = 80 + ph * 520
                d.ellipse([W / 2 + 160 - 190 - rr, y + 80 - rr * 0.7, W / 2 + 160 - 190 + rr, y + 80 + rr * 0.7], outline=(255, 230, 120, int(200 * (1 - ph))), width=10)
            bx = W / 2 - 300 - min(1.0, lt / 1.2) * 60
            spider(d, bx, y - 120, 120 * p, t, back=1.0, smile=False)
            if lt > 0.7:
                sign(d, bx - 10, y - 380, 260, 110, "NOPE", REDX)
        elif mode == "plate":
            d.rounded_rectangle([W / 2 - 380, y + 60, W / 2 + 380, y + 330], radius=60, fill=PILLOW, outline=OL, width=8)
            d.ellipse([W / 2 + 40, y + 120, W / 2 + 340, y + 240], fill=WHITE, outline=OL, width=8)
            d.ellipse([W / 2 + 100, y + 145, W / 2 + 280, y + 215], outline=(200, 200, 210), width=5)
            spider(d, W / 2 - 170, y - 110, 160 * p, t, shrug=lt > 0.6, smile=False)
            if lt > 0.7:
                label(d, W / 2 + 190, y + 20, "EMPTY", 80, YELLOW)
        elif mode == "magazine":
            rot = 0
            x0, y0 = W / 2 - 330, y - 420
            d.rectangle([x0 + 24, y0 + 24, x0 + 684, y0 + 864], fill=(0, 0, 0, 90))
            d.rectangle([x0, y0, x0 + 660, y0 + 840], fill=(245, 238, 215), outline=OL, width=8)
            label(d, x0 + 330, y0 + 72, "SPIDER FACT!", 82, (200, 60, 40))
            for k in range(9):
                yy = y0 + 210 + k * 48
                d.line([(x0 + 60, yy), (x0 + 600 - (k % 3) * 70, yy)], fill=(150, 140, 120), width=12)
            spider(d, x0 + 330, y0 + 690, 85, t)
            label(d, x0 + 330, y0 + 162, "by L. B. HOLST", 44, (60, 60, 60), sw=0)
            if lt > 0.8:
                sp = ease_out_back((lt - 0.8) / 0.3)
                d.rounded_rectangle([W / 2 + 130 - 160 * sp, y - 470 - 70 * sp, W / 2 + 130 + 160 * sp, y - 470 + 70 * sp], radius=18, outline=REDX, width=14)
                label(d, W / 2 + 130, y - 470, "TEST?", 100 * sp, REDX)
        elif mode == "anagram":
            src, m = anagram_map()
            q = max(0.0, min(1.0, (lt - 0.9) / 1.1))
            qe = q * q * (3 - 2 * q)
            size = 96
            for i, c in enumerate(src):
                ax, ay = tile_pos(SRC, i, y - 140, size)
                bx, by = tile_pos(DST, m[i], y - 140, size)
                x = ax + (bx - ax) * qe
                yy = ay + (by - ay) * qe - math.sin(qe * math.pi) * 120
                col = YELLOW if q >= 1 else WHITE
                d.rounded_rectangle([x - size * 0.48, yy - size * 0.55, x + size * 0.48, yy + size * 0.55], radius=12, fill=col, outline=OL, width=6)
                label(d, x, yy + 2, c, size * 0.72, (25, 20, 40), sw=0)
            if q >= 1:
                label(d, W / 2, y + 290, "LOL", 110, YELLOW)
        elif mode == "quiz":
            bed(d, W / 2 + 140, y + 260, 300, t)
            spider(d, W / 2 - 120, y - 120, 140, t)
            sign(d, W / 2 - 400, y - 330, 230, 110, "YES", (60, 180, 90))
            sign(d, W / 2 + 160, y - 330, 230, 110, "NO", REDX)
    return f


if __name__ == "__main__":
    ims = []
    for nm in ("hero", "tilt", "rock", "vibes", "plate", "magazine", "anagram", "quiz"):
        fr = Image.new("RGBA", (W, H), (20, 18, 60, 255)); d = ImageDraw.Draw(fr)
        art_spider(mode=nm)(fr, d, 2.4, 0.4)
        ims.append(fr.convert("RGB").resize((270, 480)))
    sh = Image.new("RGB", (270 * len(ims), 480))
    for i, im in enumerate(ims): sh.paste(im, (i * 270, 0))
    sh.save("/tmp/claude-0/spider_art.jpg")
