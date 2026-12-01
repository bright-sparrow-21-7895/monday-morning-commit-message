"""Monday morning commit message entry.

Writes one single-sentence git commit message that explains,
in a tired but plausible engineer's voice, why production broke
first thing on Monday morning.
The text is written to /output/entry.txt with no trailing newline.
"""

import os

ENTRY = "fix: production broke because Friday's 'tiny, safe change' spent the weekend quietly becoming Monday's on-call initiation ritual."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
