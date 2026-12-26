"""Batch for 2026-12-27 (rendered 2026-12-26): #24 Polar bear (YT 10:00 / IG 10:00). N = 1
(Buffer caps YouTube at 1 per rolling ~24 h; spider #23 went out 12-25 15:55, 12-26 skipped per ACTION_PLAN -> reset to 10:00).
Odd publish date -> SHORT-CUT (24-30 s, 55-65 words). Hook (b) myth-bust. Frame 0 = bear + magnifier + hook.
Brief: agent 3 (IDEAS #5 polar bear; reserve turtle #6). No follow line. Comment ending "Type SKIN or GREEN".
Sources (fact-checked 2026-12-26):
 Polar Bears International / Library of Congress "Everyday Mysteries: Why are polar bears white?": skin is black;
   hairs are pigment-free (transparent); guard hairs have a hollow core; scattered light makes the fur look white
   -> script says "the long hairs are clear and hollow".
 Koon 1998, Applied Optics 37(15) "Is polar bear hair fiber optic?" + Alaska Science Forum (UAF) "Debunking a myth
   about polar bear hair": the idea that hairs pipe (UV) light to the skin was tested and does not work -> "Tested. Nope."
 Lewin & Robinson 1979, Nature 278 "The greening of polar bears in zoos" (San Diego Zoo): algae grew inside the
   hollow hairs -> "a hot zoo once grew algae inside them".
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from engine import *
from art_polarbear import art_polarbear

A = ANTON
def B(text, say, art, **kw):
    d = dict(t0=0, t1=1, text=[(tx, sz, A) for tx, sz in text], say=say, art=art, cy=470); d.update(kw); return d

DATE = "2026-12-27"
C = 1180
S = 320
SHORTS = {
"24_polarbear": dict(tag="NATURE IS WEIRD  •  #24", c1=(16, 30, 34), c2=(44, 96, 92), seed=241, bpm=108, key=4, particles="sparks", speed=0.90, beats=[
  B([("Polar bears", 110), ("*AREN'T* *WHITE*", 140)], "Polar bears aren't white.", art_polarbear(C, S, "hero"), lead_in=1.5),
  B([("The *SCIENCE* story?", 110), ("*WRONG*", 170)], "And that famous science story? Wrong.", art_polarbear(C, S, "science")),
  B([("Under the fur:", 110), ("*BLACK* *SKIN*", 140)], "Under the fur? Black skin. Total goth.", art_polarbear(C, S, "skin")),
  B([("*CLEAR* +", 130), ("*HOLLOW*", 150)], "The long hairs are clear and hollow.", art_polarbear(C, S, "hair")),
  B([("Light scatters", 110), ("Looks *WHITE*", 130)], "Light scatters around in them, so they look white.", art_polarbear(C, S, "light")),
  B([("Sunlight pipes?", 110), ("*TESTED*. *NOPE*.", 130)], "Hairs piping sunlight to the skin? Tested. Nope.", art_polarbear(C, S, "beam")),
  B([("Hot zoo =", 110), ("*GREEN* *BEARS*", 140)], "Bonus: a hot zoo once grew algae inside them. Green bears.", art_polarbear(C, S, "green")),
  B([("Type *SKIN*", 130), ("or *GREEN*", 130)], "Black skin or green hair? Type skin or green, 'cause...", art_polarbear(C, S, "quiz")),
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
