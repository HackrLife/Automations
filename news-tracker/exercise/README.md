# Exercise: warn me when the news turns bad

[Back to the lesson](../lesson.md)

A score of 2 currently gets the "No major movement" update, which is the wrong message on the worst day of the month.

## The task

Add a third route, so that:

| Score | Message |
| --- | --- |
| 7 or higher | The alert, as now |
| 3 or lower | A new warning that starts with 📉 and includes the suggested action |
| Anything between | The quiet update, as now |

Do it in n8n, in Python, or in both.

## Hints

- **n8n:** the false output of the first If node can lead to another If node.
- **Python:** only `write_message` needs to change. Copy it into a new cell and add a branch.
- To test without waiting for bad news, use the `"warning"` reply in [`sample/model_replies.json`](../sample/model_replies.json). In n8n, pin that reply on the AI node, wrapped in an `output` field.

## Check your work

Test five scores: 8, 7, 5, 3 and 2. You should get alert, alert, update, warning and warning. The 7 and the 3 matter most, because mistakes tend to sit exactly on the boundary.

## Solutions

- **n8n:** [`solution/workflow.json`](solution/workflow.json)
- **Python:** [`solution/solution.ipynb`](solution/solution.ipynb)

## Going further

Save each score with its date, and warn only when the mood falls by three points or more since the last run.
