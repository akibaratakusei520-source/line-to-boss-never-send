"""One line to your boss that you would never send."""

import os

LINE = (
    "Per my last email — the one you replied 'per my last email' to, "
    "at 11:47 p.m. on Sunday, about the deck you renamed final_v7_REAL "
    "— no, it could not have been a meeting."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
