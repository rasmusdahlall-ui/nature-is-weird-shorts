"""Peacock mantis shrimp sticker illustration (side view): green segmented body, big stalked
eyes, antennae, folded orange club arm that can 'punch', blue-edged tail fan.
Used in #6 (2026-12-10 batch)."""
import math
from engine import *

GREEN, DGREEN, ORANGE, BLUE, RED = (60, 180, 90), (30, 120, 60), (255, 120, 40), (60, 140, 255), (230, 50, 70)
OL = (0, 0, 0)

def mantis(d, cx, cy, s, t=0, punch=0.0):
    w = max(5, int(s * 0.022))
    # legs (red/orange) under the body
    for k in range(4):
        x = cx - s * 0.1 + k * s * 0.14
        d.line([(x, cy + s * 0.12), (x - s * 0.05, cy + s * 0.3)], fill=OL, width=w + 8)
        d.line([(x, cy + s * 0.12), (x - s * 0.05, cy + s * 0.3)], fill=RED, width=w + 1)
    # tail fan (left)
    tx, ty = cx - s * 0.95, cy
    for k in range(3):
        a = math.radians(150 + k * 30)
        pts = [(tx + 10, ty), (tx + math.cos(a - 0.25) * s * 0.32, ty + math.sin(a - 0.25) * s * 0.32), (tx + math.cos(a + 0.25) * s * 0.32, ty + math.sin(a + 0.25) * s * 0.32)]
        d.polygon(pts, fill=BLUE, outline=OL, width=w)
        d.line([pts[1], pts[2]], fill=RED, width=w + 2)
    # segmented body: overlapping plates from tail to head
    n = 7
    for k in range(n):
        u = k / (n - 1)
        x = cx - s * 0.85 + u * s * 1.2
        hh = s * (0.15 + 0.08 * math.sin(math.pi * u))
        col = GREEN if k % 2 == 0 else (80, 200, 110)
        d.rounded_rectangle([x - s * 0.13, cy - hh, x + s * 0.13, cy + hh * 0.85], radius=int(s * 0.08), fill=col, outline=OL, width=w)
        d.line([(x - s * 0.1, cy - hh + 6), (x + s * 0.1, cy - hh + 6)], fill=BLUE, width=max(3, w - 1))
    # head plate
    hx, hy = cx + s * 0.45, cy - s * 0.04
    d.ellipse([hx - s * 0.2, hy - s * 0.2, hx + s * 0.22, hy + s * 0.18], fill=(70, 160, 90), outline=OL, width=w)
    # antennae + orange antennal scales
    for k, a in enumerate((-40, -25)):
        ar = math.radians(a + 4 * math.sin(t * 4 + k))
        ex, ey = hx + s * 0.15 + math.cos(ar) * s * 0.55, hy - s * 0.15 + math.sin(ar) * s * 0.55
        d.line([(hx + s * 0.15, hy - s * 0.1), (ex, ey)], fill=OL, width=w)
    d.ellipse([hx + s * 0.16, hy - s * 0.12, hx + s * 0.42, hy - s * 0.02], fill=ORANGE, outline=OL, width=w - 1)
    # stalked eyes (big, googly)
    for k, (dx, h) in enumerate(((0.02, 0.36), (0.13, 0.4))):
        bx, by = hx + dx * s, hy - s * 0.15
        ex, ey = bx + s * 0.05, by - s * h * 0.75
        d.line([(bx, by), (ex, ey)], fill=OL, width=int(s * 0.07)); d.line([(bx, by), (ex, ey)], fill=(70, 160, 90), width=int(s * 0.045))
        r = s * 0.13
        d.ellipse([ex - r, ey - r * 0.8, ex + r, ey + r * 0.8], fill=(120, 200, 230), outline=OL, width=w)
        d.line([(ex - r, ey), (ex + r, ey)], fill=(40, 80, 120), width=max(3, w - 1))
        d.ellipse([ex - r * 0.3 + 4, ey - r * 0.3, ex + r * 0.3 + 4, ey + r * 0.3], fill=OL)
    # raptorial club arm: folded (punch=0) -> extended forward (punch=1)
    sx, sy = hx + s * 0.05, hy + s * 0.16
    ang = math.radians(100 - 110 * punch)
    ex, ey = sx + math.cos(ang) * s * 0.28, sy + math.sin(ang) * s * 0.28
    ang2 = math.radians(-20 - 0 * punch) if punch > 0.5 else math.radians(200)
    cx2, cy2 = ex + math.cos(ang2) * s * 0.25, ey + math.sin(ang2) * s * 0.25
    for a, b in (((sx, sy), (ex, ey)), ((ex, ey), (cx2, cy2))):
        d.line([a, b], fill=OL, width=int(s * 0.12)); d.line([a, b], fill=ORANGE, width=int(s * 0.08))
    r = s * 0.075
    d.ellipse([cx2 - r, cy2 - r, cx2 + r, cy2 + r], fill=(255, 170, 60), outline=OL, width=w)
    d.ellipse([ex - r * 0.7, ey - r * 0.7, ex + r * 0.7, ey + r * 0.7], fill=(255, 170, 60), outline=OL, width=w)
    return cx2, cy2

def flash(d, x, y, r, col=(255, 250, 200)):
    pts = []
    for i in range(16):
        a = math.pi * 2 * i / 16; rr = r if i % 2 == 0 else r * 0.45
        pts.append((x + math.cos(a) * rr, y + math.sin(a) * rr))
    d.polygon(pts, fill=col, outline=OL, width=6)

def art_mantis(cy=1240, s=420, punch_at=None, bubbles=False):
    def f(fr, d, lt, t):
        p = ease_out_back((lt - 0.12) / 0.45)
        if p <= 0: return
        pu = 0.0
        if punch_at is not None:
            ph = (lt - punch_at) % 1.6
            pu = 1.0 if 0 <= ph < 0.35 and lt > punch_at else 0.0
        x2, y2 = mantis(d, W / 2 - 60, cy + (1 - p) * 250, s * p, t, punch=pu)
        if pu > 0:
            flash(d, x2 + 40, y2, 110)
        if bubbles and lt > 0.4:
            for k in range(7):
                ph2 = (lt * 1.1 + k / 7) % 1
                bx = x2 + 60 + math.cos(k * 1.7) * 140 * ph2; by = y2 - 30 + math.sin(k * 2.3) * 140 * ph2
                rr = 12 + 26 * (1 - ph2)
                d.ellipse([bx - rr, by - rr, bx + rr, by + rr], outline=(220, 245, 255), width=5)
    return f

if __name__ == "__main__":
    fr = Image.new("RGBA", (W, H), (20, 20, 80, 255)); d = ImageDraw.Draw(fr)
    art_mantis(punch_at=0.0)(fr, d, 1.65, 0)
    fr.convert("RGB").resize((360, 640)).save("/tmp/claude-0/mantis_test.jpg")
