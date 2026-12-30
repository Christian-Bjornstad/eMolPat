from pathlib import Path

from scripts.write_test_constraints import BOOTSTRAP_TOOLS, write_test_constraints


def test_runtime_constraint_file_excludes_only_bootstrap_tools(tmp_path: Path) -> None:
    source = Path("release/requirements-py314.in")
    output = tmp_path / "constraints.txt"
    write_test_constraints(source, output)
    def pins(path: Path) -> dict[str, str]:
        return dict(
            line.split("==", 1)
            for line in path.read_text(encoding="utf-8").splitlines()
            if line.strip() and not line.lstrip().startswith("#")
        )

    original = pins(source)
    constraints = pins(output)
    assert original.keys() - constraints.keys() == BOOTSTRAP_TOOLS
    assert constraints == {
        name: version
        for name, version in original.items()
        if name not in BOOTSTRAP_TOOLS
    }
    assert constraints["pyqt6-qt6"] == original["pyqt6-qt6"]
    assert set(original) >= BOOTSTRAP_TOOLS
