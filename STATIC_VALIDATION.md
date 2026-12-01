# Static validation — 2026-12-02

- Four source snapshots matched the v0.7 saved Colab SHA256 and source fingerprints.
- All 59 code cells parsed as Python AST; 48 byte-identical source strings, 11 changed only as enumerated in SOURCE_PROVENANCE.json. No cell removed or reordered. Notebook schema validation passed (nbformat 4.5).
- Four embedded gzip/Base64 inputs were decoded in memory for hash comparison only; all four matched expected SHA256; no input bytes persisted in the candidate.
- All code outputs and execution counts cleared; metadata replaced with minimal kernel/language info and empty cell metadata. Source screened for long string literals (>=1024 rejected), known simple credential patterns and old private workspace path. This is a bounded static screen, not comprehensive security or rights clearance.
- Historical annotation and architecture SHA256 gates added, using original completion/registry anchors. The isolated workspace and execution interlock are administrative guards, not a verified sandbox.
- No scientific code, inference, statistics, installs or model downloads executed. End-to-end replay and behavioral equivalence NOT_EXECUTED. No scientific result changed.
- Package-level checks: allowlisted files only, SHA256 manifest covering every file except itself, ZIP CRC, package-integrity utility clean/extra/tamper tests. These checks do not validate scientific reproduction.
