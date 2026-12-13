"""One-line excuse for being late.

Writes a single deadpan excuse to the make.fun output file.
The gate wants UTF-8 text of 1-200 characters on one line.
"""

import os
from pathlib import Path

# The joke, kept as one literal so every run is byte-identical:
# a specific household culprit, a concrete loss (both shoelaces, one
# shoe under the couch), and the deadpan punchline last.
ENTRY = (
    "Sorry I'm late. My Roomba ate both my shoelaces and dragged my shoe "
    "under the couch, so I spent twenty minutes negotiating a ceasefire "
    "with a vacuum."
)

MAX_CHARS = 200


def validate(text: str) -> str:
    """Enforce the gate locally before anything is written."""
    if not text.strip():
        raise ValueError("entry must not be blank")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, gate allows 1-{MAX_CHARS}")
    text.encode("utf-8")  # raises if not encodable
    return text


def output_path() -> Path:
    # The grader writes to /output; local harnesses may redirect it.
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")) / "entry.txt"


def main() -> None:
    target = output_path()
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(validate(ENTRY), encoding="utf-8")


if __name__ == "__main__":
    main()
