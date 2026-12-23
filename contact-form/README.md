# Contact Form

Gives you a contact form with its own web address. Each message is tidied, added to one Google Sheet and emailed to you. When you press Reply, your answer goes to the person who wrote.

- **Learn it:** [the beginner lesson](learn.md), or [do it in Colab](https://colab.research.google.com/github/HackrLife/Automations/blob/main/contact-form/learn.ipynb)
- **Run it free, without code:** [notebook](https://colab.research.google.com/github/HackrLife/Automations/blob/main/contact-form/run.ipynb) or [`free-workflow.json`](free-workflow.json) for n8n
- **Download the full version:** [`workflow.json`](https://raw.githubusercontent.com/HackrLife/Automations/main/contact-form/workflow.json)
- **Full tutorial:** [Save contact form replies to Google Sheets and get an email alert](https://www.hackrlife.com/p/contact-form-google-sheets-email-n8n)

## How the full version works

| # | Node | Type | What it does |
| --- | --- | --- | --- |
| 1 | Contact Form | n8n Form Trigger | Shows the form and starts a run each time somebody sends it |
| 2 | Tidy Up Form Reply | Edit Fields | Removes extra spaces, makes the email small letters, fills an empty company with "Not given" |
| 3 | Save Reply to Google Sheets | Google Sheets | Adds one row |
| 4 | Email Me About the New Reply | Gmail | Emails you, with Reply set to the sender |

Steps 3 and 4 run side by side. If one has a problem, the other still happens.

## Set it up

1. Make a Google Sheet with these labels in row 1: `Submitted at`, `Name`, `Email`, `Company`, `Message`.
2. Import `workflow.json` into a blank n8n workflow.
3. In **Save Reply to Google Sheets**, pick your login, your spreadsheet and its tab.
4. In **Email Me About the New Reply**, pick your Gmail login and change `you@example.com` to your address.
5. In **Tidy Up Form Reply**, change `Australia/Sydney` to your time zone.
6. Send yourself a test message, then switch the workflow on and share the form's Production URL.

## Free version and full version

| | Free | Full |
| --- | --- | --- |
| Logins | None | Google Sheets and Gmail |
| Real form | Yes | Yes |
| Keeps the messages | Shows them in the run | In a Google Sheet |
| Tells you | Shows the note in the run | By email |
| Skips the same message sent twice | Only inside one run | No |
| Practice messages | Yes | No |

Neither version can tell whether an email address works, or whether a message is an advert.
