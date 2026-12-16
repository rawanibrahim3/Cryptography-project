/* py-worker.js - runs Python (Pyodide) in an isolated Web Worker.
   Isolation comes from the Content-Security-Policy header that vercel.json attaches to THIS file:
   the worker can only download Python and its libraries from cdn.jsdelivr.net, and cannot reach this site,
   open other connections, or start other workers. If that header is missing, the worker refuses to start. */
'use strict';
var BASE = 'https://cdn.jsdelivr.net/pyodide/v0.26.4/full/';
var MAXL = 500, MAXC = 20000, lines = [], size = 0, cut = false, py = null, queue = Promise.resolve();

function push(s) {
  s = String(s);
  if (cut) return;
  if (lines.length >= MAXL || size + s.length > MAXC) { cut = true; lines.push('...(output truncated)'); return; }
  lines.push(s); size += s.length;
}

/* keep only the last line of a Python error ("NameError: ..."), so no part of the code is echoed back */
function lastLine(er) {
  var m = String((er && er.message) || er).trim().split('\n');
  return m[m.length - 1] || 'Error';
}

async function start() {
  /* safety gate: with the CSP header active this request is blocked; if it succeeds, there is no isolation */
  var open = false;
  try { await fetch(self.location.href, { cache: 'no-store' }); open = true; } catch (e) {}
  if (open) {
    postMessage({ type: 'fatal', error: 'Isolation is not active on this server (vercel.json is missing), so Python was not started and the code was not run.' });
    return;
  }
  importScripts(BASE + 'pyodide.js');
  py = await loadPyodide({ indexURL: BASE });
  postMessage({ type: 'ready' });
}

/* download libraries (numpy, pandas...) that the code imports. Only downloads, nothing is imported or run. */
async function libsFor(code) {
  try { await py.loadPackagesFromImports(code); } catch (e) { /* not a Pyodide library: the run reports it */ }
}

async function handle(d) {
  if (d.cmd === 'preload') {
    /* only plain module names are accepted here, never code */
    var names = (Array.isArray(d.pkgs) ? d.pkgs : []).filter(function (n) { return /^[A-Za-z_]\w*$/.test(n); }).slice(0, 20);
    if (names.length) await libsFor(names.map(function (n) { return 'import ' + n; }).join('\n'));
    return;
  }
  if (d.cmd !== 'run') return;
  lines = []; size = 0; cut = false;
  py.setStdout({ batched: push });
  py.setStderr({ batched: push });
  await libsFor(d.code);
  postMessage({ type: 'running' });
  var g = py.globals.get('dict')();           /* a fresh namespace for every run */
  g.set('__name__', '__main__');
  try {
    await py.runPythonAsync(d.code, { globals: g });
    postMessage({ type: 'done', ok: true, lines: lines });
  } catch (er) {
    postMessage({ type: 'done', ok: false, lines: lines, error: lastLine(er) });
  } finally {
    g.destroy();
  }
}

onmessage = function (e) {
  var d = e.data;
  if (!d || !py) return;
  queue = queue.then(function () { return handle(d); }).catch(function () {});   /* one job at a time */
};

start().catch(function (er) {
  postMessage({ type: 'fatal', error: 'Could not load Python: ' + lastLine(er) });
});
