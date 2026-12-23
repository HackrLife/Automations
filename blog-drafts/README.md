# Blog Drafts

Turns one blog post into a LinkedIn post, an X post, an X thread and a newsletter blurb for you to check. It never posts anything.

- **Learn it:** [the beginner lesson](learn.md), or [do it in Colab](https://colab.research.google.com/github/HackrLife/Automations/blob/main/blog-drafts/learn.ipynb)
- **Run it free, without code:** [notebook](https://colab.research.google.com/github/HackrLife/Automations/blob/main/blog-drafts/run.ipynb) or [`free-workflow.json`](free-workflow.json) for n8n
- **Download the full version:** [`workflow.json`](https://raw.githubusercontent.com/HackrLife/Automations/main/blog-drafts/workflow.json)
- **Full tutorial:** [Turn a blog post into LinkedIn and X drafts](https://www.hackrlife.com/p/blog-post-to-social-drafts-n8n)

## How the full version works

| # | Node | Type | What it does |
| --- | --- | --- | --- |
| 1 | Blog Post Form | Form | Asks for a link, or the text, and who reads it |
| 2 | Was Text Pasted? | IF | Uses your text if you pasted it |
| 3 | Fetch Blog Post Page | HTTP Request | Reads the page if you gave a link |
| 4 | Clean Post Text | Code | Takes away the page's menus and code |
| 5 | Enough Text To Work With? | IF | Stops if there are fewer than 150 words |
| 6 | Write Social Post Drafts | Basic LLM Chain, Google Gemini | Writes the four drafts |
| 7 | Check Lengths And Tidy Drafts | Code | Shortens any X post over 280 characters and tells you |
| 8 | Save Drafts To Data Table | Data table | Keeps a copy in n8n |
| 9 | Show Drafts On Screen | Form | Shows you the drafts |
| 10 | Show What Went Wrong | Form | Tells you if the page could not be read |

## Set it up

1. In n8n, make a data table called `social_drafts` with seven text columns: `post_title`, `source`, `linkedin`, `x_post`, `x_thread`, `newsletter_blurb` and `warnings`.
2. Import `workflow.json` into a blank n8n workflow.
3. Pick your Google Gemini login on the **Gemini Chat Model** box.
4. In step 8, pick your `social_drafts` table from the list.
5. Run it and fill in the form.

AI can write something that you never said. Read each draft next to your own post before you use it.

## Tested

The free version was run in n8n and gives the same drafts as the Python script.

The published version used Mistral. This file uses Google Gemini. Steps 2, 4, 5, 6 and 7 were run with Gemini on a made-up bakery post on 23 December 2026. The form, the page reader and the table were not run again.
