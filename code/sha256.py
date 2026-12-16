"""SHA-256 written step by step: the padded message, the 64-word schedule and all 64 rounds are kept."""

MASK = 0xFFFFFFFF                                # keep numbers to 32 bits

K = [0x428a2f98,0x71374491,0xb5c0fbcf,0xe9b5dba5,0x3956c25b,0x59f111f1,0x923f82a4,0xab1c5ed5,0xd807aa98,0x12835b01,0x243185be,0x550c7dc3,0x72be5d74,0x80deb1fe,0x9bdc06a7,0xc19bf174,0xe49b69c1,0xefbe4786,0x0fc19dc6,0x240ca1cc,0x2de92c6f,0x4a7484aa,0x5cb0a9dc,0x76f988da,0x983e5152,0xa831c66d,0xb00327c8,0xbf597fc7,0xc6e00bf3,0xd5a79147,0x06ca6351,0x14292967,0x27b70a85,0x2e1b2138,0x4d2c6dfc,0x53380d13,0x650a7354,0x766a0abb,0x81c2c92e,0x92722c85,0xa2bfe8a1,0xa81a664b,0xc24b8b70,0xc76c51a3,0xd192e819,0xd6990624,0xf40e3585,0x106aa070,0x19a4c116,0x1e376c08,0x2748774c,0x34b0bcb5,0x391c0cb3,0x4ed8aa4a,0x5b9cca4f,0x682e6ff3,0x748f82ee,0x78a5636f,0x84c87814,0x8cc70208,0x90befffa,0xa4506ceb,0xbef9a3f7,0xc67178f2]


def rr(x, n):
    """Rotate a 32-bit number right by n bits."""
    return ((x >> n) | (x << (32 - n))) & MASK


def hx(v):
    return format(v & MASK, '08x')


def sha(text):
    msg = text.encode('utf-8')
    ln = len(msg)
    total = ((ln + 9 + 63) >> 6) << 6            # padded length: a multiple of 64 bytes
    m = bytearray(total)
    m[:ln] = msg
    m[ln] = 0x80                                  # a single 1 bit after the message
    m[total - 8:] = (ln * 8).to_bytes(8, 'big')   # message length in bits, in the last 8 bytes
    H = [0x6a09e667, 0xbb67ae85, 0x3c6ef372, 0xa54ff53a, 0x510e527f, 0x9b05688c, 0x1f83d9ab, 0x5be0cd19]
    blocks = []
    for o in range(0, total, 64):
        w = [int.from_bytes(m[o + i * 4:o + i * 4 + 4], 'big') for i in range(16)]
        for i in range(16, 64):                   # message schedule
            x, y = w[i - 15], w[i - 2]
            s0 = rr(x, 7) ^ rr(x, 18) ^ (x >> 3)
            s1 = rr(y, 17) ^ rr(y, 19) ^ (y >> 10)
            w.append((w[i - 16] + s0 + w[i - 7] + s1) & MASK)
        a, b, c, d, e, f, g, h = H
        rounds = []
        for i in range(64):
            t1 = (h + (rr(e, 6) ^ rr(e, 11) ^ rr(e, 25)) + ((e & f) ^ (~e & g)) + K[i] + w[i]) & MASK
            t2 = ((rr(a, 2) ^ rr(a, 13) ^ rr(a, 22)) + ((a & b) ^ (a & c) ^ (b & c))) & MASK
            h, g, f, e, d, c, b, a = g, f, e, (d + t1) & MASK, c, b, a, (t1 + t2) & MASK
            rounds.append([a, b, c, d, e, f, g, h])
        H = [(H[i] + v) & MASK for i, v in enumerate([a, b, c, d, e, f, g, h])]
        blocks.append({'w': w, 'rounds': rounds, 'H': H[:]})
    return {'msg': list(msg), 'padded': list(m), 'blocks': blocks, 'hex': ''.join(hx(v) for v in H)}


if __name__ == '__main__':
    print(sha('abc')['hex'])
    # ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad
