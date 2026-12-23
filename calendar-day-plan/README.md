# Calendar Day Plan

Every weekday at 7 in the morning, reads today's Google Calendar and emails you a short list in time order.

- **Learn it:** [the beginner lesson](learn.md), or [do it in Colab](https://colab.research.google.com/github/HackrLife/Automations/blob/main/calendar-day-plan/learn.ipynb)
- **Run it free, without code:** [notebook](https://colab.research.google.com/github/HackrLife/Automations/blob/main/calendar-day-plan/run.ipynb) or [`free-workflow.json`](free-workflow.json) for n8n
- **Download the full version:** [`workflow.json`](https://raw.githubusercontent.com/HackrLife/Automations/main/calendar-day-plan/workflow.json)
- **Full tutorial:** [Email yourself today's calendar](https://www.hackrlife.com/p/google-calendar-day-plan-email-n8n)

## How the full version works

| # | Node | Type | What it does |
| --- | --- | --- | --- |
| 1 | Every Weekday at 7am | Schedule Trigger | Starts it, Monday to Friday |
| 2 | Get Today's Calendar Events | Google Calendar | Reads today's events, in time order |
| 3 | Build the Day Plan Email | Code | Writes one line for each event |
| 4 | Email Me the Day Plan | Gmail | Sends you the list |

## Set it up

1. Import `workflow.json` into a blank n8n workflow.
2. Pick your Google Calendar login in step 2 and your Gmail login in step 4.
3. Change `you@example.com` to your address in step 4.
4. Change `Australia/Sydney` to your time zone in steps 2 and 3. Set the same time zone in the workflow's settings, because the 7 o'clock start uses that one.
5. Run it once by hand, then switch it on.

## Tested

The published version was run on a live calendar on 20 November 2026. This file has one change since then: step 2 always passes something on, so that a day with no events still sends you an email saying 0 events. That change has not been run on a live calendar.

The free version was run in n8n and gives the same list as the Python script.
