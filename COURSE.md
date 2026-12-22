# Learn automation with n8n and Python

A free course for people who have never written a line of code. You learn what data is, then just enough Python and n8n to run a data pipeline: read a file, change it and save the result. After that you build automations that solve real problems at work.

## How every chapter teaches

You learn by copying first, the way you learn to cook.

1. **Copy three.** Three finished examples of the same thing: an order, an expense and a booking. The same three stories run through every foundation chapter.
2. **Finish one.** A fourth example with gaps to fill.
3. **Learn the words.** The explanation comes once you have already done it.
4. **Practise and test yourself.** Every question has an answer to open.
5. **Do your own.** You pick one table from your own life in chapter 1 and carry it all the way to chapter 6.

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
| 3. [Cleaning data](foundations/03-cleaning-data.md) | Decide what to keep, fix or flag in a messy file | 50 min |
| 4. [First steps in Python](foundations/04-python-first-steps.md) | Use four small skills to do a sum, tidy text and write a sentence | 45 min |
| 5. [Your first data pipeline](foundations/05-python-doing-the-work.md) | Read a file, pick the rows you want and save a new one | 60 min |
| 6. [First steps in n8n](foundations/06-n8n-first-steps.md) | Build the same pipeline by joining boxes, with no code | 60 min |

Chapters 4 and 5 are also notebooks that mark your answers and give you a hint. Keep the [Python cheat sheet](foundations/python-cheatsheet.txt) beside you.

**Free tool from this part:** [clean your own data](https://colab.research.google.com/github/HackrLife/Automations/blob/main/foundations/clean-your-data.ipynb), with no code.

**Short of time?** Read chapters 1 and 3, then chapter 6 for n8n or chapters 4 and 5 for Python.

## Part 2: Use cases

Each use case follows the order you would use at work:

1. **The business need:** who has the problem and what it costs them
2. **Define the problem:** six questions and one sentence
3. **Run it free first:** see it work before you build it
4. **Build the data:** what you need, where it comes from and how to clean it
5. **Set it up**
6. **Write the commands:** the Python, with every command explained. You can use it without being able to write it
7. **Wire up the nodes:** the same thing in n8n
8. **Run it:** practice data first, then real data, then on a timer

Then comes a test, and practice work with solutions.

| | Use case | New skills | |
| --- | --- | --- | --- |
| 1 | Track the news on any topic | Feeds, scoring, two routes | **[Start](news-tracker/lesson.md)** · [Notebook](https://colab.research.google.com/github/HackrLife/Automations/blob/main/news-tracker/run.ipynb) · [n8n file](news-tracker/free-workflow.json) |
| 2 | Save contact form replies and get an email | Forms, saving rows | Coming · [Tutorial](https://www.hackrlife.com/p/contact-form-google-sheets-email-n8n) |
| 3 | Email yourself today's calendar | Schedules, dates | Coming · [Tutorial](https://www.hackrlife.com/p/google-calendar-day-plan-email-n8n) |
| 4 | Summarise new posts from any RSS feed | Reading many items at once | Coming · [Tutorial](https://www.hackrlife.com/p/rss-ai-email-digest-n8n) |
| 5 | Turn receipt emails into an expense log | Getting a table out of loose text | Coming · [Tutorial](https://www.hackrlife.com/p/receipts-expense-log-n8n) |
| 6 | Turn one blog post into several drafts | One input, several outputs | Coming · [Tutorial](https://www.hackrlife.com/p/blog-post-to-social-drafts-n8n) |
| 7 | Watch competitor pages for changes | Memory between runs | Coming · [Tutorial](https://www.hackrlife.com/p/competitor-page-watch-openai-n8n) |
| 8 | Chase overdue invoices | Rules first, drafts a person sends | Coming · [Tutorial](https://www.hackrlife.com/p/invoice-chaser-agent-n8n) |
| 9 | Follow up on quiet quotes | Choosing between a call and an email | Coming · [Tutorial](https://www.hackrlife.com/p/quote-follow-up-agent-n8n) |
| 10 | Reorder low stock | Grouping rows, checking what AI wrote | Coming · [Tutorial](https://www.hackrlife.com/p/stock-reorder-agent-n8n) |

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
