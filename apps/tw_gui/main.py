def preload(dictionary):

    global w, p, t

    import sys
    sys.path.append(dictionary["api_path"])
    from api import Window as w, Path as p, Terminal as t

    print("""tw_gui
opens a simple window
to test whether aysWindow works""")

def main(dictionary):

    preload(dictionary)

    if w.available():
        path = p.join("apps", "tw_gui")
        w.start(link=path)
    else: t.error("aysWindow is not available")

def dev_mode():
    
    import json

    print("DEVELOPER MODE ACTIVE")
    print("tw_gui")
    dictionary = json.loads(input("enter a dictionary: "))
    main(dictionary)

if __name__ == "__main__": dev_mode()