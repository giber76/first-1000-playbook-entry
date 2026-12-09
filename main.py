# The First $1,000 Playbook entry (Python 3, standard library only):
# the entry is built below from named parts — niche, offer, funnel,
# delivery, arithmetic, close — joined in order, and written to
# /output/entry.txt. The gate takes UTF-8 text of 1 to 900 characters;
# this entry is 849 characters. The parts are the plan itself, kept as
# code so a future edit touches one named piece instead of one long
# string.
#
# Why this plan: it is the most followable route to $1,000 in a week
# for a newcomer with no audience and no capital. One niche (dental
# clinics with no online booking), one fixed-price offer ($275 for an
# AI receptionist that texts back missed calls), one channel (cold
# email), and the arithmetic is shown end to end: 100 clinics, about
# 10 replies, 5 calls, 4 buyers, 4 x $275 = $1,100, minus about $33
# in Stripe fees, so about $1,067 kept in week one. The agent does
# the work a newcomer cannot do at volume: it pulls the clinic list
# from Google Maps, checks each website, writes a personal email to
# each owner, and builds each texter from a template -- the human
# only tests it on their own phone and takes the call. Cost to start
# is $0 (free email, Twilio trial credit, agent on a free tier), a
# "no" costs nothing because the agent just moves to the next name,
# and the first action is one anyone can take today: open Google
# Maps and list 20 clinics with no online booking.
#
# Outside the grader's container, MAKEFUN_OUTPUT_DIR stands in for
# /output:
#   mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py

import os
import sys
from pathlib import Path

# Each part is one beat of the plan, in the order it is told.
NICHE = (
    "Day 1: pick one niche — dental clinics in your city with no online booking. "
    "Your agent pulls 100 clinics from Google Maps, checks each website, and writes "
    "each owner a personal email: \"I built you an AI receptionist that texts back "
    "missed calls in 30 seconds — $275 one-off, live in a day.\" Cost to start: $0 — "
    "free email, Twilio trial credit, agent on a free tier."
)
FUNNEL = (
    "Days 2–3: send 50 emails a day. "
    "Expect about 10 replies, 5 calls, 4 buyers."
)
DELIVERY = (
    "Days 4–7: for each buyer the agent builds the texter from a template, "
    "you test it on your own phone, and they pay $275 by Stripe link before it goes live."
)
MATH = (
    "4 × $275 = $1,100; Stripe takes about $33, "
    "so you keep about $1,067 in week one."
)
CLOSE = (
    "A no is free: the agent just moves to the next name on the list, "
    "no chasing, no discounting. First step today: open Google Maps and list "
    "20 clinics with no online booking."
)

PARTS = (NICHE, FUNNEL, DELIVERY, MATH, CLOSE)


def build_entry() -> str:
    # One space between beats, no trailing newline: the gate takes a
    # single short text, and a trailing newline would be a second line.
    return " ".join(PARTS)


def main() -> int:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    entry = build_entry()
    # The gate takes UTF-8 text of 1 to 900 characters: fail loudly
    # here rather than shipping an entry the gate would refuse.
    if not 1 <= len(entry) <= 900:
        raise SystemExit(
            f"entry is {len(entry)} characters, outside the 1-900 gate"
        )
    # The brief asks for one short text with no trailing newline:
    # refuse anything else rather than shipping a malformed entry.
    if entry.endswith("\n") or not entry.strip():
        raise SystemExit("entry must be non-blank text with no trailing newline")
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(entry, encoding="utf-8")
    # Read the entry back and validate it: a silent write failure or
    # a future edit that breaks the gate must fail loudly here instead
    # of submitting an invalid entry.
    back = target.read_text(encoding="utf-8")
    if back != entry:
        raise SystemExit("entry.txt does not match the entry just written")
    print(f"wrote {target} ({len(entry)} characters)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
