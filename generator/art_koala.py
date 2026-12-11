"""Koala sticker illustration: big round grey head, huge fluffy ears with white tufts, oversized
black spoon nose, small sleepy eyes, white chest, chunky arms with dark claws. Extras: a big
fingerprint whorl, a microscope, a eucalyptus branch with leaves, a 'low battery' icon, a joey and a
soft 'pap' blob. Used in #10 (2026-12-12 batch). Own work, drawn in code."""
import math
from engine import *

FUR, FUR2, CREAM, NOSE, OL = (150, 156, 166), (118, 124, 136), (244, 240, 232), (34, 30, 36), (0, 0, 0)
LEAF, LEAF2, BARK = (120, 176, 150), (86, 140, 118), (120, 84, 56)


def koala(d, cx, cy, s, t=0, sleep=False, hold=False):
    w = max(5, int(s * 0.024))
    # body
    d.ellipse([cx - s * 0.55, cy + s * 0.15, cx + s * 0.55, cy + s * 1.15], fill=FUR, outline=OL, width=w)
    d.ellipse([cx - s * 0.3, cy + s * 0.35, cx + s * 0.3, cy + s * 1.05], fill=CREAM)
    # ears (big fluffy discs, with white tufts)
    for side in (-1, 1):
        ex, ey = cx + side * s * 0.52, cy - s * 0.32
        d.ellipse([ex - s * 0.32, ey - s * 0.3, ex + s * 0.32, ey + s * 0.3], fill=FUR, outline=OL, width=w)
        d.ellipse([ex - s * 0.2, ey - s * 0.18, ex + s * 0.2, ey + s * 0.2], fill=CREAM)
        for k in range(5):
            a = math.pi * (0.9 + 0.3 * k) if side < 0 else math.pi * (0.1 - 0.3 * k)
            d.line([(ex + math.cos(a) * s * 0.12, ey + math.sin(a) * s * 0.12),
                    (ex + math.cos(a) * s * 0.25, ey + math.sin(a) * s * 0.25)], fill=(255, 255, 255), width=max(3, w // 2))
    # head
    d.ellipse([cx - s * 0.48, cy - s * 0.45, cx + s * 0.48, cy + s * 0.4], fill=FUR, outline=OL, width=w)
    # eyes
    for side in (-1, 1):
        ex, ey = cx + side * s * 0.22, cy - s * 0.1
        blink = sleep or (t % 3.4) < 0.12
        if blink:
            d.arc([ex - s * 0.06, ey - s * 0.04, ex + s * 0.06, ey + s * 0.06], 20, 160, fill=OL, width=w)
        else:
            d.ellipse([ex - s * 0.045, ey - s * 0.05, ex + s * 0.045, ey + s * 0.05], fill=OL)
            d.ellipse([ex - s * 0.02, ey - s * 0.04, ex + s * 0.005, ey - s * 0.015], fill=(255, 255, 255))
    # nose (big spoon shape)
    d.rounded_rectangle([cx - s * 0.13, cy - s * 0.12, cx + s * 0.13, cy + s * 0.2], radius=int(s * 0.12), fill=NOSE, outline=OL, width=w)
    d.ellipse([cx - s * 0.08, cy - s * 0.08, cx - s * 0.02, cy - s * 0.02], fill=(110, 110, 120))
    # mouth + blush
    d.arc([cx - s * 0.07, cy + s * 0.2, cx + s * 0.07, cy + s * 0.29], 20, 160, fill=OL, width=max(3, w // 2))
    for side in (-1, 1):
        d.ellipse([cx + side * s * 0.33 - s * 0.06, cy + s * 0.02, cx + side * s * 0.33 + s * 0.06, cy + s * 0.08], fill=(240, 160, 170))
    # arms
    for side in (-1, 1):
        ax = cx + side * s * 0.38
        y2 = cy + s * (0.35 if hold else 0.75)
        d.rounded_rectangle([ax - s * 0.11, cy + s * 0.3, ax + s * 0.11, y2 + s * 0.12], radius=int(s * 0.1), fill=FUR2, outline=OL, width=w)
        for c in (-1, 0, 1):
            d.line([(ax + c * s * 0.05, y2 + s * 0.12), (ax + c * s * 0.05, y2 + s * 0.18)], fill=OL, width=w)
    if sleep:
        f1, f2 = font(ANTON, max(1, int(s * 0.3))), font(ANTON, max(1, int(s * 0.2)))
        bob = math.sin(t * 2) * s * 0.03
        d.text((cx + s * 0.55, cy - s * 0.85 + bob), "z", font=f1, fill=(255, 255, 255), stroke_width=6, stroke_fill=OL)
        d.text((cx + s * 0.8, cy - s * 1.1 - bob), "z", font=f2, fill=(255, 255, 255), stroke_width=5, stroke_fill=OL)


def fingerprint(d, cx, cy, s, col=(255, 255, 255), lt=9.0):
    """Whorl pattern: nested ellipse arcs with small gaps, drawn in over time."""
    n = 11
    shown = int(min(n, 2 + lt * 10))
    d.ellipse([cx - s * 0.55, cy - s * 0.72, cx + s * 0.55, cy + s * 0.72], fill=(240, 190, 160), outline=OL, width=8)
    for k in range(shown):
        rx, ry = s * (0.06 + 0.045 * k), s * (0.08 + 0.058 * k)
        g = (k * 47) % 360
        d.arc([cx - rx, cy - ry, cx + rx, cy + ry], g + 25, g + 330, fill=(150, 80, 70), width=max(4, int(s * 0.02)))


def microscope(d, cx, cy, s):
    w = 8
    d.rounded_rectangle([cx - s * 0.4, cy + s * 0.45, cx + s * 0.4, cy + s * 0.58], radius=12, fill=(70, 80, 100), outline=OL, width=w)
    d.rounded_rectangle([cx + s * 0.1, cy - s * 0.2, cx + s * 0.24, cy + s * 0.5], radius=12, fill=(70, 80, 100), outline=OL, width=w)
    d.polygon([(cx - s * 0.25, cy - s * 0.55), (cx - s * 0.05, cy - s * 0.65), (cx + s * 0.12, cy - s * 0.05), (cx - s * 0.05, cy + s * 0.02)], fill=(235, 235, 240), outline=OL, width=w)
    d.rectangle([cx - s * 0.32, cy + s * 0.12, cx + s * 0.18, cy + s * 0.18], fill=(200, 200, 210), outline=OL, width=w)


def leaf(d, x, y, s, ang, col=LEAF):
    ca, sa = math.cos(ang), math.sin(ang)
    pts = []
    for k in range(17):
        u = k / 16
        r = math.sin(math.pi * u) * s * 0.22
        pts.append((u * s, r))
    pts += [(u, -r) for u, r in reversed(pts)]
    pts = [(x + px * ca - py * sa, y + px * sa + py * ca) for px, py in pts]
    d.polygon(pts, fill=col, outline=OL, width=5)
    d.line([(x, y), (x + s * 0.9 * ca, y + s * 0.9 * sa)], fill=LEAF2, width=4)


def branch(d, y, t=0):
    d.rounded_rectangle([-40, y - 34, W + 40, y + 34], radius=34, fill=BARK, outline=OL, width=8)
    for k in range(5):
        x = 120 + k * 220
        leaf(d, x, y - 20, 150, -1.0 - 0.3 * math.sin(t * 1.5 + k))
        leaf(d, x + 60, y + 20, 130, 1.2 + 0.2 * math.sin(t * 1.3 + k), col=LEAF2)


def battery(d, cx, cy, s, lt):
    d.rounded_rectangle([cx - s * 0.5, cy - s * 0.25, cx + s * 0.45, cy + s * 0.25], radius=18, fill=(255, 255, 255), outline=OL, width=9)
    d.rectangle([cx + s * 0.45, cy - s * 0.1, cx + s * 0.55, cy + s * 0.1], fill=OL)
    lvl = 0.12 if (lt * 2) % 1 < 0.6 else 0.0
    d.rectangle([cx - s * 0.44, cy - s * 0.19, cx - s * 0.44 + s * 0.83 * lvl, cy + s * 0.19], fill=(230, 50, 50))


def pap(d, cx, cy, s, t):
    wob = math.sin(t * 4) * s * 0.03
    d.ellipse([cx - s * 0.5, cy - s * 0.2 + wob, cx + s * 0.5, cy + s * 0.3], fill=(130, 96, 50), outline=OL, width=7)
    d.ellipse([cx - s * 0.3, cy - s * 0.45 - wob, cx + s * 0.3, cy + s * 0.05], fill=(150, 112, 60), outline=OL, width=7)
    d.ellipse([cx - s * 0.12, cy - s * 0.38, cx - s * 0.02, cy - s * 0.3], fill=(220, 200, 150))


def art_koala(cy=1180, s=380, mode="hero"):
    def f(fr, d, lt, t):
        p = ease_out_back((lt - 0.1) / 0.45)
        if p <= 0: return
        y = cy + (1 - p) * 250
        if mode == "quiz":
            fingerprint(d, W / 2, y, 480 * p, lt=lt)
            q = font(ANTON, max(1, int(260 * p)))
            d.text((W / 2 + 200, y - 330), "?", font=q, fill=YELLOW, stroke_width=10, stroke_fill=OL)
        elif mode == "micro":
            microscope(d, W / 2 - 200, y, 420 * p)
            fingerprint(d, W / 2 + 230, y - 30, 300 * p)
            d.ellipse([W / 2 + 230 - 190, y - 250, W / 2 + 230 + 190, y + 190], outline=YELLOW, width=12)
        elif mode == "cousins":
            fingerprint(d, W / 2 - 220, y, 300 * p)
            d.ellipse([W / 2 + 220 - 165, y - 215, W / 2 + 220 + 165, y + 215], fill=(240, 190, 160), outline=OL, width=8)
            for sx, ok in ((-220, True), (220, False)):
                cxx = W / 2 + sx; yy = y + 300
                if ok: check(d, cxx, yy, 80 * p)
                else: cross(d, cxx, yy, 80 * p)
        elif mode == "grip":
            branch(d, y - 60, t)
            koala(d, W / 2, y - 260, 300 * p, t, hold=True)
        elif mode == "toxic":
            for k in range(3):
                leaf(d, W / 2 - 300 + k * 60, y - 250 + k * 90, 300 * p, -0.3 + 0.2 * k + 0.1 * math.sin(t * 2 + k))
            battery(d, W / 2, y + 220, 380 * p, lt)
        elif mode == "sleep":
            branch(d, y + 120, t * 0.3)
            koala(d, W / 2, y - 140, 330 * p, t, sleep=True, hold=True)
        elif mode == "pap":
            koala(d, W / 2 - 170, y - 160, 300 * p, t)
            koala(d, W / 2 + 270, y + 150, 150 * p, t)
            if lt > 0.6: pap(d, W / 2 + 230, y - 130, 160 * min(1, (lt - 0.6) / 0.3), t)
        else:
            koala(d, W / 2, y - 120, s * p, t)
    return f


if __name__ == "__main__":
    for nm in ("hero", "quiz", "micro", "cousins", "grip", "toxic", "sleep", "pap"):
        fr = Image.new("RGBA", (W, H), (20, 50, 40, 255)); d = ImageDraw.Draw(fr)
        art_koala(mode=nm)(fr, d, 1.8, 0); fr.convert("RGB").resize((360, 640)).save(f"/tmp/claude-0/ko_{nm}.jpg")
