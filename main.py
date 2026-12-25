"""The toaster explains the burnt breakfast, in its own voice."""

import os

LINE = (
    "You set me to 6, walked off, and came back blaming the smoke — "
    "I just finished the argument you started with the dial."
)


def main() -> None:
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if folder:
        os.makedirs(folder, exist_ok=True)
        with open(os.path.join(folder, "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    print(LINE)  # first person, under 160 characters


if __name__ == "__main__":
    main()
