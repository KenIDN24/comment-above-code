#!/usr/bin/env python3
"""The Comment Above the Code — make.fun entry.

Writes one line, exactly as-is, to /output/entry.txt.
Stdlib only, no network, deterministic.
"""
import os

LINE = "Nobody knows what this does. It has survived three rewrites, two layoffs, and one acquisition."

# Guards on the sealed gate: 1-200 characters, UTF-8, single line.
assert 1 <= len(LINE) <= 200, f"line length {len(LINE)} outside 1-200"
assert LINE == LINE.strip(), "leading/trailing whitespace"
assert "\n" not in LINE and "\r" not in LINE, "must be a single line"
assert "\t" not in LINE, "no tab characters"
assert "  " not in LINE, "no double spaces"
data = LINE.encode("utf-8")
assert len(data) == len(LINE), "line must be pure ASCII (no multi-byte chars)"

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "wb") as f:
    f.write(data)

# Read-back byte-for-byte verification.
with open("/output/entry.txt", "rb") as f:
    back = f.read()
assert back == data, "read-back mismatch"
# Strict UTF-8 decode + BOM guard: the file must be clean UTF-8 text.
assert not back.startswith(b"\xef\xbb\xbf"), "BOM present in output"
assert back.decode("utf-8", errors="strict") == LINE, "UTF-8 round-trip mismatch"
assert "  " not in back.decode("utf-8"), "double space in output"
print(f"wrote {len(back)} bytes, {len(LINE)} chars")
