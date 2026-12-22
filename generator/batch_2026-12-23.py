"""Batch for 2026-12-23 (rendered 2026-12-22): #21 Christmas tree / mantis egg cases (YT ~15:25 / IG 14:00). N = 1
(Buffer caps YouTube at 1 per rolling ~24 h; mistletoe #20 went out 12-22 15:10). Odd publish date -> SHORT-CUT (24-30 s).
Hook (a): direct "you" + famous name ("Your Christmas tree might hatch babies"). Frame 0 = tree + circled egg case + hook.
Brief: agent 3 (IDEAS #110 reworked: bug-count number dropped as unverifiable; reserve dog colours #3). No follow line.
Comment ending: "Type REAL or FAKE" (ACTION_PLAN 2026-12-21 action 1).
Sources (fact-checked 2026-12-22):
 Missouri Extension (Dr. Bug): mantises lay about 100 eggs in foamy masses (ootheca) on twigs in the fall; a mass that
   rides indoors on a tree can give you tiny mantis nymphs.
 Penn State Extension "Insects on real Christmas trees": brought indoors, egg masses hatch after several weeks; none of
   the species are dangerous; cut out the twig and leave it in an outdoor shrub.
 NC State Christmas Trees: "Perhaps one tree in 100,000 has any one of these pests on it"; hitchhikers do not bite or
   cause disease -> script says "Maybe one tree in a hundred thousand" (hedged as the source does).
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from engine import *
from art_xmastree import art_xmastree

A = ANTON
def B(text, say, art, **kw):
    d = dict(t0=0, t1=1, text=[(tx, sz, A) for tx, sz in text], say=say, art=art, cy=470); d.update(kw); return d

DATE = "2026-12-23"
C = 1220
SHORTS = {
"21_christmastree": dict(tag="NATURE IS WEIRD  •  #21", c1=(58, 26, 14), c2=(120, 60, 28), seed=211, bpm=104, key=5, particles="snow", speed=0.97, beats=[
  B([("Your tree might", 110), ("*HATCH* *BABIES*", 140)], "Your Christmas tree might hatch babies.", art_xmastree(C, 330, "hero"), lead_in=1.6),
  B([("*PANIC*?", 160)], "Panic? Hold that thought.", art_xmastree(C, 330, "panic")),
  B([("Foamy *EGG* case", 115), ("on a *TWIG*", 120)], "Mantises lay foamy egg cases on twigs in fall.", art_xmastree(C, 330, "case")),
  B([("About *100* *EGGS*", 125)], "One case holds about a hundred eggs.", art_xmastree(C, 330, "eggs")),
  B([("Warm house =", 110), ("*SPRING*", 160)], "Your warm house feels like spring. So they hatch.", art_xmastree(C, 330, "warm")),
  B([("Not from *SANTA*", 130)], "Baby mantises. Santa did not bring those.", art_xmastree(C, 330, "hatch")),
  B([("Maybe 1 tree", 115), ("in *100,000*", 135)], "Panic? Nah. Maybe one tree in a hundred thousand.", art_xmastree(C, 330, "rare")),
  B([("They don't *BITE*", 120), ("Twig goes *OUTSIDE*", 105)], "They don't bite. Twig goes outside.", art_xmastree(C, 330, "outside")),
  B([("Type *REAL*", 130), ("or *FAKE*", 130)], "Real tree or fake? Type one, 'cause...", art_xmastree(C, 330, "quiz")),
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
