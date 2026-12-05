#!/usr/bin/env python3
"""Deliver the prepared newspaper PNG to the program/v1 output location."""

from pathlib import Path
from shutil import copyfile


BUNDLED_IMAGE = Path(__file__).resolve().parent / "entry.png"
DELIVERY_FOLDER = Path("/output")
DELIVERED_IMAGE = DELIVERY_FOLDER / "entry.png"


def main():
    DELIVERY_FOLDER.mkdir(parents=True, exist_ok=True)
    copyfile(BUNDLED_IMAGE, DELIVERED_IMAGE)


if __name__ == "__main__":
    main()
