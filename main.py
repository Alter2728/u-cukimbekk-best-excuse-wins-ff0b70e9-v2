"""Best Excuse Wins entry.

The brief asks for a single sentence a colleague could actually say
out loud when a deadline slips. Stock excuses ("my dog ate it",
"the server was down") die early, so the line below leans on a
specific, slightly shameful truth: the work was done, the delay was
purely cosmetic honesty management. The laugh lives in that gap
between finishing and admitting.
"""

from pathlib import Path

# Drafts considered and set aside during judging: each one either
# blamed a tool, sounded like a template, or needed a second
# sentence to land. The kept line needs no setup at all.
REJECTED_DRAFTS = (
    "My laptop chose today to retire without notice.",
    "The file was ready, my courage was still compiling.",
    "I would have sent it, but the send button looked judgemental.",
)

EXCUSE = (
    "I finished it Tuesday, then spent three days making the "
    "apology sound less finished than the work."
)


def main() -> None:
    assert 1 <= len(EXCUSE) <= 140, len(EXCUSE)
    assert EXCUSE.strip() == EXCUSE and "\n" not in EXCUSE
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(EXCUSE, encoding="utf-8")
    print(EXCUSE)


if __name__ == "__main__":
    main()
