# Changelog

## [1.4.5] - 2026-12-30

- Update MolStat to 0.1.1 with daily FLOW sample counts, historical data support and improved handling of empty LVMS reports.
- Add isolated TEST launchers for testing without affecting the installed production environment.
- Improve release build validation and offline installation checks.

## [1.4.4] - 2026-12-14

- Update Solide, HemaFrag, IGH Merge and Archer-prosess from their current `main` branches.
- Carry forward the HemaFrag FLT3 and Excel tracking fix from the previous ZIP.
- Allow the installer to skip older component wheels left in the extraction folder and report preflight errors in detail.

## [1.4.3] - 2026-11-23

- MolStat pathology updates start on the last archived arrival date. Initial
  loads use 12-month windows and fall back to 6, 3, then 1 month after transient
  LVMS errors. Confirmed windows are archived so an interrupted load can resume.

## [1.4.2] - 2026-10-30

- Installer uses its own extracted folder rather than a previous session's release.
- Clear cached portal imports in reused Python FELLES sessions; refuse to start
  an older installed portal from a newer release folder.
- Show bootstrap error details directly, even when logging is unavailable.
- Merge current application PRs and pin all nine repository default branches;
  resynchronize every icon from those exact commits.

## [1.4.1] - 2026-10-30

- Refreshed VPM, MolKey and Solide icons from their exact pinned sources.
- Added icon provenance and build checks for all nine apps, including the actual
  contents of the portal wheel. Stale or missing icons now block release builds.
- Simplified About to show only the developer credit.
- Rechecked all remote branch heads; the existing component pins already match
  the latest applicable source commits.

## [1.4.0] - 2026-10-30

- Added DRAGEN and Qiaxcel to the nine-application catalog.
- Updated component pins to the reviewed current development branches, including
  HemaFrag 1.2.1 and Solide 0.8.11; missing upstream PRs are now recorded.
- Removed explanatory card text and compacted the nine cards into three rows.
- Updated the offline dependency set for Pillow 13, Qiaxcel PDF processing and
  HemaFrag's native kernel 0.1.3.


- Combined all applications on one searchable Apper page while preserving About
  and system status.
- Added instant name/description filtering, result counts, a clear action,
  keyboard access through Ctrl+F, and a no-results message.
- Preserved application running/failure states and launch restrictions while
  filtering; cards reflow into one, two or three columns.

## [1.3.0] - 2026-10-20

- Replaced LVMS-STAT with MolStat and added Solide. The portal now contains
  exactly seven applications, pinned to their audited repository defaults.
- Added MolStat GUI startup using its existing per-user settings location and
  removed portal arguments before invoking standalone application launchers.
- Fixed blocked repairs leaving the portal stuck, running application buttons
  becoming enabled after health refresh, and status windows surviving shutdown.
- Adapted application cards to smaller windows and populated unit and About
  pages from the actual installed suite contract.
- Validate the complete offline dependency graph, extras, Python requirements,
  and Windows wheel tags before assembling a release.
- Added stable-version Windows CI and a weekly advisory next-Python check.
- Manual release dispatch now checks out and verifies the requested immutable
  tag before assembling or publishing its assets.

## [1.2.2] - 2026-08-28

- Advanced the LVMS-STAT 2.0.1 pin to
  `eb07f3f40535117c123d140ab9674d4a87191292`, which makes its Python FELLES
  installer test portable across equivalent Windows short and long paths.
- Preserved the isolated `suite` payload and two-launcher release layout from
  1.2.1.

## [1.2.1] - 2026-08-28

- Updated LVMS Statistikk to 2.0.1 at immutable commit
  `72294225760b73d803edc66baaed8a3c3cb866f0`.
- Reduced the Windows archive to the two supported operator CMD launchers.
- Moved the verified offline payload under `suite` so local operator files next
  to the launchers no longer trigger a false preflight integrity failure.
- Removed the obsolete manual and diagnostic launchers from the release source.

## [1.2.0] - 2026-08-24

- Renamed the visible STAT navigation tab to Statistikk.
- Added MolKey 0.2.0 as the sixth standalone application under its own MolKey
  tab and pinned `molkey.__main__:main` to an immutable source commit.
- Expanded deterministic offline assembly to the portal plus six component
  wheels and added MolKey's compatible `platformdirs`, `portalocker`, and
  Windows `pywin32` dependencies to the Python 3.14 lock.
- Kept the MolKey registry, pseudonym mappings, secure-drive database, and
  settings entirely inside MolKey.
- Rebuilt the suite with Myolid Tolkning / Archer Prosess pinned to commit
  `2b0a29de99bc89c2c2a8417679746d634d670847`.

## [1.1.0] - 2026-08-23

- Added LVMS-STAT 2.0.0 as the fifth application under the STAT unit.
- Pinned the zero-argument `lvms_stat.portal:main` launcher to an immutable
  source commit.
- Expanded deterministic offline assembly to the portal plus five component
  wheels while preserving the existing separate-process lifecycle.
- Kept LVMS authentication, settings, report retrieval, and file storage inside
  LVMS-STAT.

## [1.0.7-test] - 2026-08-23

- Kept the eMolPat portal open and responsive while analysis applications run
  in separate Python FELLES processes.
- Added Hemato, Solide, and STAT unit navigation with an initial LVMS-STAT
  preview.
- Added explicit running, retry, and ready states for each application card.
- Replaced legacy status pages with a compact clinical-light status dialog.
- Blocked suite update and repair while an analysis application is running.
- Enforced one deterministic suite version across manifest, build, archive,
  checksum, and release metadata.

## [1.0.4-python314-test] - 2026-08-14

- Fixed updates that skipped same-version application wheels.
- Aligned the installed portal manifest with the suite release version.
- Added an explicit successful-update message and automatic portal shutdown so
  the restarted process loads only the new code.

## [1.0.3-python314-test] - 2026-08-14

- Added a complete offline Windows bundle targeting CPython 3.14 on `win_amd64`.
- Included HemaFrag Diagnostics, IGH Merge, VPM/HTS Tolkning, MPN Tolkning,
  eMolPat, and all 79 exact dependency wheels in one archive.
- Added Ivanti-free manual installation, startup, clean-import, and diagnostic
  launchers to the verified release manifest.
- Fixed the Python FELLES bootstrap to activate the Python 3.14 per-user site.

## Initial development

- Fixed Python FELLES prompt commands so installation and startup no longer close the interpreter.
- Added self-contained Windows release ZIPs with all five applications and exact offline dependencies.
- Replaced unconditional readiness with verified per-user package and import health.
- Added offline install and repair actions plus tag-based GitHub Release publication.
- Added the Norwegian eMolPat portal with canonical icons for all five applications.
- Added separate-process standalone application launch while the portal remains open.
- Added atomic offline per-user installation, verification, repair, and retained-version rollback.
- Added redacted rotating technical logs and safe startup-failure recovery.
- Added deterministic six-wheel release assembly and Python FELLES/Ivanti launchers.
