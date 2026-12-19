import os
from datetime import datetime as _dates
_month = _dates.now().month
_secode = ""

if _month in [12,1,2]:
    _secode = ";48;2;0;0;128"
elif _month in [3,4,5]:
    _secode = ";48;2;255;128;128"
elif _month in [6,7,8]:
    _secode = ";48;2;128;128;0"
elif _month in [9,10,11]:
    _secode = ";48;2;128;64;0"

def color(R="0", G="0", B="0", force=False):

    text = f"\033[38;2;{R};{G};{B}{_secode}m"
    if force:
        return text
    else:
        print(text, end="")

def clear_color(force=False):

    text = f"\033[0{_secode}m"
    if force:
        return text
    else:
        print(text, end="")

def clear():

    clear_color()
    if os.name == "nt":
        os.system("cls")
    else:
        os.system("clear")

def write(text):

    print(text)

def ask(text):

    return input(f"{text} ").lower().strip()

def confirm(text):

    text = ask(f"Y/N: {text}")
    if text == "y":
        return True
    elif text == "n":
        return False
    else:
        return None

def error(text):

    print(f"{color(R="128", force=True)}error: {text}{clear_color(force=True)}")

def warning(text):

    print(f"{color(R="128",G="128", force=True)}warning: {text}{clear_color(force=True)}")

def success(text):

    print(f"{color(G="128", force=True)}success: {text}{clear_color(force=True)}")

def split(text):
    args = []
    current = ""
    quoted = False

    for char in text:
        if char == '"':
            quoted = not quoted
        elif char == " " and not quoted:
            if current:
                args.append(current)
                current = ""
            else:
                current += char
        else:
            current += char

    if quoted:
        error("unclosed quotation marks")
        return None
    if current:
        args.append(current)
    return args

def make_table(definitions, title=None, separator=""):

    if isinstance(definitions, list):
        definitions = dict.fromkeys(definitions, None)

    text = ""
    if not title == None:
        text = f"{title}\n\n"
    keys = list(definitions)
    length = len(keys)

    for i in range(length):
        comd = keys[i]
        defn = definitions[comd]
        if defn == None:
            text = f"{text}{comd}\n"
        elif not defn == None:
            text = f"{text}{comd}{separator} {defn}\n"

    return text