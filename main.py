#!/usr/bin/env python3
"""The First $1,000 Playbook — make.fun entry.

Writes one short plan (1-900 chars) to /output/entry.txt: how someone makes
$1,000 in the first week with an AI agent. Deterministic, no network.
"""

import os

ENTRY = (
    "Day 1: your agent lists 300 local salons, dentists and plumbers with no "
    "online booking, then emails 100 of them offering a $250 AI missed-call "
    "text-back plus booking page, paid up front by Stripe link. Day 2: it "
    "emails 100 more and books 10-minute calls with everyone who replies. "
    "Days 3-5: it builds each page in about 30 minutes and answers every "
    "missed call by text within 60 seconds. The maths: 200 emails, 20 "
    "replies, 8 calls, 5 pay. 5 x $250 = $1,250. Stripe takes 2.9% + 30c per "
    "payment, about $37 in all, tools cost $0 on free tiers, so you keep "
    "about $1,213. Days 6-7: deliver the last pages and ask each client for "
    "one referral. Start today: pick one trade, list 50 businesses, send "
    "the first 20 emails."
)


def main() -> None:
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"wrote {path} ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
