import sys, webview

# temp functionality
sys.path.append("../..")
import api


class api_wrap:
    def pycode(code): 
        return eval(code, {"api": api})

# actual code

webview.create_window(
    title="aysWindow",
    url="https://turbowarp.org",
    js_api=api_wrap
)

webview.start()