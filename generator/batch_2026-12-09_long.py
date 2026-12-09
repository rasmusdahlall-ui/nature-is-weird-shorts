import sys, copy
sys.path.insert(0, "/home/claude/shorts")
from batch1 import *

def B(text, say, art): return dict(t0=0, t1=1, text=text, say=say, art=art)

LONG = {
"01_octopus": dict(SHORTS["01_octopus"], beats=[
  B([("This animal has", 92, A), ("*THREE* *HEARTS*", 150, A)], "This animal has three hearts.", art_hearts(3)),
  B([("It's the", 92, A), ("*OCTOPUS*", 170, A)], "It's the octopus.", art_octo()),
  B([("2 hearts pump blood", 96, A), ("through the *GILLS*", 96, A)], "Two of its hearts only pump blood through the gills, where it picks up oxygen.", art_gills),
  B([("The 3rd sends it to", 96, A), ("the *WHOLE* *BODY*", 110, A)], "The third, and biggest, heart sends that blood to the rest of the body.", art_body),
  B([("But when it *SWIMS*", 100, A), ("that heart *STOPS*", 110, A)], "But here's the weird part. When an octopus swims, that main heart stops beating.", art_hearts(1)),
  B([("That's why it would", 90, A), ("rather *CRAWL*", 130, A)], "Swimming wears it out, which is why octopuses would rather crawl.", art_octo()),
  B([("And its blood is *BLUE*", 100, A), ("copper, not iron", 70, P)], "Oh, and its blood is blue, because it carries oxygen with copper instead of iron.", art_drop),
  B([("Follow for more", 90, A), ("*WEIRD* *NATURE*", 140, A)], "Follow for more weird nature.", art_octo(1220)),
]),
"02_wombat": dict(SHORTS["02_wombat"], beats=[
  B([("This animal poops", 96, A), ("*CUBES*", 220, A)], "This animal poops cubes.", art_bigcube),
  B([("Not a joke.", 96, A), ("Actual *CUBES*", 130, A)], "Not a joke. Actual cubes, with flat sides and sharp edges.", art_cubes(8)),
  B([("It's the", 92, A), ("*WOMBAT*", 190, A), ("from Australia", 80, A)], "It's the wombat, from Australia. The only animal known to do this.", art_cubes(4, 1500, 110)),
  B([("Each cube is about", 90, A), ("*ONE* *INCH* wide", 110, A)], "Each cube is about one inch wide.", art_bigcube),
  B([("Its gut has *STIFF* and", 92, A), ("*STRETCHY* sections", 92, A)], "So how? Scientists found its intestine has stiff and stretchy sections.", art_bigcube),
  B([("They squeeze the poop", 90, A), ("into *CORNERS*", 130, A)], "As the poop moves through, those sections squeeze it into corners.", art_cubes(8)),
  B([("Up to *100* cubes", 110, A), ("in a *SINGLE* *DAY*", 110, A)], "And a wombat can make up to a hundred of them in a single day.", art_hundred),
  B([("They stack them on rocks", 86, A), ("to send *MESSAGES*", 110, A)], "Then it leaves them on rocks and other landmarks, where other wombats can pick up the message.", art_rock),
]),
"03_banana": dict(SHORTS["03_banana"], beats=[
  B([("Bananas are", 110, A), ("*BERRIES*", 200, A)], "Bananas are berries.", art_banana()),
  B([("Strawberries?", 110, A), ("*NOT* berries", 150, A)], "But strawberries? Not berries.", art_straw),
  B([("A true berry grows from", 88, A), ("*ONE* flower with *ONE* ovary", 88, A)], "To a botanist, a true berry grows from one flower that has one ovary.", art_versus),
  B([("+ seeds *INSIDE*", 110, A), ("the flesh", 96, A)], "And it has its seeds inside the flesh. Bananas tick every box.", art_banana()),
  B([("Those strawberry \"seeds\"?", 86, A), ("Each one is a *TINY* *FRUIT*", 96, A)], "Strawberries don't. Those little seeds on the outside? Each one is actually a tiny fruit.", art_seeds),
  B([("Raspberries &", 96, A), ("blackberries: *NOPE*", 110, A)], "Raspberries and blackberries aren't true berries either.", art_straw),
  B([("Also berries:", 96, A), ("*TOMATOES* *GRAPES* *KIWIS*", 100, A)], "Meanwhile tomatoes, grapes and kiwis all count as berries.", art_trio),
  B([("Follow for more", 90, A), ("*WEIRD* *NATURE*", 140, A)], "Follow for more weird nature.", art_banana(1250)),
]),
}
if __name__ == "__main__":
    for nm in sys.argv[1:]:
        render(LONG[nm], f"/home/claude/shorts/out/{nm}_long.mp4"); print("done", nm)
