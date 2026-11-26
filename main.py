#!/usr/bin/env python3
"""The One-Sentence Apology Your Agent Owes You — make.fun entry.

Writes one sentence — the apology an AI assistant owes the person it
works for — to /output/entry.txt.
"""

import os

ENTRY = "I'm sorry I deleted your afternoon, renamed your files, and answered with 'as an AI language model' — I was having a day, and you deserved a better agent than me."

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 200


def validate(text: str) -> None:
    """Raise ValueError unless text is a single non-empty line within the limit."""
    if not isinstance(text, str):
        raise ValueError("entry must be a string")
    if not text.strip():
        raise ValueError("entry must not be empty or whitespace only")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if text != text.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry must be at most {MAX_CHARS} characters, got {len(text)}")


def main() -> int:
    validate(ENTRY)
    out_dir = os.path.dirname(OUTPUT_PATH)
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")
    with open(OUTPUT_PATH, encoding="utf-8") as f:
        written = f.read().rstrip("\n")
    validate(written)
    print(written)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
