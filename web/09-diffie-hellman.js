/* Browser build of code/diffie_hellman.py. Same logic as the Python file; kept as JavaScript so the page loads and animates at full speed. */
const DH = (() => {
  function powmod(b, e, m) {
    let r = 1n;
    b %= m;
    while (e > 0n) {
      if (e & 1n) r = r * b % m;
      b = b * b % m;
      e >>= 1n;
    }
    return r;
  }

  function isPrime(n) {
    if (n < 2n) return false;
    for (let f = 2n; f * f <= n; f++) if (n % f === 0n) return false;
    return true;
  }

  function exchange(p, g, a, b) {
    const A = powmod(g, a, p);
    const B = powmod(g, b, p);
    return { A, B, s: powmod(B, a, p) };
  }

  return { powmod, isPrime, exchange };
})();
