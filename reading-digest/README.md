# Reading Digest

Every morning, reads a website's feed, writes one plain sentence about each of the five newest posts and emails you the list.

- **Learn it:** [the beginner lesson](learn.md), or [do it in Colab](https://colab.research.google.com/github/HackrLife/Automations/blob/main/reading-digest/learn.ipynb)
- **Run it free, without code:** [notebook](https://colab.research.google.com/github/HackrLife/Automations/blob/main/reading-digest/run.ipynb) or [`free-workflow.json`](free-workflow.json) for n8n
- **Download the full version:** [`workflow.json`](https://raw.githubusercontent.com/HackrLife/Automations/main/reading-digest/workflow.json)
- **Full tutorial:** [Summarise new blog posts and get them by email](https://www.hackrlife.com/p/rss-ai-email-digest-n8n)

## How the full version works

| # | Node | Type | What it does |
| --- | --- | --- | --- |
| 1 | Every morning at 7am | Schedule Trigger | Starts it once a day |
| 2 | Read the RSS feed | RSS Read | Reads the list of posts |
| 3 | Keep the 5 newest posts | Limit | Keeps the first five in the feed |
| 4 | Combine posts into one list | Code | Joins them into one text |
| 5 | Summarise the posts with AI | Basic LLM Chain, Google Gemini | Writes one sentence for each post |
| 6 | Email me the digest | Gmail | Sends you the list |

## Set it up

1. Import `workflow.json` into a blank n8n workflow.
2. In step 2, change the address to the feed you want to read.
3. Pick your Google Gemini login on the **Gemini Chat Model** box, and your Gmail login in step 6.
4. Change `you@example.com` to your address in step 6.
5. Set your time zone in the workflow's settings, so that 7 o'clock means your 7 o'clock.
6. Run it once by hand, then switch it on.

It sends the five newest posts each day, new or not. The free version only shows posts after a date that you choose.

## Tested

The free version was run in n8n on the practice website, on a real feed and on a day with nothing new. On the practice website it gives the same note as the Python script.

The published version was run from start to finish on 18 November 2026. This file uses Google Gemini where that one used OpenAI. Steps 1 to 5 were run with Gemini on 23 December 2026. The email step was not run again.
