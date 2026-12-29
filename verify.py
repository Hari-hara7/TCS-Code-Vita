import sys, re
sys.stdout.reconfigure(encoding="utf-8", errors="replace")
files = [
    r".\TCS-TAG-Java-Preparation\04-Sorting-and-Searching\68-81-Sorting-and-Searching-Cpp.md",
    r".\TCS-TAG-Java-Preparation\05-Two-Pointers-and-Sliding-Window\82-94-Two-Pointers-and-Sliding-Window-Cpp.md",
    r".\TCS-TAG-Java-Preparation\06-Hashing-and-Maps\95-105-Hashing-and-Maps.md",
    r".\TCS-TAG-Java-Preparation\07-Recursion-and-Backtracking\106-120-Recursion-and-Backtracking.md",
    r".\TCS-TAG-Java-Preparation\08-Greedy-Algorithms\125-139-Greedy-Algorithms.md",
]
for p in files:
    t = open(p, encoding="utf-8").read()
    qs = re.findall(r"^## (Q?\d+\..*)", t, re.M)
    codes = t.count("```")
    print(f"{p.split(chr(92))[-1]}: questions={len(qs)} code_fences={codes}")
    for q in qs[:2]:
        print("   ", q)
    if len(qs) > 2:
        print("   ...", qs[-1])
