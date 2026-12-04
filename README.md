# Memories-anination · 动漫卡牌收藏

把「1000 亿分之一」的抽卡玩法，换成 **304 部动画、1156 名角色** 的动漫卡牌收藏。
纯静态单页：一个 `index.html` 就能玩，抽卡概率与原版一致，适合直接托管到 GitHub Pages。

![首页](screenshots/01-home.png)

## 特性

- **1156 名角色 / 304 部作品**：中国 151 部、日本 69 部、美国 57 部、其他地区 27 部，主角与配角一起收录
- **6 个卡包**：基础包、国漫包、日漫包、美漫包、其他包、黄金名人包（其余地区包/稀有包全部移除）
- **原版概率**：N 79.3320% · R 19.8330% · SR 0.7933% · SSR 0.0397% · UR 0.0020%，升级曲线也沿用原版
- **角色化卡面**：按身份生成像素立绘（体型/发色/主色/道具），背景按作品题材映射到 11 种场景（日式神社、海港、仙侠、都市、雪原、玩具幻想……）
- **人物详情**：作品、国家、年代、性别、身份、经典台词（381 条）、六维雷达、天赋徽章
- **图鉴 / 收藏 / 市场 / 每日奖励**：原版的全部系统都保留
- **移动端可用**：手机浏览器、微信内打开都不溢出；存档在 localStorage

| 卡面 | 图鉴 | 抽卡概率 |
| --- | --- | --- |
| ![卡面](screenshots/03-card.png) | ![图鉴](screenshots/04-binder.png) | ![概率](screenshots/05-odds.png) |

| 市场 | 手机端 | 名册预览 |
| --- | --- | --- |
| ![市场](screenshots/02-market.png) | ![手机](screenshots/06-mobile-home.png) | ![名册](screenshots/08-roster.png) |

## 快速开始

方式一：直接双击 `index.html`（完全离线可玩）。

方式二：本地起一个静态服务（手机同 Wi-Fi 也能访问）：

```bash
python -m http.server 8080
# 电脑打开 http://localhost:8080
# 手机打开 http://<电脑局域网 IP>:8080
```

方式三：先看名册——打开 `roster.html`，不用抽卡就能浏览各卡包角色与台词。

## 部署到 GitHub Pages

1. 在 GitHub 新建仓库（例如 `memories-anination`），**不要**勾选初始化 README（或勾了也行）。
2. 把本目录内容推上去：

```bash
cd memories-anination-site
git init
git add .
git commit -m "Memories-anination: anime card collection"
git branch -M main
git remote add origin https://github.com/<你的用户名>/memories-anination.git
git push -u origin main
```

> `index.html` 约 7.6 MB，`git push` 第一次会慢几秒，正常。
> 若用网页版上传，请把整个文件夹拖进仓库根目录，确保 `index.html` 在根目录（不要多套一层文件夹）。

3. 仓库页 → **Settings → Pages** → Source 选 **Deploy from a branch** → Branch 选 `main`、目录选 `/ (root)` → Save。
4. 等 1–2 分钟，访问 `https://<你的用户名>.github.io/memories-anination/`。
   手机/微信直接把这个链接发出去即可。

其他托管方式同样零配置：Cloudflare Pages、Netlify、Vercel 都是「上传目录 / 连接仓库，构建命令留空，输出目录填 `/`」。

## 目录结构

```
memories-anination-site/
├── index.html          # 游戏本体（单文件，内联全部脚本与样式）
├── roster.html         # 名册预览页（分卡包抽样展示角色卡）
├── screenshots/        # 截图 01–08
├── README.md
├── LICENSE
├── .nojekyll           # 让 GitHub Pages 跳过 Jekyll 处理
└── source/             # 可选：构建源码（不含原站页面，见 source/README.md）
    ├── _build_anime.py     # 构建器：数据 → 补丁 → index.html
    ├── _art_anime.py       # 像素立绘生成器
    ├── _preview_page.py    # 生成 roster.html
    ├── _abilities.json     # 220 个天赋名
    ├── data/               # 作品与角色数据（Python）
    └── tools/              # 无头 Chrome 验证/截图脚本
```

## 抽卡概率

| 稀有度 | 概率 |
| --- | --- |
| N | 79.3320% |
| R | 19.8330% |
| SR | 0.7933% |
| SSR | 0.0397% |
| UR | 0.0020% |

黄金名人包：95% SSR、5% UR。概率随等级提升的曲线与原版完全一致。

## 自定义

- 改角色/台词：编辑 `source/data/` 下的 `_data_*.py`、`_data_extra_*.py`、`_data_quotes.py`，然后按 `source/README.md` 重新构建。
- 改卡包概率：在构建器里改 `PACK_KINDS` 的 `weights`（默认引用原版 `BASE_CARD_WEIGHTS`）。
- 改卡包封面：构建器补丁里 `PACK_ART` / `NATION_ICONS` 两处，新增配色与图标即可。

## 说明与免责

- 本项目是**非商业的同人练习作品**，玩法与页面结构参考自 [100bcards.com](https://100bcards.com/)，角色与作品版权归各自权利人所有；仅供学习与私人娱乐，请勿商用。
- 存档使用浏览器 localStorage，清理浏览器数据会导致进度丢失。
- 首次打开是白屏约 1 秒属正常（单文件 7.6 MB，需解析内联脚本）。
