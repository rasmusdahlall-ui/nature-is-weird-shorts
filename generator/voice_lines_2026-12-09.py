import sys
sys.path.insert(0, "/home/claude/shorts")
from batch1 import *
say = {
 "01_octopus": ["This animal has three hearts.", "It's the octopus.", "Two of its hearts pump blood through the gills.",
                "The third one sends it to the whole body.", "And its blood is blue, because it uses copper instead of iron.",
                "Follow for more weird nature."],
 "02_wombat": ["This animal poops cubes.", "Not a joke. Actual cubes.", "It's the wombat, from Australia.",
               "Its gut has stiff and stretchy sections that shape every piece.", "It can make up to a hundred cubes in a single day.",
               "And it leaves them on rocks, to send messages to other wombats."],
 "03_banana": ["Bananas are berries.", "Strawberries? Not berries.", "A true berry grows from one flower with one ovary, with seeds inside the flesh.",
               "And those strawberry seeds? Each one is actually a tiny fruit.", "Tomatoes, grapes and kiwis are berries too.",
               "Follow for more weird nature."],
}
if __name__ == "__main__":
    for nm in sys.argv[1:]:
        sh = SHORTS[nm]
        for b, line in zip(sh["beats"], say[nm]): b["say"] = line
        render(sh, f"/home/claude/shorts/out/{nm}_voice.mp4")
        print("done", nm)
