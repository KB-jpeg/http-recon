import requests
import graphviz

url = "http://127.0.0.1:8000"
with open("wordlist.txt") as f:
    wordlist_file = f.read().split()

file_types = [".txt", ".php", ".html", ".js", ".css", ""]

def basic_scan():
    r = requests.get(url=url, timeout=2)
    print(f"Server: {r.headers["Server"]}")
    print(f"Content-type: {r.headers["Content-type"]}")
    print(f"Content-Lenght: {r.headers["Content-Length"]}\n")
    print(f"Content: {(r.content)}")

def enumeration(wordlist):
    queue = [""]
    found = {}
    while queue:
        element = queue.pop(0)
        for word in wordlist:
            for file_type in file_types:
                r = requests.get(url=f"{url}/{element}{word}{file_type}", timeout=2, allow_redirects=False)
                if r.status_code not in (404, 408, 301):
                    print(f"Response {r.status_code} \t {url}/{element}{word}{file_type} \t {r.headers["Content-Length"]} bytes")
                    found[f"{element}{word}{file_type}"] = r.headers
                    if file_type in (".txt", ".html", ".css", ".js"):
                        found[f"{element}{word}{file_type}"]["Content"] = r.text
                    else:
                        found[f"{element}{word}{file_type}"]["Content"] = r.content
                elif r.status_code == 301:
                    queue.append(f"{element}{word}/")
    return found

def dir_layout_image(pages):
    dot = graphviz.Digraph()
    for item in pages:
        items_list = ["root"] + item.split("/")
        for i in range(1, len(items_list)):
            dot.node("/".join(items_list[:i+1]), label=items_list[i])
            dot.edge("/".join(items_list[:i]), "/".join(items_list[:i+1]))
    dot.render('my_tree', format='png', cleanup=True)

def search_content(pages, phrase=None):
    for item in pages:
        if phrase:
            for i, line in enumerate(pages[item]["Content"].splitlines()):
                if phrase.lower() in line.lower():
                    print(f"Word \"{phrase}\" found in line {i+1} of {item}")


found = enumeration(wordlist_file)

search_content(found, "script")
dir_layout_image(found)
