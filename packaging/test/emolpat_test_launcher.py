"""Launch a test suite in a separate Python user environment."""
import json
import os
import subprocess
import sys
from pathlib import Path


def main(mode):
    if mode not in ("install", "start"):
        raise ValueError("Unknown test launcher mode")
    release = Path(__file__).resolve().parent
    suite = release / "suite"
    if not release.parent.name.upper().endswith("-TEST"):
        raise RuntimeError("Place the release inside a dedicated *-TEST folder.")
    manifest = json.loads((suite / "manifest.json").read_text(encoding="utf-8-sig"))
    root = Path(os.environ["LOCALAPPDATA"]) / "eMolPat-TEST"
    env = os.environ.copy()
    for key in ("PYTHONPATH", "PYTHONHOME", "PYTHONNOUSERSITE"):
        env.pop(key, None)
    env["PYTHONUSERBASE"] = str(root / "python-userbase")
    state = root / "app-state"
    # Python FELLES can resolve the parent lexically but redirect its children.
    probe = state / ".path-probe"
    probe.mkdir(parents=True, exist_ok=True)
    env["LOCALAPPDATA"] = str(probe.resolve().parent)
    print("TEST suite:", manifest["suite_version"])
    print("TEST user base:", env["PYTHONUSERBASE"])
    print("TEST state:", env["LOCALAPPDATA"])
    if mode == "install" and input("Type TEST to install into the test environment: ") != "TEST":
        return 1
    script = suite / ("install_emolpat.py" if mode == "install" else "start_emolpat.py")
    return subprocess.run(
        [sys.executable, str(script)], env=env, cwd=str(suite), check=False
    ).returncode
