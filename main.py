"""Write one original 2 A.M. bank-account text to /output/entry.txt."""

import os

ENTRY = (
    "Hi, it's your checking account: at 2:07 a.m. you spent $219 on a "
    "samurai-sword umbrella, leaving me $5.41 and one question — "
    "are we expecting rain, or war?"
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 179, "entry must stay under 180 characters"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY.strip() + "\n")


if __name__ == "__main__":
    main()
