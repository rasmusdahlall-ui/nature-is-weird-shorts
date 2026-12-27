"""Batch for 2026-12-28 (rendered 2026-12-27): #25 Turtle (YT 10:20 / IG 10:00). N = 1
(Buffer caps YouTube at 1 per rolling ~24 h; polar bear #24 YT went out 12-27 10:01 CET -> 12-28 >= 10:16 -> 10:20).
Even publish date -> LONG (30-40 s). Hook (b) myth-bust (+ "your fingernails" you-beat). Frame 0 = turtle + zipper X + hook.
Brief: agent 3 (IDEAS #6 turtle; reserve rabbit #8). No follow line. Comment ending "Type HOUSE or BONES".
Sources (fact-checked 2026-12-27):
 UC Berkeley UCMP "Testudines: More on Morphology"; Ontario Turtle Conservation Centre "Shell anatomy"; WSU Ask Dr. Universe
   (2025-07-23): the shell is part of the skeleton; ribs and vertebrae (backbone) are fused to the carapace; a turtle can't leave it.
 Ontario Turtle / PBS Nature turtle anatomy: scutes are keratin (like fingernails) -> "Those tiles on top" (drawn hard-shelled turtle).
 WSU Ask Dr. Universe; Olive Ridley Project "Can sea turtles feel it when you touch their shell?": shell has nerves, they feel touch.
 Nagashima et al. 2009, Science 325:193 + RIKEN press release 2009-07-10 + National Geographic (Yong 2009): turtles are the only
   animals (vertebrates) whose shoulder blades sit inside the rib cage -> "Only turtles do that."
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from engine import *
from art_turtle import art_turtle

A = ANTON
def B(text, say, art, **kw):
    d = dict(t0=0, t1=1, text=[(tx, sz, A) for tx, sz in text], say=say, art=art, cy=470); d.update(kw); return d

DATE = "2026-12-28"
C = 1180
S = 320
SHORTS = {
"25_turtle": dict(tag="NATURE IS WEIRD  •  #25", c1=(30, 34, 16), c2=(104, 118, 56), seed=251, bpm=100, key=7, particles="leaves", speed=0.86, beats=[
  B([("Shell *OFF*?", 120), ("*NEVER*", 170)], "Turtles can't take their shells off.", art_turtle(C, S, "hero"), lead_in=1.5),
  B([("What's inside?", 110), ("*WEIRDER*", 160)], "And what's hiding inside is even weirder.", art_turtle(C, S, "inside")),
  B([("Undie turtle?", 110), ("*NOPE*", 170)], "Cartoons show them slipping out in their undies. Nope.", art_turtle(C, S, "naked")),
  B([("*RIBS* +", 140), ("*SPINE*", 150)], "The shell is bone. Their ribs and spine grew right into it.", art_turtle(C, S, "bones")),
  B([("Not a *HOUSE*", 120), ("A *SKELETON*", 130)], "So it's not a house. It's a skeleton you can knock on.", art_turtle(C, S, "knock")),
  B([("Tiles =", 110), ("your *FINGERNAILS*", 120)], "Those tiles on top? Keratin. Same stuff as your fingernails.", art_turtle(C, S, "nails")),
  B([("They feel", 110), ("*SCRATCHES*", 150)], "And it has nerves, so yes, they can feel a back scratch.", art_turtle(C, S, "scratch")),
  B([("Shoulders", 110), ("*INSIDE* *RIBS*", 140)], "Weirdest part? Their shoulder blades sit inside their ribs. Only turtles do that.", art_turtle(C, S, "shoulders")),
  B([("Type *HOUSE*", 130), ("or *BONES*", 130)], "Shell house or shell bones? Type house or bones, 'cause...", art_turtle(C, S, "quiz")),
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
