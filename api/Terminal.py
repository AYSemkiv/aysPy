"""
The purpose of the terminal sub-API is to let you more efficiently use the terminal. 
To use the terminal sub-API, write api.Terminal. before the function name.
"""

import os
from datetime import datetime as _dates
_month = _dates.now().month
_secode = ""
_emoji = ""

# it's a fun little easter egg

if _month in [12,1,2]:
    _secode = ";38;2;0;128;255"
    _emoji = "❄️  ❄️  ❄️"
elif _month in [3,4,5]:
    _secode = ";38;2;255;128;128"
    _emoji = "🌸  🌸  🌸"
elif _month in [6,7,8]:
    _secode = ";38;2;128;128;0"
    _emoji = "☀️  ☀️  ☀️"
elif _month in [9,10,11]:
    _secode = ";38;2;128;64;0"
    _emoji = "🍂  🍂  🍂"

def season_emojis(): print(f"{_emoji}  season!")

def color(R="0", G="0", B="0", force=False):

    """
    **Prints** an ANSI sequence to color text. 
    Put before text you want to color.
    To mark the end of the color, use `clear_color()`
    If you want it to **return** the sequence, add force=True.
    """

    text = f"\033[38;2;{R};{G};{B}m"
    if force: return text
    else: print(text, end="")

def clear_color(force=False):

    """
    **Prints** the ANSI sequence to clear the color  
    and to clear all formatting. Put this **after** your colored text.
    If you want it to **return** the sequence, add force=True.
    """
    
    text = f"\033[0{_secode}m"
    if force: return text
    else: print(text, end="")

def clear():

    """Clear the terminal"""

    clear_color()
    if os.name == "nt": os.system("cls")
    else: os.system("clear")

def ask(text, lower=True):

    """
    Ask something to the user.  
    Adds a space after question, strips and lowers the text immediately optionally.
    `lower` lets you choose whether to lower all text immediately.
    """
    
    text = input(f"{text} ").strip()
    if lower: return text.lower()
    else: return text

def confirm(text):

    """
    Confirm.
    Example: `Y/N: <text> `
    User says yes -> it returns `True`.  
    User says no, -> it returns `False`.  
    User doesn't say it -> it returns `None`.
    """

    text = ask(f"Y/N: {text}")
    if text == "y": return True
    elif text == "n": return False
    else: return None

def error(text):

    """
    Prints:  
    `warning: <text>`
    Has a muted red color  
    """

    color(R="128"); print(f"error: {text}"); clear_color()

def warning(text):

    """
    Prints:  
    `warning: <text>`
    Has a muted yellow color  
    """

    color(R="128", G="128"); print(f"warning: {text}"); clear_color()

def success(text):

    """
    Prints:  
    `success: <text>`
    Has a muted green color
    """
    color(G="128"); print(f"success: {text}"); clear_color()

def split(text):

    """
    Splits inputted text by spaces, supports quotes.
    There's an error -> it returns `None`
    """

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

    """
    Generate a table, lets you choose a title and the words.
    Lets you set `None` as values, or use a list to have `None` as all the values.
    `definitions` example:
    ``` python
    definitions = {
        "command_name": "command_definition"
    }
    ```
    """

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