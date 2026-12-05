"""Check vendored Lean source blobs against the manifest from openai/math commit
231fff3d84657fd4e36282e32c099d048bbe6b68, reversing the single documented import edit."""
import hashlib
import json
from pathlib import Path

root = Path(__file__).resolve().parents[1]
manifest = json.loads((root / "audit/upstream-blobs.json").read_text())
files = {p.relative_to(root).as_posix() for p in (root / "OAI").rglob("*.lean")}
assert files == set(manifest)
for name, expected in manifest.items():
    raw = (root / name).read_bytes()
    if name == "OAI/Computability/BinPacking/Model.lean":
        imports = b"import Mathlib.Tactic\nimport Mathlib.Computability.TuringMachine.Computable\nimport Mathlib.Topology.Order.Compact\n"
        assert raw.startswith(imports)
        raw = b"import Mathlib\n" + raw[len(imports):]
    obj = b"blob " + str(len(raw)).encode() + b"\0" + raw
    assert hashlib.sha1(obj).hexdigest() == expected, name
print(f"All {len(manifest)} upstream Lean files match the recorded git blobs.")
