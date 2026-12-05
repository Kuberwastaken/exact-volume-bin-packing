"""Write or verify SHA256SUMS for the distributable project files."""

import argparse
import hashlib
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MANIFEST = ROOT / "SHA256SUMS"
SKIP = {".git", ".lake", "__pycache__", ".DS_Store", "Thumbs.db"}


def inventory():
    return "".join(
        f"{hashlib.sha256(path.read_bytes()).hexdigest()}  {path.relative_to(ROOT).as_posix()}\n"
        for path in sorted(ROOT.rglob("*"))
        if path.is_file()
        and not path.is_symlink()
        and path != MANIFEST
        and not set(path.relative_to(ROOT).parts) & SKIP
        and path.suffix not in {".pyc", ".pyo", ".olean", ".ilean"}
    )


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="verify without writing")
    args = parser.parse_args()
    data = inventory()
    if args.check:
        if MANIFEST.read_text(encoding="utf-8") != data:
            raise SystemExit("SHA256SUMS does not match the project files.")
        print(f"Verified {len(data.splitlines())} SHA-256 entries.")
    else:
        MANIFEST.write_bytes(data.encode("utf-8"))
