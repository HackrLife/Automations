# Track the news on any topic

The swap-and-run version of the [news tracker lesson](https://github.com/HackrLife/Automations/blob/main/news-tracker/lesson.md). **You don't need to read or change any code.**

1. Choose **Runtime**, then **Run all** to see it work.
2. Change the boxes below to your own subject and run it again.

The first time, Colab warns that the notebook was not written by Google. It says this about every notebook opened from GitHub. Click **Run anyway** if you are happy to go on. You can read the code first with **Show code**.

**It is free as it stands.** It reads public news and scores the mood by counting words, so there is no AI, no key and nothing to pay. If you want a model to do the reading, choose **Gemini** and paste your own key when it asks.

```python form Your settings
topic = "memory and storage chips"  #@param {type:"string"}
search_terms = "NAND flash pricing 2026, SSD supply shortage, memory supercycle, AI storage demand"  #@param {type:"string"}
companies = "SNDK, MU, WDC, STX, POET"  #@param {type:"string"}
alert_at = 7  #@param {type:"slider", min:1, max:10, step:0.5}
headlines_from = "Google News"  #@param ["Google News", "My own headlines"]
#@markdown Only for **My own headlines**: paste them here with a `|` between each one.
my_headlines = "Supplier raises prices again | New factory delayed until spring | Buyers report strong demand"  #@param {type:"string"}
score_with = "Word count (free)"  #@param ["Word count (free)", "Gemini (your own key)"]
#@markdown Only for **Word count**: words that mean the mood is going up or down for your subject.
up_words = "{{up}}"  #@param {type:"string"}
down_words = "{{down}}"  #@param {type:"string"}
```

```python form Run the tracker
import json
import math
import re
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET

# insert: MODEL, ALERT_AT, MAX_HEADLINES, UP_WORDS, DOWN_WORDS, build_feed_url, fetch_feed, pull_headlines, build_prompt, ask_model, answer_text, read_reply, score_by_words, write_message


settings = {"topic": topic, "search_queries": search_terms, "companies": companies}
headlines = []
if headlines_from == "Google News":
    try:
        headlines = pull_headlines(fetch_feed(build_feed_url(search_terms)))
    except OSError:
        print("Google News could not be reached.")
if not headlines:
    if headlines_from == "Google News":
        print("No headlines came back, so this run uses the ones in the box. If that keeps happening, try shorter search terms.\n")
    lines = [line.strip() for line in my_headlines.split("|") if line.strip()]
    headlines = [f"{number}. {line}" for number, line in enumerate(lines, 1)]

if not headlines:
    print("There is nothing to score. Add some search terms or headlines and run this again.")
else:
    if score_with.startswith("Gemini"):
        from getpass import getpass
        result = read_reply(ask_model(*build_prompt(topic, headlines), getpass("Paste your Gemini key and press Enter: ").strip()))
    else:
        result = score_by_words(headlines, up_words, down_words)
    print(write_message(result, settings, alert_at).replace("*", ""))
    print(f"\nBased on {len(headlines)} headlines:\n")
    print("\n".join(headlines))
```

**A word count is a blunt tool.** It counts "shortage eases" as a sign of a shortage, and it can't tell whose prices are rising. Use it to learn and to test, and read the headlines yourself. The [lesson](https://github.com/HackrLife/Automations/blob/main/news-tracker/lesson.md) compares it with Gemini.
