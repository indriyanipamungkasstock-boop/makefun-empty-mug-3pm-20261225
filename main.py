#!/usr/bin/env python3
"""Empty Mug, 3 PM: one text, 160 characters.

Writes a single witty text from an empty desk mug begging its owner
for an afternoon refill, to /output/entry.txt.

Grader command: python3 -P -s main.py
"""

import sys
from pathlib import Path

OUTPUT_PATH = Path("/output/entry.txt")
CHAR_LIMIT = 160

# The mug's text, kept as one literal so the judged bytes are exactly
# these words in this order. Three beats, one clean joke:
#   setup      -- "It's 3 PM. I'm empty" (time + condition, in-voice);
#   escalation -- "you're yawning... twelve steps away" (the owner is
#                 drowsy too, and a trivial distance is treated as a trek);
#   punch      -- "hostage negotiation... Refill me." (the absurd framing
#                 lands the laugh, and the last words are the direct ask).
# 128 characters, inside the 160 limit, with room to spare.
MESSAGE = (
    "It's 3 PM. I'm empty, you're yawning, and the coffee machine is "
    "twelve steps away. This is a hostage negotiation now. Refill me."
)


def validate(message: str) -> str:
    """Return the message unchanged, or raise if it cannot pass the gate."""
    cleaned = message.strip()
    if not cleaned:
        raise ValueError("entry text is blank")
    if len(cleaned) > CHAR_LIMIT:
        raise ValueError(
            f"entry text is {len(cleaned)} characters, over the "
            f"{CHAR_LIMIT} limit"
        )
    cleaned.encode("utf-8")
    return cleaned


def write_entry(message: str) -> Path:
    """Write the message to /output/entry.txt and confirm the bytes."""
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(message, encoding="utf-8")
    if OUTPUT_PATH.read_text(encoding="utf-8") != message:
        raise ValueError("entry.txt does not match the entry text")
    return OUTPUT_PATH


def main() -> int:
    try:
        text = validate(MESSAGE)
        path = write_entry(text)
    except (ValueError, OSError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    print(f"wrote {len(text)} characters to {path}", file=sys.stderr)
    print(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
