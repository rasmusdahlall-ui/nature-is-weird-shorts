"""Owl sticker illustration (front view): round brown body with chest bars, pale face disc, two huge yellow eyes,
hooked beak, ear tufts, talons on a branch. The head is drawn on its own layer and masked to a circle so the
face can slide round to the back of the head (a cartoon 'head turn').
Modes: hero, turn (270 deg arc), eyes (eyes can't move), bones (14 vs 7 neck bones), pinch (squeezed artery),
holes (bone tunnel ~10x wider than the artery), tanks (blood pools under the jaw), quiz.
Used in #15 (2026-12-15 batch). Own work, drawn in code."""
import math
from engine import *

BR, BR2, FACE, EYE, BEAK, OL = (140, 96, 58), (104, 68, 40), (236, 214, 176), (255, 196, 30), (90, 70, 60), (0, 0, 0)
BRANCH, ART, BONE = (110, 74, 44), (220, 45, 60), (244, 236, 214)


def head_layer(r, turn=0.0, t=0):
    """turn in -1..1: 0 = facing camera, +-1 = face fully round the back"""
    im = Image.new("RGBA", (int(r * 2.8), int(r * 2.8)), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    c = im.width / 2
    # ear tufts (outside the mask, so they stay)
    for side in (-1, 1):
        bx = c + side * r * 0.55
        d.polygon([(bx - r * 0.2, c - r * 0.75), (bx + side * r * 0.35, c - r * 1.3), (bx + r * 0.2, c - r * 0.85)], fill=BR2, outline=OL)
    face = Image.new("RGBA", im.size, (0, 0, 0, 0))
    fd = ImageDraw.Draw(face)
    fd.ellipse([c - r, c - r, c + r, c + r], fill=BR)
    off = turn * r * 1.9
    if abs(turn) < 0.95:
        fx = c + off
        fd.ellipse([fx - r * 0.85, c - r * 0.7, fx + r * 0.85, c + r * 0.8], fill=FACE, outline=BR2, width=6)
        blink = 1.9 < (t % 3.3) < 2.02
        for side in (-1, 1):
            ex, ey, er = fx + side * r * 0.4, c - r * 0.05, r * 0.33
            fd.ellipse([ex - er, ey - er, ex + er, ey + er], fill=EYE, outline=OL, width=7)
            if blink:
                fd.line([(ex - er, ey), (ex + er, ey)], fill=OL, width=8)
            else:
                pr = er * 0.55
                fd.ellipse([ex - pr, ey - pr, ex + pr, ey + pr], fill=(15, 10, 10))
                fd.ellipse([ex - pr * 0.6, ey - pr * 0.7, ex - pr * 0.1, ey - pr * 0.2], fill=(255, 255, 255))
        fd.polygon([(fx - r * 0.12, c + r * 0.2), (fx + r * 0.12, c + r * 0.2), (fx, c + r * 0.5)], fill=BEAK, outline=OL)
    # back-of-head feather marks on the other side
    for k in range(5):
        mx = c - off * 0.5 + (k - 2) * r * 0.28
        fd.arc([mx - r * 0.15, c - r * 0.2 + (k % 2) * r * 0.25, mx + r * 0.15, c + r * 0.05 + (k % 2) * r * 0.25], 20, 160, fill=BR2, width=6)
    mask = Image.new("L", im.size, 0)
    ImageDraw.Draw(mask).ellipse([c - r, c - r, c + r, c + r], fill=255)
    im.alpha_composite(Image.composite(face, Image.new("RGBA", im.size, (0, 0, 0, 0)), mask))
    d.ellipse([c - r, c - r, c + r, c + r], outline=OL, width=8)
    return im


def owl(fr, d, cx, cy, s, t=0, turn=0.0, branch=True):
    """cx, cy = body centre; owl spans ~cy-1.45s .. cy+0.9s"""
    if branch:
        d.rounded_rectangle([cx - s * 1.3, cy + s * 0.68, cx + s * 1.3, cy + s * 0.9], radius=int(s * 0.1), fill=BRANCH, outline=OL, width=8)
    # body + wings
    for side in (-1, 1):
        d.ellipse([cx + side * s * 0.55 - s * 0.28, cy - s * 0.35, cx + side * s * 0.55 + s * 0.28, cy + s * 0.65], fill=BR2, outline=OL, width=7)
    d.ellipse([cx - s * 0.62, cy - s * 0.6, cx + s * 0.62, cy + s * 0.75], fill=BR, outline=OL, width=8)
    d.ellipse([cx - s * 0.38, cy - s * 0.3, cx + s * 0.38, cy + s * 0.6], fill=FACE)
    for k in range(4):
        for j in range(3):
            x = cx - s * 0.2 + j * s * 0.2; y = cy - s * 0.12 + k * s * 0.17
            d.arc([x - s * 0.07, y - s * 0.04, x + s * 0.07, y + s * 0.06], 20, 160, fill=BR2, width=5)
    # talons
    for side in (-1, 1):
        for k in range(3):
            tx = cx + side * s * 0.22 + (k - 1) * s * 0.07
            d.line([(tx, cy + s * 0.66), (tx, cy + s * 0.78)], fill=(70, 60, 50), width=max(1, int(s * 0.04)))
    hl = head_layer(s * 0.62, turn, t)
    fr.alpha_composite(hl, (int(cx - hl.width / 2), int(cy - s * 0.95 - hl.height / 2)))


def arc_arrow(d, cx, cy, r, a0, a1, col=YELLOW, w=18):
    d.arc([cx - r, cy - r, cx + r, cy + r], a0, a1, fill=OL, width=w + 12)
    d.arc([cx - r, cy - r, cx + r, cy + r], a0, a1, fill=col, width=w)
    a = math.radians(a1)
    tx, ty = cx + math.cos(a) * r, cy + math.sin(a) * r
    tg = (-math.sin(a), math.cos(a))  # tangent direction (clockwise in screen coords)
    nx, ny = math.cos(a), math.sin(a)
    L = w * 2.2
    d.polygon([(tx + tg[0] * L, ty + tg[1] * L), (tx + nx * L * 0.8, ty + ny * L * 0.8), (tx - nx * L * 0.8, ty - ny * L * 0.8)], fill=col, outline=OL)


def vertebra(d, x, y, w, h, col=BONE):
    d.rounded_rectangle([x - w / 2, y - h / 2, x + w / 2, y + h / 2], radius=int(h * 0.4), fill=col, outline=OL, width=5)


def art_owl(cy=1180, s=330, mode="hero"):
    def f(fr, d, lt, t):
        p = ease_out_back((lt - 0.1) / 0.45)
        if p <= 0: return
        y = cy + (1 - p) * 250
        fb = font(POP, 54)
        if mode == "hero":
            owl(fr, d, W / 2, y, s * p, t, turn=0.0)
        elif mode == "turn":
            # face swings round towards the back and returns
            tr = 0.95 * math.sin((lt - 1.6) * 1.6) if lt > 1.6 else 0.0
            owl(fr, d, W / 2, y + 40, s * 0.9 * p, t, turn=tr)
            hy = y + 40 - s * 0.9 * 0.95 * p
            arc_arrow(d, W / 2, hy, s * 0.82 * p, -90, 180)
            q = font(ANTON, max(1, int(120 * p)))
            d.text((W / 2 + s * 0.95 * p, hy - s * 0.85 * p), "270°", font=q, anchor="mm", fill=YELLOW, stroke_width=8, stroke_fill=OL)
        elif mode == "eyes":
            owl(fr, d, W / 2, y + 120, s * 1.15 * p, t, turn=0.0, branch=False)
            ey = y + 120 - s * 1.15 * 0.95 * p
            for side in (-1, 1):  # crossed-out side arrows
                ax = W / 2 + side * s * 1.0 * p
                d.line([(ax - side * 60, ey), (ax + side * 60, ey)], fill=OL, width=26)
                d.polygon([(ax + side * 95, ey), (ax + side * 45, ey - 40), (ax + side * 45, ey + 40)], fill=YELLOW, outline=OL)
                d.line([(ax - side * 60, ey), (ax + side * 50, ey)], fill=YELLOW, width=14)
                cross(d, ax, ey + 110, 45 * p)
        elif mode == "head":
            tr = 0.9 * math.sin(lt * 2.2)
            owl(fr, d, W / 2, y, s * p, t, turn=tr)
        elif mode == "bones":
            cols = ((W / 2 - 220, 14, "OWL 14", (255, 226, 160)), (W / 2 + 220, 7, "YOU 7", BONE))
            for x, n, lab, col in cols:
                top, bot = y - 400, y + 200
                hgt = (bot - top) / 14
                for k in range(n):
                    yy = top + (k + 0.5) * hgt if n == 14 else top + (k + 0.5) * hgt * 2
                    wig = math.sin(k * 0.6 + t * 1.5) * (30 if n == 14 else 6)
                    vertebra(d, x + wig, yy, 150 * p, (hgt * (0.8 if n == 14 else 1.7)) * p, col)
                d.text((x, bot + 90), lab, font=fb, anchor="mm", fill=(255, 255, 255), stroke_width=6, stroke_fill=OL)
        elif mode == "pinch":
            # a red artery snaking through a twisting neck, squeezed in the middle
            pts = []
            for k in range(40):
                u = k / 39
                yy = y - 500 + u * 760
                xx = W / 2 + math.sin(u * 6 + t * 2) * 70
                w = 70 * p * (1 - 0.8 * math.exp(-((u - 0.5) / 0.08) ** 2))
                pts.append((xx, yy, w))
            for xx, yy, w in pts:
                d.ellipse([xx - w / 2 - 7, yy - w / 2 - 7, xx + w / 2 + 7, yy + w / 2 + 7], fill=OL)
            for xx, yy, w in pts:
                d.ellipse([xx - w / 2, yy - w / 2, xx + w / 2, yy + w / 2], fill=ART)
            mx, my = pts[20][0], pts[20][1]
            for side in (-1, 1):  # pinching fingers/clamps
                d.rounded_rectangle([mx + side * 30 - (90 if side > 0 else -90) * 0 - 55 + side * 60, my - 35, mx + side * 30 + 55 + side * 60, my + 35], radius=30, fill=(200, 200, 210), outline=OL, width=7)
            d.polygon([(W / 2 + 300, y - 420), (W / 2 + 220, y - 280), (W / 2 + 380, y - 280)], fill=YELLOW, outline=OL)
            d.text((W / 2 + 300, y - 320), "!", font=font(ANTON, 90), anchor="mm", fill=OL)
        elif mode == "holes":
            bx, by = W / 2, y - 180
            d.rounded_rectangle([bx - 360 * p, by - 230 * p, bx + 360 * p, by + 230 * p], radius=int(120 * p), fill=BONE, outline=OL, width=9)
            R = 170 * p
            d.ellipse([bx - R, by - R, bx + R, by + R], fill=(60, 40, 40), outline=OL, width=8)
            ar = R / 10 * 2.2  # drawn a bit bigger than true scale so it reads on a phone
            ax = bx + math.sin(t * 2.5) * R * 0.45; ay = by + math.cos(t * 1.9) * R * 0.35
            d.ellipse([ax - ar, ay - ar, ax + ar, ay + ar], fill=ART, outline=OL, width=6)
            d.text((bx, by + 330 * p), "BONE HOLE", font=fb, anchor="mm", fill=(255, 255, 255), stroke_width=6, stroke_fill=OL)
            d.text((bx, by + 400 * p), "(red = artery)", font=font(POP, 40), anchor="mm", fill=(255, 255, 255), stroke_width=5, stroke_fill=OL)
        elif mode == "tanks":
            owl(fr, d, W / 2, y + 60, s * p, t, turn=0.0)
            jy = y + 60 - s * 0.45 * p
            swell = 1 + 0.35 * (0.5 + 0.5 * math.sin(lt * 3))
            for side in (-1, 1):
                bx = W / 2 + side * s * 0.5 * p
                r = 55 * swell * p
                d.ellipse([bx - r, jy - r, bx + r, jy + r], fill=ART, outline=OL, width=7)
                d.ellipse([bx - r * 0.5, jy - r * 0.6, bx - r * 0.1, jy - r * 0.2], fill=(255, 150, 160))
        elif mode == "quiz":
            owl(fr, d, W / 2 - 40, y, s * 0.95 * p, t, turn=0.0)
            q = font(ANTON, max(1, int(220 * p)))
            d.text((W / 2 + 280, y - 600), "?", font=q, fill=YELLOW, stroke_width=10, stroke_fill=OL)
    return f


if __name__ == "__main__":
    ims = []
    for nm, lt in (("hero", 1.8), ("turn", 1.5), ("eyes", 1.8), ("head", 1.2), ("bones", 1.8), ("pinch", 1.8), ("holes", 1.8), ("tanks", 1.8), ("quiz", 1.8)):
        fr = Image.new("RGBA", (W, H), (20, 50, 60, 255)); d = ImageDraw.Draw(fr)
        art_owl(mode=nm)(fr, d, lt, 0.4)
        ims.append(fr.convert("RGB").resize((270, 480)))
    sh = Image.new("RGB", (270 * len(ims), 480))
    for i, im in enumerate(ims): sh.paste(im, (i * 270, 0))
    sh.save("/tmp/claude-0/owl_art.jpg")
