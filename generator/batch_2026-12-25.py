"""Batch for 2026-12-25 (rendered 2026-12-24): #23 Spider-swallowing myth (YT 15:55 / IG 14:00). N = 1
(Buffer caps YouTube at 1 per rolling ~24 h; dog #22 went out 12-24 15:40). Odd publish date -> SHORT-CUT (24-30 s).
Hook (a)+(b): direct "you" + myth-bust. Frame 0 = sleeper + spider + struck-out x8 + hook.
Brief: agent 3 (IDEAS spider myth rank 4; reserve polar bear). No follow line. Comment ending: "Type YES or NO".
Sources (fact-checked 2026-12-24):
 Scientific American "Fact or Fiction?: People Swallow 8 Spiders a Year While They Sleep": no source for the figure;
   a sleeping person's breathing/heartbeat/snoring vibrations warn spiders off; spiders treat us like a big rock (Bill Shear);
   beds offer no prey -> "Hopefully." joke.
 Burke Museum (Rod Crawford) "Myth: you swallow spiders in your sleep": no recorded case; spider wouldn't approach.
 Snopes "tHis is a Big troLl": the 'columnist made it up as a test' origin story names a columnist (Lisa Birgit Holst)
   and magazine that don't exist; the name is an anagram of 'This is a big troll' (checked in code).
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from engine import *
from art_spider import art_spider

A = ANTON
def B(text, say, art, **kw):
    d = dict(t0=0, t1=1, text=[(tx, sz, A) for tx, sz in text], say=say, art=art, cy=470); d.update(kw); return d

DATE = "2026-12-25"
C = 1180
S = 320
SHORTS = {
"23_spiders": dict(tag="NATURE IS WEIRD  •  #23", c1=(38, 12, 30), c2=(100, 38, 72), seed=231, bpm=112, key=8, particles="stars", speed=0.86, beats=[
  B([("You *DON'T* swallow", 110), ("*8* *SPIDERS*", 150)], "You don't swallow eight spiders a year.", art_spider(C, S, "hero"), lead_in=1.6),
  B([("Who *STARTED* it?", 120)], "Who started it? Even weirder.", art_spider(C, S, "tilt")),
  B([("You = giant *ROCK*", 120)], "To a spider, you're a giant, rumbling rock.", art_spider(C, S, "rock")),
  B([("*DANGER* *VIBES*", 140)], "Breathing, heartbeat, snoring? Danger vibes. Hard pass.", art_spider(C, S, "vibes")),
  B([("No *BUGS* to eat", 120)], "And your bed has no bugs. Hopefully.", art_spider(C, S, "plate")),
  B([("Made up as a *TEST*?", 115)], "The famous origin? A writer made it up as a test.", art_spider(C, S, "magazine")),
  B([("She *DOESN'T* exist", 115)], "Twist: she doesn't exist. Her name spells 'this is a big troll.'", art_spider(C, S, "anagram")),
  B([("Type *YES*", 130), ("or *NO*", 130)], "Fooled till today? Type yes or no, 'cause...", art_spider(C, S, "quiz")),
]),
}

def words(sh): return sum(len(b["say"].replace(".", " ").split()) for b in sh["beats"])

def preview(nm, out):
    import copy
    sh = copy.deepcopy(SHORTS[nm])
    prepare_voice(sh)
    frames = [0] + [int((b["t0"] + min(1.6, (b["t1"] - b["t0"]) * 0.8)) * FPS) for b in sh["beats"]] + [int(sh["beats"][-1]["t1"] * FPS) - 1]
    sh_v = dict(sh); sh_v["beats"] = [dict(b) for b in sh["beats"]]
    for b in sh_v["beats"]: b.pop("say")
    snaps = render(sh_v, out, only_frames=frames)
    th = [s.resize((270, 480)) for s in snaps]
    sheet = Image.new("RGB", (270 * len(th), 480))
    for i, im in enumerate(th): sheet.paste(im, (i * 270, 0))
    sheet.save(out); print(nm, "dur %.1f" % sh["beats"][-1]["t1"], "words", words(sh), "wpm %.0f" % (words(sh) / sh["beats"][-1]["t1"] * 60))
    print([round(b["t0"], 2) for b in sh["beats"]])

if __name__ == "__main__":
    mode = sys.argv[1]
    for nm in sys.argv[2:]:
        if mode == "preview":
            preview(nm, f"/tmp/claude-0/prev_{nm}.jpg")
        else:
            os.makedirs(f"../videos/{DATE}", exist_ok=True)
            render(SHORTS[nm], f"../videos/{DATE}/{nm}.mp4"); print("done", nm)
