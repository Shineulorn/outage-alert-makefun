"""The Funniest Three-Word Production Outage Alert - entry program."""

import os

# Three words for the alert; the rollback detail rides in parentheses.

ENTRY = "Deploy Ate Everything (including the rollback)"
MAX_CHARS = 140


def main() -> None:
    assert 0 < len(ENTRY) <= MAX_CHARS
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
