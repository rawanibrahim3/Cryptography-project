"""Checks that code/*.py (Python) and web/*.js (website) give identical results.

Run:  python tests/compare_js_py.py      (needs Node.js; uses no other packages)
"""
import importlib.util, json, os, random, subprocess, sys, tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
CODE = os.path.join(HERE, '..', 'code')


def load(name):
    spec = importlib.util.spec_from_file_location(name, os.path.join(CODE, name + '.py'))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


MODS = {'Caesar': 'caesar', 'Playfair': 'playfair', 'Vigenere': 'vigenere', 'Hill': 'hill', 'AES': 'aes',
        'DES': 'des', 'RSA': 'rsa', 'SHA256': 'sha256', 'DH': 'diffie_hellman', 'OTP': 'one_time_pad'}
# JavaScript name -> Python name, only where they differ
NAMES = {'makePairs': 'make_pairs', 'mulVec': 'mul_vec', 'isPrime': 'is_prime', 'smallFactor': 'small_factor',
         'expandKey': 'expand_key', 'fromHex': 'from_hex', 'toHex': 'to_hex', 'randomPad': 'random_pad'}

rnd = random.Random(2026)
cases = []


def add(m, f, *args):
    cases.append({'m': m, 'f': f, 'args': list(args)})


def big(n):
    return {'$big': str(n)}


def rtext(n, alphabet):
    return ''.join(rnd.choice(alphabet) for _ in range(n))


LET = 'abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ'
MIX = LET + '  ..,!?-0123456789\u00e9\u0627\u4e2d\U0001F600'
HEXD = '0123456789ABCDEF'

# ---- Caesar ----
for _ in range(300):
    t, k = rtext(rnd.randint(0, 40), MIX), rnd.randint(-60, 60)
    add('Caesar', 'encrypt', t, k)
    add('Caesar', 'decrypt', t, k)
for ch in MIX:
    for k in (-25, -1, 0, 1, 13, 25):
        add('Caesar', 'shift', ch, k)

# ---- Vigenere ----
for _ in range(300):
    t, key = rtext(rnd.randint(0, 50), MIX), rtext(rnd.randint(1, 8), LET)
    add('Vigenere', 'encrypt', t, key)
    add('Vigenere', 'decrypt', t, key)

# ---- Playfair ----
for _ in range(250):
    key, t = rtext(rnd.randint(0, 10), MIX), rtext(rnd.randint(0, 30), MIX)
    add('Playfair', 'clean', t)
    add('Playfair', 'square', key)
    add('Playfair', 'makePairs', ''.join(c for c in t.upper().replace('J', 'I') if 'A' <= c <= 'Z'))
import string
for _ in range(120):
    g = rnd.sample('ABCDEFGHIKLMNOPQRSTUVWXYZ', 25)
    a, b = rnd.sample(g, 2)
    for d in (1, 4):
        add('Playfair', 'pair', g, a, b, d)

# ---- Hill ----
for _ in range(300):
    n = rnd.choice((2, 3))
    M = [[rnd.randint(-30, 60) for _ in range(n)] for _ in range(n)]
    add('Hill', 'det', M)
    add('Hill', 'inverse', M)
    nums = [rnd.randint(0, 25) for _ in range(n * rnd.randint(0, 6))]
    add('Hill', 'hill', nums, M)
    add('Hill', 'mulVec', M, [rnd.randint(0, 25) for _ in range(n)])
    add('Hill', 'mod', rnd.randint(-500, 500))
    add('Hill', 'gcd', rnd.randint(1, 400), rnd.randint(1, 400))

# ---- AES (all three key sizes, encrypt and decrypt) ----
for size in (16, 24, 32):
    for _ in range(25):
        key = [rnd.randint(0, 255) for _ in range(size)]
        blk = [rnd.randint(0, 255) for _ in range(16)]
        add('AES', 'aes', blk, key, False)
        add('AES', 'aes', blk, key, True)
    add('AES', 'expandKey', [rnd.randint(0, 255) for _ in range(size)])
for _ in range(100):
    add('AES', 'gmul', rnd.randint(0, 255), rnd.randint(0, 255))
add('AES', 'hx', 10)

# ---- DES ----
for _ in range(60):
    blk, key = rtext(16, HEXD), rtext(16, HEXD)
    add('DES', 'fromHex', blk)
    bits = [int(c) for h in blk for c in format(int(h, 16), '04b')]
    kbits = [int(c) for h in key for c in format(int(h, 16), '04b')]
    add('DES', 'des', bits, kbits, False)
    add('DES', 'des', bits, kbits, True)
    add('DES', 'toHex', bits)

# ---- SHA-256 ----
for t in ['', 'abc', 'a' * 55, 'a' * 56, 'a' * 64, 'a' * 119, 'The quick brown fox jumps over the lazy dog',
          '\u0645\u0631\u062d\u0628\u0627 \U0001F600 \u4e2d\u6587', rtext(1000, MIX)]:
    add('SHA256', 'sha', t)
for _ in range(60):
    add('SHA256', 'sha', rtext(rnd.randint(0, 200), MIX))

# ---- RSA ----
primes = [2, 3, 61, 53, 7919, 104729, 2**31 - 1, 2**61 - 1, 2**89 - 1, 561, 1105, 3215031751, 1000000007 * 998244353]
for n in primes + [rnd.randint(2, 10**12) for _ in range(120)] + list(range(0, 60)):
    add('RSA', 'isPrime', big(n))
    add('RSA', 'smallFactor', big(max(n, 2)))
for _ in range(120):
    m = rnd.randint(2, 10**15)
    add('RSA', 'powmod', big(rnd.randint(0, 10**9)), big(rnd.randint(0, 10**9)), big(m))
    a = rnd.randint(1, m - 1)
    import math
    if math.gcd(a, m) == 1:
        add('RSA', 'modinv', big(a), big(m))
    add('RSA', 'gcd', big(rnd.randint(1, 10**12)), big(rnd.randint(1, 10**12)))
    add('RSA', 'euclid', big(rnd.randint(1, 10**9)), big(rnd.randint(1, 10**9)))
    add('RSA', 'trace', big(rnd.randint(1, 10**6)), big(rnd.randint(0, 10**6)), big(rnd.randint(2, 10**9)))

# ---- Diffie-Hellman ----
for n in range(0, 200):
    add('DH', 'isPrime', big(n))
for _ in range(100):
    p = rnd.choice([23, 97, 101, 7919, 104729, 1000003])
    add('DH', 'exchange', big(p), big(rnd.randint(2, p - 1)), big(rnd.randint(1, 500)), big(rnd.randint(1, 500)))
    add('DH', 'powmod', big(rnd.randint(0, 10**6)), big(rnd.randint(0, 10**6)), big(p))

# ---- One-time pad ----
for p in range(26):
    for k in range(26):
        for mode in ('enc', 'dec'):
            add('OTP', 'shift', p, k, mode)

# ---------------- run both sides ----------------
with tempfile.NamedTemporaryFile('w', suffix='.json', delete=False, encoding='utf-8') as fh:
    json.dump(cases, fh)
    path = fh.name
js = json.loads(subprocess.run(['node', os.path.join(HERE, 'compare.js'), path], capture_output=True, check=True,
                               text=True, encoding='utf-8').stdout)
os.unlink(path)

libs = {k: load(v) for k, v in MODS.items()}


def unbig(v):
    if isinstance(v, dict) and '$big' in v:
        return int(v['$big'])
    return [unbig(x) for x in v] if isinstance(v, list) else v


def norm(v):
    """Make numbers comparable: JS BigInt arrives as a string, JS and Python integers become strings."""
    if isinstance(v, bool) or v is None:
        return v
    if isinstance(v, int):
        return str(v)
    if isinstance(v, float):
        return str(int(v)) if v == int(v) else v
    if isinstance(v, list):
        return [norm(x) for x in v]
    if isinstance(v, dict):
        return {k: norm(x) for k, x in v.items()}
    return v


bad = {}
for c, jr in zip(cases, js):
    fn = getattr(libs[c['m']], NAMES.get(c['f'], c['f']))
    try:
        pr = fn(*[unbig(a) for a in c['args']])
    except Exception:
        pr = {'error': True}
    if norm(json.loads(jr)) != norm(json.loads(json.dumps(pr))):
        bad.setdefault((c['m'], c['f']), []).append(c['args'])

print('cases compared:', len(cases))
if bad:
    for k, v in bad.items():
        print('MISMATCH', k, len(v), 'e.g.', str(v[0])[:150])
    sys.exit(1)
print('Python and JavaScript give identical results on every case.')
