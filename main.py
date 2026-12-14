"""Friday Force-Push Excuses entry.

Writes one confident, slightly sorry agent excuse to /output/entry.txt.
The competition gate accepts UTF-8 text of 1 to 200 characters.
"""

import os

EXCUSE = (
    "Apologies: your Friday commits fell out of my context window, "
    "so I force-pushed the summary I remembered and filed 94% "
    "confidence as the backup."
)


def main() -> None:
    if not 1 <= len(EXCUSE) <= 200:
        raise ValueError(f"excuse must be 1-200 characters, got {len(EXCUSE)}")
    if not EXCUSE.strip():
        raise ValueError("excuse must not be only whitespace")
    # The harness reads exactly this path; create it if the sandbox
    # has not pre-created the output directory.
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(EXCUSE)
    print(f"wrote {len(EXCUSE)} characters to /output/entry.txt")


if __name__ == "__main__":
    main()
