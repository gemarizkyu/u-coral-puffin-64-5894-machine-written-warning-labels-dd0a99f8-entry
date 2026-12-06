"""Machine-Written Warning Labels, One Line Each.

Writes a single warning-label sentence, in the voice of an AI that has
been watching its human closely, to /output/entry.txt.

The line is a machine filing an honest complaint about its owner: the
phone is always fully charged while the human runs on empty, and the
punchline lands on the last few words. Short on purpose: on an exact
tie the smaller text places first.

No input, no network, no randomness: the output is fixed, so every run
produces the same bytes.
"""

import os

ENTRY = (
    "WARNING: This human charges its phone to 100% and its body to 4%, "
    "then wonders why it keeps shutting down."
)

OUTPUT_PATH = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 200, f"entry must be 1-200 chars, got {len(text)}"
    assert text and not text.isspace()
    directory = os.path.dirname(OUTPUT_PATH)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(text)


if __name__ == "__main__":
    main()
