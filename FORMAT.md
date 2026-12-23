# How the course is built

Two kinds of chapter, each with a fixed shape. The checks at the bottom enforce it.

## Who it is for

Someone with no experience of Python, n8n or data. Teach just enough for them to run a data pipeline, and leave the rest out. If a learner only needs to recognise something, say so and don't make them write it.

## Every chapter has four parts

1. **Theory:** the idea, in plain words, with an example
2. **Practice:** something to do now, with the answers
3. **Test:** questions to answer before opening the solution
4. **Practice work:** a bigger task, a solution, and a line that says what good looks like

## Foundation chapters

They live in `foundations/`, numbered in reading order, with these headings: Copy these three first, Theory, Practice, Test yourself, Practice work.

**Copy these three first** comes before any explanation:

- Three complete examples with identical steps in the same order: an order, an expense and a booking. None may be shorter or vaguer than the others.
- "What was the same each time?", so that the learner sees the pattern before it has a name.
- Example 4, a library book, with gaps to fill and an answer to open.

The theory that follows uses the same three stories for every new idea. The learner's own table, begun in chapter 1, is the practice work in each chapter. A chapter with Python in it is also built as a notebook that marks the answers.

Write for someone who has never coded:

- Plain words and short sentences. If a ten-year-old would ask what a word means, explain it or use another.
- One new idea at a time, and use it before adding another.
- Show the code, then its real output, then say it aloud in words.
- Give three examples of each new idea, using the order, the expense and the booking.
- Say what goes wrong and how to read the error.

## Use cases

One folder each. News Tracker is the model.

```
<automation-id>/
  learn.md, learn.ipynb      the lesson, done in Colab. This is what the course links to
  run.ipynb                  swap-and-run notebook: boxes to fill in, code hidden, free by default
  free-workflow.json         n8n version that runs as soon as it is pasted: no logins, no AI
  workflow.json              the full n8n version, without credentials
  <automation_id>.py         the Python as a script
  sample/                    synthetic practice data
  automation.json, README.md quick reference and version
```

`learn.md` has these sections, in this order. Under each heading, one line in italics says what the step is in everyday words.

1. **The story:** a person, a problem and what it costs them, in a few short sentences
2. **Copy these three first:** three worked examples done by hand, what was the same, and a fourth with gaps
3. **What do we want to know?** The five questions from chapter 4 and one sentence
4. **Build the data:** made-up data with answers the learner has already worked out by hand
5. **Set it up:** tools and settings
6. **Write the commands:** small steps. Each has three examples and a "Now you try" that is marked
7. **Run it:** the whole thing, then real data, then where it goes wrong
8. **Wire up the boxes:** the free n8n file, and a table that matches each box to a step they know
9. **Practice**, **Test yourself**, and **Practice work:** one to build for somebody they know

**The explaining is simple. The examples are realistic.** Use the data that a real small business has: invoice numbers, tax lines, mixed date styles, missing fields, odd amounts. Invent the names, but keep the mess. Include the problems that happen in real life, and at least one full-size file, such as a whole month, as well as the small examples done by hand.

Write it so that a child could follow it out loud. Compare each hard idea to something at home. Anything the learner can't be expected to write is given to them as a tool, with a note on what it does.

`lesson.md` is optional. It holds the full script, every node and the AI version, for people who want to go deeper.

## Rules

- The free version needs no keys, no logins and no AI. Test it against the full version and report the difference honestly.
- Python and n8n give the same result on the same input.
- Where a step needs a model, use Gemini.
- Practice data is synthetic and says so.
- Claims about time, cost or results come from a test. Leave out anything untested.
- Point out weaknesses. A learner should know where a build falls short.
- No keys, personal details or unfinished notes in any file.

## Never paste code into a chapter by hand

Put a marker where it belongs and let the scripts copy it from the real files.

```
pip install nbformat nbclient ipykernel
python scripts/build_notebooks.py               build the notebooks and lessons and fill in example output
python scripts/sync_lesson.py news-tracker      copy the real code into a use case
python scripts/build_notebooks.py --check       check the foundations
python scripts/check_module.py news-tracker     check a use case
```

The checks run every example, notebook and script. They also confirm that each solution is marked right and each unanswered question is marked wrong. The markers are explained at the top of each script.
