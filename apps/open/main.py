def preload(dictionary):

    global json, fi, fol, t, p

    import json
    import sys
    sys.path.append(dictionary["api_path"])
    from api import File as fi, Folder as fol, Terminal as t, Path as p

    print("""open
    open files""")

def main(dictionary):

    preload(dictionary)

    work_fol = dictionary["work_fol"]
    app_fil = dictionary["args"]
    
    if isinstance(app_fil, str):
        app_fil = json.loads(app_fil)
    app_fil = app_fil[0]
    if not fol.exists(work_fol):
        t.error("working folder is nonexistent. this is a bug, if you're running it in aysPy.")
        return
    if not fi.exists(app_fil):
        t.error("file doesn't exist.")
        return
    directory = p.join(work_fol, app_fil)
    print(fi.read(directory))

def usage():
    print("usage: open.app <file_name>. depends on your working file in the OS.")

def dev_mode():
    
    print("DEVELOPER MODE ACTIVE")
    print("open")
    usage()
    dictionary = json.loads(input("enter a dictionary: "))
    main(dictionary)

if __name__ == "__main__": dev_mode()