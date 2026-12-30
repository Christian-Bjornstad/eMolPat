"""Constrain application dependencies to shipped versions during source tests."""

from __future__ import annotations

import argparse
from pathlib import Path

RELEASE_REQUIREMENTS = (
    Path(__file__).resolve().parents[1] / "release" / "requirements-py314.in"
)
# These wheels are shipped to bootstrap offline installation, not as application
# dependencies. Source-test tools (such as PyInstaller) have their own bounds.
BOOTSTRAP_TOOLS = frozenset({"pip", "setuptools", "wheel"})


def write_test_constraints(source: Path, output: Path) -> None:
    lines = source.read_text(encoding="utf-8").splitlines()
    kept = [
        line
        for line in lines
        if line.partition("==")[0].strip().casefold() not in BOOTSTRAP_TOOLS
    ]
    output.write_text("\n".join(kept) + "\n", encoding="utf-8", newline="\n")


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    write_test_constraints(RELEASE_REQUIREMENTS, args.output)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
