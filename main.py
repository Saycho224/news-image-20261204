"""News Image 4 December 2026 — entry program.

Copies the bundled entry.png to the output directory and verifies the
copy is byte-identical by SHA-256. Standard library only.
"""

import hashlib
import os
import shutil
import sys


def sha256_of(path):
    digest = hashlib.sha256()
    with open(path, "rb") as handle:
        for chunk in iter(lambda: handle.read(65536), b""):
            digest.update(chunk)
    return digest.hexdigest()


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.png")
    if not os.path.isfile(source):
        print("error: entry.png missing next to main.py", file=sys.stderr)
        return 1
    if os.path.getsize(source) > 1048576:
        print("error: entry.png exceeds 1 MiB", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.png")
    shutil.copyfile(source, target)
    source_hash = sha256_of(source)
    if source_hash != sha256_of(target):
        print("error: entry.png copy failed SHA-256 check", file=sys.stderr)
        return 1
    print("wrote", target, "sha256", source_hash)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
