"""Known-answer tests for every algorithm. Run:  python code/test_all.py   (no packages needed)"""
import hashlib, os, random, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import aes, caesar, des, diffie_hellman, hill, one_time_pad, playfair, rsa, sha256, vigenere


def hexs(b):
    return ''.join(aes.hx(x) for x in b)


# Caesar
assert caesar.encrypt('Attack at dawn!', 3) == 'Dwwdfn dw gdzq!'
assert caesar.decrypt('Dwwdfn dw gdzq!', 3) == 'Attack at dawn!'

# Vigenere (classic LEMON example)
assert vigenere.encrypt('ATTACKATDAWN', 'LEMON') == 'LXFOPVEFRNHR'
assert vigenere.decrypt('LXFOPVEFRNHR', 'LEMON') == 'ATTACKATDAWN'

# Playfair (MONARCHY example)
g = playfair.square('MONARCHY')
pairs = playfair.make_pairs(playfair.clean('Instruments'))
assert ''.join(p['oa'] + p['ob'] for p in (playfair.pair(g, a, b, 1) for a, b in pairs)) == 'GATLMZCLRQXA'
assert ''.join(p['oa'] + p['ob'] for p in (playfair.pair(g, a, b, 4) for a, b in playfair.make_pairs('GATLMZCLRQXA'))) \
    .startswith('INSTRUMENTS'[:6])

# Hill (key GYBNQKURP: ACT -> POH)
K = [[6, 24, 1], [13, 16, 10], [20, 17, 15]]
assert hill.hill([0, 2, 19], K) == [15, 14, 7]
assert hill.hill([15, 14, 7], hill.inverse(K)['inv']) == [0, 2, 19]
assert hill.inverse([[2, 4], [1, 2]]) is None                     # det = 0: no inverse

# AES: FIPS-197 appendix C (128, 192 and 256-bit keys)
pt = list(bytes.fromhex('00112233445566778899aabbccddeeff'))
for size, expected in ((16, '69C4E0D86A7B0430D8CDB78070B4C55A'),
                       (24, 'DDA97CA4864CDFE06EAF70A0EC0D7191'),
                       (32, '8EA2B7CA516745BFEAFC49904B496089')):
    key = list(range(size))
    ct = aes.aes(pt, key)['out']
    assert hexs(ct) == expected
    assert aes.aes(ct, key, True)['out'] == pt

# DES: the classic worked example
key, block = des.from_hex('133457799BBCDFF1'), des.from_hex('0123456789ABCDEF')
ct = des.des(block, key)['out']
assert des.to_hex(ct) == '85E813540F0AB405'
assert des.to_hex(des.des(ct, key, True)['out']) == '0123456789ABCDEF'

# SHA-256: compared with Python's own hashlib
assert sha256.sha('abc')['hex'] == 'ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad'
rnd = random.Random(1)
for n in (0, 1, 55, 56, 63, 64, 65, 200, 1000):
    s = ''.join(rnd.choice('abcXYZ 123\u0627\u4e2d') for _ in range(n))
    assert sha256.sha(s)['hex'] == hashlib.sha256(s.encode()).hexdigest()

# RSA
assert rsa.powmod(65, 17, 3233) == 2790 and rsa.powmod(2790, rsa.modinv(17, 3120), 3233) == 65
assert rsa.is_prime(2 ** 61 - 1) and not rsa.is_prime(561) and not rsa.is_prime(1)
assert rsa.small_factor(3233) == 53 and rsa.euclid(240, 46)['g'] == 2
assert rsa.trace(4, 13, 497)['out'] == pow(4, 13, 497) == 445

# Diffie-Hellman
r = diffie_hellman.exchange(23, 5, 6, 15)
assert (r['A'], r['B'], r['s']) == (8, 19, 2) and diffie_hellman.powmod(r['A'], 15, 23) == 2
assert [n for n in range(30) if diffie_hellman.is_prime(n)] == [2, 3, 5, 7, 11, 13, 17, 19, 23, 29]

# One-time pad
pad = one_time_pad.random_pad(40)
assert len(pad) == 40 and pad.isalpha() and pad.isupper()
assert all(one_time_pad.shift(one_time_pad.shift(p, k, 'enc'), k, 'dec') == p for p in range(26) for k in range(26))

print('All tests passed.')
