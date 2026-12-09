"""Sea otter sticker illustration (front view, floating chest-up): pale face, big dark nose,
whiskers, small round ears, paws on chest. Used in #4 (2026-12-10 batch)."""
import math
from engine import *

FUR, DARK, FACE, NOSE = (120, 82, 55), (80, 54, 36), (226, 208, 178), (30, 24, 22)
OL = (0, 0, 0)

def water(d, x0, x1, y, t, col=(40, 150, 190, 235)):
    pts = [(x0, y + 400)]
    for i in range(41):
        x = x0 + (x1 - x0) * i / 40
        pts.append((x, y + 14 * math.sin(i * 0.9 + t * 3)))
    pts.append((x1, y + 400))
    d.polygon(pts, fill=col)
    d.line(pts[1:-1], fill=(220, 245, 255), width=8, joint="curve")

def otter(d, cx, cy, s, t=0, rock=False, paw_out=0, blink=False):
    w = max(4, int(s * 0.03))
    # body
    d.ellipse([cx - s * 0.55, cy - s * 0.15, cx + s * 0.55, cy + s * 1.2], fill=FUR, outline=OL, width=w)
    # head (wide, round)
    hy = cy - s * 0.32
    for ex in (-0.36, 0.36):
        d.ellipse([cx + ex * s - s * 0.09, hy - s * 0.36, cx + ex * s + s * 0.09, hy - s * 0.2], fill=DARK, outline=OL, width=w)
    d.ellipse([cx - s * 0.46, hy - s * 0.36, cx + s * 0.46, hy + s * 0.34], fill=FUR, outline=OL, width=w)
    # pale face mask
    d.ellipse([cx - s * 0.38, hy - s * 0.24, cx + s * 0.38, hy + s * 0.32], fill=FACE)
    # muzzle pads
    for ex in (-0.1, 0.1):
        d.ellipse([cx + ex * s - s * 0.12, hy + s * 0.04, cx + ex * s + s * 0.12, hy + s * 0.24], fill=(240, 228, 205), outline=(120, 100, 80), width=2)
    # whiskers
    for side in (-1, 1):
        for k in range(3):
            y = hy + s * (0.1 + k * 0.05)
            d.line([(cx + side * s * 0.16, y), (cx + side * s * 0.56, y - s * 0.06 + k * s * 0.06)], fill=(60, 50, 40), width=max(2, w // 2))
    # big nose
    d.rounded_rectangle([cx - s * 0.1, hy - s * 0.02, cx + s * 0.1, hy + s * 0.1], radius=int(s * 0.05), fill=NOSE)
    d.ellipse([cx - s * 0.06, hy + s * 0.0, cx - s * 0.02, hy + s * 0.03], fill=(110, 100, 95))
    # mouth
    d.arc([cx - s * 0.08, hy + s * 0.12, cx, hy + s * 0.22], 0, 160, fill=OL, width=max(3, w - 2))
    d.arc([cx, hy + s * 0.12, cx + s * 0.08, hy + s * 0.22], 20, 180, fill=OL, width=max(3, w - 2))
    # eyes
    for ex in (-0.18, 0.18):
        ey = hy - s * 0.08
        if blink:
            d.line([cx + ex * s - s * 0.05, ey, cx + ex * s + s * 0.05, ey], fill=OL, width=w)
        else:
            d.ellipse([cx + ex * s - s * 0.055, ey - s * 0.06, cx + ex * s + s * 0.055, ey + s * 0.06], fill=OL)
            d.ellipse([cx + ex * s - s * 0.02, ey - s * 0.045, cx + ex * s + s * 0.015, ey - s * 0.01], fill=WHITE)
    # paws on chest (or reaching out)
    py = cy + s * 0.32
    for side in (-1, 1):
        reach = paw_out if side == paw_out_side(paw_out) else 0
        px = cx + side * s * (0.17 + abs(reach) * 0.55)
        d.line([(cx + side * s * 0.35, cy + s * 0.05), (px, py)], fill=OL, width=int(s * 0.2))
        d.line([(cx + side * s * 0.35, cy + s * 0.05), (px, py)], fill=DARK, width=int(s * 0.13))
        d.ellipse([px - s * 0.11, py - s * 0.09, px + s * 0.11, py + s * 0.09], fill=DARK, outline=OL, width=w)
    if rock:
        d.ellipse([cx - s * 0.16, py - s * 0.2, cx + s * 0.16, py + s * 0.02], fill=(150, 150, 160), outline=OL, width=w)
        d.arc([cx - s * 0.1, py - s * 0.16, cx + s * 0.04, py - s * 0.06], 200, 300, fill=WHITE, width=max(3, w - 2))

def paw_out_side(v):
    return 1 if v > 0 else -1

def art_otter(cy=1250, s=330, rock=False, waves=True):
    def f(fr, d, lt, t):
        p = ease_out_back((lt - 0.12) / 0.45)
        if p <= 0: return
        bob = 10 * math.sin(t * 2.4)
        otter(d, W / 2, cy + bob + (1 - p) * 250, s * p, t, rock=rock, blink=(int(t * 10) % 41 == 0))
        if waves: water(d, 0, W, cy + s * 0.75 + bob * 0.4, t)
    return f

def art_pair(cy=1260, s=230, n=2):
    """otters linking paws (a raft)."""
    def f(fr, d, lt, t):
        p = ease_out_back((lt - 0.12) / 0.45)
        if p <= 0: return
        gap = s * 1.45
        xs = [W / 2 + (i - (n - 1) / 2) * gap for i in range(n)]
        for i, x in enumerate(xs):
            bob = 10 * math.sin(t * 2.4 + i)
            otter(d, x, cy + bob + (1 - p) * 250, s * p, t, paw_out=0)
        # linked paws: draw arms meeting between neighbours
        for i in range(n - 1):
            mx = (xs[i] + xs[i + 1]) / 2; my = cy + s * 0.32
            for x in (xs[i] + s * 0.3, xs[i + 1] - s * 0.3):
                d.line([(x, cy + s * 0.1), (mx, my)], fill=(0, 0, 0), width=int(s * 0.2 * p) + 1)
                d.line([(x, cy + s * 0.1), (mx, my)], fill=DARK, width=int(s * 0.13 * p) + 1)
            d.ellipse([mx - s * 0.13 * p, my - s * 0.1 * p, mx + s * 0.13 * p, my + s * 0.1 * p], fill=DARK, outline=(0, 0, 0), width=5)
            if lt > 0.5:
                heart(d, mx, my - s * 0.75 - 10 * math.sin(t * 4), 3.2, (255, 90, 130))
        water(d, 0, W, cy + s * 0.75, t)
    return f

def art_kelp_pup(cy=1260, s=230):
    """pup floating, wrapped in kelp strands anchored below."""
    def f(fr, d, lt, t):
        p = ease_out_back((lt - 0.12) / 0.45)
        if p <= 0: return
        water(d, 0, W, cy + s * 0.75, t)
        for k in range(5):
            x0 = W / 2 - 300 + k * 150
            pts = [(x0 + 40 * math.sin(j * 0.6 + t * 1.5 + k), 1900 - j * 60) for j in range(12)]
            d.line(pts, fill=(0, 0, 0), width=26, joint="curve"); d.line(pts, fill=(70, 150, 60), width=18, joint="curve")
        otter(d, W / 2, cy + (1 - p) * 250, s * p, t)
        # kelp wrap around the body
        for k in range(3):
            y = cy + s * (0.55 + k * 0.15)
            d.arc([W / 2 - s * 0.7, y - s * 0.12, W / 2 + s * 0.7, y + s * 0.12], 0, 180, fill=(0, 0, 0), width=24)
            d.arc([W / 2 - s * 0.7, y - s * 0.12, W / 2 + s * 0.7, y + s * 0.12], 0, 180, fill=(80, 170, 70), width=16)
    return f

def art_fur(fr, d, lt, t):
    """close-up fur: dense hair strokes inside a magnifier circle."""
    p = ease_out_back((lt - 0.1) / 0.4)
    if p <= 0: return
    cx, cy, r = W / 2, 1230, int(300 * p)
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=FUR, outline=(0, 0, 0), width=12)
    rnd = random.Random(4)
    for _ in range(int(900 * p)):
        a = rnd.uniform(0, 6.283); rr = rnd.uniform(0, r - 20)
        x, y = cx + math.cos(a) * rr, cy + math.sin(a) * rr
        d.line([(x, y), (x + 6, y + 24)], fill=rnd.choice([DARK, (150, 110, 75), (95, 66, 44)]), width=3)
    d.line([(cx + r * 0.7, cy + r * 0.7), (cx + r * 1.15, cy + r * 1.15)], fill=(0, 0, 0), width=40)
    d.line([(cx + r * 0.72, cy + r * 0.72), (cx + r * 1.12, cy + r * 1.12)], fill=(200, 150, 60), width=26)

if __name__ == "__main__":
    fr = Image.new("RGBA", (W, H), (20, 100, 110, 255)); d = ImageDraw.Draw(fr)
    art_otter(rock=True)(fr, d, 2, 0)
    fr.convert("RGB").resize((360, 640)).save("/tmp/claude-0/otter_test.jpg")
