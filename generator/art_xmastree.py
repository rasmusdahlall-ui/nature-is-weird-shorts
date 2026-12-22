"""Christmas tree + praying-mantis egg case sticker illustrations (own design, drawn in code).
Tree: three scalloped fir tiers, brown trunk, red pot, yellow star, round baubles, fairy lights.
Egg case (ootheca): tan foamy ridged oval glued to a twig. Nymphs: tiny green mantises (triangle head, big eyes,
folded front 'praying' arms) - generic, own design.
Modes: hero (tree + circled twig with egg case, frame-0 ready), panic (worried bauble face + '?!'),
case (close-up twig + foamy case, 'FALL' leaf), eggs (case cut-away with ~100 dots), warm (house + heater -> sun),
hatch (nymphs climbing out onto baubles, one in a tiny generic red hat), rare (one tree highlighted in a big grid),
outside (scissors snip twig -> outdoor shrub, 'no bite' badge), quiz (real tree vs fake tree in a box).
Used in #21 (2026-12-23 batch)."""
import math, random
from engine import *

OL = (0, 0, 0)
PINE, PINE2, PINE3 = (40, 150, 80), (26, 112, 60), (70, 186, 104)
TRUNK, POT, POT2 = (120, 78, 46), (210, 44, 52), (150, 26, 36)
CASE, CASE2 = (214, 176, 120), (170, 132, 86)
MANT, MANT2 = (140, 210, 90), (96, 160, 60)
BAUBLES = [(230, 50, 60), (60, 140, 240), (250, 200, 40), (200, 80, 200), (250, 250, 250)]
LIGHT = [(255, 230, 120), (255, 120, 120), (140, 220, 255), (180, 255, 150)]
TWIG = (110, 74, 48)


def label(d, x, y, txt, size=60, col=WHITE):
    d.text((x, y), txt, font=font(ANTON, max(1, int(size))), anchor="mm", fill=col, stroke_width=7, stroke_fill=OL)


def tier(d, cx, top, w, h, col):
    """scalloped triangle tier: apex at (cx, top), base width w, height h."""
    pts = [(cx, top)]
    n = 6
    for k in range(n + 1):
        x = cx + w / 2 - k * w / n
        pts.append((x, top + h + (14 if k % 2 else 0)))
    d.polygon(pts, fill=col, outline=OL)
    d.line(pts + [pts[0]], fill=OL, width=9, joint="curve")


def bauble(d, x, y, r, col):
    d.ellipse([x - r, y - r, x + r, y + r], fill=col, outline=OL, width=max(3, int(r * 0.22)))
    d.rectangle([x - r * 0.3, y - r * 1.3, x + r * 0.3, y - r * 0.85], fill=(200, 200, 200), outline=OL, width=3)
    d.ellipse([x - r * 0.55, y - r * 0.6, x - r * 0.15, y - r * 0.2], fill=WHITE)


def star(d, cx, cy, r, t=0):
    rr = r * (1 + 0.06 * math.sin(t * 4))
    pts = []
    for k in range(10):
        a = -math.pi / 2 + k * math.pi / 5
        q = rr if k % 2 == 0 else rr * 0.45
        pts.append((cx + math.cos(a) * q, cy + math.sin(a) * q))
    d.polygon(pts, fill=YELLOW, outline=OL)
    d.line(pts + [pts[0]], fill=OL, width=7)


def tree(d, cx, base, s, t=0, lights=True, baubles=True, face=None):
    """tree standing with pot bottom at y=base. s ~ total height."""
    H_ = s
    pot_h = H_ * 0.13
    d.polygon([(cx - H_ * 0.14, base - pot_h), (cx + H_ * 0.14, base - pot_h), (cx + H_ * 0.11, base), (cx - H_ * 0.11, base)], fill=POT, outline=OL)
    d.line([(cx - H_ * 0.14, base - pot_h), (cx + H_ * 0.14, base - pot_h), (cx + H_ * 0.11, base), (cx - H_ * 0.11, base), (cx - H_ * 0.14, base - pot_h)], fill=OL, width=8)
    d.rectangle([cx - H_ * 0.04, base - pot_h - H_ * 0.08, cx + H_ * 0.04, base - pot_h], fill=TRUNK, outline=OL, width=6)
    top = base - H_
    tiers = [(0.36, 0.30, PINE), (0.20, 0.36, PINE2), (0.05, 0.34, PINE)]
    # draw bottom tier first
    boxes = []
    for i, (ty, th, col) in enumerate(((0.47, 0.40, PINE2), (0.27, 0.34, PINE), (0.08, 0.28, PINE3))):
        w = H_ * (0.78 - i * 0.18)
        tier(d, cx, top + H_ * ty, w, H_ * th, col)
        boxes.append((top + H_ * ty, w, H_ * th))
    star(d, cx, top + H_ * 0.08, H_ * 0.07, t)
    if lights:
        for i, (ty, w, th) in enumerate(boxes):
            for k in range(5):
                u = (k + 0.5) / 5
                yy = ty + th * (0.55 + 0.3 * u)
                half = w / 2 * (yy - ty) / th * 0.85
                xx = cx - half + 2 * half * u
                on = 0.5 + 0.5 * math.sin(t * 5 + k * 1.3 + i)
                c = LIGHT[(k + i) % 4]
                r = 9 + 5 * on
                d.ellipse([xx - r, yy - r, xx + r, yy + r], fill=c, outline=OL, width=3)
    if baubles:
        rnd = random.Random(7)
        for i, (ty, w, th) in enumerate(boxes):
            for k in range(3):
                u = (k + 0.5) / 3
                yy = ty + th * 0.82
                half = w / 2 * 0.78
                xx = cx - half + 2 * half * u + rnd.uniform(-15, 15)
                bauble(d, xx, yy + (k % 2) * 18, H_ * 0.032, BAUBLES[(k + i * 2) % 5])
    return boxes


def twig(d, x0, y0, x1, y1, w=16):
    d.line([(x0, y0), (x1, y1)], fill=OL, width=w + 10)
    d.line([(x0, y0), (x1, y1)], fill=TWIG, width=w)
    # needles
    L = math.hypot(x1 - x0, y1 - y0); n = int(L / 26)
    for k in range(1, n):
        u = k / n; x, y = x0 + (x1 - x0) * u, y0 + (y1 - y0) * u
        for sd in (-1, 1):
            d.line([(x, y), (x + 18, y + sd * 34)], fill=OL, width=9)
            d.line([(x, y), (x + 18, y + sd * 34)], fill=PINE3, width=4)


def egg_case(d, cx, cy, s, cut=False, wob=0):
    """foamy ridged tan oval, s = length."""
    a = math.radians(wob)
    d.ellipse([cx - s * 0.5, cy - s * 0.32, cx + s * 0.5, cy + s * 0.32], fill=CASE, outline=OL, width=max(4, int(s * 0.04)))
    for k in range(1, 7):
        x = cx - s * 0.5 + k * s / 7
        hh = s * 0.32 * math.sqrt(max(0, 1 - ((x - cx) / (s * 0.5)) ** 2))
        d.arc([x - s * 0.06, cy - hh, x + s * 0.06, cy + hh], 250, 110, fill=CASE2, width=max(2, int(s * 0.02)))
    d.line([(cx - s * 0.42, cy - s * 0.05), (cx + s * 0.42, cy - s * 0.05)], fill=CASE2, width=max(2, int(s * 0.025)))
    if cut:
        d.chord([cx - s * 0.38, cy - s * 0.22, cx + s * 0.38, cy + s * 0.25], 0, 180, fill=(250, 236, 200), outline=OL, width=4)
        for k in range(14):
            ex = cx - s * 0.3 + (k % 7) * s * 0.1
            ey = cy + s * 0.04 + (k // 7) * s * 0.08
            d.ellipse([ex - s * 0.03, ey - s * 0.02, ex + s * 0.03, ey + s * 0.03], fill=(244, 210, 120), outline=OL, width=2)


def mantis(d, x, y, s, t=0, flip=1, hat=False):
    """tiny green mantis nymph standing at (x, y) (feet), facing right if flip=1."""
    f = flip
    bob = s * 0.03 * math.sin(t * 6 + x)
    y = y + bob
    # abdomen + thorax (long thin)
    ab = [(x - f * s * 0.55, y - s * 0.3), (x - f * s * 0.05, y - s * 0.38)]
    d.line(ab, fill=OL, width=max(6, int(s * 0.2)))
    d.line(ab, fill=MANT, width=max(3, int(s * 0.13)))
    th = [(x - f * s * 0.05, y - s * 0.38), (x + f * s * 0.25, y - s * 0.72)]
    d.line(th, fill=OL, width=max(5, int(s * 0.12)))
    d.line(th, fill=MANT, width=max(2, int(s * 0.07)))
    # legs (4 walking)
    for lx in (-0.35, -0.12):
        for sd in (-1, 1):
            kx = x + f * s * lx + sd * s * 0.12
            d.line([(x + f * s * lx, y - s * 0.33), (kx, y - s * 0.5), (kx + sd * s * 0.12, y)], fill=OL, width=max(3, int(s * 0.05)))
    # folded front arms ("praying")
    hx, hy = x + f * s * 0.25, y - s * 0.72
    arm = [(x + f * s * 0.15, y - s * 0.6), (x + f * s * 0.42, y - s * 0.5), (x + f * s * 0.36, y - s * 0.72)]
    d.line(arm, fill=OL, width=max(5, int(s * 0.1)))
    d.line(arm, fill=MANT2, width=max(2, int(s * 0.05)))
    # triangle head + big eyes
    tri = [(hx - s * 0.16, hy - s * 0.1), (hx + s * 0.16, hy - s * 0.1), (hx + f * s * 0.04, hy + s * 0.12)]
    d.polygon(tri, fill=MANT, outline=OL)
    d.line(tri + [tri[0]], fill=OL, width=max(3, int(s * 0.04)))
    for sd in (-1, 1):
        ex, ey = hx + sd * s * 0.14, hy - s * 0.1
        d.ellipse([ex - s * 0.08, ey - s * 0.08, ex + s * 0.08, ey + s * 0.08], fill=WHITE, outline=OL, width=max(2, int(s * 0.03)))
        d.ellipse([ex - s * 0.035 + f * s * 0.02, ey - s * 0.035, ex + s * 0.035 + f * s * 0.02, ey + s * 0.035], fill=OL)
    # antennae
    for sd in (-1, 1):
        d.line([(hx + sd * s * 0.06, hy - s * 0.16), (hx + sd * s * 0.2 + f * s * 0.1, hy - s * 0.5)], fill=OL, width=max(2, int(s * 0.025)))
    if hat:
        hp = [(hx - s * 0.18, hy - s * 0.17), (hx + s * 0.18, hy - s * 0.17), (hx + f * s * 0.25, hy - s * 0.5)]
        d.polygon(hp, fill=(220, 40, 50), outline=OL)
        d.rectangle([hx - s * 0.2, hy - s * 0.22, hx + s * 0.2, hy - s * 0.14], fill=WHITE, outline=OL, width=2)
        px, py = hp[2]
        d.ellipse([px - s * 0.06, py - s * 0.06, px + s * 0.06, py + s * 0.06], fill=WHITE, outline=OL, width=2)


def circle_hl(d, x, y, r, lt):
    q = max(0.0, min(1.0, lt / 0.5))
    d.arc([x - r, y - r, x + r, y + r], -90, -90 + 360 * q, fill=YELLOW, width=14)


def house(d, cx, base, s, col=(240, 200, 150)):
    d.rectangle([cx - s * 0.5, base - s * 0.6, cx + s * 0.5, base], fill=col, outline=OL, width=8)
    d.polygon([(cx - s * 0.62, base - s * 0.58), (cx, base - s * 1.05), (cx + s * 0.62, base - s * 0.58)], fill=(180, 60, 50), outline=OL)
    d.line([(cx - s * 0.62, base - s * 0.58), (cx, base - s * 1.05), (cx + s * 0.62, base - s * 0.58), (cx - s * 0.62, base - s * 0.58)], fill=OL, width=8)
    d.rectangle([cx - s * 0.12, base - s * 0.3, cx + s * 0.12, base], fill=(120, 80, 50), outline=OL, width=6)
    for sx in (-0.32, 0.32):
        d.rectangle([cx + s * sx - s * 0.1, base - s * 0.45, cx + s * sx + s * 0.1, base - s * 0.27], fill=(255, 220, 110), outline=OL, width=6)


def sun(d, cx, cy, r, t=0):
    for k in range(10):
        a = k * math.pi / 5 + t * 0.6
        d.line([(cx + math.cos(a) * r * 1.2, cy + math.sin(a) * r * 1.2), (cx + math.cos(a) * r * 1.6, cy + math.sin(a) * r * 1.6)], fill=OL, width=16)
        d.line([(cx + math.cos(a) * r * 1.2, cy + math.sin(a) * r * 1.2), (cx + math.cos(a) * r * 1.6, cy + math.sin(a) * r * 1.6)], fill=YELLOW, width=8)
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=YELLOW, outline=OL, width=8)
    d.arc([cx - r * 0.5, cy - r * 0.2, cx + r * 0.5, cy + r * 0.55], 20, 160, fill=OL, width=7)
    for sd in (-1, 1):
        d.ellipse([cx + sd * r * 0.35 - 10, cy - r * 0.3 - 10, cx + sd * r * 0.35 + 10, cy - r * 0.3 + 10], fill=OL)


def scissors(d, cx, cy, s, open_=0.3):
    for sd in (-1, 1):
        a = sd * open_
        bx, by = cx + math.cos(a) * s, cy + math.sin(a) * s
        d.line([(cx, cy), (bx, by)], fill=OL, width=24)
        d.line([(cx, cy), (bx, by)], fill=(210, 220, 230), width=12)
        hx, hy = cx - math.cos(-a) * s * 0.45, cy - math.sin(-a) * s * 0.45
        d.ellipse([hx - s * 0.17, hy - s * 0.12, hx + s * 0.17, hy + s * 0.12], outline=OL, width=22)
        d.ellipse([hx - s * 0.17, hy - s * 0.12, hx + s * 0.17, hy + s * 0.12], outline=(230, 60, 70), width=12)
    d.ellipse([cx - 12, cy - 12, cx + 12, cy + 12], fill=(120, 120, 120), outline=OL, width=4)


def shrub(d, cx, base, s):
    for k, (dx, dy, r) in enumerate(((-0.35, -0.3, 0.33), (0.35, -0.3, 0.33), (0, -0.5, 0.4), (0, -0.22, 0.38))):
        x, y, rr = cx + dx * s, base + dy * s, r * s
        d.ellipse([x - rr, y - rr, x + rr, y + rr], fill=(60, 150, 70), outline=OL, width=8)
    d.line([(cx - s * 0.6, base), (cx + s * 0.6, base)], fill=OL, width=10)


def art_xmastree(cy=1220, s=330, mode="hero"):
    def f(fr, d, lt, t):
        p = ease_out_back((lt - 0.1) / 0.45)
        if mode == "hero":
            p = 1.0  # frame 0 must already show the subject
        if p <= 0: return
        y = cy + (1 - p) * 250
        if mode == "hero":
            tree(d, W / 2 - 60, y + 330, s * 2.55, t)
            # circled twig with egg case on the right
            tx, ty = W / 2 + 300, y + 30
            twig(d, W / 2 + 120, ty + 40, tx + 140, ty - 20)
            egg_case(d, tx + 20, ty + 40, 120, wob=3 * math.sin(t * 5))
            circle_hl(d, tx + 20, ty + 30, 125, 10)
            label(d, tx + 20, ty + 200, "?!", 110, YELLOW)
        elif mode == "panic":
            tree(d, W / 2, y + 330, s * 2.3 * min(1, p), t)
            # a big worried bauble face
            bx, by = W / 2 + 280, y - 80
            r = 95 * p
            bauble(d, bx, by, r, (230, 50, 60))
            d.ellipse([bx - r * 0.45, by - r * 0.2, bx - r * 0.15, by + r * 0.15], fill=WHITE, outline=OL, width=4)
            d.ellipse([bx + r * 0.15, by - r * 0.2, bx + r * 0.45, by + r * 0.15], fill=WHITE, outline=OL, width=4)
            d.ellipse([bx - r * 0.25, by + r * 0.35, bx + r * 0.25, by + r * 0.7], fill=OL)
            if lt > 0.5:
                label(d, W / 2 - 300, y - 200, "HOLD ON", 90, YELLOW)
        elif mode == "case":
            twig(d, 80, y - 40, W - 120, y - 160, 26)
            egg_case(d, W / 2, y - 60, 380 * p, wob=0)
            label(d, W / 2, y + 220, "FOAMY", 110 * p, YELLOW)
            if lt > 1.7:
                mantis(d, W / 2 - 300 - (1 - min(1, (lt - 1.7) / 0.4)) * 400, y + 330, 240, t, flip=1)
            # falling autumn leaves
            for k in range(3):
                q = (lt * 0.35 + k / 3) % 1
                lx, ly = 180 + k * 360 + 40 * math.sin(lt * 2 + k), y - 520 + 360 * q
                d.ellipse([lx - 30, ly - 16, lx + 30, ly + 16], fill=(230, 140, 40), outline=OL, width=5)
            if lt > 1.7:
                label(d, W / 2 + 300, y + 300, "IN FALL", 90 * ease_out_back((lt - 1.7) / 0.35), WHITE)
        elif mode == "eggs":
            twig(d, 80, y - 140, W - 80, y - 220, 22)
            egg_case(d, W / 2, y - 10, 600 * p, cut=lt > 0.5)
            if lt > 0.9:
                label(d, W / 2, y + 275, "x100", 140 * ease_out_back((lt - 0.9) / 0.35), YELLOW)
        elif mode == "warm":
            house(d, W / 2 - 160, y + 345, 520 * p)
            tree(d, W / 2 - 160, y + 325, 220 * p, t, baubles=False)
            # outside snow vs inside warm
            for k in range(8):
                sx = 90 + (k * 137) % 900; sy = (y - 540 + (lt * 60 + k * 90) % 300)
                d.ellipse([sx - 10, sy - 10, sx + 10, sy + 10], fill=(255, 255, 255, 200))
            if lt > 0.6:
                sun(d, W / 2 + 280, y - 250, 100 * ease_out_back((lt - 0.6) / 0.4), t)
                label(d, W / 2 + 280, y - 30, "SPRING?", 90, YELLOW)
            egg_case(d, W / 2 + 300, y + 260, 150, wob=8 * math.sin(t * 9))
        elif mode == "hatch":
            twig(d, 60, y + 260, W - 60, y + 190, 24)
            egg_case(d, W / 2 - 250, y + 250, 230)
            for k in range(6):
                q = max(0.0, min(1.0, (lt - 0.15 * k) / 0.5))
                mx = W / 2 - 200 + q * (120 + k * 95)
                my = y + 230 - q * (60 + (k % 3) * 160)
                if q > 0:
                    mantis(d, mx, my, 150 + 40 * (k == 3), t + k, flip=1, hat=(k == 3))
            bauble(d, W / 2 + 330, y - 230, 80, (60, 140, 240))
            if lt > 1.0:
                label(d, W / 2 - 170, y - 300, "SURPRISE", 90, YELLOW)
        elif mode == "rare":
            rows, cols = 4, 6
            for r_ in range(rows):
                for c_ in range(cols):
                    x = 150 + c_ * 156; yy = y - 430 + r_ * 190
                    hi = (r_ == 2 and c_ == 3)
                    tree(d, x, yy + 150, 140 if not hi else 170, t, lights=hi, baubles=False)
            circle_hl(d, 150 + 3 * 156, y - 430 + 2 * 190 + 70, 115, lt)
        elif mode == "outside":
            # twig with case, scissors snip, arrow to an outdoor shrub
            twig(d, 120, y - 260, 560, y - 330, 20)
            egg_case(d, 360, y - 270, 150)
            op = 0.35 * abs(math.sin(lt * 5)) if lt < 0.9 else 0.05
            scissors(d, 640, y - 300, 230, op)
            shrub(d, W / 2 + 230, y + 290, 340)
            d.line([(560, y - 140), (W / 2 + 180, y + 60)], fill=WHITE, width=12)
            d.polygon([(W / 2 + 180, y + 100), (W / 2 + 205, y + 30), (W / 2 + 130, y + 50)], fill=WHITE)
            if lt > 0.3:
                # 'no bite' badge
                bx, by = 250, y + 120
                d.ellipse([bx - 130, by - 130, bx + 130, by + 130], fill=(255, 255, 255), outline=OL, width=10)
                mantis(d, bx - 20, by + 60, 160, t, flip=1)
                d.ellipse([bx - 110, by - 110, bx + 110, by + 110], outline=(220, 40, 50), width=16)
                d.line([(bx - 78, by + 78), (bx + 78, by - 78)], fill=(220, 40, 50), width=16)
                label(d, bx, by + 185, "NO BITE", 80, YELLOW)
        elif mode == "quiz":
            tree(d, W / 2 - 250, y + 220, 600 * p, t)
            # fake tree: same shape, plastic box + tag
            tree(d, W / 2 + 250, y + 220, 600 * p, t, lights=False, baubles=False)
            d.rectangle([W / 2 + 120, y + 100, W / 2 + 380, y + 250], fill=(200, 170, 120), outline=OL, width=8)
            label(d, W / 2 + 250, y + 175, "BOX", 60, WHITE)
            label(d, W / 2 - 250, y + 295, "REAL", 100, YELLOW)
            label(d, W / 2 + 250, y + 295, "FAKE", 100, YELLOW)
            label(d, W / 2, y + 60, "or", 70)
            if lt > 0.5:
                egg_case(d, W / 2 - 160, y - 120, 70, wob=6 * math.sin(t * 8))
    return f


if __name__ == "__main__":
    ims = []
    for nm in ("hero", "panic", "case", "eggs", "warm", "hatch", "rare", "outside", "quiz"):
        fr = Image.new("RGBA", (W, H), (60, 30, 18, 255)); d = ImageDraw.Draw(fr)
        art_xmastree(mode=nm)(fr, d, 2.4, 0.4)
        ims.append(fr.convert("RGB").resize((270, 480)))
    sh = Image.new("RGB", (270 * len(ims), 480))
    for i, im in enumerate(ims): sh.paste(im, (i * 270, 0))
    sh.save("/tmp/claude-0/xmastree_art.jpg")
