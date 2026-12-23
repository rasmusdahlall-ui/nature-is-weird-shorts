"""Batch for 2026-12-24 (rendered 2026-12-23): #22 Dog colour vision / Santa (YT 15:40 / IG 14:00). N = 1
(Buffer caps YouTube at 1 per rolling ~24 h; Christmas tree #21 went out 12-23 15:25). Even publish date -> LONG (30-40 s).
Hook (a)+(b): direct "you(r dog)" + myth-bust + famous name (Santa) for Christmas Eve. Frame 0 = dog + Santa + hook.
Brief: agent 3 (IDEAS #3 dog colours, Santa angle; reserve spider myth #4). No follow line.
Comment ending: "Type RED or BLUE" (ACTION_PLAN 2026-12-21 action 1).
Sources (fact-checked 2026-12-23):
 Neitz, Geist & Jacobs 1989 Visual Neuroscience: dogs are dichromats (two cone types) vs three in humans.
 AKC "Can dogs see color?" / "Are dogs color blind?": not black and white; see blue and yellow; red and green are hard
   to tell apart, red may look dark brownish-gray -> script says "kinda the same, dull and brownish" and "probably".
 Psychology Today (Stanley Coren, Canine Corner): red toys on green grass are hard for dogs to pick out; blue/yellow
   toys stand out better -> "buy blue".
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from engine import *
from art_dog import art_dog

A = ANTON
def B(text, say, art, **kw):
    d = dict(t0=0, t1=1, text=[(tx, sz, A) for tx, sz in text], say=say, art=art, cy=470); d.update(kw); return d

DATE = "2026-12-24"
C = 1180
S = 320
SHORTS = {
"22_dogcolors": dict(tag="NATURE IS WEIRD  •  #22", c1=(14, 22, 70), c2=(40, 70, 150), seed=221, bpm=98, key=2, particles="motes", speed=0.90, beats=[
  B([("To your dog,", 110), ("Santa *ISN'T* *RED*", 130)], "To your dog, Santa isn't red.", art_dog(C, S, "hero"), lead_in=1.6),
  B([("He looks", 110), ("*WORSE*", 170)], "What does he look like? Worse.", art_dog(C, S, "worse")),
  B([("*BLACK* & *WHITE*?", 120), ("*MYTH*", 160)], "Black and white vision? Nope. Myth.", art_dog(C, S, "myth")),
  B([("You: *3* cones", 120), ("Dog: *2*", 140)], "You've got three kinds of color cones. Dogs have two.", art_dog(C, S, "cones")),
  B([("*BLUE*? Easy", 120), ("*YELLOW*? Easy", 120)], "Blue? Easy. Yellow? Easy.", art_dog(C, S, "blueyellow")),
  B([("*RED* = *GREEN*?!", 130)], "But red and green? Kinda the same. Dull and brownish.", art_dog(C, S, "redgreen")),
  B([("Not *DUMB*", 130), ("Can't *SPOT* it", 120)], "That's why your dog loses the red ball on green grass. Not dumb. Can't spot it.", art_dog(C, S, "grass")),
  B([("Santa =", 110), ("*BROWN* *ONESIE*", 130)], "So Santa? To your dog, he's probably in a brown onesie. Very festive.", art_dog(C, S, "onesie")),
  B([("Type *RED*", 130), ("or *BLUE*", 130)], "Pro tip, buy blue. Red toy or blue? Type red or blue, 'cause...", art_dog(C, S, "quiz")),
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
