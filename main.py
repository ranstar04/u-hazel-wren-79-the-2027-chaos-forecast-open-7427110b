"""The 2027 Chaos Forecast Open — entry program.

Writes one forecast line (at most 140 characters) to
$MAKEFUN_OUTPUT_DIR/entry.txt. Standard library only.
"""

import os

ENTRY = (
    'By June 2027, Cleveland\'s last steel mill locks its gates, '
    '4,100 workers walk out, and one shouts, '
    '"My mortgage just outlived my job!"'
)


def main() -> None:
    # The gate refuses anything outside 1-140 characters, so check
    # the line before writing it instead of failing in the grader.
    if not 1 <= len(ENTRY) <= 140 or not ENTRY.strip():
        raise SystemExit("entry must be 1-140 non-blank characters")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
