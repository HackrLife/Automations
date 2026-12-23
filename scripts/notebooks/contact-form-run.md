# Sort your contact form messages

The fill-in-the-boxes version of the [contact form lesson](https://github.com/HackrLife/Automations/blob/main/contact-form/learn.md). **You don't need to read or change any code.**

1. Choose **Runtime**, then **Run all** to see it work on made-up messages.
2. Change the boxes to use your own, and run it again.

The first time, Colab warns that the notebook was not written by Google. It says this about every notebook opened from GitHub. Click **Run anyway** if you are happy to go on. You can read the code first with **Show code**.

**It is free.** It doesn't use AI, and your messages stay in your own Colab session. It writes the notes for you to read. It doesn't send any emails.

```python form Your messages
messages_from = "Made-up messages"  #@param ["Made-up messages", "One message I type here", "My own file"]
#@markdown Only for **One message I type here**:
name = "Tom"  #@param {type:"string"}
email = "tom@example.com"  #@param {type:"string"}
message = "Can you walk Biscuit on Monday?"  #@param {type:"string"}
#@markdown Only for **My own file**: save your list as a CSV file. Type the names of your three columns exactly as they are in the file.
name_column = "name"  #@param {type:"string"}
email_column = "email"  #@param {type:"string"}
message_column = "message"  #@param {type:"string"}
```

```python form Sort them
import csv
import io

# insert: save_file, tidy, can_reply, write_note, sort_messages


PRACTICE = """{{practice}}"""

if messages_from == "My own file":
    from google.colab import files
    text = next(iter(files.upload().values())).decode("utf-8-sig")
    rows = list(csv.DictReader(io.StringIO(text)))
    columns = {"name": name_column, "email": email_column, "message": message_column}
    missing = [column for column in columns.values() if not rows or column not in rows[0]]
    if missing:
        raise SystemExit(f"These columns are not in your file: {missing}. Check the names in the boxes above.")
    rows = [{label: row[column] or "" for label, column in columns.items()} for row in rows]
elif messages_from == "One message I type here":
    rows = [{"name": name, "email": email, "message": message}]
else:
    rows = list(csv.DictReader(io.StringIO(PRACTICE)))

book, to_check, repeats = sort_messages(rows)
print(f"{len(rows)} in, {len(book)} in the book, {len(to_check)} to check, {repeats} repeated\n")
for row in book:
    print("🔔", write_note(row))
for row in to_check:
    print("✋ Check this one:", row)
print()
save_file("book.csv", book)
save_file("to_check.csv", to_check)
print("To download your files, click the folder on the left.")
```
