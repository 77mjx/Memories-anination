# -*- coding: utf-8 -*-
"""Zero-error check: capture runtime errors from the built page in headless Chrome."""
import io
import os
import re
import subprocess
import sys
import tempfile

CHROME = r'C:\Program Files\Google\Chrome\Application\chrome.exe'
SRC = sys.argv[1] if len(sys.argv) > 1 else '100bcards-anime.html'
s = io.open(SRC, encoding='utf-8').read()
s = s.replace('<body', '<body data-diag="1" onload=""', 1) if False else s
head = """<script>window.__E=[];window.addEventListener('error',e=>window.__E.push(String(e.message)+' @'+(e.filename||'').split('/').pop()+':'+e.lineno));window.addEventListener('unhandledrejection',e=>window.__E.push('REJECT '+String(e.reason)));</script>"""
anchor = re.search(r'<body[^>]*>', s)
s = s[:anchor.end()] + head + s[anchor.end():]
tail = """<script>window.addEventListener('load',()=>{setTimeout(()=>{document.title='DIAG'+JSON.stringify({errs:window.__E});},1200);});</script>"""
s = s.replace('</body>', tail + '</body>', 1)
p = os.path.join(os.path.dirname(os.path.abspath(SRC)), '_diag.html')
io.open(p, 'w', encoding='utf-8').write(s)
prof = tempfile.mkdtemp(prefix='dshdiag')
url = 'file:///' + p.replace('\\', '/')
cmd = [CHROME, '--headless=new', '--disable-gpu', '--no-sandbox', '--disable-dev-shm-usage',
       '--user-data-dir=' + prof, '--virtual-time-budget=15000', '--dump-dom', url]
r = subprocess.run(cmd, capture_output=True, text=True, timeout=180, encoding='utf-8', errors='replace')
m = re.search(r'<title>(.*?)</title>', r.stdout, re.S)
print('TITLE:', (m.group(1) if m else 'NONE')[:900])
