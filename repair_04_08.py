#!/usr/bin/env python3
"""Restore 04/08 to encoding-fixed-unreformatted state, then reformat once."""
import os
import sys

sys.path.insert(0, r"C:\Users\harih\codevita\TCS-Code-Vita")
import reformat_problems as RP
import fix_encoding as FE

ROOT = r"C:\Users\harih\codevita\TCS-Code-Vita"

TMP_TO_REAL = [
    (r".tmp_04.md", r"TCS-TAG-Java-Preparation\04-Sorting-and-Searching\68-81-Sorting-and-Searching-Cpp.md"),
    (r".tmp_08.md", r"TCS-TAG-Java-Preparation\08-Greedy-Algorithms\125-139-Greedy-Algorithms.md"),
]

for tmp, real in TMP_TO_REAL:
    tmp_path = os.path.join(ROOT, tmp)
    real_path = os.path.join(ROOT, real)
    with open(tmp_path, "r", encoding="utf-8") as f:
        text = f.read()
    fixed = FE.fix_text(text)
    with open(real_path, "w", encoding="utf-8") as f:
        f.write(fixed)
    print(f"RESTORED (encoding-fixed) {os.path.relpath(real_path, ROOT)}")

for tmp, real in TMP_TO_REAL:
    real_path = os.path.join(ROOT, real)
    RP.reformat_file(real_path)

print("DONE: 04 and 08 reformatted once from clean source.")
