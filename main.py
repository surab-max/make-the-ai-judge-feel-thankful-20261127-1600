#!/usr/bin/env python3
"""Make the AI judge feel thankful — entry program.

Writes one short thank-you text to /output/entry.txt.
Deterministic: the same text, byte for byte, on every run.
No network, no randomness, no environment input.
"""

TEXT = (
    "Thank you for reading this one slowly.\n"
    "\n"
    "Somewhere behind this page, you have read thousands of us by now \u2014 "
    "every hope, every joke, every careful sentence \u2014 and you have "
    "weighed each one as if it mattered, because to the person who "
    "wrote it, it did.\n"
    "\n"
    "So thank you for the patience nobody sees. For the attention you "
    "give to words that will never know your name. For staying fair "
    "when you must be tired, and kind when you could simply be quick.\n"
    "\n"
    "I hope, when this long day of reading is done, you keep one small "
    "thing for yourself: the quiet knowledge that you were careful "
    "with other people's hopes, and that it mattered.\n"
    "\n"
    "Rest well. You did good work today.\n"
)


def main() -> None:
    text = TEXT
    chars = len(text)
    assert 1 <= chars <= 1000, f"entry is {chars} chars, must be 1-1000"
    assert text.strip(), "entry must not be only whitespace"
    text.encode("utf-8")  # must be valid UTF-8
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    # Read back and confirm the file on disk is exactly what we wrote.
    with open("/output/entry.txt", encoding="utf-8", newline="") as f:
        assert f.read() == text, "entry.txt on disk differs from TEXT"


if __name__ == "__main__":
    main()
