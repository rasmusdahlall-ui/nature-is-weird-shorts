import sys
sys.path.insert(0, "/home/claude/shorts")
from batch2 import *

HUMAN = {
"02_wombat": dict(SHORTS["02_wombat"], beats=[
  B([("This animal poops", 96, A), ("*CUBES*", 220, A)], "This animal poops cubes.", art_bigcube),
  B([("No, seriously.", 96, A), ("Little *CUBES*", 130, A)], "No, seriously. Little cubes. Flat sides, sharp edges.", art_cubes(8)),
  B([("Meet the", 92, A), ("*WOMBAT*", 190, A), ("Australia's brick factory", 70, A)], "Meet the wombat. Australia's very own brick factory.", art_cubes(4, 1500, 110)),
  B([("Each one's about", 90, A), ("*ONE* *INCH* wide", 110, A)], "Each one's about an inch wide.", art_bigcube),
  B([("So how?", 110, A), ("*STIFF* bits + *STRETCHY* bits", 86, A)], "So how? Turns out its gut has stiff bits and stretchy bits.", art_bigcube),
  B([("Squeezed into", 96, A), ("*CORNERS*", 160, A)], "And as everything squeezes through, it gets pressed into corners.", art_cubes(8)),
  B([("Up to *100*", 130, A), ("in *ONE* *DAY*", 110, A)], "Up to a hundred of these. In one day.", art_hundred),
  B([("Left on rocks like", 90, A), ("little *NOTES*", 130, A), ("for other wombats", 76, A)], "Then they leave them on rocks, like little notes for other wombats.", art_rock),
  B([("Honestly?", 110, A), ("*RESPECT*", 180, A)], "Honestly? Respect.", art_bigcube),
]),
"03_banana": dict(SHORTS["03_banana"], beats=[
  B([("Bananas are", 110, A), ("*BERRIES*", 200, A)], "Bananas are berries.", art_banana()),
  B([("Strawberries?", 110, A), ("*NOT* berries.", 150, A), ("I know.", 76, A)], "Strawberries? Not berries. I know.", art_straw),
  B([("Botanists have *RULES*", 96, A), ("*ONE* flower, *ONE* ovary", 92, A)], "Botanists have rules. A true berry comes from one flower with one ovary.", art_versus),
  B([("Seeds *INSIDE* the flesh", 96, A), ("Banana? *CHECKS* *OUT*", 96, A)], "And the seeds sit inside the flesh. Banana? Checks out.", art_banana()),
  B([("Strawberry \"seeds\"?", 96, A), ("Each one's a *TINY* *FRUIT*", 92, A)], "Strawberry? Those little seeds on the outside are each a tiny fruit.", art_seeds),
  B([("Raspberries? Blackberries?", 84, A), ("*ALSO* *NOT* berries", 110, A)], "Raspberries and blackberries? Also not berries.", art_straw),
  B([("But *TOMATOES* *GRAPES*", 100, A), ("and *KIWIS*? Berries.", 100, A)], "But tomatoes, grapes and kiwis? Berries. All of them.", art_trio),
  B([("Fruit is", 110, A), ("*LYING* to us", 160, A)], "Fruit is lying to us.", art_banana(1250)),
]),
}
if __name__ == "__main__":
    for nm in sys.argv[1:]:
        render(HUMAN[nm], f"/home/claude/shorts/out/{nm}_human.mp4"); print("done", nm)
