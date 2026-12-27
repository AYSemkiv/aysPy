"""
The purpose of the file sub-API is to modify files. 
To use the file sub-API, write api.File. before the function name.
"""

import os, sys, shutil
from tkinter import filedialog

sep = os.sep; up = os.path.dirname
__package__ = "api"
sys.path.insert(0, up(up(__file__)))

from . import Path

def read(path):

    """Outputs the files data"""

    with open(Path.convert(path), "r") as f: data = f.read()
    return data

def protected(path):

    return "ays.py" in path

def get_file(types):

    """Opens a dialog box to select a file"""
    
    for key in types: types[key] = f"*.{types[key]}"
        
    filetypes = list(types.items())
    path = filedialog.askopenfilename(filetypes=filetypes)
    path = Path.convert(path, os_py="py")
    return path

def create(path, content):

    if protected(path):
        print("error: app tried to override an important file")
    else:
        with open(Path.convert(path), "w") as file:
            file.write(content)

def delete(path):

    if protected(path):
        print("error: app tried to delete an important file")
    else:
        os.remove(Path.convert(path))

def move(path, new_path):

    if protected(path):
        print("error: app tried to move an important file")
    else:
        shutil.move(Path.convert(path), Path.convert(new_path))

def copy(path, new_path):

    shutil.copy(Path.convert(path), Path.convert(new_path))

def exists(path):

    """Checks whether that file exists. """
 
    return os.path.isfile(Path.convert(path))

def rename(path, new_name):

    new_path = Path.join(Path.up(path), new_name)

    if protected(path):
        print("error: the app tried to rename an important file")
    else:
        os.rename(Path.convert(path), new_path)

def size(path):

    """Size of that file **in bytes**"""

    return os.path.getsize(Path.convert(path))

def extension(path):

    """File extension of that file"""
    
    return os.path.splitext(Path.convert(path))[1]