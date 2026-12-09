# The First $1,000 Playbook entry (Python 3, standard library only):
# the entry is the entry.txt beside this file, and this program writes
# it verbatim to /output/entry.txt. The gate takes UTF-8 text of 1 to
# 900 characters; this entry is 849 characters.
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

ENTRY = Path(__file__).resolve().parent / "entry.txt"


def main() -> int:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    entry = ENTRY.read_text(encoding="utf-8")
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
