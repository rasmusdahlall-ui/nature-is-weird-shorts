"""Batch for 2026-12-21 (rendered 2026-12-20): #19 bull (YT 14:55 / IG 14:00). N = 1 (Buffer caps YouTube at 1 per
rolling ~24 h; poinsettia #18 went out 12-20 14:40). Odd publish date -> SHORT-CUT (24-30 s, 55-65 words).
Hook (a)+(b): direct "you" + myth-bust ("You've been lied to about bulls"). Frame 0 = bull + red cape + hook (lead_in).
Brief: agent 3 (IDEAS line 15, Myth Busters; reserve dog colours line 16). Follow line: yes (#19, every third video).
Sources (fact-checked 2026-12-20):
 Jacobs, Deegan & Neitz 1998, Visual Neuroscience: cattle are dichromats (two cone types).
 Mental Floss "What really happens if you wear red in front of a bull": two colour receptors, red-green colour blind;
   MythBusters: bull chased the moving people, not the still person in all red.
 Live Science 33700 "Do bulls really charge red?": bull charged red, blue and white flags regardless of colour;
   went after the moving cowboys and left the motionless red-clad person alone.
 Penn State Extension (dairy cattle handling): cattle react to sudden movement.
 Not used: why the cape is red (sources disagree: showmanship vs masking blood; the latter is not advertiser-friendly).
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from engine import *
from art_bull import art_bull

A = ANTON
def B(text, say, art, **kw):
    d = dict(t0=0, t1=1, text=[(tx, sz, A) for tx, sz in text], say=say, art=art, cy=470); d.update(kw); return d

DATE = "2026-12-21"
C = 1220
SHORTS = {
"19_bull": dict(tag="NATURE IS WEIRD  •  #19", c1=(18, 58, 66), c2=(40, 110, 112), seed=191, bpm=104, key=6, particles="dust", speed=0.95, beats=[
  B([("You've been *LIED* to", 110), ("about *BULLS*", 135)], "You've been lied to about bulls.", art_bull(C + 40, 330, "hero"), lead_in=1.6),
  B([("Red? *NOPE*", 135), ("Something *ELSE*", 115)], "Red isn't the trigger. Something else is.", art_bull(C, 330, "nope")),
  B([("*RED-GREEN*", 130), ("colorblind", 120), ("Red looks *DULL*", 110)], "Bulls are red-green colorblind. Your bright red? Pretty dull to them.", art_bull(C, 330, "eyes")),
  B([("Red, blue, white flags", 95), ("*NO* *DIFFERENCE*", 120)], "Red, blue, white flags? Color made zero difference.", art_bull(C, 330, "flags")),
  B([("All in *RED*", 125), ("Standing *STILL*", 115)], "A guy in all red stood still. Brave.", art_bull(C, 330, "still")),
  B([("*IGNORED*", 140), ("Chased the *MOVERS*", 105)], "The bull ignored him and chased the moving cowboys.", art_bull(C, 330, "chase")),
  B([("Not the *COLOR*", 120), ("It's the *WAVE*", 130)], "It's not the color. It's the wave.", art_bull(C, 330, "wave")),
  B([("*RED* cape", 125), ("or *WAVING* cape?", 115), ("Follow for more weird nature", 52)], "Red cape or waving cape? If you said red...", art_bull(C, 330, "quiz")),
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
