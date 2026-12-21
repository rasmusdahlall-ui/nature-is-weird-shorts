"""Mistletoe sticker illustration: forked green stems, paired smooth oval yellow-green leaves, clusters of pearly white
berries, hung upside-down from a red ribbon bow. Side character: a round speckled songbird (thrush-like), own design.
Modes: hero (sprig + bow + kiss hearts + guilty bird, frame-0 ready), name (sprig with a '?' tag, bird whistles),
parasite (green ball in a bare tree, straw into branch, drops), berries (bird gulps white berries),
glue (cartoon white splat + seed on branch, goo strands), wipe (bird wipes beak on branch like a napkin),
cannon (berry pops, seed flies with speed lines), dung ('MISTEL + TAN' -> 'DUNG? + TWIG', hearts deflate),
quiz (lips OR running shoes).
Used in #20 (2026-12-22 batch). Own work, drawn in code."""
import math
from engine import *

OL = (0, 0, 0)
LEAF, LEAF2, STEM = (150, 196, 70), (108, 150, 48), (96, 128, 52)
BERRY, BERRY2 = (246, 246, 232), (210, 214, 200)
RIB, RIB2 = (220, 36, 52), (160, 22, 38)
BIRD, BIRD2, BELLY, BEAK = (150, 104, 70), (112, 76, 50), (244, 226, 196), (240, 170, 40)
BARK, BARK2 = (110, 80, 58), (80, 56, 40)
PINK = (255, 110, 150)


def label(d, x, y, txt, size=60, col=WHITE):
    d.text((x, y), txt, font=font(ANTON, max(1, int(size))), anchor="mm", fill=col, stroke_width=7, stroke_fill=OL)


def oval_leaf(d, x, y, ang, L, w):
    """smooth rounded oval leaf from (x, y) toward ang (deg) - mistletoe leaves are blunt, not spiky."""
    a = math.radians(ang); ca, sa = math.cos(a), math.sin(a); px, py = -sa, ca
    pts = []
    for k in range(17):
        u = k / 16
        r = math.sin(math.pi * u) ** 0.7 * w
        pts.append((x + ca * L * u + px * r, y + sa * L * u + py * r))
    for k in range(16, -1, -1):
        u = k / 16
        r = math.sin(math.pi * u) ** 0.7 * w
        pts.append((x + ca * L * u - px * r, y + sa * L * u - py * r))
    d.polygon(pts, fill=LEAF, outline=OL)
    d.line(pts + [pts[0]], fill=OL, width=max(2, int(w * 0.16)), joint="curve")
    d.line([(x + ca * L * 0.15, y + sa * L * 0.15), (x + ca * L * 0.8, y + sa * L * 0.8)], fill=LEAF2, width=max(1, int(w * 0.12)))


def berry(d, x, y, r):
    d.ellipse([x - r, y - r, x + r, y + r], fill=BERRY, outline=OL, width=max(2, int(r * 0.28)))
    d.ellipse([x - r * 0.5, y - r * 0.55, x - r * 0.1, y - r * 0.15], fill=WHITE)
    d.ellipse([x + r * 0.15, y + r * 0.15, x + r * 0.35, y + r * 0.35], fill=(90, 90, 80))


def berries(d, x, y, s, n=4):
    for dx, dy in ((-0.075, 0.0), (0.075, 0.0), (0.0, 0.1)):
        berry(d, x + dx * s, y + dy * s, s * 0.07)


def sprig(d, cx, cy, s, t=0, down=True):
    """forked sprig hanging from (cx, cy). s ~ overall length."""
    sg = 1 if down else -1
    wob = 3 * math.sin(t * 1.6)
    # main stem then forks (Y shapes)
    nodes = []
    def branch(x, y, ang, L, depth):
        a = math.radians(ang)
        x2, y2 = x + math.cos(a) * L, y + math.sin(a) * L * sg
        d.line([(x, y), (x2, y2)], fill=OL, width=max(3, int(s * 0.05)))
        d.line([(x, y), (x2, y2)], fill=STEM, width=max(1, int(s * 0.03)))
        if depth == 0:
            nodes.append((x2, y2, ang))
            return
        branch(x2, y2, ang - 32 + wob, L * 0.78, depth - 1)
        branch(x2, y2, ang + 32 + wob, L * 0.78, depth - 1)
        nodes.append((x2, y2, None))
    branch(cx, cy, 90, s * 0.28, 2)
    # leaves: pairs at the tips
    for x, y, ang in nodes:
        if ang is None:
            continue
        for side in (-1, 1):
            la = ang + side * 26
            oval_leaf(d, x, y, la if down else -la, s * 0.34, s * 0.085)
    # berry clusters in the forks
    for x, y, ang in nodes:
        if ang is None:
            berries(d, x, y + s * 0.03 * sg, s, 4)
    for x, y, ang in nodes[:2]:
        pass


def bow(d, cx, cy, s):
    for side in (-1, 1):
        d.polygon([(cx, cy), (cx + side * s * 0.5, cy - s * 0.32), (cx + side * s * 0.55, cy + s * 0.22)], fill=RIB, outline=OL)
        d.line([(cx, cy), (cx + side * s * 0.5, cy - s * 0.32), (cx + side * s * 0.55, cy + s * 0.22), (cx, cy)], fill=OL, width=max(3, int(s * 0.07)))
        d.line([(cx, cy), (cx + side * s * 0.28, cy + s * 0.75)], fill=OL, width=max(4, int(s * 0.17)))
        d.line([(cx, cy), (cx + side * s * 0.28, cy + s * 0.75)], fill=RIB2, width=max(2, int(s * 0.1)))
    d.ellipse([cx - s * 0.14, cy - s * 0.14, cx + s * 0.14, cy + s * 0.14], fill=RIB, outline=OL, width=max(3, int(s * 0.06)))


def hung_sprig(d, cx, cy, s, t=0):
    """ribbon from the top, bow, sprig below the bow."""
    d.line([(cx, cy - s * 0.9), (cx, cy)], fill=OL, width=12)
    d.line([(cx, cy - s * 0.9), (cx, cy)], fill=RIB, width=6)
    sprig(d, cx, cy + s * 0.05, s, t)
    bow(d, cx, cy, s * 0.35)


def heart(d, cx, cy, s, fill=PINK):
    d.ellipse([cx - s, cy - s * 0.8, cx, cy + s * 0.2], fill=fill, outline=OL, width=6)
    d.ellipse([cx, cy - s * 0.8, cx + s, cy + s * 0.2], fill=fill, outline=OL, width=6)
    d.polygon([(cx - s * 0.97, cy - s * 0.15), (cx + s * 0.97, cy - s * 0.15), (cx, cy + s * 1.05)], fill=fill)
    d.line([(cx - s * 0.97, cy - s * 0.15), (cx, cy + s * 1.05), (cx + s * 0.97, cy - s * 0.15)], fill=OL, width=6)


def bird(d, cx, cy, s, t=0, flip=1, mouth="closed", eye="side"):
    """round speckled songbird facing right if flip=1."""
    f = flip
    # tail
    d.polygon([(cx - f * s * 0.75, cy + s * 0.05), (cx - f * s * 1.35, cy - s * 0.25), (cx - f * s * 1.3, cy + s * 0.25)], fill=BIRD2, outline=OL)
    d.line([(cx - f * s * 0.75, cy + s * 0.05), (cx - f * s * 1.35, cy - s * 0.25), (cx - f * s * 1.3, cy + s * 0.25), (cx - f * s * 0.75, cy + s * 0.05)], fill=OL, width=6)
    # legs
    for k in (-0.2, 0.15):
        d.line([(cx + f * s * k, cy + s * 0.7), (cx + f * s * k, cy + s * 1.0)], fill=BEAK, width=max(3, int(s * 0.07)))
    # body
    d.ellipse([cx - s * 0.85, cy - s * 0.75, cx + s * 0.85, cy + s * 0.8], fill=BIRD, outline=OL, width=max(4, int(s * 0.08)))
    d.ellipse([cx - s * 0.35 + f * s * 0.15, cy - s * 0.15, cx + s * 0.45 + f * s * 0.15, cy + s * 0.72], fill=BELLY)
    for k in range(7):  # speckles
        sx = cx + f * s * 0.1 + ((k * 37) % 5 - 2) * s * 0.12
        sy = cy + s * 0.05 + (k % 3) * s * 0.18
        d.ellipse([sx - s * 0.04, sy - s * 0.04, sx + s * 0.04, sy + s * 0.04], fill=BIRD2)
    # wing
    d.chord([cx - s * 0.6 - f * s * 0.1, cy - s * 0.25, cx + s * 0.3 - f * s * 0.1, cy + s * 0.5], 0, 180, fill=BIRD2, outline=OL, width=6)
    # eye
    ex, ey = cx + f * s * 0.45, cy - s * 0.32
    d.ellipse([ex - s * 0.13, ey - s * 0.13, ex + s * 0.13, ey + s * 0.13], fill=WHITE, outline=OL, width=4)
    off = {"side": (f * 0.04, 0), "up": (0, -0.05), "guilty": (-f * 0.05, 0.03)}[eye]
    d.ellipse([ex + off[0] * s - s * 0.06, ey + off[1] * s - s * 0.06, ex + off[0] * s + s * 0.06, ey + off[1] * s + s * 0.06], fill=OL)
    # beak
    bx, by = cx + f * s * 0.8, cy - s * 0.2
    if mouth == "open":
        d.polygon([(bx, by - s * 0.08), (bx + f * s * 0.4, by - s * 0.2), (bx + f * s * 0.05, by)], fill=BEAK, outline=OL)
        d.polygon([(bx, by + s * 0.05), (bx + f * s * 0.35, by + s * 0.18), (bx + f * s * 0.05, by)], fill=BEAK, outline=OL)
    elif mouth == "whistle":
        wx = bx + f * s * 0.08
        d.ellipse([wx - s * 0.09, by - s * 0.08, wx + s * 0.09, by + s * 0.08], fill=BEAK, outline=OL, width=4)
    else:
        d.polygon([(bx, by - s * 0.1), (bx + f * s * 0.38, by), (bx, by + s * 0.1)], fill=BEAK, outline=OL)
        d.line([(bx, by - s * 0.1), (bx + f * s * 0.38, by), (bx, by + s * 0.1)], fill=OL, width=4)


def branch_h(d, x0, x1, y, th=40):
    d.rounded_rectangle([x0, y - th / 2, x1, y + th / 2], radius=int(th / 2), fill=BARK, outline=OL, width=8)
    for k in range(int((x1 - x0) / 120)):
        xx = x0 + 60 + k * 120
        d.arc([xx - 20, y - 8, xx + 20, y + 8], 200, 340, fill=BARK2, width=4)


def lips(d, cx, cy, s):
    d.chord([cx - s, cy - s * 0.55, cx + s, cy + s * 0.55], 180, 360, fill=(230, 40, 70), outline=OL, width=7)
    d.chord([cx - s, cy - s * 0.4, cx + s, cy + s * 0.7], 0, 180, fill=(230, 40, 70), outline=OL, width=7)
    d.line([(cx - s * 0.95, cy + 2), (cx + s * 0.95, cy + 2)], fill=OL, width=6)


def shoe(d, cx, cy, s, lift=0):
    y = cy - lift
    d.rounded_rectangle([cx - s, y - s * 0.45, cx + s * 0.9, y + s * 0.15], radius=int(s * 0.3), fill=(60, 130, 230), outline=OL, width=7)
    d.rectangle([cx - s, y + s * 0.05, cx + s * 0.95, y + s * 0.28], fill=WHITE, outline=OL, width=6)
    for k in range(3):
        d.line([(cx - s * 0.2 + k * s * 0.22, y - s * 0.35), (cx - s * 0.05 + k * s * 0.22, y - s * 0.1)], fill=WHITE, width=5)


def speed(d, x, y, L, n=4, col=WHITE):
    for k in range(n):
        yy = y - 40 + k * 26
        d.line([(x - L + k * 15, yy), (x - 20, yy)], fill=col, width=7)


def art_mistletoe(cy=1220, s=330, mode="hero"):
    def f(fr, d, lt, t):
        p = ease_out_back((lt - 0.1) / 0.45)
        if mode == "hero":
            p = 1.0  # frame 0 must already show the subject
        if p <= 0: return
        y = cy + (1 - p) * 250
        if mode == "hero":
            hung_sprig(d, W / 2, y - 440, s * 2.2, t)
            for k, (hx, hy, hs) in enumerate(((W / 2 - 400, y + 120, 70), (W / 2 + 400, y + 60, 60), (W / 2 + 330, y + 260, 42))):
                bob = 12 * math.sin(t * 2.2 + k)
                heart(d, hx, hy + bob, hs)
            bird(d, 190, y - 470, s * 0.38, t, flip=1, eye="guilty")
            if lt > 2.4:
                label(d, 190, y - 600, "oops", max(1, 64 * ease_out_back((lt - 2.4) / 0.35)), YELLOW)
        elif mode == "name":
            hung_sprig(d, W / 2 - 80, y - 360, s * 1.4 * p, t)
            d.line([(W / 2 + 40, y - 200), (W / 2 + 230, y - 120)], fill=OL, width=6)
            d.rounded_rectangle([W / 2 + 200, y - 180, W / 2 + 420, y + 20], radius=24, fill=(250, 240, 210), outline=OL, width=8)
            label(d, W / 2 + 310, y - 80, "?", 150 * p, (200, 40, 40))
            bird(d, W / 2 + 250, y + 330, s * 0.42, t, flip=-1, mouth="whistle", eye="up")
            if lt > 0.6:
                label(d, W / 2 + 20, y + 230, "tweet", 64)
        elif mode == "parasite":
            # bare tree with a green ball
            tx = W / 2 - 40
            d.polygon([(tx - 60, y + 520), (tx + 60, y + 520), (tx + 30, y - 100), (tx - 30, y - 100)], fill=BARK, outline=OL)
            for a, L in ((-60, 380), (-120, 340), (-30, 300), (-150, 260)):
                ar = math.radians(a)
                d.line([(tx, y - 60), (tx + math.cos(ar) * L, y - 60 + math.sin(ar) * L)], fill=OL, width=34)
                d.line([(tx, y - 60), (tx + math.cos(ar) * L, y - 60 + math.sin(ar) * L)], fill=BARK, width=22)
            bx, by = tx + math.cos(math.radians(-60)) * 250, y - 60 + math.sin(math.radians(-60)) * 250
            r = s * 0.55 * p
            for k in range(14):
                a = k * 2 * math.pi / 14
                oval_leaf(d, bx, by, math.degrees(a), r, r * 0.25)
            for k in range(5):
                a = k * 1.3
                berry(d, bx + math.cos(a) * r * 0.4, by + math.sin(a) * r * 0.4, s * 0.05)
            # straw + drops
            if lt > 0.7:
                d.line([(bx - 10, by + 20), (bx - 80, by + 170)], fill=OL, width=34)
                d.line([(bx - 10, by + 20), (bx - 80, by + 170)], fill=(240, 120, 120), width=22)
                for k in range(3):
                    q = (lt * 0.9 + k / 3) % 1
                    dx, dy = bx - 80 + 70 * q, by + 170 - 150 * q
                    drop(d, dx + 60, dy, 26, (90, 180, 255))
                label(d, W / 2 + 200, y + 180, "SLURP", 90, YELLOW)
        elif mode == "berries":
            branch_h(d, 60, W - 60, y + 160)
            sprig(d, W / 2 + 200, y + 160, s * 0.9, t)
            bird(d, W / 2 - 200, y + 10, s * 0.6 * p, t, flip=1, mouth="open" if int(lt * 4) % 2 else "closed")
            if lt > 0.5:
                berry(d, W / 2 + 10, y - 60 + 10 * math.sin(lt * 8), s * 0.07)
                label(d, W / 2 - 200, y - 330, "NOM", 90, YELLOW)
        elif mode == "glue":
            branch_h(d, 60, W - 60, y + 120, 54)
            sx = W / 2
            q = min(1.0, max(0.0, (lt - 0.2) / 0.4))
            # falling seed then splat
            if q < 1:
                berry(d, sx, y - 420 + 520 * q, s * 0.06)
            else:
                d.ellipse([sx - 110, y + 70, sx + 110, y + 120], fill=(250, 250, 245), outline=OL, width=6)
                for k in (-1, 0, 1):
                    d.ellipse([sx + k * 80 - 22, y + 115, sx + k * 80 + 22, y + 160], fill=(250, 250, 245), outline=OL, width=5)
                berry(d, sx, y + 70, s * 0.07)
                for k in range(3):  # goo strands
                    d.line([(sx - 60 + k * 60, y + 140), (sx - 70 + k * 60, y + 230 + 20 * math.sin(t * 3 + k))], fill=(240, 240, 200), width=7)
                label(d, sx, y - 200, "STUCK!", 120 * ease_out_back((lt - 0.6) / 0.35), YELLOW)
            bird(d, W - 170, y - 330, s * 0.35, t, flip=-1, eye="guilty")
        elif mode == "wipe":
            branch_h(d, 60, W - 60, y + 140)
            sw = 40 * math.sin(lt * 9)
            bird(d, W / 2 + sw, y - 110, s * 0.75 * p, t, flip=1, eye="side")
            for k in range(3):
                berry(d, W / 2 + 230 + k * 50, y + 112, s * 0.045)
            if lt > 0.9:
                label(d, W / 2, y + 230, "RUDE.", 120 * ease_out_back((lt - 0.9) / 0.35), YELLOW)
        elif mode == "cannon":
            bx, by = W / 2 - 300, y + 160
            sprig(d, bx, by - 330, s * 1.4, t)
            q = (lt * 0.8) % 1.0
            if lt > 0.4:
                sx = bx + 120 + 650 * min(1.0, (lt - 0.4) / 0.6)
                sy = by - 120 - 260 * math.sin(min(1.0, (lt - 0.4) / 0.6) * math.pi * 0.6)
                speed(d, sx, sy, 240)
                berry(d, sx, sy, s * 0.07)
                label(d, bx + 40, by - 430, "POP!", 100, YELLOW)
                label(d, W / 2 + 200, y + 200, "PEW", 120, YELLOW)
        elif mode == "dung":
            label(d, W / 2 - 220, y - 300, "MISTEL", 110 * p, WHITE)
            label(d, W / 2 + 270, y - 300, "TAN", 110 * p, WHITE)
            label(d, W / 2 + 40, y - 300, "+", 90 * p, WHITE)
            if lt > 0.8:
                q = ease_out_back((lt - 0.8) / 0.4)
                d.line([(W / 2 - 220, y - 220), (W / 2 - 220, y - 130)], fill=YELLOW, width=12)
                d.line([(W / 2 + 270, y - 220), (W / 2 + 270, y - 130)], fill=YELLOW, width=12)
                label(d, W / 2 - 220, y - 50, "DUNG?", 110 * q, YELLOW)
                label(d, W / 2 + 270, y - 50, "TWIG", 110 * q, YELLOW)
            sprig(d, W / 2, y + 90, s * 0.9, t)
            if lt > 1.4:
                sq = max(0.25, 1 - (lt - 1.4) * 0.6)
                heart(d, W / 2 - 300, y + 420, 60 * sq, (230, 140, 170))
                heart(d, W / 2 + 300, y + 420, 60 * sq, (230, 140, 170))
        elif mode == "quiz":
            lips(d, W / 2 - 240, y - 60, s * 0.5 * p)
            shoe(d, W / 2 + 250, y - 40, s * 0.5 * p, lift=abs(30 * math.sin(lt * 7)))
            speed(d, W / 2 + 90, y - 40, 120, 3)
            label(d, W / 2 - 240, y + 200, "KISS", 90, YELLOW)
            label(d, W / 2 + 250, y + 200, "RUN", 90, YELLOW)
            label(d, W / 2, y - 230, "or", 70)
            hung_sprig(d, W / 2, y - 460, s * 0.8, t)
    return f


if __name__ == "__main__":
    ims = []
    for nm in ("hero", "name", "parasite", "berries", "glue", "wipe", "cannon", "dung", "quiz"):
        fr = Image.new("RGBA", (W, H), (14, 52, 40, 255)); d = ImageDraw.Draw(fr)
        art_mistletoe(mode=nm)(fr, d, 2.4, 0.4)
        ims.append(fr.convert("RGB").resize((270, 480)))
    sh = Image.new("RGB", (270 * len(ims), 480))
    for i, im in enumerate(ims): sh.paste(im, (i * 270, 0))
    sh.save("/tmp/claude-0/mistletoe_art.jpg")
