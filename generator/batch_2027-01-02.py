"""Batch for 2027-01-02 (rendered 2027-01-01): #32 Hippo (YT 10:10 / IG 10:00, LONG) + #33 Crow (YT 14:10 / IG 14:00,
LONG: even publish date, no short-cut). N = 2 (0 scheduled, 0 error posts in Buffer; YouTube via the vidIQ fallback,
chicken #30 went out 01-01 10:05 and orca #31 14:05 -> 10:10 / 14:10 keep the rolling 24 h <= 2).
Briefs: agent 3 (IDEAS #17 hippo, #14 crow; reserve blobfish #18). Hooks changed to (a)+(b) per agent 7 (YT: pure (a)
weakest). Generic cartoon hippo/whale/crow, generic masked scientist; the study's real-person 'neutral' mask is NOT named.
Sources (fact-checked 2027-01-01):
 Hippo: Live Science "Is hippo milk really pink?" (milk white/cream; secretion colourless, turns red/orange, then brown
   after a few hours; sunscreen + antibiotic/antimicrobial; up to 16 h a day in water); Snopes "Hippopotamus milk pink"
   (false); Saikawa et al. 2004 Nature 429:363 + Nature News 27 May 2004 (hipposudoric acid, sunscreen, antibiotic);
   Royal Ontario Museum "Hippos and whales" (whales' closest living relatives are hippos).
 Crow: Univ. of Washington Urban@UW "Crows hold grudges against individual humans for up to 17 years" (2006, Marzluff
   in a fearsome mask trapped + banded 7 crows; neutral mask wearers spared; 47 of 53 crows scolded him on one walk;
   peak 2013; by Sept 2023, 17 years on, no scolding heard); Live Science "Hitchcockian crows spread the word about
   unkind humans" (crows never caught learned the face); Marzluff et al. 2010 Animal Behaviour.
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from engine import *
from art_hippo import art_hippo
from art_crow import art_crow

A = ANTON
def B(text, say, art, **kw):
    d = dict(t0=0, t1=1, text=[(tx, sz, A) for tx, sz in text], say=say, art=art, cy=470); d.update(kw); return d

DATE = "2027-01-02"
C = 1180
S = 200
SHORTS = {
"32_hippo": dict(tag="NATURE IS WEIRD  •  #32", c1=(18, 84, 86), c2=(214, 160, 118), seed=321, bpm=100, key=3, particles="motes", speed=0.85, beats=[
  B([("Hippo milk?", 120), ("*NOT* *PINK*", 150)], "You've been lied to. Hippo milk isn't pink.", art_hippo(C, S, "hero"), lead_in=1.5),
  B([("Milk = *WHITE*", 130), ("cousin = ???", 120)], "It's white. And their cousin? You won't guess.", art_hippo(C, S, "white")),
  B([("*BLOOD* sweat?", 130)], "The red stuff? Hippos leak a goo people call blood sweat.", art_hippo(C, S, "sweat")),
  B([("*CLEAR* to *RED*", 130), ("to *BROWN*", 130)], "It comes out clear, turns red, then brown.", art_hippo(C, S, "colors")),
  B([("*16* hours", 140), ("in water", 120)], "They soak up to sixteen hours a day, so that skin needs help.", art_hippo(C, S, "river")),
  B([("Built-in", 120), ("*SUNSCREEN*", 140)], "That goo is built-in sunscreen. And it fights germs.", art_hippo(C, S, "sunscreen")),
  B([("*YOU*: a bottle", 120), ("hippo: *LEAKS* it", 120)], "You buy a bottle. They just leak it.", art_hippo(C, S, "you")),
  B([("Closest cousin?", 120), ("*WHALES*", 160)], "And that cousin? A hippo's closest living relatives are whales.", art_hippo(C, S, "whale")),
  B([("TEAM *SWEAT*", 130), ("or *MILK*?", 130)], "Team red sweat or team pink milk? Either way...", art_hippo(C, S, "quiz")),
]),
"33_crow": dict(tag="NATURE IS WEIRD  •  #33", c1=(96, 88, 140), c2=(226, 216, 240), seed=331, bpm=94, key=6, particles="leaves", speed=0.88, beats=[
  B([("Crows *FORGET*", 120), ("your face? *NOPE*", 115)], "Think crows forget your face? Nope.", art_crow(C, S, "hero"), lead_in=1.5),
  B([("One *GRUDGE*", 130), ("lasted... ???", 120)], "And one grudge lasted longer than you'd think.", art_crow(C, S, "grudge")),
  B([("*2006*", 150), ("a *SCARY* mask", 120)], "In two thousand six, a scientist put on a scary mask.", art_crow(C, S, "mask")),
  B([("*SEVEN* crows", 130), ("tagged + freed", 110)], "He caught seven crows, tagged them, and let them go.", art_crow(C, S, "tagged")),
  B([("Mask on =", 120), ("*YELLING*", 150)], "Then he walked around in that mask. The crows yelled at him.", art_crow(C, S, "yelling")),
  B([("Other mask?", 120), ("*NOTHING*", 150)], "Other masks? Nothing. They knew the face.", art_crow(C, S, "plain")),
  B([("*47* of 53", 140), ("only *7* caught", 110)], "One walk, forty-seven of fifty-three crows yelled. Only seven were ever caught.", art_crow(C, S, "crowd")),
  B([("*17* YEARS", 150), ("to *FADE*", 120)], "That grudge? It took seventeen years to fade. Longer than some marriages.", art_crow(C, S, "years")),
  B([("TEAM *FORGIVE*", 115), ("or *GRUDGE*?", 125)], "Team forgive or team grudge? Either way, they remember.", art_crow(C, S, "quiz")),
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
