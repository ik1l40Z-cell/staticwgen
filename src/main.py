from titlenode import generate_pages_recursive
import shutil
import sys
import os

def main():
    if len(sys.argv) > 1:
        basepath = sys.argv[1]
        if not basepath.startswith("/"):
            basepath = "/" + basepath
        if not basepath.endswith("/"):
            basepath = basepath + "/"
    else:
        basepath = "/"
    if os.path.exists("./docs"):
        shutil.rmtree("./docs")
    copy_static("./static", "./docs")
    print(f"path is {basepath}")
    generate_pages_recursive("./content", "./template.html", "./docs", basepath)

def copy_static(sorc, dest):
    if not os.path.exists(dest):
        os.mkdir(dest)
    for dir in os.listdir(sorc):
        sauce = os.path.join(sorc, dir)
        filed = os.path.join(dest, dir)
        if os.path.isfile(sauce):
            shutil.copy(sauce, dest)
            print(filed)
        else:
            copy_static(sauce, filed)

if __name__ == "__main__":
    main()
