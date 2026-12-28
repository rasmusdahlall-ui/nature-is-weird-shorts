"""Batch for 2026-12-29 (rendered 2026-12-28): #26 Rabbit (YT 10:35 / IG 10:00). N = 1
(Buffer caps YouTube at 1 per rolling ~24 h; turtle #25 went out 12-28 10:20 -> 12-29 >= 10:35).
Odd publish date -> SHORT-CUT (24-30 s, 55-65 words). Hook (a)+(b) direct "your bunny" + myth-bust. Frame 0 = bunny + no-carrot sign + hook.
Brief: agent 3 (IDEAS #8 rabbit; reserve pig #10). Agent 3's 1934-film payoff DROPPED in fact-check: the Gable/cartoon
link is disputed (Clampett said yes, Avery denied it; Wikipedia "A Wild Hare") -> replaced by caecotrophs (solid).
New comment ending (ACTION_PLAN 2026-12-28): spoken "Team carrot or team hay?" + on screen TEAM CARROT or HAY?, no "Type";
captions open with "Which one? 👇".
Sources (fact-checked 2026-12-28):
 RSPCA "Common rabbit diet myths": carrots are high in sugar, occasional treats only; a rabbit-sized bundle of hay
   every day ("as big as they are"); teeth grow continuously and hay wears them down.
 PDSA "Your rabbit's diet": at least a bundle of hay as big as them each day; carrots contain lots of sugar, fine as
   a small occasional treat; teeth grow constantly.
 Scottish Government "Pet rabbit welfare guidance" (p.5): rabbits pass soft pellets (caecotrophs) which they eat and
   re-digest; they contain lots of essential vitamins and protein; carrots not suitable as daily diet.
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from engine import *
from art_rabbit import art_rabbit

A = ANTON
def B(text, say, art, **kw):
    d = dict(t0=0, t1=1, text=[(tx, sz, A) for tx, sz in text], say=say, art=art, cy=470); d.update(kw); return d

DATE = "2026-12-29"
C = 1180
S = 320
SHORTS = {
"26_rabbit": dict(tag="NATURE IS WEIRD  •  #26", c1=(34, 26, 64), c2=(120, 100, 180), seed=261, bpm=116, key=10, particles="dust", speed=0.90, beats=[
  B([("Your bunny:", 110), ("*NO* *CARROTS*", 150)], "Your bunny shouldn't be eating carrots.", art_rabbit(C, S, "hero"), lead_in=1.5),
  B([("What do they eat?", 100), ("*GROSS*", 170)], "What do they eat instead? Gross.", art_rabbit(C, S, "gross")),
  B([("*BUNNY*", 150), ("*CANDY*", 150)], "Carrots are full of sugar. Basically bunny candy.", art_rabbit(C, S, "candy")),
  B([("Treat? *YES*", 120), ("Dinner? *NOPE*", 120)], "Treat? Sure. Dinner? Nope.", art_rabbit(C, S, "treat")),
  B([("Real food: *HAY*", 110), ("*BUNNY-SIZED* pile", 110)], "Real food is hay. A pile as big as them, every day.", art_rabbit(C, S, "haypile")),
  B([("Teeth *NEVER*", 130), ("*STOP* *GROWING*", 130)], "Their teeth never stop growing. Hay files them down.", art_rabbit(C, S, "teeth")),
  B([("They eat their", 110), ("own soft *POOP*", 130)], "The gross part? They eat their own soft poop. For vitamins.", art_rabbit(C, S, "poop")),
  B([("TEAM *CARROT*", 130), ("or *HAY*?", 130)], "Team carrot or team hay? Either way...", art_rabbit(C, S, "quiz")),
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
