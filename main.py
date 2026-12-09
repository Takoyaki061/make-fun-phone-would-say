"""The funniest thing your phone would say -- entry program.

Writes one line, the phone speaking in its own voice, to /output/entry.txt.
Standard library only. Deterministic: the same bytes on every run.
"""

import os

LINE = "I've watched you type \"I'm on my way\" from your couch for three years. I know things."

OUTPUT_PATH = "/output/entry.txt"


def main():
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
