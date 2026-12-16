algorithms_project
==================
code/   The algorithms, written in Python (this is the implementation).
        Run any file to see a demo:        python code/aes.py
        Run all the known-answer tests:    python code/test_all.py
web/    The same algorithms in JavaScript, loaded by playground.html so the page stays fast.
        The animations / interface (playground.html, algorithms.html) are JavaScript.
tests/  python tests/compare_js_py.py  checks that code/*.py and web/*.js give identical results
        (needs Node.js; about 7,700 test cases).
