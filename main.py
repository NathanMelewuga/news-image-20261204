#!/usr/bin/env python3
"""Hand over the 4 December 2026 news picture to the grader.

The picture itself (entry.png: a newspaper front page summing up
Friday 4 December 2026 world news) was drawn when the entry was built
and lives in this repository. All this program does is place a copy of
it at $MAKEFUN_OUTPUT_DIR/entry.png, byte for byte, and refuse to
report success if the copy is not identical to the original.

Pure standard library, no network, no clock, no randomness: running
it twice writes the same bytes twice.

Usage:  MAKEFUN_BOT_DIR=. MAKEFUN_OUTPUT_DIR=out python3 main.py
"""
import sys
from pathlib import Path

IMAGE_NAME = "entry.png"


def locate_source() -> Path:
    """The repository directory holding entry.png."""
    bot_dir = Path(__file__).resolve().parent
    env_dir = __import__("os").environ.get("MAKEFUN_BOT_DIR")
    if env_dir:
        bot_dir = Path(env_dir)
    return bot_dir / IMAGE_NAME


def deliver() -> int:
    source = locate_source()
    out_dir = Path(__import__("os").environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / IMAGE_NAME

    try:
        target.write_bytes(source.read_bytes())
    except OSError as exc:
        print(f"Could not deliver {IMAGE_NAME}: {exc}", file=sys.stderr)
        return 1

    # Read both files back and compare: a short or garbled copy must
    # fail here, loudly, instead of reaching the judge as a broken image.
    original = source.read_bytes()
    delivered = target.read_bytes()
    if original != delivered:
        print(f"{IMAGE_NAME}: delivered bytes differ from the source",
              file=sys.stderr)
        return 1
    # The judge only accepts a real image under the size cap, so check
    # the PNG magic bytes and the 1 MiB limit before claiming success:
    # a corrupt or oversized file should fail here, not be scored invalid.
    if not delivered.startswith(b"\x89PNG\r\n\x1a\n"):
        print(f"{IMAGE_NAME} is not a valid PNG file", file=sys.stderr)
        return 1
    if len(delivered) > 1024 * 1024:
        print(f"{IMAGE_NAME} is {len(delivered)} bytes, over the 1 MiB cap",
              file=sys.stderr)
        return 1
    print(f"Delivered {IMAGE_NAME}: {len(delivered)} bytes, verified.")
    return 0


if __name__ == "__main__":
    raise SystemExit(deliver())
