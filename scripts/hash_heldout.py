"""Publish hashes of held-out tasks without publishing the tasks.

Usage: python3 scripts/hash_heldout.py held-out/ > results/held-out-hashes.json
The held-out/ directory is gitignored and must never be committed.
"""
import hashlib
import json
import sys
from pathlib import Path


def main() -> None:
    root = Path(sys.argv[1] if len(sys.argv) > 1 else "held-out")
    hashes = {}
    for path in sorted(root.rglob("*")):
        if path.is_file():
            hashes[str(path.relative_to(root))] = hashlib.sha256(
                path.read_bytes()).hexdigest()
    print(json.dumps(hashes, indent=2))


if __name__ == "__main__":
    main()
