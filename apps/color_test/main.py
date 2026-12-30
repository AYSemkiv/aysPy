def preload(dictionary):

    global t

    import sys
    sys.path.append(dictionary["api_path"])
    from api import Terminal as t

    print("""color test
    an app to test whether your terminal
    supports colors""")

def main(dictionary):

    preload(dictionary)

    t.color(R="255")
    print("This text is red!")
    t.color(G="255")
    print("This text is green!")
    t.color(B="255")
    print("This text is blue!")
    t.color(R="255",G="255")
    print("This text is yellow!")

def dev_mode():
    
    import json

    print("DEVELOPER MODE ACTIVE")
    print("color_test")
    dictionary = json.loads(input("enter a dictionary: "))
    main(dictionary)
    t.clear_color()

if __name__ == "__main__": dev_mode()