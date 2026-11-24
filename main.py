"""One sentence explaining the modern internet to a traveler from 1800.

Writes the sentence to $MAKEFUN_OUTPUT_DIR/entry.txt (or /output/entry.txt
when unset). Deterministic: the same bytes on every run, no network.
"""

import os

SENTENCE = (
    "The internet is the roads, the post, and the libraries of the world "
    "woven into one great hall, where any man may step inside, ask a "
    "question, and be answered in a breath."
)


def main() -> None:
    assert 1 <= len(SENTENCE) <= 200, "sentence must be 1-200 characters"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
