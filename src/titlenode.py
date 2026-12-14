from blocknode import markdown_to_html_node
from htmlnode import ParentNode
import os

def extract_title(markdown):
    for line in markdown.split("\n"):
        if line.startswith("# "):
            return line[2:].strip()
    raise ValueError("No valid title")

def generate_page(from_path, template_path, dest_path, base_path):
    print(f"Generating page from {from_path} to {dest_path} using {template_path}")
    with open(from_path) as f:
        markd = f.read()
    with open(template_path) as t:
        templ = t.read()
    balsd = markdown_to_html_node(markd)
    titld = extract_title(markd)
    front = templ.replace("{{ Title }}", titld)
    page = front.replace("{{ Content }}", balsd.to_html())
    page = page.replace('href="/', 'href="' + base_path)
    page = page.replace('src="/', 'src="' + base_path)
    tree = os.path.dirname(dest_path)
    os.makedirs(tree, exist_ok=True)
    with open(dest_path, "w") as d:
        d.write(page)

def generate_pages_recursive(dir_path_content, template_path, dest_dir_path, based_paths):
    for fold in os.listdir(dir_path_content):
        repath = os.path.join(dir_path_content, fold)
        topath = os.path.join(dest_dir_path, fold)
        if os.path.isfile(repath):
            tohtml = topath[:-2] + "html"
            generate_page(repath, template_path, tohtml, based_paths)
        else:
            generate_pages_recursive(repath, template_path, topath, based_paths)
