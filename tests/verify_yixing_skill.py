#!/usr/bin/env python3
"""
Zero-Dependency Skill Verification Test
Scans for sensitive keys, IPs, passwords, legacy emails/phones, absolute paths, and validates syntax.
"""
import os
import py_compile
import sys
from pathlib import Path

SKILL_DIR = Path(__file__).resolve().parent.parent

FORBIDDEN_STRINGS = [
    "/Users/",
    "Naike" + "11..",
    "43.172." + "85.128",
    "export@" + "pufferbagsoem.com",
    "6828" + "900",
    "1383120" + "8900",
    "Bearer " + "ey",
    "sk-proj" + "-",
]

print("Scanning skill files for sensitive leaks and syntax errors...")
leak_found = False
for root, _, files in os.walk(SKILL_DIR):
    if ".git" in root or "tests" in root:
        continue
    for f in files:
        if f.endswith((".py", ".md", ".json", ".js", ".example")):
            path = Path(root) / f
            txt = path.read_text(encoding="utf-8", errors="ignore")
            for fb in FORBIDDEN_STRINGS:
                if fb in txt:
                    print(f"❌ LEAK DETECTED in {path.relative_to(SKILL_DIR)}: contains {fb}")
                    leak_found = True
            if f.endswith(".py"):
                try:
                    py_compile.compile(str(path), doraise=True)
                except py_compile.PyCompileError as exc:
                    print(f"❌ SYNTAX ERROR in {path.relative_to(SKILL_DIR)}: {exc}")
                    leak_found = True

if leak_found:
    print("❌ Verification Failed: sensitive strings or syntax errors found.")
    sys.exit(1)

print("✅ All skill files are clean, valid, and sanitized for open distribution!")
