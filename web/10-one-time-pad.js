/* Browser build of code/one_time_pad.py. Same logic as the Python file; kept as JavaScript so the page loads and animates at full speed. */
const OTP = (() => {
  const shift = (p, k, mode) => (p + (mode === 'enc' ? k : 26 - k)) % 26;

  function randomPad(length) {
    const buf = new Uint8Array(1);
    let s = '';
    while (s.length < length) {
      crypto.getRandomValues(buf);
      if (buf[0] < 234) s += String.fromCharCode(65 + buf[0] % 26);
    }
    return s;
  }

  return { shift, randomPad };
})();
