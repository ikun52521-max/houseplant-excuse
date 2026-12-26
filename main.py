#!/usr/bin/env python3
"""Write one sentence: a dead houseplant's funniest excuse."""

import os

SENTENCE = (
    "Your Honour, I survived nine dry days and the cat using my pot as "
    "a toilet; I gave up only when your holiday photos showed you "
    "hugging a palm tree while I was down to one leaf and a rumour."
)


def main() -> None:
    text = SENTENCE.strip()
    assert "\n" not in text
    assert len(text) <= 200, len(text)
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(text + "\n")
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(text + "\n")


if __name__ == "__main__":
    main()
