# Use case 2: never lose a message

[Course home](../COURSE.md) · Back: [Use case 1](../news-tracker/learn.md)

**[Open this lesson in Colab](https://colab.research.google.com/github/HackrLife/Automations/blob/main/contact-form/learn.ipynb)** and do it there. You press play, and it marks your answers.

**Time:** about an hour · **Cost:** nothing · **Best after:** chapters 5 to 8

| Just want to use it? | |
| --- | --- |
| [Fill-in-the-boxes notebook](https://colab.research.google.com/github/HackrLife/Automations/blob/main/contact-form/run.ipynb) | Put in your own messages and press run. No code |
| [Free n8n file](free-workflow.json) | Paste it into n8n and press run. No logins |

## The story

*This is the business need: who has a problem, and what it costs them.*

Rosa walks dogs. People write to her from the form on her website.

Each message arrives as an email. It lands in between bills, news and offers. Last month she missed some. Those people found another dog walker.

Let's build her a helper. It will write every message in one book, and tap her on the shoulder. 📖

The helper does three things:

1. It tidies the message.
2. It checks that Rosa can write back.
3. It puts the message in the book and tells her.

Rosa is made up. Lots of people have her problem: a piano teacher, somebody who makes cakes, a gardener.

## Copy these three first

Before we ask a computer to do it, you do it. You only need your eyes and a finger to point with.

Read each message and choose one of these.

- ✅ **Book it.** We can write back
- ✋ **Check it.** There is no way to write back, or there is no message
- 🔁 **Skip it.** It is the same message twice

### Example 1: dog walker

| From | Email | Message | What do you do? |
| --- | --- | --- | --- |
| Tom | `TOM@example.com` | Can you walk Biscuit on Monday? | ✅ book it, and make the big letters in the email small |
| Ana | `ana@example.com` | How much is an hour? | ✅ book it |
| Ana | `ana@example.com` | How much is an hour? | 🔁 skip it, she pressed the button twice |
| Leo | `leo.example.com` | Do you walk big dogs? | ✋ check it, there is no @ |

**Count:** 4 in. 2 in the book, 1 to check, 1 skipped.

### Example 2: piano teacher

| From | Email | Message | What do you do? |
| --- | --- | --- | --- |
| Mia | `mia@example.com` | Do you teach beginners? | ✅ book it |
| Raj | `raj@example.com` | Is Saturday free? | ✅ book it |
| Zoe | `zoe@example.com` | (empty) | ✋ check it, there is no message |
| Raj | `raj@example.com` | Is Saturday free? | 🔁 skip it, we have this one |

**Count:** 4 in. 2 in the book, 1 to check, 1 skipped.

### Example 3: cake maker

| From | Email | Message | What do you do? |
| --- | --- | --- | --- |
| Ella | `ELLA@example.com` | I need a cake for 20 people | ✅ book it, and make the big letters in the email small |
| Ben | (empty) | Do you make cakes with no eggs? | ✋ check it, there is no email |
| Ella | `ella@example.com` | I need a cake for 20 people | 🔁 skip it, it is the same once the email is tidy |
| Kim | `kim@example.com` | Can you deliver on Friday? | ✅ book it |

**Count:** 4 in. 2 in the book, 1 to check, 1 skipped.

### What was the same each time?

1. Tidy the message.
2. Look for a way to write back.
3. Look for repeats.
4. Put it in the book.
5. Tell somebody.

Then count. 4 in = 2 in the book + 1 to check + 1 skipped. When the numbers add up, no message is lost.

That is all the helper will do. If you can do it by hand, you can teach a computer to do it.

### Example 4: gardener, and it's your turn

| From | Email | Message | What do you do? |
| --- | --- | --- | --- |
| Omar | `omar@example.com` | Can you cut my hedge? | ______ |
| Lily | `lily at example.com` | Do you plant trees? | ______ |
| Omar | `OMAR@example.com` | Can you cut my hedge? | ______ |
| Sue | `sue@example.com` | What do you charge? | ______ |

How many go in the book? How many to check? How many do you skip?

<details>
<summary>See the answer</summary>

| From | Email | Message | What do you do? |
| --- | --- | --- | --- |
| Omar | `omar@example.com` | Can you cut my hedge? | ✅ book it |
| Lily | `lily at example.com` | Do you plant trees? | ✋ check it, there is no @ |
| Omar | `OMAR@example.com` | Can you cut my hedge? | 🔁 skip it, it is the same once the email is tidy |
| Sue | `sue@example.com` | What do you charge? | ✅ book it |

4 in. 2 in the book, 1 to check, 1 skipped.
</details>

## What do we want to know?

*This is the problem, made small enough to solve.*

Use the five questions from [chapter 4](../foundations/04-plan-a-pipeline.md).

| Question | Rosa's answer |
| --- | --- |
| 1. What goes in? | Messages from the form. One row is one message |
| 2. What do we look for? | An `@` in the email, and some words in the message |
| 3. What do we add? | A short note to Rosa |
| 4. What comes out? | The book, and a small list to check |
| 5. When does it run? | The moment somebody presses Send |

Say it in one breath: **"When somebody writes to us, tidy the message, put it in the book and tell Rosa."**

## Build the data

*This is what the helper will read.*

We need messages. We start with made-up ones, because then we already know the right answer. You worked them out by hand.

**Run the first cell.** It makes four small files: dogs, piano, cakes and garden.

<!-- setup
FILES = {
    "dogs.csv": """name,email,message
  Tom ,TOM@example.com,Can you walk Biscuit on Monday?
Ana,ana@example.com,How much is an hour?
Ana,ana@example.com,How much is an hour?
Leo,leo.example.com,Do you walk big dogs?
""",
    "piano.csv": """name,email,message
 Mia,mia@example.com ,Do you teach beginners?
Raj,raj@example.com,Is Saturday free?
Zoe,zoe@example.com,
Raj,raj@example.com,Is Saturday free?
""",
    "cakes.csv": """name,email,message
Ella ,ELLA@example.com,I need a cake for 20 people
Ben,,Do you make cakes with no eggs?
Ella, ella@example.com,I need a cake for 20 people
Kim,kim@example.com,Can you deliver on Friday?
""",
    "garden.csv": """name,email,message
Omar ,omar@example.com,Can you cut my hedge?
Lily,lily at example.com,Do you plant trees?
Omar,OMAR@example.com,Can you cut my hedge?
Sue,sue@example.com,What do you charge?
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

Some names and emails in the files have extra spaces around them. People do that by accident when they type. The helper will clean them up.

## Set it up

*This is getting your tools out of the drawer.*

You know these two tools from chapter 7. One reads a file. The other saves a file. Run the cell.

```python
import csv


def read_file(name):
    with open(name, encoding="utf-8-sig") as file:
        return list(csv.DictReader(file))


def save_file(name, rows):
    if len(rows) == 0:
        print("Nothing to save in", name)
        return
    with open(name, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=rows[0].keys())
        writer.writeheader()
        writer.writerows(rows)
```

## Write the commands

*This is telling the computer what to do, one small step at a time.*

### Step 1: read the messages

The computer starts counting at 0. So `[0]` means the first row.

```python
# 1. dog walker
dogs = read_file("dogs.csv")
print(dogs[0]["message"])

# 2. piano teacher
piano = read_file("piano.csv")
print(piano[0]["message"])

# 3. cake maker
cakes = read_file("cakes.csv")
print(cakes[0]["message"])
```

```text
Can you walk Biscuit on Monday?
Do you teach beginners?
I need a cake for 20 people
```

**Now you try.** Read `garden.csv` and call it `garden`.

```python exercise
garden = ...
```

<!-- check
check("Step 1", lambda: len(garden) == 4 and garden[3]["name"] == "Sue", 'Write read_file("garden.csv")')
-->

<details>
<summary>See the answer</summary>

```python solution
garden = read_file("garden.csv")
```
</details>

### Step 2: tidy the message

You wipe your shoes before you come in. We wipe each message before it goes in the book.

`.strip()` takes away the spaces at the start and the end. `.lower()` makes all the letters small.

```python
# 1. dog walker
print("  Tom ".strip())
print("TOM@example.com".lower())

# 2. piano teacher
print(" Mia".strip())

# 3. cake maker
print(" ella@example.com".strip())
```

```text
Tom
tom@example.com
Mia
ella@example.com
```

You can use both, one after the other. Write `.strip().lower()`.

**Now you try.** Tidy the email `" OMAR@example.com "`. Take away the spaces and make the letters small. Call it `clean_email`.

```python exercise
clean_email = ...
```

<!-- check
check("Step 2", lambda: clean_email == "omar@example.com", 'Write " OMAR@example.com ".strip().lower()')
-->

<details>
<summary>See the answer</summary>

```python solution
clean_email = " OMAR@example.com ".strip().lower()
```
</details>

Here is a tool that tidies a whole message at once. It wipes the name, the email and the message.

```python
def tidy(row):
    return {
        "name": row["name"].strip(),
        "email": row["email"].strip().lower(),
        "message": row["message"].strip(),
    }
```

Use it on the first message from each file.

```python
# 1. dog walker
print(tidy(dogs[0]))

# 2. piano teacher
print(tidy(piano[0]))

# 3. cake maker
print(tidy(cakes[0]))
```

```text
{'name': 'Tom', 'email': 'tom@example.com', 'message': 'Can you walk Biscuit on Monday?'}
{'name': 'Mia', 'email': 'mia@example.com', 'message': 'Do you teach beginners?'}
{'name': 'Ella', 'email': 'ella@example.com', 'message': 'I need a cake for 20 people'}
```

The extra spaces are gone. The emails are all in small letters.

### Step 3: can we write back?

An email with no `@` is like a letter with no address. It has nowhere to go.

`in` asks a yes or no question: "is there an `@` in this email?" `True` means yes. `False` means no.

```python
# 1. dog walker
print("@" in "tom@example.com")
print("@" in "leo.example.com")

# 2. piano teacher
print("@" in "mia@example.com")

# 3. cake maker
print("@" in "kim@example.com")
```

```text
True
False
True
True
```

Leo's email has no `@`, so his answer is `False`.

We also need some words in the message. This tool asks both questions.

```python
def can_reply(row):
    return "@" in row["email"] and row["message"] != ""
```

- `""` means "nothing written here".
- `!=` means "is different from".
- `and` means both must be true. If one is false, the answer is `False`.

Try it on the three messages you put on the check list by hand.

```python
# 1. dog walker: Leo has no @
print(can_reply(tidy(dogs[3])))

# 2. piano teacher: Zoe has no message
print(can_reply(tidy(piano[2])))

# 3. cake maker: Ben has no email
print(can_reply(tidy(cakes[1])))
```

```text
False
False
False
```

All three say `False`. That matches what you did by hand.

**Now you try.** Lily wrote to the gardener. Her message is `garden[1]`. Tidy it, ask if we can reply, and call the answer `lily_ok`.

```python exercise
lily_ok = ...
```

<!-- check
check("Step 3", lambda: lily_ok is False, "Write can_reply(tidy(garden[1]))")
-->

<details>
<summary>See the answer</summary>

```python solution
lily_ok = can_reply(tidy(garden[1]))
```
</details>

### Step 4: have we seen it before?

A teacher ticks names on a register. If a name has a tick, that child is already here.

We do the same. We keep a list called `seen`. Then we ask, "is this one on the list?"

`.append()` adds one more thing to the end of a list.

```python
# 1. dog walker
seen = ["tom", "ana"]
print("ana" in seen)

# 2. piano teacher
seen = ["mia"]
print("raj" in seen)

# 3. cake maker
seen = []
seen.append("ella")
print("ella" in seen)
```

```text
True
False
True
```

Ana and Ella are on their lists. Raj is new.

**Now you try.** Is `"omar"` in the list `["omar", "lily"]`? Ask the computer, and call the answer `is_repeat`.

```python exercise
is_repeat = ...
```

<!-- check
check("Step 4", lambda: is_repeat is True, 'Write "omar" in ["omar", "lily"]')
-->

<details>
<summary>See the answer</summary>

```python solution
is_repeat = "omar" in ["omar", "lily"]
```
</details>

### Step 5: write the note

Now we tap Rosa on the shoulder. The note says who wrote, what they said, and where to reply.

It works like a card with gaps in it. The `f` at the front tells the computer there are gaps to fill. Each pair of curly brackets `{ }` is one gap.

```python
def write_note(row):
    return f'New message from {row["name"]}: "{row["message"]}" Reply to {row["email"]}'
```

```python
# 1. dog walker
print(write_note(tidy(dogs[0])))

# 2. piano teacher
print(write_note(tidy(piano[0])))

# 3. cake maker
print(write_note(tidy(cakes[3])))
```

```text
New message from Tom: "Can you walk Biscuit on Monday?" Reply to tom@example.com
New message from Mia: "Do you teach beginners?" Reply to mia@example.com
New message from Kim: "Can you deliver on Friday?" Reply to kim@example.com
```

**Now you try.** Sue wrote to the gardener. Her message is `garden[3]`. Tidy it, write the note, and call it `sue_note`.

```python exercise
sue_note = ...
```

<!-- check
check("Step 5", lambda: sue_note == 'New message from Sue: "What do you charge?" Reply to sue@example.com', "Write write_note(tidy(garden[3]))")
-->

<details>
<summary>See the answer</summary>

```python solution
sue_note = write_note(tidy(garden[3]))
```
</details>

### Step 6: sort them all

Now do every message, one at a time. This is a tool, so you only have to run it. The notes tell you what each part does.

```python
def sort_messages(rows):
    book = []                                          # messages we can answer
    to_check = []                                      # messages to look at by hand
    seen = []                                          # our register
    repeats = 0                                        # how many we skipped
    for row in rows:                                   # one message at a time
        row = tidy(row)                                # wipe its shoes
        ticket = row["email"] + " " + row["message"]   # who wrote, and what they said
        if ticket in seen:                             # we have this one already
            repeats = repeats + 1
        else:                                          # this one is new
            seen.append(ticket)                        # tick it on the register
            if can_reply(row):                         # can we write back?
                book.append(row)
            else:
                to_check.append(row)
    return book, to_check, repeats
```

The `ticket` is the email and the message joined together. So Ana can write again with a new question, and it will still go in the book. Only the very same message is skipped.

Use it on all three. Do the numbers match what you counted by hand?

```python
# 1. dog walker
book, to_check, repeats = sort_messages(dogs)
print("Dog walker:", len(book), "in the book,", len(to_check), "to check,", repeats, "skipped")

# 2. piano teacher
book, to_check, repeats = sort_messages(piano)
print("Piano teacher:", len(book), "in the book,", len(to_check), "to check,", repeats, "skipped")

# 3. cake maker
book, to_check, repeats = sort_messages(cakes)
print("Cake maker:", len(book), "in the book,", len(to_check), "to check,", repeats, "skipped")
```

```text
Dog walker: 2 in the book, 1 to check, 1 skipped
Piano teacher: 2 in the book, 1 to check, 1 skipped
Cake maker: 2 in the book, 1 to check, 1 skipped
```

`len()` counts how many things are in a list.

**Now you try.** Sort the gardener's messages. Keep the three names that are there, and change what comes after the `=`.

```python exercise
garden_book, garden_check, garden_repeats = [], [], 0
```

<!-- check
check("Step 6", lambda: len(garden_book) == 2 and len(garden_check) == 1 and garden_repeats == 1, "Write garden_book, garden_check, garden_repeats = sort_messages(garden)")
-->

<details>
<summary>See the answer</summary>

```python solution
garden_book, garden_check, garden_repeats = sort_messages(garden)
```
</details>

## Run it

*This is putting the steps together and pressing go.*

### The whole helper

Read, sort, save, tell. We save two files: the book, and the list to check. Then we print a note for each message in the book.

```python
# 1. dog walker
rows = read_file("dogs.csv")
book, to_check, repeats = sort_messages(rows)
save_file("dogs_book.csv", book)
save_file("dogs_check.csv", to_check)
for row in book:
    print(write_note(row))

# 2. piano teacher
rows = read_file("piano.csv")
book, to_check, repeats = sort_messages(rows)
save_file("piano_book.csv", book)
save_file("piano_check.csv", to_check)
for row in book:
    print(write_note(row))

# 3. cake maker
rows = read_file("cakes.csv")
book, to_check, repeats = sort_messages(rows)
save_file("cakes_book.csv", book)
save_file("cakes_check.csv", to_check)
for row in book:
    print(write_note(row))
```

```text
New message from Tom: "Can you walk Biscuit on Monday?" Reply to tom@example.com
New message from Ana: "How much is an hour?" Reply to ana@example.com
New message from Mia: "Do you teach beginners?" Reply to mia@example.com
New message from Raj: "Is Saturday free?" Reply to raj@example.com
New message from Ella: "I need a cake for 20 people" Reply to ella@example.com
New message from Kim: "Can you deliver on Friday?" Reply to kim@example.com
```

Each person gets two notes. In Colab, click the folder on the left to see the new files.

**Now you try.** Do it all for the gardener. Save `garden_book.csv` and `garden_check.csv`. Put each note in the list called `notes`.

```python exercise
notes = []
# read, sort, save both files
# then go through the book and add each note to notes
```

<!-- check
check("The notes", lambda: notes == ['New message from Omar: "Can you cut my hedge?" Reply to omar@example.com', 'New message from Sue: "What do you charge?" Reply to sue@example.com'], 'Read "garden.csv" and sort it, then for row in book: notes.append(write_note(row))')
check("The book", lambda: "Sue" in open("garden_book.csv").read(), 'Write save_file("garden_book.csv", book)')
-->

<details>
<summary>See the answer</summary>

```python solution
notes = []
rows = read_file("garden.csv")
book, to_check, repeats = sort_messages(rows)
save_file("garden_book.csv", book)
save_file("garden_check.csv", to_check)
for row in book:
    notes.append(write_note(row))
```
</details>

### Now with your own message

So far other people did the writing. Now it's you. Run this cell once as it is. Then change the name, the email and the message, and run it again.

```python
my_message = {"name": " Your name ", "email": "YOU@example.com", "message": "Hello, can you help me?"}

row = tidy(my_message)
if can_reply(row):
    print(write_note(row))
else:
    print("Please check this one by hand. The email has no @, or the message is empty.")
```

```text
New message from Your name: "Hello, can you help me?" Reply to you@example.com
```

Now take the `@` out of the email and run it once more. The helper asks you to check it.

### When the helper gets it wrong

The helper only looks for an `@` and some words. These three fool it:

```python
# 1. dog walker: a spelling mistake in the address
print(can_reply({"name": "Tom", "email": "tom@exmaple.com", "message": "Can you walk Biscuit on Monday?"}))

# 2. piano teacher: this address isn't real
print(can_reply({"name": "Raj", "email": "asdf@asdf", "message": "Is Saturday free?"}))

# 3. cake maker: this is an advert
print(can_reply({"name": "Best Deals", "email": "sales@example.com", "message": "Buy cheap shoes now"}))
```

```text
True
True
True
```

It said yes to all three. Look closely at the first one. The word `example` is spelt wrong, so a reply would not reach Tom.

The helper can only see that there is an `@`. It can't tell if the address works, or if the message is an advert.

There are two things you can do:

1. **Read the book yourself.** You will spot an advert quickly.
2. **Send an answer.** That is how you find out if an address works.

Later in the course, use case 12 sorts adverts.

### Look after people's details

Names and emails belong to people. They lent them to you so that you could write back. Please take good care of them.

- Only ask for what you need.
- Keep the book private.
- Delete a message when the person asks you to.

## Wire up the boxes

*This is the same helper in n8n, so that it can run while you sleep.*

n8n can do something the notebook can't. It makes a real form with its own web address. People can open it and write to you.

Somebody has already joined the boxes, and you only paste them.

1. Open the JSON below and press the copy button in its corner. In Colab, open [the file on GitHub](free-workflow.json) and use the copy button there.
2. In n8n, make a new workflow. Click the empty space and paste with **Ctrl and V**, or **Cmd and V** on a Mac.
3. This one has two ways to start: the made-up messages, and the real form. Click the small arrow beside the run button and choose **from Click to run**. That is the made-up messages.
4. Press run.

<details>
<summary><b>Show the n8n file to copy</b></summary>

<!-- insert file: free-workflow.json -->
```json
{
  "name": "Sort contact form messages for free, with no accounts",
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
      "name": "Practice messages",
      "type": "n8n-nodes-base.code",
      "typeVersion": 2,
      "position": [
        220,
        0
      ],
      "parameters": {
        "jsCode": "// Made-up messages. Change them, or add your own in the same shape.\nconst messages = [\n  {\n    \"name\": \"  Tom \",\n    \"email\": \"TOM@example.com\",\n    \"message\": \"Can you walk Biscuit on Monday?\"\n  },\n  {\n    \"name\": \"Ana\",\n    \"email\": \"ana@example.com\",\n    \"message\": \"How much is an hour?\"\n  },\n  {\n    \"name\": \"Ana\",\n    \"email\": \"ana@example.com\",\n    \"message\": \"How much is an hour?\"\n  },\n  {\n    \"name\": \"Leo\",\n    \"email\": \"leo.example.com\",\n    \"message\": \"Do you walk big dogs?\"\n  }\n];\nreturn messages.map(message => ({ json: message }));"
      }
    },
    {
      "name": "Contact form",
      "type": "n8n-nodes-base.formTrigger",
      "typeVersion": 2.5,
      "position": [
        220,
        220
      ],
      "parameters": {
        "authentication": "none",
        "formTitle": "Get in touch",
        "formDescription": "Tell us what you need and we will write back.",
        "formFields": {
          "values": [
            {
              "fieldLabel": "Name",
              "fieldName": "name",
              "fieldType": "text",
              "placeholder": "Your name",
              "requiredField": true
            },
            {
              "fieldLabel": "Email",
              "fieldName": "email",
              "fieldType": "email",
              "placeholder": "you@example.com",
              "requiredField": true
            },
            {
              "fieldLabel": "Message",
              "fieldName": "message",
              "fieldType": "textarea",
              "placeholder": "How can we help?",
              "requiredField": true
            }
          ]
        },
        "responseMode": "onReceived",
        "options": {
          "path": "contact-form-practice",
          "buttonLabel": "Send message",
          "respondWithOptions": {
            "values": {
              "respondWith": "text",
              "formSubmittedText": "Thank you. We have your message."
            }
          }
        }
      }
    },
    {
      "name": "Tidy the message",
      "type": "n8n-nodes-base.set",
      "typeVersion": 3.4,
      "position": [
        460,
        100
      ],
      "parameters": {
        "mode": "manual",
        "includeOtherFields": false,
        "assignments": {
          "assignments": [
            {
              "id": "name",
              "name": "name",
              "value": "={{ $json.name.trim() }}",
              "type": "string"
            },
            {
              "id": "email",
              "name": "email",
              "value": "={{ $json.email.trim().toLowerCase() }}",
              "type": "string"
            },
            {
              "id": "message",
              "name": "message",
              "value": "={{ $json.message.trim() }}",
              "type": "string"
            }
          ]
        },
        "options": {}
      }
    },
    {
      "name": "Skip repeats",
      "type": "n8n-nodes-base.removeDuplicates",
      "typeVersion": 1.1,
      "position": [
        680,
        100
      ],
      "parameters": {
        "compare": "selectedFields",
        "fieldsToCompare": "email, message",
        "options": {}
      }
    },
    {
      "name": "Can we reply?",
      "type": "n8n-nodes-base.if",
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
              "id": "at",
              "leftValue": "={{ $json.email }}",
              "operator": {
                "type": "string",
                "operation": "contains"
              },
              "rightValue": "@"
            },
            {
              "id": "msg",
              "leftValue": "={{ $json.message }}",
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
      "name": "Put it in the book",
      "type": "n8n-nodes-base.set",
      "typeVersion": 3.4,
      "position": [
        1140,
        0
      ],
      "parameters": {
        "mode": "manual",
        "includeOtherFields": false,
        "assignments": {
          "assignments": [
            {
              "id": "name",
              "name": "name",
              "value": "={{ $json.name }}",
              "type": "string"
            },
            {
              "id": "email",
              "name": "email",
              "value": "={{ $json.email }}",
              "type": "string"
            },
            {
              "id": "message",
              "name": "message",
              "value": "={{ $json.message }}",
              "type": "string"
            }
          ]
        },
        "options": {}
      }
    },
    {
      "name": "Write me a note",
      "type": "n8n-nodes-base.set",
      "typeVersion": 3.4,
      "position": [
        1360,
        0
      ],
      "parameters": {
        "mode": "manual",
        "includeOtherFields": false,
        "assignments": {
          "assignments": [
            {
              "id": "note",
              "name": "note",
              "value": "=New message from {{ $json.name }}: \"{{ $json.message }}\" Reply to {{ $json.email }}",
              "type": "string"
            }
          ]
        },
        "options": {}
      }
    },
    {
      "name": "Check by hand",
      "type": "n8n-nodes-base.set",
      "typeVersion": 3.4,
      "position": [
        1140,
        220
      ],
      "parameters": {
        "mode": "manual",
        "includeOtherFields": true,
        "assignments": {
          "assignments": [
            {
              "id": "why",
              "name": "why",
              "value": "={{ $json.message ? \"The email address has no @\" : \"The message is empty\" }}",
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
        -20,
        -240
      ],
      "parameters": {
        "width": 460,
        "height": 190,
        "content": "## Free to run\nNo accounts, no keys, no AI. Use the small arrow beside the run button to choose where to start.\n\n**Click to run** tries the made-up messages. **Contact form** opens a real form for you to fill in.\n\nThen open **Write me a note**."
      }
    }
  ],
  "connections": {
    "Click to run": {
      "main": [
        [
          {
            "node": "Practice messages",
            "type": "main",
            "index": 0
          }
        ]
      ]
    },
    "Practice messages": {
      "main": [
        [
          {
            "node": "Tidy the message",
            "type": "main",
            "index": 0
          }
        ]
      ]
    },
    "Contact form": {
      "main": [
        [
          {
            "node": "Tidy the message",
            "type": "main",
            "index": 0
          }
        ]
      ]
    },
    "Tidy the message": {
      "main": [
        [
          {
            "node": "Skip repeats",
            "type": "main",
            "index": 0
          }
        ]
      ]
    },
    "Skip repeats": {
      "main": [
        [
          {
            "node": "Can we reply?",
            "type": "main",
            "index": 0
          }
        ]
      ]
    },
    "Can we reply?": {
      "main": [
        [
          {
            "node": "Put it in the book",
            "type": "main",
            "index": 0
          }
        ],
        [
          {
            "node": "Check by hand",
            "type": "main",
            "index": 0
          }
        ]
      ]
    },
    "Put it in the book": {
      "main": [
        [
          {
            "node": "Write me a note",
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

Almost every box is a step you already know:

| Box in n8n | Your step |
| --- | --- |
| Click to run | You, pressing play |
| Practice messages | `dogs.csv` |
| Contact form | A real form that people can fill in |
| Tidy the message | Step 2, tidy |
| Skip repeats | Step 4, have we seen it before? |
| Can we reply? | Step 3, can we write back? |
| Put it in the book | The book |
| Write me a note | Step 5, write the note |
| Check by hand | The list to check |

**What you should see.** 4 messages go in. 3 are left after **Skip repeats**. Then 2 reach **Write me a note**, and 1 reaches **Check by hand**. These are the same numbers you counted for the dog walker.

### Try the real form

1. Click the small arrow beside the run button and choose **from Contact form**.
2. Press run. Your form opens in a new tab. If it doesn't, open the **Contact form** box and copy its **Test URL** into a new tab.
3. Fill in the form. Put a space before your name and use some big letters in the email.
4. Press **Send message**.
5. Go back to n8n and open **Write me a note**. Your name and email are tidy.

The test form takes one message each time. To send another, press run again.

The form asks for an email and a message. It won't let people leave them out.

### Make it yours

Open the **Contact form** box. Change the title to your own. Then change the questions to the ones you want to ask.

If you change the name of a question, the other boxes may still look for the old name. So change one thing at a time, and test the form after each change.

### Save it for real

The [full version](workflow.json) does two more things. It writes each message to a Google Sheet, and it emails you.

It needs your Google Sheets and Gmail logins in n8n. When the email comes, press **Reply**. Your answer goes to the person who wrote.

The [step-by-step tutorial](https://www.hackrlife.com/p/contact-form-google-sheets-email-n8n) shows every setting.

**Switch it on.** The form only has a lasting address once the workflow is switched on. Do that before you share the form with people.

## Practice

**1. Dog walker.** Rosa wants to know who is in her book. Sort `dogs` first. Then fill the list `names` with the name from each message in the book.

```python exercise
names = []
# call sort_messages(dogs), then go through the book
```

<!-- check
check("Question 1", lambda: names == ["Tom", "Ana"], 'book, to_check, repeats = sort_messages(dogs), then for row in book: names.append(row["name"])')
-->

<details>
<summary>See the answer</summary>

```python solution
names = []
book, to_check, repeats = sort_messages(dogs)
for row in book:
    names.append(row["name"])
```
</details>

**2. Piano teacher.** Zoe's message is on the list to check. The teacher wants to know why. Tidy `piano[2]`. If its message is empty, set `why` to `"no message"`.

```python exercise
why = ""
# write an if. == asks "are these two the same?"
```

<!-- check
check("Question 2", lambda: why == "no message", 'if tidy(piano[2])["message"] == "": then why = "no message"')
-->

<details>
<summary>See the answer</summary>

```python solution
why = ""
if tidy(piano[2])["message"] == "":
    why = "no message"
```
</details>

**3. Cake maker.** Sort `cakes`. Then make a list called `big_orders` with every message in the book that has the word `cake` in it.

```python exercise
big_orders = []
# sort cakes, go through the book, and look for "cake" in each message
```

<!-- check
check("Question 3", lambda: big_orders == ["I need a cake for 20 people"], 'book, to_check, repeats = sort_messages(cakes), then for row in book: if "cake" in row["message"]: append row["message"]')
-->

<details>
<summary>See the answer</summary>

```python solution
big_orders = []
book, to_check, repeats = sort_messages(cakes)
for row in book:
    if "cake" in row["message"]:
        big_orders.append(row["message"])
```
</details>

## Test yourself

<details>
<summary>1. What does the helper do, in one sentence?</summary>

It tidies each message, skips repeats, puts the ones we can answer in the book, and writes a note about each one.
</details>

<details>
<summary>2. Why do we tidy before we look for repeats?</summary>

`ELLA@example.com` and `ella@example.com` look different to a computer. Once they are tidy, they are the same, so it can spot the repeat.
</details>

<details>
<summary>3. An email has no @. What does that mean?</summary>

We can't write back to it. It is like a letter with no address. The message goes on the list to check.
</details>

<details>
<summary>4. What happens to a message on the check list?</summary>

It is saved in its own small file. A person looks at it and decides what to do. It is not thrown away.
</details>

<details>
<summary>5. 10 messages go in. 7 are in the book and 2 are to check. How many were skipped?</summary>

1. 7 and 2 make 9, and 1 more makes 10.
</details>

<details>
<summary>6. Is asdf@asdf a real address? What does the helper say?</summary>

No, it isn't real. The helper still says `True`, because it only looks for the `@`.
</details>

<details>
<summary>7. Why do we count at the end?</summary>

To be sure no message is lost. The book, the check list and the skipped ones should add up to the number that came in.
</details>

<details>
<summary>8. Who may see the book?</summary>

Only the people who need it to answer the messages. Names and emails are private.
</details>

<details>
<summary>9. Which box in n8n is Step 3?</summary>

**Can we reply?** It looks for a way to write back.
</details>

## Practice work

**Build one for someone you know.**

1. Find a friend or someone in your family who gets messages. Ask: "What do people write to you?"
2. Make up six messages like those. Make one a repeat, and leave the email out of one.
3. Guess the counts. How many in the book, how many to check, how many skipped?
4. Put your messages in a file with `name,email,message` on the first line. Upload it and run the helper on it. If a message has a comma in it, put double quotes `"` around that message.
5. Now open the [fill-in-the-boxes notebook](https://colab.research.google.com/github/HackrLife/Automations/blob/main/contact-form/run.ipynb) and use it with their own list.
6. Show them. Ask: "Would this have helped you last week?"

**You have done it well if** the counts match your guess, and your friend knows what to do with the check list.

## You built this

You can now make a helper that keeps every message in one book and tells somebody when a new one comes. Here is where to go next:

- **Use it:** [the notebook with boxes](https://colab.research.google.com/github/HackrLife/Automations/blob/main/contact-form/run.ipynb), or [the free n8n file](free-workflow.json)
- **Go deeper:** [the full version](workflow.json) adds Google Sheets and Gmail, and [the script](contact_form.py) is there for you to read
- **Next use case:** [know your day before it starts](../calendar-day-plan/learn.md), one short list of what is on today
