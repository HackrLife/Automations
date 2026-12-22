"""News Tracker: check the news on any topic, score it with AI and post to Slack.

The Python twin of workflow.json. Needs Python 3.9 or later and nothing else.

  python news_tracker.py            practice run on the sample files, no accounts needed
  python news_tracker.py --free     real news, scored by counting words, printed here. No accounts, no cost
  python news_tracker.py --live     real news, a real model and a real Slack message

A live run reads two environment variables: GEMINI_API_KEY and SLACK_WEBHOOK_URL.
"""
import json
import math
import os
import re
import sys
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from pathlib import Path

HERE = Path(__file__).resolve().parent if "__file__" in globals() else Path.cwd()

SETTINGS = {
    "topic": "memory and storage chips",
    "search_queries": "NAND flash pricing 2026, SSD supply shortage, memory supercycle, AI storage demand",
    "companies": "SNDK, MU, WDC, STX, POET",
}
MODEL = "gemini-3.5-flash-lite"
ALERT_AT = 7
MAX_HEADLINES = 25
UP_WORDS = "rise, rises, rising, rose, gain, gains, growth, grow, grows, surge, surges, soar, soars, jump, jumps, strong, stronger, record, boost, boosts, lift, lifts, raise, raises, expand, expands, tight, shortage, demand, supercycle, upbeat, win, wins"
DOWN_WORDS = "fall, falls, falling, fell, drop, drops, decline, declines, slump, slumps, plunge, plunges, weak, weaker, soften, cut, cuts, loss, losses, glut, oversupply, slow, slows, slowdown, delay, delays, delayed, warn, warns, crash, downturn, correction"


def build_feed_url(search_queries):
    terms = [t.strip() for t in search_queries.split(",") if t.strip()]
    query = " OR ".join(f"({t})" for t in terms)
    params = {"q": query, "hl": "en-US", "gl": "US", "ceid": "US:en"}
    return "https://news.google.com/rss/search?" + urllib.parse.urlencode(params)


def fetch_feed(url):
    request = urllib.request.Request(url, headers={"User-Agent": "news-tracker/1.0"})
    with urllib.request.urlopen(request, timeout=20) as response:
        return response.read().decode("utf-8")


def pull_headlines(feed_xml, limit=MAX_HEADLINES):
    lines = []
    for number, item in enumerate(ET.fromstring(feed_xml).findall("./channel/item")[:limit], 1):
        title = (item.findtext("title") or "").strip()
        date = (item.findtext("pubDate") or "").strip()[5:16]
        lines.append(f"{number}. {title}" + (f" ({date})" if date else ""))
    return lines


def build_prompt(topic, headlines):
    instructions = (
        f"You are an analyst who covers {topic}. Analyze these headlines for: "
        "1) Pricing trends (bullish/bearish), 2) Supply-demand signals, "
        "3) Key company moves, 4) Investment implications. Return a brief JSON summary "
        "with 'sentiment' (1-10), 'key_signal', and 'action_item'."
    )
    question = f"Analyze these headlines about {topic}:\n\n" + "\n".join(headlines)
    return instructions, question


def ask_model(instructions, question, api_key, model=MODEL):
    schema = {
        "type": "object",
        "properties": {
            "sentiment": {"type": "number"},
            "key_signal": {"type": "string"},
            "action_item": {"type": "string"},
        },
        "required": ["sentiment", "key_signal", "action_item"],
    }
    body = {
        "model": model,
        "system_instruction": instructions,
        "input": question,
        "store": False,
        "response_format": {"type": "text", "mime_type": "application/json", "schema": schema},
    }
    request = urllib.request.Request(
        "https://generativelanguage.googleapis.com/v1beta/interactions",
        data=json.dumps(body).encode("utf-8"),
        headers={"x-goog-api-key": api_key, "Content-Type": "application/json"},
    )
    with urllib.request.urlopen(request, timeout=60) as response:
        return answer_text(json.load(response))


def answer_text(response):
    for step in response["steps"]:
        if step["type"] == "model_output":
            return "".join(part.get("text", "") for part in step["content"])
    raise RuntimeError("The model sent no answer")


def read_reply(reply_text):
    reply = json.loads(reply_text)
    score = float(reply["sentiment"])
    if not 1 <= score <= 10:
        raise ValueError(f"The model returned a score of {score}, outside 1 to 10")
    return {
        "sentiment": int(score) if score.is_integer() else score,
        "key_signal": str(reply["key_signal"]),
        "action_item": str(reply["action_item"]),
    }


def score_by_words(headlines, up_words=UP_WORDS, down_words=DOWN_WORDS):
    up = {word.strip().lower() for word in up_words.split(",") if word.strip()}
    down = {word.strip().lower() for word in down_words.split(",") if word.strip()}
    good = bad = 0
    for headline in headlines:
        words = re.findall(r"[a-z]+", headline.lower())
        lean = sum(word in up for word in words) - sum(word in down for word in words)
        if lean > 0:
            good = good + 1
        elif lean < 0:
            bad = bad + 1
    score = 5.5 if good + bad == 0 else 5.5 + 4.5 * (good - bad) / (good + bad)
    score = math.floor(score * 10 + 0.5) / 10
    return {
        "sentiment": int(score) if score.is_integer() else score,
        "key_signal": f"{good} headlines lean up, {bad} lean down, {len(headlines) - good - bad} neutral",
        "action_item": "Read the headlines before you act on this",
    }


def write_message(result, settings, alert_at=ALERT_AT):
    if result["sentiment"] >= alert_at:
        return (
            f"📈 *News alert: {settings['topic']}*\n\n"
            f"Sentiment: {result['sentiment']}/10\n"
            f"Key Signal: {result['key_signal']}\n"
            f"Action: {result['action_item']}\n\n"
            f"Companies: {settings['companies']}"
        )
    return (
        f"📊 *No major movement: {settings['topic']}*\n"
        f"Sentiment: {result['sentiment']}/10\n"
        f"Key Signal: {result['key_signal']}"
    )


def post_to_slack(text, webhook_url):
    request = urllib.request.Request(
        webhook_url,
        data=json.dumps({"text": text}).encode("utf-8"),
        headers={"Content-Type": "application/json"},
    )
    with urllib.request.urlopen(request, timeout=20) as response:
        return response.status


def run(live=False, free=False, settings=SETTINGS, sample_reply="alert"):
    if live:
        api_key, webhook = os.environ["GEMINI_API_KEY"], os.environ["SLACK_WEBHOOK_URL"]
    if live or free:
        feed = fetch_feed(build_feed_url(settings["search_queries"]))
    else:
        feed = (HERE / "sample" / "feed.xml").read_text(encoding="utf-8")
    headlines = pull_headlines(feed)
    if not headlines:
        raise RuntimeError("The feed has no headlines. Try broader search terms.")
    if free:
        result = score_by_words(headlines)
    elif live:
        result = read_reply(ask_model(*build_prompt(settings["topic"], headlines), api_key))
    else:
        replies = json.loads((HERE / "sample" / "model_replies.json").read_text(encoding="utf-8"))
        result = read_reply(json.dumps(replies[sample_reply]))
    message = write_message(result, settings)
    if live:
        post_to_slack(message, webhook)
    return message


if __name__ == "__main__":
    print(run(live="--live" in sys.argv, free="--free" in sys.argv))
