"""
The purpose of the path sub-API is to alter paths.  
To use the path sub-API, write api.Path. before the function name.
"""

import os, re
sep = os.sep

def normalize(path):

    """Does basic normalization. 
    If your OS separator is `\\`, it converts `/` to `\\` in paths. 
    Exact same thing vice-versa."""

    if sep == "\\":
        path = path.replace("/", "\\")
    else:
        path = path.replace("\\", "/")

    tmp_sep = re.escape(sep)
    return re.sub(f"{tmp_sep}+", tmp_sep, path)

def up(path):

    """Go up a folder. If you're a nerd, you get the parent directory 🤓🤓."""

    path = normalize(path)

    idx = path.rfind(sep)
    path = path[:idx]
    if path == sep: path = sep
    elif path == "": path = sep

    return normalize(path)

file_fol = up(up(__file__))

def join(*items):

    """Joins several paths together."""

    path = ""

    for i, item in enumerate(items):

        item = normalize(item)
        if not ".." in item:
            path = f"{path}{sep}{item}"

    return normalize(path)

def name(path):

    """Get the name of folder/file from a path."""

    normalize(path)
    idx = path.rfind(sep)
    return normalize(path[idx + 1:])

def convert(path, os_py="os"):

    """Turn an abstracted path into a real path accepted by the OS by default. 
    If you want to do vice versa, add os_py="py"."""

    path = normalize(path)
    if os_py == "os":
        return normalize(f"{file_fol}{sep}{path}")
    elif os_py == "py":
        return normalize(path.removeprefix(file_fol))