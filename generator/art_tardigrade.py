"""Tardigrade (water bear) sticker illustration (side view): chubby segmented barrel body,
round tube snout, tiny eye dots, eight stubby legs (four visible) with little black claws.
tun=True draws the dried-out curled 'tun' ball. Plus a generic spacecraft, ice block and
a sun + thermometer. Used in #9 (2026-12-11 batch). Own work, drawn in code."""
import math
from engine import *

BODY, SHADE, OL = (236, 200, 168), (205, 160, 130), (0, 0, 0)

def tardigrade(d, cx, cy, s, t=0, walk=True):
    w = max(5, int(s * 0.022))
    # legs (back row, darker)
    for k in range(4):
        x = cx - s * 0.48 + k * s * 0.32
        ph = math.sin(t * 6 + k * 1.5) * s * 0.03 if walk else 0
        d.rounded_rectangle([x - s * 0.08 + ph, cy + s * 0.12, x + s * 0.08 + ph, cy + s * 0.42], radius=int(s * 0.07), fill=SHADE, outline=OL, width=w)
        for c in (-1, 0, 1):
            cxx = x + ph + c * s * 0.04
            d.arc([cxx - s * 0.03, cy + s * 0.4, cxx + s * 0.03, cy + s * 0.48], 0, 180, fill=OL, width=w)
    # body: overlapping rounded segments
    d.ellipse([cx - s * 0.75, cy - s * 0.35, cx + s * 0.7, cy + s * 0.3], fill=BODY, outline=OL, width=w)
    for k in range(1, 5):
        x = cx - s * 0.55 + k * s * 0.26
        d.arc([x - s * 0.1, cy - s * 0.32, x + s * 0.1, cy + s * 0.28], 280, 80, fill=SHADE, width=w)
    # head + tube snout
    hx, hy = cx + s * 0.62, cy - s * 0.02
    d.ellipse([hx - s * 0.2, hy - s * 0.22, hx + s * 0.2, hy + s * 0.2], fill=BODY, outline=OL, width=w)
    d.ellipse([hx + s * 0.12, hy - s * 0.07, hx + s * 0.28, hy + s * 0.09], fill=SHADE, outline=OL, width=w)
    d.ellipse([hx + s * 0.18, hy - s * 0.03, hx + s * 0.24, hy + s * 0.04], fill=(120, 60, 60))
    blink = (t % 3.2) < 0.12
    if blink:
        d.line([(hx - s * 0.04, hy - s * 0.1), (hx + s * 0.04, hy - s * 0.1)], fill=OL, width=w)
    else:
        d.ellipse([hx - s * 0.04, hy - s * 0.14, hx + s * 0.04, hy - s * 0.06], fill=OL)
        d.ellipse([hx - s * 0.02, hy - s * 0.13, hx + s * 0.0, hy - s * 0.11], fill=(255, 255, 255))
    # front legs
    for k in range(4):
        x = cx - s * 0.42 + k * s * 0.32
        ph = -math.sin(t * 6 + k * 1.5) * s * 0.03 if walk else 0
        d.rounded_rectangle([x - s * 0.085 + ph, cy + s * 0.08, x + s * 0.085 + ph, cy + s * 0.46], radius=int(s * 0.08), fill=BODY, outline=OL, width=w)
        for c in (-1, 0, 1):
            cxx = x + ph + c * s * 0.045
            d.line([(cxx, cy + s * 0.46), (cxx + s * 0.02, cy + s * 0.53)], fill=OL, width=w)
    # cheek blush
    d.ellipse([hx - s * 0.12, hy + s * 0.02, hx - s * 0.02, hy + s * 0.08], fill=(250, 160, 150))

def tun(d, cx, cy, s):
    w = max(5, int(s * 0.022))
    d.ellipse([cx - s * 0.45, cy - s * 0.32, cx + s * 0.45, cy + s * 0.32], fill=SHADE, outline=OL, width=w)
    for k in range(5):
        x = cx - s * 0.3 + k * s * 0.15
        d.arc([x - s * 0.08, cy - s * 0.28, x + s * 0.08, cy + s * 0.28], 300, 60, fill=(150, 110, 90), width=w)
    d.text((cx + s * 0.25, cy - s * 0.55), "z", font=font(ANTON, max(1, int(s * 0.25))), fill=(255, 255, 255), stroke_width=6, stroke_fill=OL)
    d.text((cx + s * 0.42, cy - s * 0.75), "z", font=font(ANTON, max(1, int(s * 0.18))), fill=(255, 255, 255), stroke_width=5, stroke_fill=OL)

def spacecraft(d, cx, cy, s):
    w = 7
    for side in (-1, 1):
        x0 = cx + side * s * 0.35
        d.rectangle([min(x0, x0 + side * s * 0.7), cy - s * 0.16, max(x0, x0 + side * s * 0.7), cy + s * 0.16], fill=(60, 90, 180), outline=OL, width=w)
        for k in range(1, 4):
            xx = x0 + side * s * 0.7 * k / 4
            d.line([(xx, cy - s * 0.16), (xx, cy + s * 0.16)], fill=(150, 180, 240), width=3)
    d.ellipse([cx - s * 0.35, cy - s * 0.35, cx + s * 0.35, cy + s * 0.35], fill=(200, 200, 210), outline=OL, width=w)
    d.ellipse([cx - s * 0.15, cy - s * 0.15, cx + s * 0.15, cy + s * 0.15], fill=(240, 180, 60), outline=OL, width=w)

def iceblock(d, cx, cy, s):
    d.rounded_rectangle([cx - s * 0.6, cy - s * 0.5, cx + s * 0.6, cy + s * 0.5], radius=int(s * 0.12), fill=(170, 225, 255, 170), outline=(255, 255, 255), width=10)
    d.line([(cx - s * 0.45, cy - s * 0.35), (cx - s * 0.2, cy - s * 0.35)], fill=(255, 255, 255), width=10)

def sun_thermo(d, cx, cy, s, lt):
    r = s * 0.28
    for k in range(12):
        a = 2 * math.pi * k / 12 + lt * 0.8
        d.line([(cx - s * 0.45 + math.cos(a) * r * 1.2, cy - s * 0.3 + math.sin(a) * r * 1.2), (cx - s * 0.45 + math.cos(a) * r * 1.6, cy - s * 0.3 + math.sin(a) * r * 1.6)], fill=(255, 200, 40), width=14)
    d.ellipse([cx - s * 0.45 - r, cy - s * 0.3 - r, cx - s * 0.45 + r, cy - s * 0.3 + r], fill=(255, 210, 50), outline=OL, width=8)
    tx = cx + s * 0.45
    d.rounded_rectangle([tx - 30, cy - s * 0.6, tx + 30, cy + s * 0.3], radius=30, fill=(255, 255, 255), outline=OL, width=8)
    lvl = ease_out(min(1, lt / 1.2))
    d.rounded_rectangle([tx - 14, cy + s * 0.3 - (s * 0.85) * lvl, tx + 14, cy + s * 0.3], radius=14, fill=(230, 40, 40))
    d.ellipse([tx - 55, cy + s * 0.25, tx + 55, cy + s * 0.25 + 110], fill=(230, 40, 40), outline=OL, width=8)

def art_tardi(cy=1250, s=430, mode="walk"):
    def f(fr, d, lt, t):
        p = ease_out_back((lt - 0.1) / 0.45)
        if p <= 0: return
        y = cy + (1 - p) * 250
        if mode == "space":
            spacecraft(d, W / 2, y - 120, 330 * p)
            tardigrade(d, W / 2 + 20, y + 190, 220 * p, t)
        elif mode == "tun":
            tun(d, W / 2, y, s * p)
        elif mode == "ice":
            iceblock(d, W / 2, y, 420 * p)
            if p > 0.5: tardigrade(d, W / 2 - 20, y - 20, 200 * p, t, walk=False)
            if lt > 1.2: d.ellipse([W / 2 + 140, y + 150, W / 2 + 200, y + 210], fill=(255, 250, 230), outline=OL, width=5)
        elif mode == "heat":
            sun_thermo(d, W / 2, y - 140, 420 * p, lt)
            tardigrade(d, W / 2, y + 190, 200 * p, t, walk=False)
        else:
            tardigrade(d, W / 2 - 40, y, s * p, t)
    return f

if __name__ == "__main__":
    for nm in ("walk", "space", "tun", "ice", "heat"):
        fr = Image.new("RGBA", (W, H), (10, 20, 50, 255)); d = ImageDraw.Draw(fr)
        art_tardi(mode=nm)(fr, d, 1.8, 0); fr.convert("RGB").resize((360, 640)).save(f"/tmp/claude-0/td_{nm}.jpg")
