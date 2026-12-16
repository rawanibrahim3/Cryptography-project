/* Browser build of code/rsa.py. Same logic as the Python file; kept as JavaScript so the page loads and animates at full speed. */
const RSA = (() => {
  const gcd = (a, b) => { while (b) [a, b] = [b, a % b]; return a; };
  const powmod = (b, e, m) => { let r = 1n; b %= m; while (e > 0n) { if (e & 1n) r = r * b % m; b = b * b % m; e >>= 1n; } return r; };
  function modinv(a, m) {
    let [r0, r1, s0, s1] = [a, m, 1n, 0n];
    while (r1) { const q = r0 / r1; [r0, r1] = [r1, r0 - q * r1]; [s0, s1] = [s1, s0 - q * s1]; }
    return ((s0 % m) + m) % m;
  }
  function isPrime(n) {
    if (n < 2n) return false;
    const sp = [2n, 3n, 5n, 7n, 11n, 13n, 17n, 19n, 23n, 29n, 31n, 37n];
    for (const p of sp) { if (n === p) return true; if (n % p === 0n) return false; }
    let d = n - 1n, s = 0; while (!(d & 1n)) { d >>= 1n; s++; }
    for (const a of sp) {
      let x = powmod(a, d, n); if (x === 1n || x === n - 1n) continue;
      let comp = true; for (let i = 1; i < s; i++) { x = x * x % n; if (x === n - 1n) { comp = false; break; } }
      if (comp) return false;
    }
    return true;
  }
  const smallFactor = n => { for (let f = 2n; f * f <= n && f < 2000000n; f++) if (n % f === 0n) return f; return null; };
  const euclid = (a, b) => { const L = []; while (b > 0n) { const q = a / b, r = a % b; L.push([a, q, b, r]); a = b; b = r; } return { lines: L, g: a }; };
  function trace(base, exp, n) {
    const bits = exp.toString(2); let r = 1n; const steps = [];
    for (const ch of bits) { const r0 = r; r = r * r % n; const sq = r; let mul = null; if (ch === '1') { r = r * base % n; mul = r; } steps.push({ bit: ch, r0, sq, mul, r }); }
    return { bits, steps, out: r };
  }

  return { gcd, powmod, modinv, isPrime, smallFactor, euclid, trace };
})();
