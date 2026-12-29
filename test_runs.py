import os, re, sys

# Make stdout safe for cp1252 console
sys.stdout.reconfigure(encoding="utf-8", errors="replace")

files = [
    r".\TCS-TAG-Java-Preparation\04-Sorting-and-Searching\68-81-Sorting-and-Searching-Cpp.md",
    r".\TCS-TAG-Java-Preparation\05-Two-Pointers-and-Sliding-Window\82-94-Two-Pointers-and-Sliding-Window-Cpp.md",
    r".\TCS-TAG-Java-Preparation\06-Hashing-and-Maps\95-105-Hashing-and-Maps.md",
    r".\TCS-TAG-Java-Preparation\07-Recursion-and-Backtracking\106-120-Recursion-and-Backtracking.md",
    r".\TCS-TAG-Java-Preparation\08-Greedy-Algorithms\125-139-Greedy-Algorithms.md",
    r".\TCS-TAG-Java-Preparation\01-Basic-Mathematics-and-Number-Theory\README.md",
]

pat = re.compile(r"[^\x00-\x7f]+")
for p in files:
    t = open(p, encoding="utf-8").read()
    print("=====", p)
    seen = {}
    for m in pat.finditer(t):
        s = m.group()
        seen.setdefault(s, 0)
        seen[s] += 1
    for s, n in seen.items():
        print(f"  x{n}  RUN {s!r}  ordinals={[hex(ord(c)) for c in s]}")
