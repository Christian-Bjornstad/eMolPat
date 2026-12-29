"""Regression tests for the isolated test launcher."""
import importlib.util
import os
from pathlib import Path
from types import SimpleNamespace

import pytest


@pytest.mark.parametrize("mode", ["start", "install"])
@pytest.mark.parametrize("redirect", [False, True])
def test_launcher_resolves_state_before_launch(
    tmp_path, monkeypatch, mode, redirect
):
    source = (
        Path(__file__).resolve().parents[1]
        / "packaging/test/emolpat_test_launcher.py"
    )
    spec = importlib.util.spec_from_file_location("test_launcher", source)
    launcher = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(launcher)
    release = tmp_path / "suite-TEST" / "release"
    suite = release / "suite"
    suite.mkdir(parents=True)
    (suite / "manifest.json").write_text(
        '{"suite_version": "1.4.5"}', encoding="utf-8"
    )
    monkeypatch.setattr(launcher, "__file__", str(release / source.name))
    local = tmp_path / "local"
    state = local / "eMolPat-TEST" / "app-state"
    redirected = tmp_path / "LocalCache" / "app-state" if redirect else state
    probe = state / ".path-probe"
    monkeypatch.setenv("LOCALAPPDATA", str(local))
    monkeypatch.setenv("PYTHONPATH", "production")
    original_resolve = Path.resolve

    def resolve(path, *args, **kwargs):
        if path == state:
            return state
        if path == probe:
            assert probe.is_dir()
            return redirected / probe.name
        return original_resolve(path, *args, **kwargs)

    def run(argv, *, env, cwd, check):
        assert env["LOCALAPPDATA"] == str(redirected)
        assert env["PYTHONUSERBASE"] == str(state.parent / "python-userbase")
        assert "PYTHONPATH" not in env
        assert os.environ["LOCALAPPDATA"] == str(local)
        assert cwd == str(suite)
        assert check is False
        expected = "install_emolpat.py" if mode == "install" else "start_emolpat.py"
        assert argv[1] == str(suite / expected)
        return SimpleNamespace(returncode=0)

    monkeypatch.setattr(Path, "resolve", resolve)
    monkeypatch.setattr(launcher.subprocess, "run", run)
    monkeypatch.setattr("builtins.input", lambda _: "TEST")
    assert launcher.main(mode) == 0
