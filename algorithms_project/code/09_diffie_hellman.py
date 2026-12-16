"""Diffie-Hellman key exchange -- modular exponentiation over a shared prime."""


def powmod(b, e, m):
    r = 1
    b %= m
    while e > 0:
        if e & 1:
            r = r * b % m
        b = b * b % m
        e >>= 1
    return r


def is_prime(n):
    if n < 2:
        return False
    f = 2
    while f * f <= n:
        if n % f == 0:
            return False
        f += 1
    return True


def exchange(p, g, a, b):
    A = powmod(g, a, p)
    B = powmod(g, b, p)
    return {"A": A, "B": B, "s": powmod(B, a, p)}
