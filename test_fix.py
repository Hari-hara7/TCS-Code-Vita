import os

# Sample of mojibake text exactly as seen in files
samples = [
    "divisors up to \u00e2\u02c6\u0161N",           # should be "divisors up to \u221aN" (sqrt)
    "TCS TAG \u00e2\u20ac\u201c Sorting and Search",  # should be "TCS TAG \u2013 Sorting" (en dash?)
    "Time: O(n \u00c2\u00b2)",                         # should be "Time: O(n \u00b2)" (squared)
    "Fixed suffix grows \u00e2\u2020\u0090",           # should be "Fixed suffix grows \u2190" (left arrow)
    "O(2\u00e2\u0081\u00bf) approximately",            # should be "O(2\u207f)" (superscript n)
    "6. Hashing and Maps \u00e2\u20ac\u201d Java 21",   # should be "6. Hashing and Maps \u2014 Java 21"
]

for s in samples:
    print("BEFORE:", repr(s))
    try:
        fixed = s.encode("cp1252").decode("utf-8")
        print("AFTER :", repr(fixed))
    except Exception as e:
        print("cp1252 FAILED:", e)
    print("----")
