"""Reading helper: finds the new posts on a website, newest first, and writes one short note about them.

  python reading_digest.py                                       uses the practice posts in sample/space.csv
  python reading_digest.py https://www.nasa.gov/feed/            reads a real feed, posts since yesterday
  python reading_digest.py https://www.nasa.gov/feed/ 2027-01-15 posts after that day

Needs Python 3.9 or later and nothing else.
"""
import csv
import html
import re
import sys
import urllib.request
import xml.etree.ElementTree as ET
from datetime import date, timedelta, timezone
from email.utils import parsedate_to_datetime
from pathlib import Path


def read_file(name):
    with open(name, encoding="utf-8-sig") as file:
        return list(csv.DictReader(file))


def read_feed(address):
    request = urllib.request.Request(address, headers={"User-Agent": "reading-digest/1.0"})
    with urllib.request.urlopen(request, timeout=20) as page:
        feed = ET.fromstring(page.read())
    posts = []
    for item in feed.iter("item"):
        when = parsedate_to_datetime(item.findtext("pubDate")).astimezone(timezone.utc)
        text = html.unescape(re.sub("<[^>]+>", " ", item.findtext("description") or ""))
        posts.append({
            "date": str(when.date()),
            "title": (item.findtext("title") or "").strip(),
            "link": (item.findtext("link") or "").strip(),
            "text": " ".join(text.split()),
        })
    return posts


def only_new(posts, last_read):
    new = []
    for post in posts:
        if post["date"] > last_read:
            new.append(post)
    return new


def post_date(post):
    return post["date"]


def newest_first(posts):
    return sorted(posts, key=post_date, reverse=True)


def first_sentence(text):
    end = text.find(". ")
    if end == -1:
        return text
    return text[:end + 1]


def write_digest(posts, last_read, how_many):
    best = newest_first(only_new(posts, last_read))[:how_many]
    if len(best) == 0:
        return "Nothing new to read today."
    lines = [f"New posts for you: {len(best)}"]
    for post in best:
        lines.append("")
        lines.append(post["title"])
        lines.append(first_sentence(post["text"]))
        lines.append(post["link"])
    return "\n".join(lines)


if __name__ == "__main__":
    if len(sys.argv) > 1:
        since = sys.argv[2] if len(sys.argv) > 2 else str(date.today() - timedelta(days=2))
        print(write_digest(read_feed(sys.argv[1]), since, 5))
    else:
        here = Path(__file__).resolve().parent
        print(write_digest(read_file(here / "sample" / "space.csv"), "2026-11-06", 2))
