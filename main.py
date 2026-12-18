"""A single midnight-fridge sentence, written for this entry.

The joke is the interrogation-room light: everything inside was
already awake, and everything inside has a version of events.
"""

from pathlib import Path

SENTENCE = (
    "At midnight I opened the fridge and every leftover looked up "
    "under the light like witnesses who had already agreed on "
    "their story before I asked."
)


def write_entry() -> None:
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_bytes(SENTENCE.encode("utf-8"))


if __name__ == "__main__":
    write_entry()
