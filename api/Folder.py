"""
The purpose of the folder sub-API is to modify folders. 
To use the folder sub-API, write api.Folder. before the function name.
"""

import os, sys, shutil
from tkinter import filedialog

up = os.path.dirname
__package__ = "api"
sys.path.insert(0, up(up(__file__)))

from . import Path, File

def list_items(path, fil_fol=None):

    """
    Lists the items (files or folders) in a folder.  
    `fil_fol="fol"` -> if you want folders only,  
    `fil_fol="fil"` -> if you want files only.
    """

    folders = os.listdir(Path.convert(path))
    if fil_fol == None: fol = None
    else:
        fil_fol = fil_fol.lower().strip()

        if fil_fol == "fil": fol = False
        elif fil_fol == "fol": fol = True
        elif fil_fol == None: fol = None

    final_list = folders.copy()

    if fol == True:
        for i, item in reversed(list(enumerate(folders))):
            if File.exists(Path.join(path, item)): final_list.pop(i)
    elif fol == False:
        for i, item in reversed(list(enumerate(folders))):
            if exists(Path.join(path, item)): final_list.pop(i)

    return final_list

def protected(path):

    """Checks whether a specific folder is protected."""

    return "apps" in path or "api" in path
    
def get_folder():

    """Lets you open a dialog box to select a folder."""

    path = filedialog.askdirectory()
    return Path.convert(path, os_py="py")

def create(path):

    os.makedirs(Path.convert(path), exist_ok=True)

def delete(path):

    if protected(path):
        print("error: app tried to delete an important folder.")
    else:
        shutil.rmtree(Path.convert(path))

def move(path, new_path):

    if protected(path):
        print("error: app tried to move an important folder.")
    else:
        shutil.move(Path.convert(path), Path.convert(new_path))

def copy(path, new_path):

    shutil.copytree(Path.convert(path), Path.convert(new_path))

def exists(path):

    """Checks whether that folder exists."""

    return os.path.isdir(Path.convert(path))

def rename(path, new_name):

    new_path = Path.join(Path.parent(path), new_name)

    if protected(path):
        print("error: app tried to rename an important folder.")
    else:
        os.rename(Path.convert(path), new_path)

def is_empty(path):

    return not os.listdir(Path.convert(path))