import sys
sys.path.insert(0, "/home/claude/shorts")
from batch3 import *
from wombat_art import art_wombat
wb = HUMAN["02_wombat"]["beats"]
wb[0]["art"] = art_wombat(1250, 300, with_cube=True)
wb[2]["art"] = art_wombat(1230, 340)
wb[8]["art"] = art_wombat(1250, 320, with_cube=True)
if __name__ == "__main__":
    render(HUMAN["02_wombat"], "/home/claude/shorts/out/02_wombat_v5.mp4"); print("done")
