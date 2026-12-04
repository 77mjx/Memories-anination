# source/ — 构建源码（可选）

仓库根目录的 `index.html` 已经构建好，**托管不需要跑这里的任何代码**。
本目录用于「以后想加角色 / 改台词 / 调概率」时重新生成 `index.html`。

## 为什么这里没有原站页面

构建器是对原版单页做文本补丁：它读取原站 HTML（`100bcards_raw.html`），
把人物数据、抽卡函数、卡包、卡面模板替换成动漫版。
原站页面属于原作者，不在本仓库分发。请自行下载一份放到本目录：

```bash
curl -sSL -A "Mozilla/5.0" https://100bcards.com/ -o 100bcards_raw.html
```

（用 `curl` 而不是 PowerShell 的 `Invoke-WebRequest`，后者会把 UTF-8 存成乱码。）

## 依赖

- Python 3.9+（构建器只用标准库）
- 生成的页面用 Chrome 验证/截图：`C:\Program Files\Google\Chrome\Application\chrome.exe`
- 可选：`python-docx`（只在从原始 Word 片单重新导入时用得上）

## 目录

```
source/
├── _build_anime.py    # 主构建器：读数据 → 生成 ANIME 数据块 → 打补丁 → 输出 100bcards-anime.html
├── _art_anime.py      # 像素立绘生成器（16×34 字符画 + 调色板）
├── _preview_page.py   # 生成 roster.html（名册预览）
├── _mk_detail.py      # 由作品数据生成 _data_detail.py 雏形（台词/配色表）
├── _abilities.json    # 220 个天赋名（tag 必须在这里面）
├── data/
│   ├── _data_cn1.py  _data_cn2.py     # 中国 151 部
│   ├── _data_jp.py                    # 日本 69 部
│   ├── _data_us.py                    # 美国 57 部
│   ├── _data_other.py                 # 其他地区 27 部
│   ├── _data_extra_*.py               # 各地区的补充角色（共约 660 人）
│   ├── _data_quotes.py                # 经典台词表
│   └── _data_detail.py                # 角色配色表 LOOK + 少量台词
└── tools/
    ├── _runjs.py       # 往页面注入一段 JS，用无头 Chrome 取回结果
    ├── _runbuilt.py    # _runjs 的便捷版（对指定 html 跑自测片段）
    ├── _shot.py        # 无头 Chrome 截图
    ├── _mobileshot.py  # 用 iframe 模拟 390×844 手机截图
    └── _diag.py        # 收集页面运行时 JS 报错
```

## 重新构建

```bash
cd source
python _build_anime.py        # 输出 100bcards-anime.html
python _preview_page.py       # 输出 anime-preview.html
```

构建完成后：

```bash
python tools/_diag.py 100bcards-anime.html          # 期望 DIAG{"errs":[]}
cp 100bcards-anime.html ../index.html
cp anime-preview.html ../roster.html
```

## 数据格式

每部作品一行：

```python
WORKS = [
    ("作品名（必须与片单逐字一致）", 首播年, [
        ("角色名", "English Name", "身份", 0, 3),   # 0=男 1=女，最后一位是稀有度 0–4
    ]),
]
```

补充角色表（`_data_extra_*.py`）：

```python
EXTRA = {"作品名": [("角色名", "身份", 0, 3), ...]}
```

- 稀有度：0=N、1=R、2=SR、3=SSR、4=UR；构建器会按地区做一次平衡，保证每个地区每个档位都有可选角色。
- 天赋名必须在 `_abilities.json` 的 220 个名字里，否则会被丢弃。
- 同名角色用 `名字@作品` 在 `_data_detail.py` 的 `LOOK` 里区分（例如 `"孙悟空#龙珠"`）。

## 常见的坑

- 补丁锚点（`function snapshot`、`function pxCulture`、`const PX_SKIES` 等）必须唯一；构建器每条替换都会断言 `count == 1`，失败即中止，不会产出半成品。
- `PX_SCENES` 的 `Object.assign` 必须插在 `const PX_SKIES=` 之前、`const PX_SCENES=` 之后，否则会 TDZ 报错。
- 无头 Chrome 的 `--window-size` 有最小宽度限制，测手机端用 `tools/_mobileshot.py` 的 iframe 方案。
