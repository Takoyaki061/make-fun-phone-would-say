"""The funniest thing your phone would say -- entry program.

Writes one line, the phone speaking in its own voice, to /output/entry.txt.
Standard library only. Deterministic: the same bytes on every run.

The sealed gate admits 1 to 200 characters of UTF-8 text, so the program
refuses to write a line outside that range rather than hand in an
invalid entry.
"""

import os

LINE = "I've watched you type \"I'm on my way\" from your couch for three years. I know things."

OUTPUT_PATH = "/output/entry.txt"


def main():
    if not 1 <= len(LINE) <= 200:
        raise SystemExit("entry line must be 1-200 characters, got %d" % len(LINE))
    os.makedirs("/output", exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)
    try:
        os.chmod(OUTPUT_PATH, 0o644)
    except OSError:
        pass
    print(LINE)


if __name__ == "__main__":
    main()
