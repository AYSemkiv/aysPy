"""
The aysAPI is an API to abstract core functions of aysPy.
It includes 4 sub-APIs:

- File
- Folder
- Path
- Terminal

Basic setup to use aysAPI:

1. Figure out which sub-APIs you need
To figure out the sub-APIs you need, read below or guess what each sub-API does.
2. Import the library
To import the library, use:

import sys
sys.path.append("../..")
from api import api_name as short_name, another_api_name as short_name

Example:

import sys
sys.path.append("../..")
from api import Terminal as t, Path as p

3. Use the library functions (look inside files in API)

Notes:
The root folder displayed is \\ (Windows), and / (UNIX).
The underlying folder is the folder where ays.py is located.
Use api.Path.sep to find out the OS separator.
If you happen to experience a Python error,
it's likely your fault, not ours.
"""

from . import App, File, Folder, Path, Terminal, Window