"""Batch for 2026-12-13 (rendered 2026-12-12): #11 ostrich (one free YouTube slot tomorrow, 14:00 slot).
Odd day -> this is the 'short-cut' retention test (24-30 s, 55-65 words).
Hook style: (a) direct 'you' + (b) myth-bust. Frame 0 = ostrich + hook text (lead_in), no build-up.
Sources:
 San Diego Zoo Wildlife Alliance, Ostrich fact page: "Contrary to the popular myth, ostriches do not bury their
   heads in the sand"; sprint up to 43 mph (70 km/h); when it can't run away it "flops to the ground and remains
   still, with its head and neck flat on the ground"; eye ~5 cm, largest of any land animal.
 National Geographic Kids "Animal myths busted": ostriches dig holes in the dirt as nests; "Several times a day,
   a bird puts her head in the hole and turns the eggs."
 Live Science "Do ostriches really bury their heads in the sand?": parents rotate eggs several times a day; 43 mph.
 Smithsonian's National Zoo "How fast is an ostrich?": sprint up to 43 mph; head-burying is a misconception.
 IFLScience (citing Brain Behav Evol 'Ostrich ocular optics' + brain measurements): eyes larger than the brain.
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from engine import *
from art_ostrich import art_ostrich

A = ANTON
def B(text, say, art, **kw):
    d = dict(t0=0, t1=1, text=[(tx, sz, A) for tx, sz in text], say=say, art=art, cy=470); d.update(kw); return d

DATE = "2026-12-13"
CY, S = 1340, 300
SHORTS = {
"11_ostrich": dict(tag="NATURE IS WEIRD  •  #11", c1=(46, 20, 8), c2=(206, 118, 52), seed=113, bpm=104, key=2, particles="motes", speed=0.9, beats=[
  B([("You've been *LIED* to", 112), ("about *OSTRICHES*", 150)], "You've been lied to about ostriches.", art_ostrich(CY, S, "hero"), lead_in=1.6),
  B([("They *DON'T* bury", 130), ("their heads.", 110), ("The truth is *CUTER*", 100)], "They don't bury their heads. The truth is cuter.", art_ostrich(CY, S, "nobury")),
  B([("Scared? It *SPRINTS*", 120), ("*70* km/h", 200)], "Scared? It sprints. Seventy kilometers an hour.", art_ostrich(CY - 130, S, "run")),
  B([("Can't escape?", 110), ("It flops *FLAT*", 160)], "Can't escape? It flops down flat.", art_ostrich(CY, S, "flat")),
  B([("Also: its *EYE*", 130), ("is bigger than", 100), ("its *BRAIN*", 150)], "Also, its eye is bigger than its brain.", art_ostrich(CY - 80, S, "eye")),
  B([("*PARENTING*", 170), ("turning the eggs", 100), ("several times a day", 90)], "And the head-down thing? Parenting. Their nest is a hole, and they turn the eggs in it several times a day.", art_ostrich(CY - 170, S, "nest"), cy=500),
  B([("Its *SPEED*", 150), ("or its *EYES*?", 150)], "Speed or eyes. Which do you want?", art_ostrich(CY, S, "quiz")),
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
