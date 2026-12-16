"""RSA helper maths: everything is plain Python integers (any size)."""


def gcd(a, b):
    while b:
        a, b = b, a % b
    return a


def powmod(b, e, m):
    """b**e mod m by square-and-multiply, one bit of e at a time."""
    r = 1
    b %= m
    while e > 0:
        if e & 1:
            r = r * b % m
        b = b * b % m
        e >>= 1
    return r


def modinv(a, m):
    """Inverse of a mod m (extended Euclid)."""
    r0, r1, s0, s1 = a, m, 1, 0
    while r1:
        q = r0 // r1
        r0, r1 = r1, r0 - q * r1
        s0, s1 = s1, s0 - q * s1
    return s0 % m


def is_prime(n):
    """Miller-Rabin with fixed bases (deterministic for every n below 3.3e24)."""
    if n < 2:
        return False
    sp = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37]
    for p in sp:
        if n == p:
            return True
        if n % p == 0:
            return False
    d, s = n - 1, 0
    while not d & 1:
        d >>= 1
        s += 1
    for a in sp:
        x = powmod(a, d, n)
        if x == 1 or x == n - 1:
            continue
        composite = True
        for _ in range(1, s):
            x = x * x % n
            if x == n - 1:
                composite = False
                break
        if composite:
            return False
    return True


def small_factor(n):
    """Smallest factor found by trial division (gives up after 2,000,000)."""
    f = 2
    while f * f <= n and f < 2000000:
        if n % f == 0:
            return f
        f += 1
    return None


def euclid(a, b):
    """Euclid's algorithm, keeping every line [a, q, b, r] so it can be shown step by step."""
    lines = []
    while b > 0:
        q, r = a // b, a % b
        lines.append([a, q, b, r])
        a, b = b, r
    return {'lines': lines, 'g': a}


def trace(base, exp, n):
    """Square-and-multiply, recording what happens for each bit of the exponent."""
    bits = bin(exp)[2:]
    r = 1
    steps = []
    for ch in bits:
        r0 = r
        r = r * r % n
        sq = r
        mul = None
        if ch == '1':
            r = r * base % n
            mul = r
        steps.append({'bit': ch, 'r0': r0, 'sq': sq, 'mul': mul, 'r': r})
    return {'bits': bits, 'steps': steps, 'out': r}


if __name__ == '__main__':
    p, q, e = 61, 53, 17
    n, phi = p * q, (p - 1) * (q - 1)
    d = modinv(e, phi)
    c = powmod(65, e, n)
    print(n, d, c, powmod(c, d, n))     # 3233 2753 2790 65
