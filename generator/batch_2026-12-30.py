"""Batch for 2026-12-30 (rendered 2026-12-29): #27 Pig (YT ~10:50 / IG 10:00). N = 1
(1 YouTube per rolling ~24 h; rabbit #26 went out 12-29 10:35 via vidIQ -> 12-30 >= 10:50).
Even publish date -> LONG (30-40 s). Hook (a) direct "you" (ACTION_PLAN 12-28: no 5th pure (b)); myth busted in beat 3.
Frame 0 = dry smug pig on mud + sweaty generic human + hook. Brief: agent 3 (IDEAS #10 pig; reserve bee #11).
Pig-iron origin of "sweating like a pig" is disputed -> left out.
Sources (fact-checked 2026-12-29):
 Live Science "Do pigs sweat?": pigs have few functional sweat glands; cool off by wallowing, panting, lying on cool ground.
 Univ. of Missouri Extension "Sweating like a pig" / "Pigs can't sweat to cool off": barely sweat; mud protects from sunburn.
 Smithsonian "8 weird ways animals keep cool" + phys.org 2011 (Bracke, wallowing): mud's water evaporates more slowly
   than plain water, so cooling lasts longer; mud also protects against sunburn and parasites.
 RSPCA Australia KB "Why is wallowing important for pig welfare": thermoregulation, sunburn protection, flies/ectoparasites.
 Nannoni et al. 2020, Animals 10:2025 "Soiling of pig pens: a review of eliminative behaviour": given enough space,
   pigs eliminate away from lying and feeding areas (hedged "given space").
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from engine import *
from art_pig import art_pig

A = ANTON
def B(text, say, art, **kw):
    d = dict(t0=0, t1=1, text=[(tx, sz, A) for tx, sz in text], say=say, art=art, cy=470); d.update(kw); return d

DATE = "2026-12-30"
C = 1180
S = 200
SHORTS = {
"27_pig": dict(tag="NATURE IS WEIRD  •  #27", c1=(24, 80, 128), c2=(120, 190, 225), seed=271, bpm=106, key=9, particles="motes", speed=0.86, beats=[
  B([("You sweat", 120), ("*MORE* than a pig", 120)], "You sweat way more than a pig.", art_pig(C, S, "hero"), lead_in=1.5),
  B([("'Dirty' pig?", 120), ("*WRONG*", 170)], "And the dirty pig thing? Also wrong.", art_pig(C, S, "dirty")),
  B([("*BARELY* any", 130), ("*SWEAT*", 160)], "Pigs barely have working sweat glands. Sweating like a pig? Basically bone dry.", art_pig(C, S, "sweat")),
  B([("*PANT* *FLOP*", 130), ("*PUDDLE*", 150)], "So on hot days they pant, flop on cool ground, and find a puddle.", art_pig(C, S, "cool")),
  B([("Mud =", 120), ("*SLOW* AC", 150)], "Mud dries slower than water, so a pig stays cool longer.", art_pig(C, S, "mud")),
  B([("Bonus:", 110), ("*SUNSCREEN*", 140)], "Bonus: that mud is sunscreen. Pigs can get sunburned.", art_pig(C, S, "sunscreen")),
  B([("+ *BUG* *SPRAY*", 130)], "It blocks flies and skin bugs too.", art_pig(C, S, "bugs")),
  B([("*CLEANER* than", 120), ("your *ROOMMATE*", 120)], "And dirty? Given space, pigs poop far from their bed. Cleaner than your roommate.", art_pig(C, S, "clean")),
  B([("TEAM *SWEAT*", 130), ("or *MUD*?", 130)], "Team sweat or team mud? Either way...", art_pig(C, S, "quiz")),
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
