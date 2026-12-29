import sys
sys.path.append("../..")
from api import Window as w, Path as p

def main():

    path = p.join("apps", "tw_gui")
    w.start(link=path)

if __name__ == "__main__":
    print("DEVELOPER MODE ACTIVE")
    print("tw_gui")
    main()