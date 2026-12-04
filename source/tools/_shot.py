# -*- coding: utf-8 -*-
"""Headless Chrome screenshot helper: inject a snippet into the game script, then capture PNG."""
import io
import os
import subprocess
import sys
import tempfile

CHROME = r'C:\Program Files\Google\Chrome\Application\chrome.exe'
ANCHOR = '\n})();\n</script>\n</body>'


def shoot(src, snippet, out, w=1400, h=1000, budget=15000):
    s = io.open(src, encoding='utf-8').read()
    if s.count(ANCHOR) != 1:
        raise SystemExit('anchor count %d' % s.count(ANCHOR))
    s = s.replace(ANCHOR, '\n;' + snippet + ANCHOR)
    tmp = os.path.join(os.path.dirname(os.path.abspath(src)), '_shot.html')
    io.open(tmp, 'w', encoding='utf-8').write(s)
    prof = tempfile.mkdtemp(prefix='dshshot')
    url = 'file:///' + tmp.replace('\\', '/')
    cmd = [CHROME, '--headless=new', '--disable-gpu', '--no-sandbox', '--disable-dev-shm-usage',
           '--hide-scrollbars', '--user-data-dir=' + prof, '--virtual-time-budget=%d' % budget,
           '--window-size=%d,%d' % (w, h), '--screenshot=' + os.path.abspath(out), url]
    p = subprocess.run(cmd, capture_output=True, text=True, timeout=180)
    print('rc', p.returncode, 'size', os.path.getsize(out) if os.path.exists(out) else -1)
    if p.returncode:
        print(p.stderr[-800:])


if __name__ == '__main__':
    src, snip, out = sys.argv[1], sys.argv[2], sys.argv[3]
    w = int(sys.argv[4]) if len(sys.argv) > 4 else 1400
    h = int(sys.argv[5]) if len(sys.argv) > 5 else 1000
    shoot(src, io.open(snip, encoding='utf-8').read(), out, w, h)
