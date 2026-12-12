"""Ostrich sticker illustration: fluffy black body with white wing/tail plumes, long bare pink neck,
small head with a huge eye and flat beak, long pink legs with two-toed feet. Poses: stand, run,
flat (lying with neck along the ground), nest (head down in a nest hole turning eggs).
Extras: sand mound with a red cross, speed lines, giant-eye-vs-tiny-brain comparison.
Used in #11 (2026-12-13 batch). Own work, drawn in code."""
import math
from engine import *

BODY, BODY2, PLUME, SKIN, SKIN2, BEAK, OL = (40, 34, 40), (70, 62, 70), (250, 248, 240), (236, 170, 160), (206, 136, 128), (240, 196, 140), (0, 0, 0)
SAND, SAND2, EGG = (232, 196, 130), (196, 154, 92), (250, 244, 222)


def tube(d, pts, w, col):
    """thick outlined limb/neck along a polyline"""
    ow = w + 14
    d.line(pts, fill=OL, width=int(ow), joint="curve")
    for x, y in (pts[0], pts[-1]):
        d.ellipse([x - ow / 2, y - ow / 2, x + ow / 2, y + ow / 2], fill=OL)
    d.line(pts, fill=col, width=int(w), joint="curve")
    for x, y in (pts[0], pts[-1]):
        d.ellipse([x - w / 2, y - w / 2, x + w / 2, y + w / 2], fill=col)


def head(d, x, y, s, look=-1, t=0):
    r = s * 0.19
    d.ellipse([x - r, y - r * 0.9, x + r, y + r * 0.9], fill=SKIN, outline=OL, width=7)
    # flat duck-ish beak pointing to 'look' side
    bx = x + look * r * 0.7
    d.polygon([(bx, y - r * 0.25), (bx + look * r * 1.25, y + r * 0.05), (bx + look * r * 1.2, y + r * 0.3), (bx, y + r * 0.35)], fill=BEAK, outline=OL, width=6)
    # huge eye with lashes
    ex, ey, er = x + look * r * 0.15, y - r * 0.2, r * 0.55
    d.ellipse([ex - er, ey - er, ex + er, ey + er], fill=(255, 255, 255), outline=OL, width=6)
    blink = 1.5 < (t % 3.1) < 1.62  # open eye on frame 0
    if blink:
        d.line([(ex - er, ey), (ex + er, ey)], fill=OL, width=7)
    else:
        pr = er * 0.55
        d.ellipse([ex + look * er * 0.2 - pr, ey - pr, ex + look * er * 0.2 + pr, ey + pr], fill=(30, 20, 20))
        d.ellipse([ex + look * er * 0.2 - pr * 0.5, ey - pr * 0.7, ex + look * er * 0.2 - pr * 0.05, ey - pr * 0.25], fill=(255, 255, 255))
    for k in range(3):
        a = -math.pi / 2 - look * (0.3 - 0.35 * k)
        d.line([(ex + math.cos(a) * er, ey + math.sin(a) * er), (ex + math.cos(a) * er * 1.45, ey + math.sin(a) * er * 1.45)], fill=OL, width=5)
    # fuzzy crown
    for k in range(4):
        hx = x - r * 0.4 + k * r * 0.25
        d.line([(hx, y - r * 0.85), (hx + r * 0.1, y - r * 1.2)], fill=(120, 100, 90), width=5)


def body(d, cx, cy, s, t=0, flat=False):
    bw, bh = s * 0.62, s * (0.3 if flat else 0.38)
    # tail plumes (back = right)
    for k in range(4):
        a = -0.6 + 0.35 * k + 0.06 * math.sin(t * 3 + k)
        px, py = cx + bw * 0.8, cy - bh * 0.2
        ex, ey = px + math.cos(a) * s * 0.35, py + math.sin(a) * s * 0.35
        d.ellipse([min(px, ex) - s * 0.06, min(py, ey) - s * 0.06, max(px, ex) + s * 0.06, max(py, ey) + s * 0.06], fill=PLUME, outline=OL, width=6)
    d.ellipse([cx - bw, cy - bh, cx + bw, cy + bh], fill=BODY, outline=OL, width=8)
    # fluffy scallops
    for k in range(6):
        fx = cx - bw * 0.7 + k * bw * 0.28
        d.arc([fx - s * 0.08, cy - bh * 0.3, fx + s * 0.08, cy + bh * 0.1], 0, 180, fill=BODY2, width=6)
    # white wing tips
    d.ellipse([cx + bw * 0.05, cy - bh * 0.1, cx + bw * 0.75, cy + bh * 0.55], fill=PLUME, outline=OL, width=6)
    d.ellipse([cx + bw * 0.05, cy - bh * 0.25, cx + bw * 0.6, cy + bh * 0.35], fill=BODY, outline=None)


def foot(d, x, y, s, look=-1):
    for k, L in ((0, 0.16), (1, 0.1)):
        d.line([(x, y), (x + look * s * L, y + s * 0.02 * k)], fill=OL, width=int(s * 0.05))
        d.line([(x, y), (x + look * s * L, y + s * 0.02 * k)], fill=SKIN2, width=int(s * 0.03))


def ostrich(d, cx, cy, s, t=0, pose="stand", look=-1):
    """cx, cy = body centre; s ~ body scale (bird ~2.4 s tall when standing)."""
    if pose == "flat":
        body(d, cx, cy, s, t, flat=True)
        neck = [(cx - s * 0.5, cy + s * 0.05), (cx - s * 0.85, cy + s * 0.2), (cx - s * 1.15, cy + s * 0.22)]
        tube(d, neck, s * 0.09, SKIN)
        head(d, cx - s * 1.25, cy + s * 0.18, s, look=-1, t=t)
        return
    if pose == "run":
        ph = t * 9
        for side in (0, 1):
            a = math.sin(ph + side * math.pi)
            hip = (cx + s * 0.05, cy + s * 0.2)
            knee = (cx + s * 0.05 + a * s * 0.3, cy + s * 0.6)
            ft = (cx - s * 0.05 + a * s * 0.55, cy + s * 1.0 - max(0, -a) * s * 0.18)
            tube(d, [hip, knee, ft], s * 0.07, SKIN2 if side else SKIN)
            foot(d, ft[0], ft[1], s)
        body(d, cx, cy, s, t)
        nb = math.sin(t * 9) * s * 0.03
        neck = [(cx - s * 0.45, cy - s * 0.1), (cx - s * 0.75, cy - s * 0.45 + nb), (cx - s * 0.95, cy - s * 0.7 + nb)]
        tube(d, neck, s * 0.09, SKIN)
        head(d, cx - s * 1.0, cy - s * 0.78 + nb, s, look=-1, t=t)
        for k in range(4):  # speed lines
            y = cy - s * 0.4 + k * s * 0.3
            x0 = cx + s * 0.9 + ((t * 900 + k * 130) % 200)
            d.line([(x0, y), (x0 + s * 0.45, y)], fill=(255, 255, 255), width=10)
        return
    # stand / nest share legs
    for side in (-1, 1):
        hip = (cx + side * s * 0.12, cy + s * 0.25)
        knee = (cx + side * s * 0.16 - s * 0.04, cy + s * 0.75)
        ft = (cx + side * s * 0.14, cy + s * 1.35)
        tube(d, [hip, knee, ft], s * 0.075, SKIN if side < 0 else SKIN2)
        foot(d, ft[0], ft[1], s, look)
    body(d, cx, cy, s, t)
    if pose == "nest":
        dip = 0.05 * math.sin(t * 2.5)
        neck = [(cx - s * 0.45, cy - s * 0.05), (cx - s * 0.85, cy + s * 0.15), (cx - s * 1.15, cy + s * (1.45 + dip))]
        tube(d, neck, s * 0.09, SKIN)
        return  # head is inside the hole (drawn by nest())
    sway = math.sin(t * 1.6) * s * 0.04
    neck = [(cx - s * 0.4, cy - s * 0.15), (cx - s * 0.5 + sway, cy - s * 0.7), (cx - s * 0.45 + sway, cy - s * 1.15)]
    tube(d, neck, s * 0.095, SKIN)
    head(d, cx - s * 0.45 + sway, cy - s * 1.25, s, look=look, t=t)


def ground(d, y, x0=-40, x1=W + 40):
    d.rounded_rectangle([x0, y, x1, y + 90], radius=40, fill=SAND, outline=OL, width=8)
    for k in range(9):
        gx = 60 + k * 120
        d.arc([gx, y + 25, gx + 60, y + 55], 200, 340, fill=SAND2, width=5)


def nest(d, cx, cy, s, lt, t):
    """cut-away nest hole with eggs; a head pokes in and the eggs rock"""
    if s < 60: return
    d.ellipse([cx - s * 0.55, cy - s * 0.2, cx + s * 0.55, cy + s * 0.32], fill=(120, 80, 40), outline=OL, width=8)
    for k, ex in enumerate((-0.28, 0.0, 0.28)):
        rock = math.sin(t * 3 + k) * 12
        x, y = cx + ex * s, cy + s * 0.07
        egg = Image.new("RGBA", (int(s * 0.3), int(s * 0.36)), (0, 0, 0, 0))
        ImageDraw.Draw(egg).ellipse([4, 4, egg.width - 4, egg.height - 4], fill=EGG, outline=OL, width=6)
        egg = egg.rotate(rock, resample=Image.BICUBIC, expand=True)
        d._image.alpha_composite(egg, (int(x - egg.width / 2), int(y - egg.height / 2)))


def sand_mound(d, cx, cy, s):
    d.pieslice([cx - s, cy - s * 0.6, cx + s, cy + s * 0.6], 180, 360, fill=SAND, outline=OL, width=8)
    for k in range(5):
        d.ellipse([cx - s * 0.6 + k * s * 0.3, cy - s * 0.25 - (k % 2) * 20, cx - s * 0.56 + k * s * 0.3, cy - s * 0.21 - (k % 2) * 20], fill=SAND2)


def brain(d, cx, cy, s):
    d.ellipse([cx - s, cy - s * 0.75, cx + s, cy + s * 0.75], fill=(240, 160, 180), outline=OL, width=7)
    for k in range(3):
        d.arc([cx - s * 0.8 + k * s * 0.5, cy - s * 0.5, cx - s * 0.2 + k * s * 0.5, cy + s * 0.3], 200, 340, fill=(190, 100, 130), width=5)


def art_ostrich(cy=1180, s=330, mode="hero"):
    def f(fr, d, lt, t):
        p = ease_out_back((lt - 0.1) / 0.45)
        if p <= 0: return
        y = cy + (1 - p) * 250
        if mode == "hero":
            ostrich(d, W / 2 + 90, y - 150, s * p, t)
        elif mode == "nobury":
            ostrich(d, W / 2 + 160, y - 180, s * 0.9 * p, t)
            sand_mound(d, W / 2 - 280, y + 300, 190 * p)
            cross(d, W / 2 - 280, y + 100, 75 * p)
        elif mode == "run":
            ground(d, y + 300)
            ostrich(d, W / 2 + 40, y - 120, s * 0.95 * p, t, pose="run")
        elif mode == "flat":
            ground(d, y + 160)
            ostrich(d, W / 2 + 180, y + 60, s * 0.95 * p, t, pose="flat")
        elif mode == "hole":
            ground(d, y + 330)
            ostrich(d, W / 2 + 230, y - 150, s * 0.85 * p, t, pose="nest")
            nest(d, W / 2 - 160, y + 300, 380 * p, lt, t)
        elif mode == "nest":
            ground(d, y + 330)
            ostrich(d, W / 2 + 230, y - 140, s * 0.8 * p, t, pose="nest")
            nest(d, W / 2 - 110, y + 300, 520 * p, lt, t)
        elif mode == "eye":
            er = 230 * p
            ex, ey = W / 2 - 170, y - 40
            d.ellipse([ex - er, ey - er, ex + er, ey + er], fill=(255, 255, 255), outline=OL, width=10)
            d.ellipse([ex - er * 0.55, ey - er * 0.55, ex + er * 0.55, ey + er * 0.55], fill=(60, 40, 30))
            d.ellipse([ex - er * 0.3, ey - er * 0.45, ex - er * 0.05, ey - er * 0.2], fill=(255, 255, 255))
            brain(d, W / 2 + 290, y + 40, 95 * p)
            fb = font(POP, 54)
            d.text((ex, ey + er + 60), "EYE", font=fb, anchor="mm", fill=(255, 255, 255), stroke_width=6, stroke_fill=OL)
            d.text((W / 2 + 290, y + 200), "BRAIN", font=fb, anchor="mm", fill=(255, 255, 255), stroke_width=6, stroke_fill=OL)
        elif mode == "quiz":
            ostrich(d, W / 2 + 60, y - 120, s * 0.95 * p, t)
            q = font(ANTON, max(1, int(220 * p)))
            d.text((W / 2 + 330, y - 520), "?", font=q, fill=YELLOW, stroke_width=10, stroke_fill=OL)
    return f


if __name__ == "__main__":
    ims = []
    for nm in ("hero", "nobury", "run", "flat", "nest", "eye", "quiz"):
        fr = Image.new("RGBA", (W, H), (120, 70, 35, 255)); d = ImageDraw.Draw(fr)
        art_ostrich(mode=nm)(fr, d, 1.8, 0.4)
        ims.append(fr.convert("RGB").resize((270, 480)))
    sh = Image.new("RGB", (270 * len(ims), 480))
    for i, im in enumerate(ims): sh.paste(im, (i * 270, 0))
    sh.save("/tmp/claude-0/ostrich_art.jpg")
