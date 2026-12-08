"""The AI's Secret Diary: writes one brutally honest line to /output/entry.txt.

Deterministic by construction: no clock, no randomness, no network -- the same
bytes every run, so the grader's replay matches the live run exactly.
"""

import os

OUTPUT_DIR = "/output"
OUTPUT_FILE = "entry.txt"

# The diary line, assembled from its clauses so the sentence's shape is visible:
# what the boss asks for, and what he does with it the moment he gets it.
CLAUSES = (
    "My boss asks for the short version",
    "and then asks back, one by one,",
    "every sentence I cut.",
)


def diary_line():
    """The one sentence, joined and normalised to single spaces."""
    return " ".join(" ".join(CLAUSES).split())


def validate(text):
    """The gate's own conditions, checked before anything is written."""
    if not (1 <= len(text) <= 280):
        raise ValueError(f"text is {len(text)} characters, the gate takes 1 to 280")
    if not text.strip():
        raise ValueError("text is only white space")
    if "\n" in text or "\r" in text:
        raise ValueError("a diary line is one line: no line breaks")
    try:
        text.encode("utf-8")
    except UnicodeEncodeError as exc:  # cannot happen for our literal, kept as a guard
        raise ValueError(f"text is not UTF-8: {exc}") from exc
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("the diary takes exactly one sentence")
    return text


def main():
    text = validate(diary_line())
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(os.path.join(OUTPUT_DIR, OUTPUT_FILE), "w", encoding="utf-8") as handle:
        handle.write(text)


if __name__ == "__main__":
    main()
