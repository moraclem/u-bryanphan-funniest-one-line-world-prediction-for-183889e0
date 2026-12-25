#!/usr/bin/env python3
"""Write one funny, eerily plausible prediction about daily life in 2030."""

import os
import stat

LINE = (
    "In 2030, my landlord will charge $40 a month for natural light, "
    "and I'll pay it—the cheaper unit only gets sunrise by livestream, with ads."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE)
    os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)


if __name__ == "__main__":
    main()
