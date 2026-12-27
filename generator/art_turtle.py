"""Turtle sticker illustrations (own design, drawn in code; generic land/pond turtle, no cartoon look-alike:
no masks, headbands or named characters).
Turtle: side-on, domed olive shell with hexagon scutes, tan rim, green head/legs, friendly eye.
Modes: hero (turtle + zipper on the shell with a red X), inside (shell with flickering x-ray glow + ?),
naked (small bare turtle in striped boxers tiptoeing away from an empty shell -> NOPE stamp),
bones (x-ray cutaway: spine + ribs fanning into the shell), knock (crossed-out house icon + fist knocking, KNOCK),
nails (zoomed scutes next to a cartoon fingertip with a nail, '=' sign), scratch (back-scratcher on shell, hearts),
shoulders (x-ray with glowing shoulder blades inside the rib cage + ONLY TURTLES badge),
quiz (house sign vs bone sign + turtle).
Used in #25 (2026-12-28 batch)."""
import math
from engine import *

OL = (0, 0, 0)
SHELL, SHELL2, RIM = (112, 132, 52), (84, 102, 36), (214, 180, 110)
GREEN, GREEN2 = (150, 196, 92), (116, 160, 66)
XRAY, XRAY2, BONE = (20, 40, 70), (60, 160, 230), (240, 240, 225)
REDX = (230, 40, 50)


def label(d, x, y, txt, size=60, col=WHITE, sw=7):
    d.text((x, y), txt, font=font(ANTON, max(1, int(size))), anchor="mm", fill=col, stroke_width=sw, stroke_fill=OL)


def shell_poly(cx, cy, s, n=40):
    pts = []
    for k in range(n + 1):
        a = math.pi * k / n
        pts.append((cx - s * math.cos(a), cy - s * 0.78 * math.sin(a)))
    return pts


def turtle(d, cx, cy, s, t=0, xray=False, glow_shoulders=False, flicker=0.0, look=1):
    """side-on turtle facing right; shell base centre (cx, cy), s = shell half-width."""
    s = max(60, s)  # guard tiny sizes during pop-in
    lw = max(4, int(s * 0.025))
    bob = s * 0.02 * math.sin(t * 1.8)
    # legs
    for lx in (-0.62, 0.52):
        x = cx + lx * s
        d.rounded_rectangle([x - s * 0.15, cy - s * 0.05, x + s * 0.15, cy + s * 0.32], radius=int(s * 0.1), fill=GREEN2, outline=OL, width=lw)
    for lx in (-0.42, 0.72):
        x = cx + lx * s
        d.rounded_rectangle([x - s * 0.16, cy - s * 0.02, x + s * 0.16, cy + s * 0.36], radius=int(s * 0.1), fill=GREEN, outline=OL, width=lw)
        for c in range(3):
            d.ellipse([x - s * 0.13 + c * s * 0.09, cy + s * 0.3, x - s * 0.07 + c * s * 0.09, cy + s * 0.37], fill=RIM, outline=OL, width=2)
    # tail
    d.polygon([(cx - s * 0.95, cy - s * 0.05), (cx - s * 1.22, cy + s * 0.08), (cx - s * 0.92, cy + s * 0.1)], fill=GREEN, outline=OL)
    # neck + head
    hx, hy = cx + s * 1.22, cy - s * 0.32 + bob
    d.polygon([(cx + s * 0.78, cy - s * 0.2), (hx - s * 0.12, hy - s * 0.12), (hx - s * 0.02, hy + s * 0.16), (cx + s * 0.88, cy + s * 0.08)], fill=GREEN)
    d.line([(cx + s * 0.78, cy - s * 0.22), (hx - s * 0.12, hy - s * 0.13)], fill=OL, width=lw)
    d.line([(hx - s * 0.02, hy + s * 0.16), (cx + s * 0.9, cy + s * 0.07)], fill=OL, width=lw)
    d.ellipse([hx - s * 0.24, hy - s * 0.2, hx + s * 0.26, hy + s * 0.2], fill=GREEN, outline=OL, width=lw)
    ex, ey, er = hx + s * 0.06, hy - s * 0.05, s * 0.065
    if 1.7 < (t % 3.1) < 1.84:
        d.line([(ex - er, ey), (ex + er, ey)], fill=OL, width=4)
    else:
        d.ellipse([ex - er, ey - er, ex + er, ey + er], fill=WHITE, outline=OL, width=3)
        d.ellipse([ex - er * 0.45 + er * 0.35 * look, ey - er * 0.45, ex + er * 0.45 + er * 0.35 * look, ey + er * 0.45], fill=OL)
    d.arc([hx + s * 0.02, hy + s * 0.02, hx + s * 0.24, hy + s * 0.14], 10, 150, fill=OL, width=max(3, lw // 2))
    # shell
    pts = shell_poly(cx, cy, s)
    if xray:
        d.polygon(pts, fill=XRAY, outline=OL)
        d.line(pts, fill=XRAY2, width=lw + 4)
        a = 0.6 + 0.4 * math.sin(t * 6) if flicker else 1
        c = tuple(int(BONE[i] * a + XRAY[i] * (1 - a)) for i in range(3))
        # spine along the top
        top = [(cx - s * 0.85 + k * s * 0.17, cy - s * 0.78 * math.sin(math.pi * (k * 0.17 + 0.15) / 2.0 * 0 + math.acos(max(-1, min(1, -(-0.85 + k * 0.17)))))) for k in range(11)]
        top = [(x, cy - s * 0.78 * math.sqrt(max(0, 1 - ((x - cx) / s) ** 2)) + s * 0.1) for x, _ in top]
        for x, y in top:
            d.rounded_rectangle([x - s * 0.06, y - s * 0.04, x + s * 0.06, y + s * 0.05], radius=max(1, int(s * 0.02)), fill=c, outline=OL, width=2)
        # ribs fanning out to the shell edge
        for k in range(1, 10):
            x, y = top[k]
            ang = math.pi * (0.15 + 0.7 * (1 - k / 10))
            x2, y2 = cx - s * 0.96 * math.cos(ang), cy - s * 0.74 * math.sin(ang) * 0.35
            d.line([(x, y + s * 0.04), ((x + x2) / 2, (y + y2) / 2 - s * 0.04), (x2, y2)], fill=c, width=max(5, int(s * 0.035)))
        if glow_shoulders:
            g = 0.5 + 0.5 * math.sin(t * 5)
            for sx in (0.42, 0.55):
                x0, y0 = cx + s * sx, cy - s * 0.3
                d.ellipse([x0 - s * 0.16 - 10 * g, y0 - s * 0.2 - 10 * g, x0 + s * 0.16 + 10 * g, y0 + s * 0.2 + 10 * g], fill=(255, 214, 10))
                d.polygon([(x0 - s * 0.1, y0 - s * 0.16), (x0 + s * 0.1, y0 - s * 0.12), (x0 + s * 0.02, y0 + s * 0.17)], fill=BONE, outline=OL)
    else:
        d.polygon(pts, fill=SHELL, outline=OL)
        d.line(pts, fill=OL, width=lw + 2)
        # scutes: central hexagons + side plates
        for k, (sx, sy, r) in enumerate([(-0.45, -0.42, 0.2), (0.0, -0.52, 0.22), (0.45, -0.42, 0.2), (-0.72, -0.16, 0.14), (-0.24, -0.16, 0.17), (0.24, -0.16, 0.17), (0.72, -0.16, 0.14)]):
            x0, y0, rr = cx + sx * s, cy + sy * s, r * s
            hexp = [(x0 + rr * math.cos(math.pi / 3 * j + math.pi / 6), y0 + rr * 0.8 * math.sin(math.pi / 3 * j + math.pi / 6)) for j in range(6)]
            d.polygon(hexp, fill=SHELL2 if k % 2 else SHELL, outline=OL)
            d.line(hexp + [hexp[0]], fill=OL, width=max(3, lw // 2))
            d.arc([x0 - rr * 0.6, y0 - rr * 0.5, x0, y0], 190, 260, fill=(170, 190, 100), width=max(2, lw // 2))
    d.rounded_rectangle([cx - s * 1.04, cy - s * 0.08, cx + s * 1.04, cy + s * 0.06], radius=int(s * 0.06), fill=RIM, outline=OL, width=lw)


def stamp(d, x, y, txt, p, size=110, col=REDX):
    if p <= 0: return
    w = size * 0.42 * len(txt) * p + 40
    h = size * 0.75 * p + 20
    d.rounded_rectangle([x - w / 2, y - h / 2, x + w / 2, y + h / 2], radius=18, outline=col, width=14)
    label(d, x, y, txt, size * p, col, sw=5)


def sign(d, x, y, w, h, txt, col, txtcol=WHITE):
    d.line([(x, y + h * 0.5), (x, y + h * 1.4)], fill=OL, width=14)
    d.line([(x, y + h * 0.5), (x, y + h * 1.4)], fill=(170, 120, 70), width=8)
    d.rounded_rectangle([x - w / 2, y - h / 2, x + w / 2, y + h / 2], radius=16, fill=col, outline=OL, width=8)
    label(d, x, y, txt, h * 0.55, txtcol)


def house(d, x, y, s, col=(240, 140, 90)):
    d.rectangle([x - s, y - s * 0.2, x + s, y + s], fill=col, outline=OL, width=8)
    d.polygon([(x - s * 1.25, y - s * 0.15), (x, y - s * 1.1), (x + s * 1.25, y - s * 0.15)], fill=(190, 70, 60), outline=OL)
    d.rectangle([x - s * 0.25, y + s * 0.35, x + s * 0.25, y + s], fill=(120, 80, 50), outline=OL, width=5)


def bone(d, x, y, s, ang=0.5):
    ca, sa = math.cos(ang), math.sin(ang)
    x1, y1, x2, y2 = x - s * ca, y - s * sa, x + s * ca, y + s * sa
    d.line([(x1, y1), (x2, y2)], fill=OL, width=int(s * 0.42) + 12)
    for (px, py) in ((x1, y1), (x2, y2)):
        for o in (-1, 1):
            cx, cy = px + o * s * 0.2 * sa, py - o * s * 0.2 * ca
            d.ellipse([cx - s * 0.24, cy - s * 0.24, cx + s * 0.24, cy + s * 0.24], fill=BONE, outline=OL, width=6)
    d.line([(x1, y1), (x2, y2)], fill=BONE, width=int(s * 0.42))


def fist(d, x, y, s, t):
    k = abs(math.sin(t * 7)) * s * 0.25
    x -= k
    d.rounded_rectangle([x - s * 0.5, y - s * 0.45, x + s * 0.5, y + s * 0.45], radius=int(s * 0.25), fill=(240, 196, 160), outline=OL, width=7)
    for j in range(3):
        d.line([(x + s * 0.5, y - s * 0.3 + j * s * 0.3), (x + s * 0.15, y - s * 0.3 + j * s * 0.3)], fill=OL, width=5)
    d.rectangle([x - s * 1.4, y - s * 0.3, x - s * 0.5, y + s * 0.3], fill=(90, 120, 200), outline=OL, width=7)


def art_turtle(cy=1180, s=320, mode="hero"):
    def f(fr, d, lt, t):
        p = ease_out_back((lt - 0.1) / 0.45)
        if mode == "hero":
            p = 1.0  # frame 0 must already show the subject
        if p <= 0: return
        y = cy + (1 - p) * 250 + 60
        if mode == "hero":
            turtle(d, W / 2 - 100, y + 80, 340, t)
            # zipper across the shell
            zx0, zx1, zy = W / 2 - 370, W / 2 + 160, y - 120
            d.line([(zx0, zy), (zx1, zy)], fill=(200, 200, 205), width=26)
            for k in range(int((zx1 - zx0) / 22)):
                x = zx0 + k * 22
                d.rectangle([x, zy - 14, x + 10, zy + 14], fill=(160, 160, 170), outline=OL)
            d.rounded_rectangle([zx1 - 10, zy - 30, zx1 + 30, zy + 50], radius=8, fill=(220, 220, 228), outline=OL, width=5)
            cross(d, W / 2 - 100, zy - 10, 130)
        elif mode == "inside":
            turtle(d, W / 2 - 120, y + 80, 330 * p, t, xray=(int(t * 5) % 3 == 0))
            label(d, W / 2 + 300, y - 330, "?", 220, YELLOW)
        elif mode == "naked":
            q = max(0.0, min(1.0, (lt - 0.1) / 1.0))
            # empty shell on the left
            pts = shell_poly(W / 2 - 260, y + 120, 220)
            d.polygon(pts, fill=SHELL, outline=OL); d.line(pts, fill=OL, width=10)
            d.rounded_rectangle([W / 2 - 490, y + 100, W / 2 - 30, y + 140], radius=12, fill=RIM, outline=OL, width=6)
            # bare turtle (same head as turtle()) in striped boxers, tiptoeing right, then freezes and looks back
            k = 1.6
            walk = q < 1
            bx = W / 2 + 20 + 170 * q
            by = y + 40 - (20 * abs(math.sin(t * 8)) if walk else 0)
            sx = lambda v: bx + v * k
            sy = lambda v: by + v * k
            for lx in (-35, 35):
                sw = 10 * math.sin(t * 8) if walk else 0
                d.line([(sx(lx), sy(60)), (sx(lx + sw), sy(115))], fill=OL, width=int(18 * k))
                d.line([(sx(lx), sy(60)), (sx(lx + sw), sy(115))], fill=GREEN, width=int(10 * k))
            d.polygon([(sx(-55), sy(-20)), (sx(-95), sy(10)), (sx(-50), sy(15))], fill=GREEN, outline=OL)  # tail
            d.ellipse([sx(-60), sy(-140), sx(60), sy(40)], fill=GREEN, outline=OL, width=6)
            d.rounded_rectangle([sx(-66), sy(-10), sx(66), sy(60)], radius=16, fill=(250, 250, 250), outline=OL, width=6)
            for j in range(4):
                d.line([(sx(-50 + j * 32), sy(-6)), (sx(-50 + j * 32), sy(56))], fill=(230, 80, 110), width=8)
            # side-on head like turtle(): oval, white eye + pupil, smile
            hx, hy = sx(25), sy(-175)
            d.line([(sx(10), sy(-130)), (hx, hy)], fill=OL, width=int(34 * k))
            d.line([(sx(10), sy(-130)), (hx, hy)], fill=GREEN, width=int(24 * k))
            hr = 48 * k
            d.ellipse([hx - hr, hy - hr * 0.8, hx + hr, hy + hr * 0.8], fill=GREEN, outline=OL, width=6)
            look = 1 if walk else -1
            ex, ey, er = hx + 14 * look * k, hy - 8 * k, 13 * k
            d.ellipse([ex - er, ey - er, ex + er, ey + er], fill=WHITE, outline=OL, width=3)
            d.ellipse([ex - er * 0.45 + er * 0.35 * look, ey - er * 0.45, ex + er * 0.45 + er * 0.35 * look, ey + er * 0.45], fill=OL)
            d.arc([hx - 10 * k + 10 * look * k, hy + 2 * k, hx + 30 * k + 10 * look * k, hy + 26 * k], 10, 150, fill=OL, width=4)
            if not walk:
                label(d, sx(70), sy(-280), "!", 130, YELLOW)
        elif mode == "bones":
            turtle(d, W / 2 - 120, y + 80, 350 * p, t, xray=True)
            label(d, W / 2 - 300, y - 360, "SPINE", 80, BONE)
            label(d, W / 2 + 260, y - 300, "RIBS", 80, BONE)
        elif mode == "knock":
            turtle(d, W / 2 - 40, y + 140, 280 * p, t)
            house(d, W / 2 - 300, y - 330, 110)
            cross(d, W / 2 - 300, y - 330, 120)
            if lt > 0.5:
                fist(d, W / 2 + 260, y - 140, 110, t)
                label(d, W / 2 + 250, y - 330, "KNOCK", 90, YELLOW)
        elif mode == "nails":
            # zoomed scute
            x0, y0, rr = W / 2 - 230, y - 80, 210 * p
            hexp = [(x0 + rr * math.cos(math.pi / 3 * j + math.pi / 6), y0 + rr * math.sin(math.pi / 3 * j + math.pi / 6)) for j in range(6)]
            d.polygon(hexp, fill=SHELL, outline=OL); d.line(hexp + [hexp[0]], fill=OL, width=12)
            for j in range(3):
                d.arc([x0 - rr * (0.3 + 0.2 * j), y0 - rr * (0.3 + 0.2 * j), x0 + rr * (0.3 + 0.2 * j), y0 + rr * (0.3 + 0.2 * j)], 0, 360, fill=SHELL2, width=6)
            label(d, W / 2, y - 80, "=", 160, WHITE)
            if lt > 0.5:
                fx, fy = W / 2 + 250, y - 40
                d.rounded_rectangle([fx - 90, fy - 230, fx + 90, fy + 230], radius=90, fill=(240, 196, 160), outline=OL, width=8)
                d.rounded_rectangle([fx - 62, fy - 205, fx + 62, fy - 60], radius=50, fill=(255, 225, 225), outline=OL, width=6)
                d.arc([fx - 40, fy - 190, fx, fy - 120], 180, 260, fill=WHITE, width=8)
            label(d, W / 2, y + 260, "KERATIN", 100, YELLOW)
        elif mode == "scratch":
            turtle(d, W / 2 - 120, y + 80, 330 * p, t, look=-1)
            a = 0.25 * math.sin(t * 9)
            x0, y0 = W / 2 - 150 + 60 * math.sin(t * 9), y - 200
            d.line([(x0, y0), (x0 + 380, y0 - 300)], fill=OL, width=26)
            d.line([(x0, y0), (x0 + 380, y0 - 300)], fill=(190, 130, 70), width=14)
            d.rounded_rectangle([x0 - 60, y0 - 20, x0 + 30, y0 + 30], radius=12, fill=(190, 130, 70), outline=OL, width=6)
            if lt > 0.6:
                for k in range(3):
                    heart(d, W / 2 + 300 + 50 * k, y - 330 - 90 * k + 10 * math.sin(t * 3 + k), 2.4 + 0.5 * k, (255, 90, 130))
        elif mode == "shoulders":
            turtle(d, W / 2 - 120, y + 80, 350 * p, t, xray=True, glow_shoulders=lt > 0.5)
            if lt > 0.5:
                label(d, W / 2 + 250, y - 330, "SHOULDER", 58, BONE)
                label(d, W / 2 + 250, y - 268, "BLADES", 58, BONE)
                d.line([(W / 2 + 230, y - 230), (W / 2 + 150, y - 160)], fill=BONE, width=10)
            if lt > 0.9:
                d.rounded_rectangle([W / 2 - 300, y + 200, W / 2 + 300, y + 320], radius=30, fill=REDX, outline=OL, width=8)
                label(d, W / 2, y + 260, "ONLY TURTLES", 80, WHITE)
        elif mode == "quiz":
            house(d, W / 2 - 260, y - 120, 120)
            bone(d, W / 2 + 235, y - 120, 130)
            sign(d, W / 2 - 260, y - 440, 280, 110, "HOUSE", (200, 90, 60))
            sign(d, W / 2 + 235, y - 440, 280, 110, "BONES", (90, 110, 150))
            turtle(d, W / 2 - 100, y + 230, 170, t)
    return f


if __name__ == "__main__":
    ims = []
    for nm in ("hero", "inside", "naked", "bones", "knock", "nails", "scratch", "shoulders", "quiz"):
        fr = Image.new("RGBA", (W, H), (40, 52, 22, 255)); d = ImageDraw.Draw(fr)
        art_turtle(mode=nm)(fr, d, 2.4, 0.4)
        ims.append(fr.convert("RGB").resize((270, 480)))
    sh = Image.new("RGB", (270 * len(ims), 480))
    for i, im in enumerate(ims): sh.paste(im, (i * 270, 0))
    sh.save("/tmp/claude-0/turtle_art.jpg")
