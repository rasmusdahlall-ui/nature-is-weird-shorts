"""Poinsettia sticker illustration: terracotta pot wrapped in gold foil, two layers of pointed red bracts, dark green leaves
underneath, a cluster of tiny yellow-green cyathia (the real flowers) in the centre. Side character: the orange cat from
art_cat.py (our own code).
Modes: hero (plant + cat peeking, frame-0 ready), petals (one bract zoomed, 'PETAL?'), skull (cartoon skull gets a red X),
cases (folders stack + counter, big 0), salad (giant bowl of leaves + fork), shelf (plant up high, cat sulks below),
center (close-up of the yellow dots with arrows), night (box + moon, then sleep mask), quiz (X'd skull OR red leaf).
Used in #18 (2026-12-20 batch). Own work, drawn in code."""
import math
from engine import *
from art_cat import cat

RED, RED2, GREEN, GREEN2, OL = (214, 32, 48), (160, 20, 36), (40, 120, 60), (26, 86, 44), (0, 0, 0)
DOT, DOT2 = (250, 214, 60), (150, 200, 60)
POT, POT2, FOIL = (196, 104, 60), (150, 76, 40), (232, 186, 110)
BONE = (245, 240, 225)


def leaf(d, x, y, ang, L, w, fill, out=OL, ow=6):
    """pointed leaf from base (x, y) toward angle ang (deg)."""
    a = math.radians(ang); ca, sa = math.cos(a), math.sin(a); px, py = -sa, ca
    pts = [(x, y)]
    for k, (f, ww) in enumerate(((0.25, 0.75), (0.5, 1.0), (0.75, 0.7))):
        pts.append((x + ca * L * f + px * w * ww, y + sa * L * f + py * w * ww))
    pts.append((x + ca * L, y + sa * L))
    for f, ww in ((0.75, 0.7), (0.5, 1.0), (0.25, 0.75)):
        pts.append((x + ca * L * f - px * w * ww, y + sa * L * f - py * w * ww))
    d.polygon(pts, fill=fill, outline=out)
    if ow:
        d.line(pts + [pts[0]], fill=out, width=ow, joint="curve")
    d.line([(x, y), (x + ca * L * 0.85, y + sa * L * 0.85)], fill=tuple(max(0, c - 50) for c in fill), width=max(1, int(w * 0.12)))


def flower(d, cx, cy, s, t=0, red=True, dots=True):
    """bract rosette centred (cx, cy), radius ~s."""
    wob = 3 * math.sin(t * 2)
    for k in range(6):  # green leaves under
        leaf(d, cx, cy, k * 60 + 30 + wob, s * 1.15, s * 0.28, GREEN)
    c1, c2 = (RED, RED2) if red else (GREEN, GREEN2)
    for k in range(7):
        leaf(d, cx, cy, k * 360 / 7 - 90 + wob, s, s * 0.26, c2)
    for k in range(6):
        leaf(d, cx, cy, k * 60 - 60 + wob, s * 0.72, s * 0.22, c1)
    if dots:
        for k in range(7):
            a = k * 2 * math.pi / 7
            r = s * 0.12
            x, y = cx + math.cos(a) * s * 0.13, cy + math.sin(a) * s * 0.13
            d.ellipse([x - r * 0.55, y - r * 0.55, x + r * 0.55, y + r * 0.55], fill=DOT, outline=OL, width=4)
            d.ellipse([x - r * 0.2, y - r * 0.2, x + r * 0.2, y + r * 0.2], fill=DOT2)


def plant(d, cx, cy, s, t=0, red=True, mask=False):
    """pot base at cy + s*0.95; flowers above."""
    # pot
    d.polygon([(cx - s * 0.55, cy + s * 0.35), (cx + s * 0.55, cy + s * 0.35), (cx + s * 0.42, cy + s * 0.98), (cx - s * 0.42, cy + s * 0.98)], fill=POT, outline=OL)
    d.line([(cx - s * 0.55, cy + s * 0.35), (cx + s * 0.55, cy + s * 0.35), (cx + s * 0.42, cy + s * 0.98), (cx - s * 0.42, cy + s * 0.98), (cx - s * 0.55, cy + s * 0.35)], fill=OL, width=8)
    d.rounded_rectangle([cx - s * 0.62, cy + s * 0.28, cx + s * 0.62, cy + s * 0.5], radius=int(s * 0.08), fill=FOIL, outline=OL, width=7)
    d.line([(cx - s * 0.4, cy + s * 0.36), (cx - s * 0.3, cy + s * 0.45)], fill=WHITE, width=6)
    flower(d, cx - s * 0.42, cy + s * 0.05, s * 0.48, t + 1, red, True)
    flower(d, cx + s * 0.42, cy + s * 0.05, s * 0.48, t + 2, red, True)
    flower(d, cx, cy - s * 0.25, s * 0.62, t, red, True)
    if mask:
        my = cy - s * 0.25
        d.rounded_rectangle([cx - s * 0.5, my - s * 0.14, cx + s * 0.5, my + s * 0.14], radius=int(s * 0.14), fill=(120, 80, 200), outline=OL, width=7)
        for side in (-1, 1):
            d.arc([cx + side * s * 0.22 - s * 0.12, my - s * 0.08, cx + side * s * 0.22 + s * 0.12, my + s * 0.1], 20, 160, fill=WHITE, width=6)


def skull(d, cx, cy, s):
    d.ellipse([cx - s, cy - s, cx + s, cy + s * 0.7], fill=BONE, outline=OL, width=8)
    d.rounded_rectangle([cx - s * 0.55, cy + s * 0.4, cx + s * 0.55, cy + s * 1.05], radius=int(s * 0.15), fill=BONE, outline=OL, width=8)
    for side in (-1, 1):
        d.ellipse([cx + side * s * 0.42 - s * 0.26, cy - s * 0.2, cx + side * s * 0.42 + s * 0.26, cy + s * 0.25], fill=OL)
    d.polygon([(cx, cy + s * 0.28), (cx - s * 0.1, cy + s * 0.48), (cx + s * 0.1, cy + s * 0.48)], fill=OL)
    for k in (-1, 0, 1):
        d.line([(cx + k * s * 0.2, cy + s * 0.62), (cx + k * s * 0.2, cy + s * 1.0)], fill=OL, width=6)


def big_x(d, cx, cy, s, k=1.0):
    for a, b in (((-1, -1), (1, 1)), ((1, -1), (-1, 1))):
        p0 = (cx + a[0] * s, cy + a[1] * s); p1 = (cx + a[0] * s + (b[0] - a[0]) * s * k, cy + a[1] * s + (b[1] - a[1]) * s * k)
        d.line([p0, p1], fill=OL, width=int(s * 0.32))
        d.line([p0, p1], fill=(235, 50, 50), width=int(s * 0.2))


def label(d, x, y, txt, size=60, col=WHITE):
    d.text((x, y), txt, font=font(ANTON, max(1, int(size))), anchor="mm", fill=col, stroke_width=7, stroke_fill=OL)


def art_poinsettia(cy=1220, s=330, mode="hero"):
    def f(fr, d, lt, t):
        p = ease_out_back((lt - 0.1) / 0.45)
        if mode == "hero":
            p = 1.0  # frame 0 must already show the plant
        if p <= 0: return
        y = cy + (1 - p) * 250
        if mode == "hero":
            plant(d, W / 2 + 40, y - 20, s * 1.05, t)
            cat(fr, d, 150, y + 260, s * 0.5, t, mouth="purr", look=0.6)
            if lt > 2.6:
                label(d, W / 2 + 330, y - 420, "?!", max(1, 110 * ease_out_back((lt - 2.6) / 0.35)), YELLOW)
        elif mode == "petals":
            flower(d, W / 2, y - 40, s * 1.25 * p, t, True, True)
            if lt > 0.5:
                q = ease_out_back((lt - 0.5) / 0.35)
                label(d, W / 2, y + s * 1.0, "PETALS?", max(1, 100 * q), YELLOW)
        elif mode == "skull":
            skull(d, W / 2, y - 120, s * 0.75 * p)
            leaf(d, W / 2 + 280, y + 200, -60, s * 0.7, s * 0.2, RED)
            if lt > 1.0:
                big_x(d, W / 2, y - 60, s * 0.85, min(1.0, (lt - 1.0) / 0.3))
                label(d, W / 2, y + s * 0.8, "MYTH", 110, YELLOW)
        elif mode == "cases":
            n = int(min(1.0, lt / 1.6) * 12)
            for k in range(n):
                fx, fy = W / 2 - 260 + (k % 2) * 30, y + 320 - k * 48
                d.rounded_rectangle([fx - 150, fy - 30, fx + 150, fy + 30], radius=10, fill=(236, 200, 120), outline=OL, width=6)
            cnt = int(min(1.0, lt / 1.6) * 22793)
            label(d, W / 2 - 250, y - 380, f"{cnt:,}", 100, WHITE)
            label(d, W / 2 - 250, y - 290, "CASES", 60, WHITE)
            if lt > 1.8:
                q = ease_out_back((lt - 1.8) / 0.4)
                label(d, W / 2 + 230, y - 40, "0", max(1, 380 * q), YELLOW)
                label(d, W / 2 + 230, y + 230, "DEATHS", 70, WHITE)
        elif mode == "salad":
            bx, by = W / 2, y + 140
            for k in range(26):
                a = k * 0.9 + 0.3
                leaf(d, bx + math.cos(a) * (60 + k * 9), by - 60 - (k % 5) * 40 - k * 6, (k * 47) % 360, s * 0.42, s * 0.12, RED if k % 3 else GREEN, ow=4)
            d.chord([bx - s * 1.2, by - s * 0.7, bx + s * 1.2, by + s * 0.9], 0, 180, fill=(230, 236, 245), outline=OL, width=9)
            d.line([(bx + s * 0.6, by - s * 1.3), (bx + s * 0.95, by - s * 0.2)], fill=(190, 190, 200), width=22)
            label(d, bx, by + s * 0.45, "500+", 130, YELLOW)
        elif mode == "shelf":
            d.rounded_rectangle([W / 2 - 360, y - 100, W / 2 + 360, y - 60], radius=10, fill=(150, 100, 60), outline=OL, width=7)
            plant(d, W / 2 + 120, y - 100 - s * 0.6 * 0.98, s * 0.6, t)
            cat(fr, d, W / 2 - 180, y + 330, s * 0.55 * p, t, mouth="purr", look=-0.5)
            if lt > 0.9:
                label(d, W / 2 + 40, y + 120, "hmph", 66)
            if lt > 1.6:
                label(d, W / 2 + 300, y - 470, "UP HIGH", 74, YELLOW)
        elif mode == "center":
            flower(d, W / 2, y - 60, s * 1.5 * p, t, True, False)
            for k in range(7):
                a = k * 2 * math.pi / 7
                r = s * 0.17
                gl = 0.5 + 0.5 * math.sin(t * 4 + k)
                x, yy = W / 2 + math.cos(a) * s * 0.2, y - 60 + math.sin(a) * s * 0.2
                d.ellipse([x - r * (1 + 0.3 * gl), yy - r * (1 + 0.3 * gl), x + r * (1 + 0.3 * gl), yy + r * (1 + 0.3 * gl)], fill=(255, 240, 150, 90))
                d.ellipse([x - r * 0.6, yy - r * 0.6, x + r * 0.6, yy + r * 0.6], fill=DOT, outline=OL, width=5)
            if lt > 0.8:
                for side in (-1, 1):
                    d.line([(W / 2 + side * 330, y - 480), (W / 2 + side * 110, y - 150)], fill=YELLOW, width=16)
                label(d, W / 2, y - 500, "REAL FLOWERS", 80, YELLOW)
        elif mode == "night":
            d.ellipse([W - 270, y - 420, W - 110, y - 260], fill=(240, 236, 210), outline=OL, width=7)
            d.ellipse([W - 230, y - 440, W - 70, y - 280], fill=(70, 22, 54))
            boxed = lt < 1.5
            if boxed:
                plant(d, W / 2, y - 40, s * 0.9 * p, t, red=False)
                d.rounded_rectangle([W / 2 - s * 0.85, y - s * 1.0, W / 2 + s * 0.85, y + s * 0.95], radius=14, fill=(180, 130, 80), outline=OL, width=9)
                d.line([(W / 2 - s * 0.85, y - s * 0.6), (W / 2 + s * 0.85, y - s * 0.6)], fill=OL, width=6)
                label(d, W / 2, y, "14 H DARK", 90, WHITE)
                label(d, W / 2 + 260, y - s * 1.3, "zzz", 80, WHITE)
            else:
                plant(d, W / 2, y - 40, s * 0.9, t, red=True, mask=True)
                label(d, W / 2, y + s * 0.9, "BEAUTY SLEEP", 90, YELLOW)
        elif mode == "quiz":
            skull(d, W / 2 - 230, y - 80, s * 0.42 * p)
            big_x(d, W / 2 - 230, y - 50, s * 0.5, 1.0)
            leaf(d, W / 2 + 230, y + 80, -90, s * 0.9 * p, s * 0.26, RED)
            label(d, W / 2 - 230, y + 260, "POISON", 76, YELLOW)
            label(d, W / 2 + 230, y + 260, "PETALS", 76, YELLOW)
            label(d, W / 2, y - 60, "or", 70)
    return f


if __name__ == "__main__":
    ims = []
    for nm in ("hero", "petals", "skull", "cases", "salad", "shelf", "center", "night", "quiz"):
        fr = Image.new("RGBA", (W, H), (52, 16, 40, 255)); d = ImageDraw.Draw(fr)
        art_poinsettia(mode=nm)(fr, d, 2.4, 0.4)
        ims.append(fr.convert("RGB").resize((270, 480)))
    sh = Image.new("RGB", (270 * len(ims), 480))
    for i, im in enumerate(ims): sh.paste(im, (i * 270, 0))
    sh.save("/tmp/claude-0/poinsettia_art.jpg")
