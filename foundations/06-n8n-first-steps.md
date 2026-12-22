# Chapter 6: First steps in n8n

[Course home](../COURSE.md) · Back: [Chapter 5](05-python-doing-the-work.md) · Next: [the first use case](../news-tracker/lesson.md)

**Time:** 45 minutes · **You need:** n8n. The [self-hosted Community Edition](https://docs.n8n.io/hosting/) is free, and n8n Cloud has a free trial

## Why n8n

n8n does the jobs from chapter 5 without code. You put boxes on a canvas and join them with lines. It also looks after what a script can't do alone: running on a timer, logging in to Gmail or Slack, and keeping a record of every run.

## Theory

### Five words

| Word | Means | In Python |
| --- | --- | --- |
| **Workflow** | The whole canvas, one automation | A script |
| **Node** | One box that does one job | A function |
| **Trigger** | The first node, which decides when to start | You, pressing run |
| **Connection** | A line that carries data to the next node | One line after another |
| **Item** | One row of data | One dictionary in a list |

### Items are the key to everything

Data moves along the lines as a list of items. **Most nodes run once for every item.** Send nine orders into a node that writes an email and you get nine emails. You don't build a loop, because it is already there.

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
| Code | Run a few lines of your own |
| Google Sheets, Gmail, Slack | Work in those apps |

### Credentials stay separate

A credential is a saved login. You create it once, and nodes point to it. A workflow file never contains your logins, which is why you can share a file safely and why you have to pick your own when you import one.

### A workflow is only text

Every workflow can be saved as JSON. That gives you the quickest way to get one: paste it onto a blank canvas, or choose **Import from File**. It takes seconds, and you don't use up any AI credits asking an assistant to build something that already exists.

## Practice

### Run one without building anything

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

### Read it, node by node

| Node | What it does |
| --- | --- |
| Click to run | Starts when you press the button |
| Paste your orders here | Holds the list as text, so you can swap in your own |
| Clean each order | Turns the text into items, then tidies and checks each one |
| Is anything wrong? | Sends an item up if `why` has something in it, and down if it is empty |
| Check by hand, Ready to use | Do nothing. They are places to look at the result |

Open **Clean each order**. The code is JavaScript, and it follows the same five steps as `clean_data.py`. The comments number them.

### Change it

Open **Paste your orders here**, delete the minus sign from order 1007 and run it again. Ready to use now has 10 items.

### Build a small one yourself

1. Start a blank workflow. Add a **Manual Trigger**.
2. Add **Edit Fields**. Create `customer` as text with the value `Corner Cup`, and `owed` as a number with the value `111`.
3. Add an **If** node. Check that `{{ $json.owed }}` is greater than `100`.
4. Add an **Edit Fields** node to the true output. Create `message` with the value `{{ $json.customer }} owes ${{ $json.owed }}. Please ring them.`
5. Run it, then open the last node and read the message.
6. Change 111 to 50 and run it again. Nothing reaches the last node, because the item left by the other output.

You have used a trigger, a value, a decision and an expression, which are the parts of every workflow in this course.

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

## Practice work

Extend the cleaning workflow so that it writes the reminders from chapter 5.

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

**You have done it well if** your three amounts add up to $369.

You now have everything you need. [Start the first use case](../news-tracker/lesson.md).
