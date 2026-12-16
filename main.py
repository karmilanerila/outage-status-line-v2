"""Write the 3 A.M. outage status line to /output/entry.txt."""

import os

LINE = (
    "Down since 2:57, your data safe, cause found 3:09, rollback 3:14 "
    "— at 3 a.m. that's not panic, that's a pit crew with worse lighting."
)


def check_gate(line):
    """Gate: UTF-8 text, 1 to 140 characters, not only whitespace."""
    return 1 <= len(line) <= 140 and bool(line.strip())


def main():
    assert check_gate(LINE), len(LINE)
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
