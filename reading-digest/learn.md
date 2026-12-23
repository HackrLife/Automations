# Use case 4: read only what is new

[Course home](../COURSE.md) · Back: [Use case 3](../calendar-day-plan/learn.md)

**[Open this lesson in Colab](https://colab.research.google.com/github/HackrLife/Automations/blob/main/reading-digest/learn.ipynb)** and do it there. You press play, and it marks your answers.

**Time:** about an hour · **Cost:** nothing · **Best after:** chapters 5 to 9

| Just want to use it? | |
| --- | --- |
| [Fill-in-the-boxes notebook](https://colab.research.google.com/github/HackrLife/Automations/blob/main/reading-digest/run.ipynb) | Type in a website and press run. No code |
| [Free n8n file](free-workflow.json) | Paste it into n8n and press run. No logins |

## The story

*This is the business need: who has a problem, and what it costs them.*

Ada loves space. She opens the same space website many times a day.

Most of the time, nothing is new. When something **is** new, she misses it, because she is busy scrolling.

One evening, everybody could watch a comet in the sky. Ada found out the day after.

Let's build her a helper. It will look at the website once each morning, and write her one short note. The note will have only new posts, with the newest first. Each post gets one sentence and a link. 📰

Ada is made up. Lots of people have her problem: a cook who follows a food website, a cyclist who reads about bikes, a book club looking for its next book.

## Copy these three first

Before we ask a computer to do it, you do it. You only need your finger to point with.

A website is made of **posts**. A post is one piece of writing, with a title and a date.

The dates here are written with the year first, then the month, then the day. So 6 November 2026 is written `2026-11-06`.

Ada last read the website on Friday 6 November 2026. Here is her rule:

- ✅ The date is **after** 2026-11-06. The post is **new**
- ❌ The date is 2026-11-06 or before. The post is **old**

Her note holds **2 posts at most**. A short note is one she will really read.

Each post has a link too. We leave the links out of these tables and paper notes, so they are easy to read. The computer will put them back.

### Example 1: space

| Date | Title | Text | New? |
| --- | --- | --- | --- |
| 2026-11-04 | Why the Moon looks bigger some nights | Your eyes are playing a trick. Hold up a coin and check. | ❌ old |
| 2026-11-09 | A new photo of Saturn | The rings are easy to see. The photo took six hours to make. | ✅ new |
| 2026-11-07 | How astronauts sleep | They tie their sleeping bags to a wall. That stops them floating away. | ✅ new |
| 2026-11-02 | Ten easy stars to find | Start with the brightest one. | ❌ old |
| 2026-11-08 | What is a comet? | A comet is a ball of ice and dust. It grows a tail when it gets close to the Sun. | ✅ new |

Three posts are new. Put the newest first. Keep two. Copy the first sentence of each.

**The note:**

> New posts for you: 2
>
> **A new photo of Saturn**
>
> The rings are easy to see.
>
> **What is a comet?**
>
> A comet is a ball of ice and dust.

**Left out:** How astronauts sleep. It is new, but the note is full.

### Example 2: food

| Date | Title | Text | New? |
| --- | --- | --- | --- |
| 2026-11-09 | Soup in twenty minutes | You need one pot and five vegetables. Carrots make it sweet. | ✅ new |
| 2026-11-05 | How to cut an onion | Keep the root on. It holds the onion together. | ❌ old |
| 2026-11-08 | Bread with no kneading | Time does the work for you. Leave the dough to rest overnight. | ✅ new |
| 2026-11-01 | My favourite spoon | It is made of wood. | ❌ old |
| 2026-11-07 | Three ways with eggs | Boil them or scramble them or bake them. All three are quick. | ✅ new |

**The note:**

> New posts for you: 2
>
> **Soup in twenty minutes**
>
> You need one pot and five vegetables.
>
> **Bread with no kneading**
>
> Time does the work for you.

**Left out:** Three ways with eggs. The note is full.

### Example 3: bikes

| Date | Title | Text | New? |
| --- | --- | --- | --- |
| 2026-11-03 | Best winter gloves | Warm hands brake better. | ❌ old |
| 2026-11-08 | How to fix a flat tyre | Take the wheel off first. Then look for the hole. | ✅ new |
| 2026-11-07 | A quiet ride by the river | The path is flat all the way. It is good for children. | ✅ new |
| 2026-11-09 | Bike lights that last | Charge them every Sunday. A full charge lasts one week. | ✅ new |
| 2026-11-06 | Shops that rent bikes | Some are open at weekends. | ❌ old |

Look at **Shops that rent bikes**. Its date is 2026-11-06. That is the very day of the last read. Our rule says **after** that day, so this post is not new.

**The note:**

> New posts for you: 2
>
> **Bike lights that last**
>
> Charge them every Sunday.
>
> **How to fix a flat tyre**
>
> Take the wheel off first.

**Left out:** A quiet ride by the river. The note is full.

### What was the same each time?

1. Look at the date.
2. Keep the posts that came after the last day you read.
3. Put the newest first.
4. Keep the first two.
5. Copy the first sentence of each one.

That is all the helper will do. If you can do it with your finger, you can teach a computer to do it.

### Example 4: books, and it's your turn

The last read was on 2026-11-06 again.

| Date | Title | Text | New? |
| --- | --- | --- | --- |
| 2026-11-08 | A story about a lost dog | The dog walks home across a whole country. Bring a tissue. | ______ |
| 2026-11-04 | Books for rainy days | Pick a long one. | ______ |
| 2026-11-09 | The best new mystery | A cake goes missing at a party. Everybody is hungry. | ______ |
| 2026-11-07 | Poems to read aloud | Short ones work best. Read them slowly. | ______ |
| 2026-11-02 | How to start a book club | Ask three friends. | ______ |

Which posts are new? Which two go in the note? Which one is left out?

<details>
<summary>See the answer</summary>

| Date | Title | Text | New? |
| --- | --- | --- | --- |
| 2026-11-08 | A story about a lost dog | The dog walks home across a whole country. Bring a tissue. | ✅ new |
| 2026-11-04 | Books for rainy days | Pick a long one. | ❌ old |
| 2026-11-09 | The best new mystery | A cake goes missing at a party. Everybody is hungry. | ✅ new |
| 2026-11-07 | Poems to read aloud | Short ones work best. Read them slowly. | ✅ new |
| 2026-11-02 | How to start a book club | Ask three friends. | ❌ old |

**The note:**

> New posts for you: 2
>
> **The best new mystery**
>
> A cake goes missing at a party.
>
> **A story about a lost dog**
>
> The dog walks home across a whole country.

**Left out:** Poems to read aloud. The note is full.
</details>

## What do we want to know?

*This is the problem, made small enough to solve.*

Use the five questions from [chapter 4](../foundations/04-plan-a-pipeline.md).

| Question | Ada's answer |
| --- | --- |
| 1. What goes in? | Posts from a website. One row is one post |
| 2. What do we look for? | Dates after the last day she read |
| 3. What do we add? | The first sentence of each post |
| 4. What comes out? | One short note, with 2 posts at most |
| 5. When does it run? | Every morning at 7 |

Say it in one breath: **"Every morning, look at the space website and write Ada a short note about the newest posts she has not read."**

## Build the data

*This is what the helper will read.*

We need posts. We start with made-up ones, because then we already know the right answer. You worked it out with your finger.

**Run the first cell.** It makes four small files: space, food, bikes and books. The links in them are pretend, so there is nothing to read behind them.

The first cell also gets some tools ready for later.

<!-- setup
import csv
import html
import re
import urllib.request
import xml.etree.ElementTree as ET
from datetime import date, timedelta, timezone
from email.utils import parsedate_to_datetime

FILES = {
    "space.csv": """date,title,link,text
2026-11-04,Why the Moon looks bigger some nights,https://example.com/space/moon,Your eyes are playing a trick. Hold up a coin and check.
2026-11-09,A new photo of Saturn,https://example.com/space/saturn,The rings are easy to see. The photo took six hours to make.
2026-11-07,How astronauts sleep,https://example.com/space/sleep,They tie their sleeping bags to a wall. That stops them floating away.
2026-11-02,Ten easy stars to find,https://example.com/space/stars,Start with the brightest one.
2026-11-08,What is a comet?,https://example.com/space/comet,A comet is a ball of ice and dust. It grows a tail when it gets close to the Sun.
""",
    "food.csv": """date,title,link,text
2026-11-09,Soup in twenty minutes,https://example.com/food/soup,You need one pot and five vegetables. Carrots make it sweet.
2026-11-05,How to cut an onion,https://example.com/food/onion,Keep the root on. It holds the onion together.
2026-11-08,Bread with no kneading,https://example.com/food/bread,Time does the work for you. Leave the dough to rest overnight.
2026-11-01,My favourite spoon,https://example.com/food/spoon,It is made of wood.
2026-11-07,Three ways with eggs,https://example.com/food/eggs,Boil them or scramble them or bake them. All three are quick.
""",
    "bikes.csv": """date,title,link,text
2026-11-03,Best winter gloves,https://example.com/bikes/gloves,Warm hands brake better.
2026-11-08,How to fix a flat tyre,https://example.com/bikes/tyre,Take the wheel off first. Then look for the hole.
2026-11-07,A quiet ride by the river,https://example.com/bikes/river,The path is flat all the way. It is good for children.
2026-11-09,Bike lights that last,https://example.com/bikes/lights,Charge them every Sunday. A full charge lasts one week.
2026-11-06,Shops that rent bikes,https://example.com/bikes/rent,Some are open at weekends.
""",
    "books.csv": """date,title,link,text
2026-11-08,A story about a lost dog,https://example.com/books/dog,The dog walks home across a whole country. Bring a tissue.
2026-11-04,Books for rainy days,https://example.com/books/rain,Pick a long one.
2026-11-09,The best new mystery,https://example.com/books/mystery,A cake goes missing at a party. Everybody is hungry.
2026-11-07,Poems to read aloud,https://example.com/books/poems,Short ones work best. Read them slowly.
2026-11-02,How to start a book club,https://example.com/books/club,Ask three friends.
""",
}
for name, text in FILES.items():
    with open(name, "w", encoding="utf-8") as file:
        file.write(text)


def check(name, test, hint):
    try:
        right = bool(test())
    except Exception:
        right = False
    print(f"{name}: correct" if right else f"{name}: not yet. {hint}")


def read_feed(address):
    request = urllib.request.Request(address, headers={"User-Agent": "reading-digest/1.0"})
    with urllib.request.urlopen(request, timeout=20) as page:
        feed = ET.fromstring(page.read())
    posts = []
    for item in feed.iter("item"):
        when = parsedate_to_datetime(item.findtext("pubDate")).astimezone(timezone.utc)
        text = html.unescape(re.sub("<[^>]+>", " ", item.findtext("description") or ""))
        posts.append({
            "date": str(when.date()),
            "title": (item.findtext("title") or "").strip(),
            "link": (item.findtext("link") or "").strip(),
            "text": " ".join(text.split()),
        })
    return posts


print("Ready:", ", ".join(FILES))
-->

If Colab says it wasn't written by Google, click **Run anyway**. If it says **Too many sessions**, click **Manage sessions** and use the bin beside the old one.

## Set it up

*This is getting your tools out of the drawer.*

You know this tool from chapter 7. It reads a file. Run the cell.

```python
def read_file(name):
    with open(name, encoding="utf-8-sig") as file:
        return list(csv.DictReader(file))
```

Now tell the computer Ada's two rules. One is the last day she read. The other is how many posts fit in her note.

```python
last_read = "2026-11-06"
how_many = 2
print("Find posts after", last_read)
print("Keep", how_many, "at most")
```

```text
Find posts after 2026-11-06
Keep 2 at most
```

## Write the commands

*This is telling the computer what to do, one small step at a time.*

### Step 1: read the posts

`len` counts things. Here it counts the posts.

```python
# 1. space
space = read_file("space.csv")
print("Space:", len(space), "posts")

# 2. food
food = read_file("food.csv")
print("Food:", len(food), "posts")

# 3. bikes
bikes = read_file("bikes.csv")
print("Bikes:", len(bikes), "posts")
```

```text
Space: 5 posts
Food: 5 posts
Bikes: 5 posts
```

Each post has four parts: `date`, `title`, `link` and `text`. You ask for a part by its name. Here is the first post from each website. The computer starts counting at 0, so the first one is `[0]`.

```python
# 1. space
print(space[0]["date"], space[0]["title"])

# 2. food
print(food[0]["date"], food[0]["title"])

# 3. bikes
print(bikes[0]["date"], bikes[0]["title"])
```

```text
2026-11-04 Why the Moon looks bigger some nights
2026-11-09 Soup in twenty minutes
2026-11-03 Best winter gloves
```

**Now you try.** Read `books.csv` and call it `books`.

```python exercise
books = ...
```

<!-- check
check("Step 1", lambda: len(books) == 5 and books[0]["title"] == "A story about a lost dog", 'Write read_file("books.csv")')
-->

<details>
<summary>See the answer</summary>

```python solution
books = read_file("books.csv")
```
</details>

### Step 2: is it new?

You looked at each date and asked, "Is this after the last read?" The computer can ask that too. The sign `>` asks if the first date is later than the second.

```python
# 1. space: A new photo of Saturn
print("2026-11-09" > "2026-11-06")

# 2. food: How to cut an onion
print("2026-11-05" > "2026-11-06")

# 3. bikes: Shops that rent bikes
print("2026-11-06" > "2026-11-06")
```

```text
True
False
False
```

`True` means yes, it is new. `False` means no, it is old. The last one is `False` because the two days are the same.

This works because the biggest part of the date comes first. The computer looks at the year, then the month, then the day. So always write the date in this way, with two numbers for the month and two for the day.

Now do it for every post. This tool starts with an empty list. It looks at one post at a time, and puts the new ones in the list.

```python
def only_new(posts, last_read):
    new = []
    for post in posts:
        if post["date"] > last_read:
            new.append(post)
    return new
```

Use it on all three. Do the numbers match your ticks?

```python
# 1. space
print("Space:", len(only_new(space, last_read)), "new")

# 2. food
print("Food:", len(only_new(food, last_read)), "new")

# 3. bikes
print("Bikes:", len(only_new(bikes, last_read)), "new")
```

```text
Space: 3 new
Food: 3 new
Bikes: 3 new
```

**Now you try.** Find the new book posts and call them `new_books`.

```python exercise
new_books = ...
```

<!-- check
check("Step 2", lambda: [post["title"] for post in new_books] == ["A story about a lost dog", "The best new mystery", "Poems to read aloud"], "Write only_new(books, last_read)")
-->

<details>
<summary>See the answer</summary>

```python solution
new_books = only_new(books, last_read)
```
</details>

### Step 3: put the newest first

`sorted` puts things in order. It starts with the smallest. When you add `reverse=True`, it starts with the biggest. The biggest date is the newest one.

Here are the dates of the new posts from each website.

```python
# 1. space
print(sorted(["2026-11-09", "2026-11-07", "2026-11-08"], reverse=True))

# 2. food
print(sorted(["2026-11-09", "2026-11-08", "2026-11-07"], reverse=True))

# 3. bikes
print(sorted(["2026-11-08", "2026-11-07", "2026-11-09"], reverse=True))
```

```text
['2026-11-09', '2026-11-08', '2026-11-07']
['2026-11-09', '2026-11-08', '2026-11-07']
['2026-11-09', '2026-11-08', '2026-11-07']
```

All three come out the same, because the new posts were written on the same three days.

A post has more in it than a date. So we need to tell `sorted` which part to look at. The small tool `post_date` picks out the date. Then `key=post_date` says "use this part to put them in order".

```python
def post_date(post):
    return post["date"]


def newest_first(posts):
    return sorted(posts, key=post_date, reverse=True)
```

Now ask for the newest post from each website.

```python
# 1. space
print(newest_first(space)[0]["title"])

# 2. food
print(newest_first(food)[0]["title"])

# 3. bikes
print(newest_first(bikes)[0]["title"])
```

```text
A new photo of Saturn
Soup in twenty minutes
Bike lights that last
```

Ada wants two posts. `[:2]` means "keep the first two". Here we find the new posts, put the newest first, and keep two.

```python
# 1. space
for post in newest_first(only_new(space, last_read))[:2]:
    print("Space:", post["title"])

# 2. food
for post in newest_first(only_new(food, last_read))[:2]:
    print("Food:", post["title"])

# 3. bikes
for post in newest_first(only_new(bikes, last_read))[:2]:
    print("Bikes:", post["title"])
```

```text
Space: A new photo of Saturn
Space: What is a comet?
Food: Soup in twenty minutes
Food: Bread with no kneading
Bikes: Bike lights that last
Bikes: How to fix a flat tyre
```

**Now you try.** You already have `new_books`. Put the newest first, keep two, and call them `best_books`.

```python exercise
best_books = ...
```

<!-- check
check("Step 3", lambda: [post["title"] for post in best_books] == ["The best new mystery", "A story about a lost dog"], "Write newest_first(new_books)[:2]")
-->

<details>
<summary>See the answer</summary>

```python solution
best_books = newest_first(new_books)[:2]
```
</details>

### Step 4: copy the first sentence

How do you know where a sentence ends? You look for a full stop with a space after it. The computer can look for that too, with `.find(". ")`.

```python
# 1. space
print("The rings are easy to see. The photo took six hours to make.".find(". "))

# 2. food
print("It is made of wood.".find(". "))

# 3. bikes
print("Charge them every Sunday. A full charge lasts one week.".find(". "))
```

```text
25
-1
24
```

The number is the place where the full stop sits. The computer counts every letter and every space, and it starts at 0.

The food one says `-1`. That means "I didn't find one". There is only one sentence, so there is no space after the full stop.

Now we can cut the text. Think of the tiny text `Hi. Bye.` The `H` is at 0, the `i` is at 1, and the full stop is at 2. We want to keep three things, so we add one: `[:2 + 1]`. That leaves us with `Hi.`

This tool does the same with any text. If there is only one sentence, it gives you all of it.

```python
def first_sentence(text):
    end = text.find(". ")
    if end == -1:
        return text
    return text[:end + 1]
```

Try it on the same three texts.

```python
# 1. space
print(first_sentence("The rings are easy to see. The photo took six hours to make."))

# 2. food
print(first_sentence("It is made of wood."))

# 3. bikes
print(first_sentence("Charge them every Sunday. A full charge lasts one week."))
```

```text
The rings are easy to see.
It is made of wood.
Charge them every Sunday.
```

**Now you try.** Get the first sentence of `A cake goes missing at a party. Everybody is hungry.` Call it `mystery_line`.

```python exercise
mystery_line = ...
```

<!-- check
check("Step 4", lambda: mystery_line == "A cake goes missing at a party.", 'Write first_sentence("A cake goes missing at a party. Everybody is hungry.")')
-->

<details>
<summary>See the answer</summary>

```python solution
mystery_line = first_sentence("A cake goes missing at a party. Everybody is hungry.")
```
</details>

### Step 5: write the note

A note is a few lines, one under the other. `"\n"` means "start a new line". `"\n".join` takes a list and puts each thing on its own line.

```python
# 1. space
print("\n".join(["A new photo of Saturn", "The rings are easy to see."]))

# 2. food
print("\n".join(["Soup in twenty minutes", "You need one pot and five vegetables."]))

# 3. bikes
print("\n".join(["Bike lights that last", "Charge them every Sunday."]))
```

```text
A new photo of Saturn
The rings are easy to see.
Soup in twenty minutes
You need one pot and five vegetables.
Bike lights that last
Charge them every Sunday.
```

Now put all your steps together in one tool.

```python
def write_digest(posts, last_read, how_many):
    best = newest_first(only_new(posts, last_read))[:how_many]
    if len(best) == 0:
        return "Nothing new to read today."
    lines = [f"New posts for you: {len(best)}"]
    for post in best:
        lines.append("")
        lines.append(post["title"])
        lines.append(first_sentence(post["text"]))
        lines.append(post["link"])
    return "\n".join(lines)
```

Read it slowly, from the top:

- `best` holds the new posts, newest first, and only as many as you asked for.
- If `best` is empty, the note says there is nothing new.
- The first line of the note says how many posts are in it.
- Each post then gets an empty line, a title, a sentence and a link.

Try a tiny note first, with one post in it. The `1` at the end asks for one post.

```python
# 1. space
print(write_digest(space, last_read, 1))
print("-----")

# 2. food
print(write_digest(food, last_read, 1))
print("-----")

# 3. bikes
print(write_digest(bikes, last_read, 1))
```

```text
New posts for you: 1

A new photo of Saturn
The rings are easy to see.
https://example.com/space/saturn
-----
New posts for you: 1

Soup in twenty minutes
You need one pot and five vegetables.
https://example.com/food/soup
-----
New posts for you: 1

Bike lights that last
Charge them every Sunday.
https://example.com/bikes/lights
```

**Now you try.** Make a note for `books` with one post in it. Call it `book_note`.

```python exercise
book_note = ...
```

<!-- check
check("Step 5", lambda: book_note == "New posts for you: 1\n\nThe best new mystery\nA cake goes missing at a party.\nhttps://example.com/books/mystery", "Write write_digest(books, last_read, 1)")
-->

<details>
<summary>See the answer</summary>

```python solution
book_note = write_digest(books, last_read, 1)
```
</details>

## Run it

*This is putting the steps together and pressing go.*

### The whole helper

Read the posts, then write the note. Two lines.

```python
# 1. space
posts = read_file("space.csv")
print(write_digest(posts, last_read, how_many))
print("-----")

# 2. food
posts = read_file("food.csv")
print(write_digest(posts, last_read, how_many))
print("-----")

# 3. bikes
posts = read_file("bikes.csv")
print(write_digest(posts, last_read, how_many))
```

```text
New posts for you: 2

A new photo of Saturn
The rings are easy to see.
https://example.com/space/saturn

What is a comet?
A comet is a ball of ice and dust.
https://example.com/space/comet
-----
New posts for you: 2

Soup in twenty minutes
You need one pot and five vegetables.
https://example.com/food/soup

Bread with no kneading
Time does the work for you.
https://example.com/food/bread
-----
New posts for you: 2

Bike lights that last
Charge them every Sunday.
https://example.com/bikes/lights

How to fix a flat tyre
Take the wheel off first.
https://example.com/bikes/tyre
```

Look back at your paper notes. The titles and sentences are the same. The computer has added the links.

**Now you try.** Do both lines for books. Call the note `answer`.

```python exercise
answer = ...
```

<!-- check
check("The whole helper", lambda: answer == "New posts for you: 2\n\nThe best new mystery\nA cake goes missing at a party.\nhttps://example.com/books/mystery\n\nA story about a lost dog\nThe dog walks home across a whole country.\nhttps://example.com/books/dog", 'Read "books.csv" into posts, then answer = write_digest(posts, last_read, how_many)')
-->

<details>
<summary>See the answer</summary>

```python solution
posts = read_file("books.csv")
answer = write_digest(posts, last_read, how_many)
```
</details>

### Now with a real website

So far the posts were made up. Now let's read real ones.

Many websites keep a plain list of their newest posts for computers to read. The list is called a **feed**. Some people call it **RSS**.

The tool `read_feed` fetches that list. It was made ready in the first cell. You don't have to understand the inside of it.

This cell reads the feed from NASA, who write about space. It works out the date three days ago, and asks for posts after that day.

```python live
three_days_ago = str(date.today() - timedelta(days=3))
posts = read_feed("https://www.nasa.gov/feed/")
print(write_digest(posts, three_days_ago, how_many))
```

Your note will change from day to day, because the website changes. If there are no new posts, the note will say so.

**Try another website.** Change the address between the speech marks. Many websites have a feed at `/rss` or `/feed`, so add one of those to the end of the website's address.

If it fails, check that the address is a feed. The front page of a website, the one with pictures and buttons, won't work here.

### Is that enough to trust?

The top of the note says how many posts are **in the note**. There may be more new posts on the website. Ask the computer to count both.

```python
# 1. space
print("Space:", len(only_new(space, last_read)), "new posts, and the note holds", how_many)

# 2. food
print("Food:", len(only_new(food, last_read)), "new posts, and the note holds", how_many)

# 3. bikes
print("Bikes:", len(only_new(bikes, last_read)), "new posts, and the note holds", how_many)
```

```text
Space: 3 new posts, and the note holds 2
Food: 3 new posts, and the note holds 2
Bikes: 3 new posts, and the note holds 2
```

Each website had one more new post that didn't fit.

If you want to see more, make `how_many` bigger. If the note gets too long to read, make it smaller again. You choose.

The note also gives you only one sentence from each post. **Open the link before you tell somebody about it.** The rest of the post may say something important.

### When the helper gets it wrong

The helper follows your rules. It doesn't understand what it reads. Here are three things that fool it.

**1. A short word with a full stop.**

```python
print(first_sentence("Dr. Lee found a new star. It is very bright."))
```

```text
Dr.
```

The helper sees the full stop in `Dr.` and thinks the sentence is over.

This really happens. When we tried the helper on NASA's website, one line stopped at "This advisory was updated on Dec." The rest of the date was gone.

**What to do:** if a sentence looks too short, click the link and read the post.

**2. A post with no text.**

```python
empty_post = [{"date": "2026-11-09", "title": "A picture of Mars", "link": "https://example.com/space/mars", "text": ""}]
print(write_digest(empty_post, last_read, how_many))
```

```text
New posts for you: 1

A picture of Mars

https://example.com/space/mars
```

There is an empty line where the sentence should be. The website gave the helper no words to copy.

**What to do:** use the title to decide if you want to open the link.

**3. An old post with a changed date.**

Ada's website had an old post called **Ten easy stars to find**, from 2026-11-02. Pretend the website changes the date to 2026-11-09.

```python
changed_post = [{"date": "2026-11-09", "title": "Ten easy stars to find", "link": "https://example.com/space/stars", "text": "Start with the brightest one."}]
print(write_digest(changed_post, last_read, how_many))
```

```text
New posts for you: 1

Ten easy stars to find
Start with the brightest one.
https://example.com/space/stars
```

The helper only looks at the date, so it thinks the post is new.

**What to do:** if you know the title already, skip it. If you aren't sure, open it and see if anything has changed.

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
  "name": "Make a reading note from a website for free, with no accounts",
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
        240,
        100
      ],
      "parameters": {
        "mode": "manual",
        "includeOtherFields": false,
        "assignments": {
          "assignments": [
            {
              "id": "feed",
              "name": "feed",
              "value": "https://raw.githubusercontent.com/HackrLife/Automations/main/reading-digest/sample/space.xml",
              "type": "string"
            },
            {
              "id": "last_read",
              "name": "last_read",
              "value": "2026-11-06",
              "type": "string"
            },
            {
              "id": "how_many",
              "name": "how_many",
              "value": 2,
              "type": "number"
            }
          ]
        },
        "options": {}
      }
    },
    {
      "name": "Read the website",
      "type": "n8n-nodes-base.rssFeedRead",
      "typeVersion": 1.2,
      "position": [
        460,
        100
      ],
      "parameters": {
        "url": "={{ $json.feed }}",
        "options": {}
      }
    },
    {
      "name": "Newest first",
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
              "fieldName": "isoDate",
              "order": "descending"
            }
          ]
        },
        "options": {}
      }
    },
    {
      "name": "Only new posts",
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
              "id": "new",
              "leftValue": "={{ $json.isoDate.slice(0, 10) > $('Change your settings here').first().json.last_read }}",
              "operator": {
                "type": "boolean",
                "operation": "true",
                "singleValue": true
              },
              "rightValue": ""
            }
          ],
          "combinator": "and"
        },
        "options": {}
      },
      "alwaysOutputData": true
    },
    {
      "name": "Keep the first few",
      "type": "n8n-nodes-base.limit",
      "typeVersion": 1,
      "position": [
        1120,
        100
      ],
      "parameters": {
        "maxItems": "={{ $('Change your settings here').first().json.how_many }}",
        "keep": "firstItems"
      }
    },
    {
      "name": "Write my note",
      "type": "n8n-nodes-base.code",
      "typeVersion": 2,
      "position": [
        1340,
        100
      ],
      "parameters": {
        "jsCode": "// Keep the first sentence of each post, then join everything into one note\nconst posts = $input.all().map(item => item.json).filter(post => post.title);\nconst firstSentence = text => {\n  const tidy = String(text || '').replace(/\\s+/g, ' ').trim();\n  const end = tidy.indexOf('. ');\n  return end === -1 ? tidy : tidy.slice(0, end + 1);\n};\nconst blocks = posts.map(post => [post.title, firstSentence(post.contentSnippet), post.link].join('\\n'));\nconst note = posts.length === 0\n  ? 'Nothing new to read today.'\n  : ['New posts for you: ' + posts.length, ...blocks].join('\\n\\n');\nreturn [{ json: { note } }];"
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
        "width": 500,
        "height": 200,
        "content": "## Free to run\nNo accounts, no keys, no AI. Press run, then open **Write my note**.\n\nIt starts with a made-up website. To follow a real one, open **Change your settings here** and change `feed` to the address of its feed, and `last_read` to a recent day."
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
            "node": "Read the website",
            "type": "main",
            "index": 0
          }
        ]
      ]
    },
    "Read the website": {
      "main": [
        [
          {
            "node": "Newest first",
            "type": "main",
            "index": 0
          }
        ]
      ]
    },
    "Newest first": {
      "main": [
        [
          {
            "node": "Only new posts",
            "type": "main",
            "index": 0
          }
        ]
      ]
    },
    "Only new posts": {
      "main": [
        [
          {
            "node": "Keep the first few",
            "type": "main",
            "index": 0
          }
        ]
      ]
    },
    "Keep the first few": {
      "main": [
        [
          {
            "node": "Write my note",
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

There are 8 boxes. Most of them are steps you already know:

| Box in n8n | What it does | Your step |
| --- | --- | --- |
| Click to run | Starts when you ask | You, pressing play |
| Every morning at 7 | Starts by itself each day | Question 5 of your plan |
| Change your settings here | Holds the website, the last day you read, and how many posts to keep | `last_read` and `how_many` |
| Read the website | Reads the feed | Step 1, and `read_feed` |
| Newest first | Puts the posts in order | Step 3, `newest_first` |
| Only new posts | Keeps posts after the last read | Step 2, `only_new` |
| Keep the first few | Keeps two posts | Step 3, `[:2]` |
| Write my note | Copies the first sentences and writes the note | Steps 4 and 5 |

n8n puts the posts in order first, and then takes out the old ones. Your Python did those two the other way round. The note comes out the same.

It arrives set to a practice website, which is a made-up feed kept in this course. It has the same space posts you used. On the first run, you should see these numbers of items coming out of the boxes:

| Box | Items |
| --- | --- |
| Read the website | 5 |
| Newest first | 5 |
| Only new posts | 3 |
| Keep the first few | 2 |
| Write my note | 1 |

Five posts go in, and one note comes out. Open **Write my note** to read it.

**Try another website.** Open **Change your settings here** and change `feed`. Here are the settings for our three examples:

| Setting | Space | Food | Bikes |
| --- | --- | --- | --- |
| feed | `https://raw.githubusercontent.com/HackrLife/Automations/main/reading-digest/sample/space.xml` | `https://raw.githubusercontent.com/HackrLife/Automations/main/reading-digest/sample/food.xml` | `https://raw.githubusercontent.com/HackrLife/Automations/main/reading-digest/sample/bikes.xml` |
| last_read | 2026-11-06 | 2026-11-06 | 2026-11-06 |
| how_many | 2 | 2 | 2 |

Try food first. There is a `books.xml` in the same place too.

Then try a real website. Change `feed` to this:

```
https://www.nasa.gov/feed/
```

Change `last_read` to a day last week. Write the year first, then the month, then the day. Run it again and read your note.

**Use the real date.** You don't want to change `last_read` by hand every morning. n8n can work it out for you. In **Change your settings here**, switch `last_read` to **Expression** and paste this:

```
{{ $today.minus({ days: 2 }).toFormat('yyyy-MM-dd') }}
```

It means "the day that was two days ago". Posts after that day are from yesterday and today. So that is what your note will always show.

**Let it run by itself.** The box **Every morning at 7** is already there. Keep a real website in `feed`, then switch the workflow on. [Chapter 10](../foundations/10-n8n-run-it-by-itself.md) shows you how.

**The full version.** The [full version](workflow.json) sends the note to you by email. It uses Google Gemini, an AI model, to write one fresh sentence for each post. It uses Gmail to send the email. You need to connect both logins.

It takes the five newest posts each morning, new or not. So you may see the same post on more than one day. The [full tutorial](https://www.hackrlife.com/p/rss-ai-email-digest-n8n) shows you how to set it up.

AI can get a sentence wrong. Open the post before you tell anyone about it.

## Practice

**1. Food.** A cook last read the food website on 2026-11-07. How many posts are new for them? Let the computer count, and store the number in `how_many_new`.

```python exercise
how_many_new = ...
```

<!-- check
check("Question 1", lambda: how_many_new == 2, 'Write len(only_new(food, "2026-11-07"))')
-->

<details>
<summary>See the answer</summary>

```python solution
how_many_new = len(only_new(food, "2026-11-07"))
```
</details>

**2. Bikes.** Make a list called `titles` with the title of every bike post, old and new. Put the newest first.

```python exercise
titles = []
# go through newest_first(bikes) and add each title to the list
```

<!-- check
check("Question 2", lambda: titles == ["Bike lights that last", "How to fix a flat tyre", "A quiet ride by the river", "Shops that rent bikes", "Best winter gloves"], 'for post in newest_first(bikes): then titles.append(post["title"])')
-->

<details>
<summary>See the answer</summary>

```python solution
titles = []
for post in newest_first(bikes):
    titles.append(post["title"])
```
</details>

**3. Books.** Some posts have only one sentence. Make a list called `short` with the titles of those book posts. Keep them in the same order as the file.

```python exercise
short = []
# go through books. .find(". ") gives -1 when there is only one sentence
```

<!-- check
check("Question 3", lambda: short == ["Books for rainy days", "How to start a book club"], 'for post in books: then if post["text"].find(". ") == -1: then short.append(post["title"])')
-->

<details>
<summary>See the answer</summary>

```python solution
short = []
for post in books:
    if post["text"].find(". ") == -1:
        short.append(post["title"])
```
</details>

## Test yourself

<details>
<summary>1. What does the helper do, in one sentence?</summary>

It finds the posts that came after the last day you read, and writes a short note about the newest ones.
</details>

<details>
<summary>2. You last read on 2026-11-06. A post has the date 2026-11-06. Is it new?</summary>

No. The rule says the date must be after the last read. This is the same day.
</details>

<details>
<summary>3. Why do we write the year first, then the month, then the day?</summary>

The biggest part comes first. Then the computer can compare two dates and tell which one is later.
</details>

<details>
<summary>4. What does <code>reverse=True</code> do when we sort the posts?</summary>

It puts the biggest date first. The biggest date is the newest one.
</details>

<details>
<summary>5. What does <code>[:2]</code> do?</summary>

It keeps the first two things in a list.
</details>

<details>
<summary>6. <code>.find(". ")</code> gives you -1. What does that tell you?</summary>

There is no full stop with a space after it. So the helper keeps the whole text.
</details>

<details>
<summary>7. Nothing on the website is new. What does the note say?</summary>

`Nothing new to read today.`
</details>

<details>
<summary>8. There are 3 new posts, but the note says 2. Is the helper broken?</summary>

No. Ada asked for 2 posts at most, so the oldest of the three new ones is left out. She can make `how_many` bigger if she wants more.
</details>

<details>
<summary>9. The note says "Dr." and nothing else under a title. What happened, and what should you do?</summary>

The helper thought the full stop in `Dr.` was the end of the sentence. Open the link and read the post.
</details>

<details>
<summary>10. What is a feed?</summary>

A plain list of a website's newest posts, made for computers to read. It is also called RSS.
</details>

## Practice work

**Make a morning note for yourself.**

1. Pick three websites you like.
2. Find the feed for each one. Try adding `/rss` or `/feed` to the end of the address. If one has no feed, pick another website.
3. Open the [fill-in-the-boxes notebook](https://colab.research.google.com/github/HackrLife/Automations/blob/main/reading-digest/run.ipynb). Type in your first website and run it. Then do the other two.
4. Open each website and look at the dates. Did the helper choose the right posts?
5. Use the notebook once a day for a week.
6. At the end of the week, write down one thing you would have missed.

**You have done it well if** the posts in your note really are the newest ones, and you can tell a friend how the helper chose them.

## You built this

You can now make a helper that looks at a website and tells you only what is new. Here is where to go next:

- **Use it:** [the notebook with boxes](https://colab.research.google.com/github/HackrLife/Automations/blob/main/reading-digest/run.ipynb), or [the free n8n file](free-workflow.json)
- **Go deeper:** [the full tutorial](https://www.hackrlife.com/p/rss-ai-email-digest-n8n) adds Gemini and Gmail, so that the note comes to you by email
- **Next use case:** [turn receipts into one tidy list](../receipts-tracker/learn.md), the shop, the date and the total from every receipt
