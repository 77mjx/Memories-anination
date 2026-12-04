# -*- coding: utf-8 -*-
"""补全 SSR/UR 台词与像素配色；由 _data_*.py 与既有 _data_detail.py 派生。"""
import importlib.util, colorsys


def load(f):
    spec = importlib.util.spec_from_file_location(f[:-3], f)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def pal(seed):
    h = (seed * 2654435761) % 360
    h2 = (h + 40 + seed % 90) % 360
    def hexc(hh, s, v):
        r, g, b = colorsys.hsv_to_rgb(hh / 360.0, s, v)
        return '#%02x%02x%02x' % (int(r * 255), int(g * 255), int(b * 255))
    return hexc(h, .42, .38), hexc(h2, .55, .66), hexc((h2 + 190) % 360, .7, .82)


HAIR_STYLE = [('短', 'short'), ('辫', 'twin'), ('马尾', 'pony'), ('长', 'long'), ('双', 'twin'), ('团', 'bun')]

QUOTES = {
    '我妻善逸': '我只会一招，雷之呼吸·壹之型。',
    '伏黑惠': '我会救你，不管用什么方式。',
    '约尔·福杰': '为了这个家，我可以做任何事。',
    '堀越二郎': '我只是想造出美丽的飞机。',
    '娜美': '钱和命，我都要。',
    '弹力女超人': '我也可以上阵。',
    '伊娃': '伊娃——瓦力——',
    '小宏': '我们可以做得更好。',
    '格温·斯泰西': '每个人都有自己的宇宙。',
    '大眼仔': '我们会吓到你。',
    '巴特·辛普森': 'Ay caramba!',
    '派大星': '我准备好了！',
    '莫蒂·史密斯': '这太疯狂了。',
    '蔚': '我要让上城付出代价。',
    '木法沙': '记住你是谁。',
    '弹力女超人': '超人家族，出动。',
    '灶门祢豆子': '唔——',
    '龙猫': '（打呼噜）',
    '没牙仔': '（龙吼）',
    '猫': '喵。',
}


def main():
    det = load('_data_detail.py')
    Q, L = dict(det.QUOTES), dict(det.LOOK)
    works = []
    for f in ['_data_cn1.py', '_data_cn2.py', '_data_jp.py', '_data_us.py', '_data_other.py']:
        works += load(f).WORKS
    roster = []
    for w in works:
        for c in w[2]:
            roster.append((c[0], c[2], w[0], c[4], c[3]))
    seen = set()
    for name, role, work, tier, gender in roster:
        if tier < 3 or name in seen:
            continue
        seen.add(name)
        if name not in L:
            a, b, c = pal(sum(ord(ch) * (i + 3) for i, ch in enumerate(name + work)))
            prop = ''
            if '剑' in role or '刀' in role or '骑士' in role:
                prop = 'sword'
            elif '法' in role or '僧' in role or '神' in role or '巫' in role:
                prop = 'staff'
            elif '球' in role:
                prop = 'ball'
            elif '画' in role or '书' in role or '作' in role:
                prop = 'book'
            L[name] = ','.join([x for x in (a, b, c, prop) if x])
        if name not in Q:
            Q[name] = '……'
    Q.update(QUOTES)
    lines = ['# -*- coding: utf-8 -*-',
             '# 经典台词 + 像素形象（发色/主色/点缀/道具），键可用「名字」或「名字@作品」消歧', 'QUOTES = {']
    for k in QUOTES:
        lines.append('    %r: %r,' % (k, QUOTES[k]))
    lines += ['}', '', 'LOOK = {']
    for k in L:
        lines.append('    %r: %r,' % (k, L[k]))
    lines += ['}', '']
    with open('_data_detail.py', 'w', encoding='utf-8', newline='\n') as f:
        f.write('\n'.join(lines))
    print('quotes', len(QUOTES), 'looks', len(L))


if __name__ == '__main__':
    main()
