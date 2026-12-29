s = "divisors up to \u00e2\u02c6\u0161N"
print("ordinals:", [hex(ord(c)) for c in s])
print("repr:", repr(s))

t = "\u00c2\u00b2"
print("t ordinals:", [hex(ord(c)) for c in t])

u = "\u00e2\u20ac\u201d"
print("u ordinals:", [hex(ord(c)) for c in u])
print("u encode cp1252:", u.encode("cp1252").hex())
