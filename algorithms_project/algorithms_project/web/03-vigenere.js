/* Browser build of code/vigenere.py. Same logic as the Python file; kept as JavaScript so the page loads and animates at full speed. */
const Vigenere = (() => {
  const num = ch => ch.toUpperCase().charCodeAt(0) - 65;

  function shift(ch, k, sign) {
    if (!/^[A-Za-z]$/.test(ch)) return ch;
    const base = ch <= 'Z' ? 65 : 97;
    return String.fromCharCode((num(ch) + sign * k + 26) % 26 + base);
  }

  function run(text, key, sign) {
    let i = 0;
    return Array.from(text, ch =>
      /^[A-Za-z]$/.test(ch) ? shift(ch, num(key[i++ % key.length]), sign) : ch).join('');
  }

  return { shift, encrypt: (t, k) => run(t, k, 1), decrypt: (t, k) => run(t, k, -1) };
})();
