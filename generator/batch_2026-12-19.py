"""Batch for 2026-12-19 (rendered 2026-12-18): #17 reindeer (YT 14:25 / IG 14:00). N = 1 (Buffer caps YouTube at 1 per
rolling ~24 h; camel #14 went out 12-18 14:06). Odd publish date, but the 10:00 short-cut slot (ACTION_PLAN #3) isn't available (YT cap) -> long at 14:25 to keep slot and length separate.
Hook (b) myth-bust ("Santa's reindeer are probably all girls") + direct "you" in beat 2. Frame 0 = reindeer + hook (lead_in).
Brief: agent 3 (IDEAS #83 + #29, Christmas seasonal). No follow line (every 3rd video: next is #19).
Sources:
 Live Science "Are Santa's reindeer males?": adult males shed antlers at the end of the mating season in early December;
   females keep their thinner antlers through winter.
 Alaska Dept. of Fish & Game (caribou/reindeer): both sexes grow antlers; females keep theirs until about calving in spring.
 National Geographic (2013) + Stokkan et al. 2013 Proc. R. Soc. B (PubMed 24174115): tapetum lucidum golden in summer, deep
   blue in winter; months of darkness keep pupils dilated, pressure rises, collagen fibres pack tighter and reflect blue.
 UCL opinion (2022) + Stokkan 2013: the tapetum mirror gives a brighter but slightly fuzzier image (light scattered).
 Caveat kept in wording: "probably", "grown boys" (young/castrated males can keep antlers longer).
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from engine import *
from art_reindeer import art_reindeer

A = ANTON
def B(text, say, art, **kw):
    d = dict(t0=0, t1=1, text=[(tx, sz, A) for tx, sz in text], say=say, art=art, cy=470); d.update(kw); return d

DATE = "2026-12-19"
C = 1220
SHORTS = {
"17_reindeer": dict(tag="NATURE IS WEIRD  •  #17", c1=(24, 30, 70), c2=(110, 118, 190), seed=171, bpm=102, key=7, particles="snow", speed=0.84, beats=[
  B([("Santa's reindeer are", 105), ("*PROBABLY* *GIRLS*", 125)], "Santa's reindeer are probably all girls.", art_reindeer(C + 70, 330, "hero"), lead_in=1.6),
  B([("Wait till you", 115), ("see their *EYES*", 140)], "And wait till you see their eyes.", art_reindeer(C, 330, "eyes")),
  B([("*BOTH* grow", 140), ("antlers", 140)], "Here's the deal. Boys and girls both grow antlers.", art_reindeer(C, 330, "pair")),
  B([("Boys drop them", 115), ("in *DECEMBER*", 140)], "But grown boys drop theirs in early December.", art_reindeer(C, 330, "drop")),
  B([("Girls keep them", 115), ("*ALL* winter", 140)], "The girls keep theirs all winter. So Santa's team? Girl power.", art_reindeer(C, 330, "team")),
  B([("Summer eyes:", 115), ("*GOLD*", 170)], "Now the eyes. In summer, they shine gold.", art_reindeer(C, 330, "summer")),
  B([("Arctic winter:", 115), ("dark for *MONTHS*", 125)], "But Arctic winters stay dark for months.", art_reindeer(C, 330, "winter")),
  B([("Pupils stay *OPEN*", 110), ("Mirror turns *BLUE*", 110)], "So the pupils stay wide open, and the mirror behind the eye turns blue.", art_reindeer(C, 330, "mirror")),
  B([("Better in the *DARK*", 110), ("Nose? *OPTIONAL*", 110)], "A bit fuzzier, but way better in the dark. Who needs a glowing nose?", art_reindeer(C, 330, "dark")),
  B([("*GOLD* eyes", 150), ("or *BLUE*?", 150)], "Gold eyes or blue eyes? Pick one.", art_reindeer(C, 330, "quiz")),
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
