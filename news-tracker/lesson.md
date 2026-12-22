# Lesson: track the news on any topic

[Course home](../COURSE.md) · [Workflow file](workflow.json) · [Notebook](notebook.ipynb) · [Python script](news_tracker.py) · [Exercise](exercise/README.md)

**In a hurry?** [Copy the whole n8n workflow](#copy-the-whole-workflow) or [copy the whole Python script](#copy-the-whole-script).

## The situation

Priya buys parts for a company that makes rugged tablets. Memory chips are one of her biggest costs, and she agrees prices with suppliers every quarter. If prices are about to rise she wants to order early, and if they are about to fall she wants to wait.

The clues are in the news. A factory opens late, a supplier raises its forecast, a big customer signs a long contract. No single story settles it, but twenty-five headlines read together usually lean one way.

Reading them is dull work, so it gets skipped in a busy week, and a busy week is when prices move. She has tried news alerts, which send her every story and leave the judgement to her. By Thursday she has stopped opening them.

What she wants is a colleague who skims everything twice a day and speaks up only when the picture changes. That is what you are going to build.

Priya is invented, but the problem is common. The same build works for:

| Who | What they would follow | What an alert would prompt |
| --- | --- | --- |
| A sales manager | A sector they sell into | Calling customers while budgets are open |
| A small exporter | Shipping rates and port delays | Booking space early |
| A founder | Three named competitors | Reading a launch properly the day it lands |
| A policy officer | One regulation | Briefing colleagues before the meeting |

### When not to use it

- **When one missed story would be serious.** This reads headlines and misses things. Safety notices and legal deadlines need a dedicated source.
- **When you need the reason behind a move.** Headlines give you the direction, and the article gives you the cause.
- **When hardly anyone writes about the subject.** With four headlines a week there is no pattern to read.

## What you will build

A monitor that runs twice a day. It fetches the latest headlines on your subject, asks an AI model to score the mood from 1 to 10, and posts to Slack. Seven or more sends an alert with a suggested action. Anything lower sends a two-line update.

**Level:** beginner · **Time:** about 60 minutes for one version, 100 for both

## What you will learn

- How to read a public news feed without an account or a key
- How to cut more than 100,000 characters of clutter down to the part a model needs
- How to write a prompt, and how to spot what a prompt leaves out
- How to make a model answer in fixed fields, so that code can act on the answer
- How to send a result down one of two routes
- How the same idea looks in n8n and in Python

## What you need

| | n8n version | Python version |
| --- | --- | --- |
| To practise | n8n, cloud or self-hosted, plus the two accounts below | Python 3.9 or later. No accounts |
| To run it for real | A Gemini API key and a Slack login | A Gemini API key and a Slack incoming webhook |

You create a Gemini key in [Google AI Studio](https://aistudio.google.com/apikey). The lesson uses Gemini 3.5 Flash-Lite, a small, fast model that suits short jobs like this one.

The Python version comes with a practice feed and practice model replies, so you can finish it before you sign up for anything. The headlines in the practice feed are invented.

## The flow at a glance

```mermaid
flowchart LR
  A[Timer] --> B[Settings]
  B --> C[Fetch the news feed]
  C --> D[Pull out headlines]
  D --> E[Score with AI]
  E --> F{7 or higher?}
  F -- yes --> G[Slack alert]
  F -- no --> H[Slack update]
```

| Step | What goes in | What comes out | n8n node | Python function |
| --- | --- | --- | --- | --- |
| 1 | The clock | A signal to start | Twice a day | none, see [Run it for real](#run-it-for-real) |
| 2 | Your choices | Topic, search terms, companies | Set the topic, search terms and companies | `SETTINGS` |
| 3 | Search terms | A long page of XML | Fetch the Google News feed | `build_feed_url`, `fetch_feed` |
| 4 | XML | 25 tidy headlines | Pull out the latest headlines | `pull_headlines` |
| 5 | Headlines | A score and two sentences | Analyse the headlines with AI | `build_prompt`, `ask_model`, `answer_text`, `read_reply` |
| 6 | The score | A choice of route | Is sentiment 7 or higher? | the `if` in `write_message` |
| 7, 8 | The chosen route | A Slack message | Post a Slack alert, Post a Slack update | `write_message`, `post_to_slack` |

## Build it in n8n

### Copy the whole workflow

Use the copy button in the top right of the block. In n8n, open a blank workflow, click the empty canvas and paste with Ctrl+V, or Cmd+V on a Mac. All ten nodes appear, already joined up.

<details>
<summary><b>Show the full workflow JSON</b></summary>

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

Then do three things:

1. Open **Gemini Chat Model** and choose your Gemini credential.
2. Open both Slack nodes, choose your Slack credential, and change `#news-alerts` to your own channel.
3. Click **Execute workflow**.

If you only wanted the tool, you can stop here. To understand it, open a second blank workflow and build it node by node. Each step below has its own JSON, which you paste the same way. Nodes pasted one at a time arrive unconnected, so drag a line from each one to the next.

Keep the node names exactly as they are. Later nodes look up earlier ones by name, and a renamed node breaks that link.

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

This node creates three pieces of text and gives each a name. In n8n a named piece of data is called a field.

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

The interesting part is the value of `q`. Anything inside double curly brackets is an expression, a small piece of JavaScript that n8n works out as it runs:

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

This is the only node that holds a real program. Here is the same code laid out to read:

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

**The instructions.** The system message sets the model's role and its task. The user message carries the headlines.

<!-- insert prompt -->
System message:

```
You are an analyst who covers {{ $json.topic }}. Analyze these headlines for: 1) Pricing trends (bullish/bearish), 2) Supply-demand signals, 3) Key company moves, 4) Investment implications. Return a brief JSON summary with 'sentiment' (1-10), 'key_signal', and 'action_item'.
```

User message:

```
Analyze these headlines about {{ $json.topic }}:

{{ $json.headlines }}
```
<!-- end -->

It does four useful things. It gives the model a role, so it reads as an analyst would. It names four things to look for, which stops it summarising whatever comes first. It asks for something brief. And it names the three fields it wants back.

It also leaves something out: it never says what 1 and 10 mean. Is a 9 good for people who sell memory, or for people who buy it? The model has to guess, and with these instructions it reads like an investor, for whom rising prices are welcome. Priya wants the opposite. To fix that for your own use, add a sentence to the end of the system message:

```
Score from the point of view of a company that buys memory chips: 1 means prices are about to jump, 10 means prices are about to fall.
```

Whenever you ask a model for a number, say what the ends of the scale mean.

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

**Checkpoint.** Run it once and see which message arrives. To see the other one, change the 7 in step 6 to 1, which always sends the alert, or to 11, which never does. Change it back afterwards.

## Build it in Python

Python shows you what the nodes were doing. Start with a practice run, which needs no accounts:

```
git clone https://github.com/HackrLife/Automations.git
cd Automations/news-tracker
python news_tracker.py
```

It prints a Slack message with a score of 8. To build it piece by piece and see each result, open [`notebook.ipynb`](notebook.ipynb) from the same folder.

### Copy the whole script

Everything here comes with Python, so there is nothing to install.

<details>
<summary><b>Show the full Python script</b></summary>

<!-- insert script -->
```python
"""News Tracker: check the news on any topic, score it with AI and post to Slack.

The Python twin of workflow.json. Needs Python 3.9 or later and nothing else.

  python news_tracker.py            practice run on the sample files, no accounts needed
  python news_tracker.py --live     real news, a real model and a real Slack message

A live run reads two environment variables: GEMINI_API_KEY and SLACK_WEBHOOK_URL.
"""
import json
import os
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


def run(live=False, settings=SETTINGS, sample_reply="alert"):
    if live:
        api_key, webhook = os.environ["GEMINI_API_KEY"], os.environ["SLACK_WEBHOOK_URL"]
        feed = fetch_feed(build_feed_url(settings["search_queries"]))
    else:
        feed = (HERE / "sample" / "feed.xml").read_text(encoding="utf-8")
    headlines = pull_headlines(feed)
    if not headlines:
        raise RuntimeError("The feed has no headlines. Try broader search terms.")
    if live:
        reply = ask_model(*build_prompt(settings["topic"], headlines), api_key)
    else:
        replies = json.loads((HERE / "sample" / "model_replies.json").read_text(encoding="utf-8"))
        reply = json.dumps(replies[sample_reply])
    message = write_message(read_reply(reply), settings)
    if live:
        post_to_slack(message, webhook)
    return message


if __name__ == "__main__":
    print(run(live="--live" in sys.argv))
```
<!-- end -->

</details>

### Settings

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

`SETTINGS` is a dictionary: names on the left, values on the right. It does the job of the node in step 2. The threshold and the number of headlines have names as well, so you will not have to search for a stray 7 later.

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

`build_feed_url` does what the expression did in step 3. The line `[t.strip() for t in search_queries.split(",") if t.strip()]` is a list comprehension: split at the commas, trim each piece, and leave out any that are empty.

`urlencode` makes the text safe to use in a web address, where spaces and brackets are not allowed. n8n did that without telling you.

`fetch_feed` downloads the page. `with` closes the connection when it is finished, and `decode` turns the raw bytes into text.

### Pull out the headlines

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

This is shorter than the JavaScript because Python can read XML properly. `ET.fromstring` turns the text into a tree, and `findall("./channel/item")` picks out every story. There are no patterns to write and no `&amp;` to repair.

`[:limit]` keeps the first 25, `enumerate(..., 1)` numbers them from 1, and `[5:16]` cuts the date exactly as the n8n version does. Given the same feed, the two versions produce the same list.

### Write the prompt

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

These are the same words as in n8n. The `f` before a string lets you drop a value into it with curly brackets. The function hands back two pieces of text, the instructions and the question.

### Ask the model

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

The chain, the model and the parser in n8n come down to one web request.

- `schema` describes the answer: one number and two pieces of text, all required. It does the parser's job, and Gemini follows it as it writes.
- `system_instruction` and `input` carry the two halves of the prompt.
- `store: False` tells the API not to save the exchange so that it can be continued later. We never need to.
- The key travels in a header, separate from the content, so it does not end up in the web address or your logs.

The response lists the steps the model took. `answer_text` looks for the one marked `model_output` and returns its text. If there isn't one, it stops with a clear message.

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

A reply can have the right shape and still be wrong. The schema guarantees a number, and 47 is a number. This function checks that the score is between 1 and 10, and stops the run if it isn't. The n8n version has no such check, so here the Python one is stricter.

The `is_integer` line is cosmetic: it prints `8` rather than `8.0`.

### Choose the message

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

The If node and the text of both Slack nodes live in one function. `>=` is the same test as `gte`. Once a function reaches `return` it stops, so the quiet message is only written when the alert is not.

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

### Put it together

<!-- insert python: run -->
```python
def run(live=False, settings=SETTINGS, sample_reply="alert"):
    if live:
        api_key, webhook = os.environ["GEMINI_API_KEY"], os.environ["SLACK_WEBHOOK_URL"]
        feed = fetch_feed(build_feed_url(settings["search_queries"]))
    else:
        feed = (HERE / "sample" / "feed.xml").read_text(encoding="utf-8")
    headlines = pull_headlines(feed)
    if not headlines:
        raise RuntimeError("The feed has no headlines. Try broader search terms.")
    if live:
        reply = ask_model(*build_prompt(settings["topic"], headlines), api_key)
    else:
        replies = json.loads((HERE / "sample" / "model_replies.json").read_text(encoding="utf-8"))
        reply = json.dumps(replies[sample_reply])
    message = write_message(read_reply(reply), settings)
    if live:
        post_to_slack(message, webhook)
    return message
```
<!-- end -->

`run` calls the pieces in order, much as the lines on the canvas join the nodes. The `live` switch decides whether to use real services or the practice files. Everything between them is the same code, so a practice run is a fair test of the real one.

## Why it works

**The model reads headlines and nothing else.** The raw feed carries a long link and a block of HTML for every story. Sending all of it would cost more and bury the useful part.

**Each part has one job.** Fetching, tidying, judging, deciding and sending are separate. When something breaks you can see which part it was, and you can replace one without touching the rest.

**AI does the one step that needs it.** Fetching a page and comparing two numbers are jobs for ordinary code, which is free and gives the same answer every time. Only the reading calls for judgement.

**The score is an opinion.** Run it again an hour later and it may move by a point. Treat 7 as a prompt to go and read, and never as financial advice.

## Run it for real

**In n8n**, switch the workflow on and the schedule takes over. Two runs a day use about 60 executions a month.

**In Python**, three things that n8n handled become your job.

**1. Keys.** Set them as environment variables. Never type them into the notebook or save them in a file you might share.

```
export GEMINI_API_KEY="your key"
export SLACK_WEBHOOK_URL="your webhook address"
python news_tracker.py --live
```

On Windows PowerShell, use `$env:GEMINI_API_KEY="your key"` instead.

**2. A timer.** On a Mac or Linux machine, run `crontab -e` and add these lines, which run it at 8am and 8pm:

```
GEMINI_API_KEY=your key
SLACK_WEBHOOK_URL=your webhook address
0 8,20 * * * cd /path/to/news-tracker && python3 news_tracker.py --live
```

Cron can't see the variables you set in a terminal, so they go in the crontab as well.

**3. Failures.** A failed run stops with an error and sends nothing to Slack. If a day passes with no message at all, check the log.

**What it costs.** In the live test, one run used about 1,400 tokens in and 150 out. A token is roughly three-quarters of a word. Multiply by 60 runs a month and check the total against [Google's current prices](https://ai.google.dev/gemini-api/docs/pricing).

## Common problems and fixes

| What you see | Why | Fix |
| --- | --- | --- |
| No headlines | The search terms are too narrow | Use two or three words per term |
| "Referenced node doesn't exist" in n8n | A node was renamed | Restore the name used in this lesson |
| `channel_not_found` in n8n | The bot is not in the channel | Type `/invite @your-bot-name` in the channel |
| Every run takes the same route | The If node is not reading the score | Check that it says `$json.output.sentiment`, with `output` in the middle |
| `KeyError: 'GEMINI_API_KEY'` in Python | The variable is not set in this terminal | Set it, then run again |
| HTTP error 400, 401 or 403 from Gemini | The key is wrong, or has been revoked | Make a new key in Google AI Studio |
| `FileNotFoundError` for `feed.xml` | The notebook was opened from another folder | Open it from the `news-tracker` folder |
| Model not found | The model has been retired | Use any current small model |

## Check your understanding

Try to answer each one before you open it.

<details>
<summary>Why does step 4 start at 1 in <code>slice(1, 26)</code> and not at 0?</summary>

Piece 0 is everything before the first story: the feed's own title and details. Starting at 1 skips it.
</details>

<details>
<summary>What would happen if you removed the parser in step 5?</summary>

The model's reply would arrive as one block of text. `$json.output.sentiment` would be empty, so the If node would have no number to compare.
</details>

<details>
<summary>You want fewer alerts. Should you change the prompt or the If node?</summary>

The If node. Raising 7 to 8 has an effect you can predict. Changing the prompt alters how every score is worked out, and you would have to test it again.
</details>

<details>
<summary>The Python version checks that the score is between 1 and 10. Where would you add that in n8n?</summary>

Between step 5 and step 6, with another If node or a short Code node that stops the run when the score is out of range.
</details>

## Your turn

The monitor has no way of telling you that the news has turned bad: a score of 2 arrives looking like a quiet day. The [exercise](exercise/README.md) asks you to fix that, with a solution in both versions.

Once that works, point the monitor at a subject you follow. Change the three values in step 2, and add a sentence to the prompt saying what 1 and 10 mean to you.
