def preload(dictionary):

    global t, p, fi, fol, a, sep, apps, help_text

    import sys
    sys.path.append(dictionary["api_path"])
    from api import Terminal as t, Path as p, File as fi, Folder as fol, App as a
    sep = p.sep


    apps = a.list_apps()

    help_list = {
        "help": "shows this list",
        "info <app>": "show app information",
        "ls": "list all apps",
        "search <app>": "search apps",
        "exit": "exit appsman"
    }
    help_text = t.make_table(help_list, "available commands:", ":")

def main(dictionary):

    preload(dictionary)

    print("""appsman
    a simple app to work with apps
    type 'help' for available commands.
    type 'exit' to leave appsman.""")
    
    while True:
        status = loop()
        if status == "exit":
            return

def loop():
    comd = t.ask("appsman>")
    if comd == "":
        comd = " "
        print()
    comds = t.split(comd)
    comd_name = comds[0]

    if comd_name == "exit":

        return "exit"

    elif comd_name == "help":

        print(help_text)

    elif comd_name == "ls":

        print(t.make_table(apps, "apps:", ":"))

    elif comd_name == "search":

        if len(comds) == 1:
            print("usage: search <app>")
        else:
            matches = a.find_apps(comds[1])
            table = t.make_table(matches, "found matches:")
            print(table)

    elif comd_name == "info":

        if len(comds) == 1:
            print("usage: info <app>")
        else:
            app_info = a.info(comds[1])
            if app_info == "no_app": t.error("app not found")
            elif app_info == "no_app_info": t.warning("app info not found")
            else: print(app_info)

    else:
        t.error("command not found")

if __name__ == "__main__":
    
    print("DEVELOPER MODE ACTIVE")
    print("appsman")
    main()