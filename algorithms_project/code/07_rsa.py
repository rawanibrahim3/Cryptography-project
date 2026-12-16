"""RSA -- modular exponentiation, key math and primality testing."""


def gcd(a, b):
    while b:
        a, b = b, a % b
    return a


def powmod(b, e, m):
    r = 1
    b %= m
    while e > 0:
        if e & 1:
            r = r * b % m
        b = b * b % m
        e >>= 1
    return r


def modinv(a, m):
    r0, r1, s0, s1 = a, m, 1, 0
    while r1:
        q = r0 // r1
        r0, r1 = r1, r0 - q * r1
        s0, s1 = s1, s0 - q * s1
    return (s0 % m + m) % m


def is_prime(n):
    if n < 2:
        return False
    sp = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37]
    for p in sp:
        if n == p:
            return True
        if n % p == 0:
            return False
    d, s = n - 1, 0
    while not (d & 1):
        d >>= 1
        s += 1
    for a in sp:
        x = powmod(a, d, n)
        if x == 1 or x == n - 1:
            continue
        comp = True
        for _ in range(1, s):
            x = x * x % n
            if x == n - 1:
                comp = False
                break
        if comp:
            return False
    return True


def small_factor(n):
    f = 2
    while f * f <= n and f < 2000000:
        if n % f == 0:
            return f
        f += 1
    return None


def euclid(a, b):
    lines = []
    while b > 0:
        q, r = a // b, a % b
        lines.append([a, q, b, r])
        a, b = b, r
    return {"lines": lines, "g": a}


def trace(base, exp, n):
    bits = format(exp, 'b')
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
        steps.append({"bit": ch, "r0": r0, "sq": sq, "mul": mul, "r": r})
    return {"bits": bits, "steps": steps, "out": r}
