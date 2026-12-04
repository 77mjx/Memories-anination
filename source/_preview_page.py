# -*- coding: utf-8 -*-
"""Render a static preview page of the anime roster (no game engine needed)."""
import importlib.util
import io
import math
import os
import random

WORK = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(WORK, 'anime-preview.html')

RAR = ['N', 'R', 'SR', 'SSR', 'UR']
CC = {'N': '#9aa0ad', 'R': '#4d8dff', 'SR': '#a45bff', 'SSR': '#e0a72c', 'UR': '#ff5f8f'}
GROUP = {'CN': 'cn', 'JP': 'jp', 'US': 'us'}
GNAME = {'base': '基础包', 'cn': '国漫包', 'jp': '日漫包', 'us': '美漫包', 'other': '其他包', 'gold': '黄金名人包'}
PLACE = {'CN': '中国', 'JP': '日本', 'US': '美国', 'FR': '法国', 'GB': '英国', 'IE': '爱尔兰',
         'ES': '西班牙', 'LV': '拉脱维亚', 'IR': '伊朗', 'AF': '阿富汗', 'IN': '印度',
         'MY': '马来西亚', 'ID': '印度尼西亚', 'KR': '韩国'}
BASE = [52, 66, 78, 89, 95]


def load(name):
    spec = importlib.util.spec_from_file_location(os.path.basename(name)[:-3], os.path.join(WORK, name))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def collect():
    detail = load('_data_detail.py')
    quotes = dict(detail.QUOTES)
    quotes.update(getattr(load('_data_quotes.py'), 'QUOTES', {}) or {})
    looks = dict(getattr(detail, 'LOOK', {}) or {})
    extras = {}
    for f in ('_data_extra_cn.py', '_data_extra_jp.py', '_data_extra_us.py', '_data_extra_other.py'):
        extras.update(getattr(load(f), 'EXTRA', {}))
    works = []
    for fname, region in (('_data_cn1.py', 'CN'), ('_data_cn2.py', 'CN'), ('_data_jp.py', 'JP'),
                          ('_data_us.py', 'US'), ('_data_other.py', 'OTHER')):
        for w in load(fname).WORKS:
            if len(w) == 4:
                works.append((w[0], w[1], list(w[2]), w[3]))
            else:
                works.append((w[0], w[1], list(w[2]), region))
    people, seen = [], set()
    for title, year, cast, country in works:
        for item in list(cast) + list(extras.get(title, [])):
            if len(item) == 5:
                zh, role, g, tier = item[0], item[2], item[3], item[4]
            else:
                zh, role, g, tier = item
            if (zh, title) in seen:
                continue
            seen.add((zh, title))
            look = looks.get(zh + '@' + title) or looks.get(zh) or ['#333333', '#888888', '#ffd23f', '']
            if isinstance(look, str):
                look = [x.strip() for x in look.split(',')]
            look = list(look) + [''] * (4 - len(look))
            q = quotes.get(zh + '@' + title) or quotes.get(zh) or ''
            scores = [max(30, min(99, BASE[tier] + (sum(ord(c) for c in zh) + i * 7 + year) % 9 - 4))
                      for i in range(6)]
            people.append({'name': zh, 'role': role, 'female': g, 'tier': tier, 'work': title,
                           'year': year, 'country': country, 'place': PLACE.get(country, '其他'),
                           'quote': q, 'look': look[:3], 'scores': scores})
    return people


def card(p):
    c = CC[RAR[p['tier']]]
    hair, cloth, trim = p['look']
    bars = ''.join('<span class="bar"><i style="height:%d%%;background:%s"></i></span>'
                   % (p['scores'][i], c) for i in range(6))
    q = p['quote'] or '——'
    return ('<article class="card r{t}" style="--rar:{c}">'
            '<div class="top"><span class="grade">{g}</span><b>{n}</b><span class="score">{s}</span></div>'
            '<p class="meta">《{w}》 · {pl}<br>{y} 年 · {gx}{role}</p>'
            '<p class="quote">{q}</p>'
            '<div class="swatch"><i style="background:{h}"></i><i style="background:{cl}"></i><i style="background:{tr}"></i></div>'
            '<div class="bars">{bars}</div>'
            '<div class="foot"><span>{g}</span><span>{pl}</span></div>'
            '</article>').format(t=p['tier'], c=c, g=RAR[p['tier']], n=p['name'], s=p['scores'][1],
                                 w=p['work'], pl=p['place'], y=p['year'],
                                 gx=('' if p['role'][:1] in ('男', '女') else ('女' if p['female'] else '男')), role=p['role'],
                                 q=q, h=hair, cl=cloth, tr=trim, bars=bars)


PAGE = '''<!doctype html>
<html lang="zh-CN"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Memories-anination · 动漫卡牌一览</title>
<style>
:root{color-scheme:dark}
*{box-sizing:border-box}
body{margin:0;background:radial-gradient(circle at 20% -10%,#242838,#0e1016 60%);color:#e8e9ef;
 font-family:"PingFang SC","Microsoft YaHei","Noto Sans SC",system-ui,sans-serif;padding:28px 20px 60px}
header{max-width:1080px;margin:0 auto 22px}
h1{margin:0;font-size:clamp(22px,4vw,34px);letter-spacing:.06em}
h1 span{color:#d7b25a}
.sub{margin:6px 0 0;color:#a7aebd;font-size:14px}
.stat{margin:12px 0 0;color:#8f97a8;font-size:13px}
.stat b{color:#e8e9ef}
.pack{max-width:1080px;margin:0 auto 26px}
.pack h2{margin:0 0 10px;font-size:15px;letter-spacing:.12em;color:#c9d0de}
.pack h2 em{font-style:normal;color:#6f7686}
.row{display:flex;gap:14px;flex-wrap:wrap}
.card{width:200px;flex:0 0 auto;background:linear-gradient(180deg,#1b1f2b,#151821);
 border:1px solid #2a2f3d;border-top:2px solid var(--rar);border-radius:12px;padding:12px 12px 10px;
 box-shadow:0 8px 22px rgba(0,0,0,.35)}
.card.r3{box-shadow:0 0 22px rgba(224,167,44,.2),0 8px 22px rgba(0,0,0,.4)}
.card.r4{box-shadow:0 0 26px rgba(255,95,143,.28),0 8px 22px rgba(0,0,0,.45)}
.top{display:flex;align-items:baseline;gap:6px}
.grade{font-size:11px;font-weight:700;color:#12131a;background:var(--rar);border-radius:4px;padding:1px 5px}
.top b{font-size:16px;flex:1;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
.score{font-size:20px;font-weight:700;color:var(--rar);font-variant-numeric:tabular-nums}
.meta{margin:8px 0 0;font-size:11px;line-height:1.5;color:#98a0b0}
.quote{margin:8px 0 0;font-size:11px;line-height:1.5;color:#cfd4de;border-left:2px solid var(--rar);
 padding:4px 7px;background:rgba(255,255,255,.03);min-height:40px}
.swatch{display:flex;gap:6px;margin:9px 0 0}
.swatch i{height:12px;border-radius:3px;flex:1}
.bars{display:flex;gap:4px;margin:9px 0 0;align-items:flex-end;height:46px}
.bar{flex:1;height:100%;background:#232838;border-radius:3px;display:flex;align-items:flex-end}
.bar i{display:block;width:100%;border-radius:3px}
.foot{display:flex;justify-content:space-between;margin:9px 0 0;font-size:10px;color:#79808f}
footer{max-width:1080px;margin:8px auto 0;color:#6d7584;font-size:12px;line-height:1.7}
</style></head><body>
<header>
<h1>Memories-anination <span>· 动漫卡牌一览</span></h1>
<p class="sub">304 部作品 · 人物卡预览（游戏内为像素形象 + 作品对应场景）</p>
<p class="stat">角色 <b>__COUNT__</b> 人 · __TIERS__</p>
</header>
__CARDS__
<footer>此页为名册预览，非游戏本体。游戏文件：100bcards-anime.html（含卡包、抽卡、图鉴与像素立绘）。</footer>
</body></html>'''


def main():
    people = collect()
    rnd = random.Random(2026)
    pools = {'base': people, 'gold': [p for p in people if p['tier'] >= 3]}
    for g in ('cn', 'jp', 'us'):
        pools[g] = [p for p in people if GROUP.get(p['country']) == g]
    pools['other'] = [p for p in people if p['country'] not in GROUP]
    packs = []
    for key in ('base', 'cn', 'jp', 'us', 'other', 'gold'):
        pool = pools[key] or people
        picks = rnd.sample(pool, min(5 if key == 'gold' else 3, len(pool)))
        packs.append('<section class="pack"><h2>%s <em>%s</em></h2><div class="row">%s</div></section>'
                     % (GNAME[key], ' · '.join(RAR[p['tier']] for p in picks),
                        ''.join(card(p) for p in picks)))
    counts = [sum(1 for p in people if p['tier'] == t) for t in range(5)]
    html = (PAGE.replace('__CARDS__', '\n'.join(packs))
            .replace('__COUNT__', str(len(people)))
            .replace('__TIERS__', 'N %d / R %d / SR %d / SSR %d / UR %d'
                     % (counts[0], counts[1], counts[2], counts[3], counts[4])))
    io.open(OUT, 'w', encoding='utf-8', newline='').write(html)
    print('wrote', OUT, 'people', len(people))


if __name__ == '__main__':
    main()
