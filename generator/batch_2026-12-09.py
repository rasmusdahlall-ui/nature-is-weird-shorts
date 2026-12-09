import sys, math
sys.path.insert(0, "/home/claude/shorts")
from engine import *

A, P = ANTON, POP

# ---------- art ----------
def art_hearts(n, cy=1150, s=9):
    def f(fr, d, lt, t):
        for i in range(n):
            p = ease_out_back((lt - 0.3 - i * 0.25) / 0.35)
            if p <= 0: continue
            beat = 1 + 0.08 * max(0, math.sin((t * 2.2 + i * 0.3) * math.pi * 2)) ** 8
            x = W / 2 + (i - (n - 1) / 2) * 290
            heart(d, x, cy, s * p * beat, (235, 40, 70))
    return f

def art_octo(cy=1180):
    def f(fr, d, lt, t):
        p = ease_out_back(lt / 0.5)
        if p > 0: octopus(d, W / 2, cy + (1 - p) * 300, 260, t)
    return f

def art_gills(fr, d, lt, t):
    for i, x in enumerate((W / 2 - 230, W / 2 + 230)):
        p = ease_out_back((lt - 0.4 - i * 0.2) / 0.35)
        if p <= 0: continue
        beat = 1 + 0.1 * max(0, math.sin(t * 2.2 * math.pi * 2)) ** 8
        heart(d, x, 1180, 7 * p * beat, (235, 40, 70))
        # gill arrows
        d.line([(x - 60 * p, 1330), (x + 60 * p, 1330)], fill=(120, 200, 255), width=14)

def art_body(fr, d, lt, t):
    p = ease_out_back((lt - 0.3) / 0.4)
    if p <= 0: return
    beat = 1 + 0.1 * max(0, math.sin(t * 2.2 * math.pi * 2)) ** 8
    heart(d, W / 2, 1180, 11 * p * beat, (235, 40, 70))
    for k in range(8):
        a = k * math.pi / 4 + t
        r1, r2 = 230 * p, 330 * p
        d.line([(W / 2 + math.cos(a) * r1, 1180 + math.sin(a) * r1),
                (W / 2 + math.cos(a) * r2, 1180 + math.sin(a) * r2)], fill=(255, 214, 10), width=12)

def art_drop(fr, d, lt, t):
    p = ease_out_back((lt - 0.3) / 0.4)
    if p > 0:
        drop(d, W / 2, 1200 + 12 * math.sin(t * 3), 200 * p, (40, 110, 255))

def art_cubes(n, ground=1420, s=120):
    def f(fr, d, lt, t):
        for i in range(n):
            col, row = i % 4, i // 4
            x = W / 2 - 2 * (s + 14) + col * (s + 14) + row * 30
            ty = ground - s - row * (s + 4)
            st = 0.2 + i * 0.12
            if lt < st: continue
            q = min(1, (lt - st) / 0.35)
            y = -200 + (ty + 200) * (q * q) if q < 1 else ty
            cube(d, x, y, s)
    return f

def art_bigcube(fr, d, lt, t):
    p = ease_out_back((lt - 0.25) / 0.4)
    if p > 0:
        s = 300 * p
        cube(d, W / 2 - s / 2 - 40, 1300 - s / 2 + 10 * math.sin(t * 3), s)

def art_hundred(fr, d, lt, t):
    s = 46
    cnt = min(100, int(max(0, lt - 0.2) * 55))
    for i in range(cnt):
        c, r = i % 10, i // 10
        cube(d, W / 2 - 5 * (s + 18) + c * (s + 18), 1650 - 60 - (r + 1) * (s + 12) - 300 + 300, s)
    return

def art_rock(fr, d, lt, t):
    p = ease_out((lt - 0.2) / 0.4)
    if p <= 0: return
    d.ellipse([W / 2 - 300, 1240 + (1 - p) * 200, W / 2 + 300, 1560 + (1 - p) * 200], fill=(120, 125, 135), outline=(0, 0, 0), width=8)
    if lt > 0.8: cube(d, W / 2 - 60, 1150, 120)
    if lt > 1.1:
        for k in range(3):
            r = 60 + ((t * 120 + k * 70) % 210)
            d.arc([W / 2 - r, 1210 - r, W / 2 + r, 1210 + r], 220, 320, fill=(255, 214, 10), width=10)

def art_banana(cy=1200):
    def f(fr, d, lt, t):
        p = ease_out_back((lt - 0.3) / 0.4)
        if p > 0:
            banana(d, W / 2, cy - 160 + 10 * math.sin(t * 3), 300 * p)
            if lt > 0.9: check(d, W / 2 + 280, cy - 230, 80)
    return f

def art_straw(fr, d, lt, t):
    p = ease_out_back((lt - 0.3) / 0.4)
    if p > 0:
        strawberry(d, W / 2, 1220 + 10 * math.sin(t * 3), 240 * p)
        if lt > 0.9: cross(d, W / 2 + 260, 1000, 80)

def art_versus(fr, d, lt, t):
    p = ease_out_back((lt - 0.3) / 0.4)
    if p <= 0: return
    banana(d, W / 2 - 230, 1120, 170 * p)
    strawberry(d, W / 2 + 240, 1240, 150 * p)
    if lt > 0.8:
        check(d, W / 2 - 230, 1450, 60); cross(d, W / 2 + 240, 1450, 60)

def art_seeds(fr, d, lt, t):
    p = ease_out_back((lt - 0.3) / 0.4)
    if p <= 0: return
    strawberry(d, W / 2 - 180, 1240, 200 * p)
    # zoom bubble on a "seed"
    if lt > 0.9:
        q = ease_out_back((lt - 0.9) / 0.4)
        cx, cy, r = W / 2 + 220, 1160, 170 * q
        d.line([(W / 2 - 150, 1240), (cx - r * 0.7, cy + r * 0.7)], fill=WHITE, width=8)
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(255, 240, 200), outline=(0, 0, 0), width=8)
        d.ellipse([cx - r * 0.35, cy - r * 0.55, cx + r * 0.35, cy + r * 0.55], fill=(240, 200, 80), outline=(0, 0, 0), width=6)

def art_trio(fr, d, lt, t):
    cols = [(225, 50, 40), (130, 60, 160), (140, 180, 60)]
    for i, c in enumerate(cols):
        p = ease_out_back((lt - 0.4 - i * 0.3) / 0.35)
        if p <= 0: continue
        x = W / 2 + (i - 1) * 300
        r = 110 * p
        d.ellipse([x - r, 1250 - r, x + r, 1250 + r], fill=c, outline=(0, 0, 0), width=8)
        if i == 0: d.polygon([(x - 30, 1250 - r), (x, 1250 - r - 40 * p), (x + 30, 1250 - r)], fill=(60, 170, 70), outline=(0, 0, 0))
        if i == 2:
            d.ellipse([x - r * 0.6, 1250 - r * 0.6, x + r * 0.6, 1250 + r * 0.6], fill=(170, 210, 90))
            d.ellipse([x - 12, 1238, x + 12, 1262], fill=(250, 250, 220))

# ---------- shorts ----------
SHORTS = {
"01_octopus": dict(tag="NATURE IS WEIRD  •  #1", c1=(10, 20, 60), c2=(20, 90, 140), seed=3, bpm=112, key=0, beats=[
    dict(t0=0.0, t1=2.6, text=[("This animal has", 92, A), ("*THREE* *HEARTS*", 150, A)], art=art_hearts(3)),
    dict(t0=2.6, t1=5.4, text=[("It's the", 92, A), ("*OCTOPUS*", 170, A)], art=art_octo()),
    dict(t0=5.4, t1=9.2, text=[("2 hearts pump blood", 96, A), ("through the *GILLS*", 96, A)], art=art_gills),
    dict(t0=9.2, t1=12.8, text=[("The 3rd sends it to", 96, A), ("the *WHOLE* *BODY*", 110, A)], art=art_body),
    dict(t0=12.8, t1=16.6, text=[("And its blood is *BLUE*", 100, A), ("(copper instead of iron)", 56, P)], art=art_drop),
    dict(t0=16.6, t1=19.4, text=[("Follow for more", 90, A), ("*WEIRD* *NATURE*", 140, A)], art=art_octo(1220)),
]),
"02_wombat": dict(tag="NATURE IS WEIRD  •  #2", c1=(40, 18, 10), c2=(150, 90, 40), seed=5, bpm=116, key=2, beats=[
    dict(t0=0.0, t1=2.5, text=[("This animal poops", 96, A), ("*CUBES*", 220, A)], art=art_bigcube),
    dict(t0=2.5, t1=5.2, text=[("Not a joke.", 96, A), ("Actual *CUBES*", 130, A)], art=art_cubes(8)),
    dict(t0=5.2, t1=8.2, text=[("It's the", 92, A), ("*WOMBAT*", 190, A), ("from Australia", 80, A)], art=art_cubes(4, 1500, 110)),
    dict(t0=8.2, t1=12.4, text=[("Its gut has *STIFF* and", 92, A), ("*STRETCHY* sections", 92, A), ("that shape every piece", 72, P)], art=art_bigcube),
    dict(t0=12.4, t1=15.6, text=[("Up to *100* cubes", 110, A), ("in a *SINGLE* *DAY*", 110, A)], art=art_hundred, ),
    dict(t0=15.6, t1=19.6, text=[("They leave them on rocks", 86, A), ("to send *MESSAGES*", 110, A), ("to other wombats", 80, A)], art=art_rock),
]),
"03_banana": dict(tag="NATURE IS WEIRD  •  #3", c1=(60, 10, 40), c2=(200, 80, 60), seed=7, bpm=120, key=-2, beats=[
    dict(t0=0.0, t1=2.5, text=[("Bananas are", 110, A), ("*BERRIES*", 200, A)], art=art_banana()),
    dict(t0=2.5, t1=5.2, text=[("Strawberries?", 110, A), ("*NOT* berries", 150, A)], art=art_straw),
    dict(t0=5.2, t1=9.4, text=[("A true berry grows from", 88, A), ("*ONE* flower with *ONE* ovary", 88, A), ("+ seeds inside the flesh", 66, P)], art=art_versus),
    dict(t0=9.4, t1=13.4, text=[("Those strawberry \"seeds\"?", 86, A), ("Each one is a *TINY* *FRUIT*", 96, A)], art=art_seeds),
    dict(t0=13.4, t1=16.8, text=[("Also berries:", 96, A), ("*TOMATOES* *GRAPES* *KIWIS*", 100, A)], art=art_trio),
    dict(t0=16.8, t1=19.4, text=[("Follow for more", 90, A), ("*WEIRD* *NATURE*", 140, A)], art=art_banana(1250)),
]),
}

if __name__ == "__main__":
    mode = sys.argv[1]
    names = sys.argv[2:] or list(SHORTS)
    os.makedirs("/home/claude/shorts/out", exist_ok=True)
    for nm in names:
        sh = SHORTS[nm]
        if mode == "preview":
            fr = [int((b["t0"] + 1.6) * FPS) for b in sh["beats"]]
            snaps = render(sh, None, only_frames=fr)
            sheet = Image.new("RGB", (W * len(snaps) // 3, H // 3))
            for i, s in enumerate(snaps):
                sheet.paste(s.resize((W // 3, H // 3)), (i * W // 3, 0))
            sheet.save(f"/home/claude/shorts/out/{nm}_preview.jpg", quality=85)
        else:
            render(sh, f"/home/claude/shorts/out/{nm}.mp4")
            print("done", nm)
