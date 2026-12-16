"""AES (128 / 192 / 256-bit keys) written step by step so every round can be shown.

State and keys are lists of byte values (0..255). The state is column-major:
index = column * 4 + row, exactly like the FIPS-197 standard.
"""

# ---- S-box, built from the maths instead of being typed in ----
SBOX = [0] * 256
INV = [0] * 256


def _build_sbox():
    def rotl(x, n):
        return ((x << n) | (x >> (8 - n))) & 255

    p = q = 1
    while True:
        p = (p ^ (p << 1) ^ (0x11b if p & 0x80 else 0)) & 255       # p = p * 3 in GF(2^8)
        q = (q ^ (q << 1)) & 255                                     # q = q / 3 in GF(2^8)
        q = (q ^ (q << 2)) & 255
        q = (q ^ (q << 4)) & 255
        if q & 0x80:
            q ^= 0x09
        SBOX[p] = (q ^ rotl(q, 1) ^ rotl(q, 2) ^ rotl(q, 3) ^ rotl(q, 4) ^ 0x63) & 255
        if p == 1:
            break
    SBOX[0] = 0x63
    for i, v in enumerate(SBOX):
        INV[v] = i


_build_sbox()


def xt(a):
    """Multiply by x (i.e. by 2) in GF(2^8)."""
    return ((a << 1) ^ (0x11b if a & 0x80 else 0)) & 255


def gmul(a, b):
    """Multiply two bytes in GF(2^8)."""
    r = 0
    while b:
        if b & 1:
            r ^= a
        a = xt(a)
        b >>= 1
    return r


MF = [[2, 3, 1, 1], [1, 2, 3, 1], [1, 1, 2, 3], [3, 1, 1, 2]]               # MixColumns
MI = [[14, 11, 13, 9], [9, 14, 11, 13], [13, 9, 14, 11], [11, 13, 9, 14]]   # InvMixColumns
RCON = [1, 2, 4, 8, 16, 32, 64, 128, 0x1b, 0x36]


def hx(b):
    return format(b, '02X')


def xor_a(a, b):
    return [v ^ b[i] for i, v in enumerate(a)]


def expand_key(key):
    """Key schedule: returns the list of 16-byte round keys."""
    Nk = len(key) // 4
    Nr = Nk + 6
    W = [key[4 * i:4 * i + 4] for i in range(Nk)]
    for i in range(Nk, 4 * (Nr + 1)):
        t = W[i - 1][:]
        if i % Nk == 0:
            t = [SBOX[b] for b in (t[1], t[2], t[3], t[0])]             # RotWord + SubWord
            t[0] ^= RCON[i // Nk - 1]
        elif Nk > 6 and i % Nk == 4:
            t = [SBOX[b] for b in t]
        W.append([b ^ t[j] for j, b in enumerate(W[i - Nk])])
    return [W[4 * r] + W[4 * r + 1] + W[4 * r + 2] + W[4 * r + 3] for r in range(Nr + 1)]


def shift_rows(s, inv):
    out = []
    for i in range(16):
        c, r = i // 4, i % 4
        out.append(s[(((c - r + 4) if inv else (c + r)) % 4) * 4 + r])
    return out


def mix_cols(s, inv):
    M = MI if inv else MF
    out = []
    for c in range(4):
        for r in range(4):
            acc = 0
            for j, m in enumerate(M[r]):
                acc ^= gmul(s[c * 4 + j], m)
            out.append(acc)
    return out


def aes(block, key, dec=False):
    """Encrypt (or decrypt) one 16-byte block and record every operation in 'ops'."""
    rks = expand_key(key)
    Nr = len(rks) - 1
    ops = []
    state = block[:]

    def push(kind, out, **extra):
        nonlocal state
        ops.append({'type': kind, 'inp': state, 'out': out, **extra})
        state = out

    if not dec:
        push('ark', xor_a(state, rks[0]), round=0, rk=rks[0])
        for r in range(1, Nr + 1):
            push('sub', [SBOX[b] for b in state], round=r)
            push('shift', shift_rows(state, False), round=r)
            if r < Nr:
                push('mix', mix_cols(state, False), round=r)
            push('ark', xor_a(state, rks[r]), round=r, rk=rks[r])
    else:
        push('ark', xor_a(state, rks[Nr]), round=Nr, rk=rks[Nr])
        for r in range(Nr - 1, -1, -1):
            push('shift', shift_rows(state, True), round=r, inv=True)
            push('sub', [INV[b] for b in state], round=r, inv=True)
            push('ark', xor_a(state, rks[r]), round=r, rk=rks[r])
            if r > 0:
                push('mix', mix_cols(state, True), round=r, inv=True)
    return {'out': state, 'ops': ops, 'rks': rks, 'Nr': Nr, 'key': key, 'inp': block, 'dec': dec}


if __name__ == '__main__':
    # FIPS-197 appendix C.1 test vector
    key = list(bytes.fromhex('000102030405060708090a0b0c0d0e0f'))
    pt = list(bytes.fromhex('00112233445566778899aabbccddeeff'))
    ct = aes(pt, key)['out']
    print(''.join(hx(b) for b in ct))                        # 69C4E0D86A7B0430D8CDB78070B4C55A
    print(aes(ct, key, True)['out'] == pt)                   # True
