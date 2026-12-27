"""
The purpose of the window sub-API is to let you open and develop GUIs. 
To use the window sub-API, write api.Window. before the function name.
Using TurboWarp for GUIs is most recommended.
"""

import webview, os, sys

sep = os.sep; up = os.path.dirname
__package__ = "api"
sys.path.insert(0, up(up(__file__)))

import api
a = api.App
fi = api.File; fol = api.Folder
p = api.Path; t = api.Terminal

class api_wrap:
    def pycode(code): return eval(code, {"api": api})

def start(link, local=True, api=api_wrap, title="aysWindow"):

    """
    Start a window.
    `link` lets you open a URL or local path.
    If you open a local path, `local` should be `True`.
    If you open a URL, `local` should be `False`.
    By default, aysAPI is the API.
    To use the API, do:
    
    """

    if local: link = p.convert(link)

    webview.create_window(title=title, url=link, js_api=api)
    webview.start()

def test():

    """Open up a testing TurboWarp window"""

    start("https://turbowarp.org", local=False, title="[TESTING] aysWindow")