#!/usr/bin/env python3
"""One-line funny excuse for calling in sick (≤160 chars)."""
import os, sys
s = '"My voice sounds like a dial-up modem crossed with a frog trying to sing death metal through a kazoo."'
assert "\n" not in s and "\r" not in s
assert len(s) <= 2000
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w") as f:
    f.write(s)
print(f"{len(s)} chars, single-line OK")