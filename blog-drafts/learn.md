# Use case 6: turn one piece of writing into three

[Course home](../COURSE.md) · Back: [Use case 5](../receipts-tracker/learn.md)

**[Open this lesson in Colab](https://colab.research.google.com/github/HackrLife/Automations/blob/main/blog-drafts/learn.ipynb)** and do it there. You press play, and it marks your answers.

**Time:** about an hour · **Cost:** nothing · **Best after:** chapters 5 to 7

| Just want to use it? | |
| --- | --- |
| [Fill-in-the-boxes notebook](https://colab.research.google.com/github/HackrLife/Automations/blob/main/blog-drafts/run.ipynb) | Type your title, your text and your link, and press run. No code |
| [Free n8n file](free-workflow.json) | Paste it into n8n and press run. No logins |

## The story

*This is the business need: who has a problem, and what it costs them.*

Hana bakes bread. She also writes a little about it for the shop's website.

Last week she wrote five good sentences about keeping bread soft. Now she wants to share them in three more places:

- one **short post**
- a **thread**, which is a few small posts in a row
- an **email**

Each place has room for a different number of words. So Hana sits there and cuts, counts, and cuts again. Most weeks she gives up, and nobody reads what she wrote.

Let's build her a helper. One piece of writing goes in, and three drafts come out. 🍞

A draft is a first try. Hana reads each one, and then she posts it herself.

Hana is made up. Lots of people have her problem: a gardener with tips to share, a bike shop with advice, a library with news.

## Copy these three first

Before we ask a computer to do it, you do it. You only need your fingers, for counting.

The helper uses only Hana's own sentences. It never cuts a sentence in half. Here are the rules:

- 📝 **Short post:** 20 words at most. Start with the first sentence. Keep adding whole sentences until the next one does not fit. Then put the link on the next line.
- 🧵 **Thread:** 12 words at most in each post. Fill the first post, then start a new one. Go on until every sentence has a place. Number the posts 1/4, 2/4 and so on.
- ✉️ **Email:** the title, the first sentence, and the link.

The links, the titles and the numbers in front do not count as words.

### Example 1: bread

**Title:** How to keep bread soft

**Link:** `https://example.com/bread`

| Sentence | Words |
| --- | --- |
| Fresh bread goes hard when it dries out. | 8 |
| Keep it in a paper bag on day one. | 9 |
| Move it to a tin on day two. | 8 |
| Never put it in the fridge. | 6 |
| Old bread makes lovely toast. | 5 |

**📝 Short post.** The first two sentences make 17 words. The third would make 25, and that is too many. So we stop at two.

> Fresh bread goes hard when it dries out. Keep it in a paper bag on day one.<br>
> `https://example.com/bread`

**🧵 Thread.** The last two sentences are small, so they share a post. Together they make 11 words.

> 1/4 Fresh bread goes hard when it dries out.<br>
> 2/4 Keep it in a paper bag on day one.<br>
> 3/4 Move it to a tin on day two.<br>
> 4/4 Never put it in the fridge. Old bread makes lovely toast.

**✉️ Email.**

> Subject: How to keep bread soft
>
> Fresh bread goes hard when it dries out.
>
> Read the rest: `https://example.com/bread`

### Example 2: plants

**Title:** When to water your plants

**Link:** `https://example.com/plants`

| Sentence | Words |
| --- | --- |
| Water in the morning. | 4 |
| The sun is still low then. | 6 |
| Push a finger into the soil. | 6 |
| If it feels wet, wait a day. | 7 |
| Big pots stay wet for longer than small ones. | 9 |

**📝 Short post.** The first three sentences make 16 words. The fourth would make 23. So we stop at three.

> Water in the morning. The sun is still low then. Push a finger into the soil.<br>
> `https://example.com/plants`

**🧵 Thread.** The first two sentences share a post. Together they make 10 words.

> 1/4 Water in the morning. The sun is still low then.<br>
> 2/4 Push a finger into the soil.<br>
> 3/4 If it feels wet, wait a day.<br>
> 4/4 Big pots stay wet for longer than small ones.

**✉️ Email.**

> Subject: When to water your plants
>
> Water in the morning.
>
> Read the rest: `https://example.com/plants`

### Example 3: bikes

**Title:** Three checks before you ride

**Link:** `https://example.com/bikes`

| Sentence | Words |
| --- | --- |
| Squeeze both tyres. | 3 |
| They should feel hard. | 4 |
| Pull both brakes. | 3 |
| The wheels should stop at once. | 6 |
| Look at the chain and wipe off any mud. | 9 |

**📝 Short post.** The first four sentences make 16 words. The fifth would make 25. So we stop at four.

> Squeeze both tyres. They should feel hard. Pull both brakes. The wheels should stop at once.<br>
> `https://example.com/bikes`

**🧵 Thread.** The first three sentences share a post. Together they make 10 words.

> 1/3 Squeeze both tyres. They should feel hard. Pull both brakes.<br>
> 2/3 The wheels should stop at once.<br>
> 3/3 Look at the chain and wipe off any mud.

**✉️ Email.**

> Subject: Three checks before you ride
>
> Squeeze both tyres.
>
> Read the rest: `https://example.com/bikes`

### What was the same each time?

1. Cut the text into sentences.
2. Count the words in each one.
3. Keep adding whole sentences while they fit.
4. When the next one does not fit, stop, or start a new post.
5. Add the link, the title or the number.

That is all the helper will do. If you can do it with your fingers, you can teach a computer to do it.

### Example 4: reading, and it's your turn

**Title:** A good place to read

**Link:** `https://example.com/reading`

| Sentence | Words |
| --- | --- |
| Find a chair that fits you. | ______ |
| Put a lamp behind your shoulder. | ______ |
| Leave your phone in another room. | ______ |
| Tea helps. | ______ |
| So does a cat. | ______ |

Which sentences go in the short post? How many posts are in the thread? What does the email say?

<details>
<summary>See the answer</summary>

| Sentence | Words |
| --- | --- |
| Find a chair that fits you. | 6 |
| Put a lamp behind your shoulder. | 6 |
| Leave your phone in another room. | 6 |
| Tea helps. | 2 |
| So does a cat. | 4 |

**📝 Short post.** The first four sentences make exactly 20 words. Exactly 20 is allowed. The fifth would make 24, so we stop at four.

> Find a chair that fits you. Put a lamp behind your shoulder. Leave your phone in another room. Tea helps.<br>
> `https://example.com/reading`

**🧵 Thread.** There are two posts, and each one has exactly 12 words.

> 1/2 Find a chair that fits you. Put a lamp behind your shoulder.<br>
> 2/2 Leave your phone in another room. Tea helps. So does a cat.

**✉️ Email.**

> Subject: A good place to read
>
> Find a chair that fits you.
>
> Read the rest: `https://example.com/reading`
</details>

## What do we want to know?

*This is the problem, made small enough to solve.*

Use the five questions from [chapter 4](../foundations/04-plan-a-pipeline.md).

| Question | Hana's answer |
| --- | --- |
| 1. What goes in? | One piece of writing: a title, some text and a link |
| 2. What do we look for? | Where each sentence ends, and how many words it has |
| 3. What do we add? | The link, the title, and a number on each post in the thread |
| 4. What comes out? | Three drafts: a short post, a thread and an email |
| 5. When does it run? | When Hana has written something new and presses run |

Say it in one breath: **"When I have written something, turn it into a short post, a thread and an email, using my own sentences."**

## Build the data

*This is what the helper will read.*

We need some writing. We start with the four small pieces you have just done by hand. You already know the right answers, so you can tell if the helper is working.

**Run the first cell.** It makes four small files: bread, plants, bikes and reading. In each file, the title is on the first line and the text is on the second line. The cell also keeps the four links.

<!-- setup
FILES = {
    "bread.txt": """How to keep bread soft
Fresh bread goes hard when it dries out. Keep it in a paper bag on day one. Move it to a tin on day two. Never put it in the fridge. Old bread makes lovely toast.
""",
    "plants.txt": """When to water your plants
Water in the morning. The sun is still low then. Push a finger into the soil. If it feels wet, wait a day. Big pots stay wet for longer than small ones.
""",
    "bikes.txt": """Three checks before you ride
Squeeze both tyres. They should feel hard. Pull both brakes. The wheels should stop at once. Look at the chain and wipe off any mud.
""",
    "reading.txt": """A good place to read
Find a chair that fits you. Put a lamp behind your shoulder. Leave your phone in another room. Tea helps. So does a cat.
""",
}
for name, text in FILES.items():
    with open(name, "w", encoding="utf-8") as file:
        file.write(text)

links = {
    "bread": "https://example.com/bread",
    "plants": "https://example.com/plants",
    "bikes": "https://example.com/bikes",
    "reading": "https://example.com/reading",
}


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

First, tell the computer how much room there is. It doesn't know until you tell it.

```python
short_post_words = 20
thread_words = 12
print("Short post:", short_post_words, "words at most")
print("Thread:", thread_words, "words at most in each post")
```

```text
Short post: 20 words at most
Thread: 12 words at most in each post
```

Now look at the links. They are kept in a list with names. You ask for a link by its name.

```python
# 1. bread
print(links["bread"])

# 2. plants
print(links["plants"])

# 3. bikes
print(links["bikes"])
```

```text
https://example.com/bread
https://example.com/plants
https://example.com/bikes
```

## Write the commands

*This is telling the computer what to do, one small step at a time.*

### Step 1: read the post

Each file has a title on one line and the text on the next. We want to pull them apart.

The computer writes `\n` when it means "start a new line". So we cut at `\n`.

```python
# 1. bread
print("How to keep bread soft\nFresh bread goes hard when it dries out.".split("\n"))

# 2. plants
print("When to water your plants\nWater in the morning.".split("\n"))

# 3. bikes
print("Three checks before you ride\nSqueeze both tyres.".split("\n"))
```

```text
['How to keep bread soft', 'Fresh bread goes hard when it dries out.']
['When to water your plants', 'Water in the morning.']
['Three checks before you ride', 'Squeeze both tyres.']
```

Each one is now in two pieces. The title comes first, and the text comes next.

Here is a tool that does this for a whole file. Run the cell.

```python
def read_post(name):
    with open(name, encoding="utf-8-sig") as file:
        lines = file.read().strip().split("\n")
    return lines[0], " ".join(lines[1:])
```

`lines[0]` is the first line, because computers start counting at 0. `lines[1:]` is all the lines after it.

The tool gives back **two** things: the title and the text. So you catch them with two names, one for each hand.

```python
# 1. bread
bread_title, bread_text = read_post("bread.txt")
print(bread_title)

# 2. plants
plants_title, plants_text = read_post("plants.txt")
print(plants_title)

# 3. bikes
bikes_title, bikes_text = read_post("bikes.txt")
print(bikes_title)
```

```text
How to keep bread soft
When to water your plants
Three checks before you ride
```

**Now you try.** Read `reading.txt`. Call the two things `reading_title` and `reading_text`.

```python exercise
reading_title, reading_text = ..., ...
```

<!-- check
check("Step 1", lambda: reading_title == "A good place to read" and reading_text.startswith("Find a chair"), 'Write reading_title, reading_text = read_post("reading.txt")')
-->

<details>
<summary>See the answer</summary>

```python solution
reading_title, reading_text = read_post("reading.txt")
```
</details>

### Step 2: cut it into sentences

A sentence ends with a full stop, and then there is a space. That is where we want to cut.

First we draw a little line there, like this: `|`. That is what `.replace()` does. Then `.split("|")` cuts at every line. It is like marking a cake before you slice it.

```python
# 1. bread
print("Never put it in the fridge. Old bread makes lovely toast.".replace(". ", ".|").split("|"))

# 2. plants
print("Water in the morning. The sun is still low then.".replace(". ", ".|").split("|"))

# 3. bikes
print("Squeeze both tyres. They should feel hard.".replace(". ", ".|").split("|"))
```

```text
['Never put it in the fridge.', 'Old bread makes lovely toast.']
['Water in the morning.', 'The sun is still low then.']
['Squeeze both tyres.', 'They should feel hard.']
```

Some sentences end with `!` or `?`. This tool looks for those too.

```python
def split_sentences(text):
    text = text.replace(". ", ".|").replace("! ", "!|").replace("? ", "?|")
    return text.split("|")
```

Use it on all three. `len` tells you how many sentences there are.

```python
# 1. bread
bread_sentences = split_sentences(bread_text)
print("Bread:", len(bread_sentences), "sentences. The first is:", bread_sentences[0])

# 2. plants
plants_sentences = split_sentences(plants_text)
print("Plants:", len(plants_sentences), "sentences. The first is:", plants_sentences[0])

# 3. bikes
bikes_sentences = split_sentences(bikes_text)
print("Bikes:", len(bikes_sentences), "sentences. The first is:", bikes_sentences[0])
```

```text
Bread: 5 sentences. The first is: Fresh bread goes hard when it dries out.
Plants: 5 sentences. The first is: Water in the morning.
Bikes: 5 sentences. The first is: Squeeze both tyres.
```

**Now you try.** Cut `reading_text` into sentences and call them `reading_sentences`.

```python exercise
reading_sentences = ...
```

<!-- check
check("Step 2", lambda: len(reading_sentences) == 5 and reading_sentences[3] == "Tea helps.", "Write split_sentences(reading_text)")
-->

<details>
<summary>See the answer</summary>

```python solution
reading_sentences = split_sentences(reading_text)
```
</details>

### Step 3: count the words

You counted on your fingers. The computer cuts the sentence into words, and then counts the pieces.

`.split()` with nothing in the brackets cuts at the spaces. `len` counts the pieces.

```python
# 1. bread
pieces = "Old bread makes lovely toast.".split()
print(pieces, len(pieces))

# 2. plants
pieces = "Water in the morning.".split()
print(pieces, len(pieces))

# 3. bikes
pieces = "Pull both brakes.".split()
print(pieces, len(pieces))
```

```text
['Old', 'bread', 'makes', 'lovely', 'toast.'] 5
['Water', 'in', 'the', 'morning.'] 4
['Pull', 'both', 'brakes.'] 3
```

Now put those two jobs in one tool.

```python
def count_words(text):
    return len(text.split())
```

Use it on every sentence. Do the numbers match your fingers?

```python
# 1. bread
print("Bread")
for sentence in bread_sentences:
    print(count_words(sentence), sentence)

# 2. plants
print("Plants")
for sentence in plants_sentences:
    print(count_words(sentence), sentence)

# 3. bikes
print("Bikes")
for sentence in bikes_sentences:
    print(count_words(sentence), sentence)
```

```text
Bread
8 Fresh bread goes hard when it dries out.
9 Keep it in a paper bag on day one.
8 Move it to a tin on day two.
6 Never put it in the fridge.
5 Old bread makes lovely toast.
Plants
4 Water in the morning.
6 The sun is still low then.
6 Push a finger into the soil.
7 If it feels wet, wait a day.
9 Big pots stay wet for longer than small ones.
Bikes
3 Squeeze both tyres.
4 They should feel hard.
3 Pull both brakes.
6 The wheels should stop at once.
9 Look at the chain and wipe off any mud.
```

**Now you try.** Count the words in the first reading sentence. The first one is `reading_sentences[0]`. Store the number as `reading_count`.

```python exercise
reading_count = ...
```

<!-- check
check("Step 3", lambda: reading_count == 6, "Write count_words(reading_sentences[0])")
-->

<details>
<summary>See the answer</summary>

```python solution
reading_count = count_words(reading_sentences[0])
```
</details>

### Step 4: fill a post

This is the hardest step in the lesson. Go slowly. You can read it twice.

Think of packing a bag. You pick up the next thing. Is there room? Put it in. Is there no room? Close the bag and open a new one.

Here the bag is a post, and the things are sentences.

First, let's only ask "does it fit?" `<=` means "this much or less". The computer says `True` for yes and `False` for no.

```python
# 1. bread: do the first two sentences fit in 20 words?
print(count_words("Fresh bread goes hard when it dries out. Keep it in a paper bag on day one.") <= 20)

# 2. plants: do the first four sentences fit in 20 words?
print(count_words("Water in the morning. The sun is still low then. Push a finger into the soil. If it feels wet, wait a day.") <= 20)

# 3. bikes: do the first four sentences fit in 20 words?
print(count_words("Squeeze both tyres. They should feel hard. Pull both brakes. The wheels should stop at once.") <= 20)
```

```text
True
False
True
```

Bread has 17 words, so it fits. Plants has 23, so it does not. Bikes has 16, so it fits.

Now here is the tool that packs the bags. Run the cell, and then we will walk through it.

```python
def pack(sentences, limit):
    posts = []
    post = ""
    for sentence in sentences:
        longer = (post + " " + sentence).strip()
        if count_words(longer) <= limit:
            post = longer
        else:
            if post != "":
                posts.append(post)
            post = sentence
    posts.append(post)
    return posts
```

Here is what each line does:

| Line | What it means |
| --- | --- |
| `def pack(sentences, limit):` | Make a tool called `pack`. Give it the sentences, and how many words fit in one bag |
| `posts = []` | This is the shelf for full bags. It is empty now |
| `post = ""` | This is the open bag. It is empty too |
| `for sentence in sentences:` | Pick up one sentence at a time |
| `longer = (post + " " + sentence).strip()` | Try it: what would the bag look like with this sentence in it? `.strip()` tidies away spare spaces at the ends |
| `if count_words(longer) <= limit:` | Is there room? |
| `post = longer` | Yes. Put it in the bag |
| `else:` | No, there is no room |
| `if post != "":` | Is there something in the open bag? `!=` means "is different from" |
| `posts.append(post)` | Then close the bag and put it on the shelf |
| `post = sentence` | Open a new bag, and put this sentence in it |
| `posts.append(post)` | At the very end, put the last bag on the shelf too |
| `return posts` | Hand over the whole shelf |

Now use it. Each post in a thread has room for 12 words, so the limit is 12. The number at the front of each line is the number of words.

```python
# 1. bread
print("Bread")
for post in pack(bread_sentences, 12):
    print(count_words(post), post)

# 2. plants
print("Plants")
for post in pack(plants_sentences, 12):
    print(count_words(post), post)

# 3. bikes
print("Bikes")
for post in pack(bikes_sentences, 12):
    print(count_words(post), post)
```

```text
Bread
8 Fresh bread goes hard when it dries out.
9 Keep it in a paper bag on day one.
8 Move it to a tin on day two.
11 Never put it in the fridge. Old bread makes lovely toast.
Plants
10 Water in the morning. The sun is still low then.
6 Push a finger into the soil.
7 If it feels wet, wait a day.
9 Big pots stay wet for longer than small ones.
Bikes
10 Squeeze both tyres. They should feel hard. Pull both brakes.
6 The wheels should stop at once.
9 Look at the chain and wipe off any mud.
```

Look back at your threads on paper. They have the same posts. Bread has 4, plants has 4 and bikes has 3.

**Now you try.** Pack the reading sentences, with room for 12 words in each post. Call the result `reading_posts`.

```python exercise
reading_posts = ...
```

<!-- check
check("Step 4", lambda: reading_posts == ["Find a chair that fits you. Put a lamp behind your shoulder.", "Leave your phone in another room. Tea helps. So does a cat."], "Write pack(reading_sentences, 12)")
-->

<details>
<summary>See the answer</summary>

```python solution
reading_posts = pack(reading_sentences, 12)
```
</details>

### Step 5: make the three drafts

The hard part is done. Now we add the small things: a link, a number and a title.

```python
# 1. bread: put the link on the next line
print("Old bread makes lovely toast." + "\n" + links["bread"])

# 2. plants: put a number in front
print(f"{1}/{4} Water in the morning.")

# 3. bikes: let the computer count the posts
for number, post in enumerate(["Squeeze both tyres.", "Pull both brakes."], start=1):
    print(number, post)
```

```text
Old bread makes lovely toast.
https://example.com/bread
1/4 Water in the morning.
1 Squeeze both tyres.
2 Pull both brakes.
```

`enumerate` counts the posts for you. `start=1` tells it to begin at 1, as people do.

Here are three tools, one for each draft.

```python
def write_short(sentences, link, limit):
    return pack(sentences, limit)[0] + "\n" + link


def write_thread(sentences, limit):
    posts = pack(sentences, limit)
    thread = []
    for number, post in enumerate(posts, start=1):
        thread.append(f"{number}/{len(posts)} {post}")
    return thread


def write_email(title, sentences, link):
    return f"Subject: {title}\n\n{sentences[0]}\n\nRead the rest: {link}"
```

- `write_short` packs the bags and takes only the first one. That is the `[0]`. Then it adds the link.
- `write_thread` packs the bags and puts a number on every one.
- `write_email` takes the title, the first sentence and the link. `\n\n` leaves an empty line between them.

Try one of each.

```python
# 1. bread: a short post
print(write_short(bread_sentences, links["bread"], 20))
print()

# 2. plants: a thread
for post in write_thread(plants_sentences, 12):
    print(post)
print()

# 3. bikes: an email
print(write_email(bikes_title, bikes_sentences, links["bikes"]))
```

```text
Fresh bread goes hard when it dries out. Keep it in a paper bag on day one.
https://example.com/bread

1/4 Water in the morning. The sun is still low then.
2/4 Push a finger into the soil.
3/4 If it feels wet, wait a day.
4/4 Big pots stay wet for longer than small ones.

Subject: Three checks before you ride

Squeeze both tyres.

Read the rest: https://example.com/bikes
```

`print()` with nothing inside prints an empty line. It makes the drafts easier to read.

**Now you try.** Make the email for reading and call it `first_email`. You need the title, the sentences and the link.

```python exercise
first_email = ...
```

<!-- check
check("Step 5", lambda: first_email == "Subject: A good place to read\n\nFind a chair that fits you.\n\nRead the rest: https://example.com/reading", 'Write write_email(reading_title, reading_sentences, links["reading"])')
-->

<details>
<summary>See the answer</summary>

```python solution
first_email = write_email(reading_title, reading_sentences, links["reading"])
```
</details>

## Run it

*This is putting the steps together and pressing go.*

### The whole helper

Read the post, cut it into sentences, and make the three drafts.

```python
# 1. bread
title, text = read_post("bread.txt")
sentences = split_sentences(text)
print("SHORT POST")
print(write_short(sentences, links["bread"], short_post_words))
print("THREAD")
for post in write_thread(sentences, thread_words):
    print(post)
print("EMAIL")
print(write_email(title, sentences, links["bread"]))
```

```text
SHORT POST
Fresh bread goes hard when it dries out. Keep it in a paper bag on day one.
https://example.com/bread
THREAD
1/4 Fresh bread goes hard when it dries out.
2/4 Keep it in a paper bag on day one.
3/4 Move it to a tin on day two.
4/4 Never put it in the fridge. Old bread makes lovely toast.
EMAIL
Subject: How to keep bread soft

Fresh bread goes hard when it dries out.

Read the rest: https://example.com/bread
```

```python
# 2. plants
title, text = read_post("plants.txt")
sentences = split_sentences(text)
print("SHORT POST")
print(write_short(sentences, links["plants"], short_post_words))
print("THREAD")
for post in write_thread(sentences, thread_words):
    print(post)
print("EMAIL")
print(write_email(title, sentences, links["plants"]))
```

```text
SHORT POST
Water in the morning. The sun is still low then. Push a finger into the soil.
https://example.com/plants
THREAD
1/4 Water in the morning. The sun is still low then.
2/4 Push a finger into the soil.
3/4 If it feels wet, wait a day.
4/4 Big pots stay wet for longer than small ones.
EMAIL
Subject: When to water your plants

Water in the morning.

Read the rest: https://example.com/plants
```

```python
# 3. bikes
title, text = read_post("bikes.txt")
sentences = split_sentences(text)
print("SHORT POST")
print(write_short(sentences, links["bikes"], short_post_words))
print("THREAD")
for post in write_thread(sentences, thread_words):
    print(post)
print("EMAIL")
print(write_email(title, sentences, links["bikes"]))
```

```text
SHORT POST
Squeeze both tyres. They should feel hard. Pull both brakes. The wheels should stop at once.
https://example.com/bikes
THREAD
1/3 Squeeze both tyres. They should feel hard. Pull both brakes.
2/3 The wheels should stop at once.
3/3 Look at the chain and wipe off any mud.
EMAIL
Subject: Three checks before you ride

Squeeze both tyres.

Read the rest: https://example.com/bikes
```

Put these next to the drafts you made by hand. They should be the same.

**Now you try.** Make all three drafts for `reading.txt`. Call them `reading_short`, `reading_thread` and `reading_email`.

```python exercise
# read the post and cut it into sentences first
reading_short = ...
reading_thread = ...
reading_email = ...
```

<!-- check
check("The whole helper", lambda: reading_short.startswith("Find a chair") and reading_short.endswith("Tea helps.\nhttps://example.com/reading") and len(reading_thread) == 2 and reading_thread[1] == "2/2 Leave your phone in another room. Tea helps. So does a cat." and reading_email.startswith("Subject: A good place to read") and reading_email.endswith("https://example.com/reading"), 'Read "reading.txt", cut it into sentences, then use write_short with 20, write_thread with 12, and write_email')
-->

<details>
<summary>See the answer</summary>

```python solution
title, text = read_post("reading.txt")
sentences = split_sentences(text)
reading_short = write_short(sentences, links["reading"], short_post_words)
reading_thread = write_thread(sentences, thread_words)
reading_email = write_email(title, sentences, links["reading"])
```
</details>

### Now with your own writing

So far you used our words. Now use yours.

There is an example in the cell already, so you can run it first. Then change the title, the text and the link, and run it again. Keep the quote marks at both ends. Keep your text on one line.

```python
my_title = "How to make a good cup of tea"
my_text = "Use fresh water. Warm the pot first. Let the tea sit for four minutes. Add the milk last. Then sit down and enjoy it."
my_link = "https://example.com/tea"

my_sentences = split_sentences(my_text)
print("SHORT POST")
print(write_short(my_sentences, my_link, short_post_words))
print("THREAD")
for post in write_thread(my_sentences, thread_words):
    print(post)
print("EMAIL")
print(write_email(my_title, my_sentences, my_link))
```

```text
SHORT POST
Use fresh water. Warm the pot first. Let the tea sit for four minutes. Add the milk last.
https://example.com/tea
THREAD
1/3 Use fresh water. Warm the pot first.
2/3 Let the tea sit for four minutes. Add the milk last.
3/3 Then sit down and enjoy it.
EMAIL
Subject: How to make a good cup of tea

Use fresh water.

Read the rest: https://example.com/tea
```

Read the drafts out loud. Do they still sound like you?

### Is that enough to trust?

Our helper counts words. Some places count letters. X, for example, lets you use 280 letters and spaces in one post.

`len` can count those too. When you give it some text, it counts every letter, every space and every dot. It counts the new line as one as well.

```python
# 1. bread
bread_short = write_short(bread_sentences, links["bread"], 20)
print("Bread:", len(bread_short), "Fits in 280?", len(bread_short) <= 280)

# 2. plants
plants_short = write_short(plants_sentences, links["plants"], 20)
print("Plants:", len(plants_short), "Fits in 280?", len(plants_short) <= 280)

# 3. bikes
bikes_short = write_short(bikes_sentences, links["bikes"], 20)
print("Bikes:", len(bikes_short), "Fits in 280?", len(bikes_short) <= 280)
```

```text
Bread: 101 Fits in 280? True
Plants: 104 Fits in 280? True
Bikes: 118 Fits in 280? True
```

All three fit. Long words or a long link would use up more room, so count again when you use your own writing.

**Check the rule of the place you post to.** Each place has its own rule, and rules change.

### When the helper gets it wrong

The helper looks for full stops and counts words. It doesn't understand what you wrote. Here are three times it goes wrong:

```python
# 1. a full stop in the middle of a sentence
print(split_sentences("Buy flour, eggs, etc. from the shop. Mix them well."))

# 2. a sentence that is longer than the limit
long_posts = pack(["Walk past the red door and the blue bench and the big old tree by the river."], 12)
print(count_words(long_posts[0]), "words:", long_posts[0])

# 3. the best part is at the end
rain_text = "It rained on Tuesday. I was late for work. Then I found a way to keep bread soft for a week."
print(pack(split_sentences(rain_text), 10)[0])
```

```text
['Buy flour, eggs, etc.', 'from the shop.', 'Mix them well.']
17 words: Walk past the red door and the blue bench and the big old tree by the river.
It rained on Tuesday. I was late for work.
```

Here is what happened, and what you can do about each one:

1. **It cut after `etc.`** It gave three pieces, and a person sees two sentences. Write it another way, such as "Buy flour, eggs and milk from the shop."
2. **The post is too long.** The limit was 12, and this post has 17 words. The helper never cuts a sentence in half, so it kept the whole thing. Turn the long sentence into two short ones yourself.
3. **It left out the good part.** The short post talks about rain and being late. The part about soft bread is missing. The helper always starts at the beginning, so put your best sentence first.

This is why the helper only makes drafts. Read every one before you post it.

## Wire up the boxes

*This is the same helper in n8n, so that you can use it without any code.*

You have done the hard part. In n8n somebody has already joined the boxes, and you only paste them.

1. Open the JSON below and press the copy button in its corner. In Colab, open [the file on GitHub](free-workflow.json) and use the copy button there.
2. In n8n, make a new workflow. Click the empty space and paste with **Ctrl and V**, or **Cmd and V** on a Mac.
3. Press run. There is only one start, so there is nothing to choose.

<details>
<summary><b>Show the n8n file to copy</b></summary>

<!-- insert file: free-workflow.json -->
```json
{
  "name": "Turn one piece of writing into three drafts for free, with no accounts",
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
      "name": "Write your post here",
      "type": "n8n-nodes-base.set",
      "typeVersion": 3.4,
      "position": [
        220,
        0
      ],
      "parameters": {
        "mode": "manual",
        "includeOtherFields": false,
        "assignments": {
          "assignments": [
            {
              "id": "title",
              "name": "title",
              "value": "How to keep bread soft",
              "type": "string"
            },
            {
              "id": "text",
              "name": "text",
              "value": "Fresh bread goes hard when it dries out. Keep it in a paper bag on day one. Move it to a tin on day two. Never put it in the fridge. Old bread makes lovely toast.",
              "type": "string"
            },
            {
              "id": "link",
              "name": "link",
              "value": "https://example.com/bread",
              "type": "string"
            },
            {
              "id": "short",
              "name": "short_post_words",
              "value": 20,
              "type": "number"
            },
            {
              "id": "thread",
              "name": "thread_words",
              "value": 12,
              "type": "number"
            }
          ]
        },
        "options": {}
      }
    },
    {
      "name": "One item for each sentence",
      "position": [
        440,
        0
      ],
      "type": "n8n-nodes-base.code",
      "typeVersion": 2,
      "parameters": {
        "jsCode": "// A full stop, ! or ? with a space after it ends a sentence\nconst text = $input.first().json.text.replace(/\\s+/g, ' ').trim();\nreturn text.replace(/([.!?]) /g, '$1|').split('|').map(sentence => ({ json: { sentence } }));"
      }
    },
    {
      "name": "Make the short post",
      "position": [
        680,
        -180
      ],
      "type": "n8n-nodes-base.code",
      "typeVersion": 2,
      "parameters": {
        "jsCode": "// Keep whole sentences until the next one does not fit\nconst settings = $('Write your post here').first().json;\nconst sentences = $input.all().map(item => item.json.sentence);\nconst words = text => text.split(/\\s+/).filter(Boolean).length;\nconst pack = limit => {\n  const posts = [];\n  let post = '';\n  for (const sentence of sentences) {\n    const longer = (post + ' ' + sentence).trim();\n    if (words(longer) <= limit) { post = longer; }\n    else { if (post) posts.push(post); post = sentence; }\n  }\n  posts.push(post);\n  return posts;\n};\nreturn [{ json: { short_post: pack(settings.short_post_words)[0] + '\\n' + settings.link } }];"
      }
    },
    {
      "name": "Make the thread",
      "position": [
        680,
        0
      ],
      "type": "n8n-nodes-base.code",
      "typeVersion": 2,
      "parameters": {
        "jsCode": "// Share all the sentences out over as many posts as they need\nconst settings = $('Write your post here').first().json;\nconst sentences = $input.all().map(item => item.json.sentence);\nconst words = text => text.split(/\\s+/).filter(Boolean).length;\nconst pack = limit => {\n  const posts = [];\n  let post = '';\n  for (const sentence of sentences) {\n    const longer = (post + ' ' + sentence).trim();\n    if (words(longer) <= limit) { post = longer; }\n    else { if (post) posts.push(post); post = sentence; }\n  }\n  posts.push(post);\n  return posts;\n};\nconst posts = pack(settings.thread_words);\nreturn posts.map((post, i) => ({ json: { post: (i + 1) + '/' + posts.length + ' ' + post } }));"
      }
    },
    {
      "name": "Make the email",
      "position": [
        680,
        180
      ],
      "type": "n8n-nodes-base.code",
      "typeVersion": 2,
      "parameters": {
        "jsCode": "// The title, the first sentence and the link\nconst settings = $('Write your post here').first().json;\nconst first = $input.first().json.sentence;\nreturn [{ json: { email: 'Subject: ' + settings.title + '\\n\\n' + first + '\\n\\nRead the rest: ' + settings.link } }];"
      }
    },
    {
      "name": "Read me",
      "type": "n8n-nodes-base.stickyNote",
      "typeVersion": 1,
      "position": [
        -20,
        -300
      ],
      "parameters": {
        "width": 520,
        "height": 200,
        "content": "## Free to run\nNo accounts, no keys, no AI. Press run, then open the three boxes on the right to read your drafts.\n\nTo use your own writing, open **Write your post here** and change the title, the text and the link. Nothing is posted for you."
      }
    }
  ],
  "connections": {
    "Click to run": {
      "main": [
        [
          {
            "node": "Write your post here",
            "type": "main",
            "index": 0
          }
        ]
      ]
    },
    "Write your post here": {
      "main": [
        [
          {
            "node": "One item for each sentence",
            "type": "main",
            "index": 0
          }
        ]
      ]
    },
    "One item for each sentence": {
      "main": [
        [
          {
            "node": "Make the short post",
            "type": "main",
            "index": 0
          },
          {
            "node": "Make the thread",
            "type": "main",
            "index": 0
          },
          {
            "node": "Make the email",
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

There are 6 boxes. Every box is something you already know:

| Box in n8n | What it does | Your step |
| --- | --- | --- |
| Click to run | Starts the helper | You, pressing play |
| Write your post here | Holds the title, the text, the link and the two limits | Set it up, and step 1, read the post |
| One item for each sentence | Cuts the text into sentences | Step 2, `split_sentences` |
| Make the short post | Fills one post and adds the link | Steps 3 to 5, `write_short` |
| Make the thread | Fills as many posts as it needs and numbers them | Steps 3 to 5, `write_thread` |
| Make the email | Joins the title, the first sentence and the link | Step 5, `write_email` |

After **One item for each sentence**, the line splits in three. The same sentences go down each line, and each line makes one draft.

**Check the numbers.** n8n shows how many items came out of each box. On your first run you should see:

| Box in n8n | Items |
| --- | --- |
| Write your post here | 1 |
| One item for each sentence | 5 |
| Make the short post | 1 |
| Make the thread | 4 |
| Make the email | 1 |

Open the last three boxes to read your drafts. Nothing is posted. You copy the drafts you like and post them yourself.

There is no timer here. You press run when you have written something new.

**Try another post.** Open **Write your post here** and change these three settings:

| Setting | Plants | Bikes |
| --- | --- | --- |
| title | When to water your plants | Three checks before you ride |
| text | Water in the morning. The sun is still low then. Push a finger into the soil. If it feels wet, wait a day. Big pots stay wet for longer than small ones. | Squeeze both tyres. They should feel hard. Pull both brakes. The wheels should stop at once. Look at the chain and wipe off any mud. |
| link | `https://example.com/plants` | `https://example.com/bikes` |

Leave `short_post_words` at 20 and `thread_words` at 12. Press run again. **Make the thread** should give 4 items for plants and 3 for bikes, the same as your notebook.

**The full version.** The [full version](workflow.json) shows you a small web form. You give it the link to your post, or you paste the text. Then Google Gemini, an AI model, writes new words for each place:

- a LinkedIn post
- an X post
- an X thread
- a few lines for a newsletter

The workflow checks that the X posts are not longer than 280 letters and spaces. It saves the drafts in a table in n8n and shows them on the screen. It needs a Gemini login. The [full tutorial](https://www.hackrlife.com/p/blog-post-to-social-drafts-n8n) shows you how to set it up.

AI can pick the best idea, even when it is not at the start. It can also write something that you never said. So read every draft next to your own post.

Start with the free one. It uses only your own sentences.

## Practice

**1. Bread.** How many words are in the whole bread text? Let the computer count them. Store the number in `all_words`.

```python exercise
all_words = ...
```

<!-- check
check("Question 1", lambda: all_words == 36, "Write count_words(bread_text)")
-->

<details>
<summary>See the answer</summary>

```python solution
all_words = count_words(bread_text)
```
</details>

**2. Bikes.** Make a list called `small` with every bikes sentence that has 4 words or fewer.

```python exercise
small = []
# go through bikes_sentences. count_words(sentence) gives you the number of words
```

<!-- check
check("Question 2", lambda: small == ["Squeeze both tyres.", "They should feel hard.", "Pull both brakes."], "for sentence in bikes_sentences: then if count_words(sentence) <= 4: then small.append(sentence)")
-->

<details>
<summary>See the answer</summary>

```python solution
small = []
for sentence in bikes_sentences:
    if count_words(sentence) <= 4:
        small.append(sentence)
```
</details>

**3. Plants.** Make the thread for plants again, with room for 15 words in each post. Store it in `wide_thread`. Before you run it, guess: will there be more posts or fewer?

```python exercise
wide_thread = ...
```

<!-- check
check("Question 3", lambda: wide_thread == ["1/3 Water in the morning. The sun is still low then.", "2/3 Push a finger into the soil. If it feels wet, wait a day.", "3/3 Big pots stay wet for longer than small ones."], "Write write_thread(plants_sentences, 15)")
-->

<details>
<summary>See the answer</summary>

```python solution
wide_thread = write_thread(plants_sentences, 15)
```

There are fewer posts: 3 in place of 4. Bigger bags hold more.
</details>

## Test yourself

<details>
<summary>1. What does the helper do, in one sentence?</summary>

It takes one piece of writing and makes three drafts from it: a short post, a thread and an email.
</details>

<details>
<summary>2. A post has room for 20 words. Your sentences make exactly 20. Do they fit?</summary>

Yes. `<=` means "this much or less", so exactly 20 is allowed.
</details>

<details>
<summary>3. What does the helper do when the next sentence does not fit?</summary>

For the short post, it stops there. For the thread, it closes that post and starts a new one. It never cuts a sentence in half.
</details>

<details>
<summary>4. What does <code>count_words("Tea helps.")</code> give you?</summary>

2.
</details>

<details>
<summary>5. Why do we write two names in front of <code>read_post("bread.txt")</code>?</summary>

The tool gives back two things, the title and the text. Each one needs its own name.
</details>

<details>
<summary>6. Near the end of <code>pack</code> there is one more <code>posts.append(post)</code>. What is it for?</summary>

It puts the last bag on the shelf. Without it, the last post would be lost.
</details>

<details>
<summary>7. You change the bread short post to 10 words at most. Which sentences are in it?</summary>

Only the first one. It has 8 words. The second would make 17, and that is too many.
</details>

<details>
<summary>8. Your best idea is in your last sentence. What could go wrong, and what can you do?</summary>

The short post and the email start at the beginning, so they may leave your best idea out. Move that sentence to the front.
</details>

<details>
<summary>9. The helper has made three drafts. Can Hana post them straight away?</summary>

She should read them first. The helper counts words, and it doesn't know if a draft makes sense. She should also check the rule of the place she posts to.
</details>

## Practice work

**Make three drafts from your own writing.**

1. Pick something you know well. It could be a game, a meal or a pet.
2. Write five short sentences about it. Put the best one first.
3. Give it a title.
4. Count the words in each sentence. Write down which ones you think will go in the short post.
5. Now open the [fill-in-the-boxes notebook](https://colab.research.google.com/github/HackrLife/Automations/blob/main/blog-drafts/run.ipynb). Type in your title, your text and your link, and run it.
6. Read all three drafts out loud.
7. Change one thing that sounds wrong, and run it again.

**You have done it well if** the short post has the sentences you expected, and each draft makes sense to somebody who has not read the whole thing.

## You built this

You can now make a helper that turns one piece of writing into three drafts. Here is where to go next:

- **Use it:** [the notebook with boxes](https://colab.research.google.com/github/HackrLife/Automations/blob/main/blog-drafts/run.ipynb), or [the free n8n file](free-workflow.json)
- **Go deeper:** [the full tutorial](https://www.hackrlife.com/p/blog-post-to-social-drafts-n8n) adds a web form and Google Gemini, which writes new words for each place
- **Next use case:** [know when a web page changes](../page-watch/learn.md), what is new, what is gone, and a memory for next time
