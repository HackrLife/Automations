# Automations

Every n8n automation I build for HackrLife, one folder per automation. They are free, tested on live data before they go up, and built around a use case rather than one subject, so you can point each one at your own problem by changing a few fields.

Each automation also runs on my own n8n under the same name, and has a full step-by-step tutorial on [hackrlife.com](https://www.hackrlife.com).

## Automations

<!-- automations:start -->
| Automation | What it does | Apps | Version | Tutorial | Download |
| --- | --- | --- | --- | --- | --- |
| [News Tracker](news-tracker/) | Reads Google News on any topic twice a day, scores the mood with AI and posts an alert to Slack when it turns. | Schedule Trigger, HTTP Request, Code, Basic LLM Chain, OpenAI, If, Slack | 1.0.0 | [Tutorial](https://www.hackrlife.com/p/news-tracker-n8n) | [workflow.json](https://raw.githubusercontent.com/HackrLife/Automations/main/news-tracker/workflow.json) |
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
scripts/
  build-feed.mjs        builds feed.json, feed.xml and the table above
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
