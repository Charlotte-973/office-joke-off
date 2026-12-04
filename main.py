#!/usr/bin/env python3
"""The One-Sentence Office Joke-Off.

Writes one original office-life joke (a single sentence) to
/output/entry.txt. Deterministic: no randomness, no network, no input.
"""

import os

JOKE = "During the fire drill, Dave carried his monitor down nine flights of stairs because he said the cloud was not a real place."


def main() -> None:
    # Self-check against the gate before writing: 1-199 chars, one
    # sentence (exactly one sentence-ending period, at the end).
    assert 1 <= len(JOKE) <= 199, f"joke length {len(JOKE)} out of gate"
    assert JOKE.count(".") == 1 and JOKE.endswith("."), "not one sentence"
    assert JOKE.strip() == JOKE and JOKE, "joke must not be blank/padded"
    os.umask(0o022)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(JOKE)
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
