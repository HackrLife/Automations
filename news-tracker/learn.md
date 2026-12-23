# Use case 1: keep an eye on the news

[Course home](../COURSE.md) · Back: [Final test of the foundations](../foundations/final-test.md)

**[Open this lesson in Colab](https://colab.research.google.com/github/HackrLife/Automations/blob/main/news-tracker/learn.ipynb)** and do it there. You press play, and it marks your answers.

**Time:** about an hour · **Cost:** nothing · **Best after:** chapters 5 to 8

| Just want to use it? | |
| --- | --- |
| [Fill-in-the-boxes notebook](https://colab.research.google.com/github/HackrLife/Automations/blob/main/news-tracker/run.ipynb) | Type your topic and press run. No code |
| [Free n8n file](free-workflow.json) | Paste it into n8n and press run. No logins |

## The story

*This is the business need: who has a problem, and what it costs them.*

Maya has a small cafe. Every Monday she buys coffee beans.

If beans will cost **more** next week, she wants to buy lots today. If they will cost **less**, she wants to wait.

The news often gives a clue. But Maya makes 200 coffees a day. She has no time to read the news, so some weeks she pays too much.

Let's build her a helper. It will read the headlines, and ring a bell when prices look like they are going up. 🔔

Maya is made up. Lots of people have her problem: a driver who watches petrol, a family waiting to book flights, a shop that sells chocolate.

## Copy these three first

Before we ask a computer to do it, you do it. You only need your thumbs.

Read each headline and look for a word that tells you about the price.

- 👍 The price is going **up**
- 👎 The price is going **down**
- ✋ It doesn't say

### Example 1: coffee

| Headline | Word that tells you | Thumb |
| --- | --- | --- |
| Coffee prices jump after dry weather | jump | 👍 up |
| Bean shortage worries cafes | shortage | 👍 up |
| New coffee shop opens in town | none | ✋ flat |
| Coffee costs rise again | rise | 👍 up |
| Big harvest means cheaper beans | cheaper | 👎 down |
| Farmers expect higher prices | higher | 👍 up |

**Count:** 4 up, 1 down. Mostly up. **Ring the bell!** 🔔

### Example 2: petrol

| Headline | Word that tells you | Thumb |
| --- | --- | --- |
| Petrol prices fall for a third week | fall | 👎 down |
| Oil costs drop | drop | 👎 down |
| Drivers enjoy cheaper petrol | cheaper | 👎 down |
| New petrol station opens | none | ✋ flat |
| Petrol prices jump before holiday | jump | 👍 up |
| Oil prices lower this month | lower | 👎 down |

**Count:** 1 up, 4 down. Mostly down. No bell.

### Example 3: flights

| Headline | Word that tells you | Thumb |
| --- | --- | --- |
| Flight prices rise for summer | rise | 👍 up |
| Airline adds a new route | none | ✋ flat |
| Winter fares fall | fall | 👎 down |
| Tickets cheaper on Tuesdays | cheaper | 👎 down |
| Airport parking costs jump | jump | 👍 up |
| Pilot wins award | none | ✋ flat |

**Count:** 2 up, 2 down. Nobody knows. No bell.

### What was the same each time?

1. Look at one headline.
2. Find a clue word.
3. Give it a thumb.
4. Do the next one.
5. Count the thumbs and decide.

That is all the helper will do. If you can do it with your thumbs, you can teach a computer to do it.

### Example 4: chocolate, and it's your turn

| Headline | Word that tells you | Thumb |
| --- | --- | --- |
| Cocoa shortage hits chocolate makers | ______ | ______ |
| Chocolate prices rise | ______ | ______ |
| Chef makes giant chocolate egg | ______ | ______ |
| Cocoa costs jump | ______ | ______ |
| Chocolate festival this weekend | ______ | ______ |
| Easter eggs cheaper this year | ______ | ______ |

How many up? How many down? Does the bell ring?

<details>
<summary>See the answer</summary>

| Headline | Word that tells you | Thumb |
| --- | --- | --- |
| Cocoa shortage hits chocolate makers | shortage | 👍 up |
| Chocolate prices rise | rise | 👍 up |
| Chef makes giant chocolate egg | none | ✋ flat |
| Cocoa costs jump | jump | 👍 up |
| Chocolate festival this weekend | none | ✋ flat |
| Easter eggs cheaper this year | cheaper | 👎 down |

3 up, 1 down. Mostly up, so ring the bell. 🔔
</details>

## What do we want to know?

*This is the problem, made small enough to solve.*

Use the five questions from [chapter 4](../foundations/04-plan-a-pipeline.md).

| Question | Maya's answer |
| --- | --- |
| 1. What goes in? | Headlines. One row is one headline |
| 2. What do we look for? | Clue words, such as `jump` and `fall` |
| 3. What do we add? | A score from 1 to 10 |
| 4. What comes out? | One short message |
| 5. When does it run? | Every Monday at 7, before she orders |

Say it in one breath: **"Every Monday, read the coffee headlines and tell Maya if prices look like they are going up."**

## Build the data

*This is what the helper will read.*

We need headlines. We start with made-up ones, because then we already know the right answer. You worked them out with your thumbs.

**Run the first cell.** It makes four small files: coffee, petrol, flights and chocolate.

<!-- setup
FILES = {
    "coffee.csv": """headline
Coffee prices jump after dry weather
Bean shortage worries cafes
New coffee shop opens in town
Coffee costs rise again
Big harvest means cheaper beans
Farmers expect higher prices
""",
    "petrol.csv": """headline
Petrol prices fall for a third week
Oil costs drop
Drivers enjoy cheaper petrol
New petrol station opens
Petrol prices jump before holiday
Oil prices lower this month
""",
    "flights.csv": """headline
Flight prices rise for summer
Airline adds a new route
Winter fares fall
Tickets cheaper on Tuesdays
Airport parking costs jump
Pilot wins award
""",
    "chocolate.csv": """headline
Cocoa shortage hits chocolate makers
Chocolate prices rise
Chef makes giant chocolate egg
Cocoa costs jump
Chocolate festival this weekend
Easter eggs cheaper this year
""",
}
for name, text in FILES.items():
    with open(name, "w") as file:
        file.write(text)


def check(name, test, hint):
    try:
        right = bool(test())
    except Exception:
        right = False
    print(f"{name}: correct" if right else f"{name}: not yet. {hint}")


print("Ready:", ", ".join(FILES))
-->

If Colab says it wasn't written by Google, click **Run anyway**. If it says **Too many sessions**, click **Manage sessions** and use the bin beside the old one.

## Set it up

*This is getting your tools out of the drawer.*

You know this tool from chapter 7. It reads a file. Run the cell.

```python
import csv


def read_file(name):
    with open(name, encoding="utf-8-sig") as file:
        return list(csv.DictReader(file))
```

Now give the computer your clue words. It doesn't know what `jump` means until you tell it.

```python
up_words = ["up", "rise", "rises", "jump", "jumps", "higher", "shortage"]
down_words = ["down", "fall", "falls", "drop", "drops", "lower", "cheaper"]
print(len(up_words), "up words and", len(down_words), "down words")
```

```text
7 up words and 7 down words
```

## Write the commands

*This is telling the computer what to do, one small step at a time.*

### Step 1: read the headlines

```python
# 1. coffee
coffee = read_file("coffee.csv")
print(coffee[0]["headline"])

# 2. petrol
petrol = read_file("petrol.csv")
print(petrol[0]["headline"])

# 3. flights
flights = read_file("flights.csv")
print(flights[0]["headline"])
```

```text
Coffee prices jump after dry weather
Petrol prices fall for a third week
Flight prices rise for summer
```

**Now you try.** Read `chocolate.csv` and call it `chocolate`.

```python exercise
chocolate = ...
```

<!-- check
check("Step 1", lambda: len(chocolate) == 6 and "Cocoa" in chocolate[0]["headline"], 'Write read_file("chocolate.csv")')
-->

<details>
<summary>See the answer</summary>

```python solution
chocolate = read_file("chocolate.csv")
```
</details>

### Step 2: cut a headline into words

You looked at one word at a time. The computer needs to do that too. `.split()` cuts a sentence at every space, like cutting a sandwich.

```python
# 1. coffee
print("Coffee costs rise again".lower().split())

# 2. petrol
print("Oil costs drop".lower().split())

# 3. flights
print("Winter fares fall".lower().split())
```

```text
['coffee', 'costs', 'rise', 'again']
['oil', 'costs', 'drop']
['winter', 'fares', 'fall']
```

`.lower()` makes all the letters small, so that `Rise` and `rise` look the same.

**Now you try.** Cut up `Chocolate prices rise` and call it `words`.

```python exercise
words = ...
```

<!-- check
check("Step 2", lambda: words == ["chocolate", "prices", "rise"], 'Write "Chocolate prices rise".lower().split()')
-->

<details>
<summary>See the answer</summary>

```python solution
words = "Chocolate prices rise".lower().split()
```
</details>

### Step 3: find the clue word

`in` asks "is this word on my list?"

```python
# 1. coffee
for word in "Coffee costs rise again".lower().split():
    if word in up_words:
        print("👍", word)

# 2. petrol
for word in "Oil costs drop".lower().split():
    if word in down_words:
        print("👎", word)

# 3. flights
for word in "Winter fares fall".lower().split():
    if word in down_words:
        print("👎", word)
```

```text
👍 rise
👎 drop
👎 fall
```

**Now you try.** Look for a clue in `Cocoa costs jump`. When you find an up word, store it as `clue`.

```python exercise
clue = ""
# write a for, then an if inside it
```

<!-- check
check("Step 3", lambda: clue == "jump", 'for word in "Cocoa costs jump".lower().split(): then if word in up_words: then clue = word')
-->

<details>
<summary>See the answer</summary>

```python solution
clue = ""
for word in "Cocoa costs jump".lower().split():
    if word in up_words:
        clue = word
```
</details>

### Step 4: count the thumbs

Now do every headline and keep count. This is a tool, so you only have to run it. The notes tell you what each part does.

```python
import re


def count_thumbs(rows):
    up = 0
    down = 0
    for row in rows:                                   # one headline at a time
        lean = 0
        for word in re.findall("[a-z]+", row["headline"].lower()):   # one word at a time
            if word in up_words:
                lean = lean + 1
            if word in down_words:
                lean = lean - 1
        if lean > 0:                                   # more up words than down words
            up = up + 1
        if lean < 0:                                   # more down words than up words
            down = down + 1
    return up, down
```

`re.findall("[a-z]+", ...)` cuts the headline into words, like `.split()`, and throws away commas and full stops too.

Use it on all three. Do the numbers match your thumbs?

```python
# 1. coffee
up, down = count_thumbs(coffee)
print("Coffee:", up, "up,", down, "down")

# 2. petrol
up, down = count_thumbs(petrol)
print("Petrol:", up, "up,", down, "down")

# 3. flights
up, down = count_thumbs(flights)
print("Flights:", up, "up,", down, "down")
```

```text
Coffee: 4 up, 1 down
Petrol: 1 up, 4 down
Flights: 2 up, 2 down
```

**Now you try.** Count the chocolate thumbs. Call them `choc_up` and `choc_down`.

```python exercise
choc_up, choc_down = ..., ...
```

<!-- check
check("Step 4", lambda: (choc_up, choc_down) == (3, 1), "Write choc_up, choc_down = count_thumbs(chocolate)")
-->

<details>
<summary>See the answer</summary>

```python solution
choc_up, choc_down = count_thumbs(chocolate)
```
</details>

### Step 5: turn thumbs into a score

"4 up and 1 down" is hard to compare with "9 up and 3 down". A score from 1 to 10 is easier.

Think of a ladder with 10 steps:

- All thumbs down: you stand on step **1**.
- Half and half: you stand in the **middle**.
- All thumbs up: you stand on step **10**.

So you start on step 1, and there are 9 more steps to climb. The more thumbs are up, the higher you climb.

```python
def give_score(up, down):
    if up + down == 0:          # no clues at all, so stand in the middle
        return 5.5
    score = 1 + 9 * up / (up + down)
    return int(score * 10 + 0.5) / 10      # keep one number after the dot


# 1. coffee: 4 up, 1 down
print("Coffee:", give_score(4, 1))

# 2. petrol: 1 up, 4 down
print("Petrol:", give_score(1, 4))

# 3. flights: 2 up, 2 down
print("Flights:", give_score(2, 2))
```

```text
Coffee: 8.2
Petrol: 2.8
Flights: 5.5
```

**Now you try.** Chocolate had 3 up and 1 down. Before you run it, guess: is it above or below the middle? Store the score as `choc_score`.

```python exercise
choc_score = ...
```

<!-- check
check("Step 5", lambda: choc_score == 7.8, "Write give_score(3, 1)")
-->

<details>
<summary>See the answer</summary>

```python solution
choc_score = give_score(3, 1)
```
</details>

### Step 6: ring the bell

Maya wants a bell when the score is 7 or more. `>=` means "this much or more".

```python
def ring_or_not(topic, score):
    if score >= 7:
        return f"🔔 {topic}: {score} out of 10. Prices look like they are going up."
    else:
        return f"😴 {topic}: {score} out of 10. Nothing to do."


# 1. coffee
print(ring_or_not("Coffee", 8.2))

# 2. petrol
print(ring_or_not("Petrol", 2.8))

# 3. flights
print(ring_or_not("Flights", 5.5))
```

```text
🔔 Coffee: 8.2 out of 10. Prices look like they are going up.
😴 Petrol: 2.8 out of 10. Nothing to do.
😴 Flights: 5.5 out of 10. Nothing to do.
```

**Now you try.** Make the message for chocolate and call it `choc_message`.

```python exercise
choc_message = ...
```

<!-- check
check("Step 6", lambda: choc_message.startswith("🔔 Chocolate: 7.8"), 'Write ring_or_not("Chocolate", 7.8)')
-->

<details>
<summary>See the answer</summary>

```python solution
choc_message = ring_or_not("Chocolate", 7.8)
```
</details>

## Run it

*This is putting the steps together and pressing go.*

### The whole helper

Read, count, score, message. Four lines.

```python
# 1. coffee
rows = read_file("coffee.csv")
up, down = count_thumbs(rows)
score = give_score(up, down)
print(ring_or_not("Coffee", score))

# 2. petrol
rows = read_file("petrol.csv")
up, down = count_thumbs(rows)
score = give_score(up, down)
print(ring_or_not("Petrol", score))

# 3. flights
rows = read_file("flights.csv")
up, down = count_thumbs(rows)
score = give_score(up, down)
print(ring_or_not("Flights", score))
```

```text
🔔 Coffee: 8.2 out of 10. Prices look like they are going up.
😴 Petrol: 2.8 out of 10. Nothing to do.
😴 Flights: 5.5 out of 10. Nothing to do.
```

**Now you try.** Do all four lines for chocolate. Call the last one `answer`.

```python exercise
answer = ...
```

<!-- check
check("The whole helper", lambda: answer == "🔔 Chocolate: 7.8 out of 10. Prices look like they are going up.", 'Read "chocolate.csv", count, score, then answer = ring_or_not("Chocolate", score)')
-->

<details>
<summary>See the answer</summary>

```python solution
rows = read_file("chocolate.csv")
up, down = count_thumbs(rows)
score = give_score(up, down)
answer = ring_or_not("Chocolate", score)
```
</details>

### Now with real news

So far the headlines were made up. This tool gets real ones from Google News. It is free and needs no key. You don't have to understand the inside of it.

```python
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET


def read_news(search):
    address = "https://news.google.com/rss/search?hl=en-US&gl=US&ceid=US:en&q=" + urllib.parse.quote(search)
    request = urllib.request.Request(address, headers={"User-Agent": "news-tracker/1.0"})
    with urllib.request.urlopen(request, timeout=20) as page:
        stories = ET.fromstring(page.read()).findall("./channel/item")
    return [{"headline": story.findtext("title")} for story in stories[:25]]
```

Real reporters use more words than our made-up ones did. Give the helper a few more clues:

```python
up_words = up_words + ["rising", "rose", "climb", "climbs", "soar", "soars", "surge", "surges", "raise", "raises", "record"]
down_words = down_words + ["falling", "fell", "plunge", "plunges", "slump", "slumps", "sink", "sinks", "cut", "cuts", "glut"]
print(len(up_words), "up words and", len(down_words), "down words")
```

```text
18 up words and 18 down words
```

Now the helper reads today's news:

```python live
for topic in ["coffee prices", "petrol prices", "flight prices"]:
    rows = read_news(topic)
    up, down = count_thumbs(rows)
    print(ring_or_not(topic, give_score(up, down)))
    print("   ", len(rows), "headlines,", up, "up,", down, "down")
    if up + down < 8:
        print("    ✋ Careful! Not many clues. Read the headlines before you believe this.")
```

Your answer will be different from a friend's, because the news changes. Change the three topics to things you care about and run it again.

### Is that enough to trust?

When we first tried this on real coffee news, the bell rang with a score of 7. It had read 25 headlines and found only **3** clues: 2 up and 1 down. The first headline was about there being plenty of coffee, which usually makes prices go down.

If you ask three people in a school what's for lunch, you might get a silly answer. Ask twenty and you will probably know. That is why the helper now warns you when it has fewer than 8 clues.

**Look at the number of thumbs before you look at the bell.** The n8n version tells you too, in a line called `key_signal`.

### When the helper gets it wrong

The helper only looks for words. It doesn't understand them. These three fool it:

```python
# 1. coffee
print(count_thumbs([{"headline": "Coffee prices will not rise this year"}]))

# 2. petrol
print(count_thumbs([{"headline": "Petrol station staff get higher pay"}]))

# 3. flights
print(count_thumbs([{"headline": "Man wakes up on a flight to Paris"}]))
```

```text
(1, 0)
(1, 0)
(1, 0)
```

It gave all three a thumb up. A person would give none of them one.

There are two things you can do:

1. **Choose better clue words.** `up` causes trouble, so take it out.
2. **Ask an AI model to read them.** A model understands "will not rise". It can cost a little money, and you need a key. The [full version](workflow.json) uses Gemini, and the [go deeper lesson](lesson.md) shows you how.

Start with the free one. Read the headlines yourself before you spend any money because of a bell.

## Wire up the boxes

*This is the same helper in n8n, so that it can run while you sleep.*

You have done the hard part. In n8n somebody has already joined the boxes, and you only paste them.

1. Open the JSON below and press the copy button in its corner. In Colab, open [the file on GitHub](free-workflow.json) and use the copy button there.
2. In n8n, make a new workflow. Click the empty space and paste with **Ctrl and V**, or **Cmd and V** on a Mac.
3. Press run.

<details>
<summary><b>Show the n8n file to copy</b></summary>

<!-- insert file: free-workflow.json -->
```json
{
  "name": "Check the news on any topic for free, with no AI and no accounts",
  "nodes": [
    {
      "name": "Click to run",
      "type": "n8n-nodes-base.manualTrigger",
      "typeVersion": 1,
      "position": [
        0,
        112
      ],
      "parameters": {}
    },
    {
      "name": "Change your settings here",
      "type": "n8n-nodes-base.set",
      "typeVersion": 3.4,
      "position": [
        224,
        112
      ],
      "parameters": {
        "mode": "manual",
        "includeOtherFields": false,
        "assignments": {
          "assignments": [
            {
              "id": "topic",
              "name": "topic",
              "value": "memory and storage chips",
              "type": "string"
            },
            {
              "id": "search_queries",
              "name": "search_queries",
              "value": "NAND flash pricing 2026, SSD supply shortage, memory supercycle, AI storage demand",
              "type": "string"
            },
            {
              "id": "companies",
              "name": "companies",
              "value": "SNDK, MU, WDC, STX, POET",
              "type": "string"
            },
            {
              "id": "alert_at",
              "name": "alert_at",
              "value": 7,
              "type": "number"
            },
            {
              "id": "up_words",
              "name": "up_words",
              "value": "rise, rises, rising, rose, gain, gains, growth, grow, grows, surge, surges, soar, soars, jump, jumps, strong, stronger, record, boost, boosts, lift, lifts, raise, raises, expand, expands, tight, shortage, demand, supercycle, upbeat, win, wins",
              "type": "string"
            },
            {
              "id": "down_words",
              "name": "down_words",
              "value": "fall, falls, falling, fell, drop, drops, decline, declines, slump, slumps, plunge, plunges, weak, weaker, soften, cut, cuts, loss, losses, glut, oversupply, slow, slows, slowdown, delay, delays, delayed, warn, warns, crash, downturn, correction",
              "type": "string"
            }
          ]
        },
        "options": {}
      }
    },
    {
      "name": "Fetch the Google News feed",
      "type": "n8n-nodes-base.httpRequest",
      "typeVersion": 4.4,
      "position": [
        448,
        112
      ],
      "parameters": {
        "method": "GET",
        "url": "https://news.google.com/rss/search",
        "sendQuery": true,
        "specifyQuery": "keypair",
        "queryParameters": {
          "parameters": [
            {
              "name": "q",
              "value": "={{ $json.search_queries.split(\",\").map(s => \"(\" + s.trim() + \")\").join(\" OR \") }}"
            },
            {
              "name": "hl",
              "value": "en-US"
            },
            {
              "name": "gl",
              "value": "US"
            },
            {
              "name": "ceid",
              "value": "US:en"
            }
          ]
        },
        "options": {
          "timeout": 20000,
          "response": {
            "response": {
              "responseFormat": "text",
              "outputPropertyName": "data"
            }
          }
        }
      },
      "retryOnFail": true
    },
    {
      "name": "Pull out the latest headlines",
      "type": "n8n-nodes-base.code",
      "typeVersion": 2,
      "position": [
        672,
        112
      ],
      "parameters": {
        "mode": "runOnceForAllItems",
        "language": "javaScript",
        "jsCode": "const xml = String($input.first().json.data || '');\nconst items = xml.split('<item>').slice(1, 26);\nconst clean = s => s.replace(/<!\\[CDATA\\[|\\]\\]>/g, '').replace(/&amp;/g, '&').replace(/&quot;/g, '\"').replace(/&#39;/g, \"'\").trim();\nconst headlines = items.map((block, i) => {\n  const title = clean((block.match(/<title>([\\s\\S]*?)<\\/title>/) || [])[1] || '');\n  const date = clean((block.match(/<pubDate>([\\s\\S]*?)<\\/pubDate>/) || [])[1] || '');\n  return (i + 1) + '. ' + title + (date ? ' (' + date.slice(5, 16) + ')' : '');\n}).filter(line => line.length > 4);\nconst settings = $('Change your settings here').first().json;\nreturn [{ json: { topic: settings.topic, companies: settings.companies, headlineCount: headlines.length, headlines: headlines.join('\\n') } }];"
      }
    },
    {
      "name": "Score the mood by counting words",
      "type": "n8n-nodes-base.code",
      "typeVersion": 2,
      "position": [
        896,
        112
      ],
      "parameters": {
        "mode": "runOnceForAllItems",
        "language": "javaScript",
        "jsCode": "const settings = $('Change your settings here').first().json;\nconst headlines = $input.first().json.headlines.split('\\n').filter(Boolean);\nconst list = text => new Set(text.split(',').map(w => w.trim().toLowerCase()).filter(Boolean));\nconst up = list(settings.up_words);\nconst down = list(settings.down_words);\n\nlet good = 0, bad = 0;\nfor (const headline of headlines) {\n  const words = headline.toLowerCase().match(/[a-z]+/g) || [];\n  const lean = words.filter(w => up.has(w)).length - words.filter(w => down.has(w)).length;\n  if (lean > 0) good = good + 1;\n  if (lean < 0) bad = bad + 1;\n}\nconst raw = good + bad === 0 ? 5.5 : 5.5 + 4.5 * (good - bad) / (good + bad);\nreturn [{ json: {\n  topic: settings.topic,\n  companies: settings.companies,\n  alert_at: settings.alert_at,\n  sentiment: Math.floor(raw * 10 + 0.5) / 10,\n  key_signal: `${good} headlines lean up, ${bad} lean down, ${headlines.length - good - bad} neutral`,\n  headlines: headlines.join('\\n'),\n} }];"
      }
    },
    {
      "name": "Is the score high enough?",
      "type": "n8n-nodes-base.if",
      "typeVersion": 2.3,
      "position": [
        1120,
        112
      ],
      "parameters": {
        "conditions": {
          "options": {
            "caseSensitive": true,
            "leftValue": "",
            "typeValidation": "loose"
          },
          "conditions": [
            {
              "leftValue": "={{ $json.sentiment }}",
              "operator": {
                "type": "number",
                "operation": "gte"
              },
              "rightValue": "={{ $json.alert_at }}"
            }
          ],
          "combinator": "and"
        }
      }
    },
    {
      "name": "Your alert",
      "type": "n8n-nodes-base.set",
      "typeVersion": 3.4,
      "position": [
        1344,
        16
      ],
      "parameters": {
        "mode": "manual",
        "includeOtherFields": false,
        "assignments": {
          "assignments": [
            {
              "id": "message",
              "name": "message",
              "value": "=News alert: {{ $json.topic }}\n\nSentiment: {{ $json.sentiment }}/10\nKey signal: {{ $json.key_signal }}\n\nCompanies: {{ $json.companies }}",
              "type": "string"
            },
            {
              "id": "headlines",
              "name": "headlines",
              "value": "={{ $json.headlines }}",
              "type": "string"
            }
          ]
        },
        "options": {}
      }
    },
    {
      "name": "Your update",
      "type": "n8n-nodes-base.set",
      "typeVersion": 3.4,
      "position": [
        1344,
        208
      ],
      "parameters": {
        "mode": "manual",
        "includeOtherFields": false,
        "assignments": {
          "assignments": [
            {
              "id": "message",
              "name": "message",
              "value": "=No major movement: {{ $json.topic }}\nSentiment: {{ $json.sentiment }}/10\nKey signal: {{ $json.key_signal }}",
              "type": "string"
            },
            {
              "id": "headlines",
              "name": "headlines",
              "value": "={{ $json.headlines }}",
              "type": "string"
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
        0,
        -176
      ],
      "parameters": {
        "content": "## Free to run\nNo accounts, no keys, no AI. Click **Execute workflow**, then open **Your alert** or **Your update** on the right.\n\nTo follow another subject, open **Change your settings here** and swap the values.",
        "width": 440,
        "height": 220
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
    "Change your settings here": {
      "main": [
        [
          {
            "node": "Fetch the Google News feed",
            "type": "main",
            "index": 0
          }
        ]
      ]
    },
    "Fetch the Google News feed": {
      "main": [
        [
          {
            "node": "Pull out the latest headlines",
            "type": "main",
            "index": 0
          }
        ]
      ]
    },
    "Pull out the latest headlines": {
      "main": [
        [
          {
            "node": "Score the mood by counting words",
            "type": "main",
            "index": 0
          }
        ]
      ]
    },
    "Score the mood by counting words": {
      "main": [
        [
          {
            "node": "Is the score high enough?",
            "type": "main",
            "index": 0
          }
        ]
      ]
    },
    "Is the score high enough?": {
      "main": [
        [
          {
            "node": "Your alert",
            "type": "main",
            "index": 0
          }
        ],
        [
          {
            "node": "Your update",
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

Every box is a step you already know:

| Box in n8n | Your step |
| --- | --- |
| Click to run | You, pressing play |
| Change your settings here | Your topic and your clue words |
| Fetch the Google News feed | `read_news` |
| Pull out the latest headlines | Step 1, read the headlines |
| Score the mood by counting words | Steps 2 to 5: cut, find, count, score |
| Is the score high enough? | Step 6, 7 or more? |
| Your alert | 🔔 |
| Your update | 😴 |

It arrives set to computer chips. **Make it Maya's.** Open **Change your settings here** and change these:

| Setting | Coffee | Petrol | Flights |
| --- | --- | --- | --- |
| topic | coffee prices | petrol prices | flight prices |
| search_queries | coffee prices | petrol prices | flight prices |
| companies | leave it empty | leave it empty | leave it empty |

Then swap its clue words for yours. Copy these two lines, one into `up_words` and one into `down_words`:

```
up, rise, rises, jump, jumps, higher, shortage, rising, rose, climb, climbs, soar, soars, surge, surges, raise, raises, record
```

```
down, fall, falls, drop, drops, lower, cheaper, falling, fell, plunge, plunges, slump, slumps, sink, sinks, cut, cuts, glut
```

Leave `alert_at` at 7. Run it, open **Score the mood by counting words** and look at `key_signal`. It should give the same thumbs as your notebook, if you run them close together.

**Why the words matter.** The first time we tried this for coffee, we left the computer chip words in and searched for "coffee beans" as well. It said **10 out of 10**. It had found stories about coffee machines, and one that said "Coffee company **wins** $10K". Winning is good news for chip makers. It says nothing about the price of beans. Your search and your clue words have to fit your question.

**Put it on a timer.** Add a **Schedule Trigger**, choose Weeks, Monday, 7am, and join it to **Change your settings here**. Then switch the workflow on. [Chapter 10](../foundations/10-n8n-run-it-by-itself.md) shows you how.

## Practice

**1. Coffee.** Maya wants a bell at 9 or more, because she was woken up too often. Would coffee, with a score of 8.2, still ring? Store `True` or `False` in `rings`.

```python exercise
rings = ...
```

<!-- check
check("Question 1", lambda: rings is False, "Ask the computer: 8.2 >= 9")
-->

<details>
<summary>See the answer</summary>

```python solution
rings = 8.2 >= 9
```
</details>

**2. Petrol.** The word `tumble` means a big fall. Add it to `down_words`, so that this headline gets a thumb down.

```python exercise
new_headline = [{"headline": "Petrol prices tumble"}]
# add "tumble" to down_words
```

<!-- check
check("Question 2", lambda: count_thumbs(new_headline) == (0, 1), 'down_words.append("tumble")')
-->

<details>
<summary>See the answer</summary>

```python solution
new_headline = [{"headline": "Petrol prices tumble"}]
down_words.append("tumble")
```
</details>

**3. Flights.** Make a list called `flight_ups` with every flight headline that has an up word in it.

```python exercise
flight_ups = []
# go through flights. count_thumbs([row]) gives you the thumbs for one headline
```

<!-- check
check("Question 3", lambda: flight_ups == ["Flight prices rise for summer", "Airport parking costs jump"], 'for row in flights: up, down = count_thumbs([row]), then if up == 1: append row["headline"]')
-->

<details>
<summary>See the answer</summary>

```python solution
flight_ups = []
for row in flights:
    up, down = count_thumbs([row])
    if up == 1:
        flight_ups.append(row["headline"])
```
</details>

## Test yourself

<details>
<summary>1. What does the helper do, in one sentence?</summary>

It reads headlines, counts up words and down words, and rings a bell when most of them point up.
</details>

<details>
<summary>2. Every thumb is up. What is the score?</summary>

10.
</details>

<details>
<summary>3. There are no clue words at all. What is the score, and why?</summary>

5.5, the middle of the ladder. We don't know, so we don't lean either way.
</details>

<details>
<summary>4. Why did we use made-up headlines first?</summary>

We already knew the right answers, so we could tell if the helper was working.
</details>

<details>
<summary>5. What thumb does the helper give "Coffee prices will not rise"? Is it right?</summary>

A thumb up, and it is wrong. It sees `rise` and doesn't understand `not`.
</details>

<details>
<summary>6. The bell rings every single day. Name two things you could change.</summary>

Make the bell harder to ring, such as 8 or 9 in place of 7. Or take out clue words that fool it.
</details>

<details>
<summary>7. The bell rings with 2 up and 1 down, out of 25 headlines. Do you trust it?</summary>

Not yet. Three clues are too few. Read the headlines.
</details>

<details>
<summary>8. You search for "coffee" in place of "coffee prices". What could go wrong?</summary>

You will get stories about coffee machines, new cafes and recipes. They aren't about the price, and some will have clue words in them by accident.
</details>

<details>
<summary>9. The bell rings. Should Maya spend all her money on beans?</summary>

No. She should read the headlines first. The bell means "have a look".
</details>

## Practice work

**Build one for someone you know.**

1. Ask a friend or someone in your family: "What do you buy where the price keeps changing?"
2. Write six made-up headlines about it. Give each one a thumb.
3. Write down the score you expect.
4. Put your headlines in a file with `headline` on the first line, upload it, and run the four lines on it.
5. Now open the [fill-in-the-boxes notebook](https://colab.research.google.com/github/HackrLife/Automations/blob/main/news-tracker/run.ipynb). Type in their topic and run it on real news.
6. Show them. Ask: "Would this have helped you last week?"

**You have done it well if** the helper gives the same score as your thumbs, and your friend can say what the bell means.

## You built this

You can now make a helper that reads the news and tells somebody when to look. Here is where to go next:

- **Use it:** [the notebook with boxes](https://colab.research.google.com/github/HackrLife/Automations/blob/main/news-tracker/run.ipynb), or [the free n8n file](free-workflow.json)
- **Go deeper:** [the full lesson](lesson.md) adds Gemini, Slack and every line of the real script
- **Next use case:** [never lose a message](../contact-form/learn.md), a contact form that tells you when somebody writes
