"""One-Time Pad -- add a truly random pad to the message, letter by letter."""
import secrets


def shift(p, k, mode):
    return (p + (k if mode == 'enc' else 26 - k)) % 26


def random_pad(length):
    s = ''
    while len(s) < length:
        b = secrets.randbelow(256)
        if b < 234:
            s += chr(65 + b % 26)
    return s
