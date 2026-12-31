#!/usr/bin/env python3
"""Your Bus Drove Right Past Your Stop: one-sentence excuse for make.fun.

The bus does not plead traffic; it pleads a strike. After 214 mornings
of its driver Marcus ignoring its brake lights, the lights resign at
7:42 through his foot, and the rider at the stop pays for the neglect.
"""

import os

ENTRY = (
    "I drove past your stop at 7:42 on purpose: after 214 mornings "
    "of Marcus ignoring my brake lights, they finally filed their "
    "resignation through his foot."
)

MAX_CHARS = 280


def validate(entry: str) -> None:
    """Hard gate: cap, one sentence, counted neglect, sting last."""
    assert 1 <= len(entry) <= MAX_CHARS, f"{len(entry)} chars, cap {MAX_CHARS}"
    assert "\n" not in entry, "entry must be one line"
    assert entry.count(".") == 1 and entry.endswith("."), "one sentence only"
    for key in ("on purpose", "7:42", "214 mornings", "Marcus",
                "brake lights", "resignation"):
        assert key in entry, f"missing key: {key}"
    assert entry.endswith("through his foot."), "foot sting must end it"
    chain = [entry.index(k) for k in
             ("on purpose", "214 mornings", "brake lights", "resignation",
              "through his foot")]
    assert chain == sorted(chain), "strike -> neglect -> lights -> resign -> foot"


def main() -> None:
    validate(ENTRY)
    output_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(f"{len(ENTRY)}/{MAX_CHARS} characters -> {path}")
    print(ENTRY)


if __name__ == "__main__":
    main()
