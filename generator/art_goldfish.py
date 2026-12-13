"""Goldfish sticker illustration: chubby orange body, big double fan tail, dorsal fin, scale arcs,
huge googly eye, little 'o' mouth. Extras: fish bowl, red/blue paddles, maze, food lever + clock,
'3 SEC' brain bubble crossed out, birthday-candle '20'. Used in #12 (2026-12-14 batch). Own work, drawn in code."""
import math
from engine import *

ORG, ORG2, ORG3, FIN, OL = (255, 140, 30), (240, 100, 20), (255, 190, 90), (255, 170, 70), (0, 0, 0)
WATER = (120, 200, 255, 70)


def goldfish(d, cx, cy, s, t=0, look=-1, mouth=True):
    """cx, cy = body centre; s = body half-length. look=-1 faces left."""
    wag = math.sin(t * 6) * 0.18
    tx = cx - look * s * 0.85  # tail base
    # double fan tail
    for k, a0 in ((0, -0.55), (1, 0.55)):
        a = a0 + wag
        p1 = (tx - look * math.cos(a) * s * 0.95, cy + math.sin(a) * s * 0.95)
        p2 = (tx - look * math.cos(a * 0.3) * s * 0.75, cy + math.sin(a * 0.3) * s * 0.35)
        d.polygon([(tx, cy), p1, p2], fill=FIN, outline=OL, width=7)
    # dorsal + belly fins
    d.polygon([(cx - look * s * 0.35, cy - s * 0.48), (cx + look * s * 0.05, cy - s * 0.95 + math.sin(t * 4) * 8), (cx + look * s * 0.4, cy - s * 0.45)], fill=FIN, outline=OL, width=7)
    d.polygon([(cx, cy + s * 0.45), (cx + look * s * 0.15, cy + s * 0.8), (cx + look * s * 0.4, cy + s * 0.42)], fill=FIN, outline=OL, width=6)
    d.ellipse([cx - s, cy - s * 0.62, cx + s, cy + s * 0.62], fill=ORG, outline=OL, width=8)
    # belly highlight + scales
    d.ellipse([cx - s * 0.6, cy + s * 0.05, cx + s * 0.5, cy + s * 0.48], fill=ORG3)
    for r in range(2):
        for k in range(4):
            sx = cx - look * (-s * 0.35 + k * s * 0.22) - s * 0.08
            sy = cy - s * 0.25 + r * s * 0.28
            d.arc([sx, sy, sx + s * 0.18, sy + s * 0.18], 90 - look * 90 + 0, 270 - look * 90, fill=ORG2, width=5)
    # gill line
    gx = cx + look * s * 0.45
    d.arc([gx - s * 0.2, cy - s * 0.35, gx + s * 0.2, cy + s * 0.35], 90 + look * 90 - 70, 90 + look * 90 + 70, fill=OL, width=6)
    # big googly eye
    ex, ey, er = cx + look * s * 0.62, cy - s * 0.15, s * 0.22
    d.ellipse([ex - er, ey - er, ex + er, ey + er], fill=WHITE, outline=OL, width=6)
    pr = er * 0.55
    px = ex + look * er * 0.25 + math.sin(t * 1.3) * er * 0.12
    d.ellipse([px - pr, ey - pr, px + pr, ey + pr], fill=(25, 20, 20))
    d.ellipse([px - pr * 0.55, ey - pr * 0.7, px - pr * 0.1, ey - pr * 0.25], fill=WHITE)
    if mouth:
        mx = cx + look * s * 0.97
        mr = s * 0.07 * (1 + 0.3 * math.sin(t * 5))
        d.ellipse([mx - mr, cy + s * 0.12 - mr, mx + mr, cy + s * 0.12 + mr], fill=(150, 40, 30), outline=OL, width=5)


def bubbles(d, x, y, t, n=4, s=1.0):
    for k in range(n):
        ph = (t * 0.9 + k * 0.27) % 1
        r = (10 + k * 4) * s
        bx, by = x + math.sin(t * 3 + k) * 12, y - ph * 260 * s
        d.ellipse([bx - r, by - r, bx + r, by + r], outline=WHITE, width=4)


def bowl(d, cx, cy, r):
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=WATER, outline=OL, width=9)
    d.arc([cx - r * 0.75, cy - r * 0.75, cx + r * 0.75, cy + r * 0.75], 200, 250, fill=(255, 255, 255, 160), width=14)
    d.rounded_rectangle([cx - r * 0.45, cy - r * 0.98, cx + r * 0.45, cy - r * 0.85], radius=12, fill=(200, 235, 255), outline=OL, width=7)


def paddle(d, cx, cy, s, col, lab):
    d.rectangle([cx - s * 0.08, cy, cx + s * 0.08, cy + s * 1.2], fill=(160, 160, 170), outline=OL, width=6)
    d.rounded_rectangle([cx - s * 0.5, cy - s * 0.7, cx + s * 0.5, cy + s * 0.1], radius=int(s * 0.18), fill=col, outline=OL, width=8)
    fb = font(ANTON, max(1, int(s * 0.38)))
    d.text((cx, cy - s * 0.3), lab, font=fb, anchor="mm", fill=WHITE, stroke_width=5, stroke_fill=OL)


def maze(d, cx, cy, s, p=1.0):
    c = (60, 70, 120)
    d.rounded_rectangle([cx - s, cy - s, cx + s, cy + s], radius=30, fill=(200, 230, 250), outline=OL, width=9)
    walls = [((-1, -0.5), (0.4, -0.5)), ((-0.4, 0), (1, 0)), ((-1, 0.5), (0.3, 0.5)), ((0.4, -0.5), (0.4, -0.15)), ((-0.4, 0), (-0.4, 0.3))]
    for (a, b) in walls:
        d.line([(cx + a[0] * s, cy + a[1] * s), (cx + b[0] * s, cy + b[1] * s)], fill=c, width=22)
    # path dots
    path = [(-0.8, -0.8), (0.7, -0.8), (0.7, -0.25), (-0.7, -0.25), (-0.7, 0.25), (0.7, 0.25), (0.7, 0.8)]
    n = int(len(path) * p)
    for (x, y) in path[:n]:
        d.ellipse([cx + x * s - 14, cy + y * s - 14, cx + x * s + 14, cy + y * s + 14], fill=YELLOW, outline=OL, width=4)


def clock(d, cx, cy, r, t, hl=True):
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=WHITE, outline=OL, width=10)
    if hl:  # highlighted one-hour wedge
        d.pieslice([cx - r * 0.9, cy - r * 0.9, cx + r * 0.9, cy + r * 0.9], -90, -60, fill=(255, 214, 10))
    for k in range(12):
        a = k * math.pi / 6
        d.line([(cx + math.cos(a) * r * 0.8, cy + math.sin(a) * r * 0.8), (cx + math.cos(a) * r * 0.92, cy + math.sin(a) * r * 0.92)], fill=OL, width=7)
    a = -math.pi / 2 + t * 1.5
    d.line([(cx, cy), (cx + math.cos(a) * r * 0.7, cy + math.sin(a) * r * 0.7)], fill=OL, width=12)
    d.line([(cx, cy), (cx, cy - r * 0.45)], fill=OL, width=16)
    d.ellipse([cx - 16, cy - 16, cx + 16, cy + 16], fill=OL)


def lever(d, x, y, s, down=0.0):
    d.rounded_rectangle([x - s * 0.5, y, x + s * 0.5, y + s * 0.4], radius=18, fill=(150, 160, 175), outline=OL, width=8)
    a = -math.pi / 2 - 0.5 + down * 0.9
    tip = (x + math.cos(a) * s * 0.9, y + math.sin(a) * s * 0.9)
    d.line([(x, y + 10), tip], fill=OL, width=24)
    d.line([(x, y + 10), tip], fill=(200, 205, 215), width=12)
    d.ellipse([tip[0] - 34, tip[1] - 34, tip[0] + 34, tip[1] + 34], fill=(230, 50, 50), outline=OL, width=7)


def pellets(d, x, y, t, n=6):
    for k in range(n):
        ph = (t * 0.8 + k / n) % 1
        px, py = x + math.sin(k * 2.1) * 60, y + ph * 220
        d.ellipse([px - 13, py - 13, px + 13, py + 13], fill=(170, 110, 60), outline=OL, width=4)


def art_goldfish(cy=1340, s=300, mode="hero"):
    def f(fr, d, lt, t):
        p = ease_out_back((lt - 0.1) / 0.45)
        if p <= 0: return
        y = cy + (1 - p) * 250
        if mode == "hero":
            bowl(d, W / 2, y - 60, 430 * p)
            goldfish(d, W / 2 + 20, y - 40, s * 0.95 * p, t)
            bubbles(d, W / 2 - 300, y - 40, t, s=p)
        elif mode == "myth":
            goldfish(d, W / 2 + 170, y + 40, s * 0.75 * p, t)
            # thought bubble '3 SEC' crossed out
            bx, by, br = W / 2 - 230, y - 300, 190 * p
            for k, (ox, oy, rr) in enumerate(((120, 230, 22), (60, 180, 34))):
                d.ellipse([bx + ox * p - rr * p, by + oy * p - rr * p, bx + ox * p + rr * p, by + oy * p + rr * p], fill=WHITE, outline=OL, width=6)
            d.ellipse([bx - br, by - br * 0.75, bx + br, by + br * 0.75], fill=WHITE, outline=OL, width=8)
            fb = font(ANTON, max(1, int(110 * p)))
            d.text((bx, by), "3 SEC", font=fb, anchor="mm", fill=(40, 40, 40))
            if lt > 0.5:
                d.line([(bx - br * 0.8, by + br * 0.5), (bx + br * 0.8, by - br * 0.5)], fill=(230, 50, 50), width=22)
        elif mode == "paddles":
            paddle(d, W / 2 - 230, y - 260, 230 * p, (225, 45, 45), "RED")
            paddle(d, W / 2 + 230, y - 260, 230 * p, (45, 95, 230), "BLUE")
            goldfish(d, W / 2 - 30, y + 210, s * 0.62 * p, t, look=-1)
            if lt > 0.6:
                pellets(d, W / 2 - 230, y - 120, t, 4)
        elif mode == "remember":
            goldfish(d, W / 2, y, s * 0.9 * p, t)
            paddle(d, W / 2 - 300, y - 420, 150 * p, (225, 45, 45), "RED")
            check(d, W / 2 - 300, y - 500, 55 * p)
            d.text((W / 2 + 300, y - 380), "!", font=font(ANTON, max(1, int(220 * p))), anchor="mm", fill=YELLOW, stroke_width=10, stroke_fill=OL)
        elif mode == "maze":
            maze(d, W / 2, y - 120, 360 * p, min(1, max(0, (lt - 0.3) / 1.6)))
            goldfish(d, W / 2 + 270, y + 330, s * 0.42 * p, t)
        elif mode == "lever":
            clock(d, W / 2 - 230, y - 220, 190 * p, 0, hl=True)
            lever(d, W / 2 + 250, y - 40, 300 * p, down=0)
            goldfish(d, W / 2 - 40, y + 260, s * 0.55 * p, t, look=1)
            d.text((W / 2 - 230, y + 20), "1 HOUR", font=font(ANTON, max(1, int(80 * p))), anchor="mm", fill=YELLOW, stroke_width=7, stroke_fill=OL)
        elif mode == "ontime":
            push = max(0, math.sin(t * 4))
            clock(d, W / 2 + 240, y - 330, 150 * p, t * 0.2, hl=True)
            lever(d, W / 2 - 60, y - 80, 300 * p, down=push)
            goldfish(d, W / 2 + 230, y + 170, s * 0.6 * p, t, look=-1)
            pellets(d, W / 2 - 60, y + 40, t, 5)
        elif mode == "twenty":
            goldfish(d, W / 2, y + 60, s * 0.85 * p, t)
            fb = font(ANTON, max(1, int(330 * p)))
            d.text((W / 2, y - 400), "20", font=fb, anchor="mm", fill=YELLOW, stroke_width=14, stroke_fill=OL)
            d.text((W / 2, y - 210), "YEARS", font=font(ANTON, max(1, int(90 * p))), anchor="mm", fill=WHITE, stroke_width=8, stroke_fill=OL)
        elif mode == "quiz":
            bowl(d, W / 2, y - 40, 400 * p)
            goldfish(d, W / 2, y - 20, s * 0.85 * p, t, look=1)
            q = font(ANTON, max(1, int(220 * p)))
            d.text((W / 2 + 300, y - 560), "?", font=q, fill=YELLOW, stroke_width=10, stroke_fill=OL)
    return f


if __name__ == "__main__":
    ims = []
    for nm in ("hero", "myth", "paddles", "remember", "maze", "lever", "ontime", "twenty", "quiz"):
        fr = Image.new("RGBA", (W, H), (20, 70, 120, 255)); d = ImageDraw.Draw(fr)
        art_goldfish(mode=nm)(fr, d, 1.8, 0.4)
        ims.append(fr.convert("RGB").resize((270, 480)))
    sh = Image.new("RGB", (270 * len(ims), 480))
    for i, im in enumerate(ims): sh.paste(im, (i * 270, 0))
    sh.save("/tmp/claude-0/goldfish_art.jpg")
