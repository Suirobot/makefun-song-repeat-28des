"""One line naming the song kept on repeat longest, and why it stays there."""

import os

ENTRY = (
    "Fleetwood Mac's 'Dreams': that soft drum heartbeat twelve seconds in "
    "is my reset button, so when it ends I press play again like it owes me another lap."
)
LIMIT = 200


def main() -> None:
    assert len(ENTRY) <= LIMIT, f"entry is {len(ENTRY)} chars, limit is {LIMIT}"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
