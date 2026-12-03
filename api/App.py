from . import Terminal as t, Path as p, File as fi, Folder as fol

sep = p.sep
apps = []
def app_list():
    global apps
    apps = fol.list_items(f"{sep}apps")
    for i, item in enumerate(apps):
        if fi.exists(item):
            apps.pop(i)
app_list()

def list_apps():
    return apps

def find_apps(keyword):
    matches = []
    for i, item in enumerate(apps):
        if keyword in item:
            matches.append(item)
    return matches

def info(app_name):
    app_location = p.join("apps", app_name)
    file_location = p.join(app_location, "about")
    if fi.exists(file_location):
        return fi.read(file_location)
    elif not fol.exists(app_location):
        t.error("app not found")
    elif not fi.exists(file_location):
        t.warning("app info not found")