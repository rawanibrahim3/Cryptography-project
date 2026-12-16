"""Caesar cipher — shift every letter by a fixed amount."""

def shift(ch, k):
    if not (len(ch) == 1 and ch.isalpha() and ch.isascii()):
        return ch
    base = 65 if ch <= 'Z' else 97
    x = ord(ch) - base
    return chr((x + k + 26) % 26 + base)

def encrypt(text, k):
    return ''.join(shift(ch, k % 26) for ch in text)

def decrypt(text, k):
    return encrypt(text, (26 - k % 26) % 26)
