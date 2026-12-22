# Chapter 10: Run it by itself

[Course home](../COURSE.md) · Back: [Chapter 9](09-data-from-the-web.md) · Next: [the final test](final-test.md)

**Time:** 75 minutes · **You need:** n8n. The [self-hosted Community Edition](https://docs.n8n.io/hosting/) is free, and n8n Cloud has a free trial

## Start here

Your pipelines work, and you still have to press the button. This chapter gives that job to a tool called **n8n**. You say it "n-eight-n".

It runs the same kind of pipeline as chapter 6, and you don't write any code. You put boxes on a canvas and join them with lines. It can also do what a notebook can't: run at 7 every morning while you sleep, and log in to apps such as Gmail and Slack.

You need nothing but an n8n you can open. There are no keys or logins in this chapter.

## Copy these three first

**1. Get them running.** Open the JSON below and use the copy button in its corner. In n8n, create a new workflow, click the empty canvas and paste with **Ctrl and V**, or **Cmd and V** on a Mac. Then press the button to execute the workflow.

<details>
<summary><b>Show the workflow JSON to copy</b></summary>

<!-- insert file: three-examples.json -->
```json
{
  "name": "Three examples to copy and one to finish",
  "nodes": [
    {
      "name": "Click to run",
      "type": "n8n-nodes-base.manualTrigger",
      "typeVersion": 1,
      "position": [
        0,
        300
      ],
      "parameters": {}
    },
    {
      "name": "1. The order",
      "type": "n8n-nodes-base.set",
      "typeVersion": 3.4,
      "position": [
        260,
        0
      ],
      "parameters": {
        "mode": "manual",
        "includeOtherFields": false,
        "assignments": {
          "assignments": [
            {
              "id": "customer",
              "name": "customer",
              "value": "The Daily Grind",
              "type": "string"
            },
            {
              "id": "quantity",
              "name": "quantity",
              "value": 12,
              "type": "number"
            },
            {
              "id": "unit_price",
              "name": "unit_price",
              "value": 18.5,
              "type": "number"
            },
            {
              "id": "paid",
              "name": "paid",
              "value": "no",
              "type": "string"
            }
          ]
        },
        "options": {}
      }
    },
    {
      "name": "1. Not paid?",
      "type": "n8n-nodes-base.if",
      "typeVersion": 2.3,
      "position": [
        500,
        0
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
              "id": "question",
              "leftValue": "={{ $json.paid }}",
              "operator": {
                "type": "string",
                "operation": "equals"
              },
              "rightValue": "no"
            }
          ],
          "combinator": "and"
        },
        "options": {}
      }
    },
    {
      "name": "1. Reminder",
      "type": "n8n-nodes-base.set",
      "typeVersion": 3.4,
      "position": [
        740,
        0
      ],
      "parameters": {
        "mode": "manual",
        "includeOtherFields": false,
        "assignments": {
          "assignments": [
            {
              "id": "message",
              "name": "message",
              "value": "={{ $json.customer }} owes ${{ $json.quantity * $json.unit_price }}",
              "type": "string"
            }
          ]
        },
        "options": {}
      }
    },
    {
      "name": "2. The expense",
      "type": "n8n-nodes-base.set",
      "typeVersion": 3.4,
      "position": [
        260,
        200
      ],
      "parameters": {
        "mode": "manual",
        "includeOtherFields": false,
        "assignments": {
          "assignments": [
            {
              "id": "item",
              "name": "item",
              "value": "Taxi to the airport",
              "type": "string"
            },
            {
              "id": "amount",
              "name": "amount",
              "value": 42,
              "type": "number"
            },
            {
              "id": "claimed",
              "name": "claimed",
              "value": "no",
              "type": "string"
            }
          ]
        },
        "options": {}
      }
    },
    {
      "name": "2. Not claimed?",
      "type": "n8n-nodes-base.if",
      "typeVersion": 2.3,
      "position": [
        500,
        200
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
              "id": "question",
              "leftValue": "={{ $json.claimed }}",
              "operator": {
                "type": "string",
                "operation": "equals"
              },
              "rightValue": "no"
            }
          ],
          "combinator": "and"
        },
        "options": {}
      }
    },
    {
      "name": "2. To claim",
      "type": "n8n-nodes-base.set",
      "typeVersion": 3.4,
      "position": [
        740,
        200
      ],
      "parameters": {
        "mode": "manual",
        "includeOtherFields": false,
        "assignments": {
          "assignments": [
            {
              "id": "message",
              "name": "message",
              "value": "=Please claim ${{ $json.amount }} for: {{ $json.item }}",
              "type": "string"
            }
          ]
        },
        "options": {}
      }
    },
    {
      "name": "3. The booking",
      "type": "n8n-nodes-base.set",
      "typeVersion": 3.4,
      "position": [
        260,
        400
      ],
      "parameters": {
        "mode": "manual",
        "includeOtherFields": false,
        "assignments": {
          "assignments": [
            {
              "id": "client",
              "name": "client",
              "value": "Priya",
              "type": "string"
            },
            {
              "id": "service",
              "name": "service",
              "value": "haircut",
              "type": "string"
            },
            {
              "id": "date",
              "name": "date",
              "value": "2026-11-06",
              "type": "string"
            },
            {
              "id": "confirmed",
              "name": "confirmed",
              "value": "no",
              "type": "string"
            }
          ]
        },
        "options": {}
      }
    },
    {
      "name": "3. Not confirmed?",
      "type": "n8n-nodes-base.if",
      "typeVersion": 2.3,
      "position": [
        500,
        400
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
              "id": "question",
              "leftValue": "={{ $json.confirmed }}",
              "operator": {
                "type": "string",
                "operation": "equals"
              },
              "rightValue": "no"
            }
          ],
          "combinator": "and"
        },
        "options": {}
      }
    },
    {
      "name": "3. Message",
      "type": "n8n-nodes-base.set",
      "typeVersion": 3.4,
      "position": [
        740,
        400
      ],
      "parameters": {
        "mode": "manual",
        "includeOtherFields": false,
        "assignments": {
          "assignments": [
            {
              "id": "message",
              "name": "message",
              "value": "=Hi {{ $json.client }}, is your {{ $json.service }} on {{ $json.date }} still on?",
              "type": "string"
            }
          ]
        },
        "options": {}
      }
    },
    {
      "name": "4. The library book",
      "type": "n8n-nodes-base.set",
      "typeVersion": 3.4,
      "position": [
        260,
        600
      ],
      "parameters": {
        "mode": "manual",
        "includeOtherFields": false,
        "assignments": {
          "assignments": [
            {
              "id": "borrower",
              "name": "borrower",
              "value": "Sam",
              "type": "string"
            },
            {
              "id": "book",
              "name": "book",
              "value": "Dune",
              "type": "string"
            },
            {
              "id": "days_late",
              "name": "days_late",
              "value": 3,
              "type": "number"
            },
            {
              "id": "returned",
              "name": "returned",
              "value": "no",
              "type": "string"
            }
          ]
        },
        "options": {}
      }
    },
    {
      "name": "4. Not returned?",
      "type": "n8n-nodes-base.if",
      "typeVersion": 2.3,
      "position": [
        500,
        600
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
              "id": "question",
              "leftValue": "={{ $json.returned }}",
              "operator": {
                "type": "string",
                "operation": "equals"
              },
              "rightValue": "no"
            }
          ],
          "combinator": "and"
        },
        "options": {}
      }
    },
    {
      "name": "4. Your turn",
      "type": "n8n-nodes-base.set",
      "typeVersion": 3.4,
      "position": [
        740,
        600
      ],
      "parameters": {
        "mode": "manual",
        "includeOtherFields": false,
        "assignments": {
          "assignments": [
            {
              "id": "message",
              "name": "message",
              "value": "CHANGE ME",
              "type": "string"
            }
          ]
        },
        "options": {}
      }
    }
  ],
  "connections": {
    "Click to run": {
      "main": [
        [
          {
            "node": "1. The order",
            "type": "main",
            "index": 0
          },
          {
            "node": "2. The expense",
            "type": "main",
            "index": 0
          },
          {
            "node": "3. The booking",
            "type": "main",
            "index": 0
          },
          {
            "node": "4. The library book",
            "type": "main",
            "index": 0
          }
        ]
      ]
    },
    "1. The order": {
      "main": [
        [
          {
            "node": "1. Not paid?",
            "type": "main",
            "index": 0
          }
        ]
      ]
    },
    "1. Not paid?": {
      "main": [
        [
          {
            "node": "1. Reminder",
            "type": "main",
            "index": 0
          }
        ]
      ]
    },
    "2. The expense": {
      "main": [
        [
          {
            "node": "2. Not claimed?",
            "type": "main",
            "index": 0
          }
        ]
      ]
    },
    "2. Not claimed?": {
      "main": [
        [
          {
            "node": "2. To claim",
            "type": "main",
            "index": 0
          }
        ]
      ]
    },
    "3. The booking": {
      "main": [
        [
          {
            "node": "3. Not confirmed?",
            "type": "main",
            "index": 0
          }
        ]
      ]
    },
    "3. Not confirmed?": {
      "main": [
        [
          {
            "node": "3. Message",
            "type": "main",
            "index": 0
          }
        ]
      ]
    },
    "4. The library book": {
      "main": [
        [
          {
            "node": "4. Not returned?",
            "type": "main",
            "index": 0
          }
        ]
      ]
    },
    "4. Not returned?": {
      "main": [
        [
          {
            "node": "4. Your turn",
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

You will see four rows. The first three are finished. Each has three boxes:

| | Read: the facts | Pick: the question | Do: the result |
| --- | --- | --- | --- |
| **Example 1: an order** | The Daily Grind, 12 bags at 18.50, not paid | Is `paid` equal to `no`? | `The Daily Grind owes $222` |
| **Example 2: an expense** | Taxi to the airport, 42, not claimed | Is `claimed` equal to `no`? | `Please claim $42 for: Taxi to the airport` |
| **Example 3: a booking** | Priya, haircut, 6 November, not confirmed | Is `confirmed` equal to `no`? | `Hi Priya, is your haircut on 2026-11-06 still on?` |

Double-click the last box in each row. The message is on the right-hand side.

**2. Copy them by hand.** Start a second, empty workflow and build all three rows yourself, looking at the first as you go.

### Example 1: an order

1. Add a **Manual Trigger**. This is the button that starts everything.
2. Add **Edit Fields**, which may be listed as Edit Fields (Set). Add four fields: `customer` as String with `The Daily Grind`, `quantity` as Number with `12`, `unit_price` as Number with `18.5`, and `paid` as String with `no`.
3. Add **If**. In the first box put `{{ $json.paid }}`, choose **is equal to**, and put `no` in the second.
4. From the **true** side of the If, add another **Edit Fields** with one String field called `message`. Give it this value: `{{ $json.customer }} owes ${{ $json.quantity * $json.unit_price }}`
5. Run it.

If a value shows up as plain text with its curly brackets still visible, switch that box from **Fixed** to **Expression**.

### Example 2: an expense

Same four boxes. Three things change:

- Facts: `item` is `Taxi to the airport`, `amount` is the number `42`, `claimed` is `no`
- Question: is `{{ $json.claimed }}` equal to `no`?
- Message: `Please claim ${{ $json.amount }} for: {{ $json.item }}`

### Example 3: a booking

- Facts: `client` is `Priya`, `service` is `haircut`, `date` is `2026-11-06` as String, `confirmed` is `no`
- Question: is `{{ $json.confirmed }}` equal to `no`?
- Message: `Hi {{ $json.client }}, is your {{ $json.service }} on {{ $json.date }} still on?`

### What was the same each time?

Facts, question, result. In chapter 6 you wrote `row["paid"]`. Here it is `{{ $json.paid }}`, and both mean "the paid value of this row".

### Example 4: you fill the gap

Go back to the workflow you pasted. In the fourth row, the last box says `CHANGE ME`. Open **4. Your turn** and make its message say `Sam, please return Dune. It is 3 days late.`

<details>
<summary>See the answer</summary>

`{{ $json.borrower }}, please return {{ $json.book }}. It is {{ $json.days_late }} days late.`
</details>

Now open **4. The library book**, change `returned` to `yes` and run it again. Your message disappears, because the answer to the question is now no.

## Theory

### Five words

| Word | Means | In chapter 6 |
| --- | --- | --- |
| **Workflow** | The whole canvas, one automation | The whole cell |
| **Node** | One box that does one job | One step: read, pick or save |
| **Trigger** | The first node, which decides when to start | You, pressing run |
| **Connection** | A line that carries data to the next node | One line after another |
| **Item** | One row of data | One `row` |

### Items are the key to everything

Data moves along the lines as a list of items. **Most nodes run once for every item.** Send nine orders into a node that writes an email and you get nine emails. You don't need the `for` from chapter 6, because it is built in.

This surprises everybody once. If you ever get forty Slack messages when you expected one, forty items went in.

### Reading a node

Open any node and you see three panels: what came in on the left, the settings in the middle, and what went out on the right. When something is wrong, open the nodes in order and look at the right-hand panel of each. The fault is in the first one that looks odd.

### Expressions fetch a value

To use a value from the data, write an expression inside double curly brackets.

| Expression | Gives you |
| --- | --- |
| `{{ $json.customer }}` | The customer of the current item |
| `{{ $json.quantity * $json.unit_price }}` | A sum |
| `{{ $('Clean each order').first().json.customer }}` | A value from an earlier node, by name |
| `Hello {{ $json.customer }}` | A sentence with a value in it |

You can also drag a value from the left-hand panel into a box, and n8n writes the expression for you.

### Nodes you will meet again and again

| Node | Job |
| --- | --- |
| Manual Trigger, Schedule Trigger | Start by hand, or on a timer |
| Edit Fields (Set) | Create or rename values |
| HTTP Request | Fetch something from the web |
| If | Send items one of two ways |
| Code | Run a piece of code. In this course it is always written for you |
| Google Sheets, Gmail, Slack | Work in those apps |

### Put it on a timer

A pipeline that runs by itself needs a different first box. **Schedule Trigger** is a clock. Here is the same clock for our three stories:

| Story | Trigger interval | Other settings |
| --- | --- | --- |
| Unpaid orders, every Monday at 9 | Weeks | Monday, 9am, minute 0 |
| Expenses, on the first of the month at 8 | Months | Day 1, 8am, minute 0 |
| Bookings, every day at 4 | Days | 4pm, minute 0 |

Three things to know before you trust it:

1. **The clock only works when the workflow is switched on.** The button at the top right says **Publish** in newer versions of n8n, and it is an **Active** switch in older ones.
2. **It uses the time zone in the workflow's settings.** Open the settings from the three dots at the top and check that it is yours.
3. **n8n has to be running.** n8n Cloud always is. If it is on your own laptop and the lid is closed, nothing happens.

To see what happened while you were asleep, open the **Executions** tab. Each run is there, with a green or red mark.

### Credentials stay separate

A credential is a saved login. You create it once, and nodes point to it. A workflow file never contains your logins, which is why you can share a file safely and why you have to pick your own when you import one.

### A workflow is only text

Every workflow can be saved as JSON. That gives you the quickest way to get one: paste it onto a blank canvas, or choose **Import from File**. It takes seconds, and you don't use up any AI credits asking an assistant to build something that already exists.

## Practice

### 1. A real pipeline on a timer

This is the pipeline you finished in chapter 9, as boxes. It gets the orders from the web, picks the unpaid ones and writes the reminders. Paste it into a new workflow and press run.

<details>
<summary><b>Show the workflow JSON to copy</b></summary>

<!-- insert file: morning-reminders.json -->
```json
{
  "name": "Every morning, list who has not paid",
  "nodes": [
    {
      "name": "Every morning at 8",
      "type": "n8n-nodes-base.scheduleTrigger",
      "typeVersion": 1.3,
      "position": [
        0,
        0
      ],
      "parameters": {
        "rule": {
          "interval": [
            {
              "field": "days",
              "daysInterval": 1,
              "triggerAtHour": 8,
              "triggerAtMinute": 0
            }
          ]
        }
      }
    },
    {
      "name": "Click to run",
      "type": "n8n-nodes-base.manualTrigger",
      "typeVersion": 1,
      "position": [
        0,
        200
      ],
      "parameters": {}
    },
    {
      "name": "READ the orders",
      "type": "n8n-nodes-base.httpRequest",
      "typeVersion": 4.4,
      "position": [
        240,
        100
      ],
      "parameters": {
        "method": "GET",
        "url": "https://raw.githubusercontent.com/HackrLife/Automations/main/foundations/data/orders.json",
        "options": {
          "timeout": 20000,
          "response": {
            "response": {
              "responseFormat": "json"
            }
          }
        }
      },
      "retryOnFail": true
    },
    {
      "name": "Open the wrapper",
      "type": "n8n-nodes-base.splitOut",
      "typeVersion": 1,
      "position": [
        480,
        100
      ],
      "parameters": {
        "fieldToSplitOut": "orders",
        "options": {}
      }
    },
    {
      "name": "PICK: not paid?",
      "type": "n8n-nodes-base.if",
      "typeVersion": 2.3,
      "position": [
        720,
        100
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
              "id": "question",
              "leftValue": "={{ $json.paid }}",
              "operator": {
                "type": "string",
                "operation": "equals"
              },
              "rightValue": "no"
            }
          ],
          "combinator": "and"
        },
        "options": {}
      }
    },
    {
      "name": "ADD the reminder",
      "type": "n8n-nodes-base.set",
      "typeVersion": 3.4,
      "position": [
        960,
        0
      ],
      "parameters": {
        "mode": "manual",
        "includeOtherFields": false,
        "assignments": {
          "assignments": [
            {
              "id": "reminder",
              "name": "reminder",
              "value": "={{ $json.customer }} owes ${{ $json.quantity * $json.unit_price }}",
              "type": "string"
            }
          ]
        },
        "options": {}
      }
    }
  ],
  "connections": {
    "Every morning at 8": {
      "main": [
        [
          {
            "node": "READ the orders",
            "type": "main",
            "index": 0
          }
        ]
      ]
    },
    "Click to run": {
      "main": [
        [
          {
            "node": "READ the orders",
            "type": "main",
            "index": 0
          }
        ]
      ]
    },
    "READ the orders": {
      "main": [
        [
          {
            "node": "Open the wrapper",
            "type": "main",
            "index": 0
          }
        ]
      ]
    },
    "Open the wrapper": {
      "main": [
        [
          {
            "node": "PICK: not paid?",
            "type": "main",
            "index": 0
          }
        ]
      ]
    },
    "PICK: not paid?": {
      "main": [
        [
          {
            "node": "ADD the reminder",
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

| Box | Chapter 9 | What it does |
| --- | --- | --- |
| Every morning at 8, Click to run | You, pressing run | Two ways to start |
| READ the orders | `read_web(address)` | Gets the data from the web |
| Open the wrapper | `answer["orders"]` | Turns the list into one item for each order |
| PICK: not paid? | `if row["paid"] == "no":` | Asks the question |
| ADD the reminder | `row["reminder"] = f"..."` | Writes the sentence |

Open the last box and click **Table** on the right, so that you see every row and not only the first. You should have three reminders: The Daily Grind owes $222, Mina's Bakery owes $84 and Harbour Kiosk owes $105.

**Now make it work for expenses.** Change four things:

1. In **READ the orders**, change `orders.json` at the end of the address to `expenses.json`.
2. In **Open the wrapper**, change `orders` to `expenses`.
3. In **PICK**, change `paid` to `claimed`.
4. In **ADD**, make the sentence `Please claim ${{ $json.amount }} for {{ $json.item }}`.

You should get three lines. **Then do it for bookings** by yourself.

<details>
<summary>See the answer for bookings</summary>

1. `bookings.json`
2. `bookings`
3. `confirmed`
4. `Hi {{ $json.client }}, is your {{ $json.service }} on {{ $json.date }} still on?`

You should get two messages, for Priya and Aisha.
</details>

### 2. Clean a messy list

This workflow cleans the messy orders from chapter 3. It uses no accounts, no keys and no AI, so running it costs nothing on a self-hosted n8n. On n8n Cloud each run counts as one execution.

<details>
<summary><b>Show the workflow JSON to copy</b></summary>

<!-- insert file: clean-orders.json -->
```json
{
  "name": "Clean a messy list of orders",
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
      "name": "Paste your orders here",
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
              "id": "orders",
              "name": "orders",
              "value": "order_id,order_date,customer,product,quantity,unit_price,paid\n1001,2026-11-02,The Daily Grind,House Blend,10,18.50,yes\n1002,03/11/2026,  Corner Cup,house blend,6,$18.50,Yes\n1003,3 Nov 2026,Mina's Bakery,Decaf,4,21.00,Y\n1004,2026-11-04,the daily grind,Hse Blend,12,18.50,no\n1004,2026-11-04,the daily grind,Hse Blend,12,18.50,no\n1005,05/11/2026,Harbour Kiosk,Single Origin,3,\"$1,026.00\",yes\n1006,2026-11-05,Corner  Cup,Decaf,,21.00,yes\n1007,6 Nov 2026,Mina's Bakery,House Blend,-5,18.50,no\n1008,09/11/2026,Station Cafe,Single Origin,8,26.00,TRUE\n1009,2026-11-10,,House Blend,5,18.50,no\n1010,10/11/2026,STATION CAFE,Decaf ,2,21.00,N\n1011,31/11/2026,Harbour Kiosk,House Blend,7,18.50,yes\n1012,2026-11-12,The Daily Grind,Single Origin,ten,26.00,yes\n1013,13 Nov 2026,Corner Cup,HOUSE BLEND,9,18.50,paid\n1014,2026-11-13,Mina's Bakery,Single Origin,4,26.00,no\n1014,2026-11-13,Mina's Bakery,Single Origin,6,26.00,no\n1015,16/11/2026,Harbour Kiosk,Decaf,5,$21.00,no\n1016,2026-11-17,Station Cafe,House Blend,11,18.50,yes",
              "type": "string"
            }
          ]
        },
        "options": {}
      }
    },
    {
      "name": "Clean each order",
      "type": "n8n-nodes-base.code",
      "typeVersion": 2,
      "position": [
        448,
        112
      ],
      "parameters": {
        "mode": "runOnceForAllItems",
        "language": "javaScript",
        "jsCode": "// 1. Turn the pasted text into rows\nconst readCsv = text => {\n  const rows = [[]];\n  let cell = '', quoted = false;\n  for (const c of text.trim() + '\\n') {\n    if (c === '\"') quoted = !quoted;\n    else if (c === ',' && !quoted) { rows.at(-1).push(cell); cell = ''; }\n    else if (c === '\\n' && !quoted) { rows.at(-1).push(cell); cell = ''; rows.push([]); }\n    else if (c !== '\\r') cell += c;\n  }\n  rows.pop();\n  const names = rows.shift();\n  return rows.map(r => Object.fromEntries(names.map((n, i) => [n, r[i] ?? ''])));\n};\n\n// 2. One small tool for each kind of value\nconst tidy = v => String(v).split(/\\s+/).filter(Boolean).join(' ');\nconst sameThing = { 'Hse Blend': 'House Blend' };\nconst name = v => {\n  const n = tidy(v).split(' ').map(w => w[0].toUpperCase() + w.slice(1).toLowerCase()).join(' ');\n  return sameThing[n] ?? n;\n};\nconst months = ['jan', 'feb', 'mar', 'apr', 'may', 'jun', 'jul', 'aug', 'sep', 'oct', 'nov', 'dec'];\nconst date = v => {\n  let m, y, mo, d;\n  if (m = v.match(/^(\\d{4})-(\\d{1,2})-(\\d{1,2})$/)) [y, mo, d] = [m[1], m[2], m[3]];\n  else if (m = v.match(/^(\\d{1,2})\\/(\\d{1,2})\\/(\\d{4})$/)) [y, mo, d] = [m[3], m[2], m[1]];\n  else if (m = v.match(/^(\\d{1,2}) ([A-Za-z]{3}) (\\d{4})$/)) [y, mo, d] = [m[3], months.indexOf(m[2].toLowerCase()) + 1, m[1]];\n  const real = new Date(Date.UTC(+y, +mo - 1, +d));\n  if (!m || real.getUTCMonth() !== +mo - 1 || real.getUTCDate() !== +d) throw `'${v}' is not a date`;\n  return real.toISOString().slice(0, 10);\n};\nconst number = v => {\n  const n = Number(v.replaceAll('$', '').replaceAll(',', ''));\n  if (Number.isNaN(n)) throw `'${v}' is not a number`;\n  return n;\n};\nconst yesNo = v => {\n  if (['yes', 'y', 'true', 'paid'].includes(v.toLowerCase())) return 'yes';\n  if (['no', 'n', 'false', 'unpaid'].includes(v.toLowerCase())) return 'no';\n  throw `'${v}' is not a yes or a no`;\n};\n\n// 3. Which tool each column needs, and what counts as sensible\nconst tools = { order_date: date, customer: name, product: name, quantity: number, unit_price: number, paid: yesNo };\nconst mustHave = ['order_id', 'order_date', 'customer', 'product', 'quantity', 'unit_price'];\nconst limits = { quantity: [1, 500], unit_price: [1, 200] };\n\n// 4. Clean every row and note anything that is wrong\nconst cleaned = readCsv($input.first().json.orders).map(row => {\n  const out = {}, why = [];\n  for (const [column, raw] of Object.entries(row)) {\n    let value = tidy(raw);\n    if (value === '') {\n      if (mustHave.includes(column)) why.push(`${column} is missing`);\n    } else {\n      try {\n        if (tools[column]) value = tools[column](value);\n        const limit = limits[column];\n        if (limit && (value < limit[0] || value > limit[1])) why.push(`${column} is ${value}, outside ${limit[0]} to ${limit[1]}`);\n      } catch (problem) { why.push(`${column}: ${problem}`); }\n    }\n    out[column] = value;\n  }\n  return { ...out, why };\n});\n\n// 5. Drop exact repeats, and flag an id that appears with different details\nconst seen = new Set();\nconst unique = cleaned.filter(r => !seen.has(JSON.stringify(r)) && seen.add(JSON.stringify(r)));\nreturn unique.map(r => {\n  const clash = unique.filter(o => o.order_id === r.order_id).length > 1;\n  const why = clash ? [...r.why, `order_id ${r.order_id} appears with different details`] : r.why;\n  return { json: { ...r, why: why.join('; ') } };\n});"
      }
    },
    {
      "name": "Is anything wrong?",
      "type": "n8n-nodes-base.if",
      "typeVersion": 2.3,
      "position": [
        672,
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
              "id": "why",
              "leftValue": "={{ $json.why }}",
              "operator": {
                "type": "string",
                "operation": "notEmpty",
                "singleValue": true
              },
              "rightValue": ""
            }
          ],
          "combinator": "and"
        },
        "options": {}
      }
    },
    {
      "name": "Check by hand",
      "type": "n8n-nodes-base.noOp",
      "typeVersion": 1,
      "position": [
        896,
        16
      ],
      "parameters": {}
    },
    {
      "name": "Ready to use",
      "type": "n8n-nodes-base.noOp",
      "typeVersion": 1,
      "position": [
        896,
        208
      ],
      "parameters": {}
    },
    {
      "name": "Read me",
      "type": "n8n-nodes-base.stickyNote",
      "typeVersion": 1,
      "position": [
        0,
        -160
      ],
      "parameters": {
        "content": "## Free to run\nNo accounts, no keys, no AI. Click **Execute workflow**, then open the two nodes on the right.\n\nTo use your own list, open **Paste your orders here** and swap the text. Keep the same column names.",
        "width": 420,
        "height": 220
      }
    }
  ],
  "connections": {
    "Click to run": {
      "main": [
        [
          {
            "node": "Paste your orders here",
            "type": "main",
            "index": 0
          }
        ]
      ]
    },
    "Paste your orders here": {
      "main": [
        [
          {
            "node": "Clean each order",
            "type": "main",
            "index": 0
          }
        ]
      ]
    },
    "Clean each order": {
      "main": [
        [
          {
            "node": "Is anything wrong?",
            "type": "main",
            "index": 0
          }
        ]
      ]
    },
    "Is anything wrong?": {
      "main": [
        [
          {
            "node": "Check by hand",
            "type": "main",
            "index": 0
          }
        ],
        [
          {
            "node": "Ready to use",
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

1. Copy it with the button in the corner of the block, or download [`clean-orders.json`](clean-orders.json).
2. Open a blank workflow in n8n, click the canvas and paste.
3. Click **Execute workflow**.
4. Open **Ready to use**. There should be 9 items.
5. Open **Check by hand**. There should be 8, each with a reason in `why`.

These are the same 9 and 8 that the notebook found.

### 3. Read it, node by node

| Node | What it does |
| --- | --- |
| Click to run | Starts when you press the button |
| Paste your orders here | Holds the list as text, so you can swap in your own |
| Clean each order | Turns the text into items, then tidies and checks each one |
| Is anything wrong? | Sends an item up if `why` has something in it, and down if it is empty |
| Check by hand, Ready to use | Do nothing. They are places to look at the result |

Open **Clean each order**. It holds some code in JavaScript, another language. You don't need to read it. It does the keep, fix or flag job from chapter 3.

### 4. Change it

Open **Paste your orders here**, delete the minus sign from order 1007 and run it again. Ready to use now has 10 items.

## Test yourself

<details>
<summary>1. Twelve items reach a Gmail node. How many emails are sent?</summary>

Twelve. The node runs once for each item.
</details>

<details>
<summary>2. The last node shows nothing. Where do you look first?</summary>

At the output of the first node, then the next, until you find where the data stops.
</details>

<details>
<summary>3. You import a workflow and the Slack node shows a warning. Is the file broken?</summary>

No. Logins are never included. Choose your own Slack credential.
</details>

<details>
<summary>4. You rename a node and a later one fails. Why?</summary>

The later one fetches a value from it by its old name, as in `$('Clean each order')`.
</details>

<details>
<summary>5. Which node would you use to treat unpaid orders differently from paid ones?</summary>

An If node that checks whether `{{ $json.paid }}` is equal to `no`.
</details>

<details>
<summary>6. You set a timer for 8 in the morning and nothing ran. Name two things to check.</summary>

Is the workflow switched on? Is the time zone yours? If n8n is on your own computer, was the computer on?
</details>

## Practice work

Extend the cleaning workflow so that it writes the reminders from chapter 6.

1. After **Ready to use**, add an **If** node that keeps orders where `paid` is `no`.
2. On its true output, add **Edit Fields** with a text field called `reminder`.
3. Make it say, for example, `The Daily Grind owes $222 for 12 bags of House Blend`.
4. Run it.

<details>
<summary>See the answer</summary>

- The If condition is `{{ $json.paid }}` **is equal to** `no`.
- The value of `reminder` is `{{ $json.customer }} owes ${{ $json.quantity * $json.unit_price }} for {{ $json.quantity }} bags of {{ $json.product }}`.

You should get three reminders: The Daily Grind owes $222, Station Cafe owes $42 and Harbour Kiosk owes $105. Together that is $369, which matches chapter 3.
</details>

**Then do your own.** Take the plan you wrote in chapter 4.

1. Start from the workflow in practice 1.
2. Open **READ the orders** and look at what comes out. For your own data, replace the first three boxes with **Edit Fields** and type in one of your rows.
3. Change the question and the sentence.
4. Run it by hand until it is right.
5. Add a **Schedule Trigger** with the time from question 5 of your plan. Leave the workflow switched off until you want it to run.

**You have done it well if** the three amounts add up to $369, and your own workflow gives the answer you worked out by hand in chapter 4.

That is all ten chapters. Take the [final test](final-test.md).
