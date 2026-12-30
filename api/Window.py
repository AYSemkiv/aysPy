"""
The purpose of the window sub-API is to let you open and develop GUIs.  
To use the window sub-API, write api.Window. before the function name.  
Using TurboWarp for GUIs is most recommended.  
Use test() to spin up a disposable window to run TurboWarp code,  
and use the automatically preloaded extension (Window/tw_extension.js)  
to connect quickly to aysAPI and start making the GUI.  
Save often to prevent work loss using ^S.  
Once you're happy with your work, do File > Package Project  
and use this sub-API to run the HTML file in windows.  
This sub-API is built on top of Pywebview.  
"""

import webview, os, sys, functools, threading
from http.server import HTTPServer, SimpleHTTPRequestHandler

up = os.path.dirname
__package__ = "api"
sys.path.insert(0, up(up(__file__)))

import api as api
p = api.Path; fi = api.File
fol = api.Folder

def available():

    """Check whether aysWindow can be used"""

    try:
        window = webview.create_window('Test', html='<tag></tag>', hidden=True)
        threading.Thread(
            target=window.start,
            daemon=True
        ).start()

        threading.Timer(0.01, window.destroy).start()

        return True
    except Exception: return False

def start(link, local=True, api=api, title="aysWindow", 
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

    class api_wrap:

        def pycode(code):

            code = f"api.{code}" 
            return eval(code, {"api": api})
    
    if local:
        if fol.exists(link): link = p.join(link, "index.html")
        link = p.convert(link)

    if available():
        webview.create_window(title=title, url=link, js_api=api_wrap, 
                            width=width, height=height,
                            resizable=resizable, fullscreen=fullscreen,
                            minimized=minimized, maximized=maximized)
        webview.start()
    else: return "window_unavailable"

def test(api=api):

    """Open up a testing TurboWarp window"""

    file_path = p.convert(p.join("api", "Window"))

    handler = functools.partial(
        SimpleHTTPRequestHandler, directory=file_path
    )
    server = HTTPServer(("", 8000), handler)
    threading.Thread(
        target=server.serve_forever,
        daemon=True
    ).start()

    threading.Timer(15.0, server.shutdown).start()

    link = f"https://turbowarp.org/editor?extension=http://localhost:8000/tw_extension.js"
    start(link=link, local=False, api=api, title="[TESTING] aysWindow", maximized=True)

if __name__ == "__main__": available()