# Learn automation with n8n and Python

A free course for people who have never written a line of code. You learn what data is, then just enough Python and n8n to run a data pipeline: read a file, change it and save the result. After that you build automations that solve real problems at work.

## How every chapter teaches

You learn by copying first, the way you learn to cook.

1. **Copy three.** Three finished examples of the same thing: an order, an expense and a booking. The same three stories run through every foundation chapter.
2. **Finish one.** A fourth example with gaps to fill.
3. **Learn the words.** The explanation comes once you have already done it.
4. **Practise and test yourself.** Every question has an answer to open.
5. **Do your own.** You pick one table from your own life in chapter 1 and use it again and again.

## Two ways to use it

**Learn it.** Work through the chapters in order. Nothing assumes that you know something we haven't covered.

**Just use it.** Every use case comes ready to run, and the starting versions are free:

- **A notebook where you fill in boxes.** It opens in your browser on Google Colab's free plan. Change the values, press run, and leave the code alone.
- **An n8n file you paste in.** Copy the JSON onto a blank canvas and it works in seconds, with no accounts to connect.

Neither one uses AI, so there are no keys and no credits to spend. You also don't have to pay an AI assistant to write something that is already here.

## Part 1: Foundations

| Chapter | You will be able to | Time |
| --- | --- | --- |
| 1. [What data is](foundations/01-what-is-data.md) | Turn a sentence into a table and into JSON | 40 min |
| 2. [Looking after data](foundations/02-looking-after-data.md) | Turn messy notes into a sheet a program can use | 40 min |
| 3. [Cleaning data](foundations/03-cleaning-data.md) | Decide what to keep, fix or flag | 50 min |
| 4. [Plan a pipeline on paper](foundations/04-plan-a-pipeline.md) | Turn "I want" into five clear answers, and do it by hand | 35 min |
| 5. [First steps in Python](foundations/05-python-first-steps.md) | Use four small skills to do a sum, tidy text and write a sentence | 45 min |
| 6. [Your first data pipeline](foundations/06-first-pipeline.md) | Read a file, pick the rows you want and save a new one | 60 min |
| 7. [Clean a whole file](foundations/07-clean-a-whole-file.md) | Fix what is safe, flag the rest and count both | 60 min |
| 8. [Add it up](foundations/08-add-it-up.md) | Turn hundreds of rows into one small answer | 50 min |
| 9. [Get data from the web](foundations/09-data-from-the-web.md) | Use fresh data, and cope when a website is down | 50 min |
| 10. [Run it by itself](foundations/10-n8n-run-it-by-itself.md) | Build it in n8n with no code, and put it on a timer | 75 min |

Then take the **[final test](foundations/final-test.md)**: 20 questions and one project.

Chapters 5 to 9 are also notebooks that mark your answers and give you a hint. Keep the [Python cheat sheet](foundations/python-cheatsheet.txt) beside you.

**Free tool from this part:** [clean your own data](https://colab.research.google.com/github/HackrLife/Automations/blob/main/foundations/clean-your-data.ipynb), with no code.

**Only want n8n?** Do chapters 1 to 4, then chapter 10. **Only want Python?** Do chapters 1 to 9.

## Part 2: Use cases

Fifteen real jobs, taught the same way as the foundations. Each one is a lesson you do in Colab, and it goes in the order you would use at work:

1. **The story:** who has the problem and what it costs them
2. **Copy these three first:** do the job by hand before a computer does
3. **What do we want to know?** The problem, made small enough to solve
4. **Build the data,** then **set it up**
5. **Write the commands:** one small step at a time, and your answers are marked
6. **Run it:** made-up data first, then real data
7. **Wire up the boxes:** the same thing in n8n
8. **Practice, a test, and one to build for somebody you know**

Each one also comes with a notebook where you only fill in boxes, and a free n8n file to paste in. Neither needs a login or costs anything.

| | Use case | New skills | |
| --- | --- | --- | --- |
| 1 | Keep an eye on the news | Clue words, a score, a bell | **[Start](news-tracker/learn.md)** · [Do it in Colab](https://colab.research.google.com/github/HackrLife/Automations/blob/main/news-tracker/learn.ipynb) · [Fill-in-the-boxes notebook](https://colab.research.google.com/github/HackrLife/Automations/blob/main/news-tracker/run.ipynb) · [n8n file](news-tracker/free-workflow.json) · [Go deeper](news-tracker/lesson.md) |
| 2 | Never lose a message | Tidying, yes or no questions, spotting repeats | **[Start](contact-form/learn.md)** · [Do it in Colab](https://colab.research.google.com/github/HackrLife/Automations/blob/main/contact-form/learn.ipynb) · [Fill-in-the-boxes notebook](https://colab.research.google.com/github/HackrLife/Automations/blob/main/contact-form/run.ipynb) · [n8n file](contact-form/free-workflow.json) |
| 3 | Know your day before it starts | Dates, putting things in order, a clock | **[Start](calendar-day-plan/learn.md)** · [Do it in Colab](https://colab.research.google.com/github/HackrLife/Automations/blob/main/calendar-day-plan/learn.ipynb) · [Fill-in-the-boxes notebook](https://colab.research.google.com/github/HackrLife/Automations/blob/main/calendar-day-plan/run.ipynb) · [n8n file](calendar-day-plan/free-workflow.json) |
| 4 | Read only what is new | Feeds, comparing dates, cutting text | **[Start](reading-digest/learn.md)** · [Do it in Colab](https://colab.research.google.com/github/HackrLife/Automations/blob/main/reading-digest/learn.ipynb) · [Fill-in-the-boxes notebook](https://colab.research.google.com/github/HackrLife/Automations/blob/main/reading-digest/run.ipynb) · [n8n file](reading-digest/free-workflow.json) |
| 5 | Turn receipts into one tidy list | Splitting text, finding a line, adding up money | **[Start](receipts-tracker/learn.md)** · [Do it in Colab](https://colab.research.google.com/github/HackrLife/Automations/blob/main/receipts-tracker/learn.ipynb) · [Fill-in-the-boxes notebook](https://colab.research.google.com/github/HackrLife/Automations/blob/main/receipts-tracker/run.ipynb) · [n8n file](receipts-tracker/free-workflow.json) |
| 6 | Turn one piece of writing into three | Cutting text, counting words, filling to a limit | **[Start](blog-drafts/learn.md)** · [Do it in Colab](https://colab.research.google.com/github/HackrLife/Automations/blob/main/blog-drafts/learn.ipynb) · [Fill-in-the-boxes notebook](https://colab.research.google.com/github/HackrLife/Automations/blob/main/blog-drafts/run.ipynb) · [n8n file](blog-drafts/free-workflow.json) |
| 7 | Know when a web page changes | Comparing two lists, a memory between runs | **[Start](page-watch/learn.md)** · [Do it in Colab](https://colab.research.google.com/github/HackrLife/Automations/blob/main/page-watch/learn.ipynb) · [Fill-in-the-boxes notebook](https://colab.research.google.com/github/HackrLife/Automations/blob/main/page-watch/run.ipynb) · [n8n file](page-watch/free-workflow.json) |
| 8 | Chase overdue invoices | Rules first, drafts a person sends | Coming · [Tutorial](https://www.hackrlife.com/p/invoice-chaser-agent-n8n) |
| 9 | Follow up on quiet quotes | Choosing between a call and an email | Coming · [Tutorial](https://www.hackrlife.com/p/quote-follow-up-agent-n8n) |
| 10 | Reorder low stock | Grouping rows, checking what AI wrote | Coming · [Tutorial](https://www.hackrlife.com/p/stock-reorder-agent-n8n) |
| 11 | Sort support emails by what they need | Sorting text into groups | Coming |
| 12 | Sort website enquiries | Rules and AI together | Coming |
| 13 | Draft replies to reviews | Writing in a set tone | Coming |
| 14 | Turn meeting notes into tasks | Getting several rows from one text | Coming |
| 15 | Score new leads | Points and a cut-off | Coming |

## What it costs

| | Cost |
| --- | --- |
| Reading the course and using the files | Free |
| Notebooks | Free on Colab's free plan |
| n8n | Free if you host it yourself. n8n Cloud has a free trial and then a monthly fee |
| Free versions of each use case | Nothing. No AI and no keys |
| Full versions that use a model | You pay the model provider for what you use |

## Before you use one for real

- Try it on practice data first. All the practice data here is synthetic.
- Keep keys out of notebooks and files.
- When an automation writes to customers, let it draft and have a person press send.
