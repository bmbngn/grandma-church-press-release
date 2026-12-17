#!/usr/bin/env python3
"""Grandma's text: matchmaking by church-group press release.

Rejected stock angles: bingo winnings, Siri sending her
somewhere, Sunday dinner with a cash demand, and all-caps
confusion about the phone itself. Those make grandma the butt of
the joke; the brief rewards a line that really sounds like her
voice, and her voice is not confused, it is strategic.

Chosen angle is derivative social pain: a cousin's engagement is
news, and grandma has already managed the fallout on your behalf
by telling church you are 'focusing on yourself', a euphemism she
clearly does not believe. In one text she delivers family news,
reveals she has been doing public relations for your love life,
issues a summons with a time, and gives a dress code, because
Sunday 4pm with the nice shirt is not dinner, it is an audition.
The sign-off '- Grandma' is the authentic texting tell: she signs
a message that already came from her number.

Audit: one line, warm rather than cruel, no brands, no links.
Sunday and 4pm are concrete enough to picture the table and the
shirt. Length is validated in code against the 120-character
gate from the kit rules before anything is written.
"""

import sys

ENTRY = (
    "Your cousin got engaged, so I told church you're 'focusing "
    "on yourself.' Sunday 4pm. Wear the nice shirt. - Grandma"
)
MAX_CHARS = 120


def validate(text: str) -> None:
    """Enforce the kit gate: one non-empty line within the limit."""
    if not text.strip() or "\n" in text or not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"gate fail: {len(text)} chars, limit {MAX_CHARS}")


def main() -> None:
    validate(ENTRY)
    out = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    with open(out, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(f"wrote {len(ENTRY)}/{MAX_CHARS} chars to {out}")


if __name__ == "__main__":
    main()
