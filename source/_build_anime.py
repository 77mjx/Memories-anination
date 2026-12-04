# -*- coding: utf-8 -*-
"""Build 100bcards-anime.html: turn the card game's people into anime characters
and trim the shop down to six packs (基础包 / 国漫包 / 日漫包 / 美漫包 / 其他包 / 黄金名人包)."""
import importlib.util
import io
import json
import os
import random

WORK = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(WORK, '100bcards_raw.html')
DST = os.path.join(WORK, '100bcards-anime.html')
ABI = os.path.join(WORK, '_abilities.json')

FILES = [('_data_cn1.py', 'CN'), ('_data_cn2.py', 'CN'), ('_data_jp.py', 'JP'),
         ('_data_us.py', 'US'), ('_data_other.py', 'OTHER')]

REGION_OF = {
    'CN': '东亚', 'JP': '东亚', 'KR': '东亚', 'US': '美洲',
    'FR': '欧洲', 'GB': '欧洲', 'IE': '欧洲', 'ES': '欧洲', 'LV': '欧洲',
    'IR': '西亚', 'AF': '西亚', 'IN': '南亚', 'MY': '东南亚', 'ID': '东南亚',
}
PLACE_OF = {
    'CN': '中国', 'JP': '日本', 'KR': '韩国', 'US': '美国',
    'FR': '法国', 'GB': '英国', 'IE': '爱尔兰', 'ES': '西班牙', 'LV': '拉脱维亚',
    'IR': '伊朗', 'AF': '阿富汗', 'IN': '印度', 'MY': '马来西亚', 'ID': '印度尼西亚',
}
BASE_SCORES = [52, 66, 78, 89, 95]

ROLE_TAGS = [
    ('学生', ['好奇心', '专注力', '语言习得']),
    ('少年', ['胆量', '好奇心', '运动模仿']),
    ('男孩', ['胆量', '好奇心', '运动模仿']),
    ('少女', ['同理心', '好奇心', '感染力']),
    ('女孩', ['同理心', '好奇心', '感染力']),
    ('英雄', ['胆量', '领导力', '武术']),
    ('道士', ['谋略', '专注力', '想象力']),
    ('修士', ['谋略', '专注力', '冥想']),
    ('修仙', ['谋略', '专注力', '想象力']),
    ('魂师', ['谋略', '预判', '想象力']),
    ('魔法', ['想象力', '创意联想', '专注力']),
    ('咒术', ['预判', '专注力', '胆量']),
    ('术师', ['谋略', '想象力', '专注力']),
    ('科学家', ['实验设计', '数据分析', '逻辑推理']),
    ('炼金', ['实验设计', '逻辑推理', '创意联想']),
    ('侦探', ['逻辑推理', '专注力', '细心']),
    ('调查', ['逻辑推理', '专注力', '耐心']),
    ('棋', ['逻辑推理', '谋略', '耐心']),
    ('拳击', ['拳击', '耐力', '好胜心']),
    ('篮球', ['篮球', '弹跳力', '合作性']),
    ('排球', ['弹跳力', '合作性', '反应速度']),
    ('足球', ['足球', '耐力', '合作性']),
    ('蹴鞠', ['足球', '耐力', '合作性']),
    ('乒乓', ['乒乓球', '手眼协调', '反应速度']),
    ('赛马', ['耐力', '好胜心', '运动训练']),
    ('赛车', ['驾驶', '反应速度', '手眼协调']),
    ('剑', ['武术', '预判', '胆量']),
    ('忍者', ['追踪', '攀登', '冷静']),
    ('刺客', ['追踪', '冷静', '攀登']),
    ('特工', ['谋略', '冷静', '专注力']),
    ('猎荒', ['追踪', '野外搭建', '胆量']),
    ('猎人', ['追踪', '弓术', '野外搭建']),
    ('赏金', ['追踪', '胆量', '预判']),
    ('偶像', ['歌唱', '感染力', '节奏感']),
    ('歌手', ['歌唱', '感染力', '节奏感']),
    ('主唱', ['歌唱', '感染力', '节奏感']),
    ('歌姬', ['歌唱', '和声感', '感染力']),
    ('演员', ['电影表演', '感染力', '同理心']),
    ('导演', ['导演', '创意联想', '领导力']),
    ('吉他', ['乐器演奏', '节奏感', '音高辨识']),
    ('乐队', ['乐器演奏', '节奏感', '合作性']),
    ('舞', ['舞蹈', '节奏感', '身体协调']),
    ('画家', ['绘画', '色彩辨别', '想象力']),
    ('画师', ['绘画', '色彩辨别', '想象力']),
    ('插画', ['绘画', '色彩辨别', '想象力']),
    ('作家', ['写作', '想象力', '词汇量']),
    ('诗人', ['诗歌', '想象力', '词汇量']),
    ('写作', ['写作', '想象力', '条理性']),
    ('翻译', ['翻译', '语言习得', '词汇量']),
    ('医生', ['影像诊断', '冷静', '同理心']),
    ('医', ['影像诊断', '冷静', '细心']),
    ('护士', ['护理', '同理心', '耐心']),
    ('厨师', ['厨艺', '味觉辨别', '嗅觉辨别']),
    ('料理', ['厨艺', '味觉辨别', '嗅觉辨别']),
    ('食', ['厨艺', '味觉辨别', '嗅觉辨别']),
    ('农', ['耕作', '毅力', '细心']),
    ('耕', ['耕作', '毅力', '细心']),
    ('渔', ['垂钓', '水性', '耐心']),
    ('钓', ['垂钓', '水性', '耐心']),
    ('战士', ['武术', '胆量', '耐力']),
    ('士兵', ['武术', '胆量', '耐力']),
    ('军', ['武术', '胆量', '纪律']),
    ('骑士', ['武术', '胆量', '合作性']),
    ('卫士', ['武术', '胆量', '专注力']),
    ('弓', ['弓术', '手眼协调', '估距']),
    ('海盗', ['航海', '胆量', '领导力']),
    ('航海', ['航海', '导航', '领导力']),
    ('船长', ['航海', '领导力', '冷静']),
    ('飞行', ['飞行', '空间推理', '冷静']),
    ('驾驶', ['驾驶', '反应速度', '手眼协调']),
    ('编程', ['编程', '软件架构', '逻辑推理']),
    ('黑客', ['编程', '信息安全', '逻辑推理']),
    ('工程师', ['机械维修', '电子设计', '逻辑推理']),
    ('机器人', ['机械维修', '电子设计', '自动化']),
    ('机械', ['机械维修', '电子设计', '手眼协调']),
    ('老师', ['教学', '耐心', '说服力']),
    ('教师', ['教学', '耐心', '说服力']),
    ('教授', ['教学', '文献整理', '逻辑推理']),
    ('僧', ['耐心', '专注力', '同理心']),
    ('商', ['交易', '协商', '会计']),
    ('老板', ['交易', '协商', '领导力']),
    ('富豪', ['交易', '谋略', '好胜心']),
    ('公主', ['感染力', '同理心', '礼仪']),
    ('王子', ['领导力', '胆量', '运动训练']),
    ('国王', ['领导力', '谋略', '感染力']),
    ('猫', ['嗅觉辨别', '追踪', '平衡感']),
    ('狗', ['嗅觉辨别', '追踪', '忠诚']),
    ('狼', ['追踪', '胆量', '野外搭建']),
    ('龙', ['胆量', '领导力', '耐力']),
    ('妖', ['想象力', '追踪', '胆量']),
    ('怪', ['胆量', '耐力', '抗压力']),
    ('记者', ['新闻采访', '写作', '口才']),
    ('主持', ['广播主持', '口才', '感染力']),
    ('直播', ['直播主持', '口才', '短视频创作']),
    ('游戏', ['游戏设计', '电子竞技', '专注力']),
    ('电竞', ['电子竞技', '反应速度', '好胜心']),
    ('神', ['领导力', '感染力', '谋略']),
    ('王', ['领导力', '胆量', '感染力']),
    ('兵', ['武术', '纪律', '耐力']),
    ('灵', ['想象力', '同理心', '专注力']),
    ('侠', ['武术', '胆量', '预判']),
    ('武者', ['武术', '耐力', '预判']),
    ('剑客', ['武术', '预判', '冷静']),
]
PAD = ['毅力', '乐观', '幽默感', '同理心', '胆量', '冷静', '好奇心', '耐心', '自律',
       '好胜心', '合作性', '抗压力', '感染力', '说服力', '领导力', '预判', '谋略',
       '细心', '适应力', '条理性', '专注力', '想象力', '反应速度', '身体协调']


def load_mod(name):
    spec = importlib.util.spec_from_file_location(os.path.basename(name)[:-3], os.path.join(WORK, name))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def load(name):
    return load_mod(name).WORKS


def all_works():
    out = []
    for fname, region in FILES:
        for work in load(fname):
            if len(work) == 4:
                title, year, cast, country = work
            else:
                title, year, cast = work
                country = region
            out.append((title, year, list(cast), country))
    return out


def tags_for(zh, role, tier, seed):
    tags = []
    for pat, names in ROLE_TAGS:
        if pat in role:
            for n in names:
                if n not in tags:
                    tags.append(n)
        if len(tags) >= 3:
            break
    rng = random.Random(seed)
    tries = 0
    while len(tags) < 3 and tries < 40:
        tries += 1
        n = rng.choice(PAD)
        if n not in tags:
            tags.append(n)
    while len(tags) > 3:
        tags.pop()
    return tags


def people_rows(known):
    import _art_anime as AA
    det = load_mod('_data_detail.py')
    quotes = dict(load_mod('_data_quotes.py').QUOTES)
    quotes.update(getattr(det, 'QUOTES', {}) or {})
    looks = dict(getattr(det, 'LOOK', {}) or {})
    extras = {}
    for f in ('_data_extra_cn.py', '_data_extra_jp.py', '_data_extra_us.py', '_data_extra_other.py'):
        extras.update(getattr(load_mod(f), 'EXTRA', {}))
    arts, rows, misses, next_id, prio, used = {}, [], {}, 900000001, [], set()
    for wi, (title, year, cast, country) in enumerate(all_works()):
        for ci, item in enumerate(list(cast) + list(extras.get(title, []))):
            if len(item) == 5:
                zh, _en, role, g, tier = item
            else:
                zh, role, g, tier = item
            if (zh, title) in used:
                continue
            used.add((zh, title))
            tags = tags_for(zh, role, tier, zh + title + str(year))
            names = [t for t in tags if t in known]
            for t in tags:
                if t not in known:
                    misses[t] = misses.get(t, 0) + 1
            if not names:
                names = ['毅力']
            jitter = (sum(ord(c) for c in zh) * 7 + year) % 11 - 5
            scores = [max(30, min(99, BASE_SCORES[tier] + (jitter + i * 3) % 9 - 4))
                      for i in range(6)]
            look = looks.get(zh + '@' + title) or looks.get(zh)
            if isinstance(look, str):
                look = [x.strip() for x in look.split(',')]
            if not look:
                a, b, _c = pal_of(zh + title)
                look = (a, b, '#ffd23f', '')
            look = list(look) + [''] * (4 - len(look))
            body, prop = AA.style_of(role, title, look[3])
            hair = AA.hair_of(zh, g, title)
            art = '%s|%s|%s' % (body, hair, prop or '-')
            if art not in arts:
                arts[art] = AA.art(body, hair, prop)
            quote = quotes.get(zh + '@' + title) or quotes.get(zh) or ''
            gm = '' if role[:1] in ('男', '女') else ('女' if g else '男')
            rows.append([next_id, zh, g, REGION_OF[country], PLACE_OF[country], country,
                         title, year, role, tier, names, scores, look[:3], quote, art, AA.scene_of(title), gm])
            prio.append((wi, ci))
            next_id += 1
    arts.setdefault('def', AA.art('casual', 'short', None))
    rebalance(rows, prio)
    for r in rows:                       # scores follow the final (rebalanced) rarity
        jitter = (sum(ord(c) for c in r[1]) * 7 + r[7]) % 11 - 5
        r[11] = [max(30, min(99, BASE_SCORES[r[9]] + (jitter + i * 3) % 9 - 4)) for i in range(6)]
    return rows, misses, arts


def pal_of(seed):
    import colorsys
    h = (sum(ord(c) * (i + 3) for i, c in enumerate(seed)) * 2654435761) % 360
    h2 = (h + 40 + len(seed) * 7) % 360

    def hexc(hh, s, v):
        r, g, b = colorsys.hsv_to_rgb(hh / 360.0, s, v)
        return '#%02x%02x%02x' % (int(r * 255), int(g * 255), int(b * 255))
    return hexc(h, .42, .38), hexc(h2, .55, .66), hexc((h2 + 190) % 360, .7, .82)


def rebalance(rows, prio):
    """Give every region a usable pool at every rarity tier (minor cast members become N/R)."""
    groups = {}
    for i, row in enumerate(rows):
        groups.setdefault(row[5] if row[5] in ('CN', 'JP', 'US') else 'OTHER', []).append(i)
    for key, idxs in groups.items():
        def count(tier):
            return sum(1 for i in idxs if rows[i][9] == tier)
        for target, allowed in ((0, (1, 2, 3)), (1, (2, 3))):
            while count(target) < 10:
                cand = []
                for floor in (4, 3, 2, 1):
                    cand = [i for i in idxs if rows[i][9] in allowed and prio[i][1] >= floor]
                    if cand:
                        break
                if not cand:
                    break
                pick = min(cand, key=lambda i: (rows[i][9], -prio[i][1], -prio[i][0]))
                rows[pick][9] = target
        if key == 'OTHER' and count(4) == 0:
            cand = [i for i in idxs if rows[i][9] == 3]
            if cand:
                pick = min(cand, key=lambda i: (prio[i][0], prio[i][1]))
                rows[pick][9] = 4


def js_rows(rows):
    out = []
    for r in rows:
        out.append('[' + ','.join(
            [str(r[0]), json.dumps(r[1], ensure_ascii=False), str(r[2]),
             json.dumps(r[3], ensure_ascii=False), json.dumps(r[4], ensure_ascii=False),
             json.dumps(r[5], ensure_ascii=False), json.dumps(r[6], ensure_ascii=False),
             str(r[7]), json.dumps(r[8], ensure_ascii=False), str(r[9]),
             '[' + ','.join(json.dumps(t, ensure_ascii=False) for t in r[10]) + ']',
             '[' + ','.join(str(s) for s in r[11]) + ']',
             '[' + ','.join(json.dumps(x, ensure_ascii=False) for x in r[12]) + ']',
             json.dumps(r[13], ensure_ascii=False),
             json.dumps(r[14], ensure_ascii=False),
             json.dumps(r[15], ensure_ascii=False),
             json.dumps(r[16], ensure_ascii=False)]) + ']')
    return '[\n' + ',\n'.join(out) + '\n]'


def main():
    abilities = json.loads(io.open(ABI, encoding='utf-8').read())
    known = set(abilities)
    rows, misses, arts = people_rows(known)
    print('people', len(rows), 'arts', len(arts), 'missed tag names', misses)
    s = io.open(SRC, encoding='utf-8', newline='').read()
    nl = '\r\n' if s.count('\r\n') > s.count('\n') / 2 else '\n'

    def sub(old, new, label=''):
        nonlocal s
        n = s.count(old)
        if n != 1:
            raise SystemExit('anchor %r count=%d' % (label or old[:60], n))
        s = s.replace(old, new)

    # Insert after rankForPercentile/tierForRank/rankForScore are initialized (line 6540 in the
    # raw file) so the roster loop never touches a const in its temporal dead zone.
    block = (ANIME_JS.replace('__RAW__', js_rows(rows))
             .replace('__ART__', json.dumps(arts, ensure_ascii=False)))
    sub('function aptitudeInputs(identity){',
        block + nl + 'function aptitudeInputs(identity){', 'ANIME block')
    sub('function snapshot(identity,age){' + nl + '  const {id,birth,month,profile,life}=identity;',
        'function snapshot(identity,age){' + nl + '  if(identity.anime)return animeSnapshot(identity,age);'
        + nl + '  const {id,birth,month,profile,life}=identity;', 'snapshot anime branch')
    sub('function identityOf(id){' + nl + '  const base=baseIdentityOf(id),sp=SPECIAL_PEOPLE[id];',
        'function identityOf(id){' + nl + '  const anime=ANIME_BY_ID[id];if(anime)return anime;' + nl + '  const base=baseIdentityOf(id),sp=SPECIAL_PEOPLE[id];', 'identityOf')
    sub('function nationOf(identity){' + nl + '  const key=identity.id;',
        'function nationOf(identity){' + nl + '  if(identity.anime)return identity.anime.country||null;' + nl + '  const key=identity.id;', 'nationOf')
    sub("const STORE='human-archive-pixel-2';", "const STORE='anime-archive-1';", 'STORE')

    start = s.index('const PACK_KINDS={')
    end_marker = "    shelf:gold?'gold':'purple',famous:gold?{regularTiers:[3],urChance:.05}:FAMOUS_PACK_ODDS};" + nl + '}'
    end = s.index(end_marker, start) + len(end_marker)
    s = s[:start] + PACK_KINDS_JS + s[end:]

    dstart = s.index('function drawFromPack(key,state=save.drama,lv=save.level.lv){')
    dend = s.index('  return got;' + nl + '}', dstart) + len('  return got;' + nl + '}')
    s = s[:dstart] + DRAW_FROM_PACK_JS + s[dend:]

    sub("const SHELF_WEIGHTS=[[30,'normal'],[12,'blue'],[6,'purple'],[2,'gold']];",
        "const SHELF_WEIGHTS=[[30,'normal'],[0,'blue'],[0,'purple'],[2,'gold']];", 'SHELF_WEIGHTS')
    sub("const CHEST_ODDS=[['base',60],['normal',20],['blue',10],['purple',5],['gold',5]];",
        "const CHEST_ODDS=[['base',60],['normal',32],['gold',8]];", 'CHEST_ODDS')
    sub("  byId('gameTagline').textContent=tr('从地球历史上的所有人类中抽一个！');",
        "  byId('gameTagline').textContent=LANG==='zh'?'从动漫世界的所有角色中抽一个！':tr('从地球历史上的所有人类中抽一个！');",
        'tagline')
    sub('<span class="binder-meta"><strong>${safe(nameOf(p))}</strong><small>${safe(p.place)} · ${Math.floor(p.age/12)||p.age}${p.age>=12?\'岁\':\'个月\'}</small></span>',
        '<span class="binder-meta"><strong>${safe(nameOf(p))}</strong><small>${p.anime?safe(p.anime.work)+\' · \'+p.anime.year+\' 年\':safe(p.place)+\' · \'+(Math.floor(p.age/12)||p.age)+(p.age>=12?\'岁\':\'个月\')}</small></span>',
        'binder meta')

    sub('<p class="origin">${birthLabel(p)}出生 · ${origin}<br>${calendar(p.year)} · ${p.female?\'女\':\'男\'}${role}</p>',
        '<p class="origin">《${safe(p.anime.work)}》 · ${safe(p.anime.place)}<br>${p.anime.year} 年 · ${p.anime.gm!==undefined?p.anime.gm:(p.female?\'女\':\'男\')}${role}</p>',
        'card origin')

    life_old = ('<dl class="life"><div><dt>抽到时</dt><dd>${formatAge(p.age)}</dd></div>'
                '<div><dt>还能活</dt><dd>${lifeKnown?ageApprox+formatRemaining(p.remaining):\'—\'}</dd></div>'
                '<div class="life-span ${lifeTier?\'rare-life \'+lifeRarity:\'\'}"><dt>'
                '<button type="button" class="life-rank-trigger" data-life-rank aria-label="一生寿命，查看寿命排名">'
                '一生寿命${badge(lifeTier)}</button></dt><dd>${lifeKnown?ageApprox+formatAge(p.life):\'未详\'}</dd></div></dl>')
    sub(life_old,
        '<dl class="life"><div><dt>作品</dt><dd>${safe(p.anime.work)}</dd></div>'
        '<div><dt>身份</dt><dd>${safe(p.role||\'—\')}</dd></div>'
        '<div><dt>年代</dt><dd>${p.anime.year} 年</dd></div></dl>',
        'card life')

    # ---- anime portraits: per-character scene + per-character pixel figure ----
    sub("function pxCulture(p){" + nl + "  if(p.id===CHIANG_ID&&p.year>=1912)return 'republic';",
        "function pxCulture(p){" + nl + "  if(p.anime)return p.anime.scene||'modern';"
        + nl + "  if(p.id===CHIANG_ID&&p.year>=1912)return 'republic';", 'pxCulture anime')
    sub('const PX_SKIES=', SCENES_JS + nl + 'const PX_SKIES=', 'anime scenes')
    sub('function pxFigure(p){' + nl + '  const r=randomFor(p.id,0x7f3a91c5),culture=pxCulture(p),',
        'function pxFigure(p){' + nl + '  if(p.anime)return animeFigure(p);'
        + nl + '  const r=randomFor(p.id,0x7f3a91c5),culture=pxCulture(p),', 'pxFigure anime')

    # ---- quote line on the person page ----
    sub('    ${p.wish?`<p class="wish">',
        '    ${p.anime&&p.quote?`<p class="quote">「${safe(p.quote)}」</p>`:\'\'}'
        + nl + '    ${p.wish?`<p class="wish">', 'card quote')

    # ---- brand + mobile ----
    sub('<title>1 in 100 Billion</title>',
        '<title>Memories-anination · 1000亿分之一</title>', 'title')
    sub('<h1 id="gameTitle"><span class="number">1 in&nbsp;</span>100 Billion</h1>',
        '<p class="brand">Memories-anination</p>' + nl
        + '      <h1 id="gameTitle"><span class="number">1000亿</span>分之一</h1>', 'h1')
    sub("document.title=tr('1000亿分之一');",
        "document.title='Memories-anination · 1000亿分之一';", 'document.title')
    sub('</style>', EXTRA_CSS + nl + '  </style>', 'css')
    sub('<meta name="viewport" content="width=device-width, initial-scale=1, maximum-scale=1, user-scalable=no">',
        '<meta name="viewport" content="width=device-width, initial-scale=1, maximum-scale=1, user-scalable=no">'
        + nl + '  <meta name="apple-mobile-web-app-capable" content="yes">'
        + nl + '  <meta name="apple-mobile-web-app-status-bar-style" content="default">'
        + nl + '  <meta name="apple-mobile-web-app-title" content="Memories-anination">'
        + nl + '  <meta name="format-detection" content="telephone=no">', 'apple meta')

    sub("  kid:['#ffb53a',", PACK_ART_EXTRA + nl + "  kid:['#ffb53a',", 'PACK_ART')
    sub('  cn(x,c,a,T){', NATION_EXTRA + nl + '  cn(x,c,a,T){', 'NATION_ICONS')

    io.open(DST, 'w', encoding='utf-8', newline='').write(s)
    print('wrote', DST, 'chars', len(s))


ANIME_JS = r'''
/* ================= 动漫人物名册 ================= */
const ANIME_RAW=__RAW__;
const ANIME_ART=__ART__;
const ANIME_TAG_OF=new Map();ABILITIES.forEach((a,i)=>ANIME_TAG_OF.set(a.name,i));
function animeShade(hex,f){
  const n=parseInt(String(hex||'#888888').replace('#',''),16);
  const r=Math.max(0,Math.min(255,Math.round(((n>>16)&255)*f)));
  const g=Math.max(0,Math.min(255,Math.round(((n>>8)&255)*f)));
  const b=Math.max(0,Math.min(255,Math.round((n&255)*f)));
  return '#'+((1<<24)+(r<<16)+(g<<8)+b).toString(16).slice(1);
}
const ANIME_PEOPLE=[],ANIME_BY_ID={},ANIME_TIERS=[[],[],[],[],[]];
const ANIME_POOL={all:[[],[],[],[],[]],cn:[[],[],[],[],[]],jp:[[],[],[],[],[]],us:[[],[],[],[],[]],other:[[],[],[],[],[]]};
for(const [id,name,female,region,place,country,work,year,role,tier,tagNames,scores,look,quote,art,scene,gm] of ANIME_RAW){
  const tags=[];
  for(const tn of tagNames){
    const i=ANIME_TAG_OF.get(tn);if(i===undefined||tags.some(t=>t.i===i))continue;
    const rank=rankForScore([50,110,130,150,172][tier]);
    tags.push({i,rank,tier:tierForRank(rank)});
  }
  if(!tags.length){const rank=rankForScore(70);tags.push({i:ANIME_TAG_OF.get('毅力'),rank,tier:tierForRank(rank)});}
  const identity={id,name,female,profile:'anime',birth:year*12,month:0,birthMonth:year*12,maxAge:1200,life:null,region,place,country,historical:null,
    scores,anime:{id,name,work,year,country,region,role,tier,place,quote,art,scene,look,gm},tags};
  ANIME_PEOPLE.push(identity);ANIME_BY_ID[id]=identity;ANIME_TIERS[tier].push(identity);
  const pk=country==='CN'?'cn':country==='JP'?'jp':country==='US'?'us':'other';
  ANIME_POOL[pk][tier].push(identity);ANIME_POOL.all[tier].push(identity);
}
function animeTierPool(packId,tier){
  const pools=ANIME_POOL[packId]||ANIME_POOL.all;
  if(pools[tier].length)return pools[tier];
  if(ANIME_POOL.all[tier].length)return ANIME_POOL.all[tier];
  for(let t=0;t<=4;t++)if(ANIME_POOL.all[t].length)return ANIME_POOL.all[t];
  return ANIME_PEOPLE;
}
function animeFigure(p){
  const a=p.anime||{},look=a.look||['#3a3a44','#8e5a3a','#ffd23f'];
  const h=look[0]||'#3a3a44',c=look[1]||'#8e5a3a',d=look[2]||'#ffd23f';
  const pal={k:'#241a16',h,H:animeShade(h,1.32),s:'#f7d8b4',S:'#e3b58c',e:'#241a16',p:'#c0564e',
    a:animeShade(c,1.5),A:animeShade(c,1.72),c,C:animeShade(c,.78),d,t:animeShade(c,.55),o:'#453830'};
  return {full:ANIME_ART[a.art]||ANIME_ART.def,pal,hat:null,item:null,beard:false,hair:animeShade(h,1.05),
    culture:a.scene||'modern',headRows:9,baby:false,ageY:12,headStyle:'short'};
}
function animeSnapshot(identity,age){
  const a=identity.anime,scores=identity.scores||[60,60,60,60,60,60];
  const attributes=ATTRIBUTES.map((A,i)=>{const score=scores[i],rank=rankForScore(score);
    return {name:A.name,score,rank,scoreRank:rank,tier:tierForRank(rank),basis:'',source:''};});
  const score=[50,110,130,150,172][a.tier]??60;
  const x=SCORE_A*Math.pow(SCORE_Q,(score-100)/10);
  return {id:identity.id,name:identity.name,female:identity.female,profile:'anime',age:0,remaining:null,
    year:a.year,birth:identity.birth,birthMonth:identity.birthMonth,maxAge:identity.maxAge,life:null,
    region:identity.region,place:a.place,country:a.country,nation:a.place,era:'',role:a.role,quote:a.quote||'',
    wish:'',wishKind:'anime',wishId:0,attributes,tags:identity.tags,anime:a,
    x,score,tier:a.tier,art:'modern'};
}
'''

PACK_KINDS_JS = '''const PACK_KINDS={
  base:{name:'基础包',groups:null,weights:BASE_CARD_WEIGHTS,lon:null,sky:'base',shelf:'normal',anime:'all'},
  cn:{name:'国漫包',groups:null,weights:BASE_CARD_WEIGHTS,lon:105,sky:'asia',shelf:'normal',anime:'cn'},
  jp:{name:'日漫包',groups:null,weights:BASE_CARD_WEIGHTS,lon:138,sky:'asia',shelf:'normal',anime:'jp'},
  us:{name:'美漫包',groups:null,weights:BASE_CARD_WEIGHTS,lon:-98,sky:'americas',shelf:'normal',anime:'us'},
  other:{name:'其他包',groups:null,weights:BASE_CARD_WEIGHTS,lon:15,sky:'europe',shelf:'normal',anime:'other'},
};
PACK_KINDS.goldFamous={name:'黄金名人包',groups:null,region:null,shelf:'gold',famous:{regularTiers:[3],urChance:.05}};
const FAMOUS_PACK_ODDS={regularTiers:[3],urChance:.05};
'''

DRAW_FROM_PACK_JS = '''function drawFromPack(key,state=save.drama,lv=save.level.lv){
  const kind=packKind(key);
  if(kind.famous){
    const pool=Math.random()<kind.famous.urChance?ANIME_TIERS[4]:ANIME_TIERS[3];
    const who=pool[Math.floor(Math.random()*pool.length)]||ANIME_PEOPLE[0];
    return {person:animeSnapshot(who,0),queue:state.queue.slice()};
  }
  const baseWeights=pityWeights(kind.weights),weights=urPityWeights(baseWeights,lv);
  const tier=(!save.draws&&!save.keys.length)?0:rollCardTier(weights);
  const pool=animeTierPool(kind.anime||'all',tier);
  const who=pool[Math.floor(Math.random()*pool.length)]||ANIME_PEOPLE[0];
  return {person:animeSnapshot(who,0),queue:state.queue.slice()};
}
'''

PACK_ART_EXTRA = ("  base:['#1b1f4a','#ffe066','#9a63ee','#ff7ad0','disc'],"
                  "other:['#123c3a','#ffffff','#1f8a6a','#ffd23f','diamond'],")

NATION_EXTRA = '''  base(x,c,a,T){
    x.strokeStyle=a;x.lineWidth=1.2;x.globalAlpha=.75;x.beginPath();x.ellipse(0,2,29,11,-.5,0,TAU);x.stroke();x.globalAlpha=1;
    T.star(0,-4,13);T.star(-17,13,4.2);T.star(18,11,5.2);T.star(12,-18,3.4);T.star(-15,-14,2.6);x.fillStyle=a;T.dot(2,2,3.2);},
  other(x,c,a,T){
    x.lineWidth=1.6;x.strokeStyle=c;x.beginPath();x.arc(0,0,21,0,TAU);x.stroke();
    x.globalAlpha=.85;x.beginPath();x.ellipse(0,0,8.5,21,0,0,TAU);x.stroke();x.beginPath();x.ellipse(0,0,21,8,0,0,TAU);x.stroke();
    x.beginPath();x.moveTo(-21,0);x.lineTo(21,0);x.stroke();x.globalAlpha=1;
    x.fillStyle=a;T.dot(-9,-11,2.4);T.dot(9,-6,1.9);T.dot(-3,9,2.7);T.dot(12,12,1.7);T.dot(-14,5,1.6);},
'''

SCENES_JS = '''Object.assign(PX_SCENES,{
  anime_jp:{...PX_SCENES.japan,g:'g',amb:['petal']},
  anime_sea:{...PX_SCENES.oceania,g:'s',amb:['bird']},
  anime_forest:{...PX_SCENES.japan,g:'j',amb:['leaf']},
  anime_city:{...PX_SCENES.modern,g:'a',amb:['bird']},
  anime_cultivation:{...PX_SCENES.china,g:'g',amb:['bird']},
  anime_china:{...PX_SCENES.qing,g:'d',amb:['leaf']},
  anime_snow:{...PX_SCENES.georgian,g:'n',amb:['petal']},
  anime_cartoon:{...PX_SCENES.modern,g:'g',amb:['butterfly']},
  anime_wild:{...PX_SCENES.seasia,g:'j',amb:['firefly']},
  anime_toy:{...PX_SCENES.japan,g:'t',amb:['butterfly']},
  anime_generic:{...PX_SCENES.modern,g:'g',amb:['petal']}
});'''

EXTRA_CSS = '''  .brand{margin:0 0 2px;text-align:center;font:600 11px/1.2 inherit;letter-spacing:.32em;text-indent:.32em;text-transform:uppercase;color:#a9803c;opacity:.95}
  .quote{margin:9px 0 0;padding:6px 9px;border-left:2px solid rgba(176,120,60,.5);background:rgba(255,252,244,.55);font-size:12.5px;line-height:1.55;color:#4a3a2e;text-indent:0}
  html{-webkit-text-size-adjust:100%}
  body{-webkit-tap-highlight-color:transparent;overscroll-behavior-y:contain}
  @supports(min-height:100dvh){.frame{min-height:100dvh}}
  @media (max-width:600px){
    .frame{padding:0 12px;max-width:100%}
    .intro{padding-top:clamp(6px,2svh,20px)}
    h1{font-size:clamp(24px,9vw,42px)!important;white-space:normal}
    .brand{font-size:9.5px;letter-spacing:.26em;text-indent:.26em}
    .tagline{font-size:clamp(9px,3vw,12px)}
    .stage{min-height:170px}
    .pack-wrap{height:auto;width:min(76vw,320px);max-height:60svh}
    .pile-count{right:0;bottom:0}
    .record{padding:10px 8px}
    .quote{font-size:12px}
  }'''

if __name__ == '__main__':
    main()
