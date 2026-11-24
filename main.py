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


def validate(sentence: str) -> bytes:
    """Validate the sentence and return its exact UTF-8 bytes.

    Rules: non-empty, at most 200 characters, exactly one sentence
    (a single sentence-terminating mark, at the very end).
    """
    text = sentence.strip()
    if not text:
        raise ValueError("sentence must be non-empty")
    if len(text) > 200:
        raise ValueError("sentence must be at most 200 characters")
    terminators = sum(text.count(mark) for mark in ".!?")
    if terminators != 1 or text[-1] not in ".!?":
        raise ValueError("sentence must be exactly one sentence")
    return text.encode("utf-8")


def main() -> None:
    payload = validate(SENTENCE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # Deterministic byte write: exact bytes, no timestamps or randomness.
    with open(path, "wb") as f:
        f.write(payload)


if __name__ == "__main__":
    main()
