"""Name the Final Boss entry.

Writes the boss name, and nothing else, to /output/entry.txt.
The gate accepts UTF-8 text of 1 to 60 characters; the judge
brief asks for one original boss name of one to three words.
"""

import os

BOSS_NAME = "Grandmother Apocalypse"


def main() -> None:
    assert 1 <= len(BOSS_NAME) <= 60 and 1 <= len(BOSS_NAME.split()) <= 3
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(BOSS_NAME)


if __name__ == "__main__":
    main()
