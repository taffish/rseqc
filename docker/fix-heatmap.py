#!/usr/bin/env python3
"""Apply the maintainer-approved two-separator fix to RSeQC 5.0.6."""
import hashlib
from pathlib import Path
import sys

source = Path(sys.argv[1]) / "src/qcmodule/heatmap.py"
original = source.read_bytes()
expected = "34126f8f35507520a8e0b3df01e4c5b7c54546a3899d2e2c0f0c76e21f393c5f"
if hashlib.sha256(original).hexdigest() != expected:
    raise SystemExit("Unexpected upstream heatmap.py; refusing an unreviewed patch")
fixes = (
    (b'",\\\\n    ".join(args)', b'",\\n    ".join(args)'),
    (b'write_text("\\\\n".join(r_code)', b'write_text("\\n".join(r_code)'),
)
patched = original
for old, new in fixes:
    if patched.count(old) != 1:
        raise SystemExit("Heatmap patch must match each separator exactly once")
    patched = patched.replace(old, new, 1)
source.write_bytes(patched)
print("upstream_heatmap_sha256=" + expected)
print("patched_heatmap_sha256=" + hashlib.sha256(patched).hexdigest())
print("patch=two R-code newline separators only; no algorithm changes")
