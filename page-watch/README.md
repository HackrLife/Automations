# Page Watch

Every morning, compares web pages with the copies it saved the day before and emails you a short note about what changed.

- **Learn it:** [the beginner lesson](learn.md), or [do it in Colab](https://colab.research.google.com/github/HackrLife/Automations/blob/main/page-watch/learn.ipynb)
- **Run it free, without code:** [notebook](https://colab.research.google.com/github/HackrLife/Automations/blob/main/page-watch/run.ipynb) or [`free-workflow.json`](free-workflow.json) for n8n
- **Download the full version:** [`workflow.json`](https://raw.githubusercontent.com/HackrLife/Automations/main/page-watch/workflow.json)
- **Full tutorial:** [Track changes on other websites](https://www.hackrlife.com/p/competitor-page-watch-openai-n8n)

## How the full version works

| # | Node | Type | What it does |
| --- | --- | --- | --- |
| 1 | Every morning at 7am | Schedule Trigger | Starts it once a day |
| 2 | List the pages to watch | Code | Holds the names and addresses of your pages |
| 3 | Fetch each page | HTTP Request | Reads each page, two seconds apart |
| 4 | Load saved copies | Data table | Gets yesterday's copies |
| 5 | Find the pages that changed | Code | Compares each page line by line |
| 6 | Skip pages that failed | Filter | Keeps the old copy when a page did not load |
| 7 | Save the latest copy | Data table | Remembers today's copy |
| 8 | Keep only changed pages | Filter | Stops here if nothing changed |
| 9 | Summarise each change with Gemini | Basic LLM Chain, Google Gemini | Says what changed in plain words |
| 10 | Build the email | Code | Puts the notes together |
| 11 | Email me the changes | Gmail | Sends you one email |

## Set it up

1. In n8n, make a data table with four text columns: `url`, `pageName`, `pageText` and `checkedAt`.
2. Import `workflow.json` into a blank n8n workflow.
3. In step 2, put in your own pages.
4. In steps 4 and 7, pick your table from the list.
5. Pick your Google Gemini login on the **Gemini Chat Model** box, and your Gmail login in step 11.
6. In step 11, change `you@example.com` to your address.
7. Set your time zone in the workflow's settings. Run it once by hand, then switch it on.

The first run only saves copies. You get an email from the second run on, and only when something changed.

Check a page once a day at most, and check that the website allows it.

## Tested

The free version was run three times in n8n: a first look, a changed page and a page with no change. It gave the same reports as the Python script.

The published version used OpenAI. This file uses Google Gemini. Steps 5, 6, 8, 9 and 10 were run with Gemini on made-up pages on 23 December 2026: one changed, one new, one the same and one that did not load. The page reader, the table and the Gmail step were not run again.
