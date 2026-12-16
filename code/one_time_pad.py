"""One-time pad on letters: add a truly random pad letter to every message letter, mod 26."""
import secrets
import string


def shift(p, k, mode):
    """p = message letter number, k = pad letter number (0..25). mode is 'enc' or 'dec'."""
    return (p + (k if mode == 'enc' else 26 - k)) % 26


def random_pad(length):
    """A pad of random capital letters from the operating system's secure random source."""
    return ''.join(secrets.choice(string.ascii_uppercase) for _ in range(length))


if __name__ == '__main__':
    msg = 'HELLO'
    pad = random_pad(len(msg))
    enc = ''.join(chr(65 + shift(ord(m) - 65, ord(k) - 65, 'enc')) for m, k in zip(msg, pad))
    dec = ''.join(chr(65 + shift(ord(c) - 65, ord(k) - 65, 'dec')) for c, k in zip(enc, pad))
    print(pad, enc, dec)
