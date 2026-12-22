# News Tracker

![News Tracker walkthrough](docs/news-tracker.gif)

Reads Google News on any topic twice a day, scores the mood with AI and posts to Slack: an alert when the score reaches 7 out of 10, and a quiet update when it doesn't.

Point it at a market you invest in, a sector you sell into, a set of competitors or a regulation you are waiting on. The topic, the search terms and the companies to name sit in one node, so watching something else means changing three fields.

- **Download:** [`workflow.json`](https://raw.githubusercontent.com/HackrLife/Automations/main/news-tracker/workflow.json)
- **Run it free, without code:** [notebook](https://colab.research.google.com/github/HackrLife/Automations/blob/main/news-tracker/run.ipynb) or [`free-workflow.json`](free-workflow.json) for n8n
- **Learn it step by step, in n8n and Python:** [`lesson.md`](lesson.md)
- **Full tutorial:** [Track the news on any topic and post it to Slack](https://www.hackrlife.com/p/news-tracker-n8n)
- **First published:** in the [7 January 2026 Daily Briefing](https://www.hackrlife.com/p/sandisk-up-871-nand-prices-up-40-what-s-next)

## How it works

| # | Node | Type | What it does |
| --- | --- | --- | --- |
| 1 | Twice a day | Schedule Trigger | Starts a run every 12 hours |
| 2 | Set the topic, search terms and companies | Edit Fields | Holds the three settings every other node reads |
| 3 | Fetch the Google News feed | HTTP Request | Searches Google News RSS for any of your terms, no account or key needed |
| 4 | Pull out the latest headlines | Code | Keeps the 25 newest headlines with their dates |
| 5 | Analyse the headlines with AI | Basic LLM Chain | Asks a small model for a score from 1 to 10, the main signal and one action |
| 6 | Is sentiment 7 or higher? | If | Sends 7 and above to the alert, anything lower to the update |
| 7 | Post a Slack alert | Slack | Score, signal, action and companies |
| 8 | Post a Slack update | Slack | Score and signal only |

The chain in step 5 uses a Google Gemini chat model and a Structured Output Parser, so the score arrives as a real number the If node can check.

## What you need

- n8n, cloud or self-hosted
- A Gemini API key from [Google AI Studio](https://aistudio.google.com/apikey). The file uses `gemini-3.5-flash-lite`
- A Slack workspace with a channel for the messages, and the bot invited to it

Two runs a day use about 60 n8n executions a month. In the test run, 25 headlines and the instructions came to about 1,400 tokens in and 150 out.

## Set it up

1. Import `workflow.json` into a blank workflow.
2. In **Gemini Chat Model**, pick your Gemini credential.
3. In both Slack nodes, pick your Slack credential and change `#news-alerts` to your channel.
4. In **Set the topic, search terms and companies**, set your own values:

| Field | Worked example | What it is for |
| --- | --- | --- |
| `topic` | `memory and storage chips` | A short phrase used in the AI prompt and the Slack heading |
| `search_queries` | `NAND flash pricing 2026, SSD supply shortage, memory supercycle, AI storage demand` | Comma-separated searches, joined with OR |
| `companies` | `SNDK, MU, WDC, STX, POET` | Names or tickers printed in the alert. Leave empty if you don't need them |

5. Click **Execute workflow**, check the message in Slack, then switch the workflow on.

## Tested

Run with Gemini on live news with the worked example, up to and including the score. Google News returned 25 headlines and the model scored the mood at 6.5:

> Key signal: The memory market is experiencing a severe structural divergence: AI-driven DRAM and HBM are in a prolonged supercycle with rising prices and tight supply, whereas consumer and Chinese cloud demand weakness is causing NAND flash pricing to correct sharply by up to 20%.

That is below 7, so it takes the quiet route. The Slack nodes have not changed since version 1.0.0, which posted to a live channel. The Python version sends the same instructions, and its request scored the same headlines at 6.5 too.

## Change it

- **Fewer alerts:** raise the threshold in step 6 to 8.
- **Alerts only:** delete the Slack update node.
- **A subject without prices:** the four points in the system message suit markets. For a regulation or a rival company, swap them for what matters there, such as new rulings or product launches.
- **Keep a history:** add a Data Table or Google Sheets node after step 5 to log each score with the date.
- **Somewhere other than Slack:** swap either Slack node for Gmail, Telegram or Microsoft Teams. The message text works unchanged.

The scores are a model's reading of headlines, not research, and nothing here is financial advice.

## Changelog

- **1.2.0** (23 December 2026): added free versions for n8n and Colab that need no AI or accounts. The full workflow is unchanged.
- **1.1.0** (22 December 2026): now uses Gemini. Added the lesson, the Python version and the exercise.
- **1.0.0** (29 November 2026): rebuilt from the 7 January 2026 version, made general, fixed and tested. The original JSON had a broken feed address, sent raw XML to the model and never parsed the score.
