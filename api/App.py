"""
The purpose of the app sub-API is to help other apps be aware of app-related stuff. 
To use the app sub-API, write api.App. before the function name.
"""

import sys, os

sep = os.sep; up = os.path.dirname
__package__ = "api"
sys.path.insert(0, up(up(__file__)))

from . import Terminal as t, Path as p, File as fi, Folder as fol

apps = []

def app_list():

    """Refresh the app list."""

    global apps
    apps = fol.list_items(f"{sep}apps", fil_fol="fol")

app_list()

def list_apps():

    """Get the app list."""

    return apps

def find_apps(keyword):

    """Search the app list."""

    matches = []
    for i, item in enumerate(apps):
        if keyword in item: matches.append(item)
    return matches

def info(app_name):

    """
    Get information about an app (if exists).
    If can't find the **app**, returns `no_app`.
    If can't find the **app info*, returns `no_app_info`.
    """

    app_location = p.join("apps", app_name)
    file_location = p.join(app_location, "about.md")

    if fi.exists(file_location): return fi.read(file_location)
    elif not fol.exists(app_location): return "no_app"
    elif not fi.exists(file_location): return "no_app_info"