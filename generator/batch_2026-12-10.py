"""Batch for 2026-12-10 (rendered 2026-12-09): #4 sea otter, #5 sea cucumber, #6 mantis shrimp.
Sources:
 #4 DMNS (otters link paws in rafts so they don't drift apart; forearm skin pockets for snacks/rocks),
    NPS Channel Islands (densest fur of any mammal, 850,000 to one million hairs per sq inch;
    foraging mother wraps pup in kelp so it doesn't drift away).
 #5 PBS NOVA "Sea Cucumber Butts" + National Geographic "How this fish survives in a sea cucumber's bum"
    (no lungs, water pumped through the anus into respiratory trees; pearlfish find hosts by smell,
    wait for the host to exhale, enter tail-first; can expel respiratory trees at attackers and regrow them).
 #6 National Geographic "The mantis shrimp has the world's fastest punch" (club edge ~50 mph,
    up to 10,000 g, water boils, flashes of light; Tyson broke a quarter-inch glass wall, 4 inches long)
    + Duke Patek Lab (bubble collapse produces heat, light and sound; strike then bubble = two hits).
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from engine import *
from art_otter import art_otter, art_pair, art_kelp_pup, art_fur
from art_seacucumber import art_cuke
from art_mantis import art_mantis

A = ANTON
def B(text, say, art, **kw):
    d = dict(t0=0, t1=1, text=[(tx, sz, A) for tx, sz in text], say=say, art=art); d.update(kw); return d

def art_none(fr, d, lt, t): pass

def art_g(fr, d, lt, t):
    """big '10,000 G' meter bar filling up."""
    p = ease_out(min(1, lt / 1.2))
    x0, x1, y = 160, W - 160, 1250
    d.rounded_rectangle([x0, y - 50, x1, y + 50], radius=50, fill=(30, 20, 60), outline=(0, 0, 0), width=8)
    d.rounded_rectangle([x0 + 10, y - 40, x0 + 10 + int((x1 - x0 - 20) * p), y + 40], radius=40, fill=(255, 120, 40))
    for k in range(5):
        x = x0 + (x1 - x0) * k / 4
        d.line([(x, y + 60), (x, y + 90)], fill=(255, 255, 255), width=6)

SHORTS = {
"04_otter": dict(tag="NATURE IS WEIRD  •  #4", c1=(6, 38, 48), c2=(28, 140, 128), seed=11, bpm=100, key=3, particles="bubbles", speed=0.85, beats=[
  B([("Why do these", 96), ("*HOLD* *HANDS*?", 170)], "Why do these guys hold hands?", art_pair()),
  B([("Meet the", 92), ("*SEA* *OTTER*", 180)], "Meet the sea otter.", art_otter(1250, 340)),
  B([("Naps happen", 96), ("*ON* *THE* *WATER*", 130)], "They nap floating right on the water.", art_otter(1250, 300)),
  B([("*LINKED* *PAWS*", 150), ("so nobody drifts off", 84)], "So they link paws, in groups called rafts. Nobody drifts off mid-nap.", art_pair(1270, 200, 3)),
  B([("Moms wrap pups", 100), ("in *KELP*", 170), ("a seaweed seatbelt", 76)], "Moms go further. When she dives for food, she wraps her pup in kelp. A seaweed seatbelt.", art_kelp_pup()),
  B([("Why don't they freeze?", 92), ("*DENSEST* fur", 140), ("of any mammal", 84)], "And how don't they freeze? Densest fur of any mammal.", art_fur),
  B([("Up to *A* *MILLION*", 130), ("hairs per square inch", 84)], "Up to a million hairs per square inch.", art_fur),
  B([("Bonus: armpit", 110), ("*POCKETS*", 180), ("for snacks. Or a *ROCK*.", 84)], "Bonus. Loose skin pockets under their arms. For snacks. Or a favorite rock.", art_otter(1250, 320, rock=True)),
  B([("Cuddly *AND*", 120), ("*ORGANIZED*", 170)], "Cuddly and organized. Love that.", art_otter(1250, 320, rock=True)),
]),
"05_seacucumber": dict(tag="NATURE IS WEIRD  •  #5", c1=(14, 28, 18), c2=(108, 118, 38), seed=21, bpm=126, key=-4, particles="motes", speed=0.85, beats=[
  B([("It breathes through", 100), ("its *BUTT*", 200)], "It breathes through its butt.", art_cuke(1250, 330)),
  B([("Meet the", 92), ("*SEA* *CUCUMBER*", 150), ("not a vegetable", 76)], "Meet the sea cucumber. Not a vegetable.", art_cuke(1250, 360, bub=False)),
  B([("No *LUNGS*.", 140), ("Water goes in the *BACK*", 90)], "No lungs. It pumps water in through its back end.", art_cuke(1250, 330)),
  B([("Into *RESPIRATORY*", 110), ("*TREES*", 170)], "Into organs called respiratory trees. That's how it gets oxygen.", art_cuke(1250, 330)),
  B([("And then someone", 96), ("*MOVES* *IN*", 180)], "And since that door keeps opening, someone moves in.", art_cuke(1250, 300, fish=True)),
  B([("The *PEARLFISH*", 140), ("sniffs out a host", 90)], "The pearlfish. It sniffs out a host and lives inside. Yes, in there.", art_cuke(1250, 300, fish=True)),
  B([("Butt shut?", 110), ("Wait for an *EXHALE*", 110)], "Butt clamped shut? It just waits for an exhale, then slides in tail first.", art_cuke(1250, 300, fish=True)),
  B([("Bonus: it *THROWS*", 110), ("its *ORGANS*", 160), ("then regrows them", 80)], "Bonus. When attacked, it can throw its breathing organs at the attacker. Then regrow them.", art_cuke(1250, 300, bub=False, organs=True)),
  B([("The ocean is", 100), ("*NOT* *OKAY*", 180)], "The ocean is not okay.", art_cuke(1250, 330)),
]),
"06_mantis": dict(tag="NATURE IS WEIRD  •  #6", c1=(8, 6, 40), c2=(84, 34, 170), seed=33, bpm=132, key=5, particles="sparks", speed=0.85, beats=[
  B([("This punch", 100), ("*MAKES* *LIGHT*", 170)], "This punch makes light.", art_mantis(1250, 340, punch_at=0.3)),
  B([("Meet the", 92), ("*MANTIS* *SHRIMP*", 150), ("small. furious.", 80)], "Meet the mantis shrimp. Small. Furious.", art_mantis(1250, 360)),
  B([("Its club hits", 96), ("*50* *MPH*", 200), ("underwater", 80)], "Its club swings at about fifty miles an hour. Underwater.", art_mantis(1250, 340, punch_at=0.6)),
  B([("Up to", 96), ("*10,000* *G*", 190)], "Speeding up at up to ten thousand times the force of gravity.", art_g),
  B([("So fast the water", 96), ("*BOILS*", 210)], "So fast it drops the water pressure enough to make it boil. Tiny bubbles.", art_mantis(1250, 340, punch_at=0.2, bubbles=True)),
  B([("Bubbles *COLLAPSE*", 120), ("*HEAT*  *LIGHT*  *SOUND*", 110)], "Then the bubbles collapse, and give off heat, light and sound.", art_mantis(1250, 340, bubbles=True)),
  B([("Prey gets hit", 100), ("*TWICE*", 210)], "So prey gets hit twice. Once by the club. Once by the bubble.", art_mantis(1250, 340, punch_at=0.2)),
  B([("Bonus: one smashed", 100), ("*AQUARIUM* *GLASS*", 140)], "Bonus. A four inch one named Tyson smashed a quarter inch glass tank wall.", art_mantis(1250, 320, punch_at=0.8)),
  B([("Tiny shrimp.", 110), ("*HUGE* *ATTITUDE*", 160)], "Tiny shrimp. Huge attitude.", art_mantis(1250, 340, punch_at=0.5)),
]),
}

def words(sh): return sum(len(b["say"].replace(".", " ").split()) for b in sh["beats"])

def preview(nm, out):
    import copy
    sh = copy.deepcopy(SHORTS[nm])
    prepare_voice(sh)
    frames = [int((b["t0"] + min(1.6, (b["t1"] - b["t0"]) * 0.8)) * FPS) for b in sh["beats"]]
    sh_v = dict(sh); sh_v["beats"] = [dict(b, say=None) for b in sh["beats"]]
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
            os.makedirs("../videos/2026-12-10", exist_ok=True)
            render(SHORTS[nm], f"../videos/2026-12-10/{nm}.mp4"); print("done", nm)
