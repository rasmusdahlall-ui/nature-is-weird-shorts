import math, random, subprocess, wave, os, sys, re
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H, FPS = 1080, 1920, 30
ANTON = "/usr/share/fonts/truetype/google-fonts/ofl/anton/Anton-Regular.ttf"
POP = "/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf"
YELLOW = (255, 214, 10)
TILT = True  # small random tilt per word = less template-like
BOIL = True  # stop-motion 'line boil' on illustrations
WHITE = (255, 255, 255)

_font_cache = {}
def font(path, size):
    k = (path, size)
    if k not in _font_cache:
        _font_cache[k] = ImageFont.truetype(path, size)
    return _font_cache[k]

def ease_out_back(x):
    x = max(0.0, min(1.0, x)); c1 = 1.70158; c3 = c1 + 1
    return 1 + c3 * (x - 1) ** 3 + c1 * (x - 1) ** 2

def ease_out(x):
    x = max(0.0, min(1.0, x)); return 1 - (1 - x) ** 3

# ---------- background ----------
def make_bg(c1, c2, seed=1):
    bh = H + 600
    g = np.linspace(0, 1, bh)[:, None]
    arr = (np.array(c1)[None, None, :] * (1 - g[..., None]) + np.array(c2)[None, None, :] * g[..., None])
    arr = np.repeat(arr, W, axis=1).astype(np.uint8)
    img = Image.fromarray(arr, "RGB")
    over = Image.new("RGBA", (W, bh), (0, 0, 0, 0))
    d = ImageDraw.Draw(over)
    rnd = random.Random(seed)
    for _ in range(9):
        r = rnd.randint(160, 380); x = rnd.randint(-100, W + 100); y = rnd.randint(0, bh)
        col = tuple(min(255, int(v * 1.6) + 30) for v in c2) + (55,)
        d.ellipse([x - r, y - r, x + r, y + r], fill=col)
    over = over.filter(ImageFilter.GaussianBlur(90))
    img.paste(over, (0, 0), over)
    return img

# ---------- text ----------
class Word:
    def __init__(self, text, size, hl, fontpath):
        self.text = text; self.hl = hl
        f = font(fontpath, size)
        bbox = f.getbbox(text, stroke_width=max(4, size // 12))
        w, h = bbox[2] - bbox[0] + 20, bbox[3] - bbox[1] + 20
        im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
        d = ImageDraw.Draw(im)
        sw = max(4, size // 12)
        d.text((10 - bbox[0], 10 - bbox[1]), text, font=f, fill=YELLOW if hl else WHITE,
               stroke_width=sw, stroke_fill=(0, 0, 0))
        # drop shadow
        sh = Image.new("RGBA", (w + 16, h + 16), (0, 0, 0, 0))
        a = im.split()[3].point(lambda v: int(v * 0.55))
        sh.paste((0, 0, 0, 255), (10, 12), a)
        sh = sh.filter(ImageFilter.GaussianBlur(5))
        sh.alpha_composite(im, (0, 0))
        ang = random.Random(hash(text) & 0xffff).uniform(-2.2, 2.2) if TILT else 0
        if ang: sh = sh.rotate(ang, resample=Image.BICUBIC, expand=True)
        self.img = sh; self.w, self.h = sh.size

def layout_block(spec, cy, maxw=1000):
    """spec: list of (line_text, size, font). Words in *asterisks* are highlighted.
    Returns list of (Word, x, y) with reveal order."""
    placed = []; rows = []
    for text, size, fp in spec:
        toks = text.split(" ")
        words = []
        for t in toks:
            m = re.match(r"^\*(.+?)\*([.,!?:;…'\")]*)$", t)
            hl = bool(m)
            words.append(Word(m.group(1) + m.group(2) if hl else t, size, hl, fp))
        gap = int(size * 0.2) - 30
        line = []; lw = 0
        for wd in words:
            wd.gap = gap
            if line and lw + gap + wd.w > maxw:
                rows.append((line, lw)); line = []; lw = 0
            lw += (gap if line else 0) + wd.w; line.append(wd)
        if line: rows.append((line, lw))
    total_h = sum(max(w.h for w in r[0]) - 18 for r in rows)
    y = cy - total_h // 2
    for line, lw in rows:
        x = (W - lw) // 2; rh = max(w.h for w in line)
        for wd in line:
            placed.append((wd, x, y + (rh - wd.h)))
            x += wd.w + wd.gap
        y += rh - 18
    return placed

def draw_block(frame, placed, lt, step=0.11, out_t=None):
    for i, (wd, x, y) in enumerate(placed):
        p = (lt - i * step) / 0.22
        if p <= 0: continue
        s = 0.55 + 0.45 * ease_out_back(p)
        a = min(1.0, p * 2.5)
        if out_t is not None and out_t < 0.18:
            a *= max(0, out_t / 0.18)
        im = wd.img
        if abs(s - 1) > 0.01:
            im = im.resize((max(1, int(wd.w * s)), max(1, int(wd.h * s))), Image.BILINEAR)
        if a < 1:
            al = im.split()[3].point(lambda v: int(v * a)); im = im.copy(); im.putalpha(al)
        frame.alpha_composite(im, (int(x + (wd.w - im.width) / 2), int(y + (wd.h - im.height) / 2)))

# ---------- shapes ----------
def heart(d, cx, cy, s, fill):
    pts = []
    for i in range(80):
        t = 2 * math.pi * i / 80
        x = 16 * math.sin(t) ** 3
        y = -(13 * math.cos(t) - 5 * math.cos(2 * t) - 2 * math.cos(3 * t) - math.cos(4 * t))
        pts.append((cx + x * s, cy + y * s))
    d.polygon(pts, fill=fill, outline=(0, 0, 0), width=max(3, int(s * 0.6)))

def drop(d, cx, cy, s, fill):
    pts = []
    for i in range(60):
        t = 2 * math.pi * i / 60
        x = math.sin(t) * (1 - math.cos(t)) * 0.55
        y = -math.cos(t)
        pts.append((cx + x * s, cy + y * s * 1.1))
    d.polygon(pts, fill=fill, outline=(0, 0, 0), width=6)

def cube(d, x, y, s, col=(120, 78, 45)):
    dark = tuple(int(c * 0.65) for c in col); light = tuple(min(255, int(c * 1.3)) for c in col)
    o = s * 0.38
    d.polygon([(x, y), (x + s, y), (x + s + o, y - o), (x + o, y - o)], fill=light, outline=(0, 0, 0), width=4)
    d.polygon([(x + s, y), (x + s + o, y - o), (x + s + o, y + s - o), (x + s, y + s)], fill=dark, outline=(0, 0, 0), width=4)
    d.rectangle([x, y, x + s, y + s], fill=col, outline=(0, 0, 0), width=4)

def octopus(d, cx, cy, s, t, col=(232, 92, 140)):
    for k in range(8):
        base = cx - s * 0.75 + k * s * 1.5 / 7
        pts = []
        for j in range(26):
            u = j / 25
            x = base + math.sin(u * 5 + t * 4 + k) * s * 0.16 * u + (base - cx) * u * 0.5
            y = cy + s * 0.35 + u * s * 1.05
            pts.append((x, y))
        d.line(pts, fill=(0, 0, 0), width=int(s * 0.2), joint="curve")
        d.line(pts, fill=col, width=int(s * 0.14), joint="curve")
    d.ellipse([cx - s * 0.62, cy - s * 0.85, cx + s * 0.62, cy + s * 0.55], fill=col, outline=(0, 0, 0), width=8)
    for ex in (-0.25, 0.25):
        d.ellipse([cx + ex * s - 26, cy - 10, cx + ex * s + 26, cy + 42], fill=WHITE, outline=(0, 0, 0), width=5)
        d.ellipse([cx + ex * s - 11, cy + 8, cx + ex * s + 11, cy + 34], fill=(0, 0, 0))

def banana(d, cx, cy, s, rot=0):
    pts_o, pts_i = [], []
    for i in range(41):
        a = math.radians(200 + i * 140 / 40)
        pts_o.append((cx + math.cos(a) * s, cy + math.sin(a) * s * 0.75 + s * 0.6))
    for i in range(41):
        a = math.radians(340 - i * 140 / 40)
        th = math.sin(math.radians(i * 180 / 40))
        pts_i.append((cx + math.cos(a) * s * 0.88, cy + math.sin(a) * s * 0.75 * (0.95 - 0.55 * th) + s * 0.6 + s * 0.03))
    d.polygon(pts_o + pts_i, fill=(255, 221, 60), outline=(0, 0, 0), width=8)
    x0, y0 = pts_o[-1]; d.rectangle([x0 - 8, y0 - 22, x0 + 14, y0 + 6], fill=(90, 70, 30), outline=(0, 0, 0), width=4)

def strawberry(d, cx, cy, s):
    pts = []
    for i in range(60):
        t = 2 * math.pi * i / 60
        x = math.sin(t) * (0.75 + 0.25 * math.cos(t))
        y = -math.cos(t) * 1.05
        pts.append((cx + x * s * 0.8, cy + y * s * 0.9))
    d.polygon(pts, fill=(230, 40, 60), outline=(0, 0, 0), width=8)
    rnd = random.Random(3)
    for _ in range(22):
        x = cx + rnd.uniform(-0.5, 0.5) * s; y = cy + rnd.uniform(-0.5, 0.7) * s
        if abs(x - cx) < s * (0.62 - 0.25 * (y - cy) / s):
            d.ellipse([x - 7, y - 10, x + 7, y + 10], fill=(255, 230, 120), outline=(0, 0, 0), width=2)
    for k in range(5):
        a = math.radians(-160 + k * 35)
        d.polygon([(cx, cy - s * 0.85), (cx + math.cos(a) * s * 0.55, cy - s * 0.85 + math.sin(a) * s * 0.3 - 10),
                   (cx + math.cos(a + 0.35) * s * 0.3, cy - s * 0.8)], fill=(60, 170, 70), outline=(0, 0, 0), width=4)

def check(d, cx, cy, s):
    d.ellipse([cx - s, cy - s, cx + s, cy + s], fill=(40, 200, 90), outline=(0, 0, 0), width=6)
    d.line([(cx - s * 0.45, cy), (cx - s * 0.1, cy + s * 0.38), (cx + s * 0.5, cy - s * 0.35)], fill=WHITE, width=int(s * 0.22), joint="curve")

def cross(d, cx, cy, s):
    d.ellipse([cx - s, cy - s, cx + s, cy + s], fill=(230, 50, 50), outline=(0, 0, 0), width=6)
    for a, b in (((-1, -1), (1, 1)), ((-1, 1), (1, -1))):
        d.line([(cx + a[0] * s * 0.4, cy + a[1] * s * 0.4), (cx + b[0] * s * 0.4, cy + b[1] * s * 0.4)], fill=WHITE, width=int(s * 0.22))

# ---------- audio ----------
SR = 44100
def make_audio(dur, beats, bpm, path, seed=0, key=0, voice=None):
    n = int(dur * SR); out = np.zeros(n)
    rng = np.random.default_rng(seed)
    spb = 60 / bpm
    def add(sig, t, g=1.0):
        i = int(t * SR)
        if i >= n: return
        m = min(len(sig), n - i); out[i:i + m] += sig[:m] * g
    tk = np.arange(int(0.35 * SR)) / SR
    kick = np.sin(2 * np.pi * (45 * tk + 90 * (1 - np.exp(-tk * 30)) / 30)) * np.exp(-tk * 9)
    th = np.arange(int(0.05 * SR)) / SR
    hat = np.diff(rng.standard_normal(len(th) + 1)) * np.exp(-th * 90) * 0.25
    ts = np.arange(int(0.18 * SR)) / SR
    snare = (rng.standard_normal(len(ts)) * 0.5 + np.sin(2 * np.pi * 190 * ts)) * np.exp(-ts * 22) * 0.6
    roots = [55, 55, 49, 41.2]  # A, A, G, E-ish bass
    roots = [r * 2 ** (key / 12) for r in roots]
    b = 0; t = 0.0
    while t < dur:
        if b % 4 in (0, 2) or (b % 8 == 7): add(kick, t, 0.9)
        if b % 4 in (1, 3): add(snare, t, 0.55)
        add(hat, t + spb / 2, 0.6); add(hat, t, 0.35)
        bar = (b // 4) % 4; f = roots[bar]
        tb = np.arange(int(spb * SR)) / SR
        bass = np.tanh(2.2 * np.sin(2 * np.pi * f * tb)) * np.exp(-tb * 3) * 0.28
        add(bass, t)
        # pluck melody
        if b % 2 == 0:
            notes = [0, 3, 7, 10, 12, 7]
            fm = f * 4 * 2 ** (notes[(b // 2) % len(notes)] / 12)
            tp = np.arange(int(0.25 * SR)) / SR
            add(np.sin(2 * np.pi * fm * tp) * np.exp(-tp * 14) * 0.12, t + spb * 0.5)
        b += 1; t += spb
    # whoosh + pop on beats
    for bt in beats:
        tw = np.arange(int(0.3 * SR)) / SR
        env = np.sin(np.pi * tw / 0.3) ** 2
        nz = rng.standard_normal(len(tw)); nz = np.convolve(nz, np.ones(12) / 12, "same")
        add(nz * env * 0.5, max(0, bt - 0.22))
        tp = np.arange(int(0.08 * SR)) / SR
        add(np.sin(2 * np.pi * (900 - 4000 * tp) * tp) * np.exp(-tp * 50) * 0.45, bt)
    # fade in/out lightly, normalize
    out[: int(0.05 * SR)] *= np.linspace(0, 1, int(0.05 * SR))
    out = out / (np.max(np.abs(out)) + 1e-9) * 0.85
    if voice is not None:
        v = np.zeros(n); m = min(n, len(voice)); v[:m] = voice[:m]
        v = v / (np.max(np.abs(v)) + 1e-9)
        env = np.convolve(np.abs(v), np.ones(4410) / 4410, "same")
        duck = 1 - 0.55 * np.clip(env * 6, 0, 1)
        out = out * 0.32 * duck + v * 0.9
        out = out / (np.max(np.abs(out)) + 1e-9) * 0.92
    pcm = (out * 32767).astype(np.int16)
    st = np.stack([pcm, pcm], 1)
    with wave.open(path, "wb") as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(st.tobytes())

# ---------- voice ----------
TTS_DIR = os.environ.get("TTS_DIR", "/home/claude/tts")
_kok = None
def tts(text, voice="am_michael", speed=0.82):
    global _kok
    if _kok is None:
        from kokoro_onnx import Kokoro
        _kok = Kokoro(f"{TTS_DIR}/kokoro-v1.0.onnx", f"{TTS_DIR}/voices-v1.0.bin")
    samples, sr = _kok.create(text, voice=voice, speed=speed, lang="en-us")
    if sr != SR:
        idx = np.linspace(0, len(samples) - 1, int(len(samples) * SR / sr))
        samples = np.interp(idx, np.arange(len(samples)), samples)
    # trim silence
    nz = np.where(np.abs(samples) > 0.01)[0]
    if len(nz): samples = samples[max(0, nz[0] - 800): nz[-1] + 1600]
    return samples.astype(np.float64)

def prepare_voice(short, gap=0.18, lead=0.15):
    """Retimes beats from their 'say' lines; returns the voice track."""
    clips = [tts(b["say"], short.get("voice", "am_michael"), short.get("speed", 0.82)) for b in short["beats"]]
    t = 0.0; track = []
    for b, c in zip(short["beats"], clips):
        extra = b.get("pause", 0.25 if len(b["say"].split()) <= 5 else 0.0)
        d = lead + len(c) / SR + gap + extra
        b["t0"], b["t1"] = t, t + d; b["speech"] = len(c) / SR
        track.append((t + lead, c)); t += d
    short["beats"][-1]["t1"] += 0.6
    n = int(short["beats"][-1]["t1"] * SR); v = np.zeros(n)
    for st, c in track:
        i = int(st * SR); m = min(len(c), n - i); v[i:i + m] += c[:m]
    return v

# ---------- ambient background particles (per-video variety) ----------
def draw_particles(d, kind, t, seed=1):
    """kind: None | 'bubbles' (rising rings) | 'sparks' (twinkling 4-point stars) | 'motes' (drifting specks)."""
    if not kind: return
    rnd = random.Random(seed * 77)
    for k in range(22):
        x0 = rnd.uniform(40, W - 40); sp = rnd.uniform(40, 110); ph = rnd.uniform(0, H); r = rnd.uniform(6, 22)
        if kind == "bubbles":
            y = H - ((ph + t * sp) % (H + 100))
            x = x0 + 14 * math.sin(t * 1.3 + k)
            d.ellipse([x - r, y - r, x + r, y + r], outline=(255, 255, 255, 70), width=3)
        elif kind == "sparks":
            y = (ph + t * sp * 0.3) % H
            a = 0.5 + 0.5 * math.sin(t * 3 + k * 1.7)
            col = (255, 240, 180, int(40 + 120 * a)); rr = r * (0.6 + 0.6 * a)
            d.polygon([(x0, y - rr), (x0 + rr * 0.25, y), (x0, y + rr), (x0 - rr * 0.25, y)], fill=col)
            d.polygon([(x0 - rr, y), (x0, y + rr * 0.25), (x0 + rr, y), (x0, y - rr * 0.25)], fill=col)
        elif kind == "drips":  # slow falling goo drops (hagfish)
            y = (ph + t * sp * 0.6) % (H + 80) - 40
            d.ellipse([x0 - r * 0.45, y - r * 0.45, x0 + r * 0.45, y + r * 0.45], fill=(200, 255, 190, 55))
            d.line([(x0, y - r * 1.4), (x0, y - r * 0.3)], fill=(200, 255, 190, 40), width=max(2, int(r * 0.3)))
        elif kind == "stars":  # fixed twinkling dots (space)
            y = ph % H
            a = 0.5 + 0.5 * math.sin(t * 2.2 + k * 2.9)
            rr = 2 + r * 0.18 * (0.5 + a)
            d.ellipse([x0 - rr, y - rr, x0 + rr, y + rr], fill=(255, 255, 255, int(60 + 150 * a)))
        elif kind == "leaves":  # slow tumbling little leaves (koala)
            y = (ph + t * sp * 0.5) % (H + 80) - 40
            x = x0 + 40 * math.sin(t * 0.9 + k)
            a = t * 1.2 + k; ca, sa = math.cos(a), math.sin(a); L = r * 1.3
            d.polygon([(x - L * ca, y - L * sa), (x - L * 0.3 * sa, y + L * 0.3 * ca), (x + L * ca, y + L * sa), (x + L * 0.3 * sa, y - L * 0.3 * ca)], fill=(170, 220, 190, 55))
        elif kind == "snow":  # soft falling snowflakes (reindeer)
            y = (ph + t * sp * 0.7) % (H + 80) - 40
            x = x0 + 25 * math.sin(t * 0.8 + k)
            rr = r * 0.45
            d.ellipse([x - rr, y - rr, x + rr, y + rr], fill=(255, 255, 255, 120))
        elif kind == "dust":  # warm sand specks drifting sideways (bull arena)
            x = (x0 + t * sp * 0.5) % (W + 60) - 30
            y = (ph * 0.6 + 700 + 20 * math.sin(t * 0.9 + k)) % H
            d.ellipse([x - r * 0.35, y - r * 0.35, x + r * 0.35, y + r * 0.35], fill=(240, 200, 140, 70))
        elif kind == "motes":
            y = (ph + t * sp * 0.4) % H
            x = x0 + 30 * math.sin(t * 0.7 + k)
            d.ellipse([x - r * 0.3, y - r * 0.3, x + r * 0.3, y + r * 0.3], fill=(230, 230, 180, 60))

# ---------- render ----------
def render(short, outpath, only_frames=None):
    voice = prepare_voice(short) if any("say" in b for b in short["beats"]) else None
    bg = make_bg(short["c1"], short["c2"], seed=short.get("seed", 1))
    dur = short["beats"][-1]["t1"]
    blocks = []
    for bt in short["beats"]:
        blocks.append(layout_block(bt["text"], bt.get("cy", 560)))
    tag = Word(short["tag"], 46, False, POP)
    nframes = int(dur * FPS)
    frames = range(nframes) if only_frames is None else only_frames
    proc = None
    if only_frames is None:
        tmp = outpath + ".tmp.mp4"
        proc = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24",
                                 "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "veryfast",
                                 "-crf", "23", "-pix_fmt", "yuv420p", tmp], stdin=subprocess.PIPE)
    snaps = []
    for fi in frames:
        t = fi / FPS
        oy = int(300 + 280 * math.sin(t * 0.35))
        frame = bg.crop((0, oy, W, oy + H)).convert("RGBA")
        d = ImageDraw.Draw(frame)
        if short.get("particles"):
            pl_ = Image.new("RGBA", (W, H), (0, 0, 0, 0))
            draw_particles(ImageDraw.Draw(pl_), short["particles"], t, short.get("seed", 1))
            frame.alpha_composite(pl_)
        for bt, pl in zip(short["beats"], blocks):
            if bt["t0"] <= t < bt["t1"]:
                # 'lead_in' (s): beat starts already fully drawn, so frame 0 shows subject + hook (no build-up)
                lt = t - bt["t0"] + bt.get("lead_in", 0)
                if "art" in bt:
                    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
                    bt["art"](layer, ImageDraw.Draw(layer), lt, t)
                    if BOIL:
                        r = random.Random(fi // 4)
                        layer = layer.rotate(r.uniform(-0.7, 0.7), resample=Image.BICUBIC, center=(W / 2, 1200),
                                             translate=(r.uniform(-4, 4), r.uniform(-4, 4)))
                    frame.alpha_composite(layer)
                nw = max(1, len(pl))
                step = min(0.16, max(0.05, bt.get("speech", 1.2) * 0.75 / nw))
                draw_block(frame, pl, lt, step=step, out_t=bt["t1"] - t)
        # tag + progress bar
        frame.alpha_composite(tag.img, ((W - tag.w) // 2, 150))
        d.rounded_rectangle([60, 1700, W - 60, 1714], radius=7, fill=(255, 255, 255, 70))
        d.rounded_rectangle([60, 1700, 60 + int((W - 120) * t / dur), 1714], radius=7, fill=YELLOW)
        rgb = frame.convert("RGB")
        # punch-in zoom on each new beat (like a human editor's cut)
        for bt in short["beats"]:
            lt = t - bt["t0"]
            if 0 <= lt < 0.3 and bt["t0"] > 0:
                z = 1 + 0.035 * (1 - ease_out(lt / 0.3))
                zw, zh = int(W * z), int(H * z)
                rgb = rgb.resize((zw, zh), Image.BILINEAR).crop(((zw - W) // 2, (zh - H) // 2, (zw - W) // 2 + W, (zh - H) // 2 + H))
                break
        if proc: proc.stdin.write(rgb.tobytes())
        else: snaps.append(rgb)
    if proc:
        proc.stdin.close(); proc.wait()
        if proc.returncode != 0: raise SystemExit("video encode failed")
        wav = outpath + ".wav"
        make_audio(dur, [b["t0"] for b in short["beats"]], short.get("bpm", 112), wav, seed=short.get("seed", 1), key=short.get("key", 0), voice=voice)
        tmp2 = outpath + ".tmp2.mp4"
        r = subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", tmp, "-i", wav, "-map", "0:v", "-map", "1:a",
                            "-c:v", "copy", "-c:a", "aac", "-b:a", "128k", "-shortest", tmp2])
        if r.returncode == 0:
            os.replace(tmp2, outpath); os.remove(tmp); os.remove(wav)
    return snaps
