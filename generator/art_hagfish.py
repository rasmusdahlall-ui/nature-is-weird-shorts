"""Hagfish sticker illustration (side view): long pink-grey eel-like body, paddle tail,
row of white slime pores, tiny eye spots, whisker tentacles round the mouth.
Can tie itself in a knot and shoot slime clouds. Plus a generic cartoon shark.
Used in #7 (2026-12-11 batch). Own work, drawn in code."""
import math
from engine import *

SKIN, BELLY, OL = (206, 140, 150), (236, 190, 190), (0, 0, 0)
SLIME = (200, 250, 190, 190)

def _path(cx, cy, s, t, knot=0.0):
    """body centre-line from tail (left) to head (right). knot 0..1 blends in a loop."""
    pts = []
    n = 160
    for i in range(n + 1):
        u = i / n
        x = cx - s * 0.9 + u * s * 1.8
        y = cy + math.sin(u * 7 + t * 3) * s * 0.07 * (1 - knot)
        if knot > 0 and 0.35 < u < 0.65:
            a = (u - 0.35) / 0.3 * 2 * math.pi
            r = s * 0.3 * knot
            lx = cx + math.sin(a) * r * 1.0 - (u - 0.5) * s * 2.0 * knot * 0.0
            ly = cy - r + math.cos(a) * r
            x = x * (1 - knot) + (lx + (u - 0.5) * s * 0.6) * knot
            y = y * (1 - knot) + ly * knot
        pts.append((x, y))
    return pts

def hagfish(d, cx, cy, s, t=0, knot=0.0):
    pts = _path(cx, cy, s, t, knot)
    bw = int(s * 0.27)
    # paddle tail fin
    tx, ty = pts[0]
    d.polygon([(tx + s * 0.1, ty - s * 0.08), (tx - s * 0.26, ty - s * 0.22), (tx - s * 0.3, ty + s * 0.2), (tx + s * 0.1, ty + s * 0.1)],
              fill=SKIN, outline=OL, width=max(4, int(s * 0.02)))
    hx, hy = pts[-1]
    for x, y in pts: d.ellipse([x - bw / 2 - 8, y - bw / 2 - 8, x + bw / 2 + 8, y + bw / 2 + 8], fill=OL)
    d.ellipse([hx - bw / 2 - 8, hy - bw / 2 - 8, hx + bw * 0.75 + 8, hy + bw / 2 + 8], fill=OL)
    for x, y in pts: d.ellipse([x - bw / 2, y - bw / 2, x + bw / 2, y + bw / 2], fill=SKIN)
    d.ellipse([hx - bw / 2, hy - bw / 2, hx + bw * 0.75, hy + bw / 2], fill=SKIN)
    bb = bw * 0.15
    for x, y in pts[2:-6]: d.ellipse([x - bb, y + bw * 0.22 - bb, x + bb, y + bw * 0.22 + bb], fill=BELLY)
    # slime pores along the side
    for i in range(8, len(pts) - 8, 7):
        x, y = pts[i]
        d.ellipse([x - 7, y + bw * 0.05 - 7, x + 7, y + bw * 0.05 + 7], fill=(255, 255, 255), outline=(120, 70, 80), width=2)
    # head: eye spots + tentacles
    d.ellipse([hx + bw * 0.1, hy - bw * 0.3, hx + bw * 0.28, hy - bw * 0.12], fill=(90, 50, 60))
    for k, a in enumerate((-35, -10, 15, 40)):
        ar = math.radians(a + 6 * math.sin(t * 5 + k))
        ex, ey = hx + bw * 0.7 + math.cos(ar) * s * 0.2, hy + bw * 0.1 + math.sin(ar) * s * 0.2
        d.line([(hx + bw * 0.6, hy + bw * 0.1), (ex, ey)], fill=OL, width=18)
        d.line([(hx + bw * 0.6, hy + bw * 0.1), (ex, ey)], fill=BELLY, width=9)
    return pts

def slime(d, x, y, r, seed=1):
    rnd = random.Random(seed)
    for _ in range(14):
        a = rnd.uniform(0, 2 * math.pi); dist = rnd.uniform(0, r * 0.7); rr = rnd.uniform(r * 0.25, r * 0.5)
        bx, by = x + math.cos(a) * dist, y + math.sin(a) * dist
        d.ellipse([bx - rr, by - rr, bx + rr, by + rr], fill=SLIME)
    for _ in range(10):  # threads
        a = rnd.uniform(0, 2 * math.pi)
        d.line([(x, y), (x + math.cos(a) * r * 1.1, y + math.sin(a) * r * 1.1)], fill=(255, 255, 255, 180), width=3)

def shark(d, cx, cy, s, bite=0.0):
    """generic cartoon grey shark facing right, mouth opens with bite 0..1."""
    w = max(5, int(s * 0.025)); G, L = (120, 135, 150), (225, 230, 235)
    d.polygon([(cx - s * 0.9, cy), (cx - s * 1.25, cy - s * 0.35), (cx - s * 1.15, cy), (cx - s * 1.25, cy + s * 0.3)], fill=G, outline=OL, width=w)
    d.polygon([(cx - s * 0.1, cy - s * 0.2), (cx + s * 0.05, cy - s * 0.6), (cx + s * 0.2, cy - s * 0.2)], fill=G, outline=OL, width=w)
    d.ellipse([cx - s * 1.0, cy - s * 0.28, cx + s * 0.6, cy + s * 0.28], fill=G, outline=OL, width=w)
    d.chord([cx - s * 0.9, cy - s * 0.05, cx + s * 0.55, cy + s * 0.28], 0, 180, fill=L)
    m = s * 0.12 * bite
    d.polygon([(cx + s * 0.62, cy - m), (cx + s * 0.25, cy + s * 0.08), (cx + s * 0.62, cy + s * 0.08 + m)], fill=(120, 30, 40), outline=OL, width=w)
    d.ellipse([cx + s * 0.28, cy - s * 0.14, cx + s * 0.36, cy - s * 0.06], fill=OL)
    for k in range(3):
        x = cx + s * 0.05 - k * s * 0.07
        d.arc([x - s * 0.04, cy - s * 0.12, x + s * 0.04, cy + s * 0.05], 300, 60, fill=OL, width=w - 1)

def art_hag(cy=1240, s=430, knot=0.0, knot_anim=False, slime_at=None, shark_on=False):
    def f(fr, d, lt, t):
        p = ease_out_back((lt - 0.1) / 0.45)
        if p <= 0: return
        k = knot if not knot_anim else knot * ease_out(max(0, lt - 0.4) / 1.2)
        if shark_on:
            shark(d, W / 2 - 80, cy - 300, 330 * p, bite=0.5 + 0.5 * math.sin(lt * 6))
        pts = hagfish(d, W / 2 + 40, cy + (1 - p) * 250 + (110 if shark_on else 0), s * p, t, knot=k)
        if slime_at is not None and lt > slime_at:
            g = ease_out((lt - slime_at) / 0.4)
            hx, hy = pts[len(pts) // 2]
            sl = Image.new("RGBA", fr.size, (0, 0, 0, 0))
            slime(ImageDraw.Draw(sl), hx, hy - 40, 90 + 260 * g, seed=int(lt * 4))
            a = sl.split()[3].point(lambda v: int(v * 0.75)); sl.putalpha(a)
            fr.alpha_composite(sl)
    return f

def art_nojaw(fr, d, lt, t):
    """head-on mouth: no jaws, two rows of little tooth plates."""
    p = ease_out_back((lt - 0.1) / 0.4)
    if p <= 0: return
    cx, cy, r = W / 2, 1250, 300 * p
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=SKIN, outline=OL, width=10)
    d.ellipse([cx - r * 0.45, cy - r * 0.3, cx + r * 0.45, cy + r * 0.4], fill=(120, 40, 60), outline=OL, width=8)
    for row, yy in ((0, -0.05), (1, 0.18)):
        for k in range(5):
            x = cx - r * 0.3 + k * r * 0.15
            d.polygon([(x - 14, cy + yy * r), (x + 14, cy + yy * r), (x, cy + yy * r + (24 if row == 0 else -24))], fill=(250, 230, 160), outline=OL, width=3)
    for k, a in enumerate((200, 230, 310, 340)):
        ar = math.radians(a)
        d.line([(cx + math.cos(ar) * r * 0.5, cy + math.sin(ar) * r * 0.5), (cx + math.cos(ar) * r * 1.15, cy + math.sin(ar) * r * 1.15)], fill=OL, width=22)
        d.line([(cx + math.cos(ar) * r * 0.5, cy + math.sin(ar) * r * 0.5), (cx + math.cos(ar) * r * 1.13, cy + math.sin(ar) * r * 1.13)], fill=BELLY, width=12)

if __name__ == "__main__":
    for nm, fn in (("a", art_hag()), ("b", art_hag(knot=1.0)), ("c", art_hag(slime_at=0.2, shark_on=True)), ("d", art_nojaw)):
        fr = Image.new("RGBA", (W, H), (20, 40, 80, 255)); d = ImageDraw.Draw(fr)
        fn(fr, d, 1.8, 0); fr.convert("RGB").resize((360, 640)).save(f"/tmp/claude-0/hag_{nm}.jpg")
