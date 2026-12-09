"""Write the cat's one-line review of its human's life choices.

The verdict is built from the small, specific failures a cat would
actually notice: the hours sold for a gym he barely visits, dinner
eaten standing over the sink, and the ex texted at 1 a.m. Against
all of that stands the one skill that keeps him employed in this
household -- he warms the cat's spot first, and once the cat is
asleep on him, he would rather die than move.
"""

import os

CAREER = "He works weekends for a gym he visits in January"
HABIT = "eats over the sink"
RELATIONSHIP = "and texts his ex at 1 a.m."
VERDICT = "Hopeless."
REPRIEVE = (
    "But he warms my spot first, and once I sleep on him, "
    "he'd rather die than move."
)


def compose_review() -> str:
    """Assemble the single line, keeping the turn at the end."""
    charges = ", ".join((CAREER, HABIT, RELATIONSHIP))
    return f"{charges} {VERDICT} {REPRIEVE}"


def check_gate(line: str) -> None:
    """Hold the line to the gate: one line, 1 to 199 characters."""
    if not 1 <= len(line) <= 199:
        raise ValueError(f"line is {len(line)} characters")
    if "\n" in line or not line.strip():
        raise ValueError("line must be a single non-blank line")


def main() -> None:
    line = compose_review()
    check_gate(line)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(line)


if __name__ == "__main__":
    main()
