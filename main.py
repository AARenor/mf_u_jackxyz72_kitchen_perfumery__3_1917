"""Write the make.fun bounty entry text to the output directory."""

import os
import sys
from pathlib import Path

TEXT = "Today's date goes on the bottle, because the date is the part that can't be redone: coffee absolute 1g, vanillin 2, jasmine .5, orange blossom .5, pear accord 1, pink pepper .5, patchouli 1.5, cedar 1, 32g perfumer's alcohol. Four weeks dark, one week fridge, patch test 24h."


def main() -> None:
    assert 1 <= len(TEXT) <= 280, len(TEXT)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    destination = Path(output_dir)
    destination.mkdir(parents=True, exist_ok=True)
    (destination / "entry.txt").write_bytes(TEXT.encode("utf-8"))
    print(len(TEXT), file=sys.stderr)


if __name__ == "__main__":
    main()
