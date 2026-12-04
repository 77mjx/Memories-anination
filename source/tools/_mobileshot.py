# -*- coding: utf-8 -*-
"""Screenshot the built page inside a 390x844 iframe so mobile media queries apply
(headless Chrome clamps the real window to ~500px wide)."""
import io
import os
import subprocess
import sys
import tempfile

CHROME = r'C:\Program Files\Google\Chrome\Application\chrome.exe'
src = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else '100bcards-anime.html')
out = sys.argv[2] if len(sys.argv) > 2 else '_p_mobile.png'
w = int(sys.argv[3]) if len(sys.argv) > 3 else 390
h = int(sys.argv[4]) if len(sys.argv) > 4 else 844
if len(sys.argv) > 5 and sys.argv[5].strip():
    ANCHOR = '\n})();\n</script>\n</body>'
    page = io.open(src, encoding='utf-8').read()
    if page.count(ANCHOR) != 1:
        raise SystemExit('anchor count %d' % page.count(ANCHOR))
    snip = io.open(sys.argv[5], encoding='utf-8').read()
    src = os.path.join(os.path.dirname(src), '_mobile_src.html')
    io.open(src, 'w', encoding='utf-8').write(page.replace(ANCHOR, '\n;' + snip + ANCHOR))
html = ('<!doctype html><meta charset="utf-8"><style>html,body{margin:0;background:#e9e5dc}'
        'iframe{display:block;width:%dpx;height:%dpx;border:0}</style>'
        '<iframe src="file:///%s"></iframe>' % (w, h, src.replace('\\', '/')))
p = os.path.join(os.path.dirname(src), '_mobile.html')
io.open(p, 'w', encoding='utf-8').write(html)
prof = tempfile.mkdtemp(prefix='dshmb')
cmd = [CHROME, '--headless=new', '--disable-gpu', '--no-sandbox', '--disable-dev-shm-usage',
       '--hide-scrollbars', '--allow-file-access-from-files',
       '--user-data-dir=' + prof, '--virtual-time-budget=20000',
       '--window-size=%d,%d' % (w + 120, h + 60), '--screenshot=' + os.path.abspath(out),
       'file:///' + p.replace('\\', '/')]
pr = subprocess.run(cmd, capture_output=True, text=True, timeout=180)
print('rc', pr.returncode, 'size', os.path.getsize(out) if os.path.exists(out) else -1)
if pr.returncode:
    print(pr.stderr[-600:])
