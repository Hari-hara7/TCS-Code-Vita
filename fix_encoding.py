#!/usr/bin/env python3
"""Fix mojibake (UTF-8 bytes misread as cp1252) and strip BOM from all .md files."""
import os
import re

ROOT = r"C:\Users\harih\codevita\TCS-Code-Vita"

# mojibake sequence -> intended character (longer/specific first)
FIXES = [
    ("\u00e2\u2020\u0090", "\u2190"),   # â†\x90 -> ←
    ("\u00e2\u20ac\u201d", "\u2014"),   # â€” -> —
    ("\u00e2\u02c6\u0161", "\u221a"),   # âˆš -> √
    ("\u00e2\u20ac\u201c", "\u2013"),   # â€“ -> –
    ("\u00e2\u2020\u2019", "\u2192"),   # â†’ -> →
    ("\u00e2\u0081\u00bf", "\u207f"),   # â\x81¿ -> ⁿ
    ("\u00e2\u201a\u2122", "\u2099"),   # â‚™ -> ₙ
    ("\u00e2\u2030\u00a5", "\u2265"),   # â‰¥ -> ≥
    ("\u00e2\u20ac\u2122", "\u2019"),   # â€™ -> ’
    ("\u00c3\u2014", "\u00d7"),         # Ã— -> ×
    ("\u00c2\u00b2", "\u00b2"),         # Â² -> ²
    ("\u00c2\u00b7", "\u00b7"),         # Â· -> ·
]


def find_md_files(root):
    result = []
    for dirpath, dirs, files in os.walk(root):
        dirs[:] = [d for d in dirs if d != ".git"]
        for fn in files:
            if fn.lower().endswith(".md"):
                result.append(os.path.join(dirpath, fn))
    return sorted(result)


def fix_text(text):
    # Strip leading BOM
    if text.startswith("\ufeff"):
        text = text[1:]
    for moji, proper in FIXES:
        text = text.replace(moji, proper)
    return text


def main():
    files = find_md_files(ROOT)
    print(f"Found {len(files)} markdown files")
    for p in files:
        with open(p, "r", encoding="utf-8") as f:
            original = f.read()
        fixed = fix_text(original)
        if fixed != original:
            with open(p, "w", encoding="utf-8") as f:
                f.write(fixed)
            print(f"UPDATED {os.path.relpath(p, ROOT)}")
        else:
            print(f"OK      {os.path.relpath(p, ROOT)}")


if __name__ == "__main__":
    main()
