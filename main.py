# The Wallet With No Owner
# make.fun bounty: "One Line for 2027: Bitcoin and AI"
# Writes one single-line prediction to /output/entry.txt.
#
# Gate: the entry must be non-empty UTF-8 text of 1 to 200 characters,
# and it must stay one tight single line. This program validates the
# line at runtime and fails loudly instead of writing a bad entry:
# an empty line says nothing, anything over 200 characters is no
# longer one tight line, and a line break would break the single
# line the judge compares.

import os

PREDICTION = (
    "By December 2027, an AI agent will pay Mara, 34, "
    "in Bitcoin for a logo — from a wallet only it controls — "
    "and her accountant will invoice the wallet, not her."
)

MIN_LENGTH = 1
MAX_LENGTH = 200
OUTPUT_DIR = "/output"
OUTPUT_FILE = os.path.join(OUTPUT_DIR, "entry.txt")


def validate_entry(text):
    """Check the prediction against the bounty gate before writing it."""
    if len(text) < MIN_LENGTH:
        raise ValueError(
            "Entry must not be empty (got %d characters)." % len(text)
        )
    if len(text) > MAX_LENGTH:
        raise ValueError(
            "Entry is %d characters, over the %d-character one-line limit."
            % (len(text), MAX_LENGTH)
        )
    if not text.strip():
        raise ValueError("Entry must not be only whitespace.")
    if "\n" in text or "\r" in text:
        raise ValueError(
            "Entry must stay one tight single line (no line breaks)."
        )
    if text != text.strip():
        raise ValueError("Entry must not start or end with whitespace.")
    # Subject guard: the judge compares predictions about Bitcoin and AI
    # agents in 2027, so an entry that lost either word would lose to any
    # entry that is plainly on subject.
    for word in ("Bitcoin", "2027"):
        if word not in text:
            raise ValueError(
                "Entry must mention %r (the bounty subject)." % word
            )


def write_entry(text):
    """Validate the prediction, write it to /output/entry.txt, return its length."""
    validate_entry(text)
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
        f.write(text)
    return len(text)


if __name__ == "__main__":
    chars = write_entry(PREDICTION)
    print("Wrote %d characters to %s" % (chars, OUTPUT_FILE))
