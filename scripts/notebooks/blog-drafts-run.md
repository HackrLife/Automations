# Turn my writing into three drafts

The fill-in-the-boxes version of the [writing lesson](https://github.com/HackrLife/Automations/blob/main/blog-drafts/learn.md). **You don't need to read or change any code.**

1. Choose **Runtime**, then **Run all** to see it work on a made-up post.
2. Change the boxes to use your own writing, and run it again.

The first time, Colab warns that the notebook was not written by Google. It says this about every notebook opened from GitHub. Click **Run anyway** if you are happy to go on. You can read the code first with **Show code**.

**It is free.** It doesn't use AI. It only moves your own sentences around, and it doesn't post anything for you.

```python form Your writing
writing_from = "Made-up post"  #@param ["Made-up post", "What I type here"]
#@markdown Only for **What I type here**:
title = "My first post"  #@param {type:"string"}
text = "Paste your own writing here. It can have many sentences. Do you like it?"  #@param {type:"string"}
link = "https://example.com/my-post"  #@param {type:"string"}
#@markdown How long can each one be?
short_post_words = 20  #@param {type:"slider", min:5, max:60, step:1}
thread_words = 12  #@param {type:"slider", min:5, max:60, step:1}
```

```python form Make my drafts
# insert: split_sentences, count_words, pack, write_short, write_thread, write_email


PRACTICE = """{{practice}}"""

if writing_from == "Made-up post":
    title, text = PRACTICE.strip().split("\n")
    link = "https://example.com/bread"

sentences = split_sentences(" ".join(text.split()))
thread = write_thread(sentences, thread_words)
print("SHORT POST\n" + write_short(sentences, link, short_post_words))
print("\nTHREAD\n" + "\n".join(thread))
print("\nEMAIL\n" + write_email(title, sentences, link))
print()
for sentence in sentences:
    if count_words(sentence) > min(thread_words, short_post_words):
        print(f"✋ This sentence is longer than your limit. Make it shorter, or cut it in two: {sentence}")
print("Read all three before you post them.")
```
