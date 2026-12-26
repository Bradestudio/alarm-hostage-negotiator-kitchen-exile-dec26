"""Alarm line: one line, written to /output/entry.txt.

Genre inversion: the alarm is not a noise to snooze, it is a hostage
negotiator being bribed -- nine minutes now, an alibi for the boss,
exile to the kitchen tonight, and the cat finally cleared of blame.
"""

import os

LINE = (
    "Nine more minutes, hostage negotiator \u2014 tell my boss the "
    "train did it, tonight you sleep in the kitchen, and my cat "
    "finally stops taking the blame."
)


def main() -> None:
    # Gate self-check: 147 characters, one line, 160 cap.
    assert len(LINE) == 147 and "\n" not in LINE and LINE.endswith(".")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
    except OSError:
        path = "entry.txt"
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
