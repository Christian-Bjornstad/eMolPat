from __future__ import annotations

from pathlib import Path


def test_release_workflow_is_tag_scoped_and_publishes_only_verified_assets() -> None:
    text = Path(".github/workflows/release.yml").read_text(encoding="utf-8")
    job_environment = text.split("    env:\n", 1)[1].split("    steps:\n", 1)[0]

    assert 'tags: ["v*.*.*"]' in text
    assert "workflow_dispatch:" in text
    assert "version:" in text
    assert "windows-latest" in text
    assert 'python-version: "3.14"' in text
    assert "contents: write" in text
    assert "python -m pytest -q" in text
    assert "python -m ruff check ." in text
    assert "scripts/checkout_components.py" in text
    assert "scripts/test_components.py" in text
    assert "scripts/build_suite.py" in text
    assert "scripts/verify_suite.py" in text
    assert "scripts/smoke_installed_suite.py" in text
    assert "release-smoke" in text
    assert "scripts/archive_release.py" in text
    assert 'GH_TOKEN: ${{ github.token }}' in text
    assert "QT_QPA_PLATFORM: offscreen" in job_environment
    assert 'PYTEST_ADDOPTS: "-x -vv"' in job_environment
    assert 'dist/eMolPat-$version-windows.zip"' in text
    assert 'dist/eMolPat-$version-windows.zip.sha256"' in text
    assert "gh release create" in text
    assert 'ref: ${{ inputs.version || github.ref }}' in text
    assert 'git rev-parse "refs/tags/$tag^{commit}"' in text
    assert '$actual -ne $expected' in text
    assert "dist/*.whl" not in text


def test_test_candidate_workflow_never_publishes_a_release() -> None:
    text = Path(".github/workflows/test-release.yml").read_text(encoding="utf-8")
    assert "branches: [feature/molstat-integration]" in text
    assert "https://github.com/Christian-Bjornstad/MolStat.git" in text
    assert "https://github.com/thomasamble/MolStat.git" not in text
    assert "contents: read" in text
    assert "scripts/test_components.py" in text
    assert "scripts/verify_suite.py" in text
    assert "scripts/smoke_installed_suite.py" in text
    assert "actions/upload-artifact@v4" in text
    assert "gh release create" not in text
    assert "contents: write" not in text


def test_installer_gate_precedes_artifact_upload_or_publish() -> None:
    for filename, final_step in (
        ("release.yml", "Publish GitHub Release"),
        ("test-release.yml", "Upload test candidate only"),
    ):
        text = (Path(".github/workflows") / filename).read_text(encoding="utf-8")
        archive = text.index("      - name: Create deterministic release assets")
        gate = text.index("      - name: Verify packaged installer in isolated user site")
        final = text.index(f"      - name: {final_step}")
        assert archive < gate < final
        section = text[gate:final]
        for required in (
            "Get-FileHash",
            "Expand-Archive",
            '$env:PYTHONUSERBASE = Join-Path $testRoot "user-python"',
            '$env:LOCALAPPDATA = Join-Path $testRoot "user-state"',
            'Join-Path $env:pythonLocation "python.exe"',
            '"$suite/install_emolpat.py"',
            "scripts/smoke_installed_suite.py",
            "site.getusersitepackages()",
            "install-record.json",
        ):
            assert required in section


def test_molstat_only_artifact_has_its_own_test_and_offline_install_gate() -> None:
    text = Path(".github/workflows/test-release.yml").read_text(encoding="utf-8")
    job = text.split("  molstat-only:\n", 1)[1]
    assert "release/components.json" in job
    assert "git -C molstat-source checkout --detach" in job
    assert "python -m pytest -q" in job
    assert "PIP_CONSTRAINT: ${{ runner.temp }}/molstat-test-constraints.txt" in job
    assert "python -m pip wheel --no-deps" in job
    assert "--require-hashes" in job
    assert '-m molstat --help' in job
    assert "MolStat-0.1.1-TEST-ONLY-" in job
    assert "gh release create" not in job
