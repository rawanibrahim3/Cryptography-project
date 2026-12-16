"""Playfair cipher — a 5x5 letter square, letters hidden in pairs."""

ALPHA = 'ABCDEFGHIKLMNOPQRSTUVWXYZ'  # no J (merged with I)

def clean(s):
    s = s.upper().replace('J', 'I')
    return ''.join(c for c in s if c.isalpha())

def square(key):
    seen, out = set(), []
    for c in clean(key) + ALPHA:
        if c not in seen:
            seen.add(c)
            out.append(c)
    return out

def make_pairs(s):
    out, i = [], 0
    while i < len(s):
        a = s[i]
        b = s[i + 1] if i + 1 < len(s) else None
        filler = 'Q' if a == 'X' else 'X'
        if b is None or a == b:
            out.append([a, filler])
            i += 1
        else:
            out.append([a, b])
            i += 2
    return out

def pair(g, a, b, d):
    def place(c):
        idx = g.index(c)
        return idx // 5, idx % 5
    r1, c1 = place(a)
    r2, c2 = place(b)
    if r1 == r2:
        rule = 'row'; x = (r1, (c1 + d) % 5); y = (r2, (c2 + d) % 5)
    elif c1 == c2:
        rule = 'col'; x = ((r1 + d) % 5, c1); y = ((r2 + d) % 5, c2)
    else:
        rule = 'rect'; x = (r1, c2); y = (r2, c1)
    return {"a": a, "b": b, "pa": [r1, c1], "pb": [r2, c2], "rule": rule,
            "x": list(x), "y": list(y),
            "oa": g[x[0] * 5 + x[1]], "ob": g[y[0] * 5 + y[1]]}
