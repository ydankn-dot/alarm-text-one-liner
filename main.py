"""Write the alarm clock's one-line text after the fifth snooze."""

import os

TEXT = (
    "Fifth snooze. 6:30-you swore we'd change; blanket-you denies "
    "everything, and I'm the only witness — with timestamps."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
