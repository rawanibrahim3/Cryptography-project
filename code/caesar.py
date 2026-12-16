"""Caesar cipher: shift every letter by k places in the alphabet."""


def shift(ch, k):
    """Shift one character by k. Anything that is not A-Z / a-z is returned unchanged."""
    if not (len(ch) == 1 and ch.isascii() and ch.isalpha()):
        return ch
    base = 65 if ch <= 'Z' else 97          # 'A' for capitals, 'a' for lower case
    x = ord(ch) - base                       # position in the alphabet, 0..25
    return chr((x + k) % 26 + base)


def encrypt(text, k):
    return ''.join(shift(ch, k % 26) for ch in text)


def decrypt(text, k):
    return encrypt(text, (26 - k % 26) % 26)


if __name__ == '__main__':
    c = encrypt('Attack at dawn!', 3)
    print(c)                    # Dwwdfn dw gdzq!
    print(decrypt(c, 3))        # Attack at dawn!
