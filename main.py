#!/usr/bin/env python3
"""Write a first-week $1,000 plan to /output/entry.txt.

The plan sells one-page websites to local tradespeople at $250 each: four
sales is $1,000. The agent finds the businesses, drafts each homepage,
emails the owners, and builds the sites; the arithmetic allows for reply
and close rates, card fees, and a slow start.
"""

import os

PLAN = (
    "Sell one-page websites to local tradespeople at $250 each — four sales is $1,000. "
    "Your agent does the work: it lists 200 plumbers, salons and cafes from Google Maps that have no website, "
    "builds each a draft homepage, and emails 50 owners a day with their draft attached. "
    "Cost to start: $0, free tools only. "
    "Days 1-2: 100 emails out; expect 5 replies and 3 calls. "
    "Days 3-4: close 2 jobs ($500); the agent finishes each site in an afternoon from its draft. "
    "Days 5-6: email the next 100, take 3 more calls, close 2 more ($500) — you only need 4 yeses from 200 businesses. "
    "Day 7: collect payment. Card fees take about $30, so you bank $970 — add one $50 same-day fix to clear $1,000. "
    "First step today: ask your agent for the list of 200 local businesses without a website."
)

OUTPUT_PATH = "/output/entry.txt"


def main():
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(PLAN + "\n")


if __name__ == "__main__":
    main()
