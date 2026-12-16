// Runs the website's JavaScript (web/*.js) on the test cases and prints the results as JSON.
const fs = require('fs'), path = require('path'), vm = require('vm');
const web = path.join(__dirname, '..', 'web');
const src = fs.readdirSync(web).filter(f => f.endsWith('.js')).sort()
  .map(f => fs.readFileSync(path.join(web, f), 'utf8')).join('\n');
const lib = vm.runInNewContext(src + '\n;({Caesar,Playfair,Vigenere,Hill,AES,DES,RSA,SHA256,DH,OTP})',
  { TextEncoder, crypto: require('crypto').webcrypto });   // the browser globals the page relies on
const cases = JSON.parse(fs.readFileSync(process.argv[2], 'utf8'));
const big = v => (v && typeof v === 'object' && '$big' in v) ? BigInt(v.$big)
  : Array.isArray(v) ? v.map(big) : v;
const plain = (k, v) => typeof v === 'bigint' ? v.toString() : ArrayBuffer.isView(v) ? Array.from(v) : v;
const out = cases.map(c => {
  try { return JSON.stringify(lib[c.m][c.f](...c.args.map(big)), plain); }
  catch (e) { return JSON.stringify({ error: true }); }
});
process.stdout.write(JSON.stringify(out));
