# -*- coding: utf-8 -*-
"""Run a JS snippet against an arbitrary built HTML file via headless Chrome."""
import io
import sys
import _runjs

src = sys.argv[1]
snip = io.open(sys.argv[2], encoding='utf-8').read()
budget = int(sys.argv[3]) if len(sys.argv) > 3 else 20000
title, err = _runjs.run(src, snip, budget)
print('TITLE_LEN', len(title))
print(title)
if err.strip():
    print('STDERR_TAIL', err[-2000:])
