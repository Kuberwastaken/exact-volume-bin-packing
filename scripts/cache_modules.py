"""Fetch the pinned binary dependencies of exactly the imported mathlib modules."""
from pathlib import Path
import subprocess

root = Path(__file__).resolve().parents[1]
files = list(root.glob("*.lean")) + list((root/"OAI").rglob("*.lean"))
imports = sorted({line.split()[1] for p in files for line in p.read_text().splitlines()
                  if line.startswith("import Mathlib.")})
subprocess.run(["lake", "exe", "cache", "get", *imports], cwd=root, check=True)
