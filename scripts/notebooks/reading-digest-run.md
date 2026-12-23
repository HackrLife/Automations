# Make my reading note

The fill-in-the-boxes version of the [reading lesson](https://github.com/HackrLife/Automations/blob/main/reading-digest/learn.md). **You don't need to read or change any code.**

1. Choose **Runtime**, then **Run all** to see it work on a made-up website.
2. Change the boxes to follow your own websites, and run it again.

The first time, Colab warns that the notebook was not written by Google. It says this about every notebook opened from GitHub. Click **Run anyway** if you are happy to go on. You can read the code first with **Show code**.

**It is free.** It doesn't use AI. It shows the first sentence of each new post, with a link.

```python form Your websites
posts_from = "Made-up website"  #@param ["Made-up website", "Real websites"]
#@markdown Only for **Real websites**: the feed addresses, with a `|` between them. Many websites have one at `/rss` or `/feed`.
feeds = "https://www.nasa.gov/feed/ | https://www.theguardian.com/food/rss"  #@param {type:"string"}
days_back = 3  #@param {type:"slider", min:1, max:30, step:1}
how_many_from_each = 3  #@param {type:"slider", min:1, max:10, step:1}
```

```python form Make my note
import csv
import html
import io
import re
import urllib.request
import xml.etree.ElementTree as ET
from datetime import date, timedelta, timezone
from email.utils import parsedate_to_datetime

# insert: read_feed, only_new, post_date, newest_first, first_sentence, write_digest


PRACTICE = """{{practice}}"""

if posts_from == "Made-up website":
    print("The made-up posts are from early November 2026.\n")
    print(write_digest(list(csv.DictReader(io.StringIO(PRACTICE))), "2026-11-06", how_many_from_each))
else:
    last_read = str(date.today() - timedelta(days=days_back + 1))
    for address in [part.strip() for part in feeds.split("|") if part.strip()]:
        print("=" * 60)
        print(address, "\n")
        try:
            print(write_digest(read_feed(address), last_read, how_many_from_each))
        except Exception:
            print("✋ I could not read this one. Check the address. It has to be a feed, and not the front page of the website.")
        print()
```
