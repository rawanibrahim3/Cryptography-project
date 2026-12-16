"""Playfair cipher: encrypts pairs of letters using a 5x5 square built from a keyword."""

ALPHA = 'ABCDEFGHIKLMNOPQRSTUVWXYZ'          # no J: J is treated as I


def clean(s):
    """Upper-case, J -> I, keep only A-Z."""
    return ''.join(c for c in s.upper().replace('J', 'I') if 'A' <= c <= 'Z')


def square(key):
    """The 25 letters of the square, row by row: keyword first, then the rest of the alphabet."""
    return list(dict.fromkeys(clean(key) + ALPHA))      # dict keeps the first occurrence, in order


def make_pairs(s):
    """Split into pairs. A repeated letter, or a last single letter, gets a filler (X, or Q after X)."""
    out = []
    i = 0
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
    """Encrypt (d = 1) or decrypt (d = 4) one pair on square g and say which rule was used."""
    def place(c):
        i = g.index(c)
        return [i // 5, i % 5]

    r1, c1 = place(a)
    r2, c2 = place(b)
    if r1 == r2:                                    # same row: move along the row
        rule, x, y = 'row', [r1, (c1 + d) % 5], [r2, (c2 + d) % 5]
    elif c1 == c2:                                  # same column: move along the column
        rule, x, y = 'col', [(r1 + d) % 5, c1], [(r2 + d) % 5, c2]
    else:                                           # rectangle: swap the columns
        rule, x, y = 'rect', [r1, c2], [r2, c1]
    return {'a': a, 'b': b, 'pa': [r1, c1], 'pb': [r2, c2], 'rule': rule, 'x': x, 'y': y,
            'oa': g[x[0] * 5 + x[1]], 'ob': g[y[0] * 5 + y[1]]}


if __name__ == '__main__':
    g = square('MONARCHY')
    out = ''.join(p['oa'] + p['ob'] for p in (pair(g, a, b, 1) for a, b in make_pairs(clean('Instruments'))))
    print(out)                  # GATLMZCLRQXA
