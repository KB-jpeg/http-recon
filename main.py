import requests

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
                elif r.status_code == 301:
                    queue.append(f"{element}{word}/")
    return found

found = enumeration(wordlist_file)

print(100*"=", 2*"\n", found)

