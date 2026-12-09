import math
from engine import *

def wombat(d, cx, cy, s, t=0, blink=False):
    fur, dark, nose = (139, 104, 74), (96, 70, 48), (45, 35, 30)
    ol = (0, 0, 0); w = max(4, int(s * 0.03))
    # legs
    for lx in (-0.55, -0.25, 0.25, 0.55):
        d.rounded_rectangle([cx + lx * s - s * 0.11, cy + s * 0.28, cx + lx * s + s * 0.11, cy + s * 0.52], radius=int(s * 0.08), fill=dark, outline=ol, width=w)
    # body
    d.ellipse([cx - s * 0.85, cy - s * 0.45, cx + s * 0.75, cy + s * 0.5], fill=fur, outline=ol, width=w)
    # fur tufts
    for k in range(6):
        x = cx - s * 0.5 + k * s * 0.18
        d.arc([x - s * 0.08, cy - s * 0.3, x + s * 0.08, cy - s * 0.12], 200, 340, fill=dark, width=max(3, w - 2))
    # head
    hx, hy = cx + s * 0.62, cy - s * 0.12
    for ex in (-0.22, 0.22):
        d.ellipse([hx + ex * s * 1.3 - s * 0.07, hy - s * 0.4, hx + ex * s * 1.3 + s * 0.07, hy - s * 0.24], fill=fur, outline=ol, width=w)
        d.ellipse([hx + ex * s * 1.3 - s * 0.035, hy - s * 0.36, hx + ex * s * 1.3 + s * 0.035, hy - s * 0.28], fill=(200, 150, 140))
    d.ellipse([hx - s * 0.5, hy - s * 0.34, hx + s * 0.5, hy + s * 0.34], fill=fur, outline=ol, width=w)
    # snout + big bare nose
    d.ellipse([hx - s * 0.2, hy + s * 0.02, hx + s * 0.2, hy + s * 0.3], fill=(170, 135, 105), outline=ol, width=max(3, w - 1))
    d.rounded_rectangle([hx - s * 0.18, hy + s * 0.03, hx + s * 0.18, hy + s * 0.2], radius=int(s * 0.07), fill=nose)
    d.ellipse([hx - s * 0.08, hy + s * 0.07, hx - s * 0.03, hy + s * 0.11], fill=(110, 100, 95))
    # eyes
    for ex in (-0.17, 0.17):
        if blink: d.line([hx + ex * s - s * 0.05, hy - s * 0.08, hx + ex * s + s * 0.05, hy - s * 0.08], fill=ol, width=w)
        else:
            d.ellipse([hx + ex * s - s * 0.05, hy - s * 0.14, hx + ex * s + s * 0.05, hy - s * 0.02], fill=ol)
            d.ellipse([hx + ex * s - s * 0.015, hy - s * 0.12, hx + ex * s + s * 0.02, hy - s * 0.085], fill=WHITE)
    # mouth
    d.arc([hx - s * 0.08, hy + s * 0.17, hx + s * 0.08, hy + s * 0.28], 20, 160, fill=ol, width=max(3, w - 2))

def art_wombat(cy=1230, s=330, with_cube=False):
    def f(fr, d, lt, t):
        p = ease_out_back((lt - 0.15) / 0.45)
        if p <= 0: return
        bob = 8 * math.sin(t * 5)
        wombat(d, W / 2 - 60, cy + bob + (1 - p) * 250, s * p, t, blink=(int(t * 10) % 37 == 0))
        if with_cube and lt > 0.7:
            cube(d, W / 2 - 330, cy + s * 0.35, 90)
    return f

if __name__ == "__main__":
    fr = Image.new("RGBA", (W, H), (120, 80, 50, 255)); d = ImageDraw.Draw(fr)
    wombat(d, W / 2 - 60, 1230, 330)
    fr.convert("RGB").resize((360, 640)).save("out/wombat_test.jpg")
