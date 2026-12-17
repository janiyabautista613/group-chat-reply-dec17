# SPDX-License-Identifier: MIT
"""Gate checks: 1-280 UTF-8 chars, non-blank, at most 25 words."""

import importlib.util
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
spec = importlib.util.spec_from_file_location(
    "main", os.path.join(os.path.dirname(os.path.abspath(__file__)), "main.py")
)
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)

entry = module.ENTRY
words = entry.split()

assert entry.strip(), "entry must not be blank"
assert 1 <= len(entry) <= 280, f"gate: {len(entry)} chars, need 1-280"
assert len(words) <= 25, f"brief: {len(words)} words, need <= 25"
entry.encode("utf-8")  # must be valid UTF-8 text

print(f"OK: {len(words)} words, {len(entry)} chars")
print(entry)
