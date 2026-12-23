# Use case 7: know when a web page changes

[Course home](../COURSE.md) · Back: [Use case 6](../blog-drafts/learn.md)

**[Open this lesson in Colab](https://colab.research.google.com/github/HackrLife/Automations/blob/main/page-watch/learn.ipynb)** and do it there. You press play, and it marks your answers.

**Time:** about an hour · **Cost:** nothing · **Best after:** chapters 5 to 9

| Just want to use it? | |
| --- | --- |
| [Fill-in-the-boxes notebook](https://colab.research.google.com/github/HackrLife/Automations/blob/main/page-watch/run.ipynb) | Type the address of a page and press run. No code |
| [Free n8n file](free-workflow.json) | Paste it into n8n and press run. No logins |

## The story

*This is the business need: who has a problem, and what it costs them.*

Omar sells juice from a small stand.

There is another juice stand across the road. The people there are friendly, and they have a web page with their menu. Last month they made their apple juice cheaper. Omar found out two weeks later, from a customer.

He could look at the page every day. But he forgets. And when he does look, he cannot remember what it said yesterday.

Let's build him a helper with a memory. It will keep a copy of the page. The next day it will look again and compare the two copies. Then it will tell him what is **new** and what is **gone**. 👀

Omar is made up. Lots of people have his problem: a swimmer who needs the pool's opening times, a parent who follows the library page, a film fan who wants to know what is on.

## Copy these three first

Before we ask a computer to do it, you do it. You only need your eyes and a finger.

To see a change, you need two copies of the page: the old one and the new one. Read them line by line.

- **NEW**: the line is only in the new copy
- **GONE**: the line is only in the old copy
- **SAME**: the line is in both, so we say nothing about it

### Example 1: the juice stand

| Yesterday | Today | What happened? |
| --- | --- | --- |
| Juice menu | Juice menu | same |
| Apple juice: 3.00 | Apple juice: 2.50 | the old line is gone, the new line is new |
| Orange juice: 3.50 | Orange juice: 3.50 | same |
| | Mango juice: 4.00 | new |
| Open every day | Open every day | same |

Look at the apple juice. When a price changes, you see it twice. The old line is gone, and the new line is new.

**The report:**

```
Juice stand: something changed
  New: Apple juice: 2.50
  New: Mango juice: 4.00
  Gone: Apple juice: 3.00
```

### Example 2: the pool

| Yesterday | Today | What happened? |
| --- | --- | --- |
| Swimming pool | Swimming pool | same |
| Monday: 9 to 5 | Monday: 9 to 5 | same |
| Tuesday: 9 to 5 | Tuesday: closed | the old line is gone, the new line is new |
| The slide is open | | gone |

**The report:**

```
Pool: something changed
  New: Tuesday: closed
  Gone: Tuesday: 9 to 5
  Gone: The slide is open
```

### Example 3: the library

| Yesterday | Today | What happened? |
| --- | --- | --- |
| Town library | Town library | same |
| Story time: Friday at 10 | Story time: Friday at 10 | same |
| Free for everyone | Free for everyone | same |

**The report:**

```
Library: nothing changed
```

This is a good answer too. If the juice page gave this answer, Omar would not have to read anything.

### What was the same each time?

1. Get the old copy.
2. Get the new copy.
3. Find the lines that are only in the new one.
4. Find the lines that are only in the old one.
5. Write them down.
6. Keep the new copy for tomorrow.

That is all the helper will do. If you can do it with your finger, you can teach a computer to do it.

### Example 4: the cinema, and it's your turn

| Yesterday | Today | What happened? |
| --- | --- | --- |
| Star Cinema | Star Cinema | ______ |
| Space Dogs: 4 pm | Space Dogs: 5 pm | ______ |
| The Lost Hat: 6 pm | The Lost Hat: 6 pm | ______ |
| | Big Rain: 8 pm | ______ |
| Tickets: 8.00 | Tickets: 8.00 | ______ |

Now write the report. Which lines are new? Which lines are gone?

<details>
<summary>See the answer</summary>

| Yesterday | Today | What happened? |
| --- | --- | --- |
| Star Cinema | Star Cinema | same |
| Space Dogs: 4 pm | Space Dogs: 5 pm | the old line is gone, the new line is new |
| The Lost Hat: 6 pm | The Lost Hat: 6 pm | same |
| | Big Rain: 8 pm | new |
| Tickets: 8.00 | Tickets: 8.00 | same |

```
Cinema: something changed
  New: Space Dogs: 5 pm
  New: Big Rain: 8 pm
  Gone: Space Dogs: 4 pm
```
</details>

## What do we want to know?

*This is the problem, made small enough to solve.*

Use the five questions from [chapter 4](../foundations/04-plan-a-pipeline.md).

| Question | Omar's answer |
| --- | --- |
| 1. What goes in? | Two copies of a page: the old one and the new one |
| 2. What do we look for? | Lines that are in one copy and missing from the other |
| 3. What do we add? | A word for each of those lines: `New` or `Gone` |
| 4. What comes out? | One short report |
| 5. When does it run? | Every morning at 7, before he opens the stand |

Say it in one breath: **"Every morning, read the page, compare it with yesterday's copy, and tell Omar what is new and what is gone."**

## Build the data

*This is what the helper will read.*

We need pages. We start with made-up ones, because then we already know the right answer. You worked them out with your finger.

**Run the first cell.** It makes eight small files. There are two for the juice stand, two for the pool, two for the library and two for the cinema. One is yesterday's copy and one is today's.

<!-- setup
import html
import os
import re
import urllib.request

FILES = {
    "juice-yesterday.txt": """Juice menu
Apple juice: 3.00
Orange juice: 3.50
Open every day
""",
    "juice-today.txt": """Juice menu
Apple juice: 2.50
Orange juice: 3.50
Mango juice: 4.00
Open every day
""",
    "pool-yesterday.txt": """Swimming pool
Monday: 9 to 5
Tuesday: 9 to 5
The slide is open
""",
    "pool-today.txt": """Swimming pool
Monday: 9 to 5
Tuesday: closed
""",
    "library-yesterday.txt": """Town library
Story time: Friday at 10
Free for everyone
""",
    "library-today.txt": """Town library
Story time: Friday at 10
Free for everyone
""",
    "cinema-yesterday.txt": """Star Cinema
Space Dogs: 4 pm
The Lost Hat: 6 pm
Tickets: 8.00
""",
    "cinema-today.txt": """Star Cinema
Space Dogs: 5 pm
The Lost Hat: 6 pm
Big Rain: 8 pm
Tickets: 8.00
""",
}
for name, text in FILES.items():
    with open(name, "w", encoding="utf-8") as file:
        file.write(text)

for name in ["juice-memory.txt", "pool-memory.txt", "library-memory.txt", "cinema-memory.txt", "my-page.txt"]:
    if os.path.exists(name):
        os.remove(name)


def check(name, test, hint):
    try:
        right = bool(test())
    except Exception:
        right = False
    print(f"{name}: correct" if right else f"{name}: not yet. {hint}")


def fetch_page(address):
    request = urllib.request.Request(address, headers={"User-Agent": "page-watch/1.0"})
    with urllib.request.urlopen(request, timeout=20) as page:
        text = page.read().decode("utf-8", errors="replace")
    text = re.sub(r"(?is)<(head|script|style|nav|header|footer)\b.*?</\1>", " ", text)
    text = re.sub(r"(?i)</?(br|p|div|li|ul|ol|h[1-6]|tr|section|article)\b[^>]*>", "\n", text)
    text = html.unescape(re.sub("<[^>]+>", " ", text))
    lines = [" ".join(line.split()) for line in text.split("\n")]
    return [line for line in lines if line]


print("Ready:", ", ".join(FILES))
-->

If Colab says it wasn't written by Google, click **Run anyway**. If it says **Too many sessions**, click **Manage sessions** and use the bin beside the old one.

## Set it up

*This is getting your tools out of the drawer.*

This tool reads a file and gives you a list. Each line of the page is one thing on the list. Run the cell.

```python
def read_page(name):
    with open(name, encoding="utf-8-sig") as file:
        return file.read().strip().split("\n")
```

`.strip()` tidies away empty space at the start and the end. `"\n"` is how a computer writes "start a new line". So `.split("\n")` cuts the page into lines.

## Write the commands

*This is telling the computer what to do, one small step at a time.*

### Step 1: read a copy

Read both copies of each page. `len` counts how many lines there are.

```python
# 1. juice
juice_old = read_page("juice-yesterday.txt")
juice_new = read_page("juice-today.txt")
print("Juice:", len(juice_old), "lines yesterday,", len(juice_new), "lines today")

# 2. pool
pool_old = read_page("pool-yesterday.txt")
pool_new = read_page("pool-today.txt")
print("Pool:", len(pool_old), "lines yesterday,", len(pool_new), "lines today")

# 3. library
library_old = read_page("library-yesterday.txt")
library_new = read_page("library-today.txt")
print("Library:", len(library_old), "lines yesterday,", len(library_new), "lines today")
```

```text
Juice: 4 lines yesterday, 5 lines today
Pool: 4 lines yesterday, 3 lines today
Library: 3 lines yesterday, 3 lines today
```

**Now you try.** Read the two cinema files. Call them `cinema_old` and `cinema_new`.

```python exercise
cinema_old = ...
cinema_new = ...
```

<!-- check
check("Step 1", lambda: len(cinema_old) == 4 and len(cinema_new) == 5 and "Big Rain: 8 pm" in cinema_new, 'Write read_page("cinema-yesterday.txt") for the old one and read_page("cinema-today.txt") for the new one')
-->

<details>
<summary>See the answer</summary>

```python solution
cinema_old = read_page("cinema-yesterday.txt")
cinema_new = read_page("cinema-today.txt")
```
</details>

### Step 2: is it in the list?

You put your finger on a line and looked for it in the other copy. The computer can do that too.

`in` asks "is this on the list?" `not in` asks "is this missing from the list?" The answer is `True` for yes, or `False` for no.

```python
# 1. juice
print("Apple juice: 2.50" in juice_old)

# 2. pool
print("Tuesday: closed" not in pool_old)

# 3. library
print("Free for everyone" in library_new)
```

```text
False
True
True
```

The first answer is `False`. Yesterday's juice page did not have that price. The second is `True`, because that line was missing from yesterday's pool page. The third is `True`, because the line is still there today.

The whole line has to match. `Apple juice: 3.00` and `Apple juice: 2.50` are two different lines to the computer.

**Now you try.** Is `Big Rain: 8 pm` missing from yesterday's cinema page? Use `not in`, and store the answer as `is_new`.

```python exercise
is_new = ...
```

<!-- check
check("Step 2", lambda: is_new is True, 'Write "Big Rain: 8 pm" not in cinema_old')
-->

<details>
<summary>See the answer</summary>

```python solution
is_new = "Big Rain: 8 pm" not in cinema_old
```
</details>

### Step 3: find what is new and what is gone

Now ask that question about every line, one at a time.

```python
# 1. juice: what is new?
for line in juice_new:
    if line not in juice_old:
        print("New:", line)

# 2. pool: what is gone?
for line in pool_old:
    if line not in pool_new:
        print("Gone:", line)

# 3. library: what is new?
for line in library_new:
    if line not in library_old:
        print("New:", line)
```

```text
New: Apple juice: 2.50
New: Mango juice: 4.00
Gone: Tuesday: 9 to 5
Gone: The slide is open
```

The library printed nothing, because nothing on it is new.

Let's make two tools, so that we don't have to write this again. The first one finds new lines.

```python
def find_added(old, new):
    added = []
    for line in new:
        if line not in old:
            added.append(line)
    return added
```

It starts with an empty list. It looks at each line in the new copy. If the line is missing from the old copy, it goes on the list.

The second one finds lines that are gone.

```python
def find_gone(old, new):
    gone = []
    for line in old:
        if line not in new:
            gone.append(line)
    return gone
```

Look at them closely. They are the same tool, turned round. The first walks through the new copy and checks the old one. The second walks through the old copy and checks the new one.

Use them on all three. Do they match your finger?

```python
# 1. juice
print("Juice, new:", find_added(juice_old, juice_new))
print("Juice, gone:", find_gone(juice_old, juice_new))

# 2. pool
print("Pool, new:", find_added(pool_old, pool_new))
print("Pool, gone:", find_gone(pool_old, pool_new))

# 3. library
print("Library, new:", find_added(library_old, library_new))
print("Library, gone:", find_gone(library_old, library_new))
```

```text
Juice, new: ['Apple juice: 2.50', 'Mango juice: 4.00']
Juice, gone: ['Apple juice: 3.00']
Pool, new: ['Tuesday: closed']
Pool, gone: ['Tuesday: 9 to 5', 'The slide is open']
Library, new: []
Library, gone: []
```

`[]` is an empty list. It means "I found nothing".

**Now you try.** Find what is new and what is gone at the cinema. Call them `cinema_added` and `cinema_gone`.

```python exercise
cinema_added = ...
cinema_gone = ...
```

<!-- check
check("Step 3", lambda: cinema_added == ["Space Dogs: 5 pm", "Big Rain: 8 pm"] and cinema_gone == ["Space Dogs: 4 pm"], "Write find_added(cinema_old, cinema_new) and find_gone(cinema_old, cinema_new)")
-->

<details>
<summary>See the answer</summary>

```python solution
cinema_added = find_added(cinema_old, cinema_new)
cinema_gone = find_gone(cinema_old, cinema_new)
```
</details>

### Step 4: write the report

A list with brackets is hard to read. Omar wants each change on its own row. `"\n".join` takes a list and puts each thing on its own row.

```python
# 1. juice
print("\n".join(["New: Mango juice: 4.00", "Gone: Apple juice: 3.00"]))

# 2. pool
print("\n".join(["New: Tuesday: closed", "Gone: The slide is open"]))

# 3. library
print("\n".join(["Story time: Friday at 10", "Free for everyone"]))
```

```text
New: Mango juice: 4.00
Gone: Apple juice: 3.00
New: Tuesday: closed
Gone: The slide is open
Story time: Friday at 10
Free for everyone
```

Now the tool that writes the whole report:

```python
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
```

Here is what it does:

1. It finds what is new and what is gone.
2. If both lists are empty, it says that nothing changed, and stops.
3. If not, it writes a first line, then the new lines, then the gone lines.

```python
# 1. juice
print(write_report("Juice stand", juice_old, juice_new))

# 2. pool
print(write_report("Pool", pool_old, pool_new))

# 3. library
print(write_report("Library", library_old, library_new))
```

```text
Juice stand: something changed
  New: Apple juice: 2.50
  New: Mango juice: 4.00
  Gone: Apple juice: 3.00
Pool: something changed
  New: Tuesday: closed
  Gone: Tuesday: 9 to 5
  Gone: The slide is open
Library: nothing changed
```

**Now you try.** Write the report for the cinema. Use the name `Cinema`, and store the report as `cinema_message`.

```python exercise
cinema_message = ...
```

<!-- check
check("Step 4", lambda: cinema_message == "Cinema: something changed\n  New: Space Dogs: 5 pm\n  New: Big Rain: 8 pm\n  Gone: Space Dogs: 4 pm", 'Write write_report("Cinema", cinema_old, cinema_new)')
-->

<details>
<summary>See the answer</summary>

```python solution
cinema_message = write_report("Cinema", cinema_old, cinema_new)
```
</details>

### Step 5: give it a memory

So far we gave the helper both copies. In real life it only sees today's page. It has to remember yesterday's by itself.

So it will keep a copy in a file. That file is its memory.

First it needs to know if it has a memory yet. `os.path.exists` asks "is there a file with this name?"

```python
# 1. juice
print(os.path.exists("juice-memory.txt"))

# 2. pool
print(os.path.exists("pool-memory.txt"))

# 3. library
print(os.path.exists("library-memory.txt"))
```

```text
False
False
False
```

All three say `False`. The helper has not looked at anything yet, so it has nothing to remember.

This tool saves a copy:

```python
def save_page(lines, name):
    with open(name, "w", encoding="utf-8") as file:
        file.write("\n".join(lines) + "\n")
```

And this tool uses the memory:

```python
def check_page(page_name, new, memory):
    if len(new) == 0:
        return f"{page_name}: the page came back empty, so I kept the old copy"
    if not os.path.exists(memory):
        save_page(new, memory)
        return f"{page_name}: first look, nothing to compare yet"
    old = read_page(memory)
    save_page(new, memory)
    return write_report(page_name, old, new)
```

Read it from top to bottom:

1. **Is the page empty?** Keep the old copy and stop. One bad day should not wipe the memory.
2. **Is there no memory yet?** Save this copy, and say that it is the first look.
3. **Is there a memory?** Read the old copy. Save the new one for next time. Then compare the two.

Now let's pretend that two days go by. For each page, the first line is yesterday and the second line is today.

```python
# 1. juice
print(check_page("Juice stand", juice_old, "juice-memory.txt"))
print(check_page("Juice stand", juice_new, "juice-memory.txt"))

# 2. pool
print(check_page("Pool", pool_old, "pool-memory.txt"))
print(check_page("Pool", pool_new, "pool-memory.txt"))

# 3. library
print(check_page("Library", library_old, "library-memory.txt"))
print(check_page("Library", library_new, "library-memory.txt"))
```

```text
Juice stand: first look, nothing to compare yet
Juice stand: something changed
  New: Apple juice: 2.50
  New: Mango juice: 4.00
  Gone: Apple juice: 3.00
Pool: first look, nothing to compare yet
Pool: something changed
  New: Tuesday: closed
  Gone: Tuesday: 9 to 5
  Gone: The slide is open
Library: first look, nothing to compare yet
Library: nothing changed
```

We only gave it one copy at a time. It remembered the other one by itself.

If you run that cell again, you won't see "first look", because now it has a memory. To start fresh, run the first cell of the lesson again, and then this one.

What if the page comes back empty? `[]` is a page with no lines.

```python
print(check_page("Juice stand", [], "juice-memory.txt"))
```

```text
Juice stand: the page came back empty, so I kept the old copy
```

**Now you try.** Do two days for the cinema, with the memory file `cinema-memory.txt`. Give it `cinema_old` first and `cinema_new` second. Call the answers `cinema_first` and `cinema_second`.

```python exercise
cinema_first = ...
cinema_second = ...
```

<!-- check
check("Step 5", lambda: cinema_second == "Cinema: something changed\n  New: Space Dogs: 5 pm\n  New: Big Rain: 8 pm\n  Gone: Space Dogs: 4 pm" and read_page("cinema-memory.txt") == cinema_new, 'Write check_page("Cinema", cinema_old, "cinema-memory.txt"), then the same again with cinema_new')
-->

<details>
<summary>See the answer</summary>

```python solution
cinema_first = check_page("Cinema", cinema_old, "cinema-memory.txt")
cinema_second = check_page("Cinema", cinema_new, "cinema-memory.txt")
```
</details>

## Run it

*This is putting the steps together and pressing go.*

### The whole helper

Read the old copy, read the new copy, write the report. Three lines.

```python
# 1. juice
old = read_page("juice-yesterday.txt")
new = read_page("juice-today.txt")
print(write_report("Juice stand", old, new))

# 2. pool
old = read_page("pool-yesterday.txt")
new = read_page("pool-today.txt")
print(write_report("Pool", old, new))

# 3. library
old = read_page("library-yesterday.txt")
new = read_page("library-today.txt")
print(write_report("Library", old, new))
```

```text
Juice stand: something changed
  New: Apple juice: 2.50
  New: Mango juice: 4.00
  Gone: Apple juice: 3.00
Pool: something changed
  New: Tuesday: closed
  Gone: Tuesday: 9 to 5
  Gone: The slide is open
Library: nothing changed
```

**Now you try.** Do all three lines for the cinema. Call the last one `cinema_report`.

```python exercise
cinema_report = ...
```

<!-- check
check("The whole helper", lambda: cinema_report == "Cinema: something changed\n  New: Space Dogs: 5 pm\n  New: Big Rain: 8 pm\n  Gone: Space Dogs: 4 pm", 'Read "cinema-yesterday.txt" as old and "cinema-today.txt" as new, then cinema_report = write_report("Cinema", old, new)')
-->

<details>
<summary>See the answer</summary>

```python solution
old = read_page("cinema-yesterday.txt")
new = read_page("cinema-today.txt")
cinema_report = write_report("Cinema", old, new)
```
</details>

### Now with a real page

So far the pages were made up. Now let's read a real one from the internet.

The first cell made a tool ready for you, called `fetch_page`. It gets a web page and keeps only the words. You don't have to understand the inside of it.

We will use the front page of Wikipedia, because it changes most days.

```python live
lines = fetch_page("https://en.wikipedia.org/wiki/Main_Page")
print(len(lines), "lines")
print(check_page("Wikipedia", lines, "my-page.txt"))
```

The first time, it says that this is the first look. Run the cell again. It will most likely say that nothing changed, because you looked again so soon.

**To compare with tomorrow, keep the memory safe.** Colab throws its files away when you close it. There are two things you can do:

1. **Download the file.** Click the folder on the left of Colab, find `my-page.txt` and download it. Tomorrow, run the first cell and the cells that make the tools. Then upload your file, and run the Wikipedia cell. Upload it after the first cell, because the first cell clears away old copies.
2. **Use the n8n version below.** It remembers by itself.

**Be polite.** Once a day is enough. Some websites do not allow helpers, so check their rules first.

### Is that enough to trust?

The helper is good at one thing. It tells you which lines are different. It cannot tell you if a change matters to you.

There are also things it cannot see:

- **Pictures.** It keeps only the words. If a price is inside a picture, the helper will miss it.
- **Things that come and go.** It looks once a day. If a line appears after one look and goes away before the next, the helper never sees it.
- **Words that arrive late.** Some pages fill in their words after they open. The helper may miss those.

So try it on your page first. Look at the page yourself, and check that the words you care about are in `lines`.

**Read the lines before you act.** The words "something changed" are only a reason to look.

### When the helper gets it wrong

The helper only asks if a line is there. It doesn't understand the line. These three fool it:

```python
# 1. a line that is different every day
print(write_report("Visitors", ["Juice menu", "You are visitor 105"], ["Juice menu", "You are visitor 106"]))

# 2. a tiny change that means the same
print(write_report("Juice stand", ["Open every day"], ["Open every day!"]))

# 3. two lines that swap places
print(write_report("Pool", ["Monday: 9 to 5", "Tuesday: closed"], ["Tuesday: closed", "Monday: 9 to 5"]))
```

```text
Visitors: something changed
  New: You are visitor 106
  Gone: You are visitor 105
Juice stand: something changed
  New: Open every day!
  Gone: Open every day
Pool: nothing changed
```

Here is what a person should do about each one:

1. **The visitor number.** It says that something changed, but nothing important did. Read the lines, see that it is only the counter, and carry on with your day.
2. **The little `!`.** It counts as a change, but the stand is still open every day. Read the old line and the new line together, and ask "does this mean something different?"
3. **The swap.** It says that nothing changed, because both lines are still there. If the order matters to you, as in a top ten list, open the page and look for yourself.

Omar should never change his prices because of the word "changed" alone. He should read the lines first, and then open the page.

## Wire up the boxes

*This is the same helper in n8n, so that it can run while you sleep.*

You have done the hard part. In n8n somebody has already joined the boxes, and you only paste them.

1. Open the JSON below and press the copy button in its corner. In Colab, open [the file on GitHub](free-workflow.json) and use the copy button there.
2. In n8n, make a new workflow. Click the empty space and paste with **Ctrl and V**, or **Cmd and V** on a Mac.
3. This file has two starts. Use the small arrow beside the run button to choose **Click to run**. Then press run.

<details>
<summary><b>Show the n8n file to copy</b></summary>

<!-- insert file: free-workflow.json -->
```json
{
  "name": "Watch a web page for changes for free, with no accounts",
  "nodes": [
    {
      "name": "Click to run",
      "type": "n8n-nodes-base.manualTrigger",
      "typeVersion": 1,
      "position": [
        0,
        0
      ],
      "parameters": {}
    },
    {
      "name": "Every morning at 7",
      "type": "n8n-nodes-base.scheduleTrigger",
      "typeVersion": 1.3,
      "position": [
        0,
        200
      ],
      "parameters": {
        "rule": {
          "interval": [
            {
              "field": "days",
              "daysInterval": 1,
              "triggerAtHour": 7,
              "triggerAtMinute": 0
            }
          ]
        }
      }
    },
    {
      "name": "Change your settings here",
      "type": "n8n-nodes-base.set",
      "typeVersion": 3.4,
      "position": [
        220,
        100
      ],
      "parameters": {
        "mode": "manual",
        "includeOtherFields": false,
        "assignments": {
          "assignments": [
            {
              "id": "page_name",
              "name": "page_name",
              "value": "Juice stand",
              "type": "string"
            },
            {
              "id": "address",
              "name": "address",
              "value": "https://raw.githubusercontent.com/HackrLife/Automations/main/page-watch/sample/juice-yesterday.html",
              "type": "string"
            }
          ]
        },
        "options": {}
      }
    },
    {
      "name": "Make a memory",
      "type": "n8n-nodes-base.dataTable",
      "typeVersion": 1.1,
      "position": [
        440,
        100
      ],
      "parameters": {
        "resource": "table",
        "operation": "create",
        "tableName": "page_watch_memory",
        "columns": {
          "column": [
            {
              "name": "page_name",
              "type": "string"
            },
            {
              "name": "copy",
              "type": "string"
            }
          ]
        },
        "options": {
          "createIfNotExists": true
        }
      }
    },
    {
      "name": "Read the page",
      "type": "n8n-nodes-base.httpRequest",
      "typeVersion": 4.4,
      "position": [
        660,
        100
      ],
      "parameters": {
        "method": "GET",
        "url": "={{ $('Change your settings here').first().json.address }}",
        "options": {
          "timeout": 20000,
          "response": {
            "response": {
              "responseFormat": "text",
              "outputPropertyName": "page"
            }
          }
        }
      }
    },
    {
      "name": "Look up the old copy",
      "type": "n8n-nodes-base.dataTable",
      "typeVersion": 1.1,
      "position": [
        880,
        100
      ],
      "parameters": {
        "resource": "row",
        "operation": "get",
        "dataTableId": {
          "__rl": true,
          "mode": "name",
          "value": "page_watch_memory"
        },
        "matchType": "allConditions",
        "filters": {
          "conditions": [
            {
              "keyName": "page_name",
              "condition": "eq",
              "keyValue": "={{ $('Change your settings here').first().json.page_name }}"
            }
          ]
        },
        "limit": 1
      },
      "alwaysOutputData": true
    },
    {
      "name": "Write my report",
      "type": "n8n-nodes-base.code",
      "typeVersion": 2,
      "position": [
        1100,
        100
      ],
      "parameters": {
        "jsCode": "// Turn the page into lines, then compare it with the old copy\nconst name = $('Change your settings here').first().json.page_name;\nconst lines = $('Read the page').first().json.page\n  .replace(/<(head|script|style|nav|header|footer)\\b[\\s\\S]*?<\\/\\1>/gi, ' ')\n  .replace(/<\\/?(br|p|div|li|ul|ol|h[1-6]|tr|section|article)\\b[^>]*>/gi, '\\n')\n  .replace(/<[^>]+>/g, ' ')\n  .replace(/&nbsp;/g, ' ').replace(/&amp;/g, '&').replace(/&#39;|&rsquo;/g, \"'\").replace(/&quot;/g, '\"')\n  .split('\\n').map(line => line.replace(/\\s+/g, ' ').trim()).filter(Boolean);\nconst saved = $input.first().json.copy || '';\nconst old = saved.split('\\n');\nlet report;\nif (lines.length === 0) report = name + ': the page came back empty, so I kept the old copy';\nelse if (!saved) report = name + ': first look, nothing to compare yet';\nelse {\n  const added = lines.filter(line => !old.includes(line)).map(line => '  New: ' + line);\n  const gone = old.filter(line => !lines.includes(line)).map(line => '  Gone: ' + line);\n  report = added.length + gone.length === 0\n    ? name + ': nothing changed'\n    : [name + ': something changed', ...added, ...gone].join('\\n');\n}\nreturn [{ json: { page_name: name, report, copy: lines.length ? lines.join('\\n') : saved } }];"
      }
    },
    {
      "name": "Remember today's copy",
      "type": "n8n-nodes-base.dataTable",
      "typeVersion": 1.1,
      "position": [
        1320,
        100
      ],
      "parameters": {
        "resource": "row",
        "operation": "upsert",
        "dataTableId": {
          "__rl": true,
          "mode": "name",
          "value": "page_watch_memory"
        },
        "matchType": "allConditions",
        "filters": {
          "conditions": [
            {
              "keyName": "page_name",
              "condition": "eq",
              "keyValue": "={{ $('Change your settings here').first().json.page_name }}"
            }
          ]
        },
        "columns": {
          "mappingMode": "defineBelow",
          "value": {
            "page_name": "={{ $json.page_name }}",
            "copy": "={{ $json.copy }}"
          },
          "matchingColumns": [],
          "schema": [
            {
              "id": "page_name",
              "displayName": "page_name",
              "required": false,
              "defaultMatch": false,
              "display": true,
              "type": "string",
              "canBeUsedToMatch": true
            },
            {
              "id": "copy",
              "displayName": "copy",
              "required": false,
              "defaultMatch": false,
              "display": true,
              "type": "string",
              "canBeUsedToMatch": true
            }
          ]
        },
        "options": {}
      }
    },
    {
      "name": "Read me",
      "type": "n8n-nodes-base.stickyNote",
      "typeVersion": 1,
      "position": [
        -20,
        -260
      ],
      "parameters": {
        "width": 560,
        "height": 220,
        "content": "## Free to run\nNo accounts, no keys, no AI. It keeps its memory in a small table inside your own n8n.\n\n1. Press run. **Write my report** says it is the first look.\n2. Open **Change your settings here** and change `yesterday` to `today` in the address.\n3. Press run again and read the report."
      }
    }
  ],
  "connections": {
    "Click to run": {
      "main": [
        [
          {
            "node": "Change your settings here",
            "type": "main",
            "index": 0
          }
        ]
      ]
    },
    "Every morning at 7": {
      "main": [
        [
          {
            "node": "Change your settings here",
            "type": "main",
            "index": 0
          }
        ]
      ]
    },
    "Change your settings here": {
      "main": [
        [
          {
            "node": "Make a memory",
            "type": "main",
            "index": 0
          }
        ]
      ]
    },
    "Make a memory": {
      "main": [
        [
          {
            "node": "Read the page",
            "type": "main",
            "index": 0
          }
        ]
      ]
    },
    "Read the page": {
      "main": [
        [
          {
            "node": "Look up the old copy",
            "type": "main",
            "index": 0
          }
        ]
      ]
    },
    "Look up the old copy": {
      "main": [
        [
          {
            "node": "Write my report",
            "type": "main",
            "index": 0
          }
        ]
      ]
    },
    "Write my report": {
      "main": [
        [
          {
            "node": "Remember today's copy",
            "type": "main",
            "index": 0
          }
        ]
      ]
    }
  },
  "settings": {
    "executionOrder": "v1"
  }
}
```
<!-- end -->
</details>

There are 8 boxes. You already know what most of them do:

| Box in n8n | What it does | Your step |
| --- | --- | --- |
| Click to run | Starts the helper when you ask | You, pressing play |
| Every morning at 7 | Starts the helper by itself | Question 5 of the plan |
| Change your settings here | Holds the page name and the address | The name and address you typed |
| Make a memory | Makes a small table called `page_watch_memory` inside your own n8n. If it is already there, it uses it again | Step 5, the memory file |
| Read the page | Gets today's page | `fetch_page` |
| Look up the old copy | Finds the copy from last time | Step 5, read the memory |
| Write my report | Compares the two copies and says what is new and gone | Steps 2 to 4 |
| Remember today's copy | Keeps today's page for next time | Step 5, `save_page` |

It arrives set to Omar's juice stand. The practice pages are made-up web pages that we keep in this course. **Run it three times** and watch the memory work.

**First run.** Change nothing. The address is this one:

```
https://raw.githubusercontent.com/HackrLife/Automations/main/page-watch/sample/juice-yesterday.html
```

Run it and open **Write my report**. It says `Juice stand: first look, nothing to compare yet`.

**Second run.** Open **Change your settings here**. In the address, change `yesterday` to `today`, so that it looks like this:

```
https://raw.githubusercontent.com/HackrLife/Automations/main/page-watch/sample/juice-today.html
```

Run it again. Now the report shows the two new lines and the one that is gone.

**Third run.** Change nothing and run it again. It says that nothing changed.

Every box gives 1 item each time. So look at the words in the report, and don't worry about the numbers.

**Try another page.** Open **Change your settings here** and change these. Run it once with the first address, and once with the second:

| Setting | First run | Second run |
| --- | --- | --- |
| page_name | Pool | Pool |
| the end of the address | pool-yesterday.html | pool-today.html |

The start of the address stays the same. There are library and cinema pages too.

**Why the name matters.** The memory is kept under the page name. If two pages share one name, the helper will compare the pool with the juice stand. Give each page its own `page_name`.

**Watch a real page.** Put in its address and a new `page_name`. Run it once, so that it has a first copy. Then switch the workflow on. The timer is already there, and it is set to 7 each morning. [Chapter 10](../foundations/10-n8n-run-it-by-itself.md) shows you how to switch a workflow on.

To read the report each morning, open the **Executions** list in n8n. Or add an email box at the end.

**The full version.** The [bigger n8n file](workflow.json) watches many pages each morning. It asks Google Gemini to say in plain words what changed. Then it sends one email with Gmail, but only on days when something changed. It keeps its copies in an n8n table that you make once. You need logins for Gemini and Gmail.

AI can skip the small changes that do not matter. It can also skip one that does. So open the page before you change your own prices.

Start with the free one, and see if it is enough for you.

## Practice

**1. Juice.** How many lines are new on the juice page? Let the computer count them, and store the number in `how_many`.

```python exercise
how_many = ...
```

<!-- check
check("Question 1", lambda: how_many == 2, "Put len( ) around find_added(juice_old, juice_new)")
-->

<details>
<summary>See the answer</summary>

```python solution
how_many = len(find_added(juice_old, juice_new))
```
</details>

**2. Pool.** Make a list called `same` with every line that is in both pool copies. Keep them in the order of today's page.

```python exercise
same = []
# go through pool_new. If the line is also in pool_old, add it to same
```

<!-- check
check("Question 2", lambda: same == ["Swimming pool", "Monday: 9 to 5"], "for line in pool_new: then if line in pool_old: then same.append(line)")
-->

<details>
<summary>See the answer</summary>

```python solution
same = []
for line in pool_new:
    if line in pool_old:
        same.append(line)
```
</details>

**3. Cinema.** What happens if you mix up the copies? Write the cinema report the wrong way round, with today first and yesterday second. Use the name `Cinema`, and store the report in `backwards`.

```python exercise
backwards = ...
```

<!-- check
check("Question 3", lambda: backwards == "Cinema: something changed\n  New: Space Dogs: 4 pm\n  Gone: Space Dogs: 5 pm\n  Gone: Big Rain: 8 pm", 'Write write_report("Cinema", cinema_new, cinema_old)')
-->

<details>
<summary>See the answer</summary>

```python solution
backwards = write_report("Cinema", cinema_new, cinema_old)
```

The report now says that `Big Rain: 8 pm` is gone, when really it has just arrived. A film fan would stay at home and miss it. The order matters: the old copy goes first, and the new copy goes second.
</details>

## Test yourself

<details>
<summary>1. What does the helper do, in one sentence?</summary>

It compares today's copy of a page with the last copy, and tells you which lines are new and which are gone.
</details>

<details>
<summary>2. Why do you need two copies to see a change?</summary>

One copy only tells you what the page says now. You need the old one to know what is different.
</details>

<details>
<summary>3. A price changes from 3.00 to 2.50. Why do you see two lines in the report?</summary>

The line with the old price is gone, and the line with the new price is new.
</details>

<details>
<summary>4. What does <code>"Mango juice: 4.00" in juice_old</code> give you?</summary>

`False`. Mango juice was not on yesterday's page.
</details>

<details>
<summary>5. What does the helper say the very first time it looks at a page? Why?</summary>

It says that it is the first look, and there is nothing to compare yet. It has no old copy.
</details>

<details>
<summary>6. The page comes back empty one day. What does the helper do?</summary>

It keeps the old copy and tells you so. If it saved the empty page, it would lose its memory.
</details>

<details>
<summary>7. What would go wrong if <code>check_page</code> never saved the new copy after the first look?</summary>

It would compare with the very first copy every time. It would tell you about the same old change again and again.
</details>

<details>
<summary>8. Two lines on the page swap places. What does the report say?</summary>

It says that nothing changed. The helper only asks if each line is there. It doesn't look at the order.
</details>

<details>
<summary>9. The report says "something changed". Should Omar change his prices straight away?</summary>

No. He should read the lines first, and then open the page. It might only be a visitor number or a little `!`.
</details>

## Practice work

**Watch one page that you care about.**

1. Pick one web page that you look at often. Check that its rules allow helpers.
2. Open the [fill-in-the-boxes notebook](https://colab.research.google.com/github/HackrLife/Automations/blob/main/page-watch/run.ipynb). Type in the address of your page and run it.
3. Download the small file that it makes. That is your old copy, so keep it safe.
4. Tomorrow, open the notebook again. Give it your old copy and run it.
5. Read the report. Then open the page, and check that the report is right.
6. Write down what changed. Then write down: "Did this matter to me?"

**You have done it well if** you have a report from two different days, and you can say if the change mattered to you. "Nothing changed" is a good report too.

## You built this

You can now make a helper that remembers a web page and tells somebody what is new and what is gone. Here is where to go next:

- **Use it:** [the notebook with boxes](https://colab.research.google.com/github/HackrLife/Automations/blob/main/page-watch/run.ipynb), or [the free n8n file](free-workflow.json)
- **Go deeper:** [the full tutorial](https://www.hackrlife.com/p/competitor-page-watch-openai-n8n) shows you the bigger version, which watches many pages and sends one email
- **Next use case:** invoice-chaser, a helper that reminds people who have not paid (coming)
