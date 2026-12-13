import os, shutil
SRC=os.path.join(os.path.dirname(os.path.abspath(__file__)),"06-fishing-game.html")
def main():
    out="/output/entry.html"
    try:
        os.makedirs("/output",exist_ok=True)
    except OSError:
        out=os.path.join("output","entry.html"); os.makedirs("output",exist_ok=True)
    shutil.copyfile(SRC,out)
    print(out)
if __name__=="__main__":
    main()
