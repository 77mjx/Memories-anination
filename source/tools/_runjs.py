# -*- coding: utf-8 -*-
"""Inject a JS snippet into the game IIFE, run headless Chrome, print <title>.

Usage: python _runjs.py snippet.js [budget_ms]
"""
import io, json, os, re, subprocess, sys, tempfile

WORK = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(WORK, '100bcards_raw.html')
CHROME = r'C:\Program Files\Google\Chrome\Application\chrome.exe'
ANCHOR = '\n})();\n</script>\n</body>'


def run(src_path, snippet, budget=15000, keep=None):
    html = io.open(src_path, encoding='utf-8', newline='').read()
    if html.count(ANCHOR) != 1:
        raise SystemExit('anchor count=%d' % html.count(ANCHOR))
    out_html = os.path.join(WORK, keep or '_probe.html')
    io.open(out_html, 'w', encoding='utf-8', newline='').write(
        html.replace(ANCHOR, '\n;' + snippet + '\n})();\n</script>\n</body>'))
    dom = os.path.join(WORK, '_probe_dom.html')
    err = os.path.join(WORK, '_probe_err.txt')
    udd = tempfile.mkdtemp(prefix='dshc')
    url = 'file:///' + out_html.replace('\\', '/')
    args = [CHROME, '--headless=new', '--disable-gpu', '--no-sandbox',
            '--disable-dev-shm-usage', '--user-data-dir=' + udd,
            '--virtual-time-budget=%d' % budget, '--dump-dom', url]
    with io.open(dom, 'w', encoding='utf-8') as fo, io.open(err, 'w', encoding='utf-8') as fe:
        subprocess.run(args, stdout=fo, stderr=fe, timeout=180)
    text = io.open(dom, encoding='utf-8', errors='replace').read()
    m = re.search(r'<title>(.*?)</title>', text, re.S)
    title = m.group(1) if m else ''
    errtext = io.open(err, encoding='utf-8', errors='replace').read()
    title = title.replace('&amp;', '&').replace('&lt;', '<').replace('&gt;', '>').replace('&quot;', '"')
    return title, errtext[-3000:]


if __name__ == '__main__':
    snippet = io.open(sys.argv[1], encoding='utf-8').read()
    budget = int(sys.argv[2]) if len(sys.argv) > 2 else 15000
    title, err = run(SRC, snippet, budget)
    print('TITLE_LEN', len(title))
    print(title)
    if err.strip():
        print('STDERR_TAIL', err)
