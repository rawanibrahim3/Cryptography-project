"""Vigenere cipher: a Caesar cipher whose shift changes with every letter, following a keyword."""


def num(ch):
    return ord(ch.upper()) - 65


def shift(ch, k, sign):
    """Shift one letter by k (sign = +1 to encrypt, -1 to decrypt). Other characters are unchanged."""
    if not (len(ch) == 1 and ch.isascii() and ch.isalpha()):
        return ch
    base = 65 if ch <= 'Z' else 97
    return chr((num(ch) + sign * k) % 26 + base)


def run(text, key, sign):
    out = []
    i = 0
    for ch in text:
        if len(ch) == 1 and ch.isascii() and ch.isalpha():
            out.append(shift(ch, num(key[i % len(key)]), sign))
            i += 1                                  # the key only advances on letters
        else:
            out.append(ch)
    return ''.join(out)


def encrypt(text, key):
    return run(text, key, 1)


def decrypt(text, key):
    return run(text, key, -1)


if __name__ == '__main__':
    c = encrypt('Attack at dawn', 'LEMON')
    print(c)                    # Lxfopv ef rnhr
    print(decrypt(c, 'LEMON'))  # Attack at dawn
