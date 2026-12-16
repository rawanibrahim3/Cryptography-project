/* Browser build of code/aes.py. Same logic as the Python file; kept as JavaScript so the page loads and animates at full speed. */
const AES = (() => {
  const SBOX = new Array(256), INV = new Array(256);
  (() => {
    const rotl = (x, n) => ((x << n) | (x >> (8 - n))) & 255;
    let p = 1, q = 1;
    do {
      p = (p ^ (p << 1) ^ (p & 0x80 ? 0x11b : 0)) & 255;
      q = (q ^ (q << 1)) & 255; q = (q ^ (q << 2)) & 255; q = (q ^ (q << 4)) & 255; if (q & 0x80) q ^= 0x09;
      SBOX[p] = (q ^ rotl(q, 1) ^ rotl(q, 2) ^ rotl(q, 3) ^ rotl(q, 4) ^ 0x63) & 255;
    } while (p !== 1);
    SBOX[0] = 0x63;
    SBOX.forEach((v, i) => INV[v] = i);
  })();
  const xt = a => ((a << 1) ^ (a & 0x80 ? 0x11b : 0)) & 255;
  const gmul = (a, b) => { let r = 0; while (b) { if (b & 1) r ^= a; a = xt(a); b >>= 1; } return r; };
  const MF = [[2, 3, 1, 1], [1, 2, 3, 1], [1, 1, 2, 3], [3, 1, 1, 2]];
  const MI = [[14, 11, 13, 9], [9, 14, 11, 13], [13, 9, 14, 11], [11, 13, 9, 14]];
  const RCON = [1, 2, 4, 8, 16, 32, 64, 128, 0x1b, 0x36];
  const hx = b => b.toString(16).padStart(2, '0').toUpperCase();
  const xorA = (a, b) => a.map((v, i) => v ^ b[i]);
  const group8 = h => h.replace(/(.{8})(?=.)/g, '$1 ');

  function expandKey(key) {
    const Nk = key.length / 4, Nr = Nk + 6, W = [];
    for (let i = 0; i < Nk; i++) W.push(key.slice(4 * i, 4 * i + 4));
    for (let i = Nk; i < 4 * (Nr + 1); i++) {
      let t = W[i - 1].slice();
      if (i % Nk === 0) { t = [t[1], t[2], t[3], t[0]].map(b => SBOX[b]); t[0] ^= RCON[i / Nk - 1]; }
      else if (Nk > 6 && i % Nk === 4) t = t.map(b => SBOX[b]);
      W.push(W[i - Nk].map((b, j) => b ^ t[j]));
    }
    const rks = [];
    for (let r = 0; r <= Nr; r++) rks.push([].concat(W[4 * r], W[4 * r + 1], W[4 * r + 2], W[4 * r + 3]));
    return rks;
  }
  const shiftRows = (s, inv) => s.map((_, i) => { const c = Math.floor(i / 4), r = i % 4; return s[((inv ? c - r + 4 : c + r) % 4) * 4 + r]; });
  const mixCols = (s, inv) => {
    const M = inv ? MI : MF, o = [];
    for (let c = 0; c < 4; c++) for (let r = 0; r < 4; r++) o.push(M[r].reduce((acc, m, j) => acc ^ gmul(s[c * 4 + j], m), 0));
    return o;
  };

  function aes(block, key, dec) {
    const rks = expandKey(key), Nr = rks.length - 1, ops = [];
    let s = block.slice();
    const push = (type, out, extra) => { ops.push(Object.assign({ type, inp: s, out }, extra)); s = out; };
    if (!dec) {
      push('ark', xorA(s, rks[0]), { round: 0, rk: rks[0] });
      for (let r = 1; r <= Nr; r++) {
        push('sub', s.map(b => SBOX[b]), { round: r });
        push('shift', shiftRows(s, false), { round: r });
        if (r < Nr) push('mix', mixCols(s, false), { round: r });
        push('ark', xorA(s, rks[r]), { round: r, rk: rks[r] });
      }
    } else {
      push('ark', xorA(s, rks[Nr]), { round: Nr, rk: rks[Nr] });
      for (let r = Nr - 1; r >= 0; r--) {
        push('shift', shiftRows(s, true), { round: r, inv: true });
        push('sub', s.map(b => INV[b]), { round: r, inv: true });
        push('ark', xorA(s, rks[r]), { round: r, rk: rks[r] });
        if (r > 0) push('mix', mixCols(s, true), { round: r, inv: true });
      }
    }
    return { out: s, ops, rks, Nr, key, inp: block, dec };
  }

  return { SBOX, INV, MF, MI, gmul, hx, expandKey, aes };
})();
