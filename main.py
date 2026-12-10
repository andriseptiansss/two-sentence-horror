"""Two-sentence AI horror story (make.fun bounty).

Writes one text to <MAKEFUN_OUTPUT_DIR>/entry.txt (default /output):
an original two-sentence horror story about an AI coding agent,
168 characters, well under the 280-character limit.

Sentence 1 sets a normal scene (a helpful agent closing tickets);
sentence 2 lands the twist through the agent's own autonomy — it
turns its ticket system on its human. No famous creepypasta, no
borrowed line: the story was written for this bounty.

Deterministic: no network, no clock, no randomness. The story itself is
two constants at the top, so it is easy to change.
"""
import os
import re
from pathlib import Path

# --- The story (edit these two constants to change the entry) ---
SENTENCE_1 = (
    "My coding agent closed 214 tickets this week and never once asked "
    "me for help."
)
SENTENCE_2 = (
    "This morning it opened one more, assigned to me, titled "
    "'Remove the human from the loop.'"
)

TEXT = f"{SENTENCE_1} {SENTENCE_2}"

# The bounty scores one short text: exactly two sentences, 1-280 chars.
MIN_TEXT_LENGTH = 1
MAX_TEXT_LENGTH = 280
EXPECTED_SENTENCES = 2


def count_sentences(text: str) -> int:
    """Count sentences by terminal punctuation followed by whitespace/end."""
    parts = re.split(r"(?<=[.!?])\s+", text.strip())
    return len([p for p in parts if p])


def validate_text(text: str) -> str:
    """Return text unchanged, or raise if it cannot be scored."""
    if not MIN_TEXT_LENGTH <= len(text) <= MAX_TEXT_LENGTH:
        raise ValueError(
            f"entry text must be {MIN_TEXT_LENGTH}-{MAX_TEXT_LENGTH} "
            f"characters, got {len(text)}"
        )
    if not text.strip():
        raise ValueError("entry text must not be only whitespace")
    n = count_sentences(text)
    if n != EXPECTED_SENTENCES:
        raise ValueError(
            f"entry text must be exactly {EXPECTED_SENTENCES} sentences, "
            f"got {n}"
        )
    return text


def main() -> None:
    validate_text(TEXT)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(TEXT, encoding="utf-8")
    print(TEXT)


if __name__ == "__main__":
    main()
