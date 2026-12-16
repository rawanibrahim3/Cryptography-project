"""Diffie-Hellman key exchange with small numbers (for teaching)."""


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
    """Trial division."""
    if n < 2:
        return False
    f = 2
    while f * f <= n:
        if n % f == 0:
            return False
        f += 1
    return True


def exchange(p, g, a, b):
    """Alice sends A = g^a, Bob sends B = g^b, and both end up with the same secret s."""
    A = powmod(g, a, p)
    B = powmod(g, b, p)
    return {'A': A, 'B': B, 's': powmod(B, a, p)}


if __name__ == '__main__':
    r = exchange(23, 5, 6, 15)
    print(r, powmod(r['A'], 15, 23))    # both sides get the same secret: 2
