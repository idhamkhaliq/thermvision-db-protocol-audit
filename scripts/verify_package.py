#!/usr/bin/env python3
"""Verify package integrity only; no scientific inputs or calculations."""
import hashlib
from pathlib import Path, PurePosixPath
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
MANIFEST = "SHA256SUMS.txt"

def main():
    expected = {}
    for line in (ROOT / MANIFEST).read_text(encoding="utf-8").splitlines():
        digest, rel = line.split("  ", 1)
        path = PurePosixPath(rel)
        if (not re.fullmatch(r"[0-9a-f]{64}", digest) or path.is_absolute()
                or ".." in path.parts or "\\" in rel or str(path) != rel
                or rel == MANIFEST or rel in expected):
            raise ValueError("Invalid manifest entry")
        expected[rel] = digest
    actual = set()
    for path in ROOT.rglob("*"):
        if path.is_symlink():
            raise ValueError("Symlink not permitted")
        if path.is_file():
            rel = path.relative_to(ROOT).as_posix()
            if rel != MANIFEST:
                actual.add(rel)
    if actual != set(expected):
        raise ValueError("Unexpected or missing package member")
    for rel, digest in expected.items():
        if hashlib.sha256((ROOT / rel).read_bytes()).hexdigest() != digest:
            raise ValueError("SHA256 mismatch: " + rel)
    print(f"Package integrity PASS: {len(expected)} content files; no scientific verification performed")

if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError) as exc:
        print(f"Package integrity FAIL: {exc}", file=sys.stderr)
        sys.exit(1)
