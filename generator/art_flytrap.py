"""Venus flytrap sticker illustration: two hinged lobes (green outside, red inside) with long
spiky 'teeth' on the rims, three trigger hairs on each inner face, stem and leaf rosette.
open_ 1 = wide open, 0 = snapped shut. Plus a cartoon fly, raindrop and a touch counter.
Used in #8 (2026-12-11 batch). Own work, drawn in code."""
import math
from engine import *

GREEN, DGREEN, RED, PINK, OL = (110, 200, 70), (50, 130, 50), (220, 40, 60), (250, 110, 120), (0, 0, 0)

def _lobe_img(a, b, s, inside=True, hair_glow=-1, k=0):
    """upright lobe: hinge at bottom centre; green rim, red inside, spiky teeth round the top."""
    tl = s * 0.16; pad = int(tl + 20)
    Wd, Hd = int(2 * b + 2 * pad), int(2 * a + 2 * pad)
    im = Image.new("RGBA", (Wd, Hd), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    cx, cy = Wd / 2, pad + a
    w = max(5, int(s * 0.02))
    for i in range(-8, 9):
        th = math.radians(-90 + i * 9.5)
        x0, y0 = cx + math.cos(th) * b * 0.95, cy + math.sin(th) * a * 0.95
        x1, y1 = cx + math.cos(th) * (b + tl), cy + math.sin(th) * (a + tl)
        d.line([(x0, y0), (x1, y1)], fill=OL, width=w + 6)
        d.line([(x0, y0), (x1, y1)], fill=(180, 235, 120), width=w)
    d.ellipse([cx - b, cy - a, cx + b, cy + a], fill=GREEN, outline=OL, width=w)
    if inside:
        d.ellipse([cx - b * 0.8, cy - a * 0.85, cx + b * 0.8, cy + a * 0.8], fill=RED)
        rnd = random.Random(k)
        for _ in range(18):
            x = cx + rnd.uniform(-0.6, 0.6) * b; y = cy + rnd.uniform(-0.6, 0.6) * a
            d.ellipse([x - 5, y - 5, x + 5, y + 5], fill=(170, 20, 40))
        for j, (u, v) in enumerate(((-0.3, -0.25), (0.3, -0.1), (-0.05, 0.3))):
            bx, by = cx + u * b, cy + v * a
            col = YELLOW if hair_glow == j + 3 * k else (255, 235, 210)
            d.line([(bx, by), (bx + 4, by - s * 0.09)], fill=OL, width=11)
            d.line([(bx, by), (bx + 4, by - s * 0.09)], fill=col, width=6)
    else:
        d.line([(cx, cy - a * 0.9), (cx, cy + a * 0.9)], fill=DGREEN, width=w)
    return im, (cx, cy + a)

def flytrap(img, d, cx, cy, s, open_=1.0, t=0, hair_glow=-1):
    w = max(5, int(s * 0.02))
    d.line([(cx, cy), (cx, cy + s * 0.75)], fill=OL, width=int(s * 0.11))
    d.line([(cx, cy), (cx, cy + s * 0.75)], fill=DGREEN, width=int(s * 0.07))
    for side in (-1, 1):
        d.ellipse([cx + side * s * 0.05 - (s * 0.45 if side < 0 else 0), cy + s * 0.58, cx + side * s * 0.05 + (s * 0.45 if side > 0 else 0), cy + s * 0.78], fill=GREEN, outline=OL, width=w)
    a, b = s * 0.34, s * 0.25
    inside = open_ > 0.15
    spread = 4 + 38 * open_
    for k, side in enumerate((-1, 1)):
        im, (hx, hy) = _lobe_img(a, b, s, inside, hair_glow, k)
        big = Image.new("RGBA", (im.width * 2, im.height * 2), (0, 0, 0, 0))
        big.paste(im, (int(im.width - hx), int(im.height - hy)))
        rot = big.rotate(-side * spread, resample=Image.BICUBIC, center=(im.width, im.height))
        img.alpha_composite(rot, (int(cx - im.width), int(cy - im.height)))
    return cx, cy - s * 0.35

def fly(d, x, y, s, t=0):
    flap = 0.5 + 0.5 * math.sin(t * 40)
    for side in (-1, 1):
        d.ellipse([x + side * s * 0.1 - s * 0.35 * (side < 0), y - s * (0.45 + 0.1 * flap), x + side * s * 0.1 + s * 0.35 * (side > 0), y - s * 0.05], fill=(220, 240, 255, 200), outline=OL, width=4)
    d.ellipse([x - s * 0.3, y - s * 0.2, x + s * 0.3, y + s * 0.2], fill=(40, 40, 50), outline=OL, width=4)
    d.ellipse([x + s * 0.15, y - s * 0.22, x + s * 0.45, y + s * 0.1], fill=(200, 30, 30), outline=OL, width=4)
    for k in range(3):
        d.line([(x - s * 0.15 + k * s * 0.15, y + s * 0.15), (x - s * 0.25 + k * s * 0.15, y + s * 0.38)], fill=OL, width=5)

def art_trap(cy=1120, s=480, open_=1.0, snap_at=None, fly_on=False, drop_on=False, glow_seq=False, counter=None):
    def f(fr, d, lt, t):
        p = ease_out_back((lt - 0.1) / 0.45)
        if p <= 0: return
        o = open_
        if snap_at is not None and lt > snap_at:
            o = max(0.0, open_ * (1 - (lt - snap_at) / 0.1))
        glow = int(lt * 2.5) % 6 if glow_seq else -1
        tx, ty = flytrap(fr, d, W / 2, cy + (1 - p) * 250, s * p, o, t, hair_glow=glow)
        if fly_on and o > 0.15:
            fly(d, tx + 10 * math.sin(t * 3), ty + 40 + 10 * math.cos(t * 2), 120, t)
        if drop_on:
            yy = ty - 260 + ((lt * 500) % 300)
            drop(d, tx + 30, yy, 50, (120, 200, 255))
        if counter is not None:
            n = counter if isinstance(counter, int) else min(counter[1], counter[0] + int(lt / 0.6))
            for k in range(5):
                x = W / 2 - 240 + k * 120; y = cy + s * 0.86
                d.ellipse([x - 36, y - 36, x + 36, y + 36], fill=YELLOW if k < n else (60, 40, 50), outline=OL, width=6)
    return f

if __name__ == "__main__":
    for nm, fn in (("a", art_trap()), ("b", art_trap(open_=0.0)), ("c", art_trap(fly_on=True, glow_seq=True)), ("d", art_trap(drop_on=True, counter=3))):
        fr = Image.new("RGBA", (W, H), (60, 20, 40, 255)); d = ImageDraw.Draw(fr)
        fn(fr, d, 1.8, 0); fr.convert("RGB").resize((360, 640)).save(f"/tmp/claude-0/ft_{nm}.jpg")
