#!/usr/bin/env python3
"""One-line excuse for answering a three-paragraph message with "k".

Picture it: a friend types out three heartfelt paragraphs, and all they
get back is a lone "k". The excuse this script ships is that the reader
went through every paragraph twice, composed the perfect answer in
their head, and then their brain crashed — after the reboot, "k" was
the single word left standing.

The program is dependency-free and does exactly one job: it writes the
excuse to a file, double-checks the file byte for byte, and echoes the
excuse to the terminal. Configure where it lands with OUTPUT_PATH
(default: /output/entry.txt).
"""

import argparse
import os
import sys
from pathlib import Path

EXCUSE = "I read all three paragraphs twice, drafted the perfect reply in my head, and then my brain blue-screened — 'k' was the only word that survived the reboot."

DEFAULT_TARGET = "/output/entry.txt"


def resolve_target() -> Path:
    """Pick the output file from the environment, falling back to the default."""
    return Path(os.environ.get("OUTPUT_PATH", DEFAULT_TARGET))


def expected_bytes() -> bytes:
    """The exact bytes the output file must hold: the excuse plus a newline."""
    return (EXCUSE + "\n").encode("utf-8")


def write_excuse(target: Path) -> None:
    """Create any missing parent folder, then write the excuse and set mode 0644."""
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_bytes(expected_bytes())
    target.chmod(0o644)


def verify_excuse(target: Path) -> None:
    """Fail loudly if the file on disk differs from the excuse, even by one byte."""
    if target.read_bytes() != expected_bytes():
        print("error: output file does not match the one-liner byte-for-byte", file=sys.stderr)
        raise SystemExit(1)


def run(only_verify: bool, quiet: bool = False) -> int:
    """Write (unless asked to only verify), check the result, and print the excuse."""
    target = resolve_target()
    if not only_verify:
        write_excuse(target)
    verify_excuse(target)
    if not quiet:
        print(EXCUSE)
    return 0


def parse_cli(argv: list[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Write the worst excuse for replying 'k' to a three-paragraph message."
    )
    parser.add_argument(
        "--check",
        action="store_true",
        help="only verify the existing output file instead of writing it",
    )
    parser.add_argument(
        "--quiet",
        action="store_true",
        help="write and verify, but do not print the excuse to stdout",
    )
    return parser.parse_args(argv)


if __name__ == "__main__":
    opts = parse_cli()
    raise SystemExit(run(opts.check, opts.quiet))
