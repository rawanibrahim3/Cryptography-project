/* Browser build of code/playfair.py. Same logic as the Python file; kept as JavaScript so the page loads and animates at full speed. */
const Playfair = (() => {
  const ALPHA = 'ABCDEFGHIKLMNOPQRSTUVWXYZ';
  const clean = s => s.toUpperCase().replace(/J/g, 'I').replace(/[^A-Z]/g, '');

  const square = key => [...new Set(clean(key) + ALPHA)];

  function makePairs(s) {
    const out = [];
    let i = 0;
    while (i < s.length) {
      const a = s[i], b = s[i + 1], filler = a === 'X' ? 'Q' : 'X';
      if (b === undefined || a === b) { out.push([a, filler]); i += 1; }
      else { out.push([a, b]); i += 2; }
    }
    return out;
  }

  function pair(g, a, b, d) {
    const place = c => [Math.floor(g.indexOf(c) / 5), g.indexOf(c) % 5];
    const [r1, c1] = place(a), [r2, c2] = place(b);
    let rule, x, y;
    if (r1 === r2)      { rule = 'row';  x = [r1, (c1 + d) % 5]; y = [r2, (c2 + d) % 5]; }
    else if (c1 === c2) { rule = 'col';  x = [(r1 + d) % 5, c1]; y = [(r2 + d) % 5, c2]; }
    else                { rule = 'rect'; x = [r1, c2];           y = [r2, c1]; }
    return { a, b, pa: [r1, c1], pb: [r2, c2], rule, x, y, oa: g[x[0] * 5 + x[1]], ob: g[y[0] * 5 + y[1]] };
  }

  return { clean, square, makePairs, pair };
})();
