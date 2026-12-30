"""Batch for 2026-12-31 (rendered 2026-12-30): #28 Clownfish (YT 10:00 / IG 10:00, LONG) + #29 Bee (YT 14:00 /
IG 14:00, SHORT-CUT: odd publish date). N = 2 (Buffer refuses YouTube on the Free plan -> vidIQ fallback, 3 free
uploads/day; base slot rule 2 YouTube/day at 10:00 + 14:00, pig #27 went out 12-30 10:50 -> rolling 24 h OK).
Briefs: agent 3 (IDEAS #12 clownfish, #11 bee; reserve chicken #13). Film/character/studio names from the brief removed
(licence rule: no copyrighted characters or brand names) -> "your favorite clownfish movie", generic fish design.
Sources (fact-checked 2026-12-30):
 Clownfish: UT Marine Science Institute "When changing sex improves survival" (born male, largest = female, male
   becomes female when she disappears); Boston University 2024 "Clownfish: studying their complex lives" (size
   hierarchy / queue); NC State fish hermaphroditism page (protandry, irreversible); Buston 2003 Nature 424:145 (size
   queue); Australian Museum "Why don't anemonefishes get stung?" + Smithsonian Ocean + UTMSI "A symbiosis secret
   solved" (mucus coat protects from stinging cells).
 Bee: Live Science "Do bees die after stinging?" + PBS NewsHour (barbed honeybee stinger lodges in thick, elastic
   mammal skin, tears off, bee dies; can sting other insects and survive); Univ. of Wollongong / Western Sydney Univ.
   2024 "Most bees don't die after stinging"; Discover Wildlife (bumblebees + wasps smooth stingers, sting repeatedly);
   ASU Ask a Biologist "Honey bee identification" + Arizona Extension "Honeybee basic biology" (drones have no stinger).
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from engine import *
from art_clownfish import art_clownfish
from art_bee import art_bee

A = ANTON
def B(text, say, art, **kw):
    d = dict(t0=0, t1=1, text=[(tx, sz, A) for tx, sz in text], say=say, art=art, cy=470); d.update(kw); return d

DATE = "2026-12-31"
C = 1180
S = 200
SHORTS = {
"28_clownfish": dict(tag="NATURE IS WEIRD  •  #28", c1=(4, 58, 66), c2=(24, 168, 148), seed=281, bpm=98, key=4, particles="bubbles", speed=0.86, beats=[
  B([("Movie *SKIPPED*", 112), ("the *WEIRD* part", 120)], "Your favorite clownfish movie skipped the weirdest part.", art_clownfish(C, S, "hero"), lead_in=1.5),
  B([("That dad", 120), ("*WON'T* stay dad", 120)], "In real life, that dad wouldn't stay a dad.", art_clownfish(C, S, "dadtag")),
  B([("Every clownfish:", 110), ("*BOY* first", 150)], "Every clownfish grows up male first.", art_clownfish(C, S, "fry")),
  B([("Biggest fish =", 110), ("*BOSS* *LADY*", 150)], "The boss of each anemone? The biggest fish. And she's female.", art_clownfish(C, S, "boss")),
  B([("Mate = #2", 120), ("rest *WAIT*", 140)], "Her mate is number two. The rest are tiny, waiting in line.", art_clownfish(C, S, "line")),
  B([("She dies? He", 110), ("turns *FEMALE*", 130)], "If she dies, he turns female. For good. No undo button.", art_clownfish(C, S, "switch")),
  B([("*DAD* to *MOM*", 150)], "So with the mom gone, that cartoon dad should've become... the mom.", art_clownfish(C, S, "payoff")),
  B([("Bonus:", 110), ("*SLIME* *ARMOR*", 140)], "Bonus: anemones sting fish. Clownfish wear slime armor, so it's home, not lunch.", art_clownfish(C, S, "slime")),
  B([("TEAM *DAD*", 130), ("or *MOM*?", 130)], "Team dad or team mom? Either way...", art_clownfish(C, S, "quiz")),
]),
"29_bee": dict(tag="NATURE IS WEIRD  •  #29", c1=(150, 80, 10), c2=(250, 190, 80), seed=291, bpm=114, key=2, particles="sparks", speed=0.95, beats=[
  B([("*LIED* to about", 120), ("bee *STINGS*", 130)], "You've been lied to about bee stings.", art_bee(C, S, "hero"), lead_in=1.5),
  B([("Most *DON'T* die", 120), ("blame *YOUR* skin", 115)], "Most bees don't die when they sting. And honeybees? Blame your skin.", art_bee(C, S, "skin")),
  B([("*BARBS*", 170), ("like *HOOKS*", 120)], "Honeybee stingers have barbs. Like tiny fishhooks.", art_bee(C, S, "barbs")),
  B([("Bug?", 120), ("*SLIDES* out", 140)], "Sting another bug? It slides right out.", art_bee(C, S, "bug")),
  B([("Bumblebees?", 110), ("*ROUND* *TWO*", 150)], "Bumblebees? Smoother stingers. Round two.", art_bee(C, S, "bumble")),
  B([("Your skin", 110), ("*GRABS* it", 150)], "Honeybees in your thick, stretchy skin? Barbs lock, bee pulls, bee dies.", art_bee(C, S, "stuck")),
  B([("Boy bees:", 110), ("*ZERO* stingers", 130)], "And boy bees? Can't sting at all.", art_bee(C, S, "drone")),
  B([("TEAM *HONEY*", 130), ("or *BUMBLE*?", 130)], "Team honeybee or team bumblebee? Either way...", art_bee(C, S, "quiz")),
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
