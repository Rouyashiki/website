"""Optional, one-time asset preparation; the Hugo build never runs this script.

Requires fonttools and brotli. Pass a directory containing the two upstream
TTF files named cormorant.ttf and noto-serif-jp.ttf (see licenses/README.md).
"""

import argparse
from pathlib import Path

from fontTools import subset
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont


def build_font(source: Path, destination: Path, characters: str) -> None:
    font = TTFont(source, recalcTimestamp=False)
    instantiateVariableFont(font, {"wght": 500}, inplace=True)
    options = subset.Options()
    options.name_IDs = [0, 1, 2, 3, 4, 5, 6, 13, 14]
    options.name_legacy = True
    options.name_languages = [0x409]
    subsetter = subset.Subsetter(options=options)
    subsetter.populate(text=characters)
    subsetter.subset(font)
    font.flavor = "woff2"
    destination.parent.mkdir(parents=True, exist_ok=True)
    font.save(destination)
    print(f"{destination.name}: {destination.stat().st_size:,} bytes")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source_directory", type=Path)
    args = parser.parse_args()
    output = Path(__file__).resolve().parents[1] / "assets" / "fonts"
    build_font(
        args.source_directory / "cormorant.ttf",
        output / "cormorant-garamond-latin.woff2",
        "".join(chr(code) for code in range(32, 127)) + "©–—‘’“”…",
    )
    build_font(
        args.source_directory / "noto-serif-jp.ttf",
        output / "noto-serif-jp-brand.woff2",
        "牢屋敷",
    )
