"""Entry for "Left on Read, One Sentence: Your Funniest Excuse".

The whole deliverable is a single sentence: a believable reason for
leaving someone on read, closed by a twist that mirrors the offence
back onto the speaker. Running this module writes that sentence to
/output/entry.txt, where the competition's grader reads it.
"""

import os
import re
import sys

# The excuse itself. Kept deliberately short and quotable: one plain
# setup ("waiting for a better version of me") and one mirrored payoff
# ("he has just left me on read too"), so the line stands alone with
# no context, links, handles, or personal details.
SENTENCE = (
    "Sorry, I was waiting for a better version of me to reply, "
    "and he has just left me on read too."
)

OUTPUT_PATH = "/output/entry.txt"
MIN_CHARS = 1
MAX_CHARS = 240


def validate(sentence: str) -> str:
    """Return the sentence unchanged, or raise if it breaks the rules."""
    text = sentence.strip()
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        raise ValueError(f"entry must be {MIN_CHARS}-{MAX_CHARS} characters")
    if "\n" in text:
        raise ValueError("entry must be a single line")
    # One sentence: a single terminal full stop and no other sentence
    # punctuation in between.
    if not text.endswith(".") or re.search(r"[.!?]", text[:-1]):
        raise ValueError("entry must be exactly one sentence")
    if "http" in text or "@" in text or "/" in text:
        raise ValueError("entry must carry no links or account handles")
    return text


def write_entry(sentence: str, path: str = OUTPUT_PATH) -> str:
    """Validate the sentence and write it, UTF-8, to the output path."""
    text = validate(sentence)
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text + "\n")
    return text


def main() -> int:
    text = write_entry(SENTENCE)
    print(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
