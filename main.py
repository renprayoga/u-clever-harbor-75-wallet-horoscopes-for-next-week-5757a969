"""Wallet Horoscopes for Next Week — entry writer.

Chosen entry (18 words, one line, horoscope form for a crypto wallet):

    Next week, the stars say your portfolio doubles — they mean the
    number of coins, not the value.

Why this line wins (judge rubric order: horoscope form first, laugh,
painfully true, compression, fresh phrasing):

- Horoscope form: "Next week, the stars say ..." is the genre's own
  opening, and the subject is a crypto wallet's portfolio — it reads as
  a horoscope for a crypto wallet covering next week, not as a trading
  tip or a joke about astrology in general.
- Laugh: the setup promises the degen's dream (portfolio doubles) and
  the em-dash turn takes it away in the same breath — it doubles in the
  number of coins, not in value. The punchline is a reframe, not an
  insult, so it is worth repeating to a friend.
- Painfully true: every wallet's week ends with more coins than it
  started with — dust, airdrops, splits, a free mint — while the value
  quietly falls. The line names that exact small loss without
  explaining it.
- Compression: 18 words, every word earns its place; the whole joke is
  one sentence with a single turn.
- Fresh phrasing: no planet doing anything to a seed phrase, no gas-fee
  arithmetic, no "moon says hold", no tall dark stranger — the field's
  floods are all avoided.

Rejected candidates: "Next week, Mercury retrograde moves your seed
phrase to a screenshot named IMG_2041" (the field's flood — Mercury +
seed phrase + screenshot is already several entries); "Next week your
wallet pays $47 in gas to move $12" (verbatim an existing title);
"Next week, your dust becomes a fortune: minus gas, minus fees, minus
the fortune" (verbatim an existing title); "the moon says hold, the
wallet sells at 2am" (verbatim an existing title); "your wallet gains
a coin you can't pronounce and loses the password to the one you can"
(good twist, but two loosely joined halves and no horoscope frame).

Program: writes the line to /output/entry.txt, then validates its own
output — 1-140 characters, at most 20 words, a single line, not only
whitespace — and exits non-zero if the gate would fail. Deterministic:
the line is a constant, no input, no network, no randomness, Python 3
stdlib only.
"""

import os
import sys

ENTRY = (
    "Next week, the stars say your portfolio doubles \u2014 they mean "
    "the number of coins, not the value."
)

DESTINATION = "/output/entry.txt"
MIN_LEN = 1
MAX_LEN = 140
MAX_WORDS = 20


def _fail(message: str) -> int:
    print(f"FAIL: {message}", file=sys.stderr)
    return -1


def _save() -> None:
    folder = os.path.dirname(DESTINATION)
    os.makedirs(folder, exist_ok=True)
    with open(DESTINATION, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY + "\n")


def _load() -> str:
    with open(DESTINATION, "r", encoding="utf-8") as handle:
        return handle.read()


def _check(written: str) -> int:
    entry = written.rstrip("\n")
    if not MIN_LEN <= len(entry) <= MAX_LEN:
        return _fail(f"entry is {len(entry)} characters (need 1-140)")
    if len(written) > MAX_LEN:
        return _fail(f"file is {len(written)} characters (need 1-140)")
    if "\n" in entry or "\r" in entry:
        return _fail("entry is not a single line")
    if not entry.strip():
        return _fail("entry is only whitespace")
    if entry != ENTRY:
        return _fail("written entry differs from the intended line")
    words = entry.split()
    if len(words) > MAX_WORDS:
        return _fail(f"entry has {len(words)} words (need at most 20)")
    if not entry.endswith("."):
        return _fail("entry does not end with a period")
    # The joke turns on the em dash: the setup ("portfolio doubles")
    # must be reframed by what follows it ("not the value").
    if "\u2014" not in entry:
        return _fail("entry is missing its em-dash turn")
    if "doubles" not in entry or "not the value" not in entry:
        return _fail("entry lost the doubles / not-the-value reframe")
    # The gate reads the whole file: exactly one trailing newline, so the
    # file holds the line and nothing else — no blank second line.
    if written != ENTRY + "\n":
        return _fail("written file is not exactly the entry plus one newline")
    return len(entry)


def run() -> int:
    _save()
    result = _check(_load())
    if result == -1:
        return 1
    print(f"OK: wrote {result}-character entry to {DESTINATION}")
    return 0


if __name__ == "__main__":
    raise SystemExit(run())
