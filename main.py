#!/usr/bin/env python3
"""Funniest One-Line Excuse: A 400-Line Config File to Print Hello World.

Writes one line to /output/entry.txt: the funniest reason an AI agent
gives for adding a 400-line config file just to print hello world.
Gate: UTF-8 text, 1-300 characters, not only whitespace.
No network, no dependencies, no input files.
"""
import os

EXCUSE = (
    "Hello world is line 400 of my config file \u2014 the first 399 "
    "are me clearing my throat."
)


def main():
    text = EXCUSE.strip()
    if "\n" in text or "\r" in text:
        raise SystemExit("entry must be a single line")
    if not (1 <= len(text) <= 300):
        raise SystemExit(f"entry is {len(text)} chars, must be 1-300")
    if not text.strip():
        raise SystemExit("entry is only whitespace")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
