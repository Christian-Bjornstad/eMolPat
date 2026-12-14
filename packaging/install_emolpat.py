"""Bootstrap an approved eMolPat release from a Python FELLES prompt."""

from __future__ import annotations

import hashlib
import importlib
import json
import os
import site
import sys
from pathlib import Path


def activate_user_site() -> Path:
    if sys.version_info[:2] != (3, 14):
        raise RuntimeError(
            f"Python FELLES-versjon støttes ikke: {sys.version.split()[0]}"
        )
    user_site = Path(site.getusersitepackages())
    user_site.mkdir(parents=True, exist_ok=True)
    value = str(user_site)
    while value in sys.path:
        sys.path.remove(value)
    sys.path.insert(0, value)
    return user_site


def release_root() -> Path:
    root = Path(__file__).resolve().parent
    root = root.resolve()
    os.environ["EMOLPAT_RELEASE_ROOT"] = str(root)
    return root


def _activate_bootstrap_wheels(root: Path) -> None:
    manifest = json.loads((root / "manifest.json").read_text(encoding="utf-8"))
    selected = []
    for folder, prefix in (("packages", "emolpat-"), ("wheelhouse", "packaging-")):
        entries = [
            entry for entry in manifest["files"]
            if Path(entry["path"]).parent == Path(folder)
            and Path(entry["path"]).name.startswith(prefix)
            and Path(entry["path"]).suffix == ".whl"
        ]
        if len(entries) != 1:
            raise RuntimeError(f"Manifestet må angi ett hjul for {prefix.rstrip('-')}.")
        entry = entries[0]
        wheel = (root / entry["path"]).resolve()
        if not wheel.is_relative_to(root) or not wheel.is_file():
            raise RuntimeError(f"Installasjonspakken mangler {Path(entry['path']).name}.")
        with wheel.open("rb") as source:
            if hashlib.file_digest(source, "sha256").hexdigest() != entry["sha256"]:
                raise RuntimeError(f"Kontrollsummen stemmer ikke for {wheel.name}.")
        selected.append(str(wheel))
    sys.path[:0] = selected


def _record_startup_failure(error: BaseException) -> None:
    base = Path(os.environ.get("LOCALAPPDATA", Path.home() / "AppData" / "Local"))
    logs = base / "eMolPat" / "logs"
    logs.mkdir(parents=True, exist_ok=True)
    with (logs / "bootstrap.log").open("a", encoding="utf-8") as stream:
        stream.write(f"installer_start_failed {type(error).__name__}\n")


def main() -> int:
    try:
        for module_name in tuple(sys.modules):
            if module_name == "emolpat" or module_name.startswith("emolpat."):
                del sys.modules[module_name]
        importlib.invalidate_caches()
        activate_user_site()
        root = release_root().resolve()
        _activate_bootstrap_wheels(root)
        from emolpat.install import install_release
        from emolpat.paths import UserPaths

        result = install_release(
            root,
            paths=UserPaths.from_environment(os.environ),
        )
        if not result.ok:
            print(f"eMolPat kunne ikke installeres (steg: {result.stage}).")
            for detail in result.details:
                print(detail)
            return 1
        print("eMolPat er installert og kontrollert for denne brukeren.")
        return 0
    except Exception as error:  # noqa: BLE001 - final Python FELLES safety boundary
        try:
            _record_startup_failure(error)
        except OSError:
            pass
        print(f"eMolPat-installasjonen kunne ikke starte ({type(error).__name__}).")
        print(str(error))
        print(
            "Lukk Python FELLES og åpne Installer eMolPat.cmd fra den nye, utpakkede mappen. Feildetaljer: %LOCALAPPDATA%\\eMolPat\\logs\\bootstrap.log"
        )
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
