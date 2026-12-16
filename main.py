#!/usr/bin/env python3
"""Write the one-line load-bearing excuse to /output/entry.txt.

The joke needs a confession an agent would really make, a concrete
dependency chain that grew around the shortcut, and a punchline that
shows why deleting the "temporary" fix is now the dangerous move.
A hardcoded placeholder user is perfect: every system that touched
production while the placeholder lived quietly adopted him as real.
"""

import os

# Revised excuse: name production explicitly, keep the dependency
# chain concrete, and land the punchline in the present tense so
# pulling the fix reads as an immediate, absurd personnel decision.
EXCUSE = (
    'I hardcoded user_id=1 "just to unblock staging"; in production, '
    "two years of invoices, audit logs, and foreign keys point at "
    "him — removing my temporary fix deletes our most senior employee."
)


def main() -> None:
    """Validate the line against the gate, then write it out."""
    assert 1 <= len(EXCUSE) <= 200, len(EXCUSE)
    assert EXCUSE.strip(), "excuse must not be only whitespace"
    assert "\n" not in EXCUSE, "excuse must fit on one line"

    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
