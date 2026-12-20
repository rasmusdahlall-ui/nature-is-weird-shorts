"""Bull sticker illustration (side view, facing left): dark brown body, cream muzzle, curved cream horns, nose ring-free,
tail tuft, hooves. A flat red cape (generic cloth, no matador, no sword, no blood).
Modes: hero (bull + red cape lying still on the sand, bull not looking at it), nope (cape crossed out, '?' over bull),
eyes (YOU see bright red | BULL sees dull olive), flags (red/blue/white flags, '= SAME'), still (person all in red
frozen, sweat drop, 'BRAVE'), chase (bull runs past the red statue after two moving cowboys), wave (grey cloth
waving, bull ears up, motion lines), quiz (RED cape vs WAVING cape).
Used in #19 (2026-12-21 batch). Own work, drawn in code."""
import math
from engine import *

FUR, FUR2, MUZ, HORN, OL = (92, 56, 36), (66, 40, 26), (226, 196, 160), (244, 232, 200), (0, 0, 0)
RED, OLIVE, GREY = (214, 34, 44), (150, 140, 70), (170, 170, 180)
SAND = (222, 170, 96)
BLUEF, WHITEF = (50, 110, 225), (245, 245, 245)
SKIN = (240, 196, 160)


def label(d, x, y, txt, size=60, col=WHITE):
    d.text((x, y), txt, font=font(ANTON, max(1, int(size))), anchor="mm", fill=col, stroke_width=7, stroke_fill=OL)


def bull(d, cx, cy, s, t=0, ears_up=False, run=0.0, look=0):
    """body centre (cx, cy), facing left. spans ~cx-1.15s .. cx+0.95s, cy-0.75s .. cy+0.75s"""
    ph = t * 9 if run else 0
    # legs (back pair darker)
    for k, lx in enumerate((-0.45, -0.25, 0.35, 0.55)):
        sw = math.sin(ph + k * 1.6) * 0.12 * run
        x = cx + lx * s
        col = FUR2 if k in (1, 3) else FUR
        top, bot = cy + s * 0.2, cy + s * 0.72
        d.polygon([(x - s * 0.08, top), (x + s * 0.08, top), (x + s * 0.07 + sw * s, bot), (x - s * 0.07 + sw * s, bot)], fill=col, outline=OL)
        d.line([(x - s * 0.08, top), (x - s * 0.07 + sw * s, bot)], fill=OL, width=6)
        d.line([(x + s * 0.08, top), (x + s * 0.07 + sw * s, bot)], fill=OL, width=6)
        d.rounded_rectangle([x - s * 0.09 + sw * s, bot - s * 0.04, x + s * 0.09 + sw * s, bot + s * 0.06], radius=int(s * 0.03), fill=(40, 28, 22), outline=OL, width=5)
    # tail
    tw = math.sin(t * 3) * s * 0.08
    d.line([(cx + s * 0.85, cy - s * 0.25), (cx + s * 1.0 + tw, cy + s * 0.15), (cx + s * 0.98 + tw, cy + s * 0.35)], fill=OL, width=14, joint="curve")
    d.line([(cx + s * 0.85, cy - s * 0.25), (cx + s * 1.0 + tw, cy + s * 0.15), (cx + s * 0.98 + tw, cy + s * 0.35)], fill=FUR, width=7, joint="curve")
    d.ellipse([cx + s * 0.9 + tw, cy + s * 0.3, cx + s * 1.06 + tw, cy + s * 0.48], fill=FUR2, outline=OL, width=5)
    # body + hump
    d.ellipse([cx - s * 0.8, cy - s * 0.5, cx + s * 0.92, cy + s * 0.42], fill=FUR, outline=OL, width=8)
    d.ellipse([cx - s * 0.75, cy - s * 0.72, cx - s * 0.05, cy + s * 0.1], fill=FUR, outline=OL, width=8)
    d.ellipse([cx - s * 0.72, cy - s * 0.66, cx - s * 0.02, cy + s * 0.32], fill=FUR)  # hide inner outline
    d.ellipse([cx - s * 0.3, cy - s * 0.2, cx + s * 0.5, cy + s * 0.3], fill=FUR2)
    # head (lowered, left)
    hx, hy, hr = cx - s * 0.88, cy - s * 0.12, s * 0.34
    # horns
    for side, off in ((-1, -0.05), (1, 0.12)):
        bx = hx + off * s
        pts = [(bx - hr * 0.25, hy - hr * 0.7), (bx - hr * 0.9, hy - hr * 1.0), (bx - hr * 1.15, hy - hr * 1.55)]
        if side == 1:
            pts = [(bx + hr * 0.3, hy - hr * 0.75), (bx + hr * 0.95, hy - hr * 1.0), (bx + hr * 1.1, hy - hr * 1.55)]
        d.line(pts, fill=OL, width=int(hr * 0.32) + 10, joint="curve")
        d.line(pts, fill=HORN, width=int(hr * 0.32), joint="curve")
    # ears
    ey = hy - hr * (0.75 if ears_up else 0.45)
    for ex in (hx - hr * 0.95, hx + hr * 0.95):
        d.ellipse([ex - hr * 0.35, ey - hr * 0.16, ex + hr * 0.35, ey + hr * 0.16], fill=FUR, outline=OL, width=6)
    d.ellipse([hx - hr * 0.8, hy - hr * 0.85, hx + hr * 0.8, hy + hr * 0.75], fill=FUR, outline=OL, width=8)
    # muzzle
    d.rounded_rectangle([hx - hr * 0.65, hy + hr * 0.25, hx + hr * 0.65, hy + hr * 1.05], radius=int(hr * 0.35), fill=MUZ, outline=OL, width=7)
    for nx in (hx - hr * 0.3, hx + hr * 0.3):
        d.ellipse([nx - hr * 0.11, hy + hr * 0.55, nx + hr * 0.11, hy + hr * 0.75], fill=(60, 40, 30))
    # eyes
    for ex in (hx - hr * 0.35, hx + hr * 0.35):
        exx = ex + look * hr * 0.08
        d.ellipse([ex - hr * 0.17, hy - hr * 0.35, ex + hr * 0.17, hy - hr * 0.01], fill=WHITE, outline=OL, width=5)
        d.ellipse([exx - hr * 0.08, hy - hr * 0.26, exx + hr * 0.08, hy - hr * 0.1], fill=(15, 15, 15))
    # brow (calm or alert)
    for ex, sg in ((hx - hr * 0.35, 1), (hx + hr * 0.35, -1)):
        d.line([(ex - hr * 0.2, hy - hr * 0.45 - sg * hr * 0.03), (ex + hr * 0.2, hy - hr * 0.45 + sg * hr * 0.03)], fill=OL, width=7)
    # snort puffs
    if not run:
        k = (t * 0.8) % 1.0
        for nx in (hx - hr * 0.5, hx - hr * 0.1):
            r = hr * (0.1 + 0.18 * k)
            d.ellipse([nx - hr * 0.6 * k - r, hy + hr * 1.0 + hr * 0.2 * k - r, nx - hr * 0.6 * k + r, hy + hr * 1.0 + hr * 0.2 * k + r],
                      fill=(255, 255, 255, int(150 * (1 - k))))


def cape(d, x, y, w, col=RED, wave=0.0, t=0, flat=False):
    """cloth: flat = lying on the ground; otherwise hanging from a stick at the top, waving with amplitude `wave`."""
    if flat:
        pts = [(x - w * 0.5, y), (x - w * 0.2, y - w * 0.08), (x + w * 0.25, y - w * 0.05), (x + w * 0.5, y + w * 0.02),
               (x + w * 0.3, y + w * 0.12), (x - w * 0.35, y + w * 0.1)]
        d.polygon(pts, fill=col, outline=OL)
        d.line(pts + [pts[0]], fill=OL, width=7)
        return
    d.line([(x - w * 0.55, y), (x + w * 0.55, y)], fill=(120, 80, 40), width=14)
    n = 10
    top = [(x - w * 0.5 + i * w / n, y + 6) for i in range(n + 1)]
    bot = []
    for i in range(n + 1):
        u = i / n
        bot.append((x - w * 0.5 + u * w + wave * w * 0.18 * math.sin(t * 7 + u * 4), y + w * 0.95 + wave * w * 0.08 * math.sin(t * 6 + u * 5)))
    pts = top + bot[::-1]
    d.polygon(pts, fill=col)
    d.line(pts + [pts[0]], fill=OL, width=7)


def person(d, x, y, s, shirt, pants, hat=None, arms_up=0.0, t=0, sweat=False):
    """simple rounded figure, feet at y, height ~2.2s"""
    d.rounded_rectangle([x - s * 0.22, y - s * 0.95, x - s * 0.04, y], radius=int(s * 0.08), fill=pants, outline=OL, width=6)
    d.rounded_rectangle([x + s * 0.04, y - s * 0.95, x + s * 0.22, y], radius=int(s * 0.08), fill=pants, outline=OL, width=6)
    a = arms_up * math.sin(t * 8)
    for side in (-1, 1):
        ang = -0.4 - arms_up * 1.0 + side * a * 0.4
        sx, sy = x + side * s * 0.3, y - s * 1.65
        ex, ey = sx + side * s * 0.55 * math.cos(ang), sy - s * 0.55 * math.sin(ang) * (-1 if arms_up == 0 else 1)
        if arms_up == 0:
            ex, ey = sx + side * s * 0.12, sy + s * 0.6
        d.line([(sx, sy), (ex, ey)], fill=OL, width=int(s * 0.16) + 8)
        d.line([(sx, sy), (ex, ey)], fill=shirt, width=int(s * 0.16))
    d.rounded_rectangle([x - s * 0.34, y - s * 1.8, x + s * 0.34, y - s * 0.85], radius=int(s * 0.2), fill=shirt, outline=OL, width=6)
    d.ellipse([x - s * 0.27, y - s * 2.35, x + s * 0.27, y - s * 1.8], fill=SKIN if hat != "red" else SKIN, outline=OL, width=6)
    for ex in (x - s * 0.1, x + s * 0.1):
        d.ellipse([ex - s * 0.035, y - s * 2.12, ex + s * 0.035, y - s * 2.05], fill=OL)
    if hat == "cowboy":
        d.ellipse([x - s * 0.45, y - s * 2.36, x + s * 0.45, y - s * 2.22], fill=(150, 100, 55), outline=OL, width=5)
        d.rounded_rectangle([x - s * 0.24, y - s * 2.62, x + s * 0.24, y - s * 2.28], radius=int(s * 0.08), fill=(150, 100, 55), outline=OL, width=5)
    elif hat == "red":
        d.chord([x - s * 0.28, y - s * 2.5, x + s * 0.28, y - s * 2.0], 180, 360, fill=RED, outline=OL, width=5)
    if sweat:
        d.polygon([(x + s * 0.36, y - s * 2.25), (x + s * 0.3, y - s * 2.08), (x + s * 0.42, y - s * 2.08)], fill=(120, 200, 255))
        d.ellipse([x + s * 0.29, y - s * 2.14, x + s * 0.43, y - s * 2.0], fill=(120, 200, 255), outline=OL, width=3)


def ground(d, y):
    d.rounded_rectangle([40, y, W - 40, y + 90], radius=45, fill=SAND, outline=OL, width=7)


def art_bull(cy=1200, s=330, mode="hero"):
    def f(fr, d, lt, t):
        p = ease_out_back((lt - 0.1) / 0.45)
        if mode == "hero":
            p = 1.0  # frame 0 must already show the bull
        if p <= 0: return
        y = cy + (1 - p) * 250
        if mode == "hero":
            ground(d, y + s * 0.8)
            cape(d, W / 2 + 330, y + s * 0.8, s * 0.7, flat=True)
            bull(d, W / 2 - 50, y + 40, s * 0.9 * p, t, look=-1)
        elif mode == "nope":
            ground(d, y + s * 0.8)
            bull(d, W / 2 + 120, y + 40, s * 0.85 * p, t)
            cape(d, W / 2 - 320, y - s * 0.8, s * 0.6, wave=0.2, t=t)
            if lt > 0.5:
                cross(d, W / 2 - 320, y - s * 0.5, s * 0.2)
            if lt > 1.1:
                label(d, W / 2 + 40, y - s * 0.95, "?", 160, YELLOW)
        elif mode == "eyes":
            for side, col, txt in ((-1, RED, "YOU"), (1, OLIVE, "BULL")):
                x = W / 2 + side * 240
                d.rounded_rectangle([x - 215, y - 330, x + 215, y + 260], radius=40, fill=(255, 255, 255, 40), outline=OL, width=7)
                c = col if side == -1 or lt > 0.7 else RED
                cape(d, x, y - 220, s * 0.95 * p, col=c, wave=0.15, t=t)
                label(d, x, y + 330, txt, 90, YELLOW if side == 1 else WHITE)
            if lt > 2.3:  # the bull pops into its own panel: 'meh'
                q = ease_out_back((lt - 2.3) / 0.4)
                bull(d, W / 2 + 270, y + 120, max(1, s * 0.3 * q), t, look=-1)
                label(d, W / 2 + 240, y - 40, "meh.", max(1, 64 * q), WHITE)
        elif mode == "flags":
            ground(d, y + s * 0.8)
            for k, col in enumerate((RED, BLUEF, WHITEF)):
                x = 210 + k * 330
                d.line([(x, y + s * 0.8), (x, y - s * 0.75)], fill=OL, width=16)
                d.line([(x, y + s * 0.8), (x, y - s * 0.75)], fill=(150, 105, 60), width=8)
                fw = math.sin(t * 6 + k) * 18
                d.polygon([(x, y - s * 0.75), (x + 180, y - s * 0.62 + fw), (x, y - s * 0.4)], fill=col, outline=OL)
                d.line([(x, y - s * 0.75), (x + 180, y - s * 0.62 + fw), (x, y - s * 0.4)], fill=OL, width=6)
            bx = W / 2 + 60 + 160 * math.sin(lt * 1.6)
            bull(d, bx, y + s * 0.35, s * 0.55 * p, t, run=1.0)
            if lt > 1.2:
                q = ease_out_back((lt - 1.2) / 0.35)
                label(d, W / 2, y - s * 1.15, "ALL THE SAME", max(1, 84 * q), YELLOW)
        elif mode == "still":
            ground(d, y + s * 0.8)
            person(d, W / 2 - 160, y + s * 0.8, s * 0.55 * p, RED, RED, hat="red", t=t, sweat=lt > 0.8)
            bull(d, W / 2 + 290, y + s * 0.4, s * 0.48 * p, t, look=-1)
            if lt > 0.4:
                label(d, W / 2 - 160, y - s * 0.75, "FROZEN", 70, WHITE)
            if lt > 1.4:
                q = ease_out_back((lt - 1.4) / 0.35)
                label(d, W / 2 + 230, y - s * 0.55, "BRAVE.", max(1, 80 * q), YELLOW)
        elif mode == "chase":
            ground(d, y + s * 0.8)
            person(d, W - 210, y + s * 0.8, s * 0.42, RED, RED, hat="red", t=t)
            k = min(1.0, lt / 2.4)
            for j, (sh, pa) in enumerate(((BLUEF, (90, 70, 50)), ((180, 120, 70), (60, 70, 110)))):
                px = 140 + j * 150 - k * 30
                person(d, px, y + s * 0.8 - j * 10, s * 0.36, sh, pa, hat="cowboy", arms_up=1.0, t=t + j)
            bxx = 600 - k * 90
            bs = s * 0.45
            for m in range(3):  # motion lines trailing the bull's tail (bull runs left toward the cowboys)
                ly = y + s * 0.4 + bs * (-0.35 + m * 0.3)
                jx = 18 * math.sin(t * 12 + m * 2)
                d.line([(bxx + bs * 1.15 + jx, ly), (bxx + bs * 1.55 + jx, ly)], fill=(255, 255, 255, 170), width=8)
            bull(d, bxx, y + s * 0.4, bs * p, t, run=1.0, look=-1)
            if lt > 0.5:
                label(d, W - 210, y - s * 0.55, "IGNORED", 64, WHITE)
        elif mode == "wave":
            ground(d, y + s * 0.8)
            cape(d, W / 2 - 260, y - s * 0.35, s * 0.75, col=GREY, wave=1.0, t=t)
            bull(d, W / 2 + 220, y + s * 0.35, s * 0.6 * p, t, ears_up=lt > 0.6, look=-1)
            for m in range(3):
                a = t * 7 + m
                d.arc([W / 2 - 520 - m * 25, y - s * 0.55 - m * 25, W / 2 - 0 + m * 25, y + s * 0.6 + m * 25], 300, 340, fill=(255, 255, 255, 170), width=8)
            if lt > 0.9:
                label(d, W / 2 + 220, y - s * 0.65, "!!", 110, YELLOW)
        elif mode == "quiz":
            ground(d, y + s * 0.8)
            cape(d, W / 2 - 230, y - s * 0.3, s * 0.65 * p, col=RED, wave=0.0, t=t)
            cape(d, W / 2 + 230, y - s * 0.3, s * 0.65 * p, col=GREY, wave=1.0, t=t)
            label(d, W / 2, y + s * 0.05, "or", 80)
            bull(d, W / 2, y + s * 0.6, s * 0.38 * p, t, look=0)
    return f


if __name__ == "__main__":
    ims = []
    for nm in ("hero", "nope", "eyes", "flags", "still", "chase", "wave", "quiz"):
        fr = Image.new("RGBA", (W, H), (18, 58, 66, 255)); d = ImageDraw.Draw(fr)
        art_bull(mode=nm)(fr, d, 2.4, 0.4)
        ims.append(fr.convert("RGB").resize((270, 480)))
    sh = Image.new("RGB", (270 * len(ims), 480))
    for i, im in enumerate(ims): sh.paste(im, (i * 270, 0))
    sh.save("/tmp/claude-0/bull_art.jpg")
