# ThermVision-DB Evaluation Audit: software-only staging candidate v0.2

PRIVATE REVIEW ONLY - not a release, not a replacement DOI, and not a scientific reproduction package. Updated 2026-12-02.

This candidate contains a generic package-integrity checker and scope documentation only. It does not verify scientific results, execute recognition, reproduce statistical tests, or regenerate embeddings. No research data, derived outputs, annotations, identity mappings, pretrained weights or original notebooks are included. No dependency installation is required for the integrity checker (Python 3.9+ standard library).

From the extracted candidate root or an ordinary clean Git clone, run `python scripts/verify_package.py` to check the staged file list and SHA256 values. Only the root .git directory is excluded; extra payload, missing files, and symlinks are rejected. Linked worktrees with a .git file are not supported. A pass verifies this package's bytes, not the accuracy of the paper or any historical archive.

Historical release v0.1.0 and its DOI 10.5281/zenodo.22974338 are distinct artifacts; concept DOI 10.5281/zenodo.22974337. Do not describe the old release as restricted unless independently verified. External archival copies may persist. This candidate is not publicly deposited. The original manuscript and scientific results remain frozen.

Software ownership and the proposed license scope must be reviewed before any publication. No public release is authorized.
