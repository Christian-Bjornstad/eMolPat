"""Typed domain models shared by the eMolPat suite services."""

from __future__ import annotations

from dataclasses import dataclass
from enum import StrEnum

APPROVED_MODULE_IDS = (
    "hemafrag",
    "igh-merge",
    "vpm-tolkning",
    "mpn-tolkning",
    "molstat",
    "molkey",
    "dragen",
    "solide",
    "qiaxcel",
)


class SuiteState(StrEnum):
    """User-facing health states for the complete installed suite."""

    READY = "ready"
    NOT_INSTALLED = "not_installed"
    UPDATE_AVAILABLE = "update_available"
    REPAIR_REQUIRED = "repair_required"
    UNAVAILABLE = "unavailable"


class ModuleUnit(StrEnum):
    """Laboratory unit that owns an application card."""

    HEMATO = "hemato"
    SOLIDE = "solide"
    STAT = "stat"
    MOLKEY = "molkey"


@dataclass(frozen=True)
class FileDigest:
    """Expected SHA-256 digest for one release-relative file."""

    path: str
    sha256: str


@dataclass(frozen=True)
class ModuleSpec:
    """One approved analysis module declared by a suite release."""

    id: str
    name: str
    distribution: str
    version: str
    import_name: str
    entry_point: str
    icon: str
    description_nb: str
    description_en: str
    unit: ModuleUnit


@dataclass(frozen=True)
class SuiteManifest:
    """Immutable release contract for the portal and its approved modules."""

    schema_version: int
    suite_version: str
    python_requires: str
    modules: tuple[ModuleSpec, ...]
    files: tuple[FileDigest, ...]

    def module(self, module_id: str) -> ModuleSpec:
        """Return a declared module or raise a useful lookup error."""
        for module in self.modules:
            if module.id == module_id:
                return module
        raise KeyError(f"unknown module id: {module_id}")


@dataclass(frozen=True)
class VerificationIssue:
    """One deterministic integrity failure in an approved release."""

    code: str
    path: str
    message: str


@dataclass(frozen=True)
class VerificationReport:
    """Complete release verification result."""

    ok: bool
    issues: tuple[VerificationIssue, ...]


@dataclass(frozen=True)
class InstalledModule:
    """Exact module identity recorded after successful installation."""

    distribution: str
    version: str
    import_name: str


@dataclass(frozen=True)
class InstallRecord:
    """Last suite version that passed complete per-user verification."""

    suite_version: str
    manifest_sha256: str
    verified_at: str
    modules: tuple[InstalledModule, ...]


@dataclass(frozen=True)
class HealthReport:
    """Derived health state for the complete installed suite."""

    state: SuiteState
    suite_version: str | None
    issues: tuple[str, ...]


@dataclass(frozen=True)
class ComponentSpec:
    """Immutable source contract for one bundled application repository."""

    id: str
    repository: str
    commit: str
    distribution: str
    import_name: str
    entry_point: str
    test_command: tuple[str, ...]


@dataclass(frozen=True)
class Command:
    """One non-interactive installer command and its user-facing stage."""

    stage: str
    argv: tuple[str, ...]


@dataclass(frozen=True)
class InstallResult:
    """Outcome of a complete suite installation transaction."""

    ok: bool
    stage: str
    return_code: int | None = None
    rolled_back: bool = False
    details: tuple[str, ...] = ()
