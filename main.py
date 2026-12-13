"""Best fishing game entry program."""
import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "06-fishing-game.html")
OUTPUT_DIR = "/output"
OUTPUT = os.path.join(OUTPUT_DIR, "entry.html")


def main():
    # v2: cast, wait for the bite, reel in the score.
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    shutil.copyfile(SOURCE, OUTPUT)
    print(OUTPUT)


if __name__ == "__main__":
    main()
