"""Batch for 2026-12-22 (rendered 2026-12-21): #20 mistletoe (YT 15:10 / IG 14:00). N = 1 (Buffer caps YouTube at 1 per
rolling ~24 h; bull #19 went out 12-21 14:55). Even publish date -> long (30-40 s).
Hook (a): direct "you" + gross reveal ("Every Christmas, you kiss under bird poop"). Frame 0 = sprig + bow + hook (lead_in).
Brief: agent 3 (IDEAS #97, Gross-but-True, seasonal; reserve dog colours #3). Follow line: no (#19 had it).
Comment ending: E3b wording "Type KISS or RUN" (either/or kept), ACTION_PLAN 2026-12-21.
Sources (fact-checked 2026-12-21):
 Smithsonian NMNH "Five things you didn't know about mistletoe" (2021): all mistletoes are (hemi)parasites that siphon
   water and food from the host; birds eat the berries and deposit seeds in their poop; sticky viscin attaches the seed
   to branches; some species shoot seeds by water pressure (up to 20 ft / 30 mph).
 USGS "Not just kissing: mistletoe and birds, bees and other beasts": seeds spread in droppings or wiped from beaks onto
   branches; dwarf mistletoe seeds shot up to 50 ft; name glossed as Anglo-Saxon mistel (dung) + tan (twig).
 Etymonline: Old English mistiltan = mistel + tan 'twig'; origin of mistel uncertain, possibly dung-related ->
   script says "One theory" (hedged). No speed number used because sources disagree (30 vs 60 mph).
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from engine import *
from art_mistletoe import art_mistletoe

A = ANTON
def B(text, say, art, **kw):
    d = dict(t0=0, t1=1, text=[(tx, sz, A) for tx, sz in text], say=say, art=art, cy=470); d.update(kw); return d

DATE = "2026-12-22"
C = 1220
SHORTS = {
"20_mistletoe": dict(tag="NATURE IS WEIRD  •  #20", c1=(12, 48, 38), c2=(30, 92, 74), seed=203, bpm=98, key=3, particles="sparks", speed=0.87, beats=[
  B([("You kiss under", 115), ("bird *POOP*", 140)], "Every Christmas, you kiss under bird poop.", art_mistletoe(C, 330, "hero"), lead_in=1.6),
  B([("The *NAME*?", 130), ("Even *WORSE*", 120)], "And the name? Might be even worse.", art_mistletoe(C, 330, "name")),
  B([("It's a *PARASITE*", 120), ("Drinks the tree", 100)], "It's a parasite. It plugs into trees and drinks their water.", art_mistletoe(C, 330, "parasite")),
  B([("Up *THERE*?", 120), ("Bird eats *BERRIES*", 105)], "How'd it get up there? A bird eats the berries...", art_mistletoe(C, 330, "berries")),
  B([("*POOP* on a branch", 110), ("Sticky *GOO*", 120)], "...then poops the seeds onto a branch. Sticky goo glues them on.", art_mistletoe(C, 330, "glue")),
  B([("Beak *NAPKIN*", 130)], "Some birds just wipe them off their beaks. Rude.", art_mistletoe(C, 330, "wipe")),
  B([("Seed *CANNONS*", 135)], "Some kinds skip birds and fire seeds like tiny cannons.", art_mistletoe(C, 330, "cannon")),
  B([("One theory:", 95), ("dung on a *TWIG*", 125)], "The name? One theory: old words for dung on a twig. Romantic.", art_mistletoe(C, 330, "dung")),
  B([("Type *KISS*", 125), ("or *RUN*", 125)], "Kiss under it, or run? Type one. Choose wisely, 'cause...", art_mistletoe(C, 330, "quiz")),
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
