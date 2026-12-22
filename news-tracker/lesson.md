# Lesson: track the news on any topic

[Course home](../COURSE.md) · [Workflow](workflow.json) · [Notebook](notebook.ipynb) · [Script](news_tracker.py) · [Exercise](exercise/README.md)

## What you will build

A small monitor that reads the news on a subject you choose, asks an AI model how the mood looks, and tells you in Slack. A strong score arrives as an alert with a suggested action. Anything else arrives as a two-line update.

You can build it in n8n, in Python, or in both. The two versions take the same steps in the same order, so whichever one you know already will explain the other.

**Level:** beginner · **Time:** about 40 minutes for one version, 75 for both

## What you will learn

- How to read a public news feed without an account or a key
- How to cut a messy source down to the part a model needs
- How to make a model answer in fixed fields, so that code can act on the answer
- How to send a result down one of two routes

## What you need

| | n8n version | Python version |
| --- | --- | --- |
| To practise | n8n, cloud or self-hosted, plus the two accounts below | Python 3.9 or later. No accounts |
| To run it for real | A Gemini API key and a Slack login | A Gemini API key and a Slack incoming webhook |

The Python version comes with a practice feed and practice model replies, so you can finish the whole lesson before you sign up for anything. The headlines in the practice feed are invented.

You create a Gemini key in [Google AI Studio](https://aistudio.google.com/apikey). The lesson uses Gemini 3.5 Flash-Lite, a small, fast model that suits short jobs like this one.

## The flow at a glance

```mermaid
flowchart LR
  A[Timer] --> B[Settings]
  B --> C[Fetch the news feed]
  C --> D[Pull out headlines]
  D --> E[Score with AI]
  E --> F{7 or higher?}
  F -- yes --> G[Slack alert]
  F -- no --> H[Slack update]
```

| Step | n8n node | Python function |
| --- | --- | --- |
| 1 | Twice a day | none, see [Run it for real](#run-it-for-real) |
| 2 | Set the topic, search terms and companies | `SETTINGS` |
| 3 | Fetch the Google News feed | `build_feed_url`, `fetch_feed` |
| 4 | Pull out the latest headlines | `pull_headlines` |
| 5 | Analyse the headlines with AI | `build_prompt`, `ask_model`, `read_reply` |
| 6 | Is sentiment 7 or higher? | the `if` in `write_message` |
| 7 and 8 | Post a Slack alert, Post a Slack update | `write_message`, `post_to_slack` |

## Build it in n8n

**Use it as it is.** Download [`workflow.json`](workflow.json), open a blank workflow in n8n and choose Import from File. Pick your Gemini credential in the model node and your Slack credential in both Slack nodes, change `#news-alerts` to your own channel, and click **Execute workflow**.

**Build it yourself.** Keep the imported copy open beside a blank workflow and add the nodes one at a time.

1. **Schedule Trigger.** Set the interval to Hours and the gap to 12.
2. **Edit Fields.** Add three text fields: `topic`, `search_queries` and `companies`. Every later node reads from here, so changing the subject means changing this node alone.
3. **HTTP Request.** Fetch `https://news.google.com/rss/search` with four query parameters: `q`, `hl`, `gl` and `ceid`. The expression in `q` splits your search terms at the commas and joins them with OR. Set the response format to Text.
4. **Code.** Paste the script from the imported copy. It keeps the first 25 headlines with their dates and drops the links and markup.
5. **Basic LLM Chain.** Attach a Google Gemini Chat Model and a Structured Output Parser. The parser is what turns the reply into three separate fields.
6. **If.** Check whether `{{ $json.output.sentiment }}` is greater than or equal to 7.
7. **Slack.** Connect one Slack node to the true output for the alert.
8. **Slack.** Connect another to the false output for the update.

**Checkpoint.** After step 4, run the workflow and open the Code node. You should see `headlineCount` with a number above zero and a numbered list of headlines. If the count is zero, your search terms are too narrow.

## Build it in Python

**Use it as it is.** From this folder:

```
python news_tracker.py
```

That is a practice run. It prints the Slack message instead of sending it.

**Build it yourself.** Open [`notebook.ipynb`](notebook.ipynb) from this folder and run it from top to bottom. Each section names the n8n node it stands in for.

**Checkpoint.** The practice run should print an alert with a score of 8. Change `sample_reply` to `"quiet"` and the same code prints the shorter update.

## Why it works

**The model reads headlines and nothing else.** The raw feed carries a link and a block of HTML for every story. Sending all of it would cost more and bury the useful part, so step 4 cuts it down before the model sees anything.

**The answer has a fixed shape.** Ask a model for a view and it writes a paragraph, which an If node cannot compare with 7. The parser in n8n and the schema in Python both insist on a number and two strings.

**The rule sits outside the model.** The model gives a score. Whether that score deserves an alert is decided by one ordinary comparison, which you can read, test and change.

**The score is a reading of headlines.** It is not research, and a run an hour later may differ by a point. Treat 7 as a prompt to go and read, and never as financial advice.

## Run it for real

**In n8n**, switch the workflow on and the schedule takes over. Two runs a day use about 60 executions a month.

**In Python**, three things that n8n handled become your job:

- **Keys.** Set `GEMINI_API_KEY` and `SLACK_WEBHOOK_URL` as environment variables. Never type them into the notebook or save them in a file you might share.
- **A timer.** On a Mac or Linux machine, a crontab line runs it at 8am and 8pm: `0 8,20 * * * cd /path/to/news-tracker && python3 news_tracker.py --live`. Cron doesn't read the variables you set in a terminal, so define both keys at the top of the crontab.
- **Failures.** A failed run stops with an error message and sends nothing to Slack. Check the log now and then, or have the timer email you its errors.

## Common problems and fixes

| What you see | Why | Fix |
| --- | --- | --- |
| No headlines | The search terms are too narrow | Use two or three words per term |
| `channel_not_found` in n8n | The bot is not in the channel | Type `/invite @your-bot-name` in the channel |
| `KeyError: 'GEMINI_API_KEY'` in Python | The variable is not set in this terminal | Set it, then run again |
| HTTP error 400, 401 or 403 from Gemini | The key is wrong, or has been revoked | Make a new key in Google AI Studio |
| `FileNotFoundError` for `feed.xml` | The notebook was opened from another folder | Open it from the `news-tracker` folder |
| Model not found | The model has been retired | Use any current small model |

## Your turn

The monitor has no way of telling you that the news has turned bad: a score of 2 arrives looking like a quiet day. The [exercise](exercise/README.md) asks you to fix that, with a solution in both versions.
