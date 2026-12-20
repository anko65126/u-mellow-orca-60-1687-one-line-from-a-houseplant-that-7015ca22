"""Write the houseplant's one line to /output/entry.txt."""

import os

LINE = (
    "214 days on this sill, three missed waterings, one apology I did not "
    "believe. The light was never the problem. Neither was I. Stop "
    "rotating me toward it."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
