/* Browser build of code/hill.py. Same logic as the Python file; kept as JavaScript so the page loads and animates at full speed. */
const Hill = (() => {
  const mod = (a, m = 26) => ((a % m) + m) % m;
  const gcd = (a, b) => b ? gcd(b, a % b) : Math.abs(a);

  function det(M) {
    if (M.length === 2) return M[0][0] * M[1][1] - M[0][1] * M[1][0];
    return M[0][0] * (M[1][1] * M[2][2] - M[1][2] * M[2][1])
         - M[0][1] * (M[1][0] * M[2][2] - M[1][2] * M[2][0])
         + M[0][2] * (M[1][0] * M[2][1] - M[1][1] * M[2][0]);
  }

  function adj(M) {
    if (M.length === 2) return [[M[1][1], -M[0][1]], [-M[1][0], M[0][0]]];
    const A = [[0, 0, 0], [0, 0, 0], [0, 0, 0]];
    for (let i = 0; i < 3; i++) for (let j = 0; j < 3; j++) {
      const r = [0, 1, 2].filter(x => x !== i), c = [0, 1, 2].filter(x => x !== j);
      const minor = M[r[0]][c[0]] * M[r[1]][c[1]] - M[r[0]][c[1]] * M[r[1]][c[0]];
      A[j][i] = ((i + j) % 2 ? -1 : 1) * minor;
    }
    return A;
  }

  function inverse(M) {
    const d = mod(det(M));
    for (let di = 1; di < 26; di++)
      if ((d * di) % 26 === 1) return { di, inv: adj(M).map(row => row.map(v => mod(v * di))) };
    return null;
  }

  const mulVec = (M, v) => M.map(row => row.reduce((sum, m, j) => sum + m * v[j], 0));

  function hill(nums, M) {
    const out = [];
    for (let i = 0; i < nums.length; i += M.length)
      out.push(...mulVec(M, nums.slice(i, i + M.length)).map(x => mod(x)));
    return out;
  }

  return { mod, gcd, det, inverse, mulVec, hill };
})();
