"""
The purpose of the misc sub-API is to have niche functions. 
To use the misc sub-API, write api.Misc. before the function name.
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

class Window:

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

        Window.start("https://turbowarp.org", local=False, title="[TESTING] aysWindow")