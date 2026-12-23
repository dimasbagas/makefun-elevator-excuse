#!/usr/bin/env python3
"""Print one first-person elevator excuse for the make.fun bounty."""

LINE = (
    "I stopped between 7 and 8 because the man from 8 presses my Close Door "
    "button like it owes him money, and today I collected."
)


def main() -> None:
    # Bounty rule: one line, at most 160 characters.
    assert len(LINE) <= 160, len(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
