#!/usr/bin/env python3
"""Compute and write the repaired 04/08 content (encoding fixed, reformatted once)."""
import os
import re
import sys

sys.stdout.reconfigure(encoding="utf-8", errors="replace")

ROOT = r"C:\Users\harih\codevita\TCS-Code-Vita"
sys.path.insert(0, ROOT)
import fix_encoding as FE
import reformat_problems as RP

TARGETS = [
    r"TCS-TAG-Java-Preparation\04-Sorting-and-Searching\68-81-Sorting-and-Searching-Cpp.md",
    r"TCS-TAG-Java-Preparation\08-Greedy-Algorithms\125-139-Greedy-Algorithms.md",
]


def compute(real_path):
    tmp = ".tmp_04.md" if "04-Sorting" in real_path else ".tmp_08.md"
    with open(os.path.join(ROOT, tmp), "r", encoding="utf-8") as f:
        text = f.read()
    fixed = FE.fix_text(text)
    lines = fixed.split("\n")
    lines, tail = RP.extract_tail(lines)
    chunks = RP.split_chunks(lines)
    header = chunks[0]
    questions = chunks[1:]
    while questions and RP.looks_like_intro_chunk(questions[0]):
        header.extend(questions.pop(0))
    title_line = ""
    intro = []
    for ln in header:
        if ln.strip():
            if not title_line:
                title_line = re.sub(r"^#{1,6}\s*", "", ln.strip())
            else:
                intro.append(ln)
    intro = [ln for ln in intro if not re.match(r"^(Q\d+\s*priority|Let's go bro)", ln, re.IGNORECASE)]
    intro = [ln for ln in intro if not re.match(r"^\d+\.\s+[A-Z][a-z]+(?:\s+[A-Z][a-z]+)*\s*$", ln)]
    intro = [ln for ln in intro if ln.strip() != "---"]
    out = []
    if title_line:
        out.append(f"# {title_line}")
        out.append("")
    if intro:
        out.extend(intro)
        out.append("")
    out.append("---")
    out.append("")
    is_dirty = "04-Sorting-and-Searching" in real_path
    for chunk in questions:
        out.append(RP.render_question(chunk[0], chunk[1:], is_dirty))
    if tail:
        out.append("")
        out.extend(tail)
    result = "\n".join(out).strip() + "\n"
    result = re.sub(r"\n{4,}", "\n\n\n", result)
    return result


for rel in TARGETS:
    real_path = os.path.join(ROOT, rel)
    result = compute(real_path)
    with open(real_path, "w", encoding="utf-8") as f:
        f.write(result)
    qcount = len(re.findall(r"^## (?:Q)?\d+\.\s", result, re.MULTILINE))
    fences = result.count("```")
    print(f"WROTE {rel}  questions={qcount} fences={fences}")

print("REPAIR COMPLETE.")
