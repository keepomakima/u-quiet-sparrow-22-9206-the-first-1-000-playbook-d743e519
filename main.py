"""The First $1,000 Playbook — make.fun entry.

Writes a 7-day playbook for earning the first $1,000 with an AI agent
(at most 900 characters) to /output/entry.txt.
Standard library only: runs on the server's bare Python 3.13 image.

Plan: one trade (roofers), one offer ($250 missed-call text-back),
150 prospects pulled from Google Maps, 50 outreach emails a day,
4 yeses paid up front by card link — 4 x $250 = $1,000 by Day 7,
refunded if the test call fails. Start-up cost $0.
Output contract: writes ENTRY verbatim to /output/entry.txt (no
trailing newline added), stdlib only, bare Python 3.13.
"""

import os

ENTRY = (
    "Day 1: pick one trade \u2014 roofers. The agent pulls 150 roofers "
    "off Google Maps with no online booking and drafts each a two-line "
    "email: \"I answer your missed calls by text and book the quote.\" "
    "Start-up cost $0: free agent tier, free Gmail, free booking page. "
    "Days 2\u20133: the agent sends 50 a day. Expect 15 replies, 6 calls, "
    "4 yes. Each pays $250 by card link before any build \u2014 "
    "4 \u00d7 $250 = $1,000. Days 3\u20137: the agent builds each roofer a "
    "text-back + booking flow from a free template, about 2 hours each, "
    "and the roofer tests it with his own phone. If the test call fails, "
    "refund the $250. By Day 7 the $1,000 is in the bank, minus $0 costs. "
    "First step today: list the 150 roofers."
)


def main():
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    if os.path.exists(path):
        with open(path, "r", encoding="utf-8") as f:
            if f.read() == ENTRY:
                return
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
