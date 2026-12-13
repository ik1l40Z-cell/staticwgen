from titlenode import generate_page
import shutil
import os

def main():
    if os.path.exists("./public"):
        shutil.rmtree("./public")
    copy_static("./static", "./public")
    generate_page("./content/index.md", "./template.html", "./public/index.html")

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
