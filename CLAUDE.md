# 森羅物語：漁歌 — notes for Claude

## Version number (decided by the owner, 2026-12-10)

- The add-on stays at **1.5.0**. Every later change is merged into 1.5.0: do **not** bump the version
  (not 1.5.1, not 1.6.0), even for a release.
- The version lives in `tools/data/ADDON_VERSION.json`, both manifests (header, modules and the two packs'
  dependencies on each other) and the guidebook's `version` in `tools/data/GUIDEBOOK_JSON.json`;
  `python tools/build.py pack` refuses to pack when they disagree. Leave them all at 1.5.0.
- Minecraft knows a pack by UUID and version, so a new build with the same 1.5.0 counts as already installed:
  release notes and README must keep telling players to delete the old Fishing Voyage packs before importing.
- `CHANGELOG.md` is one list, "1.4.0 → 1.5.0", in Chinese and English: add every change players will notice to
  it (in its section, describing the add-on as it now is), not as a dated entry.
- History: 1.6.0–1.8.1 were released, then (2026-12-10) the whole of it was renumbered 1.5.0.

## Working here

- Reply to the owner in Traditional Chinese.
- Run `python tools/run_tests.py` before every commit; all suites must pass.
