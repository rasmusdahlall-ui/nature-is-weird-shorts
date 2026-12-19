"""Batch for 2026-12-20 (rendered 2026-12-19): #18 poinsettia (YT 14:40 / IG 14:00). N = 1 (Buffer caps YouTube at 1 per
rolling ~24 h; reindeer #17 went out 12-19 14:25). Even publish date -> long (30-40 s).
Hook (a)+(b): direct "you" + myth-bust ("Your Christmas plant isn't deadly"). Frame 0 = poinsettia + cat + hook (lead_in).
Brief: agent 3 (IDEAS #47, Christmas seasonal; reserve bull #2). No follow line (#19 gets it).
Sources (fact-checked 2026-12-19):
 Krenzelok et al. 1996 Am J Emerg Med (PubMed 8906768) via UMEM pearl 1937 + McGill OSS: 22,793 poinsettia exposures
   reported to US poison centers, no fatalities, 96 % managed at home.
 CDC Stacks 216110 (POISINDEX): a 50 lb child would have to eat more than 500 leaves to begin approaching toxic levels.
 Poison.org (Nat. Capital Poison Center): swallowing may cause mild nausea/vomiting; sap can cause a skin rash.
 ASPCA: mildly toxic to pets (mouth/stomach irritation), generally over-rated.
 UMN Extension + UMD Extension: coloured 'petals' are bracts (modified leaves); true flowers are the tiny yellow cyathia.
 Mississippi State Extension: needs 14 continuous hours of darkness nightly from Oct 1 over a 7-10 week period.
 Not used: the 1919 Hawaii origin story (sensitive).
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from engine import *
from art_poinsettia import art_poinsettia

A = ANTON
def B(text, say, art, **kw):
    d = dict(t0=0, t1=1, text=[(tx, sz, A) for tx, sz in text], say=say, art=art, cy=470); d.update(kw); return d

DATE = "2026-12-20"
C = 1220
SHORTS = {
"18_poinsettia": dict(tag="NATURE IS WEIRD  •  #18", c1=(52, 16, 40), c2=(128, 44, 84), seed=181, bpm=96, key=2, particles="motes", speed=0.95, beats=[
  B([("Your Christmas plant", 100), ("*ISN'T* *DEADLY*", 135)], "Your Christmas plant isn't deadly.", art_poinsettia(C + 60, 380, "hero"), lead_in=1.6),
  B([("Those *PETALS*?", 130), ("Not petals", 120)], "And those red petals? Not petals.", art_poinsettia(C, 330, "petals")),
  B([("One leaf kills?", 115), ("*NOPE*", 170)], "Everyone says one leaf kills. Nope.", art_poinsettia(C, 330, "skull")),
  B([("*22,000+* cases", 115), ("*ZERO* deaths", 130)], "Poison centers logged over twenty-two thousand cases. Zero deaths.", art_poinsettia(C, 330, "cases")),
  B([("*500+* leaves", 130), ("Big *SALAD*", 130)], "A fifty pound kid would need over five hundred leaves to get near toxic. Big salad.", art_poinsettia(C, 330, "salad")),
  B([("Worst case:", 110), ("*TUMMY* ache", 125), ("Keep it *HIGH*", 110)], "Worst case? Sore tummy, itchy rash. Keep it up high for pets.", art_poinsettia(C, 330, "shelf")),
  B([("Red = *LEAVES*", 125), ("Flowers = *DOTS*", 125)], "The red part? Leaves. The real flowers are the tiny yellow dots.", art_poinsettia(C + 60, 320, "center")),
  B([("*14-HOUR* nights", 120), ("Beauty *SLEEP*", 125)], "And they only turn red after weeks of fourteen hour nights. Just beauty sleep.", art_poinsettia(C, 330, "night")),
  B([("Fake *POISON*", 130), ("or fake *PETALS*?", 120)], "Fake poison or fake petals? Pick one.", art_poinsettia(C, 330, "quiz")),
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
