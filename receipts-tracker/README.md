# Receipts Tracker

Every Monday, reads last week's receipt emails, adds each one to a Google Sheet and emails you the totals, with a list of any it could not read.

- **Learn it:** [the beginner lesson](learn.md), or [do it in Colab](https://colab.research.google.com/github/HackrLife/Automations/blob/main/receipts-tracker/learn.ipynb)
- **Run it free, without code:** [notebook](https://colab.research.google.com/github/HackrLife/Automations/blob/main/receipts-tracker/run.ipynb) or [`free-workflow.json`](free-workflow.json) for n8n
- **Download the full version:** [`workflow.json`](https://raw.githubusercontent.com/HackrLife/Automations/main/receipts-tracker/workflow.json)
- **Full tutorial:** [Log receipt emails to Google Sheets](https://www.hackrlife.com/p/receipts-expense-log-n8n)

## How the full version works

| # | Node | Type | What it does |
| --- | --- | --- | --- |
| 1 | Every Monday at 8am | Schedule Trigger | Starts it once a week |
| 2 | Get receipt emails from last week | Gmail | Reads emails with the label `receipts` |
| 3 | Pull out receipt details with AI | Information Extractor, Google Gemini | Finds the shop, date, total, currency and kind of spending |
| 4 | Check each receipt | Code | Marks each one as logged, to check, or not a receipt |
| 5 | Keep receipts that were read | Filter | Lets only the good ones through |
| 6 | Add to expense log | Google Sheets | Adds a row for each good one |
| 7 | Build the weekly summary | Code | Adds up the money and lists the ones to check |
| 8 | Email me the weekly summary | Gmail | Sends you the summary |

## Set it up

1. Import `workflow.json` into a blank n8n workflow.
2. In Gmail, make a label called `receipts` and put it on your receipt emails.
3. Make a Google Sheet with a tab called `Expenses` and these headings in row 1: Date, Vendor, Amount, Currency, Category, Email subject.
4. Pick your logins on the two Gmail boxes, the Google Sheets box and the **Gemini Chat Model** box.
5. In step 6, change `YOUR_SHEET_ID` to the long code in your sheet's web address.
6. In step 8, change `you@example.com` to your address.
7. Set your time zone in the workflow's settings. Run it once by hand, then switch it on.

AI can misread a receipt. Compare a few rows with the real receipts each month.

## Tested

The free version was run in n8n and gives the same answer as the Python script on the same receipts.

The published version used OpenAI. This file uses Google Gemini. Steps 3, 4, 5 and 7 were run with Gemini on four made-up emails on 23 December 2026: it logged two receipts, marked one with no total to check, and skipped an advert. The Gmail and Google Sheets steps were not run again.
