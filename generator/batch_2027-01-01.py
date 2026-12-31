"""Batch for 2027-01-01 (rendered 2026-12-31): #30 Chicken (YT 10:05 / IG 10:00, SHORT-CUT: odd publish date) +
#31 Orca (YT 14:05 / IG 14:00, LONG). N = 2 (0 scheduled, 0 error posts in Buffer; YouTube via the vidIQ fallback,
bee #29 went out 12-31 10:00 and clownfish #28 14:00 -> 10:05 / 14:05 keep the rolling 24 h <= 2).
Briefs: agent 3 (IDEAS #13 chicken, reframed: "closest relative of T. rex" / 2007 collagen study NOT used; #15 orca;
reserve crow #14). Generic chicken and generic blocky T-rex (no franchise look-alike), generic orca, no park/film names.
Sources (fact-checked 2026-12-31):
 Chicken: Natural History Museum London "Why are birds the only surviving dinosaurs?" (birds are living dinosaurs,
   evolved from theropods, the group T. rex belonged to; most dinosaurs went extinct, only birds remained, helped by
   small size); AMNH "Are dinosaurs still alive today?"; Smithsonian Magazine "This Thanksgiving, make a wish on a
   dinosaur" + Lipkin, Sereno & Horner 2007 J. Paleontology "The furcula in Suchomimus and Tyrannosaurus rex"
   (T. rex had a wishbone); Makovicky & Currie 1998 (furcula in tyrannosaurids).
 Orca: NOAA Fisheries "Killer whale" (largest member of the dolphin family; up to 32 ft; each pod has a unique set of
   learned sounds, "family badges"); PBS Nature killer whale fact sheet (largest dolphin, Delphinidae; largest male
   32 ft); NPS Kenai Fjords "Orca" (male dorsal fin up to six feet); Natural History Museum of Utah "Killer whale
   confusion" (orcas are dolphins, dolphins are toothed whales; name legend: sailors saw them attack a larger whale,
   "whale killer" morphed into "killer whale" -> spoken as "the story goes"); Brent et al. 2015 Current Biology +
   Univ. of Exeter / York news (post-menopausal females lead the group, especially to salmon in lean years).
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from engine import *
from art_chicken import art_chicken
from art_orca import art_orca

A = ANTON
def B(text, say, art, **kw):
    d = dict(t0=0, t1=1, text=[(tx, sz, A) for tx, sz in text], say=say, art=art, cy=470); d.update(kw); return d

DATE = "2027-01-01"
C = 1180
S = 200
SHORTS = {
"30_chicken": dict(tag="NATURE IS WEIRD  •  #30", c1=(120, 30, 24), c2=(236, 200, 150), seed=301, bpm=108, key=5, particles="dust", speed=0.97, beats=[
  B([("Name a *DINO*", 120), ("you can *PET*", 130)], "Name a dinosaur you can still pet.", art_chicken(C, S, "hero"), lead_in=1.5),
  B([("A *CHICKEN*", 140), ("proof's in your *KITCHEN*", 100)], "A chicken. Proof's in your kitchen.", art_chicken(C, S, "kitchen")),
  B([("Birds *ARE*", 140), ("*DINOSAURS*", 150)], "Birds aren't like dinosaurs. They are dinosaurs.", art_chicken(C, S, "equal")),
  B([("Same *BRANCH*", 140), ("as T-rex", 120)], "Same family branch as T-rex.", art_chicken(C, S, "branch")),
  B([("Asteroid?", 120), ("*SMALL* ones *LIVED*", 120)], "The asteroid got the giants. Small feathered ones survived.", art_chicken(C, S, "asteroid")),
  B([("Not *ALL* gone", 130), ("one's *CROSSING*", 120)], "So dinosaurs aren't all gone. One's crossing the road.", art_chicken(C, S, "road")),
  B([("Kitchen proof:", 110), ("*WISHBONE*", 150), ("T-rex had *ONE*", 110)], "That kitchen proof? The wishbone you snap for luck. T-rex had one too.", art_chicken(C, S, "wishbone")),
  B([("TEAM *CHICKEN*", 120), ("or *T-REX*?", 130)], "Team chicken or team T-rex? Either way...", art_chicken(C, S, "quiz")),
]),
"31_orca": dict(tag="NATURE IS WEIRD  •  #31", c1=(8, 22, 60), c2=(150, 200, 235), seed=311, bpm=92, key=7, particles="bubbles", speed=0.88, beats=[
  B([("KILLER *WHALE*?", 120), ("it's a *DOLPHIN*", 120)], "Your killer whale is actually a dolphin.", art_orca(C, S, "hero"), lead_in=1.5),
  B([("That name?", 120), ("*FLIPPED*", 160)], "And that name? It probably got flipped.", art_orca(C, S, "flip")),
  B([("*BIGGEST*", 150), ("dolphin on Earth", 110)], "Orcas are the biggest dolphins on Earth.", art_orca(C, S, "lineup")),
  B([("*NINE* meters", 130), ("= *TWO* cars", 130)], "The biggest top nine meters. Two cars, nose to tail.", art_orca(C, S, "cars")),
  B([("Fin: *TWO* meters", 120), ("taller than *YOU*", 120)], "A big male's fin? Almost two meters. Probably taller than you.", art_orca(C, S, "fin")),
  B([("Each pod:", 120), ("*OWN* *ACCENT*", 140)], "Each pod even has its own accent.", art_orca(C, S, "accent")),
  B([("*GRANDMA*", 150), ("leads to salmon", 110)], "In some pods, grandma leads the way to salmon.", art_orca(C, S, "grandma")),
  B([("*WHALE* *KILLER*", 130), ("got *FLIPPED*", 130)], "The story goes: sailors saw them hunt whales and called them whale killers. Then it flipped.", art_orca(C, S, "payoff")),
  B([("TEAM *WHALE*", 130), ("or *DOLPHIN*?", 130)], "Plot twist: dolphins are toothed whales. Team whale or team dolphin? Either way...", art_orca(C, S, "quiz")),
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
