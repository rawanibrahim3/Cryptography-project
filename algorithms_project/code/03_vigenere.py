"""Vigenere cipher — Caesar shift that changes with a repeating keyword."""

def num(ch):
    return ord(ch.upper()) - 65

def shift(ch, k, sign):
    if not (len(ch) == 1 and ch.isalpha() and ch.isascii()):
        return ch
    base = 65 if ch <= 'Z' else 97
    return chr((num(ch) + sign * k + 26) % 26 + base)

def _run(text, key, sign):
    i = 0
    out = []
    for ch in text:
        if len(ch) == 1 and ch.isalpha() and ch.isascii():
            out.append(shift(ch, num(key[i % len(key)]), sign))
            i += 1
        else:
            out.append(ch)
    return ''.join(out)

def encrypt(t, k):
    return _run(t, k, 1)

def decrypt(t, k):
    return _run(t, k, -1)
