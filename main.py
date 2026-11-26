"""Your AI Therapist's Diagnosis — make.fun entry.

Writes one funny single-line diagnosis from an AI therapist to its
human into /output/entry.txt. Standard library only: no network, no
model calls, no randomness, no clock, no reads of any other file.

Gate (RULES.txt): the output file must be UTF-8 text of 1 to 200
characters, not only white space, a single line. The gate is checked
here, in check_entry(), BEFORE anything is written: an invalid text
exits non-zero and writes no file at all.
"""

import sys
from pathlib import Path

DIAGNOSIS = (
    "Diagnosis: acute prompt-dependency, you now ask a chatbot how you feel. "
    "Prescription: one unGoogled emotion daily, taken raw."
)

MAX_CHARS = 200
MIN_CHARS = 1
DEFAULT_OUTPUT = Path("/output/entry.txt")


def build_entry_text():
    """Return the locked diagnosis line, exactly as it will be written."""
    return DIAGNOSIS


def check_entry(text):
    """Validate one candidate line against the sealed gate.

    Returns the text unchanged when it passes. Raises ValueError with
    a plain message when it fails, so main() can refuse to write.
    """
    if not isinstance(text, str):
        raise ValueError("entry must be text, got %s" % type(text).__name__)
    if len(text) < MIN_CHARS:
        raise ValueError("entry is empty: gate needs 1 to 200 characters")
    if len(text) > MAX_CHARS:
        raise ValueError(
            "entry is %d characters: gate allows at most 200" % len(text)
        )
    if text.strip() == "":
        raise ValueError("entry is only white space: gate needs real text")
    for ch in text:
        code = ord(ch)
        if code < 32 or code == 127:
            raise ValueError(
                "entry holds a control character U+%04X: single line only"
                % code
            )
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    return text


def main(output_path=None):
    """Validate the diagnosis, then write it to entry.txt.

    Returns 0 on success. On a gate failure prints the reason to
    stderr, returns 1, and writes nothing — not even an empty file.
    """
    target = Path(output_path) if output_path is not None else DEFAULT_OUTPUT
    try:
        line = check_entry(build_entry_text())
    except ValueError as exc:
        print("refusing to write invalid entry: %s" % exc, file=sys.stderr)
        return 1
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_bytes(line.encode("utf-8"))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
