"""Flamingo sticker illustration: pink oval body, long S-curved neck, small head with the bent
black-tipped bill, one-leg stance with the other leg folded. Grey fluffy chick with a straight bill.
Extras: algae + brine shrimp, pigment dots, red crop-milk drop, colour bar grey -> pink.
Used in #13 (2026-12-14 batch). Own work, drawn in code."""
import math
from engine import *

OL = (0, 0, 0)
PINK, PINK2, LEG = (255, 120, 160), (230, 80, 130), (240, 110, 140)
PALE, PALE2 = (250, 236, 236), (225, 205, 205)
GREY, GREY2 = (190, 190, 196), (150, 150, 158)
BILLW, MILK = (245, 240, 225), (215, 25, 40)


def tube(d, pts, w, col):
    ow = w + 14
    d.line(pts, fill=OL, width=int(ow), joint="curve")
    for x, y in (pts[0], pts[-1]):
        d.ellipse([x - ow / 2, y - ow / 2, x + ow / 2, y + ow / 2], fill=OL)
    d.line(pts, fill=col, width=int(w), joint="curve")
    for x, y in (pts[0], pts[-1]):
        d.ellipse([x - w / 2, y - w / 2, x + w / 2, y + w / 2], fill=col)


def curve(p0, p1, p2, n=14):
    return [((1 - u) ** 2 * p0[0] + 2 * (1 - u) * u * p1[0] + u * u * p2[0],
             (1 - u) ** 2 * p0[1] + 2 * (1 - u) * u * p1[1] + u * u * p2[1]) for u in [i / n for i in range(n + 1)]]


def fhead(d, x, y, s, col, look=-1, bow=0.0):
    r = s * 0.19
    # bent bill: pale base, black tip, bends down
    b0 = (x + look * r * 0.6, y - r * 0.2)
    b1 = (x + look * r * 1.7, y + r * 0.1 + bow)
    b2 = (x + look * r * 1.9, y + r * 1.1 + bow)
    d.polygon([b0, b1, b2, (x + look * r * 1.3, y + r * 0.9 + bow), (x + look * r * 0.5, y + r * 0.6)], fill=BILLW, outline=OL, width=6)
    d.polygon([b1, b2, (x + look * r * 1.45, y + r * 0.95 + bow), (x + look * r * 1.45, y + r * 0.3 + bow)], fill=(30, 30, 30), outline=OL, width=5)
    d.ellipse([x - r, y - r, x + r, y + r], fill=col, outline=OL, width=7)
    ex, ey, er = x + look * r * 0.2, y - r * 0.15, r * 0.36
    d.ellipse([ex - er, ey - er, ex + er, ey + er], fill=(255, 230, 120), outline=OL, width=5)
    d.ellipse([ex - er * 0.45, ey - er * 0.45, ex + er * 0.45, ey + er * 0.45], fill=OL)


def flamingo(d, cx, cy, s, t=0, col=None, look=-1, pose="stand"):
    """cx, cy = body centre; s = scale (bird ~2.6 s tall)."""
    col = col or PINK
    col2 = tuple(int(c * 0.88) for c in col)
    # legs: one straight, one folded (knee bends backwards)
    hip = (cx + s * 0.05, cy + s * 0.25)
    knee = (cx + s * 0.05, cy + s * 0.9)
    tube(d, [hip, knee, (cx + s * 0.05, cy + s * 1.55)], s * 0.07, LEG)
    d.line([(cx + s * 0.05, cy + s * 1.55), (cx + look * s * 0.18, cy + s * 1.6)], fill=OL, width=14)
    tube(d, [(cx + s * 0.1, cy + s * 0.3), (cx - look * s * 0.3, cy + s * 0.75), (cx + s * 0.08, cy + s * 0.85)], s * 0.065, LEG)
    # tail feathers
    d.polygon([(cx - look * s * 0.55, cy - s * 0.05), (cx - look * s * 0.95, cy + s * 0.05), (cx - look * s * 0.55, cy + s * 0.22)], fill=col2, outline=OL, width=6)
    d.ellipse([cx - s * 0.62, cy - s * 0.36, cx + s * 0.62, cy + s * 0.36], fill=col, outline=OL, width=8)
    # wing
    d.chord([cx - s * 0.45, cy - s * 0.28, cx + s * 0.55, cy + s * 0.3], 200, 360, fill=col2, outline=OL, width=6)
    for k in range(3):
        wx = cx - look * (s * 0.05 + k * s * 0.13)
        d.arc([wx - s * 0.12, cy - s * 0.12, wx + s * 0.12, cy + s * 0.12], 20, 160, fill=OL, width=4)
    sway = math.sin(t * 1.4) * s * 0.05
    if pose == "feed":  # neck curves down toward a chick on the 'look' side
        n0 = (cx + look * s * 0.45, cy - s * 0.15)
        pts = curve(n0, (cx + look * s * 1.0, cy - s * 1.2), (cx + look * s * 1.05, cy - s * 0.25 + sway * 0.3))
        tube(d, pts, s * 0.13, col)
        fhead(d, pts[-1][0], pts[-1][1], s, col, look=look, bow=s * 0.02)
        return pts[-1]
    n0 = (cx + look * s * 0.45, cy - s * 0.15)
    pts = curve(n0, (cx + look * s * 0.05 + sway, cy - s * 0.7), (cx + look * s * 0.45 + sway, cy - s * 1.15)) + \
        curve((cx + look * s * 0.45 + sway, cy - s * 1.15), (cx + look * s * 0.75 + sway, cy - s * 1.5), (cx + look * s * 0.3 + sway, cy - s * 1.6))[1:]
    tube(d, pts, s * 0.13, col)
    fhead(d, pts[-1][0], pts[-1][1], s, col, look=look)
    return pts[-1]


def chick(d, cx, cy, s, t=0, look=-1, col=None):
    col = col or GREY
    col2 = tuple(int(c * 0.8) for c in col)
    for k in (-1, 1):
        d.line([(cx + k * s * 0.18, cy + s * 0.45), (cx + k * s * 0.2, cy + s * 0.85)], fill=OL, width=int(s * 0.12))
        d.line([(cx + k * s * 0.18, cy + s * 0.45), (cx + k * s * 0.2, cy + s * 0.85)], fill=(110, 110, 120), width=int(s * 0.07))
    # smooth fluffy body with a few down tufts
    d.ellipse([cx - s * 0.55, cy - s * 0.45, cx + s * 0.55, cy + s * 0.5], fill=col, outline=OL, width=7)
    for k in range(3):
        tx = cx - look * (s * 0.1 + k * s * 0.15)
        d.arc([tx - s * 0.12, cy - s * 0.1, tx + s * 0.12, cy + s * 0.14], 20, 160, fill=col2, width=5)
    d.polygon([(cx - look * s * 0.5, cy - s * 0.05), (cx - look * s * 0.75, cy - s * 0.2), (cx - look * s * 0.62, cy + s * 0.1)], fill=col, outline=OL, width=5)
    hx, hy = cx + look * s * 0.35, cy - s * 0.55 + math.sin(t * 3) * 5
    d.ellipse([hx - s * 0.3, hy - s * 0.28, hx + s * 0.3, hy + s * 0.28], fill=col, outline=OL, width=6)
    # straight short bill
    d.polygon([(hx + look * s * 0.22, hy - s * 0.04), (hx + look * s * 0.62, hy + s * 0.04), (hx + look * s * 0.22, hy + s * 0.12)], fill=(60, 60, 60), outline=OL, width=5)
    er = s * 0.08
    d.ellipse([hx + look * s * 0.08 - er, hy - s * 0.08 - er, hx + look * s * 0.08 + er, hy - s * 0.08 + er], fill=OL)
    d.ellipse([hx + look * s * 0.06 - er * 0.35, hy - s * 0.12 - er * 0.35, hx + look * s * 0.06 + er * 0.1, hy - s * 0.12 + er * 0.1], fill=WHITE)


def shrimp(d, cx, cy, s, t=0):
    col = (255, 110, 70)
    pts = curve((cx - s, cy - s * 0.2), (cx, cy - s * 0.9), (cx + s, cy + s * 0.1), 10)
    for k, (x, y) in enumerate(pts):
        r = s * (0.32 - 0.018 * k)
        d.ellipse([x - r, y - r, x + r, y + r], fill=col, outline=OL, width=5)
    x, y = pts[0]
    d.ellipse([x - s * 0.12, y - s * 0.32, x + s * 0.02, y - s * 0.18], fill=OL)
    for k in range(2):
        d.line([(x, y - s * 0.1), (x - s * 0.9, y - s * (0.6 + 0.3 * k) + math.sin(t * 3 + k) * 10)], fill=OL, width=5)
    ex, ey = pts[-1]
    d.polygon([(ex, ey), (ex + s * 0.45, ey - s * 0.25), (ex + s * 0.4, ey + s * 0.3)], fill=col, outline=OL, width=5)


def algae(d, cx, cy, s, t=0):
    for k in range(5):
        x = cx + (k - 2) * s * 0.35
        sw = math.sin(t * 1.5 + k) * s * 0.15
        pts = curve((x, cy + s), (x + sw, cy), (x + sw * 1.6, cy - s * (0.6 + 0.12 * k)), 10)
        tube(d, pts, s * 0.1, (80, 190, 90))


def pigment(d, x0, y0, x1, y1, t, n=7):
    for k in range(n):
        ph = (t * 0.6 + k / n) % 1
        x = x0 + (x1 - x0) * ph + math.sin(ph * 6 + k) * 30
        y = y0 + (y1 - y0) * ph
        r = 18 + 6 * math.sin(k)
        d.ellipse([x - r, y - r, x + r, y + r], fill=(255, 150 - k * 8, 60 + k * 10), outline=OL, width=4)


def art_flamingo(cy=1340, s=360, mode="hero"):
    def f(fr, d, lt, t):
        p = ease_out_back((lt - 0.1) / 0.45)
        if p <= 0: return
        y = cy + (1 - p) * 250
        if mode == "hero":
            flamingo(d, W / 2 + 140, y - 150, s * 0.72 * p, t)
            chick(d, W / 2 - 260, y + 120, 150 * p, t, look=1, col=(120, 120, 128))
            d.text((W / 2 - 260, y - 150), "?", font=font(ANTON, max(1, int(200 * p))), anchor="mm", fill=YELLOW, stroke_width=10, stroke_fill=OL)
        elif mode == "grey":
            chick(d, W / 2, y - 40, 260 * p, t, look=-1)
            fb = font(ANTON, max(1, int(110 * p)))
            d.text((W / 2, y + 220), "GREY", font=fb, anchor="mm", fill=GREY, stroke_width=8, stroke_fill=OL)
        elif mode == "food":
            algae(d, W / 2 - 250, y + 60, 230 * p, t)
            shrimp(d, W / 2 + 230, y - 60, 170 * p, t)
            d.text((W / 2 - 250, y - 230), "ALGAE", font=font(POP, max(1, int(56 * p))), anchor="mm", fill=WHITE, stroke_width=6, stroke_fill=OL)
            d.text((W / 2 + 230, y + 150), "BRINE SHRIMP", font=font(POP, max(1, int(56 * p))), anchor="mm", fill=WHITE, stroke_width=6, stroke_fill=OL)
        elif mode == "pigment":
            shrimp(d, W / 2 - 300, y + 230, 110 * p, t)
            flamingo(d, W / 2 + 200, y - 160, s * 0.75 * p, t)
            if lt > 0.4:
                pigment(d, W / 2 - 250, y + 150, W / 2 + 180, y - 170, t)
        elif mode == "years":
            for k, (c, sc) in enumerate(((GREY, 0.75), ((240, 190, 200), 0.9), (PINK, 1.0))):
                x = W / 2 - 330 + k * 330
                if k == 0:
                    chick(d, x, y + 140, 130 * p, t, look=1)
                else:
                    flamingo(d, x, y - 60 - k * 40, s * 0.5 * sc * p, t + k, col=c)
            for k in range(2):
                x = W / 2 - 165 + k * 330
                a = 40 * p
                d.polygon([(x - a, y + 210), (x + a * 0.2, y + 210), (x + a * 0.2, y + 190), (x + a, y + 230), (x + a * 0.2, y + 270), (x + a * 0.2, y + 250), (x - a, y + 250)], fill=WHITE, outline=OL, width=5)
        elif mode == "milk":
            tip = flamingo(d, W / 2 + 170, y - 230, s * 0.85 * p, t, look=-1, pose="feed")
            chick(d, W / 2 - 230, y + 190, 140 * p, t, look=1)
            if lt > 0.5:
                ph = (t * 1.2) % 1
                drop(d, tip[0] - 50, tip[1] + 60 + ph * 120, 40 * p, MILK)
        elif mode == "pale":
            ft = max(0.0, min(1.0, (lt - 0.4) / 1.6))
            col = tuple(int(a + (b - a) * ft) for a, b in zip(PINK, PALE))
            flamingo(d, W / 2 + 160, y - 130, s * 0.72 * p, t, col=col)
            chick(d, W / 2 - 260, y + 170, 140 * p, t, look=1, col=(235, 205, 210))
            heart(d, W / 2 - 120, y - 120, 6 * p, MILK)
        elif mode == "feed":
            tip = flamingo(d, W / 2 + 190, y - 210, s * 0.85 * p, t, look=-1, pose="feed")
            chick(d, W / 2 - 220, y + 200, 150 * p, t, look=1, col=(240, 170, 190))
            drop(d, tip[0] - 50, tip[1] + 80, 36 * p, MILK)
        elif mode == "quiz":
            flamingo(d, W / 2 - 60, y - 150, s * 0.72 * p, t, look=1)
            drop(d, W / 2 - 330, y + 220, 70 * p, MILK)
            q = font(ANTON, max(1, int(220 * p)))
            d.text((W / 2 + 300, y - 560), "?", font=q, fill=YELLOW, stroke_width=10, stroke_fill=OL)
    return f


if __name__ == "__main__":
    ims = []
    for nm in ("hero", "grey", "food", "pigment", "years", "milk", "pale", "feed", "quiz"):
        fr = Image.new("RGBA", (W, H), (30, 110, 120, 255)); d = ImageDraw.Draw(fr)
        art_flamingo(mode=nm)(fr, d, 1.8, 0.4)
        ims.append(fr.convert("RGB").resize((270, 480)))
    sh = Image.new("RGB", (270 * len(ims), 480))
    for i, im in enumerate(ims): sh.paste(im, (i * 270, 0))
    sh.save("/tmp/claude-0/flamingo_art.jpg")
