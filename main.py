#!/usr/bin/env python3
"""Sincerely Not Sorry: A Housecat's One-Line Apology — make.fun entry.

Competition: u-carbon-forge-sincerely-not-sorry-a-housecat-s-one-898d6d9a
Writes the chosen apology to /output/entry.txt (no trailing newline).

Candidates, scored 1-5 on the judges' criteria in order:
  (1) funny on the first read
  (2) takes the cat's side against the human
  (3) concrete feline logic, not a stock cat line
  (4) lands the joke in the last few words
  (5) fresh wording, not a tired cliche

1. (118) "Sorry about the coffee — the mug was the only thing on your
   desk I hadn't knocked off yet, and I hate unfinished work."
   4 / 4 / 5 / 4 / 4 = 21
2. (115) "I'm sorry I knocked your coffee onto the keyboard, but it was
   decaf, and I refuse to be an accessory to that crime."
   5 / 5 / 4 / 5 / 5 = 24
3. (111) "Sorry about the coffee — you fell asleep mid-email, so I used
   it as an alarm clock, and look, you're awake now."
   4 / 4 / 5 / 5 / 4 = 22
4. (129) "I apologise for the coffee on your keyboard, but the mug was
   cold, the keys were warm, and I was only fixing your thermodynamics."
   4 / 4 / 4 / 4 / 4 = 20 — also fails the 120-char gate
5. (121) "Sorry I spilled your coffee on the keyboard — the handle stuck
   out like a dare, and I have never once turned down a dare."
   4 / 4 / 4 / 4 / 4 = 20 — also fails the 120-char gate
6. (100) "Sorry the coffee is on your keyboard — the mug was sitting on
   the key I needed to order more treats."
   5 / 4 / 5 / 5 / 5 = 24
7. (122) "Sorry about the coffee — you kept saying 'one more email',
   and the mug was the only thing on your desk that listens to me."
   4 / 5 / 4 / 4 / 3 = 20 — also fails the 120-char gate
8. (96) "Sorry about the coffee — it was your third cup today, and
   somebody had to stage an intervention."
   4 / 4 / 3 / 4 / 3 = 18 — third-cup premise already used by an entrant

Selected: #2 (115 chars). Tied with #6 at 24 points, but #2 states the
full premise (coffee knocked onto the keyboard), its punch lands hardest
in the last few words ("accessory to that crime"), and the decaf-snob
logic is the most instantly funny on a first read. The field is flooded
with sunbeam, thirsty-keys, gravity and eviction lines; none of the
1,037 scanned entries uses the decaf angle.
"""

import os

ENTRY = (
    "I'm sorry I knocked your coffee onto the keyboard, but it was "
    "decaf, and I refuse to be an accessory to that crime."
)

# Words that brag about being funny — never allowed in the entry.
BRAG_WORDS = ("funny", "joke", "haha", "lol", "hilarious")


def validate(text: str) -> None:
    """Gate checks: 1-120 chars, single line, no edge/double spaces,
    no self-praising words, mentions the coffee and the keyboard."""
    assert 1 <= len(text) <= 120, f"length {len(text)} out of 1-120"
    assert "\n" not in text and "\r" not in text, "must be a single line"
    assert text == text.strip(), "leading/trailing whitespace"
    assert "  " not in text, "double space"
    lowered = text.lower()
    for word in BRAG_WORDS:
        assert word not in lowered, f"brag word present: {word}"
    assert "coffee" in lowered, "must mention the coffee"
    assert "keyboard" in lowered, "must mention the keyboard"


def main() -> None:
    validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    print(f"Wrote {len(ENTRY)} chars to /output/entry.txt")


if __name__ == "__main__":
    main()
