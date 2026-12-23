# Tell me when a web page changes

The fill-in-the-boxes version of the [page lesson](https://github.com/HackrLife/Automations/blob/main/page-watch/learn.md). **You don't need to read or change any code.**

1. Choose **Runtime**, then **Run all** to see it work on a made-up juice menu.
2. Change the boxes to check a real page, and run it again.

The first time, Colab warns that the notebook was not written by Google. It says this about every notebook opened from GitHub. Click **Run anyway** if you are happy to go on. You can read the code first with **Show code**.

**It is free.** It doesn't use AI.

**How it remembers.** Colab forgets everything when you close it. So this notebook gives you a small file called `my-page.txt`. Click the folder on the left and download it. Next time, tick the box **I have an old copy** and choose that file. If you want a helper that remembers by itself, use the [free n8n file](https://github.com/HackrLife/Automations/blob/main/page-watch/free-workflow.json).

```python form Your page
page_from = "Made-up juice menu"  #@param ["Made-up juice menu", "A real page"]
#@markdown Only for **A real page**:
page_name = "My page"  #@param {type:"string"}
address = "https://en.wikipedia.org/wiki/Main_Page"  #@param {type:"string"}
i_have_an_old_copy = False  #@param {type:"boolean"}
```

```python form Check it
import html
import os
import re
import urllib.request

# insert: read_page, fetch_page, find_added, find_gone, write_report, save_page, check_page


PRACTICE = """{{practice}}"""

if page_from == "Made-up juice menu":
    save_page(PRACTICE.strip().split("\n"), "practice.txt")
    print(check_page("Juice stand", ["Juice menu", "Apple juice: 2.50", "Orange juice: 3.50", "Mango juice: 4.00", "Open every day"], "practice.txt"))
else:
    if os.path.exists("my-page.txt"):
        os.remove("my-page.txt")
    if i_have_an_old_copy:
        from google.colab import files
        old_copy = next(iter(files.upload().values())).decode("utf-8-sig").replace("\r", "")
        save_page(old_copy.strip().split("\n"), "my-page.txt")
    try:
        lines = fetch_page(address)
    except Exception:
        raise SystemExit("✋ I could not read that page. Check the address. Some websites do not let helpers read them.")
    print(check_page(page_name, lines, "my-page.txt"))
    print("\nToday's copy is in my-page.txt. To download it, click the folder on the left.")
```
