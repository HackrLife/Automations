# Go deeper: track the news on any topic

**New to this? Start with the [beginner lesson](learn.md).** This page goes deeper: Gemini, Slack and every line of the script.

[Course home](../COURSE.md) · Back: [Beginner lesson](learn.md) · [Exercise](exercise/README.md)

**Level:** beginner · **Time:** about 2 hours for everything, 5 minutes to run it

| Just want to use it? | Cost |
| --- | --- |
| **[Open the swap-and-run notebook](https://colab.research.google.com/github/HackrLife/Automations/blob/main/news-tracker/run.ipynb)**, fill in the boxes and run it. No code | Free |
| **[Copy the free n8n version](#free-in-n8n)** onto a blank canvas and run it. No accounts | Free |
| **[Copy the full n8n version](#copy-the-whole-workflow)**, with Gemini and Slack | A small Gemini charge for each run once you are past the free tier |

## The business need

Priya buys parts for a company that makes rugged tablets. Memory chips are one of her biggest costs, and she agrees prices with suppliers every quarter. If prices are about to rise she wants to order early, and if they are about to fall she wants to wait.

The clues are in the news. A factory opens late, a supplier raises its forecast, a big customer signs a long contract. No single story settles it, but twenty-five headlines read together usually lean one way.

Reading them is dull work, so it gets skipped in a busy week, and a busy week is when prices move. She has tried news alerts, which send her every story and leave the judgement to her. By Thursday she has stopped opening them.

Priya is invented, but the need is common:

| Who | What they would follow | What an alert would prompt |
| --- | --- | --- |
| A sales manager | A sector they sell into | Calling customers while budgets are open |
| A small exporter | Shipping rates and port delays | Booking space early |
| A founder | Three named competitors | Reading a launch properly the day it lands |
| A policy officer | One regulation | Briefing colleagues before the meeting |

## Define the problem

"Keep an eye on the news" is a wish. You can't build it, because you can't tell when it is finished. Turn it into a problem by answering six questions. Use the same six for anything you automate.

| Question | Priya's answer |
| --- | --- |
| Who is it for? | Priya, before her quarterly price talks |
| What decision does it help with? | Order now, or wait |
| What goes in? | Recent headlines about memory chips |
| What should come out? | A score from 1 to 10, one reason and one suggested action |
| When should it speak up? | When the score is 7 or higher. Otherwise, a two-line note |
| How will we know it works? | For two weeks, she reads the same headlines and agrees with the score most days |

Now say it in one sentence:

> Twice a day, read the latest 25 headlines about memory chips, score the mood from 1 to 10, and tell Priya in Slack, loudly when it reaches 7.

Every part of that sentence becomes one step of the build.

```mermaid
flowchart LR
  A[Timer] --> B[Settings]
  B --> C[Fetch the news feed]
  C --> D[Pull out headlines]
  D --> E[Score the mood]
  E --> F{7 or higher?}
  F -- yes --> G[Alert]
  F -- no --> H[Quiet update]
```

### When not to build this

- **When one missed story would be serious.** This reads headlines and misses things. Safety notices and legal deadlines need a dedicated source.
- **When you need the reason behind a move.** Headlines give you the direction, and the article gives you the cause.
- **When hardly anyone writes about the subject.** With four headlines a week there is no pattern to read.

## Run it free first

See it work before you build it. Neither version uses AI, so there is nothing to pay and no account to connect. They score the mood by counting words.

### Free in a notebook

**[Open the swap-and-run notebook in Colab](https://colab.research.google.com/github/HackrLife/Automations/blob/main/news-tracker/run.ipynb)**

1. Choose **Runtime**, then **Run all**. If Colab warns that the notebook was not written by Google, click **Run anyway**.
2. Change the topic, the search terms and the alert level in the boxes.
3. Run it again. The code stays hidden.

### Free in n8n

Copy this, click a blank n8n canvas and paste. You can also download [`free-workflow.json`](free-workflow.json) and choose **Import from File**. Then click **Execute workflow** and open **Your alert** or **Your update**.

<details>
<summary><b>Show the free workflow JSON to copy</b></summary>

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

To follow something else, open **Change your settings here** and swap the values. You never need to open the other nodes.

### What the free version gives up

We gave the same 25 live headlines to both.

| | Score | What it would do |
| --- | --- | --- |
| Counting words | 8.3 | Send an alert |
| Gemini | 6.5 | Stay quiet |

The news that day was split: prices for one kind of memory were rising and prices for another were falling fast. Gemini noticed. The word count saw "demand", "record" and "shortage" again and again and called it good news.

So count words to learn, to test your setup, and for subjects where the wording is plain. Pay for a model when the meaning depends on context.

## Build the data

You met these ideas in chapters 1 to 3. Here they are at work.

### What data do we need?

Work backwards from the sentence. To score headlines we need headlines, and to know they are recent we need dates. One row is one headline.

| Field | Meaning | Type | Can be empty? |
| --- | --- | --- | --- |
| `title` | The headline, with the publisher at the end | Text | No |
| `date` | The day it was published | Date | Yes |

The answer is data too, so it gets a dictionary of its own:

| Field | Meaning | Type | Allowed |
| --- | --- | --- | --- |
| `sentiment` | The mood | Number | 1 to 10 |
| `key_signal` | The main reason | Text | One sentence |
| `action_item` | What to do about it | Text | One sentence |

Later, this second table becomes the instructions that force the model to answer in the right shape.

### Where does it come from?

Google News offers its search results as RSS, a format made for programs to read. It is public, and it needs no account. One story looks like this, with the long parts cut:

```xml
<item>
  <title>Memory maker lifts contract prices - Example Wire</title>
  <link>https://...a very long address...</link>
  <pubDate>Mon, 21 Dec 2026 08:00:00 GMT</pubDate>
  <description>...a block of HTML...</description>
</item>
```

This is labelled data, like JSON, with tags in place of brackets.

### What needs cleaning?

- A full page of results can run past 100,000 characters, and we want about 2,500 of them. The links and descriptions go.
- Dates arrive as `Mon, 21 Dec 2026 08:00:00 GMT`. We keep `21 Dec 2026`.
- Symbols arrive in code. `&` is written as `&amp;`.

### Practice data

Open [`sample/feed.xml`](sample/feed.xml). It has the same shape as the real thing and every headline in it is invented. Testing on it means you get the same result each time, you can work offline, and you spend nothing. [`sample/model_replies.json`](sample/model_replies.json) holds three made-up answers from the model: good news, a quiet day and bad news.

**Practice.** Open the feed, choose any story and write down its `title` and `date` as they should look after cleaning.

## Set it up

You can skip this section until you want to run the paid version.

| | You need | Where to get it |
| --- | --- | --- |
| Python | Nothing in Colab. On your own computer, Python 3.9 or later | [python.org](https://www.python.org/downloads/) |
| n8n | n8n Cloud or the free self-hosted edition | [n8n docs](https://docs.n8n.io/hosting/) |
| A model | A Gemini API key | [Google AI Studio](https://aistudio.google.com/apikey) |
| Slack, for n8n | A Slack login with permission to post | Create a Slack credential in n8n |
| Slack, for Python | An incoming webhook address | [Slack's guide](https://api.slack.com/messaging/webhooks) |

We use Gemini 3.5 Flash-Lite, a small, fast model that suits short jobs like this one.

Keep keys out of your files. In n8n they go into credentials. In Python they go into environment variables, which are settings your computer holds outside the script.

## Write the commands

**You don't have to be able to write this code to use it.** It is longer than anything in chapter 6, and it does the same three steps:

| Chapter 6 | Here | The part that does it |
| --- | --- | --- |
| **Read** a file | Read the news from Google | `fetch_feed`, `pull_headlines` |
| **Pick** the rows | Score the headlines and ask if the score is 7 or more | `score_by_words` or `ask_model` |
| **Save** a file | Write a message and send it | `write_message`, `post_to_slack` |

**What you change:** only the settings at the top. If this is your first time, read "The settings" below, then go to [Wire up the nodes](#wire-up-the-nodes) and come back when you are curious.

The rest of this section explains the Python one step at a time. The [cheat sheet](../foundations/python-cheatsheet.txt) covers the basics. To run each step and see its result, open the [step-by-step notebook](https://colab.research.google.com/github/HackrLife/Automations/blob/main/news-tracker/notebook.ipynb).

### The settings

<!-- insert python: SETTINGS, MODEL, ALERT_AT, MAX_HEADLINES -->
```python
SETTINGS = {
    "topic": "memory and storage chips",
    "search_queries": "NAND flash pricing 2026, SSD supply shortage, memory supercycle, AI storage demand",
    "companies": "SNDK, MU, WDC, STX, POET",
}
MODEL = "gemini-3.5-flash-lite"
ALERT_AT = 7
MAX_HEADLINES = 25
```
<!-- end -->

`SETTINGS` is one row of data, like the JSON in chapter 1, with labels on the left and facts on the right. `topic` is written the way you would say it. `search_queries` holds several searches with commas between them. `companies` is only printed in the alert.

Everything you might change sits here, so you never have to hunt through the code for a stray 7.

### Fetch the news

<!-- insert python: build_feed_url, fetch_feed -->
```python
def build_feed_url(search_queries):
    terms = [t.strip() for t in search_queries.split(",") if t.strip()]
    query = " OR ".join(f"({t})" for t in terms)
    params = {"q": query, "hl": "en-US", "gl": "US", "ceid": "US:en"}
    return "https://news.google.com/rss/search?" + urllib.parse.urlencode(params)


def fetch_feed(url):
    request = urllib.request.Request(url, headers={"User-Agent": "news-tracker/1.0"})
    with urllib.request.urlopen(request, timeout=20) as response:
        return response.read().decode("utf-8")
```
<!-- end -->

| Command | What it does here |
| --- | --- |
| `search_queries.split(",")` | Cuts the text into separate searches |
| `[t.strip() for t in ... if t.strip()]` | A loop on one line: tidy each piece and leave out empty ones |
| `" OR ".join(...)` | Glues them into `(SSD supply shortage) OR (memory supercycle)` |
| `urllib.parse.urlencode(params)` | Makes the text safe for a web address, where spaces aren't allowed |
| `urllib.request.urlopen(...)` | Opens the address, as a browser would |
| `.read().decode("utf-8")` | Turns what comes back into text |

Without `OR`, Google looks for stories that mention every term at once and finds almost nothing. `timeout=20` gives up after 20 seconds, so a slow site can't leave the script waiting for ever.

### Clean it

<!-- insert python: pull_headlines -->
```python
def pull_headlines(feed_xml, limit=MAX_HEADLINES):
    lines = []
    for number, item in enumerate(ET.fromstring(feed_xml).findall("./channel/item")[:limit], 1):
        title = (item.findtext("title") or "").strip()
        date = (item.findtext("pubDate") or "").strip()[5:16]
        lines.append(f"{number}. {title}" + (f" ({date})" if date else ""))
    return lines
```
<!-- end -->

| Command | What it does here |
| --- | --- |
| `ET.fromstring(feed_xml)` | Reads the XML, and turns `&amp;` back into `&` |
| `.findall("./channel/item")` | Finds every story |
| `[:limit]` | Keeps the first 25 |
| `enumerate(..., 1)` | Counts them as it goes, starting from 1 |
| `item.findtext("title") or ""` | Takes the headline, or empty text if there isn't one |
| `[5:16]` | Keeps characters 5 to 15 of the date, which is `21 Dec 2026` |
| `lines.append(...)` | Adds the finished line to the list |

This is the pattern from chapter 6: start with an empty list, go through the rows, add to it.

### Score it for free

<!-- insert python: score_by_words -->
```python
def score_by_words(headlines, up_words=UP_WORDS, down_words=DOWN_WORDS):
    up = {word.strip().lower() for word in up_words.split(",") if word.strip()}
    down = {word.strip().lower() for word in down_words.split(",") if word.strip()}
    good = bad = 0
    for headline in headlines:
        words = re.findall(r"[a-z]+", headline.lower())
        lean = sum(word in up for word in words) - sum(word in down for word in words)
        if lean > 0:
            good = good + 1
        elif lean < 0:
            bad = bad + 1
    score = 5.5 if good + bad == 0 else 5.5 + 4.5 * (good - bad) / (good + bad)
    score = math.floor(score * 10 + 0.5) / 10
    return {
        "sentiment": int(score) if score.is_integer() else score,
        "key_signal": f"{good} headlines lean up, {bad} lean down, {len(headlines) - good - bad} neutral",
        "action_item": "Read the headlines before you act on this",
    }
```
<!-- end -->

For each headline, count the up words and take away the down words. A result above zero leans up. `sum(word in up for word in words)` works because Python treats `True` as 1 when it adds.

The score starts in the middle at 5.5 and moves towards 10 or 1 as one side wins. If every headline that leans is good, the score is 10. If they are evenly split, it stays at 5.5.

### Or ask a model

First, write the question:

<!-- insert python: build_prompt -->
```python
def build_prompt(topic, headlines):
    instructions = (
        f"You are an analyst who covers {topic}. Analyze these headlines for: "
        "1) Pricing trends (bullish/bearish), 2) Supply-demand signals, "
        "3) Key company moves, 4) Investment implications. Return a brief JSON summary "
        "with 'sentiment' (1-10), 'key_signal', and 'action_item'."
    )
    question = f"Analyze these headlines about {topic}:\n\n" + "\n".join(headlines)
    return instructions, question
```
<!-- end -->

The prompt does four useful things. It gives the model a role, so it reads as an analyst would. It names four things to look for, which stops it summarising whatever comes first. It asks for something brief. And it names the three fields we want back.

It also leaves something out: it never says what 1 and 10 mean. Is a 9 good for people who sell memory, or for people who buy it? The model has to guess, and with these instructions it reads like an investor, for whom rising prices are welcome. Priya wants the opposite. For your own use, add a sentence such as this to the end of the instructions:

```
Score from the point of view of a company that buys memory chips: 1 means prices are about to jump, 10 means prices are about to fall.
```

Whenever you ask a model for a number, say what the ends of the scale mean.

Then send it:

<!-- insert python: ask_model, answer_text -->
```python
def ask_model(instructions, question, api_key, model=MODEL):
    schema = {
        "type": "object",
        "properties": {
            "sentiment": {"type": "number"},
            "key_signal": {"type": "string"},
            "action_item": {"type": "string"},
        },
        "required": ["sentiment", "key_signal", "action_item"],
    }
    body = {
        "model": model,
        "system_instruction": instructions,
        "input": question,
        "store": False,
        "response_format": {"type": "text", "mime_type": "application/json", "schema": schema},
    }
    request = urllib.request.Request(
        "https://generativelanguage.googleapis.com/v1beta/interactions",
        data=json.dumps(body).encode("utf-8"),
        headers={"x-goog-api-key": api_key, "Content-Type": "application/json"},
    )
    with urllib.request.urlopen(request, timeout=60) as response:
        return answer_text(json.load(response))


def answer_text(response):
    for step in response["steps"]:
        if step["type"] == "model_output":
            return "".join(part.get("text", "") for part in step["content"])
    raise RuntimeError("The model sent no answer")
```
<!-- end -->

- `schema` is the second data dictionary, written for a computer: one number and two pieces of text, all required. Without it, the model might reply "I'd put this at around a six or seven", which code can't compare with 7.
- `system_instruction` and `input` carry the two halves of the prompt.
- `store: False` tells the API not to save the exchange so that it can be continued later. We never need to.
- The key travels in a header, separate from the content, so it doesn't end up in the web address.
- `answer_text` looks through the steps in the response for the one marked `model_output`.

### Check the answer

<!-- insert python: read_reply -->
```python
def read_reply(reply_text):
    reply = json.loads(reply_text)
    score = float(reply["sentiment"])
    if not 1 <= score <= 10:
        raise ValueError(f"The model returned a score of {score}, outside 1 to 10")
    return {
        "sentiment": int(score) if score.is_integer() else score,
        "key_signal": str(reply["key_signal"]),
        "action_item": str(reply["action_item"]),
    }
```
<!-- end -->

An answer can have the right shape and still be wrong. The schema guarantees a number, and 47 is a number. This is the "check the limits" step from chapter 3, used on a model's answer.

### Decide what to say

<!-- insert python: write_message -->
```python
def write_message(result, settings, alert_at=ALERT_AT):
    if result["sentiment"] >= alert_at:
        return (
            f"📈 *News alert: {settings['topic']}*\n\n"
            f"Sentiment: {result['sentiment']}/10\n"
            f"Key Signal: {result['key_signal']}\n"
            f"Action: {result['action_item']}\n\n"
            f"Companies: {settings['companies']}"
        )
    return (
        f"📊 *No major movement: {settings['topic']}*\n"
        f"Sentiment: {result['sentiment']}/10\n"
        f"Key Signal: {result['key_signal']}"
    )
```
<!-- end -->

`>=` means "at least", so exactly 7 counts as an alert. A function stops when it reaches `return`, so the quiet message is only written when the alert isn't.

The model never decides whether to alert Priya. It supplies a score, and a rule you can read makes the decision. When you get too many alerts you change 7 to 8, which is far easier than persuading a model to be less excitable.

### Send it

<!-- insert python: post_to_slack -->
```python
def post_to_slack(text, webhook_url):
    request = urllib.request.Request(
        webhook_url,
        data=json.dumps({"text": text}).encode("utf-8"),
        headers={"Content-Type": "application/json"},
    )
    with urllib.request.urlopen(request, timeout=20) as response:
        return response.status
```
<!-- end -->

A Slack incoming webhook is a private web address. Send it some text and the text appears in your channel. Anyone who has the address can post there, so treat it as a password.

### Join it up

<!-- insert python: run -->
```python
def run(live=False, free=False, settings=SETTINGS, sample_reply="alert"):
    if live:
        api_key, webhook = os.environ["GEMINI_API_KEY"], os.environ["SLACK_WEBHOOK_URL"]
    if live or free:
        feed = fetch_feed(build_feed_url(settings["search_queries"]))
    else:
        feed = (HERE / "sample" / "feed.xml").read_text(encoding="utf-8")
    headlines = pull_headlines(feed)
    if not headlines:
        raise RuntimeError("The feed has no headlines. Try broader search terms.")
    if free:
        result = score_by_words(headlines)
    elif live:
        result = read_reply(ask_model(*build_prompt(settings["topic"], headlines), api_key))
    else:
        replies = json.loads((HERE / "sample" / "model_replies.json").read_text(encoding="utf-8"))
        result = read_reply(json.dumps(replies[sample_reply]))
    message = write_message(result, settings)
    if live:
        post_to_slack(message, webhook)
    return message
```
<!-- end -->

`run` calls the pieces in order. The two switches, `live` and `free`, decide where the headlines and the score come from. Everything else is the same code, so a practice run is a fair test of the real one.

### Copy the whole script

It uses only what comes with Python, so there is nothing to install.

<details>
<summary><b>Show the full Python script</b></summary>

<!-- insert script -->
```python
"""News Tracker: check the news on any topic, score it with AI and post to Slack.

The Python twin of workflow.json. Needs Python 3.9 or later and nothing else.

  python news_tracker.py            practice run on the sample files, no accounts needed
  python news_tracker.py --free     real news, scored by counting words, printed here. No accounts, no cost
  python news_tracker.py --live     real news, a real model and a real Slack message

A live run reads two environment variables: GEMINI_API_KEY and SLACK_WEBHOOK_URL.
"""
import json
import math
import os
import re
import sys
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from pathlib import Path

HERE = Path(__file__).resolve().parent if "__file__" in globals() else Path.cwd()

SETTINGS = {
    "topic": "memory and storage chips",
    "search_queries": "NAND flash pricing 2026, SSD supply shortage, memory supercycle, AI storage demand",
    "companies": "SNDK, MU, WDC, STX, POET",
}
MODEL = "gemini-3.5-flash-lite"
ALERT_AT = 7
MAX_HEADLINES = 25
UP_WORDS = "rise, rises, rising, rose, gain, gains, growth, grow, grows, surge, surges, soar, soars, jump, jumps, strong, stronger, record, boost, boosts, lift, lifts, raise, raises, expand, expands, tight, shortage, demand, supercycle, upbeat, win, wins"
DOWN_WORDS = "fall, falls, falling, fell, drop, drops, decline, declines, slump, slumps, plunge, plunges, weak, weaker, soften, cut, cuts, loss, losses, glut, oversupply, slow, slows, slowdown, delay, delays, delayed, warn, warns, crash, downturn, correction"


def build_feed_url(search_queries):
    terms = [t.strip() for t in search_queries.split(",") if t.strip()]
    query = " OR ".join(f"({t})" for t in terms)
    params = {"q": query, "hl": "en-US", "gl": "US", "ceid": "US:en"}
    return "https://news.google.com/rss/search?" + urllib.parse.urlencode(params)


def fetch_feed(url):
    request = urllib.request.Request(url, headers={"User-Agent": "news-tracker/1.0"})
    with urllib.request.urlopen(request, timeout=20) as response:
        return response.read().decode("utf-8")


def pull_headlines(feed_xml, limit=MAX_HEADLINES):
    lines = []
    for number, item in enumerate(ET.fromstring(feed_xml).findall("./channel/item")[:limit], 1):
        title = (item.findtext("title") or "").strip()
        date = (item.findtext("pubDate") or "").strip()[5:16]
        lines.append(f"{number}. {title}" + (f" ({date})" if date else ""))
    return lines


def build_prompt(topic, headlines):
    instructions = (
        f"You are an analyst who covers {topic}. Analyze these headlines for: "
        "1) Pricing trends (bullish/bearish), 2) Supply-demand signals, "
        "3) Key company moves, 4) Investment implications. Return a brief JSON summary "
        "with 'sentiment' (1-10), 'key_signal', and 'action_item'."
    )
    question = f"Analyze these headlines about {topic}:\n\n" + "\n".join(headlines)
    return instructions, question


def ask_model(instructions, question, api_key, model=MODEL):
    schema = {
        "type": "object",
        "properties": {
            "sentiment": {"type": "number"},
            "key_signal": {"type": "string"},
            "action_item": {"type": "string"},
        },
        "required": ["sentiment", "key_signal", "action_item"],
    }
    body = {
        "model": model,
        "system_instruction": instructions,
        "input": question,
        "store": False,
        "response_format": {"type": "text", "mime_type": "application/json", "schema": schema},
    }
    request = urllib.request.Request(
        "https://generativelanguage.googleapis.com/v1beta/interactions",
        data=json.dumps(body).encode("utf-8"),
        headers={"x-goog-api-key": api_key, "Content-Type": "application/json"},
    )
    with urllib.request.urlopen(request, timeout=60) as response:
        return answer_text(json.load(response))


def answer_text(response):
    for step in response["steps"]:
        if step["type"] == "model_output":
            return "".join(part.get("text", "") for part in step["content"])
    raise RuntimeError("The model sent no answer")


def read_reply(reply_text):
    reply = json.loads(reply_text)
    score = float(reply["sentiment"])
    if not 1 <= score <= 10:
        raise ValueError(f"The model returned a score of {score}, outside 1 to 10")
    return {
        "sentiment": int(score) if score.is_integer() else score,
        "key_signal": str(reply["key_signal"]),
        "action_item": str(reply["action_item"]),
    }


def score_by_words(headlines, up_words=UP_WORDS, down_words=DOWN_WORDS):
    up = {word.strip().lower() for word in up_words.split(",") if word.strip()}
    down = {word.strip().lower() for word in down_words.split(",") if word.strip()}
    good = bad = 0
    for headline in headlines:
        words = re.findall(r"[a-z]+", headline.lower())
        lean = sum(word in up for word in words) - sum(word in down for word in words)
        if lean > 0:
            good = good + 1
        elif lean < 0:
            bad = bad + 1
    score = 5.5 if good + bad == 0 else 5.5 + 4.5 * (good - bad) / (good + bad)
    score = math.floor(score * 10 + 0.5) / 10
    return {
        "sentiment": int(score) if score.is_integer() else score,
        "key_signal": f"{good} headlines lean up, {bad} lean down, {len(headlines) - good - bad} neutral",
        "action_item": "Read the headlines before you act on this",
    }


def write_message(result, settings, alert_at=ALERT_AT):
    if result["sentiment"] >= alert_at:
        return (
            f"📈 *News alert: {settings['topic']}*\n\n"
            f"Sentiment: {result['sentiment']}/10\n"
            f"Key Signal: {result['key_signal']}\n"
            f"Action: {result['action_item']}\n\n"
            f"Companies: {settings['companies']}"
        )
    return (
        f"📊 *No major movement: {settings['topic']}*\n"
        f"Sentiment: {result['sentiment']}/10\n"
        f"Key Signal: {result['key_signal']}"
    )


def post_to_slack(text, webhook_url):
    request = urllib.request.Request(
        webhook_url,
        data=json.dumps({"text": text}).encode("utf-8"),
        headers={"Content-Type": "application/json"},
    )
    with urllib.request.urlopen(request, timeout=20) as response:
        return response.status


def run(live=False, free=False, settings=SETTINGS, sample_reply="alert"):
    if live:
        api_key, webhook = os.environ["GEMINI_API_KEY"], os.environ["SLACK_WEBHOOK_URL"]
    if live or free:
        feed = fetch_feed(build_feed_url(settings["search_queries"]))
    else:
        feed = (HERE / "sample" / "feed.xml").read_text(encoding="utf-8")
    headlines = pull_headlines(feed)
    if not headlines:
        raise RuntimeError("The feed has no headlines. Try broader search terms.")
    if free:
        result = score_by_words(headlines)
    elif live:
        result = read_reply(ask_model(*build_prompt(settings["topic"], headlines), api_key))
    else:
        replies = json.loads((HERE / "sample" / "model_replies.json").read_text(encoding="utf-8"))
        result = read_reply(json.dumps(replies[sample_reply]))
    message = write_message(result, settings)
    if live:
        post_to_slack(message, webhook)
    return message


if __name__ == "__main__":
    print(run(live="--live" in sys.argv, free="--free" in sys.argv))
```
<!-- end -->

</details>

## Wire up the nodes

Now build the same thing in n8n. Each function becomes a node, and the lines between them do the job of `run`.

| Step | What goes in | What comes out | n8n node | Python |
| --- | --- | --- | --- | --- |
| 1 | The clock | A signal to start | Twice a day | the timer, see [Run it](#run-it) |
| 2 | Your choices | Topic, search terms, companies | Set the topic, search terms and companies | `SETTINGS` |
| 3 | Search terms | A long page of XML | Fetch the Google News feed | `build_feed_url`, `fetch_feed` |
| 4 | XML | 25 tidy headlines | Pull out the latest headlines | `pull_headlines` |
| 5 | Headlines | A score and two sentences | Analyse the headlines with AI | `build_prompt`, `ask_model`, `read_reply` |
| 6 | The score | A choice of route | Is sentiment 7 or higher? | the `if` in `write_message` |
| 7, 8 | The chosen route | A Slack message | Post a Slack alert, Post a Slack update | `write_message`, `post_to_slack` |

### Copy the whole workflow

Copy this, click a blank n8n canvas and paste with Ctrl+V, or Cmd+V on a Mac. All ten nodes appear, already joined up.

<details>
<summary><b>Show the full workflow JSON to copy</b></summary>

<!-- insert workflow -->
```json
{
  "name": "Check the news on any topic, score it with AI and post to Slack",
  "nodes": [
    {
      "name": "Twice a day",
      "type": "n8n-nodes-base.scheduleTrigger",
      "typeVersion": 1.3,
      "position": [
        0,
        112
      ],
      "parameters": {
        "rule": {
          "interval": [
            {
              "field": "hours",
              "hoursInterval": 12
            }
          ]
        }
      }
    },
    {
      "name": "Set the topic, search terms and companies",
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
              "id": "q",
              "name": "search_queries",
              "value": "NAND flash pricing 2026, SSD supply shortage, memory supercycle, AI storage demand",
              "type": "string"
            },
            {
              "id": "c",
              "name": "companies",
              "value": "SNDK, MU, WDC, STX, POET",
              "type": "string"
            }
          ]
        }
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
        "jsCode": "const xml = String($input.first().json.data || '');\nconst items = xml.split('<item>').slice(1, 26);\nconst clean = s => s.replace(/<!\\[CDATA\\[|\\]\\]>/g, '').replace(/&amp;/g, '&').replace(/&quot;/g, '\"').replace(/&#39;/g, \"'\").trim();\nconst headlines = items.map((block, i) => {\n  const title = clean((block.match(/<title>([\\s\\S]*?)<\\/title>/) || [])[1] || '');\n  const date = clean((block.match(/<pubDate>([\\s\\S]*?)<\\/pubDate>/) || [])[1] || '');\n  return (i + 1) + '. ' + title + (date ? ' (' + date.slice(5, 16) + ')' : '');\n}).filter(line => line.length > 4);\nconst settings = $('Set the topic, search terms and companies').first().json;\nreturn [{ json: { topic: settings.topic, companies: settings.companies, headlineCount: headlines.length, headlines: headlines.join('\\n') } }];"
      }
    },
    {
      "name": "Analyse the headlines with AI",
      "type": "@n8n/n8n-nodes-langchain.chainLlm",
      "typeVersion": 1.9,
      "position": [
        896,
        112
      ],
      "parameters": {
        "promptType": "define",
        "text": "=Analyze these headlines about {{ $json.topic }}:\n\n{{ $json.headlines }}",
        "hasOutputParser": true,
        "messages": {
          "messageValues": [
            {
              "type": "SystemMessagePromptTemplate",
              "message": "=You are an analyst who covers {{ $json.topic }}. Analyze these headlines for: 1) Pricing trends (bullish/bearish), 2) Supply-demand signals, 3) Key company moves, 4) Investment implications. Return a brief JSON summary with 'sentiment' (1-10), 'key_signal', and 'action_item'."
            }
          ]
        }
      },
      "retryOnFail": true
    },
    {
      "name": "Gemini Chat Model",
      "type": "@n8n/n8n-nodes-langchain.lmChatGoogleGemini",
      "typeVersion": 1.1,
      "position": [
        912,
        336
      ],
      "parameters": {
        "modelName": "models/gemini-3.5-flash-lite",
        "options": {}
      }
    },
    {
      "name": "Return sentiment, signal and action",
      "type": "@n8n/n8n-nodes-langchain.outputParserStructured",
      "typeVersion": 1.3,
      "position": [
        1040,
        336
      ],
      "parameters": {
        "schemaType": "fromJson",
        "jsonSchemaExample": "{ \"sentiment\": 7, \"key_signal\": \"Prices rose again this week as supply stays tight\", \"action_item\": \"Watch for supplier earnings guidance\" }"
      }
    },
    {
      "name": "Is sentiment 7 or higher?",
      "type": "n8n-nodes-base.if",
      "typeVersion": 2.3,
      "position": [
        1248,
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
              "leftValue": "={{ $json.output.sentiment }}",
              "operator": {
                "type": "number",
                "operation": "gte"
              },
              "rightValue": 7
            }
          ],
          "combinator": "and"
        }
      }
    },
    {
      "name": "Post a Slack alert",
      "type": "n8n-nodes-base.slack",
      "typeVersion": 2.4,
      "position": [
        1472,
        16
      ],
      "parameters": {
        "resource": "message",
        "operation": "post",
        "select": "channel",
        "channelId": {
          "__rl": true,
          "mode": "name",
          "value": "#news-alerts"
        },
        "messageType": "text",
        "text": "=📈 *News alert: {{ $(\"Pull out the latest headlines\").first().json.topic }}*\n\nSentiment: {{ $json.output.sentiment }}/10\nKey Signal: {{ $json.output.key_signal }}\nAction: {{ $json.output.action_item }}\n\nCompanies: {{ $(\"Pull out the latest headlines\").first().json.companies }}",
        "otherOptions": {
          "includeLinkToWorkflow": false
        }
      }
    },
    {
      "name": "Post a Slack update",
      "type": "n8n-nodes-base.slack",
      "typeVersion": 2.4,
      "position": [
        1472,
        208
      ],
      "parameters": {
        "resource": "message",
        "operation": "post",
        "select": "channel",
        "channelId": {
          "__rl": true,
          "mode": "name",
          "value": "#news-alerts"
        },
        "messageType": "text",
        "text": "=📊 *No major movement: {{ $(\"Pull out the latest headlines\").first().json.topic }}*\nSentiment: {{ $json.output.sentiment }}/10\nKey Signal: {{ $json.output.key_signal }}",
        "otherOptions": {
          "includeLinkToWorkflow": false
        }
      }
    }
  ],
  "connections": {
    "Twice a day": {
      "main": [
        [
          {
            "node": "Set the topic, search terms and companies",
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
            "node": "Analyse the headlines with AI",
            "type": "main",
            "index": 0
          }
        ]
      ]
    },
    "Analyse the headlines with AI": {
      "main": [
        [
          {
            "node": "Is sentiment 7 or higher?",
            "type": "main",
            "index": 0
          }
        ]
      ]
    },
    "Gemini Chat Model": {
      "ai_languageModel": [
        [
          {
            "node": "Analyse the headlines with AI",
            "type": "ai_languageModel",
            "index": 0
          }
        ]
      ]
    },
    "Return sentiment, signal and action": {
      "ai_outputParser": [
        [
          {
            "node": "Analyse the headlines with AI",
            "type": "ai_outputParser",
            "index": 0
          }
        ]
      ]
    },
    "Is sentiment 7 or higher?": {
      "main": [
        [
          {
            "node": "Post a Slack alert",
            "type": "main",
            "index": 0
          }
        ],
        [
          {
            "node": "Post a Slack update",
            "type": "main",
            "index": 0
          }
        ]
      ]
    },
    "Set the topic, search terms and companies": {
      "main": [
        [
          {
            "node": "Fetch the Google News feed",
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

Then open **Gemini Chat Model** and choose your Gemini credential. Open both Slack nodes, choose your Slack credential, and change `#news-alerts` to your own channel.

To learn how it fits together, open a second blank workflow and build it node by node. Each step below has its own JSON, which you paste the same way. Nodes pasted one at a time arrive unconnected, so drag a line from each one to the next. Keep the names as they are, because later nodes look up earlier ones by name.

### Step 1: start on a timer

<!-- insert node: Twice a day -->
```json
{
  "nodes": [
    {
      "name": "Twice a day",
      "type": "n8n-nodes-base.scheduleTrigger",
      "typeVersion": 1.3,
      "position": [
        0,
        112
      ],
      "parameters": {
        "rule": {
          "interval": [
            {
              "field": "hours",
              "hoursInterval": 12
            }
          ]
        }
      }
    }
  ],
  "connections": {}
}
```
<!-- end -->

Every n8n workflow begins with a trigger, and this one fires every 12 hours.

`rule.interval` is a list because a schedule can hold several rules. Add a second entry and the workflow runs on both. While you are building, ignore the timer and click **Execute workflow** to run it by hand.

### Step 2: put your choices in one place

<!-- insert node: Set the topic, search terms and companies -->
```json
{
  "nodes": [
    {
      "name": "Set the topic, search terms and companies",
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
              "id": "q",
              "name": "search_queries",
              "value": "NAND flash pricing 2026, SSD supply shortage, memory supercycle, AI storage demand",
              "type": "string"
            },
            {
              "id": "c",
              "name": "companies",
              "value": "SNDK, MU, WDC, STX, POET",
              "type": "string"
            }
          ]
        }
      }
    }
  ],
  "connections": {}
}
```
<!-- end -->

This node creates three pieces of text and gives each a name. It is `SETTINGS` from the Python version.

- `topic` is written the way you would say it, because it goes into the AI's instructions and the Slack heading.
- `search_queries` holds several searches separated by commas. The next step splits them.
- `companies` is only printed in the alert. The workflow never looks anything up about them.

You could type these values straight into the later nodes, and it would work. You would then have to hunt through four nodes to follow a different subject. Keeping what changes apart from what doesn't is a habit worth forming early.

### Step 3: fetch the news

<!-- insert node: Fetch the Google News feed -->
```json
{
  "nodes": [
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
    }
  ],
  "connections": {}
}
```
<!-- end -->

Google News offers its search results as RSS, a format made for programs to read. This node asks for that page.

The interesting part is the value of `q`. It is an expression, like the ones in [chapter 10](../foundations/10-n8n-run-it-by-itself.md), and it does the work of `build_feed_url`:

```js
$json.search_queries.split(",").map(s => "(" + s.trim() + ")").join(" OR ")
```

Read it from left to right:

| Piece | What it does | Result so far |
| --- | --- | --- |
| `$json.search_queries` | Takes the field from step 2 | `SSD supply shortage, memory supercycle` |
| `.split(",")` | Cuts the text at each comma | two pieces, the second starting with a space |
| `.map(s => "(" + s.trim() + ")")` | Trims the spaces and adds brackets to each piece | `(SSD supply shortage)` and `(memory supercycle)` |
| `.join(" OR ")` | Joins the pieces with OR | `(SSD supply shortage) OR (memory supercycle)` |

Without `OR`, Google looks for stories that mention every term at once and finds almost nothing.

The other settings matter too. `hl`, `gl` and `ceid` set the language and country. `responseFormat: text` keeps the page as plain text for step 4 to read. `timeout` gives up after 20 seconds, and `retryOnFail` tries again if the first request fails.

### Step 4: keep only the headlines

<!-- insert node: Pull out the latest headlines -->
```json
{
  "nodes": [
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
        "jsCode": "const xml = String($input.first().json.data || '');\nconst items = xml.split('<item>').slice(1, 26);\nconst clean = s => s.replace(/<!\\[CDATA\\[|\\]\\]>/g, '').replace(/&amp;/g, '&').replace(/&quot;/g, '\"').replace(/&#39;/g, \"'\").trim();\nconst headlines = items.map((block, i) => {\n  const title = clean((block.match(/<title>([\\s\\S]*?)<\\/title>/) || [])[1] || '');\n  const date = clean((block.match(/<pubDate>([\\s\\S]*?)<\\/pubDate>/) || [])[1] || '');\n  return (i + 1) + '. ' + title + (date ? ' (' + date.slice(5, 16) + ')' : '');\n}).filter(line => line.length > 4);\nconst settings = $('Set the topic, search terms and companies').first().json;\nreturn [{ json: { topic: settings.topic, companies: settings.companies, headlineCount: headlines.length, headlines: headlines.join('\\n') } }];"
      }
    }
  ],
  "connections": {}
}
```
<!-- end -->

This is the only node that holds a real program. It does the job of `pull_headlines`, in JavaScript. Here is the code laid out to read:

<!-- insert code: Pull out the latest headlines -->
```js
const xml = String($input.first().json.data || '');
const items = xml.split('<item>').slice(1, 26);
const clean = s => s.replace(/<!\[CDATA\[|\]\]>/g, '').replace(/&amp;/g, '&').replace(/&quot;/g, '"').replace(/&#39;/g, "'").trim();
const headlines = items.map((block, i) => {
  const title = clean((block.match(/<title>([\s\S]*?)<\/title>/) || [])[1] || '');
  const date = clean((block.match(/<pubDate>([\s\S]*?)<\/pubDate>/) || [])[1] || '');
  return (i + 1) + '. ' + title + (date ? ' (' + date.slice(5, 16) + ')' : '');
}).filter(line => line.length > 4);
const settings = $('Set the topic, search terms and companies').first().json;
return [{ json: { topic: settings.topic, companies: settings.companies, headlineCount: headlines.length, headlines: headlines.join('\n') } }];
```
<!-- end -->

**What arrives.** The feed is XML, where every value sits between an opening and a closing tag. One story looks like this, with the long parts cut:

```xml
<item>
  <title>Memory maker lifts contract prices - Example Wire</title>
  <link>https://...a very long address...</link>
  <pubDate>Mon, 21 Dec 2026 08:00:00 GMT</pubDate>
  <description>...a block of HTML...</description>
</item>
```

We want the title and the date, and nothing else.

**Line by line:**

1. `$input.first().json.data` takes the page of text from step 3. `String(... || '')` makes sure we have text even if nothing came back, so the next line cannot crash.
2. `xml.split('<item>')` cuts the page every time a story begins. The first piece is the feed's own title, so `slice(1, 26)` skips it and keeps the next 25.
3. `clean` is a small helper. In XML, `&` is written as `&amp;` and an apostrophe may be `&#39;`. The helper turns them back into normal characters and trims the ends.
4. `items.map(...)` runs the same steps on every story.
5. `block.match(/<title>([\s\S]*?)<\/title>/)` searches for a pattern. The brackets mark the part we want, and `[\s\S]*?` means "any characters, as few as possible", so it stops at the first closing tag.
6. `|| [])[1] || ''` covers a story with no title. A failed match gives back nothing, and asking nothing for its first part would crash.
7. `date.slice(5, 16)` turns `Mon, 21 Dec 2026 08:00:00 GMT` into `21 Dec 2026`.
8. `.filter(line => line.length > 4)` drops lines that hold a number and no headline.
9. `$('Set the topic, search terms and companies')` reaches back to step 2 by name, because the topic is not in the data that came from step 3.
10. The `return` line hands on one item holding everything the later steps need. n8n expects a list of items, each with its data under `json`.

**What leaves:**

```
1. Memory maker lifts contract prices - Example Wire (21 Dec 2026)
2. Analysts expect SSD supply to stay tight - Sample Business Daily (21 Dec 2026)
```

**Checkpoint.** Run the workflow and open this node. `headlineCount` should be above zero. If it is zero, your search terms are too narrow.

### Step 5: score the mood

<!-- insert node: Analyse the headlines with AI + Gemini Chat Model + Return sentiment, signal and action -->
```json
{
  "nodes": [
    {
      "name": "Analyse the headlines with AI",
      "type": "@n8n/n8n-nodes-langchain.chainLlm",
      "typeVersion": 1.9,
      "position": [
        896,
        112
      ],
      "parameters": {
        "promptType": "define",
        "text": "=Analyze these headlines about {{ $json.topic }}:\n\n{{ $json.headlines }}",
        "hasOutputParser": true,
        "messages": {
          "messageValues": [
            {
              "type": "SystemMessagePromptTemplate",
              "message": "=You are an analyst who covers {{ $json.topic }}. Analyze these headlines for: 1) Pricing trends (bullish/bearish), 2) Supply-demand signals, 3) Key company moves, 4) Investment implications. Return a brief JSON summary with 'sentiment' (1-10), 'key_signal', and 'action_item'."
            }
          ]
        }
      },
      "retryOnFail": true
    },
    {
      "name": "Gemini Chat Model",
      "type": "@n8n/n8n-nodes-langchain.lmChatGoogleGemini",
      "typeVersion": 1.1,
      "position": [
        912,
        336
      ],
      "parameters": {
        "modelName": "models/gemini-3.5-flash-lite",
        "options": {}
      }
    },
    {
      "name": "Return sentiment, signal and action",
      "type": "@n8n/n8n-nodes-langchain.outputParserStructured",
      "typeVersion": 1.3,
      "position": [
        1040,
        336
      ],
      "parameters": {
        "schemaType": "fromJson",
        "jsonSchemaExample": "{ \"sentiment\": 7, \"key_signal\": \"Prices rose again this week as supply stays tight\", \"action_item\": \"Watch for supplier earnings guidance\" }"
      }
    }
  ],
  "connections": {
    "Gemini Chat Model": {
      "ai_languageModel": [
        [
          {
            "node": "Analyse the headlines with AI",
            "type": "ai_languageModel",
            "index": 0
          }
        ]
      ]
    },
    "Return sentiment, signal and action": {
      "ai_outputParser": [
        [
          {
            "node": "Analyse the headlines with AI",
            "type": "ai_outputParser",
            "index": 0
          }
        ]
      ]
    }
  }
}
```
<!-- end -->

Three nodes arrive together, already joined. The chain holds the instructions, the model does the reading, and the parser fixes the shape of the answer.

**The instructions** are the same words as in `build_prompt`, with the same weakness: nothing says what 1 and 10 mean. If you added a sentence for your own subject, add it here too.

**The parser.** `jsonSchemaExample` shows the model one finished answer. The parser checks that the reply matches it and passes on real fields:

```json
{ "sentiment": 6.5, "key_signal": "...", "action_item": "..." }
```

Without it, the model might reply "I'd put this at around a six or seven". You can read that, but step 6 can't compare it with 7.

**What came back.** On a live run the model scored 25 headlines at 6.5, and its key signal began: "The memory market is experiencing a severe structural divergence". AI demand was pushing one kind of memory up while weak consumer demand pulled another down, which is why the score landed near the middle. The sentence often tells you more than the number.

### Step 6: choose a route

<!-- insert node: Is sentiment 7 or higher? -->
```json
{
  "nodes": [
    {
      "name": "Is sentiment 7 or higher?",
      "type": "n8n-nodes-base.if",
      "typeVersion": 2.3,
      "position": [
        1248,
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
              "leftValue": "={{ $json.output.sentiment }}",
              "operator": {
                "type": "number",
                "operation": "gte"
              },
              "rightValue": 7
            }
          ],
          "combinator": "and"
        }
      }
    }
  ],
  "connections": {}
}
```
<!-- end -->

The node compares `{{ $json.output.sentiment }}` with 7. `gte` stands for "greater than or equal to", so exactly 7 counts as an alert. A true result leaves by the top output and a false one by the bottom.

`typeValidation: loose` lets the comparison work even if the number arrives as text.

The model never decides whether to alert you. It supplies a score, and a rule you can read makes the decision. When you get too many alerts you change 7 to 8, which is far easier than persuading a model to be less excitable.

### Step 7: send the alert

<!-- insert node: Post a Slack alert -->
```json
{
  "nodes": [
    {
      "name": "Post a Slack alert",
      "type": "n8n-nodes-base.slack",
      "typeVersion": 2.4,
      "position": [
        1472,
        16
      ],
      "parameters": {
        "resource": "message",
        "operation": "post",
        "select": "channel",
        "channelId": {
          "__rl": true,
          "mode": "name",
          "value": "#news-alerts"
        },
        "messageType": "text",
        "text": "=📈 *News alert: {{ $(\"Pull out the latest headlines\").first().json.topic }}*\n\nSentiment: {{ $json.output.sentiment }}/10\nKey Signal: {{ $json.output.key_signal }}\nAction: {{ $json.output.action_item }}\n\nCompanies: {{ $(\"Pull out the latest headlines\").first().json.companies }}",
        "otherOptions": {
          "includeLinkToWorkflow": false
        }
      }
    }
  ],
  "connections": {}
}
```
<!-- end -->

Connect this to the **true** output. The message mixes fixed words with expressions from two places:

- `$json.output...` is the answer from step 5, which has just arrived.
- `$("Pull out the latest headlines").first().json.topic` reaches back to step 4, because the AI's answer does not contain the topic.

The asterisks make the heading bold in Slack.

### Step 8: send the quiet update

<!-- insert node: Post a Slack update -->
```json
{
  "nodes": [
    {
      "name": "Post a Slack update",
      "type": "n8n-nodes-base.slack",
      "typeVersion": 2.4,
      "position": [
        1472,
        208
      ],
      "parameters": {
        "resource": "message",
        "operation": "post",
        "select": "channel",
        "channelId": {
          "__rl": true,
          "mode": "name",
          "value": "#news-alerts"
        },
        "messageType": "text",
        "text": "=📊 *No major movement: {{ $(\"Pull out the latest headlines\").first().json.topic }}*\nSentiment: {{ $json.output.sentiment }}/10\nKey Signal: {{ $json.output.key_signal }}",
        "otherOptions": {
          "includeLinkToWorkflow": false
        }
      }
    }
  ],
  "connections": {}
}
```
<!-- end -->

Connect this to the **false** output. It leaves out the action on purpose, since a suggested action every twelve hours soon becomes noise. It still sends something, so you know the monitor is alive.

### Why it is built this way

**Each part has one job.** Fetching, tidying, judging, deciding and sending are separate. When something breaks you can see which part it was, and you can replace one without touching the rest. The free version proves it: it swaps the scoring step and leaves the others alone.

**AI does the one step that needs it.** Fetching a page and comparing two numbers are jobs for ordinary code, which is free and gives the same answer every time.

**The score is an opinion.** Run it again an hour later and it may move by a point. Treat 7 as a prompt to go and read, and never as financial advice.

## Run it

Go in this order, and move on only when each stage gives you what you expect.

### 1. Practice run

```
git clone https://github.com/HackrLife/Automations.git
cd Automations/news-tracker
python news_tracker.py
```

**You should see** an alert with a score of 8. It is printed, and nothing is sent.

### 2. Real news, still free

```
python news_tracker.py --free
```

In n8n, run the [free version](#free-in-n8n). **You should see** today's news on your subject, scored by counting words.

### 3. The full version

In n8n, click **Execute workflow**. In Python:

```
export GEMINI_API_KEY="your key"
export SLACK_WEBHOOK_URL="your webhook address"
python news_tracker.py --live
```

On Windows PowerShell, use `$env:GEMINI_API_KEY="your key"` in place of `export`.

**You should see** one message in your Slack channel. Read the headlines yourself and decide whether you agree with the score.

To see the other message in n8n, change the 7 in the If node to 1, which always sends the alert, or to 11, which never does. Change it back afterwards.

### 4. Leave it running

**In n8n**, switch the workflow on. Two runs a day use about 60 executions a month.

**In Python**, use your computer's timer. On a Mac or Linux machine, run `crontab -e` and add these lines for 8am and 8pm:

```
GEMINI_API_KEY=your key
SLACK_WEBHOOK_URL=your webhook address
0 8,20 * * * cd /path/to/news-tracker && python3 news_tracker.py --live
```

If a day passes with no message at all, something has failed. Look at the log.

### What it costs

The free versions cost nothing to run on Colab's free plan or a self-hosted n8n. In the live test of the full version, one run used about 1,400 tokens in and 150 out. A token is roughly three-quarters of a word. Multiply by 60 runs a month and check the total against [Google's current prices](https://ai.google.dev/gemini-api/docs/pricing).

You also save by starting from these files. Asking an AI assistant to write them again uses up credits, and importing them doesn't.

### Did it solve the problem?

Go back to the sixth question. For two weeks, read the same headlines and write down your own score beside the tracker's. If you agree most days, keep it. If you don't, look at which stories pulled you apart, then change the search terms or the prompt.

## Common problems and fixes

| What you see | Why | Fix |
| --- | --- | --- |
| No headlines | The search terms are too narrow | Use two or three words per term |
| "Referenced node doesn't exist" in n8n | A node was renamed | Restore the name used in this lesson |
| `channel_not_found` in n8n | The bot is not in the channel | Type `/invite @your-bot-name` in the channel |
| Every run takes the same route | The If node is not reading the score | Check that it says `$json.output.sentiment`, with `output` in the middle |
| `KeyError: 'GEMINI_API_KEY'` in Python | The variable is not set in this terminal | Set it, then run again |
| The free version alerts too often | Common words such as "demand" are counted as good news | Shorten the list of up words, or raise the threshold |
| HTTP error 400, 401 or 403 from Gemini | The key is wrong, or has been revoked | Make a new key in Google AI Studio |
| `FileNotFoundError` for `feed.xml` | The notebook was opened from another folder | Open it from the `news-tracker` folder |
| Model not found | The model has been retired | Use any current small model |

## Test yourself

Try to answer each one before you open it.

<details>
<summary>1. "I want AI to help with our news." What would you ask first?</summary>

What decision it should help with. Until you know that, you can't say what should go in, what should come out, or whether it worked.
</details>

<details>
<summary>2. Why did the word count and Gemini disagree about the same headlines?</summary>

The word count sees words without their meaning. A day of split news still contains plenty of "demand" and "record", so it scored too high.
</details>

<details>
<summary>3. Why test on invented headlines when real ones are free?</summary>

They never change, so if the result is different you know that your code caused it.
</details>

<details>
<summary>4. Why does step 4 start at 1 in <code>slice(1, 26)</code> and not at 0?</summary>

Piece 0 is everything before the first story: the feed's own title and details. Starting at 1 skips it.
</details>

<details>
<summary>5. What would happen if you removed the parser in step 5?</summary>

The model's reply would arrive as one block of text. `$json.output.sentiment` would be empty, so the If node would have no number to compare.
</details>

<details>
<summary>6. You want fewer alerts. Should you change the prompt or the If node?</summary>

The If node. Raising 7 to 8 has an effect you can predict. Changing the prompt alters how every score is worked out, and you would have to test it again.
</details>

<details>
<summary>7. The Python version checks that the score is between 1 and 10. Where would you add that in n8n?</summary>

Between step 5 and step 6, with another If node or a short Code node that stops the run when the score is out of range.
</details>

## Practice work

Do the first, then choose one of the others.

**1. Fix the blind spot.** A score of 2 currently arrives looking like a quiet day, which is the worst possible moment to be calm. The [exercise](exercise/README.md) asks you to add a warning, with solutions in Python and n8n.

**2. Make it yours.** Choose a subject you follow. Answer the six questions, write the one-sentence version, then change the settings and run it free for a week.

**3. Improve the free score.** Find three headlines it reads wrongly and change the word lists. Does the fix break anything that worked before?

**You have done it well if** you could explain to Priya, without using the word "code", why it alerted her or why it didn't.
