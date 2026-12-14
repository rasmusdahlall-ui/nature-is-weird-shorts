"""Batch for 2026-12-15 (rendered 2026-12-14): #14 camel (10:10 slot), #15 owl (14:20 slot).
Odd day -> #14 is the 'short-cut' retention test (24-30 s, 55-65 words). Frame 0 = subject + hook (lead_in).
#14 camel: hook (a) direct "you" + (b) myth-bust = the winning pattern (ostrich short-cut was the IG/YT top post).
#15 owl: hook (a) direct "you" ("Your neck could never do this"); well-known animal + unknown mechanism.
Sources:
 Live Science "Do camels really have water in their humps?": humps are mounds of fat; up to 80 pounds of fat;
   a camel can drink up to 20 gallons at a time.
 Library of Congress "How much water does a camel's hump hold?": the hump stores fat; drinks up to 20 gallons at a
   time; when the fat is used the hump goes limp and droops, and recovers with food and rest.
 The Blood Project "Curiosity card 1": camel red cells are flat ovals; they can swell to about twice their volume
   without bursting (most mammal red cells burst well before that).
 Univ. of Waikato Science Learning Hub bioblog: camel red cells swell to more than twice their size before bursting.
 ScienceDaily / Johns Hopkins (de Kok-Mercado et al., Science 2013): owls turn their heads up to 270 degrees in either
   direction; 14 cervical vertebrae; the bony holes the vertebral artery runs through are about 10 times the artery's
   diameter in 12 of the 14 vertebrae; vessels at the base of the head under the jaw enlarge and pool blood during rotation.
 National Geographic "How owls twist their heads almost 360 degrees": max 270 degrees; fixed eye sockets, eyeballs
   can't rotate, so they turn the neck; arteries swell to collect blood.
 Human neck = 7 cervical vertebrae (standard anatomy).
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from engine import *
from art_camel import art_camel
from art_owl import art_owl

A = ANTON
def B(text, say, art, **kw):
    d = dict(t0=0, t1=1, text=[(tx, sz, A) for tx, sz in text], say=say, art=art, cy=470); d.update(kw); return d

DATE = "2026-12-15"
C, O = 1180, 1240
SHORTS = {
"14_camel": dict(tag="NATURE IS WEIRD  •  #14", c1=(44, 18, 58), c2=(232, 122, 70), seed=141, bpm=108, key=3, particles="motes", speed=0.85, beats=[
  B([("You've been *LIED* to", 112), ("about camel *HUMPS*", 130)], "You've been lied to about camel humps.", art_camel(C, 300, "hero"), lead_in=1.6),
  B([("*NO* water inside.", 130), ("The truth is *WEIRDER*", 115)], "No water in there. The truth is weirder.", art_camel(C, 300, "nowater")),
  B([("It's *FAT*.", 190), ("Up to *80* pounds", 125)], "It's fat. Up to eighty pounds.", art_camel(C, 300, "fat")),
  B([("Long trip? Fat burns,", 105), ("the hump *DROOPS*", 135)], "Long trip? It burns the fat. The hump droops.", art_camel(C, 300, "droop")),
  B([("Then it chugs", 110), ("*20* *GALLONS*", 170), ("at once", 110)], "Then it chugs up to twenty gallons at once.", art_camel(C - 40, 300, "drink")),
  B([("Water makes cells *SWELL*", 105), ("Ours would *BURST*", 125), ("Camel ones: *2X*", 130)], "That much water makes blood cells swell. Ours would burst. Camel ones double in size and don't pop.", art_camel(C + 60, 300, "cells"), cy=500),
  B([("Fat hump", 140), ("or *SUPER* *BLOOD*?", 140)], "Fat hump or super blood. Pick one.", art_camel(C, 300, "quiz")),
]),
"15_owl": dict(tag="NATURE IS WEIRD  •  #15", c1=(6, 14, 34), c2=(36, 96, 116), seed=151, bpm=92, key=9, particles="stars", speed=0.82, beats=[
  B([("Your neck could", 120), ("*NEVER* do this", 140)], "Your neck could never do this.", art_owl(O, 330, "turn"), lead_in=1.6),
  B([("Owls turn *270°*", 130), ("How they don't", 105), ("get hurt is *WILD*", 120)], "Owls turn their heads two hundred seventy degrees. How they don't get hurt is wild.", art_owl(O, 330, "head"), cy=500),
  B([("Why? Their *EYES*", 140), ("can't move", 130)], "Why? Their eyes can't move in their sockets.", art_owl(O - 40, 300, "eyes")),
  B([("So the whole", 120), ("*HEAD* turns", 160)], "So the whole head has to turn.", art_owl(O, 330, "head")),
  B([("*14* neck bones.", 150), ("You have *7*", 140)], "They have fourteen neck bones. You have seven.", art_owl(O, 330, "bones")),
  B([("Twisting should", 115), ("*PINCH* the blood", 130), ("vessels", 110)], "Twisting like that should pinch the blood vessels.", art_owl(O, 330, "pinch"), cy=500),
  B([("Trick one:", 120), ("bone holes *10X*", 140), ("wider than the artery", 95)], "Trick one. The bone holes for their neck arteries are ten times wider than the artery.", art_owl(O + 40, 330, "holes"), cy=500),
  B([("Trick two:", 120), ("*BLOOD* *TANKS*", 160), ("under the jaw", 110)], "Trick two. Vessels under the jaw balloon up and store blood while they turn.", art_owl(O, 330, "tanks"), cy=500),
  B([("Owl *NECK*", 150), ("or owl *EYES*?", 150)], "Owl neck or owl eyes. Which would you take?", art_owl(O, 330, "quiz")),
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
