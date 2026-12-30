"""Lock every wheel in a standalone, non-production MolStat test bundle."""

from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path

from packaging.utils import parse_wheel_filename

PROJECT_ROOT = Path(__file__).resolve().parents[1]
EXPECTED_NAMES = frozenset(
    {"molstat", "pyqt6", "pyqt6-qt6", "pyqt6-sip", "websocket-client", "xlsxwriter"}
)


def lock_bundle(root: Path) -> None:
    wheels = sorted((root / "wheelhouse").glob("*.whl"))
    versions = {}
    lines = []
    for wheel in wheels:
        name, version, _, _ = parse_wheel_filename(wheel.name)
        if name in versions:
            raise ValueError(f"Duplicate wheel: {name}")
        versions[name] = str(version)
        with wheel.open("rb") as stream:
            digest = hashlib.file_digest(stream, "sha256").hexdigest()
        lines.append(f"{name}=={version} --hash=sha256:{digest}")
    if versions.keys() != EXPECTED_NAMES:
        raise ValueError("Unexpected set of MolStat test wheels")
    if versions["molstat"] != "0.1.1":
        raise ValueError("Unexpected MolStat version")
    source = json.loads(
        (PROJECT_ROOT / "release" / "components.json").read_text(encoding="utf-8")
    )
    component = next(item for item in source if item["id"] == "molstat")
    (root / "requirements.lock").write_text(
        "\n".join(lines) + "\n", encoding="utf-8", newline="\n"
    )
    (root / "test-source.json").write_text(
        json.dumps(
            {"test_only": True, "component": component, "versions": versions},
            indent=2,
            sort_keys=True,
        ) + "\n",
        encoding="utf-8",
    )


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("root", type=Path)
    args = parser.parse_args()
    lock_bundle(args.root)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
