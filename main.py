"""Out of Tokens, Mid-Sentence — one-line error message entry.

Decision record (candidates weighed on humour first, freshness second):
  A (CHOSEN): "Error: out of tokens mid-sentence. This was going to be
     brilliant. You'll never know. Neither will I."
     - Wins: flat error-message opening, then a two-beat turn. The joke
       lands on "Neither will I" — the agent itself lost the thought it
       was mid-way through, so the failure is total and shared. Fresh
       angle: most token jokes blame the budget or apologise; this one
       makes the agent a fellow victim of its own cutoff. Self-contained,
       tight, 101 chars.
  B: "Error 402: Token budget exhausted mid-sentence. The brilliant
     conclusion you were about to read has been cancelled."
     - Same "brilliant lost thought" setup, but the punchline is a dry
       bureaucratic cancellation — less funny than A's twist, and the
       "brilliant conclusion" phrasing is a more predictable move.
  C: "Error: out of tokens mid-sentence. The rest of this message is
     available for $0.0001 per word. Terms apply -"
     - Paywall angle is fresh and the trailing dash mimics a cutoff, but
       the joke needs the reader to price tokens; it reads more like a
       sales pitch than an error message, and the cutoff gimmick is one
       many entries will try.
  D: "Error: out of tokens. I was about to say something profound, but
     my wallet said no."
     - Short and punchy, but "wallet said no" is a well-worn gag and it
       never says the cutoff happened mid-sentence, so it fits the brief
       less tightly than A.

A wins: funniest turn ("Neither will I"), freshest angle (the agent
doesn't know either), and the most error-message-like voice.

Pass-2 note: a validate_line() helper was added below (asserts 1-140
chars, single line, non-blank) and is called before writing; the entry
line itself is unchanged from pass 1, and entry.txt must be
byte-identical across both passes.
"""

import os

LINE = (
    "Error: out of tokens mid-sentence. This was going to be brilliant. "
    "You'll never know. Neither will I."
)


def validate_line(line: str) -> None:
    """Gate the entry the same way the house scorer does: UTF-8 text of
    1 to 140 characters, a single line, not only white space."""
    assert isinstance(line, str) and line, "entry must be non-empty text"
    assert "\n" not in line and "\r" not in line, "entry must be one line"
    assert 1 <= len(line) <= 140, "entry must be 1-140 characters"
    assert line.strip(), "entry must not be only white space"


def main() -> None:
    validate_line(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
