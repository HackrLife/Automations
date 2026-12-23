# Automations

Every n8n automation I build for HackrLife, one folder per automation. They are free, tested on live data before they go up, and built around a use case rather than one subject, so you can point each one at your own problem by changing a few fields.

Each automation also runs on my own n8n under the same name, and has a full step-by-step tutorial on [hackrlife.com](https://www.hackrlife.com).

## Learn with it

This repo is also a free course for people who have never coded. Ten short chapters start with what data is and end with a pipeline that runs by itself. Real use cases come next. Every chapter has theory, practice, a test and practice work.

**[Start the course](COURSE.md)**

Want to skip the learning? Each use case has a notebook where you only fill in boxes, and an n8n file you paste in. The free versions need no accounts, keys or AI.

## Automations

<!-- automations:start -->
| Automation | What it does | Apps | Version | Lesson | Tutorial | Download |
| --- | --- | --- | --- | --- | --- | --- |
| [Blog Drafts](blog-drafts/) | Turns one blog post into a LinkedIn post, an X post, an X thread and a newsletter blurb for you to check. It never posts anything. | Form, HTTP Request, Code, Basic LLM Chain, Google Gemini, Data table | 1.0.0 | [Lesson](blog-drafts/learn.md) | [Tutorial](https://www.hackrlife.com/p/blog-post-to-social-drafts-n8n) | [workflow.json](https://raw.githubusercontent.com/HackrLife/Automations/main/blog-drafts/workflow.json) |
| [Receipts Tracker](receipts-tracker/) | Every Monday, reads last week's receipt emails, adds each one to a Google Sheet and emails you the totals, with a list of any it could not read. | Schedule Trigger, Gmail, Information Extractor, Google Gemini, Code, Filter, Google Sheets | 1.0.0 | [Lesson](receipts-tracker/learn.md) | [Tutorial](https://www.hackrlife.com/p/receipts-expense-log-n8n) | [workflow.json](https://raw.githubusercontent.com/HackrLife/Automations/main/receipts-tracker/workflow.json) |
| [Page Watch](page-watch/) | Every morning, compares web pages with the copies it saved the day before and emails you a short note about what changed. | Schedule Trigger, HTTP Request, Data table, Code, Filter, Basic LLM Chain, Google Gemini, Gmail | 1.0.0 | [Lesson](page-watch/learn.md) | [Tutorial](https://www.hackrlife.com/p/competitor-page-watch-openai-n8n) | [workflow.json](https://raw.githubusercontent.com/HackrLife/Automations/main/page-watch/workflow.json) |
| [Calendar Day Plan](calendar-day-plan/) | Every weekday at 7 in the morning, reads today's Google Calendar and emails you a short list in time order. | Schedule Trigger, Google Calendar, Code, Gmail | 1.0.0 | [Lesson](calendar-day-plan/learn.md) | [Tutorial](https://www.hackrlife.com/p/google-calendar-day-plan-email-n8n) | [workflow.json](https://raw.githubusercontent.com/HackrLife/Automations/main/calendar-day-plan/workflow.json) |
| [Contact Form](contact-form/) | Tidies every message from your contact form, saves it in one Google Sheet and emails you, so that Reply goes straight to the sender. | n8n Form, Edit Fields, Google Sheets, Gmail | 1.0.0 | [Lesson](contact-form/learn.md) | [Tutorial](https://www.hackrlife.com/p/contact-form-google-sheets-email-n8n) | [workflow.json](https://raw.githubusercontent.com/HackrLife/Automations/main/contact-form/workflow.json) |
| [Reading Digest](reading-digest/) | Every morning, reads a website's feed, writes one plain sentence about each of the five newest posts and emails you the list. | Schedule Trigger, RSS Read, Limit, Code, Basic LLM Chain, Google Gemini, Gmail | 1.0.0 | [Lesson](reading-digest/learn.md) | [Tutorial](https://www.hackrlife.com/p/rss-ai-email-digest-n8n) | [workflow.json](https://raw.githubusercontent.com/HackrLife/Automations/main/reading-digest/workflow.json) |
| [News Tracker](news-tracker/) | Reads Google News on any topic twice a day, scores the mood with AI and posts an alert to Slack when it turns. | Schedule Trigger, HTTP Request, Code, Basic LLM Chain, Google Gemini, If, Slack | 1.2.0 | [Lesson](news-tracker/learn.md) | [Tutorial](https://www.hackrlife.com/p/news-tracker-n8n) | [workflow.json](https://raw.githubusercontent.com/HackrLife/Automations/main/news-tracker/workflow.json) |
<!-- automations:end -->

## Import one into n8n

1. Open the automation's folder and download `workflow.json`, or copy its contents.
2. In n8n, open a blank workflow and paste the JSON onto the canvas, or use **Import from File**.
3. Pick your own credentials in the nodes that ask for them. None are included in the files.
4. Change the settings the folder's README lists, run it once by hand, then switch it on.

## Download feed

Every automation is listed in a feed that updates itself whenever a workflow changes, with a direct download link to each file:

- JSON: [`feed.json`](https://raw.githubusercontent.com/HackrLife/Automations/main/feed.json)
- RSS: [`feed.xml`](https://raw.githubusercontent.com/HackrLife/Automations/main/feed.xml)

## How this repo is organised

```
<automation-id>/        one folder per automation, named by its id
  workflow.json         the n8n workflow, ready to import, with no credentials
  automation.json       name, summary, version, apps, credentials, tutorial link
  README.md             what it does, setup, settings to change, test result
  learn.md, learn.ipynb the beginner lesson, done in Colab
  lesson.md             a deeper lesson, where there is one
  run.ipynb             a notebook where you only fill in boxes
  free-workflow.json    a free n8n version that needs no logins
  notebook.ipynb        the same automation in Python
  exercise/             a task with solutions in n8n and Python
foundations/            ten chapters and a final test: data, Python and n8n
COURSE.md               the course home page
FORMAT.md               the format every lesson follows
scripts/
  build-feed.mjs        builds feed.json, feed.xml and the table above
  build_notebooks.py    builds the notebooks from the chapters
  sync_lesson.py        copies the real code into a lesson
  check_module.py       checks a lesson folder and runs its code
.github/workflows/
  feed.yml              runs the build on every push that changes an automation
```

GitHub is the source of truth. A workflow is built and tested in n8n, exported here without credentials, and the copy on my n8n keeps the same name as `workflow_name` in `automation.json`.

## Adding an automation

1. Build and test it in n8n on live data. Name it in plain English after what it does.
2. Export it, remove the credentials, and save it as `<automation-id>/workflow.json`.
3. Add `automation.json` and a `README.md` in the same folder.
4. Push. The workflow rebuilds the feed and this table.

To change one, raise `version` in its `automation.json` along with the new `workflow.json`.

## Rules

- The id is the folder name and never changes once the automation is published.
- No credentials, keys, personal names or private data in any file.
- Every automation is general: the example in its README is the worked case, not the only use.

## Support

Found a problem or want an automation? [Open an issue](https://github.com/HackrLife/Automations/issues) and name the automation in the title.

## About this work

Built by Dev Das as a personal project, on my own time and equipment. It is not connected to or endorsed by any employer. Demos run on synthetic or sample data. No real customer or company data is used.

## License

MIT © Dev Das
