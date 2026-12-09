#!/usr/bin/env python3
"""Write one funny sentence proving the writer is human to /output/entry.txt.

Deterministic, stdlib only, no network. The sentence is a single sentence
of 19 words: a concrete, slightly shameful human habit (apologizing to an
appliance, then eating the evidence out of misplaced politeness) that an
AI agent could not claim as its own. main() asserts the kit gate
(1-250 chars, at most 25 words, one sentence) before writing.
"""

import os

SENTENCE = (
    "I apologized to my toaster this morning, then ate the burnt toast "
    "anyway because throwing food away felt ruder."
)


def main() -> None:
    assert 1 <= len(SENTENCE) <= 250, "entry must be 1-250 characters"
    assert len(SENTENCE.split()) <= 25, "entry must be at most 25 words"
    assert SENTENCE.count(".") == 1 and SENTENCE.endswith("."), "one sentence"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE + "\n")


if __name__ == "__main__":
    main()
