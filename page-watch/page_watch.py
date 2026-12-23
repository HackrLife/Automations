"""Page helper: remembers what a web page said last time, and tells you what is new and what is gone.

  python page_watch.py                                    uses two practice copies of a juice menu
  python page_watch.py https://example.com/prices prices.txt   checks a real page and remembers it in prices.txt

Run the second one again tomorrow and it compares the page with the copy in prices.txt.
Needs Python 3.9 or later and nothing else.
"""
import html
import os
import re
import sys
import urllib.request
from pathlib import Path


def read_page(name):
    with open(name, encoding="utf-8-sig") as file:
        return file.read().strip().split("\n")


def fetch_page(address):
    request = urllib.request.Request(address, headers={"User-Agent": "page-watch/1.0"})
    with urllib.request.urlopen(request, timeout=20) as page:
        text = page.read().decode("utf-8", errors="replace")
    text = re.sub(r"(?is)<(head|script|style|nav|header|footer)\b.*?</\1>", " ", text)
    text = re.sub(r"(?i)</?(br|p|div|li|ul|ol|h[1-6]|tr|section|article)\b[^>]*>", "\n", text)
    text = html.unescape(re.sub("<[^>]+>", " ", text))
    lines = [" ".join(line.split()) for line in text.split("\n")]
    return [line for line in lines if line]


def find_added(old, new):
    added = []
    for line in new:
        if line not in old:
            added.append(line)
    return added


def find_gone(old, new):
    gone = []
    for line in old:
        if line not in new:
            gone.append(line)
    return gone


def write_report(page_name, old, new):
    added = find_added(old, new)
    gone = find_gone(old, new)
    if len(added) == 0 and len(gone) == 0:
        return f"{page_name}: nothing changed"
    lines = [f"{page_name}: something changed"]
    for line in added:
        lines.append(f"  New: {line}")
    for line in gone:
        lines.append(f"  Gone: {line}")
    return "\n".join(lines)


def save_page(lines, name):
    with open(name, "w", encoding="utf-8") as file:
        file.write("\n".join(lines) + "\n")


def check_page(page_name, new, memory):
    if len(new) == 0:
        return f"{page_name}: the page came back empty, so I kept the old copy"
    if not os.path.exists(memory):
        save_page(new, memory)
        return f"{page_name}: first look, nothing to compare yet"
    old = read_page(memory)
    save_page(new, memory)
    return write_report(page_name, old, new)


if __name__ == "__main__":
    if len(sys.argv) == 3:
        print(check_page(sys.argv[1], fetch_page(sys.argv[1]), sys.argv[2]))
    else:
        here = Path(__file__).resolve().parent / "sample"
        print(write_report("Juice stand", read_page(here / "juice-yesterday.txt"), read_page(here / "juice-today.txt")))
