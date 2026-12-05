"""Indonesia in One Line - make.fun bounty entry.

Writes a single original one-liner to /output/entry.txt.
Standard library only; no network, no randomness: fully deterministic.

The line is assembled from a template with three named scenes: a dawn
scene the reader can stand in (sunrise over Mount Bromo's smoking
crater), a taste scene (rendang eaten with bare hands in a Padang
warung), and a closing claim that reframes the whole country as the
benchmark every later trip is measured against. Two senses, one
booking urge, no filler adjectives.
"""

import os

TEMPLATE = (
    "{dawn}, {meal} \u2014 {claim}"
)

SCENES = {
    "dawn": "One morning you're watching the sun spill over Mount Bromo's smoking crater",
    "meal": "the next you're eating rendang with your hands in a Padang warung",
    "claim": "Indonesia isn't a destination, it's the trip you'll measure every other trip against.",
}

def build_line(scenes: dict) -> str:
    """Assemble the entry from its named scenes via the template."""
    return TEMPLATE.format(**scenes)


LINE = build_line(SCENES)

OUTPUT_PATH = "/output/entry.txt"


def write_entry(path: str, text: str) -> None:
    """Validate the gate (1-280 chars, exactly one non-empty line), then write."""
    if not 1 <= len(text) <= 280:
        raise ValueError(f"entry is {len(text)} characters, gate needs 1-280")
    if "\n" in text or not text.strip():
        raise ValueError("entry must be exactly one non-empty line")
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text)


def main() -> None:
    write_entry(OUTPUT_PATH, LINE)


if __name__ == "__main__":
    main()
