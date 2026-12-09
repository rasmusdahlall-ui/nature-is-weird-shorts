"""Sea cucumber sticker illustration (side view): long bumpy sausage body with warty knobs,
tube feet underneath, frilly feeding tentacles at the front, a back-end opening.
Also a slim pearlfish. Used in #5 (2026-12-10 batch)."""
import math
from engine import *

BODY, DARKB, KNOB = (196, 92, 52), (140, 58, 32), (240, 170, 90)
OL = (0, 0, 0)

def body_pts(cx, cy, s, t):
    top, bot = [], []
    for i in range(61):
        u = i / 60
        x = cx - s + 2 * s * u
        wig = math.sin(u * 3 + t * 2) * s * 0.04
        th = s * 0.42 * (math.sin(math.pi * (0.08 + 0.84 * u)) ** 0.6)
        top.append((x, cy + wig - th)); bot.append((x, cy + wig + th * 0.8))
    return top, bot

def sea_cucumber(d, cx, cy, s, t=0, eyes=True, breathe=0.0):
    w = max(5, int(s * 0.022))
    top, bot = body_pts(cx, cy, s, t)
    # tube feet
    for i in range(6, 56, 5):
        x, y = bot[i]
        d.line([(x, y - 4), (x + 4, y + s * 0.07)], fill=OL, width=w + 6)
        d.line([(x, y - 4), (x + 4, y + s * 0.07)], fill=KNOB, width=w)
    d.polygon(top + bot[::-1], fill=BODY, outline=OL, width=w)
    # belly shade
    d.line(bot[5:56], fill=DARKB, width=int(s * 0.06), joint="curve")
    # warty knobs on top
    rnd = random.Random(2)
    for i in range(6, 56, 4):
        x, y = top[i]
        r = s * rnd.uniform(0.035, 0.06)
        d.ellipse([x - r, y - r * 0.6, x + r, y + r * 1.2], fill=KNOB, outline=OL, width=max(3, w - 2))
    # spots
    for _ in range(14):
        i = rnd.randint(8, 52); x = top[i][0]; y = (top[i][1] + bot[i][1]) / 2 + rnd.uniform(-0.1, 0.1) * s
        d.ellipse([x - 9, y - 7, x + 9, y + 7], fill=DARKB)
    # front: frilly tentacles (right end)
    fx, fy = top[-1][0] + 4, (top[-1][1] + bot[-1][1]) / 2
    for k in range(7):
        a = math.radians(-70 + k * 23) + 0.12 * math.sin(t * 5 + k)
        ex, ey = fx + math.cos(a) * s * 0.2, fy + math.sin(a) * s * 0.2
        d.line([(fx, fy), (ex, ey)], fill=OL, width=w + 7)
        d.line([(fx, fy), (ex, ey)], fill=(250, 210, 150), width=w)
        d.ellipse([ex - s * 0.03, ey - s * 0.03, ex + s * 0.03, ey + s * 0.03], fill=(250, 210, 150), outline=OL, width=3)
    # cartoon eyes near the front
    if eyes:
        for k, dx in enumerate((-0.2, -0.08)):
            ex, ey = cx + s * (0.75 + dx), cy - s * 0.12
            d.ellipse([ex - s * 0.055, ey - s * 0.065, ex + s * 0.055, ey + s * 0.065], fill=WHITE, outline=OL, width=4)
            d.ellipse([ex - s * 0.022 + s * 0.02, ey - s * 0.025, ex + s * 0.022 + s * 0.02, ey + s * 0.03], fill=OL)
    # back-end opening (left)
    bx, by = top[0][0] + 6, (top[0][1] + bot[0][1]) / 2
    r = s * (0.04 + 0.03 * breathe)
    d.ellipse([bx - r * 0.6, by - r, bx + r * 0.6, by + r], fill=(90, 30, 20), outline=OL, width=4)
    return bx, by

def bubbles(d, x, y, lt, n=6, dirx=-1):
    for k in range(n):
        ph = (lt * 0.9 + k / n) % 1
        bx = x + dirx * ph * 260 + 18 * math.sin(k * 2 + lt * 6)
        by = y - ph * 160
        r = 10 + 18 * ph
        d.ellipse([bx - r, by - r, bx + r, by + r], outline=(230, 250, 255), width=5)

def pearlfish(d, cx, cy, s, t=0, dirx=1):
    pts_t, pts_b = [], []
    for i in range(31):
        u = i / 30
        x = cx + dirx * (s * 0.5 - s * u)
        th = s * 0.09 * math.sin(math.pi * min(1, u * 1.4 + 0.02)) * (1 - u * 0.6)
        y = cy + math.sin(u * 6 - t * 8) * s * 0.04 * u
        pts_t.append((x, y - th)); pts_b.append((x, y + th))
    d.polygon(pts_t + pts_b[::-1], fill=(225, 220, 235), outline=OL, width=5)
    ex = cx + dirx * s * 0.38
    d.ellipse([ex - 12, cy - 16, ex + 12, cy + 8], fill=WHITE, outline=OL, width=3)
    d.ellipse([ex - 5 + dirx * 3, cy - 10, ex + 5 + dirx * 3, cy + 2], fill=OL)

def art_cuke(cy=1250, s=400, bub=True, fish=False, organs=False):
    def f(fr, d, lt, t):
        p = ease_out_back((lt - 0.12) / 0.45)
        if p <= 0: return
        cx = W / 2 + 40
        if fish:
            # fish heading toward the back end, partly 'in'
            prog = min(1, max(0, (lt - 0.4) / 2.2))
            fx = cx - s - 330 + prog * 260
            pearlfish(d, fx, cy + (1 - p) * 250, 260, t, dirx=1)
        bx, by = sea_cucumber(d, cx, cy + (1 - p) * 250, s * p, t, breathe=0.5 + 0.5 * math.sin(t * 3))
        if bub and lt > 0.4:
            bubbles(d, bx, by, lt)
        if organs and lt > 0.5:
            q = ease_out(min(1, (lt - 0.5) / 0.6))
            for k in range(5):
                a = math.radians(160 + k * 12)
                pts = [(bx + math.cos(a) * q * 300 * j / 10 + 12 * math.sin(j + t * 6 + k), by + math.sin(a) * q * 300 * j / 10) for j in range(11)]
                d.line(pts, fill=OL, width=26, joint="curve"); d.line(pts, fill=(250, 230, 220), width=16, joint="curve")
    return f

if __name__ == "__main__":
    fr = Image.new("RGBA", (W, H), (20, 60, 50, 255)); d = ImageDraw.Draw(fr)
    art_cuke(fish=True)(fr, d, 2, 0)
    fr.convert("RGB").resize((360, 640)).save("/tmp/claude-0/cuke_test.jpg")
