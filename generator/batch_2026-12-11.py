"""Batch for 2026-12-11 (rendered 2026-12-10): #7 hagfish, #8 Venus flytrap, #9 tardigrade.
Sources:
 #7 Popular Science "Here's how hagfish slime gets 10,000 times bigger in 0.4 seconds" (slime expands
    ~10,000x in a few tenths of a second; fibre skeins unravel in water; clogs predators' gills),
    Smithsonian "14 fun facts about hagfish" (ties body in a knot to keep slime off its face; 'sneezes'
    out a slime-filled nostril; jawless, boneless, cartilage skull, no vertebrae),
    National Geographic "Hagfish filmed choking sharks with slime".
 #8 Science News "To catch a meal, a Venus flytrap counts to five" (Böhm et al. 2016, Current Biology:
    two touches close the trap, five in total switch on digestive enzymes), BioNumbers 113537 /
    Trewavas 2017 (two hairs within 20 s), Smithsonian "The Venus flytrap's lethal allure" (shuts in about
    a tenth of a second; wild range a ~100-mile sliver of North and South Carolina).
 #9 ESA "Tiny animals survive exposure to space" (Foton-M3, Sept 2007, ~3,000 tardigrades outside the
    capsule for 12 days, survived vacuum + cosmic radiation; largest species just over 1 mm),
    ScienceDaily 2016-02-16 (moss sample frozen 1983-2014 at -20 C, >30 years; revived adult laid 19 eggs),
    Smithsonian 2020 / Neves et al. Sci Rep (active R. varieornatus: ~37 C for up to 24 h killed half).
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from engine import *
from art_hagfish import art_hag, art_nojaw, slime
from art_flytrap import art_trap
from art_tardigrade import art_tardi

A = ANTON
def B(text, say, art, **kw):
    d = dict(t0=0, t1=1, text=[(tx, sz, A) for tx, sz in text], say=say, art=art); d.update(kw); return d

def art_burst(fr, d, lt, t):
    """slime blob swelling up to fill the frame."""
    g = ease_out(min(1, lt / 1.6))
    slime(d, W / 2, 1230, 80 + 420 * g, seed=int(lt * 5))

DATE = "2026-12-11"
SHORTS = {
"07_hagfish": dict(tag="NATURE IS WEIRD  •  #7", c1=(10, 14, 36), c2=(30, 96, 110), seed=47, bpm=92, key=-2, particles="drips", speed=0.85, beats=[
  B([("You're a shark.", 96), ("You *BITE* this fish", 130)], "Imagine you're a shark. You bite this fish.", art_hag(shark_on=True)),
  B([("Bad move.", 110), ("*HAGFISH*", 210)], "Bad move. That's a hagfish.", art_hag()),
  B([("It fires", 96), ("*SLIME*", 220), ("into your mouth", 84)], "In a split second, it fires slime into your mouth.", art_hag(shark_on=True, slime_at=0.6)),
  B([("*10,000×*", 200), ("bigger in under half a second", 80)], "That slime swells up about ten thousand times. In under half a second.", art_burst),
  B([("Tiny *THREADS*", 140), ("clog your *GILLS*", 120)], "Tiny threads unwind in the water and clog your gills.", art_hag(shark_on=True, slime_at=0.0)),
  B([("So why doesn't it", 96), ("*CHOKE* *ITSELF*?", 150)], "So how does the hagfish not choke on its own goo?", art_hag(slime_at=0.0)),
  B([("It ties itself", 100), ("in a *KNOT*", 190)], "It ties its body in a knot to keep the slime off its face.", art_hag(knot=1.0, knot_anim=True)),
  B([("Bonus: nose clogged?", 96), ("It *SNEEZES*", 170)], "Bonus. If slime clogs its nostril, it sneezes it out.", art_nojaw),
  B([("No jaws. All slime.", 100), ("*UNDEFEATED*", 170)], "No jaws. No bones. All slime. Honestly? Undefeated.", art_hag()),
]),
"08_flytrap": dict(tag="NATURE IS WEIRD  •  #8", c1=(34, 8, 22), c2=(150, 44, 74), seed=58, bpm=116, key=2, particles="motes", speed=0.88, beats=[
  B([("This plant can", 100), ("*COUNT*", 220)], "This plant can count. For real.", art_trap(glow_seq=True), cy=470),
  B([("Meet the", 92), ("*VENUS* *FLYTRAP*", 150)], "Meet the Venus flytrap.", art_trap(), cy=470),
  B([("Inside: tiny", 100), ("*TRIGGER* *HAIRS*", 140)], "Inside the trap, there are tiny trigger hairs.", art_trap(glow_seq=True), cy=470),
  B([("*ONE* touch?", 150), ("Nothing. Could be rain.", 90)], "One touch? Nothing happens. Could just be a raindrop.", art_trap(drop_on=True, counter=1), cy=470),
  B([("*TWO* quick touches?", 100), ("*SNAP*", 190), ("in a tenth of a second", 80)], "But two touches within about twenty seconds, and it snaps shut in a tenth of a second.", art_trap(fly_on=True, snap_at=2.6, counter=2), cy=520),
  B([("It keeps counting", 100), ("*5* *TOUCHES*", 170), ("= digestive juices", 90)], "Then it keeps counting. Five touches total, and it starts making digestive juices.", art_trap(open_=0.0, counter=(2, 5)), cy=470),
  B([("Bonus: wild ones", 96), ("only in the *CAROLINAS*", 120)], "Bonus. In the wild, it only grows in one small strip of North and South Carolina.", art_trap(), cy=470),
  B([("Counts. Eats bugs.", 110), ("*FOLLOW* for more", 130)], "It counts. It eats bugs. Follow for more weird nature.", art_trap(fly_on=True, snap_at=1.8), cy=470),
]),
"09_tardigrade": dict(tag="NATURE IS WEIRD  •  #9", c1=(4, 6, 20), c2=(28, 60, 104), seed=69, bpm=104, key=7, particles="stars", speed=0.88, beats=[
  B([("This animal went to", 96), ("*SPACE*", 220), ("no suit", 90)], "This animal went to space. No suit.", art_tardi(mode="space")),
  B([("Meet the", 92), ("*TARDIGRADE*", 170), ("aka water bear", 90)], "Meet the tardigrade. A water bear. About a millimeter long, tops.", art_tardi()),
  B([("*2007*:", 150), ("about *3,000* rode", 120), ("outside a spacecraft", 84)], "In two thousand seven, about three thousand of them rode outside a spacecraft.", art_tardi(mode="space")),
  B([("*12* *DAYS*", 200), ("in open space", 100)], "Twelve days in open space. Some came back alive.", art_tardi(mode="space")),
  B([("The trick?", 110), ("Dry out into a *TUN*", 130), ("pause mode", 90)], "The trick? They dry out into a tiny ball called a tun. Pause mode.", art_tardi(mode="tun")),
  B([("Frozen *30+* *YEARS*", 140), ("woke up, laid *EGGS*", 110)], "Others sat frozen for over thirty years, then woke up and laid eggs.", art_tardi(mode="ice")),
  B([("Twist: awake, they", 100), ("*HATE* *HEAT*", 170), ("a day at 37 °C killed half", 76)], "Twist. Awake, they hate heat. A day at thirty seven degrees killed half in one study.", art_tardi(mode="heat")),
  B([("Survives space.", 110), ("*LOSES* to summer", 140)], "Survives space. Loses to summer. Relatable.", art_tardi()),
]),
}

def words(sh): return sum(len(b["say"].replace(".", " ").split()) for b in sh["beats"])

def preview(nm, out):
    import copy
    sh = copy.deepcopy(SHORTS[nm])
    prepare_voice(sh)
    frames = [int((b["t0"] + min(1.6, (b["t1"] - b["t0"]) * 0.8)) * FPS) for b in sh["beats"]]
    sh_v = dict(sh); sh_v["beats"] = [dict(b) for b in sh["beats"]]
    for b in sh_v["beats"]: b.pop("say")
    snaps = render(sh_v, out, only_frames=frames)
    th = [s.resize((270, 480)) for s in snaps]
    sheet = Image.new("RGB", (270 * len(th), 480))
    for i, im in enumerate(th): sheet.paste(im, (i * 270, 0))
    sheet.save(out); print(nm, "dur %.1f" % sh["beats"][-1]["t1"], "words", words(sh), "wpm %.0f" % (words(sh) / sh["beats"][-1]["t1"] * 60))

if __name__ == "__main__":
    mode = sys.argv[1]
    for nm in sys.argv[2:]:
        if mode == "preview":
            preview(nm, f"/tmp/claude-0/prev_{nm}.jpg")
        else:
            os.makedirs(f"../videos/{DATE}", exist_ok=True)
            render(SHORTS[nm], f"../videos/{DATE}/{nm}.mp4"); print("done", nm)
