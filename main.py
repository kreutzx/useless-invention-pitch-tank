"""Useless Invention Pitch Tank: write one pitch line to entry.txt."""

import os

ENTRY_TEXT = "Investors, meet DripDry — the umbrella that stores 3 litres of rain in its canopy, then pours it down your neck 9 seconds after you step indoors. Outdoor dry, indoor soaked: back it, I dare you."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY_TEXT + "\n")


if __name__ == "__main__":
    main()
