/* Browser build of code/caesar.py. Same logic as the Python file; kept as JavaScript so the page loads and animates at full speed. */
const Caesar = (() => {

  function shift(ch, k) {
    if (!/^[A-Za-z]$/.test(ch)) return ch;
    const base = ch <= 'Z' ? 65 : 97;
    const x = ch.charCodeAt(0) - base;
    return String.fromCharCode((x + k + 26) % 26 + base);
  }

  const encrypt = (text, k) => Array.from(text, ch => shift(ch, k % 26)).join('');
  const decrypt = (text, k) => encrypt(text, (26 - k % 26) % 26);

  return { shift, encrypt, decrypt };
})();
