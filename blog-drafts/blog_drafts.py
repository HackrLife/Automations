"""Writing helper: turns one piece of writing into a short post, a thread and an email.

  python blog_drafts.py                                      uses the practice post in sample/bread.txt
  python blog_drafts.py my-post.txt https://example.com/mine uses your own: the title on the first line, then the text

It only moves whole sentences around. It never makes up new ones.
Needs Python 3.9 or later and nothing else.
"""
import sys
from pathlib import Path


def read_post(name):
    with open(name, encoding="utf-8-sig") as file:
        lines = file.read().strip().split("\n")
    return lines[0], " ".join(lines[1:])


def split_sentences(text):
    text = text.replace(". ", ".|").replace("! ", "!|").replace("? ", "?|")
    return text.split("|")


def count_words(text):
    return len(text.split())


def pack(sentences, limit):
    posts = []
    post = ""
    for sentence in sentences:
        longer = (post + " " + sentence).strip()
        if count_words(longer) <= limit:
            post = longer
        else:
            if post != "":
                posts.append(post)
            post = sentence
    posts.append(post)
    return posts


def write_short(sentences, link, limit):
    return pack(sentences, limit)[0] + "\n" + link


def write_thread(sentences, limit):
    posts = pack(sentences, limit)
    thread = []
    for number, post in enumerate(posts, start=1):
        thread.append(f"{number}/{len(posts)} {post}")
    return thread


def write_email(title, sentences, link):
    return f"Subject: {title}\n\n{sentences[0]}\n\nRead the rest: {link}"


if __name__ == "__main__":
    here = Path(__file__).resolve().parent
    name = sys.argv[1] if len(sys.argv) > 1 else here / "sample" / "bread.txt"
    link = sys.argv[2] if len(sys.argv) > 2 else "https://example.com/bread"
    title, text = read_post(name)
    sentences = split_sentences(text)
    print("SHORT POST\n" + write_short(sentences, link, 20))
    print("\nTHREAD\n" + "\n".join(write_thread(sentences, 12)))
    print("\nEMAIL\n" + write_email(title, sentences, link))
