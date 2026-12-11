"""Batch for 2026-12-12 (rendered 2026-12-11): #10 koala (one free YouTube slot tomorrow).
Sources:
 #10 PBS NOVA "Koalas have fingerprints almost identical to ours" (Henneberg, mid-1990s: even careful
     microscope analysis can't reliably tell koala ridges from human ones; relatives wombats and kangaroos
     lack them; leading idea: grip/handling of eucalyptus leaves - a hypothesis),
     National Geographic "Koalas 101" (eucalyptus is toxic and gives very little energy; may sleep 18-22 h a day),
     National Geographic "koala mom poop" (joeys eat pap, a soft feces from the mother's cecum, from ~5-6 months,
     carrying microbes that help them digest eucalyptus).
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from engine import *
from art_koala import art_koala

A = ANTON
def B(text, say, art, **kw):
    d = dict(t0=0, t1=1, text=[(tx, sz, A) for tx, sz in text], say=say, art=art); d.update(kw); return d

DATE = "2026-12-12"
SHORTS = {
"10_koala": dict(tag="NATURE IS WEIRD  •  #10", c1=(10, 30, 26), c2=(84, 132, 104), seed=101, bpm=98, key=5, particles="leaves", speed=0.92, beats=[
  B([("Quick quiz:", 100), ("human or", 110), ("*KOALA*?", 210)], "Quick quiz. Human fingerprint, or koala?", art_koala(cy=1270, mode="quiz")),
  B([("It's a", 100), ("*KOALA*", 230)], "It's a koala.", art_koala(mode="hero")),
  B([("Even a *MICROSCOPE*", 120), ("struggles to tell", 100), ("them apart", 100)], "Their prints look so much like ours, even a microscope struggles to tell them apart.", art_koala(mode="micro")),
  B([("Wombats? Kangaroos?", 100), ("*NO* *PRINTS*", 190)], "Their cousins? Wombats, kangaroos? No prints.", art_koala(mode="cousins")),
  B([("Best guess:", 100), ("better *GRIP*", 170), ("on branches + leaves", 84)], "Best guess? The ridges help them grip branches and pick leaves.", art_koala(mode="grip")),
  B([("*TOXIC* leaves", 160), ("barely any energy", 100)], "They live on eucalyptus. It's toxic and barely gives them any energy.", art_koala(mode="toxic")),
  B([("Sleep up to", 100), ("*22* *HOURS*", 200), ("a day. Goals.", 90)], "So they sleep up to twenty two hours a day. Goals.", art_koala(cy=1330, mode="sleep")),
  B([("Bonus: baby food =", 96), ("mom's *POOP*", 170), ("called pap", 90)], "Bonus. Babies can't digest those leaves yet, so mom feeds them a soft poop called pap.", art_koala(mode="pap")),
  B([("Our fingerprints.", 100), ("Poop baby food.", 100), ("*TOTAL* *WEIRDO*", 160)], "Our fingerprints. Poop baby food. Total weirdo.", art_koala(mode="hero")),
]),
}

def words(sh): return sum(len(b["say"].replace(".", " ").split()) for b in sh["beats"])

def preview(nm, out):
    import copy
    sh = copy.deepcopy(SHORTS[nm])
    prepare_voice(sh)
    frames = [int((b["t0"] + min(1.6, (b["t1"] - b["t0"]) * 0.8)) * FPS) for b in sh["beats"]]
    sh_v = dict(sh); sh_v["beats"] = [dict(b) for b in sh["beats"]]
    for b in sh_v["beats"]: b.pop("say")
    snaps = render(sh_v, out, only_frames=frames)
    th = [s.resize((270, 480)) for s in snaps]
    sheet = Image.new("RGB", (270 * len(th), 480))
    for i, im in enumerate(th): sheet.paste(im, (i * 270, 0))
    sheet.save(out); print(nm, "dur %.1f" % sh["beats"][-1]["t1"], "words", words(sh), "wpm %.0f" % (words(sh) / sh["beats"][-1]["t1"] * 60))

if __name__ == "__main__":
    mode = sys.argv[1]
    for nm in sys.argv[2:]:
        if mode == "preview":
            preview(nm, f"/tmp/claude-0/prev_{nm}.jpg")
        else:
            os.makedirs(f"../videos/{DATE}", exist_ok=True)
            render(SHORTS[nm], f"../videos/{DATE}/{nm}.mp4"); print("done", nm)
