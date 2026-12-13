"""Batch for 2026-12-14 (rendered 2026-12-13): #12 goldfish (10:05 slot), #13 flamingo (14:15 slot).
Even day -> no short-cut test; both 30-40 s. Frame 0 = subject + hook (lead_in), no build-up.
#12 goldfish: hook (a) direct "you" + myth-bust flavour; reuses the winning pattern (well-known animal + myth-bust).
#13 flamingo: hook (c) quiz/"guess".
Sources:
 Live Science "Do goldfish really have a 3-second memory?" (Culum Brown, Macquarie Univ.): myth; goldfish trained so a
   red paddle gives food and a blue one doesn't keep the red preference after the experiment; they navigate mazes and
   recall tasks weeks and even months later; properly cared-for goldfish can live 20 years.
 BBC Discover Wildlife "Do goldfish really only have a 3 second memory?": Plymouth University goldfish learned a food
   lever that only worked for one hour a day and nudged it at the right time; memories last at least three months.
 Smithsonian Magazine / National Zoo (17 Jul 2026, flamingo chicks): chicks hatch pale baby-grey; pink plumage only fully
   develops at two or three years; both parents make crop milk in the throat; it is bright red from the same pigments;
   through the breeding season the pigments leave the parents' feathers and by the end they are mostly white.
 Smithsonian's National Zoo "Why are flamingos pink?": colour comes from carotenoid pigments in algae and brine shrimp.
 BBC Science Focus "Why are flamingos pink?": pink comes from pigments the liver makes from dietary carotenoids;
   adults can lose their pink during breeding.
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from engine import *
from art_goldfish import art_goldfish
from art_flamingo import art_flamingo

A = ANTON
def B(text, say, art, **kw):
    d = dict(t0=0, t1=1, text=[(tx, sz, A) for tx, sz in text], say=say, art=art, cy=470); d.update(kw); return d

DATE = "2026-12-14"
G, F = 1340, 1360
SHORTS = {
"12_goldfish": dict(tag="NATURE IS WEIRD  •  #12", c1=(8, 30, 70), c2=(30, 140, 190), seed=127, bpm=118, key=5, particles="bubbles", speed=0.84, beats=[
  B([("Your *GOLDFISH*", 150), ("remembers more", 110), ("than you *THINK*", 120)], "Your goldfish remembers more than you think.", art_goldfish(G, 300, "hero"), lead_in=1.6),
  B([("*3-SECOND* memory?", 130), ("*MYTH*.", 190), ("It learns *DINNER* *TIME*", 95)], "Three second memory? Myth. And it can learn dinner time.", art_goldfish(G, 300, "myth"), cy=540),
  B([("*RED* paddle = food", 125), ("*BLUE* paddle = nothing", 105)], "Red paddle, blue paddle. Only red gives food.", art_goldfish(G, 300, "paddles")),
  B([("They *LEARN* it", 140), ("and keep picking red", 100), ("after the test *ENDS*", 105)], "They learn it, and keep picking red after the test ends.", art_goldfish(G, 300, "remember")),
  B([("*MAZES* too.", 150), ("Remembered", 110), ("*MONTHS* later", 130)], "Mazes too. They remember them weeks, even months later.", art_goldfish(G, 300, "maze")),
  B([("A food lever", 110), ("that works", 110), ("*1* *HOUR* a day", 140)], "Now the dinner thing. One lever only gave food for one hour a day.", art_goldfish(G, 300, "lever")),
  B([("They pushed it", 110), ("right *ON* *TIME*", 150)], "So they learned to push it right on time.", art_goldfish(G, 300, "ontime")),
  B([("Bonus: they can live", 100), ("*20* years", 190)], "Bonus. With good care, they can live twenty years.", art_goldfish(G, 300, "twenty")),
  B([("Goldfish memory", 120), ("or *YOURS*?", 160)], "Goldfish memory or yours. Which is better?", art_goldfish(G, 300, "quiz")),
]),
"13_flamingo": dict(tag="NATURE IS WEIRD  •  #13", c1=(10, 60, 66), c2=(70, 170, 160), seed=131, bpm=96, key=7, particles="sparks", speed=0.84, beats=[
  B([("*GUESS* the color", 130), ("of baby *FLAMINGOS*", 125)], "Guess what color baby flamingos are.", art_flamingo(F, 360, "hero"), lead_in=1.6),
  B([("*GREY*. Not pink.", 140), ("And the *WHY*", 120), ("gets weird", 120)], "Not pink. Grey. And the reason adults are pink gets weird.", art_flamingo(F, 360, "grey")),
  B([("So where's the pink?", 110), ("*FOOD*.", 200)], "So where does the pink come from? Food.", art_flamingo(F, 360, "food")),
  B([("Algae + brine shrimp", 100), ("full of *PIGMENTS*", 130)], "Algae and brine shrimp are full of pigments called carotenoids.", art_flamingo(F, 360, "food")),
  B([("Body turns it", 110), ("into *PINK* feathers", 130), ("in *2–3* *YEARS*", 120)], "Their body turns that into pink feathers. It takes two or three years.", art_flamingo(F, 360, "years"), cy=540),
  B([("Parents make", 110), ("*CROP* *MILK*", 160), ("and it's *RED*", 130)], "Now the weird part. Parents feed chicks crop milk from their throat. It's bright red.", art_flamingo(F, 360, "milk"), cy=520),
  B([("The milk takes", 110), ("their *PINK*", 150), ("Parents turn *WHITE*", 120)], "That milk carries their pink. By season's end, mom and dad are mostly white.", art_flamingo(F, 360, "pale"), cy=540),
  B([("They feed their", 110), ("*COLOR* to their kid", 120)], "They literally feed their color to their kid.", art_flamingo(F, 360, "feed")),
  B([("Pink feathers", 130), ("or *RED* *MILK*?", 150)], "Pink feathers or red milk. Pick one.", art_flamingo(F, 360, "quiz"), cy=500),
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
