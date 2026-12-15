"""Batch for 2026-12-16 (rendered 2026-12-15): #16 cat (YT 14:50 / IG 14:00). N = 1 (camel #14 moved to 12-16 10:30
after Buffer's daily-limit error). Even publish day -> no short-cut. Hook (a) direct "you". Frame 0 = cat + hook (lead_in).
Brief: agent 3 (IDEAS rank 1). Every 3rd video since ACTION_PLAN #5 -> on-screen "Follow for more weird nature" after the question.
Sources:
 ASPCA "Meowing and Yowling": kittens meow to tell their mother they're cold or hungry; adult cats don't actually meow at
   each other, just at people; they keep meowing at people probably because it gets people to do what they want.
 Live Science "Cats love to meow at humans": outside the mother-kitten relationship cats rarely meow at each other.
 Ellis, Swindell & Burman 2015, Anthrozoos (abstract via FAO AGRIS): ~40 % of owners identified the context of their own
   cat's meows above chance; no participant did so for unfamiliar cats.
 McComb et al. 2009, Current Biology (ScienceDaily / Univ. of Sussex): hungry cats embed a high-frequency cry in the purr;
   people rate it as more urgent; removing the cry lowers urgency. National Geographic: its frequency is very similar to a
   crying infant's.
 Cat-to-cat communication by hissing, growling and scent/sniffing: ASPCA / standard cat-behaviour references.
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from engine import *
from art_cat import art_cat

A = ANTON
def B(text, say, art, **kw):
    d = dict(t0=0, t1=1, text=[(tx, sz, A) for tx, sz in text], say=say, art=art, cy=470); d.update(kw); return d

DATE = "2026-12-16"
C = 1200
SHORTS = {
"16_cat": dict(tag="NATURE IS WEIRD  •  #16", c1=(40, 72, 58), c2=(214, 200, 160), seed=161, bpm=100, key=5, particles="sparks", speed=0.87, beats=[
  B([("Your cat only", 125), ("meows at *YOU*", 150)], "Your cat only meows at you.", art_cat(C, 360, "hero"), lead_in=1.6),
  B([("*NOT* at other cats.", 115), ("The reason is *SNEAKY*", 110)], "Not at other cats. And the reason is sneaky.", art_cat(C, 330, "twocats")),
  B([("Kittens meow at *MOM*", 100), ("Grown cats? *RARELY*", 100)], "Kittens meow at mom. Grown cats mostly drop it.", art_cat(C, 330, "kitten")),
  B([("*HISS*. *GROWL*.", 140), ("Sniff *BUTTS*.", 140)], "With cats, they hiss, growl and sniff butts instead.", art_cat(C, 330, "sniff")),
  B([("Humans? They kept", 110), ("the *MEOW*", 150)], "But with us, they kept the meow. Probably because it works.", art_cat(C, 330, "human")),
  B([("*SOME* owners decode", 105), ("*THEIR* cat", 130), ("Strangers? *NOBODY*", 105)], "In one study, some owners could decode their own cat's meows. Strange cats? Nobody could.", art_cat(C + 130, 330, "study"), cy=500),
  B([("Sneakiest trick:", 115), ("a *CRY* hidden", 135), ("in the *PURR*", 135)], "Sneakiest trick? Hungry cats hide a cry inside their purr.", art_cat(C + 120, 330, "purr"), cy=500),
  B([("Pitched like a", 115), ("crying *BABY*", 150)], "It's pitched like a crying baby. Good luck ignoring that.", art_cat(C, 330, "baby")),
  B([("*MEOW*", 170), ("or *PURR*?", 150)], "Meow or purr. Which one gets you?", art_cat(C, 330, "quiz")),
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
