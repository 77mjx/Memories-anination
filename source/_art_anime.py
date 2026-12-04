# -*- coding: utf-8 -*-
"""按角色特征生成像素形象（16x34）与场景键。"""
import math

W, H = 16, 34


class Canvas:
    def __init__(self):
        self.g = [['.'] * W for _ in range(H)]

    def put(self, x, y, ch):
        if 0 <= x < W and 0 <= y < H:
            self.g[y][x] = ch

    def rect(self, x0, y0, w, h, ch):
        for y in range(y0, y0 + h):
            for x in range(x0, x0 + w):
                self.put(x, y, ch)

    def mirror_rect(self, x0, y0, w, h, ch):
        self.rect(x0, y0, w, h, ch)
        self.rect(W - x0 - w, y0, w, h, ch)

    def ellipse(self, cx, cy, rx, ry, ch, only=None):
        for y in range(H):
            for x in range(W):
                if ((x + .5 - cx) / rx) ** 2 + ((y + .5 - cy) / ry) ** 2 <= 1:
                    if only == 'top' and y + .5 > cy:
                        continue
                    self.put(x, y, ch)

    def rows(self):
        return [''.join(r) for r in self.g]


def head(c, hair, eye='e'):
    # 脖子与头
    c.rect(7, 11, 2, 2, 's')
    c.ellipse(8, 7.4, 3.9, 4.5, 's')
    # 描边
    for y in range(H):
        for x in range(W):
            if c.g[y][x] == 's' and any(
                    0 <= x + dx < W and 0 <= y + dy < H and c.g[y + dy][x + dx] == '.'
                    for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1))):
                c.put(x, y, 'k') if y > 10 else None
    c.put(6, 7, eye)
    c.put(9, 7, eye)
    c.put(7, 9, 'p')
    # 头发
    c.ellipse(8, 5.0, 4.3, 3.4, 'h', only='top')
    c.rect(3, 4, 10, 1, 'h')
    c.put(4, 3, 'H')
    c.put(5, 2, 'H')
    c.put(10, 2, 'H')
    c.put(11, 3, 'H')
    if hair == 'long':
        c.mirror_rect(2, 5, 2, 12, 'h')
        c.mirror_rect(2, 16, 1, 3, 'h')
    elif hair == 'twin':
        c.mirror_rect(1, 5, 2, 7, 'h')
        c.mirror_rect(1, 11, 2, 3, 'h')
        c.mirror_rect(0, 8, 1, 4, 'h')
    elif hair == 'spiky':
        for i, (x, y) in enumerate(((3, 2), (6, 0), (9, 0), (12, 2))):
            c.put(x, y, 'h')
        c.rect(4, 1, 8, 1, 'h')
    elif hair == 'bun':
        c.ellipse(8, 1.6, 1.9, 1.6, 'h')
        c.put(7, 0, 'H')
    elif hair == 'pony':
        c.rect(12, 4, 2, 2, 'h')
        c.rect(13, 6, 2, 7, 'h')
        c.put(14, 13, 'h')
    elif hair == 'cap':
        c.ellipse(8, 3.4, 4.4, 2.6, 'a', only='top')
        c.rect(3, 4, 10, 1, 'a')
        c.rect(11, 4, 4, 1, 'a')
    return c


def body(c, style):
    if style == 'robe':
        c.rect(3, 12, 10, 4, 'c')
        c.rect(2, 16, 12, 7, 'c')
        c.rect(1, 21, 14, 3, 'c')
        c.rect(7, 12, 2, 10, 'd')
        c.rect(1, 23, 14, 1, 'C')
        c.put(1, 20, 's'); c.put(14, 20, 's')
    elif style == 'armor':
        c.rect(3, 12, 10, 4, 'c')
        c.rect(2, 13, 2, 2, 'd'); c.rect(12, 13, 2, 2, 'd')
        c.rect(4, 16, 8, 6, 'c')
        c.rect(4, 16, 8, 1, 'd')
        c.rect(7, 17, 2, 5, 'd')
        c.put(2, 20, 's'); c.put(13, 20, 's')
    elif style == 'dress':
        c.rect(4, 12, 8, 4, 'c')
        c.rect(3, 16, 10, 3, 'c')
        c.rect(2, 19, 12, 3, 'c')
        c.rect(1, 22, 14, 1, 'C')
        c.rect(7, 12, 2, 4, 'd')
        c.put(2, 20, 's'); c.put(13, 20, 's')
    elif style == 'suit':
        c.rect(4, 12, 8, 9, 'c')
        c.rect(6, 12, 4, 3, 'A')
        c.rect(7, 12, 2, 6, 'd')
        c.put(3, 20, 's'); c.put(12, 20, 's')
    elif style == 'uniform':
        c.rect(4, 12, 8, 9, 'c')
        c.rect(4, 12, 8, 1, 'd')
        c.rect(7, 13, 2, 7, 'd')
        c.put(3, 20, 's'); c.put(12, 20, 's')
    else:  # casual
        c.rect(4, 12, 8, 8, 'c')
        c.rect(4, 12, 8, 1, 'C')
        c.put(3, 19, 's'); c.put(12, 19, 's')
    return c


def legs(c, style):
    top = 25 if style in ('robe', 'dress') else 21
    c.mirror_rect(5, top, 2, 6, 't')
    c.mirror_rect(4, top + 6, 3, 2, 'o')
    return c


def prop(c, kind):
    if kind == 'sword':
        for i in range(8):
            c.put(13, 15 + i, 'A' if i < 6 else 'o')
        c.put(12, 20, 'o'); c.put(14, 20, 'o')
    elif kind == 'staff':
        c.rect(13, 9, 1, 18, 'd')
        c.put(13, 8, 'A')
    elif kind == 'fan':
        c.rect(12, 16, 3, 1, 'd'); c.rect(12, 17, 3, 1, 'A')
    elif kind == 'book':
        c.rect(11, 17, 3, 3, 'd'); c.rect(12, 18, 1, 1, 'A')
    elif kind == 'ball':
        c.ellipse(13, 19, 1.6, 1.6, 'o'); c.put(12, 18, 'A')
    elif kind == 'cat':
        c.rect(12, 10, 2, 2, 'o'); c.put(12, 9, 'o'); c.put(13, 9, 'o')
    elif kind == 'hat':
        c.rect(3, 4, 10, 1, 'a'); c.rect(5, 2, 6, 2, 'a')
    return c


def art(body_style, hair_style, prop_kind):
    c = Canvas()
    body(c, body_style)
    legs(c, body_style)
    head(c, hair_style)
    prop(c, prop_kind)
    return c.rows()


BODY = ['robe', 'armor', 'dress', 'suit', 'uniform', 'casual']
HAIR = ['short', 'long', 'twin', 'spiky', 'bun', 'pony']
PROP = ['', 'sword', 'staff', 'fan', 'book', 'ball', 'cat']


def style_of(role, work, prop_hint=''):
    r = role or ''
    robe = ('仙', '修', '道', '剑', '武侠', '古', '帝', '王', '将', '僧', '道盟', '天师', '妖', '龙', '神', '术')
    armor = ('战士', '骑士', '军人', '士兵', '上忍', '忍者', '猎人', '剑士', '格斗', '拳', '妖侠', '机车')
    dress = ('公主', '姬', '圣女', '偶像', '歌姬', '舞', '妃', '女巫', '魔女', '少女')
    suit = ('学生', '老师', '演员', '侦探', '社长', '博士', '店长', '记者', '医生', '律师')
    uniform = ('船员', '警察', '保安', '厨师', '舰长', '队长', '执法', '驾驶员')
    if any(k in r for k in robe):
        b = 'robe'
    elif any(k in r for k in armor):
        b = 'armor'
    elif any(k in r for k in dress):
        b = 'dress'
    elif any(k in r for k in suit):
        b = 'uniform' if '学生' in r else 'suit'
    elif any(k in r for k in uniform):
        b = 'uniform'
    else:
        b = 'casual'
    if prop_hint in ('sword', 'staff', 'fan', 'book', 'ball', 'cat'):
        p = prop_hint
    elif '剑' in r or '刀' in r or '刺客' in r or '骑士' in r:
        p = 'sword'
    elif '法' in r or '仙' in r or '僧' in r or '神' in r or '巫' in r:
        p = 'staff'
    elif '球' in r:
        p = 'ball'
    elif '画' in r or '书' in r or '诗' in r or '作' in r or '导' in r:
        p = 'book'
    elif '偶像' in r or '歌' in r or '舞' in r:
        p = 'fan'
    else:
        p = ''
    return b, p


def hair_of(name, gender, work):
    h = abs(hash(name)) % 6
    return ['short', 'long', 'twin', 'spiky', 'bun', 'pony'][h]


SCENE_RULES = [
    (('海贼王', '海洋奇缘', '海底总动员', '红发歌姬', '小鲤鱼', '波妞', '金鱼姬', '海洋之歌', '红海龟', '深海',
      '大鱼海棠', '海绵宝宝', '小美人鱼', '海洋', '小黄鱼'), 'anime_sea'),
    (('玩具总动员', '赛车总动员', '机器人总动员', '瓦力', '龙珠', '宝可梦', '数码宝贝', '妖怪手表',
      '哆啦A梦', '樱桃小丸子', '蜡笔小新', '托马斯'), 'anime_toy'),
    (('冰雪奇缘', '冰雪', '勇敢传说', '魔发奇缘', '白雪公主', '驯龙高手'), 'anime_snow'),
    (('狮子王', '疯狂动物城', '功夫熊猫', '冰河世纪', '冰川时代', '里约大冒险', '丛林', '半斤八两',
      '荒野', '恐龙', '马达加斯加', '森林王子'), 'anime_wild'),
    (('辛普森', '南方公园', '恶搞之家', '瑞克和莫蒂', '马男', '探险活宝', '小黄人', '神偷奶爸',
      '欢乐树', '飞出个未来', '咱们裸熊'), 'anime_cartoon'),
    (('鬼灭', '千与千寻', '龙猫', '幽灵公主', '哈尔', '天空之城', '夏目', '虫师', '魔女宅急便',
      '借物少女', '辉夜姬', '听见涛声', '侧耳倾听', '狼的孩子', '怪物之子', '岁月的童话'), 'anime_forest'),
    (('火影', '咒术', '死神', '银魂', '浪客剑心', '犬夜叉', '银牙', '钢之炼金术师', '进击的巨人',
      '东京喰种', '一拳超人', 'Re:Zero', 'Re：从零', '芙莉莲', '我推的孩子', '迷宫饭', '药屋少女',
      '间谍过家家', '排球少年', '灌篮高手', '足球小将', '黑子的篮球', '名侦探柯南', '金田一',
      'EVA', '福音战士', '高达', '星际牛仔', '攻壳', '赛博朋克', '刀剑神域', '游戏王',
      '你的名字', '天气之子', '铃芽', '朝花夕誓', '声之形'), 'anime_jp'),
    (('斗罗', '斗破', '凡人', '仙逆', '剑来', '完美世界', '遮天', '吞噬星空', '星辰变', '武动',
      '大主宰', '诡秘', '莽荒', '雪鹰', '择天', '牧神', '沧元', '神印', '傲风', '沧海',
      '诛仙', '悟空传', '西行纪', '武庚纪', '全职法师', '神墓', '盘龙', '九鼎记', '飞升之后',
      '山海经', '雾山五行', '中国奇谭', '小妖怪的夏天', '罗小黑', '非人哉', '大王饶命'), 'anime_cultivation'),
    (('全职高手', '时光代理人', '万圣街', '汉化日记', '大王饶命', '雄狮少年', '中华小子',
      '我为歌狂', '精灵梦叶罗丽', '巴啦啦小魔仙', '火力少年王', '铠甲勇士', '超级飞侠',
      '赛尔号', '洛克王国', '喜羊羊', '熊出没', '猪猪侠', '神兵小将', '哪吒传奇',
      '大耳朵图图', '开心超人', '果宝特攻', '电击小子', '甜心格格', '晶码战士',
      '蜘蛛侠', '蝙蝠侠', '超人', '复仇者', '双城之战', '英雄联盟', '王者荣耀', 'DNF',
      '瑞克和莫蒂', '辛普森', '未来', '街头'), 'anime_city'),
    (('魔道', '天官', '狐妖', '一人之下', '镇魂街', '少年歌行', '秦时明月', '画江湖', '灵笼',
      '刺客伍六七', '大圣', '哪吒', '姜子牙', '白蛇', '青蛇', '大鱼海棠', '雾山', '国漫',
      '京剧猫', '十万个冷笑话', '尸兄', '中国惊奇先生', '王牌御史', '雏蜂', '从前有座灵剑山',
      '西行纪', '汉化', '斗破苍穹'), 'anime_china'),
]


def scene_of(work):
    exact = {
        '全职高手': 'anime_city', '全职法师': 'anime_cultivation',
        '一人之下': 'anime_china', '狐妖小红娘': 'anime_china',
        '你的名字': 'anime_jp', '天气之子': 'anime_city',
    }
    if work in exact:
        return exact[work]
    for keys, sc in SCENE_RULES:
        for k in keys:
            if k and k in work:
                return sc
    return 'anime_generic'


def make(rows):
    """rows: [(name, role, gender, work, look)] -> {artKey: [rows]} and per-row art/scene."""
    arts = {}
    out = []
    for name, role, gender, work, look in rows:
        b, p = style_of(role, work, look[3] if len(look) > 3 else '')
        h = hair_of(name, gender, work)
        key = '%s|%s|%s' % (b, h, p or '-')
        if key not in arts:
            arts[key] = art(b, h, p)
        out.append((key, scene_of(work)))
    return arts, out
