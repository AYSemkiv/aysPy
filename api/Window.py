"""
The purpose of the window sub-API is to let you open and develop GUIs. 
To use the window sub-API, write api.Window. before the function name.
Using TurboWarp for GUIs is most recommended.
Use test() to spin up a disposable window to run TurboWarp code, 
and use the custom extension (under Window/tw_extension.js)
to connect quickly to aysAPI and start making the GUI.
Save often to prevent work loss using ^S.
Once you're happy with your work, do File > Package Project
and use this sub-API to run it in windows.
"""

import webview, os, sys

up = os.path.dirname
__package__ = "api"
sys.path.insert(0, up(up(__file__)))

import api
p = api.Path

class api_wrap:
    def pycode(code): return eval(code, {"api": api})

def start(link, local=True, api=api_wrap, title="aysWindow", 
          width=800, height=600,
          resizable=True, fullscreen=False,
          minimized=False, maximized=False):

    """
    Start a window.
    `link` lets you open a URL or local path.
    If you open a local path, `local` should be `True`.
    If you open a URL, `local` should be `False`.
    By default, aysAPI is the API.
    To use the API, use this in your JavaScript:
    ``` javascript
    pywebview.api.pycode("pass")
    ```
    `"pass"` is your line of Python code.
    """

    if local: link = p.convert(link)

    webview.create_window(title=title, url=link, js_api=api, 
                          width=width, height=height,
                          resizable=resizable, fullscreen=fullscreen,
                          minimized=minimized, maximized=maximized,)
    webview.start()

def test():

    """Open up a testing TurboWarp window"""

    start("https://turbowarp.org", local=False, title="[TESTING] aysWindow", maximized=True)

if __name__ == "__main__": test()