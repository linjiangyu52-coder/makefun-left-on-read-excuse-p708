"""Left on Read, One Sentence: Your Funniest Excuse.

The joke, in one sentence:

    Sorry, I was waiting for a better version of me to reply,
    and he has just left me on read too.

Setup: the apology sounds sincere at first -- the speaker was not
ignoring the message, they were holding out for a better version of
themselves to answer it properly. That is already a relatable kind of
procrastination: the reply was going to be thoughtful, so it never
got sent at all.

Payoff: the better version of me turns out to have exactly the same
flaw. He read the request and said nothing. So the speaker is not
just guilty of leaving someone on read -- they have been left on read
by themselves, which makes the excuse both an apology and a second,
funnier confession. The recursion is the punchline: even the
improved self cannot be relied on to reply.

This program validates the entry against the contest shape (one
sentence, short, plain text), writes it to /output/entry.txt as
UTF-8 with a trailing newline, and prints it to stdout.
"""

import os
import re
import sys

SENTENCE = (
    "Sorry, I was waiting for a better version of me to reply, "
    "and he has just left me on read too."
)
OUTPUT_PATH = "/output/entry.txt"

MIN_CHARS = 1
MAX_CHARS = 240

_LINK_RE = re.compile(r"(https?://|www\.)", re.IGNORECASE)
_HANDLE_RE = re.compile(r"[@#][A-Za-z0-9_]")
_SENTENCE_END_RE = re.compile(r"[.!?]")


def validate(sentence: str) -> str:
    """Return ``sentence`` if it is a legal entry, else raise ValueError.

    Rules: 1-240 characters, a single line, exactly one sentence
    (one terminal punctuation mark, at the end), and no links or
    social-media handles.
    """
    if not isinstance(sentence, str):
        raise ValueError("entry must be a string")
    if "\n" in sentence or "\r" in sentence:
        raise ValueError("entry must be a single line")
    text = sentence.strip()
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        raise ValueError(
            f"entry must be {MIN_CHARS}-{MAX_CHARS} characters, "
            f"got {len(text)}"
        )
    if _LINK_RE.search(text):
        raise ValueError("entry must not contain links")
    if _HANDLE_RE.search(text):
        raise ValueError("entry must not contain handles or hashtags")
    endings = _SENTENCE_END_RE.findall(text)
    if len(endings) != 1 or not text.endswith((".", "!", "?")):
        raise ValueError("entry must be exactly one sentence")
    return text


def write_entry(sentence: str = SENTENCE, path: str = OUTPUT_PATH) -> str:
    """Validate ``sentence``, write it to ``path``, and return it."""
    text = validate(sentence)
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(text + "\n")
    return text


def self_test() -> None:
    """Check that validation accepts the entry and rejects bad inputs."""
    assert validate(SENTENCE) == SENTENCE
    assert len(SENTENCE) == 94, len(SENTENCE)

    bad_inputs = [
        "",                                   # empty
        "x" * (MAX_CHARS + 1) + ".",          # too long
        "First line.\nSecond line.",          # not a single line
        "Two sentences. Right here.",         # more than one sentence
        "No ending punctuation",              # zero sentences
        "Sorry, see https://example.com.",    # contains a link
        "Sorry, ask @someone else.",          # contains a handle
    ]
    for bad in bad_inputs:
        try:
            validate(bad)
        except ValueError:
            continue
        raise AssertionError(f"validation should have rejected: {bad!r}")
    print(f"self-test passed: entry ok ({len(SENTENCE)} chars), "
          f"{len(bad_inputs)} bad inputs rejected")


def main(argv: list[str] | None = None) -> int:
    args = sys.argv[1:] if argv is None else argv
    if "--self-test" in args:
        self_test()
        return 0
    print(write_entry())
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
