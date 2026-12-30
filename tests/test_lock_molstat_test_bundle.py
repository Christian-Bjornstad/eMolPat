import hashlib
import json
from pathlib import Path

import pytest

from scripts.lock_molstat_test_bundle import lock_bundle

WHEELS = (
    "molstat-0.1.1-py3-none-any.whl",
    "PyQt6-6.11.0-cp310-abi3-win_amd64.whl",
    "PyQt6_Qt6-6.11.1-py3-none-win_amd64.whl",
    "PyQt6_sip-13.12.0-cp314-cp314-win_amd64.whl",
    "websocket_client-1.9.0-py3-none-any.whl",
    "xlsxwriter-3.2.9-py3-none-any.whl",
)


def test_lock_molstat_bundle_requires_exact_set_and_hashes(tmp_path: Path) -> None:
    wheelhouse = tmp_path / "wheelhouse"
    wheelhouse.mkdir()
    for name in WHEELS:
        (wheelhouse / name).write_bytes(name.encode())
    lock_bundle(tmp_path)
    lines = (tmp_path / "requirements.lock").read_text().splitlines()
    assert len(lines) == len(WHEELS)
    for name in WHEELS:
        digest = hashlib.sha256(name.encode()).hexdigest()
        assert any(line.endswith(digest) for line in lines)
    source = json.loads((tmp_path / "test-source.json").read_text())
    assert source["test_only"] is True
    assert source["component"]["id"] == "molstat"
    assert source["versions"]["molstat"] == "0.1.1"
    (wheelhouse / WHEELS[-1]).unlink()
    with pytest.raises(ValueError, match="Unexpected set"):
        lock_bundle(tmp_path)
