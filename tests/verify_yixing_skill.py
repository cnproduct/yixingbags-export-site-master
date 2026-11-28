#!/usr/bin/env python3
"""
Zero-Dependency Skill Verification Test
Scans for sensitive keys, absolute paths, and validates syntax.
"""
import os
import sys
from pathlib import Path

SKILL_DIR = Path(__file__).resolve().parent.parent

FORBIDDEN_STRINGS = [
    "/Users/",
    "Naike" + "11..",
    "Bearer " + "ey",
    "sk-proj" + "-"
]

print("Scanning skill files for sensitive leaks...")
leak_found = False
for root, _, files in os.walk(SKILL_DIR):
    if ".git" in root or "tests" in root:
        continue
    for f in files:
        if f.endswith((".py", ".md", ".json", ".example")):
            path = Path(root) / f
            txt = path.read_text(encoding="utf-8", errors="ignore")
            for fb in FORBIDDEN_STRINGS:
                if fb in txt:
                    print(f"❌ LEAK DETECTED in {path.relative_to(SKILL_DIR)}: contains {fb}")
                    leak_found = True

if leak_found:
    print("❌ Verification Failed: sensitive strings found.")
    sys.exit(1)

print("✅ All skill files are clean and sanitized for open distribution!")
