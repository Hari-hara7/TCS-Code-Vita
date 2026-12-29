#!/usr/bin/env python3
"""Reformat the 5 problem-specific .md files into clean markdown.

- H1 title
- ## Q##. Title per question
- **Approach:** line
- fenced ```java / ```cpp code block
- **Output:** (inline or fenced text block)
- **Time:** / **Space:**
- Assumption / Note / Important / TAG tip lines preserved
- Interactive-site garbage removed (04 Cpp)
"""
import os
import re

ROOT = r"C:\Users\harih\codevita\TCS-Code-Vita"

PROBLEM_FILES = [
    r"TCS-TAG-Java-Preparation\04-Sorting-and-Searching\68-81-Sorting-and-Searching-Cpp.md",
    r"TCS-TAG-Java-Preparation\05-Two-Pointers-and-Sliding-Window\82-94-Two-Pointers-and-Sliding-Window-Cpp.md",
    r"TCS-TAG-Java-Preparation\06-Hashing-and-Maps\95-105-Hashing-and-Maps.md",
    r"TCS-TAG-Java-Preparation\07-Recursion-and-Backtracking\106-120-Recursion-and-Backtracking.md",
    r"TCS-TAG-Java-Preparation\08-Greedy-Algorithms\125-139-Greedy-Algorithms.md",
]

GARBAGE_PATTERNS = [
    r"^\s*\d+(\.\d+)?\s*$",            # isolated numbers
    r"^\s*Pass\s+\d",                  # "Pass 1..."
    r"Comparison\s",                   # "Comparison 1 of ..."
    r"^\s*(Sorting|Insertion|Merge)\s*step\s*$",
    r"^\s*Swap\s*$",
    r"^\s*Result:",
    r"Shuffle", r"Give feedback", r"Drag to inspect",
    r"Play through", r"Step once", r"Finish this pass",
    r"Shuffle and restart",
    r"^\s*scan the unsorted suffix\s*$",
    r"^\s*Sorted prefix\s*$",
]


def is_garbage(ln):
    for pat in GARBAGE_PATTERNS:
        if re.search(pat, ln, re.IGNORECASE):
            return True
    return False


def code_start_pat(ln):
    return re.match(
        r"^\s*(#include|import |public |class |using namespace|static |void |int |"
        r"bool |double |float |long |char |vector|PriorityQueue|HashMap|HashSet|"
        r"Arrays\.|String|scanf|printf|cin |cout |System\.out|return |for \(|"
        r"while \(|if \(|\{|String\b)",
        ln,
    )


def detect_lang(code_lines):
    joined = "\n".join(code_lines)
    if "#include" in joined:
        return "cpp"
    if "import java" in joined or "public class" in joined:
        return "java"
    return "text"


def extract_tail(lines):
    """Split off a trailing 'Final revision ...' table section, kept verbatim."""
    for i, ln in enumerate(lines):
        if re.search(r"Final revision", ln, re.IGNORECASE):
            return lines[:i], lines[i:]
    return lines, []


def looks_like_intro_chunk(chunk):
    """A question-chunk with no code block is really intro fluff (e.g. '8. Greedy Algorithms')."""
    return find_code_region(chunk[1:])[0] is None


def split_chunks(lines):
    """Split into [header_chunk, question_chunk, ...] by 'Q##. ' or '##. ' line starts."""
    chunks = []
    cur = []
    for ln in lines:
        if re.match(r"^(?:Q)?\d+\.\s", ln):
            if cur:
                chunks.append(cur)
            cur = [ln]
        else:
            cur.append(ln)
    if cur:
        chunks.append(cur)
    return chunks


def find_code_region(rest):
    """Return (code_start, code_end) indices into rest, or (None, None)."""
    cs = None
    for i, ln in enumerate(rest):
        if code_start_pat(ln):
            cs = i
            break
    if cs is None:
        return None, None
    depth = 0
    ce = len(rest) - 1
    started = False
    for i in range(cs, len(rest)):
        ln = rest[i]
        depth += ln.count("{") - ln.count("}")
        if not started and "{" in ln:
            started = True
        if started and depth <= 0:
            ce = i
            break
    return cs, ce


def post_code_lines(after):
    """Parse lines after code block into output/time/space/notes."""
    out = {"label": None, "lines": [], "time": None, "space": None, "notes": []}
    i = 0
    n = len(after)
    # skip blanks
    while i < n and after[i].strip() == "":
        i += 1
    if i < n and re.match(r"^(Output|Possible Output):\s*$", after[i], re.IGNORECASE):
        out["label"] = after[i].split(":")[0]
        i += 1
        # capture block output until time/space/note/next-question/two blanks
        blank_run = 0
        while i < n:
            ln = after[i]
            if re.match(r"^- (Time|Space):", ln) or re.match(
                r"^(Assumption|Note|Important|TAG tip):", ln
            ) or re.match(r"^Q\d+\.", ln):
                break
            if ln.strip() == "":
                blank_run += 1
                if blank_run >= 2:
                    break
            else:
                blank_run = 0
                out["lines"].append(ln)
            i += 1
    elif i < n and re.match(r"^(Output|Possible Output):\s+\S", after[i], re.IGNORECASE):
        m = re.match(r"^(Output|Possible Output):\s+(.*)$", after[i], re.IGNORECASE)
        out["label"] = m.group(1)
        out["lines"] = [m.group(2)]
        i += 1
    # time / space / notes
    while i < n:
        ln = after[i]
        m = re.match(r"^-?\s*Time:\s*(.*)$", ln)
        if m:
            out["time"] = m.group(1).strip()
            i += 1
            continue
        m = re.match(r"^-?\s*Space:\s*(.*)$", ln)
        if m:
            out["space"] = m.group(1).strip()
            i += 1
            continue
        for key in ("Assumption", "Note", "Important", "TAG tip"):
            m = re.match(rf"^{key}:\s*(.*)$", ln)
            if m:
                out["notes"].append((key, m.group(1).strip()))
                i += 1
                break
        else:
            i += 1
    return out


def render_question(title, rest, is_dirty):
    lines = [f"## {title.strip()}"]
    # description / approach lines before code
    cs, ce = find_code_region(rest)
    if cs is None:
        # no code: treat all as description
        desc = rest
        code_lines = []
        after = []
    else:
        desc = rest[:cs]
        code_lines = rest[cs : ce + 1]
        after = rest[ce + 1 :]

    # build approach
    approach_lines = []
    for ln in desc:
        s = ln.strip()
        if s == "":
            continue
        if s.startswith("Approach:"):
            approach_lines.append(s[len("Approach:"):].strip())
        elif is_dirty and is_garbage(s):
            continue
        else:
            approach_lines.append(s)
    # For dirty files, keep only the first clean description sentence(s) as approach
    if is_dirty and approach_lines:
        approach_lines = approach_lines[:1]
    if approach_lines:
        lines.append("")
        lines.append("**Approach:** " + " ".join(approach_lines))

    # code block
    if code_lines:
        lang = detect_lang(code_lines)
        lines.append("")
        lines.append(f"```{lang}")
        lines.extend(cl.rstrip() for cl in code_lines)
        lines.append("```")

    # post-code
    pc = post_code_lines(after)
    if pc["label"]:
        lines.append("")
        if pc["lines"]:
            lines.append(f"**{pc['label']}:**")
            lines.append("")
            lines.append("```text")
            lines.extend(pc["lines"])
            lines.append("```")
        else:
            if pc["lines"]:
                lines.append(f"**{pc['label']}:** {pc['lines'][0]}")
            else:
                lines.append(f"**{pc['label']}:**")
    if pc["time"]:
        lines.append("")
        lines.append(f"**Time:** {pc['time']}")
    if pc["space"]:
        lines.append("")
        lines.append(f"**Space:** {pc['space']}")
    for key, val in pc["notes"]:
        lines.append("")
        lines.append(f"**{key}:** {val}")
    lines.append("")
    return "\n".join(lines)


def reformat_file(path):
    with open(path, "r", encoding="utf-8") as f:
        text = f.read()
    lines = text.split("\n")
    # Keep a trailing revision table verbatim (its rows look like questions).
    lines, tail = extract_tail(lines)
    chunks = split_chunks(lines)
    if not chunks:
        return
    header = chunks[0]
    questions = chunks[1:]

    # Fold leading question-chunks without code into the header/intro.
    # These are topic labels (e.g. "8. Greedy Algorithms"), not real questions.
    while questions and looks_like_intro_chunk(questions[0]):
        header.extend(questions.pop(0))

    # Determine H1 from header: first non-empty line (strip existing header markers)
    title_line = ""
    intro = []
    for ln in header:
        if ln.strip():
            if not title_line:
                title_line = re.sub(r"^#{1,6}\s*", "", ln.strip())
            else:
                intro.append(ln)
    # drop fluff intro lines
    intro = [ln for ln in intro if not re.match(r"^(Q\d+\s*priority|Let's go bro)", ln, re.IGNORECASE)]
    intro = [ln for ln in intro if not re.match(r"^\d+\.\s+[A-Z][a-z]+(?:\s+[A-Z][a-z]+)*\s*$", ln)]
    intro = [ln for ln in intro if ln.strip() != "---"]

    is_dirty = "04-Sorting-and-Searching" in path

    out = []
    if title_line:
        out.append(f"# {title_line}")
        out.append("")
    if intro:
        out.extend(intro)
        out.append("")
    out.append("---")
    out.append("")

    for chunk in questions:
        out.append(render_question(chunk[0], chunk[1:], is_dirty))

    if tail:
        out.append("")
        out.extend(tail)

    result = "\n".join(out).strip() + "\n"
    # collapse excessive blank lines
    result = re.sub(r"\n{4,}", "\n\n\n", result)
    with open(path, "w", encoding="utf-8") as f:
        f.write(result)
    print(f"REFORMATTED {os.path.relpath(path, ROOT)}")


def main():
    for rel in PROBLEM_FILES:
        reformat_file(os.path.join(ROOT, rel))


if __name__ == "__main__":
    main()
