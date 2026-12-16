"""AES block cipher — the S-box, round transforms, and the round loop."""

def _rotl(x, n):
    return ((x << n) | (x >> (8 - n))) & 255

SBOX = [0] * 256
INV = [0] * 256


def _build_sbox():
    p = q = 1
    while True:
        p = (p ^ (p << 1) ^ (0x11b if p & 0x80 else 0)) & 255
        q ^= (q << 1) & 255
        q &= 255
        q ^= (q << 2) & 255
        q &= 255
        q ^= (q << 4) & 255
        q &= 255
        if q & 0x80:
            q ^= 0x09
        q &= 255
        SBOX[p] = (q ^ _rotl(q, 1) ^ _rotl(q, 2) ^ _rotl(q, 3) ^ _rotl(q, 4) ^ 0x63) & 255
        if p == 1:
            break
    SBOX[0] = 0x63
    for i, v in enumerate(SBOX):
        INV[v] = i


_build_sbox()

MF = [[2, 3, 1, 1], [1, 2, 3, 1], [1, 1, 2, 3], [3, 1, 1, 2]]
MI = [[14, 11, 13, 9], [9, 14, 11, 13], [13, 9, 14, 11], [11, 13, 9, 14]]
RCON = [1, 2, 4, 8, 16, 32, 64, 128, 0x1b, 0x36]


def _xt(a):
    return ((a << 1) ^ (0x11b if a & 0x80 else 0)) & 255


def gmul(a, b):
    r = 0
    while b:
        if b & 1:
            r ^= a
        a = _xt(a)
        b >>= 1
    return r


def hx(b):
    return format(b, '02x').upper()


def _xor_a(a, b):
    return [x ^ y for x, y in zip(a, b)]


def expand_key(key):
    Nk = len(key) // 4
    Nr = Nk + 6
    W = [key[4 * i:4 * i + 4] for i in range(Nk)]
    for i in range(Nk, 4 * (Nr + 1)):
        t = list(W[i - 1])
        if i % Nk == 0:
            t = [SBOX[b] for b in [t[1], t[2], t[3], t[0]]]
            t[0] ^= RCON[i // Nk - 1]
        elif Nk > 6 and i % Nk == 4:
            t = [SBOX[b] for b in t]
        W.append([b ^ tj for b, tj in zip(W[i - Nk], t)])
    rks = []
    for r in range(Nr + 1):
        rks.append(W[4 * r] + W[4 * r + 1] + W[4 * r + 2] + W[4 * r + 3])
    return rks


def _shift_rows(s, inv):
    out = [0] * 16
    for i in range(16):
        c, r = divmod(i, 4)
        src_c = (c - r if inv else c + r) % 4
        out[i] = s[src_c * 4 + r]
    return out


def _mix_cols(s, inv):
    M = MI if inv else MF
    o = []
    for c in range(4):
        for r in range(4):
            acc = 0
            for j, m in enumerate(M[r]):
                acc ^= gmul(s[c * 4 + j], m)
            o.append(acc)
    return o


def aes(block, key, dec):
    rks = expand_key(key)
    Nr = len(rks) - 1
    ops = []
    s = list(block)

    def push(type_, out, extra=None):
        nonlocal s
        step = {"type": type_, "inp": s, "out": out}
        if extra:
            step.update(extra)
        ops.append(step)
        s = out

    if not dec:
        push('ark', _xor_a(s, rks[0]), {"round": 0, "rk": rks[0]})
        for r in range(1, Nr + 1):
            push('sub', [SBOX[b] for b in s], {"round": r})
            push('shift', _shift_rows(s, False), {"round": r})
            if r < Nr:
                push('mix', _mix_cols(s, False), {"round": r})
            push('ark', _xor_a(s, rks[r]), {"round": r, "rk": rks[r]})
    else:
        push('ark', _xor_a(s, rks[Nr]), {"round": Nr, "rk": rks[Nr]})
        for r in range(Nr - 1, -1, -1):
            push('shift', _shift_rows(s, True), {"round": r, "inv": True})
            push('sub', [INV[b] for b in s], {"round": r, "inv": True})
            push('ark', _xor_a(s, rks[r]), {"round": r, "rk": rks[r]})
            if r > 0:
                push('mix', _mix_cols(s, True), {"round": r, "inv": True})

    return {"out": s, "ops": ops, "rks": rks, "Nr": Nr, "key": key, "inp": block, "dec": dec}
