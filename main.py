"""Item One still wants an invitation.

Writes the keys' one-sentence excuse to entry.txt in the output
directory (OUTPUT_DIR, defaulting to /output for the grader).
"""

import os

EXCUSE = (
    "In our defense, you chanted 'keys, wallet, phone' at the door, "
    "so we stayed on the kitchen counter \u2014 item one on a checklist "
    "still wants an invitation."
)


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
