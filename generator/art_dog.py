"""Dog + generic Santa sticker illustrations (own design, drawn in code).
Dog: golden-tan pup head (front view), floppy brown ears, big black nose, pink tongue, brown eyes, head tilt.
Santa: generic round figure (red suit, white beard, hat with pom-pom, black belt) - no brand styling, no named reindeer.
'Dog view' recolours red/green to the same dull brownish tone (simulation, hedged 'probably' in the script).
Modes: hero (dog looks up at red Santa + '?'), worse (Santa behind a frosted loading circle, dog squints),
myth (grey TV filter over dog snaps off, MYTH stamp), cones (your eye 3 dots vs dog eye 2 dots),
blueyellow (blue + yellow ball with ticks, wagging dog), redgreen (red + green baubles slide together -> two brown ones),
grass (split: red ball on grass human view vs dog view, dog sniffs past), onesie (wipe red Santa -> brown Santa, dog meh),
quiz (red toy vs blue toy under a tree, dog looks up at Santa for the loop).
Used in #22 (2026-12-24 batch)."""
import math
from engine import *

OL = (0, 0, 0)
FUR, FUR2, EAR, CREAM = (226, 172, 96), (190, 132, 64), (140, 86, 44), (250, 226, 180)
NOSE, TONGUE, EYE = (30, 24, 22), (240, 110, 130), (90, 56, 30)
RED, RED2, GREEN = (220, 36, 44), (160, 20, 30), (40, 160, 70)
MUD, MUD2 = (150, 128, 84), (118, 100, 66)          # dog-view red/green (dull yellow-brown)
BLUE, YEL = (50, 110, 230), (250, 210, 40)
GRASS, GRASS2 = (60, 160, 70), (40, 120, 50)
GRASS_DOG, GRASS_DOG2 = (160, 140, 90), (130, 112, 72)


def label(d, x, y, txt, size=60, col=WHITE):
    d.text((x, y), txt, font=font(ANTON, max(1, int(size))), anchor="mm", fill=col, stroke_width=7, stroke_fill=OL)


def dog_head(d, cx, cy, r, t=0, tilt=0.0, mood="happy", squint=False):
    """front-view pup head centred at (cx, cy), radius r. tilt shifts features sideways for a head-tilt feel."""
    tx = tilt * r * 0.12
    # floppy ears (behind head)
    for sd in (-1, 1):
        flap = 0.05 * math.sin(t * 3 + sd)
        ex = cx + sd * r * 0.85
        pts = [(cx + sd * r * 0.45, cy - r * 0.75), (ex + sd * r * 0.35, cy - r * 0.45),
               (ex + sd * r * (0.3 + flap), cy + r * 0.55), (ex - sd * r * 0.05, cy + r * 0.7), (cx + sd * r * 0.55, cy - r * 0.1)]
        d.polygon(pts, fill=EAR, outline=OL)
        d.line(pts + [pts[0]], fill=OL, width=max(3, int(r * 0.06)), joint="curve")
    d.ellipse([cx - r, cy - r * 0.95, cx + r, cy + r * 0.9], fill=FUR, outline=OL, width=max(3, int(r * 0.07)))
    # forehead blaze + muzzle
    d.ellipse([cx - r * 0.18 + tx, cy - r * 0.8, cx + r * 0.18 + tx, cy - r * 0.1], fill=CREAM)
    d.ellipse([cx - r * 0.55 + tx, cy + r * 0.0, cx + r * 0.55 + tx, cy + r * 0.78], fill=CREAM, outline=OL, width=max(2, int(r * 0.04)))
    # eyes
    blink = 2.0 < (t % 3.3) < 2.14
    for sd in (-1, 1):
        ex, ey, er = cx + sd * r * 0.4 + tx, cy - r * 0.22, r * 0.17
        if blink or squint or mood == "meh":
            if mood == "meh" and not blink:
                d.ellipse([ex - er, ey - er, ex + er, ey + er], fill=WHITE, outline=OL, width=5)
                d.ellipse([ex - er * 0.55, ey - er * 0.1, ex + er * 0.55, ey + er * 0.9], fill=EYE)
                d.line([(ex - er * 1.1, ey - er * 0.1), (ex + er * 1.1, ey - er * 0.1)], fill=OL, width=max(3, int(r * 0.05)))
            else:
                d.line([(ex - er, ey), (ex + er, ey - sd * er * 0.2)], fill=OL, width=max(3, int(r * 0.06)))
        else:
            d.ellipse([ex - er, ey - er, ex + er, ey + er], fill=EYE, outline=OL, width=5)
            d.ellipse([ex - er * 0.6, ey - er * 0.7, ex - er * 0.1, ey - er * 0.2], fill=WHITE)
    # nose
    nx, ny = cx + tx, cy + r * 0.2
    d.ellipse([nx - r * 0.2, ny - r * 0.13, nx + r * 0.2, ny + r * 0.13], fill=NOSE, outline=OL, width=3)
    d.ellipse([nx - r * 0.1, ny - r * 0.09, nx - r * 0.02, ny - r * 0.03], fill=(120, 120, 120))
    # mouth + tongue
    my = cy + r * 0.42
    d.line([(nx, ny + r * 0.1), (nx, my)], fill=OL, width=max(2, int(r * 0.04)))
    if mood == "meh":
        d.line([(nx - r * 0.2, my + r * 0.03), (nx + r * 0.2, my + r * 0.03)], fill=OL, width=max(2, int(r * 0.05)))
    else:
        d.arc([nx - r * 0.3, my - r * 0.15, nx, my + r * 0.12], 0, 180, fill=OL, width=max(2, int(r * 0.05)))
        d.arc([nx, my - r * 0.15, nx + r * 0.3, my + r * 0.12], 0, 180, fill=OL, width=max(2, int(r * 0.05)))
        if mood == "happy":
            tl = r * (0.28 + 0.04 * math.sin(t * 7))
            d.rounded_rectangle([nx - r * 0.13, my + r * 0.05, nx + r * 0.13, my + r * 0.05 + tl], radius=int(r * 0.12), fill=TONGUE, outline=OL, width=4)
            d.line([(nx, my + r * 0.1), (nx, my + r * 0.02 + tl * 0.7)], fill=(200, 70, 90), width=3)


def dog_body(d, cx, cy, s, t=0, wag=False):
    """sitting body under a head at (cx, cy); s ~ head radius."""
    d.ellipse([cx - s * 0.8, cy + s * 0.5, cx + s * 0.8, cy + s * 2.0], fill=FUR, outline=OL, width=8)
    d.ellipse([cx - s * 0.35, cy + s * 0.7, cx + s * 0.35, cy + s * 1.6], fill=CREAM)
    for sd in (-1, 1):
        d.ellipse([cx + sd * s * 0.45 - s * 0.22, cy + s * 1.75, cx + sd * s * 0.45 + s * 0.22, cy + s * 2.05], fill=FUR, outline=OL, width=6)
    a = 0.7 * math.sin(t * 12) if wag else 0.2
    bx, by = cx + s * 0.75, cy + s * 1.55
    ex, ey = bx + math.cos(-0.8 + a) * s * 0.8, by + math.sin(-0.8 + a) * s * 0.8
    d.line([(bx, by), (ex, ey)], fill=OL, width=max(6, int(s * 0.2)))
    d.line([(bx, by), (ex, ey)], fill=FUR2, width=max(3, int(s * 0.12)))


def dog(d, cx, cy, r, t=0, **kw):
    wag = kw.pop("wag", False)
    dog_body(d, cx, cy, r, t, wag)
    dog_head(d, cx, cy, r, t, **kw)


def santa(d, cx, base, s, t=0, suit=RED, suit2=RED2, wave=True):
    """generic round Santa standing with feet at y=base; s ~ height."""
    bob = s * 0.01 * math.sin(t * 3)
    top = base - s + bob
    # boots
    for sd in (-1, 1):
        d.rounded_rectangle([cx + sd * s * 0.16 - s * 0.11, base - s * 0.08, cx + sd * s * 0.16 + s * 0.11, base], radius=10, fill=(30, 30, 30), outline=OL, width=5)
    # body
    d.ellipse([cx - s * 0.33, top + s * 0.38, cx + s * 0.33, base - s * 0.04], fill=suit, outline=OL, width=8)
    d.rectangle([cx - s * 0.035, top + s * 0.45, cx + s * 0.035, base - s * 0.1], fill=WHITE)
    d.rectangle([cx - s * 0.32, top + s * 0.68, cx + s * 0.32, top + s * 0.75], fill=(30, 30, 30))
    d.rectangle([cx - s * 0.06, top + s * 0.665, cx + s * 0.06, top + s * 0.765], fill=YEL, outline=OL, width=4)
    # arms
    for sd in (-1, 1):
        lift = (0.25 + 0.15 * math.sin(t * 5)) if (wave and sd == 1) else 0
        sx, sy = cx + sd * s * 0.28, top + s * 0.5
        hx, hy = sx + sd * s * 0.2, sy + s * (0.22 - lift * 0.9)
        d.line([(sx, sy), (hx, hy)], fill=OL, width=max(8, int(s * 0.12)))
        d.line([(sx, sy), (hx, hy)], fill=suit, width=max(4, int(s * 0.08)))
        d.ellipse([hx - s * 0.05, hy - s * 0.05, hx + s * 0.05, hy + s * 0.05], fill=(30, 30, 30), outline=OL, width=3)
    # face + beard
    fy = top + s * 0.28
    d.ellipse([cx - s * 0.15, fy - s * 0.13, cx + s * 0.15, fy + s * 0.12], fill=(250, 205, 170), outline=OL, width=5)
    d.chord([cx - s * 0.21, fy - s * 0.06, cx + s * 0.21, fy + s * 0.34], 0, 180, fill=WHITE, outline=OL, width=5)
    for sd in (-1, 1):
        d.ellipse([cx + sd * s * 0.06 - 6, fy - s * 0.04 - 6, cx + sd * s * 0.06 + 6, fy - s * 0.04 + 6], fill=OL)
    d.ellipse([cx - s * 0.035, fy, cx + s * 0.035, fy + s * 0.05], fill=(240, 140, 140), outline=OL, width=2)
    # hat
    hp = [(cx - s * 0.17, fy - s * 0.1), (cx + s * 0.17, fy - s * 0.1), (cx + s * 0.24, top - s * 0.02)]
    d.polygon(hp, fill=suit, outline=OL)
    d.line(hp + [hp[0]], fill=OL, width=6)
    d.rounded_rectangle([cx - s * 0.2, fy - s * 0.15, cx + s * 0.2, fy - s * 0.07], radius=8, fill=WHITE, outline=OL, width=4)
    d.ellipse([cx + s * 0.24 - s * 0.05, top - s * 0.07, cx + s * 0.24 + s * 0.05, top + s * 0.03], fill=WHITE, outline=OL, width=4)


def ball(d, x, y, r, col):
    d.ellipse([x - r, y - r, x + r, y + r], fill=col, outline=OL, width=max(3, int(r * 0.12)))
    d.arc([x - r * 0.9, y - r * 0.4, x + r * 0.9, y + r * 0.4], 10, 170, fill=WHITE, width=max(2, int(r * 0.08)))
    d.ellipse([x - r * 0.55, y - r * 0.6, x - r * 0.2, y - r * 0.3], fill=WHITE)


def bauble(d, x, y, r, col):
    d.ellipse([x - r, y - r, x + r, y + r], fill=col, outline=OL, width=max(3, int(r * 0.12)))
    d.rectangle([x - r * 0.3, y - r * 1.25, x + r * 0.3, y - r * 0.85], fill=(200, 200, 200), outline=OL, width=4)
    d.ellipse([x - r * 0.55, y - r * 0.6, x - r * 0.15, y - r * 0.2], fill=WHITE)


def tick(d, x, y, s):
    d.line([(x - s * 0.5, y), (x - s * 0.1, y + s * 0.4), (x + s * 0.6, y - s * 0.5)], fill=OL, width=max(8, int(s * 0.3)))
    d.line([(x - s * 0.5, y), (x - s * 0.1, y + s * 0.4), (x + s * 0.6, y - s * 0.5)], fill=(90, 220, 110), width=max(4, int(s * 0.17)))


def eye_cones(d, cx, cy, r, cols, title):
    d.ellipse([cx - r, cy - r * 0.6, cx + r, cy + r * 0.6], fill=WHITE, outline=OL, width=8)
    d.ellipse([cx - r * 0.5, cy - r * 0.5, cx + r * 0.5, cy + r * 0.5], fill=(120, 80, 50), outline=OL, width=6)
    d.ellipse([cx - r * 0.22, cy - r * 0.22, cx + r * 0.22, cy + r * 0.22], fill=OL)
    n = len(cols)
    for k, c in enumerate(cols):
        x = cx - (n - 1) * r * 0.32 + k * r * 0.64
        y = cy + r * 0.95
        d.ellipse([x - r * 0.22, y - r * 0.22, x + r * 0.22, y + r * 0.22], fill=c, outline=OL, width=6)
    label(d, cx, cy - r * 0.9, title, r * 0.42, WHITE)


def lights_row(d, y, t, n=8):
    for k in range(n):
        x = 70 + k * (W - 140) / (n - 1)
        yy = y + 28 * math.sin(k * 0.9)
        on = 0.5 + 0.5 * math.sin(t * 4 + k * 1.4)
        c = (BLUE, YEL)[k % 2]
        r = 12 + 5 * on
        d.ellipse([x - r, yy - r, x + r, yy + r], fill=c, outline=OL, width=3)
    d.line([(70 + k * (W - 140) / (n - 1), y + 28 * math.sin(k * 0.9)) for k in range(n)], fill=(20, 40, 20), width=3)


def art_dog(cy=1180, s=320, mode="hero"):
    def f(fr, d, lt, t):
        p = ease_out_back((lt - 0.1) / 0.45)
        if mode == "hero":
            p = 1.0  # frame 0 must already show the subject
        if p <= 0: return
        y = cy + (1 - p) * 250
        if mode == "hero":
            santa(d, W / 2 + 210, y + 160, 560, t)
            dog(d, W / 2 - 190, y - 30, 230, t, tilt=-1)
            label(d, W / 2 - 60, y - 330, "?", 150, YELLOW)
        elif mode == "worse":
            santa(d, W / 2 + 230, y + 170, 520, t, wave=False)
            # frosted 'loading' circle over Santa
            q = min(1.0, lt / 0.4)
            d.ellipse([W / 2 + 230 - 260, y - 210, W / 2 + 230 + 260, y + 220], fill=(200, 200, 220, int(220 * q)), outline=OL, width=8)
            a0 = (lt * 300) % 360
            d.arc([W / 2 + 230 - 90, y - 90, W / 2 + 230 + 90, y + 90], a0, a0 + 270, fill=(70, 70, 90), width=22)
            dog(d, W / 2 - 250, y - 10, 200, t, squint=True, mood="none")
        elif mode == "myth":
            dog(d, W / 2, y - 60, 280 * p, t)
            if lt < 0.9:  # grey TV filter
                d.rectangle([90, y - 470, W - 90, y + 560], fill=(128, 128, 128, 150), outline=OL, width=14)
                for k in range(0, 1030, 24):
                    d.line([(90, y - 470 + k), (W - 90, y - 470 + k)], fill=(60, 60, 60, 90), width=5)
                label(d, W / 2, y - 400, "B&W ?", 80, WHITE)
            else:
                sp = ease_out_back((lt - 0.9) / 0.3)
                d.rounded_rectangle([W / 2 - 230 * sp, y + 290 - 85 * sp, W / 2 + 230 * sp, y + 290 + 85 * sp], radius=20, outline=(230, 40, 50), width=16)
                label(d, W / 2, y + 290, "MYTH", 130 * sp, (230, 40, 50))
        elif mode == "cones":
            eye_cones(d, W / 2 - 250, y - 40, 200 * p, [RED, GREEN, BLUE], "YOU")
            eye_cones(d, W / 2 + 250, y - 40, 200 * p, [YEL, BLUE], "DOG")
            if lt > 0.8:
                dog_head(d, W / 2 + 250, y + 310, 90, t, mood="happy")
        elif mode == "blueyellow":
            dog(d, W / 2, y - 110, 200, t, wag=True)
            ball(d, W / 2 - 320, y + 300, 110 * p, BLUE)
            ball(d, W / 2 + 320, y + 300, 110 * p, YEL)
            if lt > 0.5:
                tick(d, W / 2 - 320, y + 120, 90)
            if lt > 1.1:
                tick(d, W / 2 + 320, y + 120, 90)
        elif mode == "redgreen":
            q = max(0.0, min(1.0, (lt - 0.5) / 1.0))
            xa = W / 2 - 300 + q * 110
            xb = W / 2 + 300 - q * 110
            ca = tuple(int(RED[i] + (MUD[i] - RED[i]) * q) for i in range(3))
            cb = tuple(int(GREEN[i] + (MUD[i] - GREEN[i]) * q) for i in range(3))
            bauble(d, xa, y - 30, 170 * p, ca)
            bauble(d, xb, y - 30, 170 * p, cb)
            if q >= 1:
                label(d, W / 2, y + 200, "SAME?!", 120, YELLOW)
            dog_head(d, W / 2, y + 330, 80, t, squint=lt > 1.6, mood="none")
        elif mode == "grass":
            # split view: left human (red on green), right dog (brown on brown)
            for sd, (g1, g2, bc, lab) in ((-1, (GRASS, GRASS2, RED, "YOU")), (1, (GRASS_DOG, GRASS_DOG2, MUD2, "DOG"))):
                x0 = W / 2 + (sd - 1) * 270
                x1 = x0 + 520
                d.rectangle([x0 + 10, y - 330, x1 - 10, y + 260], fill=g1, outline=OL, width=10)
                for k in range(16):
                    gx = x0 + 30 + (k * 61) % 470; gy = y - 290 + (k * 97) % 520
                    d.line([(gx, gy), (gx + 8, gy - 30)], fill=g2, width=7)
                ball(d, x0 + 260, y + 20, 70, bc)
                label(d, x0 + 260, y - 270, lab, 80, WHITE)
            # dog nose sniffing past (right side)
            sx = W / 2 + 430 - (lt * 120) % 300
            dog_head(d, sx, y + 345, 70, t, squint=True, mood="none")
            if lt > 1.4:
                label(d, W / 2 + 270, y + 170, "WHERE?", 70, YELLOW)
        elif mode == "onesie":
            q = max(0.0, min(1.0, (lt - 0.35) / 0.6))
            cx = W / 2 + 170
            santa(d, cx, y + 170, 560, t)
            if q > 0:
                # wipe from left: brown Santa drawn in a clipped layer
                lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
                santa(ImageDraw.Draw(lay), cx, y + 170, 560, t, suit=MUD, suit2=MUD2)
                mask = Image.new("L", (W, H), 0)
                ImageDraw.Draw(mask).rectangle([0, 0, int(cx - 300 + 600 * q), H], fill=255)
                fr.paste(lay, (0, 0), Image.composite(lay.getchannel("A"), Image.new("L", (W, H), 0), mask))
                if q < 1: d.line([(cx - 300 + 600 * q, y - 430), (cx - 300 + 600 * q, y + 200)], fill=WHITE, width=8)
            dog(d, W / 2 - 280, y + 20, 170, t, mood="meh" if q >= 1 else "none")
            if q >= 1:
                label(d, cx, y - 470, "DOG VIEW", 80, YELLOW)
        elif mode == "quiz":
            # tiny tree + two toys + dog looking up at Santa (loop back to frame 0)
            santa(d, W / 2 + 270, y + 60, 420, t)
            dog(d, W / 2 - 250, y - 120, 170, t, tilt=-1)
            ball(d, W / 2 - 330, y + 300, 95 * p, RED)
            ball(d, W / 2 + 60, y + 300, 95 * p, BLUE)
            label(d, W / 2 - 135, y + 305, "or", 70)
    return f


if __name__ == "__main__":
    ims = []
    for nm in ("hero", "worse", "myth", "cones", "blueyellow", "redgreen", "grass", "onesie", "quiz"):
        fr = Image.new("RGBA", (W, H), (20, 30, 80, 255)); d = ImageDraw.Draw(fr)
        art_dog(mode=nm)(fr, d, 2.4, 0.4)
        ims.append(fr.convert("RGB").resize((270, 480)))
    sh = Image.new("RGB", (270 * len(ims), 480))
    for i, im in enumerate(ims): sh.paste(im, (i * 270, 0))
    sh.save("/tmp/claude-0/dog_art.jpg")
