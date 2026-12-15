"""Cat sticker illustration (front view): orange tabby, big head with pointed ears, forehead 'M' stripes, green eyes,
pink nose, whiskers, striped tail. Mouth can be open (meow) or closed (purr/sniff).
Modes: hero (meowing up at YOU + speech bubble), twocats (two silent cats with a ?), kitten (kitten meows at mom),
sniff (two cats, hiss/growl/sniff labels), human (cat meows, hand pours food), study (owner gets it, stranger '???'),
purr (low purr wave with a high cry spike), baby (cry ~ baby cry, owner runs to the bowl), quiz (MEOW or PURR? + follow).
Used in #16 (2026-12-16 batch). Own work, drawn in code."""
import math
from engine import *

OR, OR2, CREAM, EYE, NOSE, OL = (238, 140, 52), (196, 98, 30), (252, 226, 186), (110, 200, 90), (240, 130, 150), (0, 0, 0)
GREY, GREY2 = (150, 150, 165), (108, 108, 124)
BOWL = (70, 120, 220)


def cat_head(d, cx, cy, r, t=0, mouth="meow", col=OR, col2=OR2, look=0.0):
    # ears
    for side in (-1, 1):
        ex = cx + side * r * 0.62
        d.polygon([(ex - side * r * 0.42, cy - r * 0.55), (ex + side * r * 0.2, cy - r * 1.25), (ex + side * r * 0.42, cy - r * 0.2)], fill=col, outline=OL, width=7)
        d.polygon([(ex - side * r * 0.22, cy - r * 0.6), (ex + side * r * 0.14, cy - r * 1.02), (ex + side * r * 0.27, cy - r * 0.38)], fill=NOSE)
    d.ellipse([cx - r * 1.05, cy - r * 0.9, cx + r * 1.05, cy + r * 0.85], fill=col, outline=OL, width=8)
    # forehead stripes ('M')
    for k in (-1, 0, 1):
        x = cx + k * r * 0.25
        d.line([(x, cy - r * 0.85), (x + k * r * 0.05, cy - r * 0.5)], fill=col2, width=max(1, int(r * 0.08)))
    for side in (-1, 1):  # cheek stripes
        for j in range(2):
            y = cy + r * 0.05 + j * r * 0.18
            d.line([(cx + side * r * 1.0, y), (cx + side * r * 0.72, y + r * 0.04)], fill=col2, width=max(1, int(r * 0.07)))
    # muzzle
    d.ellipse([cx - r * 0.5, cy + r * 0.05, cx + r * 0.5, cy + r * 0.72], fill=CREAM)
    # eyes
    blink = 2.4 < (t % 3.7) < 2.55
    for side in (-1, 1):
        ex, ey, er = cx + side * r * 0.42, cy - r * 0.18, r * 0.24
        if blink or mouth == "purr":
            d.arc([ex - er, ey - er * 0.6, ex + er, ey + er * 0.6], 200, 340, fill=OL, width=max(1, int(r * 0.07)))
        else:
            d.ellipse([ex - er, ey - er, ex + er, ey + er], fill=EYE, outline=OL, width=6)
            px = ex + look * er * 0.35
            d.ellipse([px - er * 0.22, ey - er * 0.8, px + er * 0.22, ey + er * 0.8], fill=(15, 15, 15))
            d.ellipse([px - er * 0.55, ey - er * 0.6, px - er * 0.2, ey - er * 0.25], fill=WHITE)
    # nose
    ny = cy + r * 0.12
    d.polygon([(cx - r * 0.12, ny), (cx + r * 0.12, ny), (cx, ny + r * 0.12)], fill=NOSE, outline=OL)
    # whiskers
    for side in (-1, 1):
        for j in (-1, 0, 1):
            d.line([(cx + side * r * 0.35, cy + r * 0.32 + j * r * 0.06), (cx + side * r * 1.25, cy + r * 0.25 + j * r * 0.16)], fill=OL, width=4)
    # mouth
    my = cy + r * 0.3
    if mouth == "meow":
        o = r * (0.16 + 0.05 * math.sin(t * 8))
        d.ellipse([cx - r * 0.2, my, cx + r * 0.2, my + o * 2], fill=(120, 30, 40), outline=OL, width=6)
        d.ellipse([cx - r * 0.1, my + o * 1.1, cx + r * 0.1, my + o * 1.9], fill=NOSE)
    else:
        d.arc([cx - r * 0.2, my - r * 0.08, cx, my + r * 0.12], 0, 180, fill=OL, width=6)
        d.arc([cx, my - r * 0.08, cx + r * 0.2, my + r * 0.12], 0, 180, fill=OL, width=6)


def cat(fr, d, cx, cy, s, t=0, mouth="meow", col=OR, col2=OR2, tail=True, look=0.0):
    """cx, cy = body centre; head sits above; cat spans ~cy-1.6s .. cy+0.8s"""
    if tail:
        pts = [(cx + s * 0.5 + k * s * 0.1, cy + s * 0.5 - math.sin(k * 0.5 + t * 2) * s * 0.18 - k * s * 0.07) for k in range(10)]
        d.line(pts, fill=OL, width=max(1, int(s * 0.2)), joint="curve")
        d.line(pts, fill=col, width=max(1, int(s * 0.14)), joint="curve")
    d.ellipse([cx - s * 0.62, cy - s * 0.55, cx + s * 0.62, cy + s * 0.8], fill=col, outline=OL, width=8)
    d.ellipse([cx - s * 0.32, cy - s * 0.35, cx + s * 0.32, cy + s * 0.6], fill=CREAM)
    for k in range(3):  # body stripes
        y = cy - s * 0.2 + k * s * 0.25
        for side in (-1, 1):
            d.line([(cx + side * s * 0.6, y), (cx + side * s * 0.4, y + s * 0.05)], fill=col2, width=max(1, int(s * 0.07)))
    for side in (-1, 1):  # paws
        px = cx + side * s * 0.22
        d.ellipse([px - s * 0.17, cy + s * 0.62, px + s * 0.17, cy + s * 0.85], fill=col, outline=OL, width=6)
    cat_head(d, cx, cy - s * 0.95, s * 0.62, t, mouth, col, col2, look)


def bubble(d, x, y, txt, size=70, tail_to=None, col=WHITE):
    f = font(ANTON, max(1, int(size)))
    bb = d.textbbox((x, y), txt, font=f, anchor="mm")
    pad = size * 0.4
    box = [bb[0] - pad, bb[1] - pad, bb[2] + pad, bb[3] + pad]
    if tail_to:
        d.polygon([(x - size * 0.3, box[3] - 4), (x + size * 0.3, box[3] - 4), tail_to], fill=col, outline=OL)
    d.rounded_rectangle(box, radius=int(size * 0.5), fill=col, outline=OL, width=7)
    d.text((x, y), txt, font=f, anchor="mm", fill=OL)


def wave(d, x0, x1, y, amp, freq, t, col, w=10, spike=None):
    pts = []
    for k in range(120):
        u = k / 119
        a = amp * math.sin(u * freq * 2 * math.pi + t * 4)
        if spike:
            a += spike * math.exp(-((u - 0.55) / 0.05) ** 2) * math.sin(u * 140 + t * 20)
        pts.append((x0 + u * (x1 - x0), y + a))
    d.line(pts, fill=OL, width=w + 10, joint="curve")
    d.line(pts, fill=col, width=w, joint="curve")


def person(d, x, y, s, col=(90, 110, 160)):
    d.ellipse([x - s * 0.3, y - s * 1.3, x + s * 0.3, y - s * 0.7], fill=(240, 200, 160), outline=OL, width=6)
    d.rounded_rectangle([x - s * 0.45, y - s * 0.65, x + s * 0.45, y + s * 0.5], radius=int(s * 0.3), fill=col, outline=OL, width=7)


def art_cat(cy=1180, s=320, mode="hero"):
    def f(fr, d, lt, t):
        p = ease_out_back((lt - 0.1) / 0.45)
        if mode == "hero":
            p = 1.0  # frame 0 must already show the cat
        if p <= 0: return
        y = cy + (1 - p) * 250
        fb = font(POP, 54)
        if mode == "hero":
            cat(fr, d, W / 2, y + 40, s, t, "meow")
            bubble(d, 200, y - s * 1.2, "MEOW!", 72, tail_to=(W / 2 - 60, y - s * 0.6))
        elif mode == "twocats":
            cat(fr, d, W / 2 - 230, y + 40, s * 0.7 * p, t, "purr", tail=False)
            cat(fr, d, W / 2 + 230, y + 40, s * 0.7 * p, t, "purr", GREY, GREY2, tail=False)
            if lt > 1.5:
                q2 = ease_out_back((lt - 1.5) / 0.35)
                q = font(ANTON, max(1, int(200 * q2)))
                d.text((W / 2, y - s * 0.9), "?", font=q, anchor="mm", fill=YELLOW, stroke_width=10, stroke_fill=OL)
                for x in (W / 2 - 230, W / 2 + 230):
                    cross(d, x + 150, y - s * 1.05, max(1, 40 * q2))
        elif mode == "kitten":
            cat(fr, d, W / 2 - 170, y + 20, s * 0.85 * p, t, "purr", GREY, GREY2)
            k = max(0.0, min(1.0, (lt - 1.6) / 0.4))
            if k > 0:
                kx = W / 2 + 250 + (1 - ease_out(k)) * 500
                cat(fr, d, kx, y + 180, s * 0.42 * p, t, "meow", tail=False, look=-1)
                if k >= 1:
                    bubble(d, kx, y - s * 0.55, "mew!", 62, tail_to=(kx - 10, y - s * 0.2))
            d.text((W / 2 - 170, y + s * 1.0), "MOM", font=fb, anchor="mm", fill=WHITE, stroke_width=6, stroke_fill=OL)
        elif mode == "sniff":
            cat(fr, d, W / 2 - 220, y + 40, s * 0.7 * p, t, "meow", tail=False, look=1)
            cat(fr, d, W / 2 + 220, y + 40, s * 0.7 * p, t, "purr", GREY, GREY2, look=-1)
            words = (("sniff sniff", 0, 0.95),)
            for k, (w, dx, dy) in enumerate(words):
                if lt > 0.3 + k * 0.45:
                    d.text((W / 2 + dx, y + s * dy), w, font=font(ANTON, 76), anchor="mm", fill=YELLOW, stroke_width=7, stroke_fill=OL)
        elif mode == "human":
            cat(fr, d, W / 2 - 160, y + 60, s * 0.8 * p, t, "meow", look=1)
            bx, by = W / 2 + 260, y + 230
            d.chord([bx - 150, by - 90, bx + 150, by + 90], 0, 180, fill=BOWL, outline=OL, width=7)
            d.rectangle([bx - 150, by - 6, bx + 150, by + 6], fill=BOWL, outline=OL, width=5)
            hx, hy = bx + 40, by - 420 + math.sin(t * 3) * 10
            d.rounded_rectangle([hx - 60, hy - 80, hx + 90, hy + 50], radius=40, fill=(240, 200, 160), outline=OL, width=7)
            for k in range(6):  # falling kibble
                ky = hy + 80 + ((lt * 260 + k * 55) % 320)
                d.ellipse([bx - 20 + (k % 3) * 18, ky - 14, bx + 10 + (k % 3) * 18, ky + 14], fill=(150, 90, 40), outline=OL, width=3)
            d.text((W / 2 + 260, y - s * 1.35), "IT WORKS", font=font(ANTON, 90), anchor="mm", fill=YELLOW, stroke_width=8, stroke_fill=OL)
        elif mode == "study":
            cat(fr, d, W / 2, y + 170, s * 0.5 * p, t, "meow", tail=False)
            for side, lab, sym, col in ((-1, "OWNER", "!", YELLOW), (1, "STRANGER", "???", WHITE)):
                x = W / 2 + side * 290
                person(d, x, y - 110, 200 * p, (90, 110, 160) if side < 0 else (120, 120, 120))
                d.text((x, y + 60), lab, font=fb, anchor="mm", fill=WHITE, stroke_width=6, stroke_fill=OL)
            if lt > 0.6:
                check(d, W / 2 - 290 + 120, y - 320, 45)
                cross(d, W / 2 + 290 + 120, y - 320, 45)
        elif mode == "purr":
            cat(fr, d, W / 2, y + 150, s * 0.72 * p, t, "purr")
            spike = 0 if lt < 0.8 else min(1, (lt - 0.8) / 0.5) * 70
            wave(d, 110, W - 110, y - 470, 40, 3, t, (160, 160, 200), 14)
            wave(d, 110, W - 110, y - 470, 0, 3, t, YELLOW, 8, spike=spike)
        elif mode == "baby":
            cat(fr, d, W / 2 - 220, y + 160, s * 0.7 * p, t, "purr", tail=False)
            # baby bottle icon
            bx, by = W / 2 + 250, y - 240
            d.rounded_rectangle([bx - 70, by - 120, bx + 70, by + 150], radius=40, fill=WHITE, outline=OL, width=7)
            d.rectangle([bx - 60, by + 20, bx + 60, by + 140], fill=(250, 240, 200))
            d.rounded_rectangle([bx - 50, by - 170, bx + 50, by - 110], radius=20, fill=(255, 170, 190), outline=OL, width=6)
            d.ellipse([bx - 22, by - 215, bx + 22, by - 160], fill=(255, 170, 190), outline=OL, width=6)
            d.text((bx, by + 230), "~ BABY CRY", font=fb, anchor="mm", fill=YELLOW, stroke_width=6, stroke_fill=OL)
            for k in range(3):  # sound arcs from the cat
                r = 80 + k * 55 + (lt * 120 % 55)
                cx0, cy0 = W / 2 - 220, y - s * 0.55
                d.arc([cx0 - r, cy0 - r, cx0 + r, cy0 + r], -60, 20, fill=YELLOW, width=10)
        elif mode == "quiz":
            cat(fr, d, W / 2, y + 40, s * 0.85 * p, t, "meow" if int(lt * 2) % 2 == 0 else "purr")
            if lt > 2.3:
                d.text((W / 2, y + s * 1.05), "Follow for more weird nature", font=font(POP, 46), anchor="mm", fill=WHITE, stroke_width=6, stroke_fill=OL)
    return f


if __name__ == "__main__":
    ims = []
    for nm in ("hero", "twocats", "kitten", "sniff", "human", "study", "purr", "baby", "quiz"):
        fr = Image.new("RGBA", (W, H), (64, 96, 78, 255)); d = ImageDraw.Draw(fr)
        art_cat(mode=nm)(fr, d, 2.4, 0.4)
        ims.append(fr.convert("RGB").resize((270, 480)))
    sh = Image.new("RGB", (270 * len(ims), 480))
    for i, im in enumerate(ims): sh.paste(im, (i * 270, 0))
    sh.save("/tmp/claude-0/cat_art.jpg")
