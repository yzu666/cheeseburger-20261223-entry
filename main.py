"""Write the one-line cheeseburger recipe entry.

The competition gate requires /output/entry.txt to be UTF-8 text of
1 to 160 characters, so LINE below is kept within that limit and
written exactly as-is, with no trailing newline added.
"""

import os

LINE = (
    "Toast a soft bun; smash-sear a thin 45g beef patty with salt, drape American "
    "cheese to melt glossy, add 2 pickles, diced onion, ketchup and mustard; wrap warm."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
