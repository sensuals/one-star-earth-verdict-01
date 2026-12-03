"""Write the one-star Earth review to entry.txt.

The review is filed by a disappointed alien tourist. It
reads a human amenity the way a traveller reads a hotel
service: the Do Not Disturb sign promises privacy, the
housekeeping knock at 07:03 tests it, and the verdict
closes the review the way a review site would publish it.
"""

import os

ENTRY = (
    "I hung the Do Not Disturb sign, and housekeeping "
    "knocked at 07:03 to ask if it meant now, my "
    "tentacles clutching the towel. One star; privacy "
    "here is a sign the staff read aloud."
)
OUTPUT_NAME = "entry.txt"
MAX_CHARS = 250
MAX_SENTENCES = 2


def check_gate(text):
    # The contest gate: UTF-8 text of 1 to 250 characters,
    # not only white space, in at most two sentences. Fail
    # loudly here rather than write an entry the judge
    # would never see.
    assert 1 <= len(text) <= MAX_CHARS, "entry outside 1-250 gate"
    assert text.strip(), "entry is only white space"
    assert "\n" not in text, "entry must stay on one line"
    endings = sum(text.count(mark) for mark in ".!?")
    assert 1 <= endings <= MAX_SENTENCES, (
        "entry must hold one or two sentences"
    )
    assert text.endswith((".", "!", "?")), (
        "entry must end with sentence punctuation"
    )
    text.encode("utf-8")


def write_entry():
    check_gate(ENTRY)
    # The harness runs this program twice and compares the
    # bytes, so the review above is a fixed constant: no
    # clock, no random choice, no input, no network.
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, OUTPUT_NAME)
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


def main():
    write_entry()


if __name__ == "__main__":
    main()
