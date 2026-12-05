"""Indonesia in One Line - make.fun bounty entry.

A tiny deterministic program: it assembles one original promotional
line about Indonesia and writes it to /output/entry.txt.

The line pairs two concrete, sense-level moments - a sunrise over the
smoking crater of Mount Bromo, then rendang eaten by hand in a Padang
warung - and closes by framing Indonesia as the benchmark against
which every later trip is judged. Standard library only; no network,
no randomness, and no input beyond this module.
"""

import os

DAWN = "One morning you're watching the sun spill over Mount Bromo's smoking crater"
MEAL = "the next you're eating rendang with your hands in a Padang warung"
CLAIM = "Indonesia isn't a destination, it's the trip you'll measure every other trip against."

SEPARATOR = " \u2014 "


def compose_line(dawn: str, meal: str, claim: str) -> str:
    """Join the two scenes and the closing claim into a single line."""
    return f"{dawn}, {meal}{SEPARATOR}{claim}"


ENTRY = compose_line(DAWN, MEAL, CLAIM)


def write_entry(path: str, text: str) -> None:
    """Write one line to path after checking the 1-280 character gate."""
    if not 1 <= len(text) <= 280:
        raise ValueError(f"entry is {len(text)} characters, gate needs 1-280")
    if "\n" in text or not text.strip():
        raise ValueError("entry must be exactly one non-empty line")
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text)


def main() -> None:
    write_entry("/output/entry.txt", ENTRY)


if __name__ == "__main__":
    main()
