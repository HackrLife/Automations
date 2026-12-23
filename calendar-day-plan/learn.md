# Use case 3: know your day before it starts

[Course home](../COURSE.md) · Back: [Use case 2](../contact-form/learn.md)

**[Open this lesson in Colab](https://colab.research.google.com/github/HackrLife/Automations/blob/main/calendar-day-plan/learn.ipynb)** and do it there. You press play, and it marks your answers.

**Time:** about an hour · **Cost:** nothing · **Best after:** chapters 5 to 7

| Just want to use it? | |
| --- | --- |
| [Fill-in-the-boxes notebook](https://colab.research.google.com/github/HackrLife/Automations/blob/main/calendar-day-plan/run.ipynb) | Type your day and press run. No code |
| [Free n8n file](free-workflow.json) | Paste it into n8n and press run. No logins |

## The story

*This is the business need: who has a problem, and what it costs them.*

Noah fixes taps and pipes. All his jobs are in his calendar.

But his mornings are busy. He makes breakfast. He packs the lunch boxes. He looks for his keys.

Last week he forgot to look at his calendar. Mrs Park waited at home all morning, and nobody came.

Let's build him a helper. It will look at the calendar for him. At 7 each morning, it will give him one short list: what is on today, in order. 📅

Noah is made up. Lots of people have his problem: a family with a school run, a football coach, a babysitter.

## Copy these three first

Before we ask a computer to do it, you do it. You only need your eyes and a pencil.

Let's pretend that today is **Monday 9 November 2026**. In the tables, that date is written `2026-11-09`.

Look at each row and ask: "Is it today?"

- ✅ Yes, it is today
- ❌ No, it is another day

Then take the rows that are today and put them in order. Things that last all day go first. After that, go by time, with the earliest first.

### Example 1: plumber

| Date | Start | End | What | Where | Today? |
| --- | --- | --- | --- | --- | --- |
| 2026-11-09 | 13:00 | 14:00 | Fix the tap for Mrs Park | 12 Hill Street | ✅ yes |
| 2026-11-10 | 09:00 | 10:00 | New sink for Joe | 3 Lake Road | ❌ no, tomorrow |
| 2026-11-09 | 08:30 | 10:00 | Leaking pipe at the school | School Lane | ✅ yes |
| 2026-11-09 | | | Order new parts | | ✅ yes, all day |

**Count:** 4 in the calendar, 3 today, 1 on another day. Here is the finished list:

> Good morning. Things today: 3
>
> - All day: Order new parts
> - 08:30 to 10:00: Leaking pipe at the school (School Lane)
> - 13:00 to 14:00: Fix the tap for Mrs Park (12 Hill Street)

### Example 2: family

| Date | Start | End | What | Where | Today? |
| --- | --- | --- | --- | --- | --- |
| 2026-11-09 | 15:30 | 16:30 | Swimming for Mia | Town pool | ✅ yes |
| 2026-11-09 | 08:15 | 08:45 | Take Mia to school | School Lane | ✅ yes |
| 2026-11-08 | 18:00 | 19:00 | Dinner with Gran | Gran's house | ❌ no, yesterday |
| 2026-11-09 | | | Bin day | | ✅ yes, all day |

**Count:** 4 in the calendar, 3 today, 1 on another day. Here is the finished list:

> Good morning. Things today: 3
>
> - All day: Bin day
> - 08:15 to 08:45: Take Mia to school (School Lane)
> - 15:30 to 16:30: Swimming for Mia (Town pool)

### Example 3: coach

| Date | Start | End | What | Where | Today? |
| --- | --- | --- | --- | --- | --- |
| 2026-11-09 | 18:00 | 19:30 | Training for the under 10s | Green Park | ✅ yes |
| 2026-11-14 | 10:00 | 11:00 | Match day | Big Field | ❌ no, Saturday |
| 2026-11-09 | | | Wash the team shirts | | ✅ yes, all day |
| 2026-11-09 | 12:00 | 12:30 | Call the referee | | ✅ yes |

**Count:** 4 in the calendar, 3 today, 1 on another day. Here is the finished list:

> Good morning. Things today: 3
>
> - All day: Wash the team shirts
> - 12:00 to 12:30: Call the referee
> - 18:00 to 19:30: Training for the under 10s (Green Park)

### What was the same each time?

1. Look at the date.
2. Keep the rows that are today.
3. Put them in order.
4. Write one line for each.
5. Say how many there are.

That is all the helper will do. If you can do it with a pencil, you can teach a computer to do it.

### Example 4: babysitter, and it's your turn

| Date | Start | End | What | Where | Today? |
| --- | --- | --- | --- | --- | --- |
| 2026-11-09 | 17:00 | 19:00 | Look after Leo | Flat 4 | ______ |
| 2026-11-09 | 07:30 | 08:30 | Breakfast with the twins | Rose House | ______ |
| 2026-11-12 | 17:00 | 19:00 | Look after Leo | Flat 4 | ______ |
| 2026-11-09 | | | Buy more stickers | | ______ |

How many are today? Now write the list in order:

> Good morning. Things today: ______
>
> - ______
> - ______
> - ______

<details>
<summary>See the answer</summary>

| Date | Start | End | What | Where | Today? |
| --- | --- | --- | --- | --- | --- |
| 2026-11-09 | 17:00 | 19:00 | Look after Leo | Flat 4 | ✅ yes |
| 2026-11-09 | 07:30 | 08:30 | Breakfast with the twins | Rose House | ✅ yes |
| 2026-11-12 | 17:00 | 19:00 | Look after Leo | Flat 4 | ❌ no, Thursday |
| 2026-11-09 | | | Buy more stickers | | ✅ yes, all day |

4 in the calendar, 3 today, 1 on another day.

> Good morning. Things today: 3
>
> - All day: Buy more stickers
> - 07:30 to 08:30: Breakfast with the twins (Rose House)
> - 17:00 to 19:00: Look after Leo (Flat 4)
</details>

## What do we want to know?

*This is the problem, made small enough to solve.*

Use the five questions from [chapter 4](../foundations/04-plan-a-pipeline.md).

| Question | Noah's answer |
| --- | --- |
| 1. What goes in? | The calendar. One row is one thing to do |
| 2. What do we look for? | Today's date |
| 3. What do we add? | Nothing. We only put it in order |
| 4. What comes out? | One short message |
| 5. When does it run? | Every weekday at 7 in the morning |

Say it in one breath: **"Every weekday at 7, look at the calendar and tell Noah what is on today, in order."**

## Build the data

*This is what the helper will read.*

We need some calendars. We start with made-up ones, because then we already know the right answer. You worked them out by hand.

**Run the first cell.** It makes four small files: plumber, family, coach and babysitter.

<!-- setup
FILES = {
    "plumber.csv": """date,start,end,what,where
2026-11-09,13:00,14:00,Fix the tap for Mrs Park,12 Hill Street
2026-11-10,09:00,10:00,New sink for Joe,3 Lake Road
2026-11-09,08:30,10:00,Leaking pipe at the school,School Lane
2026-11-09,,,Order new parts,
""",
    "family.csv": """date,start,end,what,where
2026-11-09,15:30,16:30,Swimming for Mia,Town pool
2026-11-09,08:15,08:45,Take Mia to school,School Lane
2026-11-08,18:00,19:00,Dinner with Gran,Gran's house
2026-11-09,,,Bin day,
""",
    "coach.csv": """date,start,end,what,where
2026-11-09,18:00,19:30,Training for the under 10s,Green Park
2026-11-14,10:00,11:00,Match day,Big Field
2026-11-09,,,Wash the team shirts,
2026-11-09,12:00,12:30,Call the referee,
""",
    "babysitter.csv": """date,start,end,what,where
2026-11-09,17:00,19:00,Look after Leo,Flat 4
2026-11-09,07:30,08:30,Breakfast with the twins,Rose House
2026-11-12,17:00,19:00,Look after Leo,Flat 4
2026-11-09,,,Buy more stickers,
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

Dates and times are written the way you saw in chapter 3:

- **Dates** start with the year. Then comes the month, then the day. So 9 November 2026 is `2026-11-09`.
- **Times** use a 24-hour clock. After 12 in the day, we keep counting: 13, 14, 15. So `15:30` is half past three in the afternoon.
- **An empty start** means the thing lasts all day.

## Set it up

*This is getting your tools out of the drawer.*

You know this tool from chapter 7. It reads a file. Run the cell.

```python
import csv


def read_file(name):
    with open(name, encoding="utf-8-sig") as file:
        return list(csv.DictReader(file))
```

Now tell the computer what day it is.

```python
today = "2026-11-09"
print("Pretend today is", today)
```

```text
Pretend today is 2026-11-09
```

We are pretending, just as you did with your pencil. This way, the made-up calendar always has something in it. Everybody gets the same answers too. Later on, you will use the real date.

## Write the commands

*This is telling the computer what to do, one small step at a time.*

### Step 1: read the calendar

Each row has five parts: `date`, `start`, `end`, `what` and `where`. Here we read each calendar and print the `what` of its first row. The computer starts counting at 0, so the first row is `[0]`.

```python
# 1. plumber
plumber = read_file("plumber.csv")
print(plumber[0]["what"])

# 2. family
family = read_file("family.csv")
print(family[0]["what"])

# 3. coach
coach = read_file("coach.csv")
print(coach[0]["what"])
```

```text
Fix the tap for Mrs Park
Swimming for Mia
Training for the under 10s
```

**Now you try.** Read `babysitter.csv` and call it `babysitter`.

```python exercise
babysitter = ...
```

<!-- check
check("Step 1", lambda: len(babysitter) == 4 and babysitter[0]["where"] == "Flat 4", 'Write read_file("babysitter.csv")')
-->

<details>
<summary>See the answer</summary>

```python solution
babysitter = read_file("babysitter.csv")
```
</details>

### Step 2: is it today?

You looked at each date and asked, "Is it today?" The computer can ask that too. `==` asks "are these two the same?" The answer is `True` or `False`.

```python
# 1. plumber
print(plumber[0]["date"] == today)

# 2. family
print(family[2]["date"] == today)

# 3. coach
print(coach[1]["date"] == today)
```

```text
True
False
False
```

Mrs Park's tap is today, so the first answer is `True`. Dinner with Gran was yesterday. Match day is on Saturday. So the other two are `False`.

**Now you try.** Is breakfast with the twins today? It is in `babysitter[1]`. Store the answer as `twins_today`.

```python exercise
twins_today = ...
```

<!-- check
check("Step 2", lambda: twins_today is True, 'Write babysitter[1]["date"] == today')
-->

<details>
<summary>See the answer</summary>

```python solution
twins_today = babysitter[1]["date"] == today
```
</details>

Now we ask that question for every row. This is a tool, so you only have to run it. It starts with an empty list called `mine`. It looks at one row at a time. If the row is today, it goes on the list.

```python
def pick_day(rows, today):
    mine = []
    for row in rows:
        if row["date"] == today:
            mine.append(row)
    return mine
```

Use it on all three. `len` counts how many are on the list. Do the numbers match yours?

```python
# 1. plumber
print("Plumber:", len(pick_day(plumber, today)))

# 2. family
print("Family:", len(pick_day(family, today)))

# 3. coach
print("Coach:", len(pick_day(coach, today)))
```

```text
Plumber: 3
Family: 3
Coach: 3
```

Each one has 3 things today, the same as you counted by hand.

### Step 3: put it in order

`sorted()` puts a list in order. It is like children lining up from smallest to tallest.

```python
# 1. plumber
print(sorted(["13:00", "08:30"]))

# 2. family
print(sorted(["15:30", "08:15", ""]))

# 3. coach
print(sorted(["18:00", "12:00", ""]))
```

```text
['08:30', '13:00']
['', '08:15', '15:30']
['', '12:00', '18:00']
```

Look at the `""` in the last two. It is an empty piece of text. Empty comes first. All day things have an empty start, so they go to the top. That is what we want.

**Now you try.** Put `["17:00", "07:30"]` in order and call it `in_order`.

```python exercise
in_order = ...
```

<!-- check
check("Step 3", lambda: in_order == ["07:30", "17:00"], 'Write sorted(["17:00", "07:30"])')
-->

<details>
<summary>See the answer</summary>

```python solution
in_order = sorted(["17:00", "07:30"])
```
</details>

You lined up times. Now we want to line up whole rows. Here are two small tools for that.

```python
def start_time(row):
    return row["start"]


def put_in_order(rows):
    return sorted(rows, key=start_time)
```

A row has five parts, so the computer needs to know which part to use. `key=start_time` means "look at this part when you line them up".

Now pick today's rows and put them in order:

```python
# 1. plumber
for row in put_in_order(pick_day(plumber, today)):
    print(row["start"], row["what"])

# 2. family
for row in put_in_order(pick_day(family, today)):
    print(row["start"], row["what"])

# 3. coach
for row in put_in_order(pick_day(coach, today)):
    print(row["start"], row["what"])
```

```text
 Order new parts
08:30 Leaking pipe at the school
13:00 Fix the tap for Mrs Park
 Bin day
08:15 Take Mia to school
15:30 Swimming for Mia
 Wash the team shirts
12:00 Call the referee
18:00 Training for the under 10s
```

The all day things have no time in front of them, and they come first.

### Step 4: write one line

Now we turn one row into one line that is easy to read. `+` sticks pieces of text together, like beads on a string.

```python
def write_line(row):
    if row["start"] == "":
        when = "All day"
    else:
        when = row["start"] + " to " + row["end"]
    line = when + ": " + row["what"]
    if row["where"] != "":
        line = line + " (" + row["where"] + ")"
    return line
```

Here is what it does:

- If the start is empty, it writes "All day".
- If there is a start, it writes the start and the end.
- Then it adds what the thing is.
- If there is a place, it adds the place at the end. `!=` asks "are these two different?"

```python
# 1. plumber
print(write_line(plumber[0]))

# 2. family
print(write_line(family[3]))

# 3. coach
print(write_line(coach[3]))
```

```text
13:00 to 14:00: Fix the tap for Mrs Park (12 Hill Street)
All day: Bin day
12:00 to 12:30: Call the referee
```

The first one has a time and a place. Bin day has no time and no place. The call to the referee has a time but no place.

**Now you try.** Write the line for breakfast with the twins. It is in `babysitter[1]`. Call it `twins_line`.

```python exercise
twins_line = ...
```

<!-- check
check("Step 4", lambda: twins_line == "07:30 to 08:30: Breakfast with the twins (Rose House)", "Write write_line(babysitter[1])")
-->

<details>
<summary>See the answer</summary>

```python solution
twins_line = write_line(babysitter[1])
```
</details>

### Step 5: write the whole message

This tool uses all the tools you have made so far. It picks the day, puts it in order, and writes a line for each thing.

```python
def write_plan(rows, today):
    mine = put_in_order(pick_day(rows, today))
    if len(mine) == 0:
        return "Good morning. There is nothing in the calendar today."
    lines = [f"Good morning. Things today: {len(mine)}"]
    for row in mine:
        lines.append("- " + write_line(row))
    return "\n".join(lines)
```

Two parts may be new to you. `"\n"` means "start a new line". `join` glues all the lines into one message.

Let's try it on some other days. You can give it any date you like.

```python
# 1. plumber
print(write_plan(plumber, "2026-11-10"))

# 2. family
print(write_plan(family, "2026-11-08"))

# 3. coach
print(write_plan(coach, "2026-11-10"))
```

```text
Good morning. Things today: 1
- 09:00 to 10:00: New sink for Joe (3 Lake Road)
Good morning. Things today: 1
- 18:00 to 19:00: Dinner with Gran (Gran's house)
Good morning. There is nothing in the calendar today.
```

The plumber has one thing on that day. The family has one thing too. The coach has nothing, and the helper says so.

**Now you try.** Write the babysitter's message for `2026-11-12`. Call it `leo_day`.

```python exercise
leo_day = ...
```

<!-- check
check("Step 5", lambda: leo_day == "Good morning. Things today: 1\n- 17:00 to 19:00: Look after Leo (Flat 4)", 'Write write_plan(babysitter, "2026-11-12")')
-->

<details>
<summary>See the answer</summary>

```python solution
leo_day = write_plan(babysitter, "2026-11-12")
```
</details>

## Run it

*This is putting the steps together and pressing go.*

### The whole helper

Read the file, then print the message. Two lines.

```python
# 1. plumber
rows = read_file("plumber.csv")
print(write_plan(rows, today))

# 2. family
rows = read_file("family.csv")
print(write_plan(rows, today))

# 3. coach
rows = read_file("coach.csv")
print(write_plan(rows, today))
```

```text
Good morning. Things today: 3
- All day: Order new parts
- 08:30 to 10:00: Leaking pipe at the school (School Lane)
- 13:00 to 14:00: Fix the tap for Mrs Park (12 Hill Street)
Good morning. Things today: 3
- All day: Bin day
- 08:15 to 08:45: Take Mia to school (School Lane)
- 15:30 to 16:30: Swimming for Mia (Town pool)
Good morning. Things today: 3
- All day: Wash the team shirts
- 12:00 to 12:30: Call the referee
- 18:00 to 19:30: Training for the under 10s (Green Park)
```

Look back at the lists you made by hand. They are the same.

**Now you try.** Do it for the babysitter, for today. Call the message `answer`.

```python exercise
answer = ...
```

<!-- check
check("The whole helper", lambda: answer.startswith("Good morning. Things today: 3") and answer.index("Buy more stickers") < answer.index("Breakfast") < answer.index("Look after Leo"), 'Read "babysitter.csv" into rows, then answer = write_plan(rows, today)')
-->

<details>
<summary>See the answer</summary>

```python solution
rows = read_file("babysitter.csv")
answer = write_plan(rows, today)
```
</details>

### Now with the real date

So far we pretended. Now let's ask the computer what day it really is.

There is one thing to know first. The computer in Colab may be in another country. It may still be yesterday there. So we tell it our **time zone**, which means the part of the world whose clock we use.

```python live
from datetime import datetime
from zoneinfo import ZoneInfo

real_today = str(datetime.now(ZoneInfo("Australia/Sydney")).date())
print("Today is", real_today)

my_day = [
    {"date": real_today, "start": "14:00", "end": "15:00", "what": "Walk in the park", "where": ""},
    {"date": real_today, "start": "09:00", "end": "09:30", "what": "Learn about calendars", "where": "At home"},
]
print(write_plan(my_day, real_today))
```

Now make it yours:

1. Change `Australia/Sydney` to your own time zone, such as `Europe/London`, `Asia/Kolkata` or `America/New_York`.
2. Change the two things to things from your real day.
3. Run it again.

The walk is written first, but it comes out second. The helper put your day in order.

### When the helper gets it wrong

The helper does just what we told it. Sometimes that gives a poor answer. Here are three:

```python
# 1. plumber
print(sorted(["10:00", "9:00"]))

# 2. family
print(write_plan([{"date": "9 Nov 2026", "start": "", "end": "", "what": "Bin day", "where": ""}], today))

# 3. coach
print(write_plan([], today))
```

```text
['10:00', '9:00']
Good morning. There is nothing in the calendar today.
Good morning. There is nothing in the calendar today.
```

**1. The plumber's times are in the wrong order.** 10:00 came before 9:00. The computer compares letter by letter, and 1 comes before 9. To fix it, write `09:00`, with a 0 at the front.

**2. The family's bin day is missing.** The date is written another way. You know that `9 Nov 2026` and `2026-11-09` are the same day. The computer sees two different pieces of text. To fix it, write every date with the year first.

**3. The coach has nothing in the calendar.** That may mean a free day. It may also mean that nobody wrote anything down. The helper can't tell which.

**The helper only knows what is in the calendar.** So when you make a plan, write it down there.

## Wire up the boxes

*This is the same helper in n8n, so that it can run while you sleep.*

This is where the helper becomes really useful, because n8n has a clock. It can do all this at 7 each morning, while Noah is still asleep.

You have done the hard part. In n8n somebody has already joined the boxes, and you only paste them.

1. Open the JSON below and press the copy button in its corner. In Colab, open [the file on GitHub](free-workflow.json) and use the copy button there.
2. In n8n, make a new workflow. Click the empty space and paste with **Ctrl and V**, or **Cmd and V** on a Mac.
3. Press run.

<details>
<summary><b>Show the n8n file to copy</b></summary>

<!-- insert file: free-workflow.json -->
```json
{
  "name": "Write my day from a calendar for free, with no accounts",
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
      "name": "Every weekday at 7",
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
              "field": "cronExpression",
              "expression": "0 0 7 * * 1-5"
            }
          ]
        }
      }
    },
    {
      "name": "What day is it?",
      "type": "n8n-nodes-base.set",
      "typeVersion": 3.4,
      "position": [
        240,
        100
      ],
      "parameters": {
        "mode": "manual",
        "includeOtherFields": false,
        "assignments": {
          "assignments": [
            {
              "id": "today",
              "name": "today",
              "value": "2026-11-09",
              "type": "string"
            }
          ]
        },
        "options": {}
      }
    },
    {
      "name": "Practice calendar",
      "type": "n8n-nodes-base.code",
      "typeVersion": 2,
      "position": [
        460,
        100
      ],
      "parameters": {
        "jsCode": "// A made-up calendar. Change it, or add your own in the same shape.\nconst calendar = [\n  {\n    \"date\": \"2026-11-09\",\n    \"start\": \"13:00\",\n    \"end\": \"14:00\",\n    \"what\": \"Fix the tap for Mrs Park\",\n    \"where\": \"12 Hill Street\"\n  },\n  {\n    \"date\": \"2026-11-10\",\n    \"start\": \"09:00\",\n    \"end\": \"10:00\",\n    \"what\": \"New sink for Joe\",\n    \"where\": \"3 Lake Road\"\n  },\n  {\n    \"date\": \"2026-11-09\",\n    \"start\": \"08:30\",\n    \"end\": \"10:00\",\n    \"what\": \"Leaking pipe at the school\",\n    \"where\": \"School Lane\"\n  },\n  {\n    \"date\": \"2026-11-09\",\n    \"start\": \"\",\n    \"end\": \"\",\n    \"what\": \"Order new parts\",\n    \"where\": \"\"\n  }\n];\nreturn calendar.map(event => ({ json: event }));"
      }
    },
    {
      "name": "Keep only today",
      "type": "n8n-nodes-base.filter",
      "typeVersion": 2.3,
      "position": [
        900,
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
              "id": "today",
              "leftValue": "={{ $json.date }}",
              "operator": {
                "type": "string",
                "operation": "equals"
              },
              "rightValue": "={{ $('What day is it?').first().json.today }}"
            }
          ],
          "combinator": "and"
        },
        "options": {}
      },
      "alwaysOutputData": true
    },
    {
      "name": "Put it in time order",
      "type": "n8n-nodes-base.sort",
      "typeVersion": 1,
      "position": [
        680,
        100
      ],
      "parameters": {
        "type": "simple",
        "sortFieldsUi": {
          "sortField": [
            {
              "fieldName": "start",
              "order": "ascending"
            }
          ]
        },
        "options": {}
      }
    },
    {
      "name": "Write my day",
      "type": "n8n-nodes-base.code",
      "typeVersion": 2,
      "position": [
        1120,
        100
      ],
      "parameters": {
        "jsCode": "// Each event becomes one line, then the lines become one message\nconst events = $input.all().map(item => item.json).filter(event => event.what);\nconst lines = events.map(event => {\n  const when = event.start === '' ? 'All day' : event.start + ' to ' + event.end;\n  const where = event.where === '' ? '' : ' (' + event.where + ')';\n  return '- ' + when + ': ' + event.what + where;\n});\nconst message = events.length === 0\n  ? 'Good morning. There is nothing in the calendar today.'\n  : ['Good morning. Things today: ' + events.length, ...lines].join('\\n');\nreturn [{ json: { message } }];"
      }
    },
    {
      "name": "Read me",
      "type": "n8n-nodes-base.stickyNote",
      "typeVersion": 1,
      "position": [
        -20,
        -240
      ],
      "parameters": {
        "width": 480,
        "height": 190,
        "content": "## Free to run\nNo accounts, no keys, no AI. Press run, then open **Write my day**.\n\nIt pretends that today is 9 November 2026, so that the made-up calendar has something in it. To use the real date, open **What day is it?** and change `today`."
      }
    }
  ],
  "connections": {
    "Click to run": {
      "main": [
        [
          {
            "node": "What day is it?",
            "type": "main",
            "index": 0
          }
        ]
      ]
    },
    "Every weekday at 7": {
      "main": [
        [
          {
            "node": "What day is it?",
            "type": "main",
            "index": 0
          }
        ]
      ]
    },
    "What day is it?": {
      "main": [
        [
          {
            "node": "Practice calendar",
            "type": "main",
            "index": 0
          }
        ]
      ]
    },
    "Practice calendar": {
      "main": [
        [
          {
            "node": "Put it in time order",
            "type": "main",
            "index": 0
          }
        ]
      ]
    },
    "Keep only today": {
      "main": [
        [
          {
            "node": "Write my day",
            "type": "main",
            "index": 0
          }
        ]
      ]
    },
    "Put it in time order": {
      "main": [
        [
          {
            "node": "Keep only today",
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
| Every weekday at 7 | The clock |
| What day is it? | `today` |
| Practice calendar | `plumber.csv` |
| Put it in time order | Step 3, put it in order |
| Keep only today | Step 2, is it today? |
| Write my day | Steps 4 and 5, write the lines and the message |

**What you should see.** 4 things come out of **Practice calendar**. 3 are left after **Keep only today**. Then open **Write my day**. It holds one message, with the same list as Example 1. You may see `\n` in it. That is where a new line starts.

Here the boxes sort first and pick today second. Either way round gives the same list. We chose this one because n8n's sorting box stops with an error if it gets nothing to sort, and some days have nothing in them.

### Try another day

1. Open **What day is it?** and change `today` to `2026-11-10`.
2. Run it. You should see one thing: the new sink for Joe.
3. Now change it to `2026-11-11` and run it again. It says there is nothing in the calendar.

### Use the real date

Open **What day is it?** again. Switch the value from **Fixed** to **Expression**, and write this:

```
{{ $now.toFormat('yyyy-MM-dd') }}
```

Now n8n fills in the real date each time it runs. It uses the time zone in the workflow settings, so check that yours is right.

The made-up calendar has nothing on the real date. So open **Practice calendar** and change its dates too.

### Read your real calendar

The [full version](workflow.json) reads your Google Calendar. It emails you the list at 7 each weekday.

1. Add your Google Calendar login and your Gmail login in n8n.
2. Change `you@example.com` to your own email address.
3. Change `Australia/Sydney` to your own time zone. It is written in two boxes, so change both.
4. Run it once by hand and read the email.
5. Switch the workflow on.

The [step-by-step tutorial](https://www.hackrlife.com/p/google-calendar-day-plan-email-n8n) shows every setting.

**Nothing runs at 7 until the workflow is switched on.** [Chapter 10](../foundations/10-n8n-run-it-by-itself.md) shows you how.

## Practice

**1. Plumber.** Noah wants to know about tomorrow. How many jobs does he have on `2026-11-10`? Let the computer count them, and store the number in `tomorrow_jobs`.

```python exercise
tomorrow_jobs = 0
# pick the rows for 2026-11-10 and count them
```

<!-- check
check("Question 1", lambda: tomorrow_jobs == 1, 'Write len(pick_day(plumber, "2026-11-10"))')
-->

<details>
<summary>See the answer</summary>

```python solution
tomorrow_jobs = len(pick_day(plumber, "2026-11-10"))
```
</details>

**2. Family.** Where does the family have to go today? Fill the list called `places` with the `where` of each thing today, in time order. Leave out things that have no place.

```python exercise
places = []
# go through today's things in order. If where is not empty, add it to places
```

<!-- check
check("Question 2", lambda: places == ["School Lane", "Town pool"], 'for row in put_in_order(pick_day(family, today)): then if row["where"] != "": then places.append(row["where"])')
-->

<details>
<summary>See the answer</summary>

```python solution
places = []
for row in put_in_order(pick_day(family, today)):
    if row["where"] != "":
        places.append(row["where"])
```
</details>

**3. Coach.** When does the coach's first thing start today? Leave out things that last all day. Store the start time in `first_time`.

```python exercise
first_time = ""
# go through today's things in order, and keep the first start that is not empty
```

<!-- check
check("Question 3", lambda: first_time == "12:00", 'Go through put_in_order(pick_day(coach, today)). If row["start"] is not empty and first_time is still empty, write first_time = row["start"]')
-->

<details>
<summary>See the answer</summary>

```python solution
first_time = ""
for row in put_in_order(pick_day(coach, today)):
    if row["start"] != "" and first_time == "":
        first_time = row["start"]
```
</details>

## Test yourself

<details>
<summary>1. What does the helper do, in one sentence?</summary>

It looks at the calendar, keeps the things that are today, and writes them in order in one short message.
</details>

<details>
<summary>2. Why did we pretend that today is 2026-11-09?</summary>

So that the made-up calendar always has something in it, and everybody gets the same answers.
</details>

<details>
<summary>3. What does <code>==</code> ask?</summary>

"Are these two the same?" The answer is `True` or `False`.
</details>

<details>
<summary>4. Why do all day things come first in the list?</summary>

Their start is empty, and `sorted()` puts empty before any time.
</details>

<details>
<summary>5. Why do we write 09:00 and not 9:00?</summary>

The computer compares letter by letter. Without the 0 at the front, 10:00 would come before 9:00, because 1 comes before 9.
</details>

<details>
<summary>6. Somebody writes the date as 9 Nov 2026. What happens?</summary>

The helper misses it. It looks for `2026-11-09`, and the two pieces of text are different.
</details>

<details>
<summary>7. The message says there is nothing in the calendar. Is it always a free day?</summary>

No. Perhaps nobody wrote the plans down. The helper only knows what is in the calendar.
</details>

<details>
<summary>8. Why do we tell the computer our time zone?</summary>

The computer may be in another country, where it is still yesterday. Then it would give us the wrong day.
</details>

<details>
<summary>9. Which box in n8n is the clock, and what must you do to make it work?</summary>

**Every weekday at 7**. You must switch the workflow on.
</details>

## Practice work

**Build one for someone you know.**

1. Ask a friend or someone in your family: "What do you forget in the morning?"
2. Write their day as six rows. Put one row on another day, and make one row last all day. Use `2026-11-09` as today, so that it matches our pretend day.
3. Guess the list. Write it down by hand, in order.
4. Put your rows in a file with `date,start,end,what,where` on the first line. Upload it and run the helper on it. Does it match your list?
5. Now open the [fill-in-the-boxes notebook](https://colab.research.google.com/github/HackrLife/Automations/blob/main/calendar-day-plan/run.ipynb). Type in one of their real days and run it.
6. Read it to them at breakfast. Ask: "Is anything missing?"

**You have done it well if** the helper gives the same list as the one you wrote by hand, and your friend can tell you what comes first in their day.

## You built this

You can now make a helper that looks at a calendar and tells somebody what is on today. Here is where to go next:

- **Use it:** [the notebook with boxes](https://colab.research.google.com/github/HackrLife/Automations/blob/main/calendar-day-plan/run.ipynb), or [the free n8n file](free-workflow.json)
- **Go deeper:** [the full n8n version](workflow.json) reads your Google Calendar and emails you the list, and [the script](calendar_day_plan.py) does the job in Python
- **Next use case:** [read only what is new](../reading-digest/learn.md), one short note about new posts from websites you like
