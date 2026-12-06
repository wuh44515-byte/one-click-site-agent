# 一键建站Agent v11

一句话生成一个能用的网站，**作品集优先**，也做商家落地页。说一句话就能定点改版，版本都存着，订单自动汇总成表。新增**求职模式**（定位句 + 精选作品 + 简历下载）和**响应式双端 + 固定标签导航**（电脑 1120px 宽版、手机自适应，顶部固定导航点标签跳栏目）。v4 新增**简历模板**：第二套网站模板“简历模板 · 冰蓝宣言风”，固定毛玻璃顶栏、居中使命宣言、价值观卡、作品矩阵、真实计数、动态列表，手机底部标签栏。v5 新增**一键真部署**：`--deploy` 到 Netlify / Vercel / GitHub Pages，一条命令出微信能打开的长久链接，第一次自动建站/建仓库，之后重新部署更新同一个地址。v6 新增**4 套高星模板**：Simplefolio 极简开发者风、Academic 学术 CV 风、Bootstrap Resume 侧边栏简历风、三列作品集画廊风，只借鉴 GitHub 高星模板的版式、原创实现，模板共 6 套可选。v7 新增**4 套 Awwwards 模板**：Vast 全屏影像风（Site of the Day 2026-04-01，7.65/10 本榜最高分）、Norris 杂志编辑风（Site of the Year 2026）、Lama 获奖作品集风（Site of the Month 2026-07）、Bulgari 章节探索风（Site of the Day 2026），只借鉴获奖站的版式与动效思路、原创实现，模板共 10 套可选。v8 新增**边缘项目导航**：10 套模板的生成页都带固定在屏幕边缘的作品导航栏，桌面右侧纵栏、手机底部横条，点作品编号 + 短标题平滑跳到对应作品，滚动时当前作品高亮；作品少于 2 件不显示。v9 新增**3 个真实示例站**：橙子商家站（Lama 模板，真实价格 10斤59 / 20斤99 + 真实下单表单）、花店商家站（三列模板，不挂价、只写价格咨询 + 真实预订表单）、吴鸿作品集求职站（Norris 模板，求职模式，15 件作品，6 件账号成果只写核实过的数字，9 件视觉作品用海边片真实镜头图）；单站作品上限从 12 件提到 15 件。v10 新增**发布后管理**：已发布站列表（状态/链接/访问/订单）、自定义域名（平台确认后才显示“已绑定”）、SEO、访问统计、订单通知（未读/待处理）、备份与恢复（导出 JSON、导入为新站或覆盖）。v11 新增**10 套 Awwwards 模板**：Santioni 漫画叙事风（SOTM 2026-10，8.09/10）、Sleep Well 平静编辑风（SOTD 2026-01-28，8.03/10）、Shopify 文艺复兴画廊风（SOTM 2026-02，7.92/10）、MindMarket 轻量研究风（SOTM 2025-12，7.85/10）、Jesper Landberg 开发者作品集风（SOTD 2026-09-29，7.73/10）、Léo Parpeix 艺术总监风（SOTD 2026-09-14，7.69/10）、Victor Furuya 动效字体风（SOTD 2026）、Studio Namma 弹性工作室风（SOTD 2026）、Scout 电影配置器风（E-commerce of the Year 2026）、Bruno 关卡地图风（SOTM 2026-01），只借鉴获奖站的版式与动效思路、原创实现，模板共 20 套可选。v11 新增**Agent 导航栏**：网页版顶部固定导航栏（桌面）/ 底部标签栏（手机），6 个入口：首页、我的网站、真实示例站、已发布管理、订单、站点管理；订单入口带全站新订单数红点；没有已发布站时，已发布管理如实提示并落到“我的网站”。

> One-sentence website builder, portfolio-first: describe the site you want, get a working portfolio or landing page with a real form. Revise it by talking, every version saved. v3 adds a job-seeking mode and a responsive layout with a fixed tab nav. v4 adds a second website template, the resume template: a fixed frosted-glass top bar, centered mission declaration, value cards, works matrix, real-count stats and a news list, with a bottom tab bar on mobile. v5 adds one-click real deploy to Netlify / Vercel / GitHub Pages: one command gives a lasting https link that opens in WeChat. v6 adds four more website templates inspired by high-star GitHub templates (Simplefolio, AcademicPages, Start Bootstrap Resume, learning-zone 3-col-portfolio): same content, four new layouts, six templates in total. v7 adds four more templates inspired by Awwwards-winning sites (Vast, Lando Norris, Lama Lama, Bulgari Eclettica): same content, four new layouts, ten templates in total. v8 adds a fixed edge project nav to all ten templates: a right-edge vertical bar on desktop, a bottom bar on mobile — click a work to jump to it, with scroll highlighting; hidden when there is only one work. v9 adds three real example sites (orange shop with real prices and a real order form, flower shop with no prices — price on consultation only, and a 15-work job-seeking portfolio for 吴鸿 with verified numbers and real seaside stills), and raises the per-site work cap from 12 to 15. v10 adds post-publish management: a published-sites list (status/links/views/orders), custom domains (shown as bound only after the platform confirms), SEO, visit stats, order notifications (unread/pending), and backup & restore (export JSON, import as a new site or overwrite). v11 adds ten more templates inspired by Awwwards-winning sites (Santioni, Sleep Well, Shopify Renaissance Edition, MindMarket, Jesper Landberg, Léo Parpeix, Victor Furuya, Studio Namma, Scout Motors, Bruno Simon): twenty templates in total, and an Agent navigation bar in the web UI (six entries, with a new-order badge on Orders).

## 30 秒上手

```bash
# 零依赖，Python 3.8+ 就行
# ---- 商家：卖东西的落地页 ----
python3 agent.py "做个卖橙子的页面，10斤59，20斤99，带收货表单"
# 已生成：第 1 版 · 橙子 · 新鲜直达
# 文件：sites/橙子/index.html

# 定点改，不整页重做
python3 agent.py --revise "换成绿色" --site 橙子
python3 agent.py --revise "把标题改成赣南脐橙" --site 橙子

# ---- 作品集：一句话生成 ----
python3 agent.py --portfolio "摄影作品集，海边度假" --type 摄影 --style 日系胶片 --layout 大图网格
# 已生成作品集：第 1 版 · 摄影作品集（摄影/日系胶片/大图网格，作品 6 件）

# 不加 --portfolio 也行，带“作品集”三个字就自动按作品集生成
python3 agent.py "做个插画作品集，四季" --style 活泼 --layout 瀑布流

# ---- 简历模板：第二套网站模板 ----
python3 agent.py --portfolio "摄影作品集，海边度假" --template resume
# 已生成作品集：第 1 版 · 摄影作品集（摄影/日系胶片/大图网格，作品 6 件 · 简历模板 · 冰蓝宣言风）
python3 agent.py --job --portfolio "求职摄影作品集" --design-template resume --role 摄影师 --city 上海 \
  --phone 13800000000 --email test@example.com --headline "摄影师 · 专注摄影，用画面讲故事"
# 求职模式 + 简历模板：定位句、4 件精选作品、PDF 简历下载都保留

# 切换已有网站的模板（作品、插入、求职资料原样保留）
python3 agent.py --set-template resume --site 摄影作品集
python3 agent.py --site 摄影作品集 --option designTemplate=standard
python3 agent.py --revise "换成简历模板" --site 摄影作品集

# ---- 求职模式：一句话生成求职作品集 ----
python3 agent.py --job --portfolio "求职摄影作品集" --title 求职摄影 --type 摄影 \
  --role 摄影师 --city 上海 --available 随时到岗 \
  --phone 13800000000 --wechat testwx --email test@example.com \
  --headline "摄影师 · 专注摄影，用画面讲故事" \
  --awards "2025 摄影大赛一等奖" --recommendation "他非常靠谱。—— 前同事" \
  --resume 我的简历.pdf
# 已生成作品集：第 1 版 · 求职摄影（摄影/极简/大图网格，作品 4 件）
# 求职模式：定位句“摄影师 · 专注摄影，用画面讲故事”，精选作品 4 件

# 改求职资料（定位、联系、获奖、推荐、简历），作品和插入不丢
python3 agent.py --site 求职摄影 --set-job --headline "摄影师 · 海边与城市" --city 杭州

# ---- 网页版：生成、预览、改版、看订单、导表，都在一个页面 ----
python3 agent.py --serve
# 打开 http://127.0.0.1:8000
```

## 一键识别建站（多文件 + 多链接，一次分类成站）

把一堆素材一次丢进来，Agent 按类型分类，再直接建成作品集网站，并逐项打印分类报告：

```bash
python3 agent.py --smart-build 海边1.jpg 海边2.jpg 作品.pdf \
  --links https://www.bilibili.com/video/BV1xxxx https://example.com/介绍 \
  --note "海边度假作品集" --type 摄影 --style 日系胶片 --layout 大图网格
# 已生成作品集：第 1 版 · 海边度假作品集
# 分类报告：
#   海边1.jpg -> 作品（图片作品） · 海边1
#   海边2.jpg -> 作品（图片作品） · 海边2
#   作品.pdf -> 附件插入（附件插入（文档）） · 作品.pdf
#   https://www.bilibili.com/video/BV1xxxx -> 视频作品（视频作品（视频站链接）） · www.bilibili.com · 视频 3
#   https://example.com/介绍 -> 链接插入
```

分类规则：

| 输入 | 分到哪里 |
|---|---|
| 图片 `.jpg/.png/.webp/.gif` | 作品，按文件名/说明起名 |
| 视频 `.mp4/.mov/.webm` | 视频作品，拷进 `assets/` 后用 `<video>` 播放 |
| 视频站链接（B站 / YouTube / 抖音 / Vimeo 等） | 视频作品，渲染成“在视频站观看”的外链卡片 |
| PDF / 文档 `.pdf/.doc/.docx/.txt` 等 | 附件插入，PDF 可在线查看、可下载 |
| 其他链接 | 链接插入 |

网页版里也有同样的入口：首页“3. 一键识别建站”，多选文件（能拖入）+ 一行一个链接 + 一句说明，点一下就建站。一键识别也支持 `--template resume`，直接按简历模板成站。

## 简历模板（第二套网站模板）

生成网站时先在「网站模板」里二选一：**经典作品集模板**（原来的），或**简历模板 · 冰蓝宣言风**（v4 新增，来自模板网站的版式）。两套模板共用同一套作品、插入和求职资料，只换版式，切换不丢东西。

| | 经典作品集模板 | 简历模板 · 冰蓝宣言风 |
|---|---|---|
| 顶栏 | 固定导航栏 | 固定毛玻璃顶栏（半透明 + 模糊） |
| 头图 | 标题 + 副标题 | 居中使命宣言大标题 + 使命一句 + 关键词条 |
| 中间 | 关于我、作品、获奖、过程、联系 | 使命 + 3 条价值观卡、作品三列矩阵、深蓝数据计数区、动态列表 |
| 手机 | 自适应排版 | 自适应排版 + 底部固定标签栏 |
| 数据区 | 无 | 只显示真实计数，不编数字 |

版式细节：

- **固定毛玻璃顶栏**：半透明加模糊，左品牌、右导航（首页 / 使命 / 作品 / 动态 / 联系我），点标签平滑跳到对应栏目，滚动时当前栏目高亮。
- **居中使命宣言 Hero**：大标题 + 使命一句 + 关键词条（类型、风格、作品集），求职模式下定位句和岗位、城市也显示在这里。
- **使命 + 3 条价值观卡**：`01 / 02 / 03` 编号，每条是“标题：说明”式，如“专注：每一张照片都先想清楚要讲什么，再按快门。”文案按作品类型取缺省值，生成时可用补充说明覆盖。
- **作品三列矩阵**：和经典模板一样的作品区（图片 / 视频 / 链接卡片），求职模式下每件带背景六项（担任角色、解决的问题、我做了什么、结果、工具、周期），前 2 件带过程材料。
- **深蓝数据计数区**：只显示从作品里数出来的真实计数——作品数、分类数、获奖与证明数、动态数；没给的奖项不出现，数字绝不编造。
- **动态列表**：2–3 条动态，缺省是模板示例文案，生成后请按自己的真实记录替换。
- **联系区与页脚**：联系表单 + 求职联系方式（电话、邮箱可直接点，微信、城市、到岗时间直接可见，给了简历就有“下载 PDF 简历”按钮）。
- **手机底部标签栏**：手机上底部固定标签栏（首页 / 使命 / 作品 / 动态 / 联系我），电脑上不显示。
- **响应式**：内容区 1120px，电脑 900px 以上作品三列网格、使命大标题 52px，手机自适应（一列或两列，统计区两列）。

切换模板的四种方式（效果一样）：

```bash
# 生成时选
python3 agent.py --portfolio "摄影作品集，海边度假" --template resume
python3 agent.py --portfolio "摄影作品集，海边度假" --design-template resume

# 改已有网站
python3 agent.py --set-template resume --site 摄影作品集
python3 agent.py --site 摄影作品集 --option designTemplate=resume

# 说话改
python3 agent.py --revise "换成简历模板" --site 摄影作品集
python3 agent.py --revise "换成经典模板" --site 摄影作品集
```

网页版在“2. 作品集选项”里有「网站模板」下拉框和“切换当前站模板”按钮，生成求职作品集时也会按所选模板生成。预览、发布和导出的 HTML 都按所选模板真实渲染。

求职模式在简历模板里完整保留：定位句、4 件精选作品（每件带背景六项，前 2 件带过程）、获奖与数据证明、推荐区、联系方式和 PDF 简历下载、精选不在 3–5 件时提醒；改版不会冲掉求职资料、简历、作品背景、图片和插入内容。

## 新增 4 套高星模板（v6）

站里 Agent 和开源仓库同步到 6 套模板。新增的 4 套只借鉴 GitHub 高星开源模板的**版式**，是原创实现，**未复制上游代码**；每套模板在网页版选择界面和生成页面页脚都注明原仓库、星数与协议。

| 模板 | 原仓库 | 星数 | 协议 | 版式要点 |
|---|---|---|---|---|
| Simplefolio · 极简开发者风 | [cobiwave/simplefolio](https://github.com/cobiwave/simplefolio) | 14.2K | MIT | 居中大标题 Hero、作品左右交错行、滚动显现动画（IntersectionObserver，`.rv`）、技能/分类条 |
| Academic · 学术 CV 风 | [academicpages/academicpages.github.io](https://github.com/academicpages/academicpages.github.io) | 17.8K | MIT | 左侧个人信息栏（姓名/角色/城市/联系方式）+ 右侧代表作列表、发表/动态列表 |
| Bootstrap Resume · 侧边栏简历风 | [StartBootstrap/startbootstrap-resume](https://github.com/StartBootstrap/startbootstrap-resume) | 约 2.2K | MIT | 固定彩色左栏边栏 + 关于/经历/作品/技能/荣誉分段 |
| 三列作品集画廊风 | [learning-zone/website-templates](https://github.com/learning-zone/website-templates)（3-col-portfolio） | 6.0K | MIT | 深色顶栏 + 可用的分类筛选（按作品 category，`data-cat`）+ 三列网格 + 分页脚本（每页 6 件） |

用法示例：

```bash
# 生成时选
python3 agent.py --portfolio "摄影作品集，海边度假" --template simplefolio
python3 agent.py --portfolio "摄影作品集，海边度假" --template academic
python3 agent.py --job --portfolio "求职摄影作品集" --template bootstrap-resume --role 摄影师 --city 上海
python3 agent.py --portfolio "摄影作品集，海边度假" --template three-col

# 改已有网站
python3 agent.py --set-template academic --site 摄影作品集
python3 agent.py --site 摄影作品集 --option designTemplate=three-col

# 说话改
python3 agent.py --revise "换成极简模板" --site 摄影作品集
python3 agent.py --revise "换成学术模板" --site 摄影作品集
python3 agent.py --revise "换成侧边栏简历" --site 摄影作品集
python3 agent.py --revise "换成三列作品集" --site 摄影作品集
```

6 套模板共用同一套作品、插入和求职资料，只换版式，切换不丢东西。求职模式在 4 套新模板里完整保留：定位句、4 件精选作品（每件带背景六项，前 2 件带过程）、获奖与数据证明、推荐区、联系方式（电话 `tel:` / 邮箱 `mailto:` / 微信 / 城市 / 到岗时间）和 PDF 简历下载；计数只从作品里数，不编数字。

## 新增 4 套 Awwwards 模板（v7）

站里 Agent 和开源仓库同步到 20 套模板（v11 之前是 10 套）。新增的 4 套只借鉴 Awwwards 获奖站的**版式与动效思路**，是原创实现，**未复制原站代码、图片、品牌和文案**；每套模板在网页版选择界面和生成页面页脚都注明灵感来源、奖项和分数。

| 模板 | 灵感来源 | 奖项 / 分数 | 版式要点 |
|---|---|---|---|
| Vast · 全屏影像风 | [Awwwards · Vast](https://www.awwwards.com/) | Site of the Day 2026-04-01 · 7.65/10（本榜最高分） | 全屏 Hero（第一件作品的大图/视频满屏）+ 真实数据带（作品数/分类数/获奖数/动态数，只用真实计数）+ 全幅大图作品、滚动显现 |
| Norris · 杂志编辑风 | [Awwwards · Lando Norris](https://www.awwwards.com/) | Site of the Year 2026 | 期号行（类型 · 年份范围 · N 篇作品 · 第 N 期）、超大衬线标题、01–06 描边编号作品条目、专栏双栏 |
| Lama · 获奖作品集风 | [Awwwards · Lama Lama](https://www.awwwards.com/) | Site of the Month 2026-07 · Portfolio Honors 2026-06 | (01)–(06) 索引编号、全幅封面、分类条、荣誉大字列表 |
| Bulgari · 章节探索风 | [Awwwards · Bulgari Eclettica “Emerald Strata”](https://www.awwwards.com/) | Site of the Day 2026 | 五章导航 + 右侧进度点、第一至五章编号、视差脚本；前 5 件作品成章，第 6 件起进“更多作品” |

用法示例：

```bash
# 生成时选
python3 agent.py --portfolio "摄影作品集，海边度假" --template vast
python3 agent.py --portfolio "摄影作品集，海边度假" --template norris
python3 agent.py --job --portfolio "求职摄影作品集" --template norris --role 摄影师 --city 上海
python3 agent.py --portfolio "摄影作品集，海边度假" --template lama
python3 agent.py --portfolio "摄影作品集，海边度假" --template bulgari

# 改已有网站
python3 agent.py --set-template vast --site 摄影作品集
python3 agent.py --set-template bulgari --site 摄影作品集
python3 agent.py --site 摄影作品集 --option designTemplate=norris

# 说话改
python3 agent.py --revise "换成 Vast 模板" --site 摄影作品集
python3 agent.py --revise "换成 Norris 杂志编辑模板" --site 摄影作品集
python3 agent.py --revise "换成 Lama 获奖作品集模板" --site 摄影作品集
python3 agent.py --revise "换成宝格丽章节探索模板" --site 摄影作品集
```

20 套模板共用同一套作品、插入和求职资料，只换版式，切换不丢东西。求职模式在 4 套新模板里完整保留：定位句、4 件精选作品（每件带背景六项，前 2 件带过程）、获奖与数据证明、推荐区、联系方式（电话 `tel:` / 邮箱 `mailto:` / 微信 / 城市 / 到岗时间）和 PDF 简历下载；计数只从作品里数，不编数字。

**WebGL / 3D / 可拖动探索无法在单文件页面里复刻，如实说明，不假装：**原站 Vast 和 Bulgari 用了 WebGL / 3D / 可拖动探索，这些在单文件 HTML 里做不到一比一复制。代替做法写在模板页脚里：Vast 用第一件作品的大图/视频做全屏 Hero + 真实数据带；Bulgari 用滚动视差（背景随滚动位移）+ 五章导航和右侧进度点代替可拖动探索。Norris 的超大标题、描边编号和 Lama 的索引编号、全幅封面都是纯 CSS 实现，和原站观感最接近的几处。

## 新增 10 套 Awwwards 模板与 Agent 导航栏（v11）

模板从 10 套扩到 20 套。新增的 10 套只借鉴 Awwwards 获奖站的**版式与动效思路**，是原创实现，**未复制原站代码、图片、品牌和文案**；每套模板在网页版选择界面、设置下拉和生成页面页脚都注明灵感来源、奖项和分数，并写明原站 WebGL / 3D / 声音 / 可拖动探索在单文件页面里做不到的部分与代替做法。

| 模板 key | 模板名 | 灵感来源 | 奖项 / 分数 | 版式要点 | 原站做不到的部分与代替做法 |
|---|---|---|---|---|---|
| `santioni` | Santioni 漫画叙事风 | [Awwwards · Santioni Spirits](https://www.awwwards.com/) | Site of the Month 2026-10 · 8.09/10 | 作品像一格格漫画往下讲，带“第1格”格号与瓶身配色条 | 3D 漫画叙事与按瓶换全站配色未复刻，改用漫画格 + 主色配色条代替 |
| `sleepwell` | Sleep Well 平静编辑风 | [Awwwards · Sleep Well Creative](https://www.awwwards.com/) | Site of the Day 2026-01-28 · 8.03/10 | 深夜蓝底、安静大字、月亮呼吸动效 | 声音与沉浸式交互未复刻，改用平静排版与呼吸动效代替 |
| `renaissance` | Renaissance 文艺复兴画廊风 | [Awwwards · Shopify Renaissance Edition](https://www.awwwards.com/) | Site of the Month 2026-02 · 7.92/10 | 每件作品是一章（第壹章起），配一幅会缓缓移动的“油画” | 会动的 3D 油画未复刻，改用缓慢平移缩放的画框代替 |
| `mindmarket` | MindMarket 轻量研究风 | [Awwwards · MindMarket](https://www.awwwards.com/) | Site of the Month 2025-12 · 7.85/10 | 干净白底、数字与结论先行、真实计数带 | 2D 画布动效未复刻，改用干净排版与真实计数带代替 |
| `landberg` | Landberg 开发者作品集风 | [Awwwards · Jesper Landberg](https://www.awwwards.com/) | Site of the Day 2026-09-29 · 7.73/10 | 等宽字体、代码注释感的项目列表 | WebGL 作品展示未复刻，改用等宽字体项目列表代替 |
| `parpeix` | Parpeix 艺术总监风 | [Awwwards · Léo Parpeix](https://www.awwwards.com/) | Site of the Day 2026-09-14 · 7.69/10 | 超大编号与色块画廊 | WebGL / 3D 动效未复刻，改用超大编号与色块画廊代替 |
| `furuya` | Furuya 动效字体风 | [Awwwards · Victor Furuya ’26](https://www.awwwards.com/) | Site of the Day 2026 | 标题逐字跳动、分类跑马灯、作品像一首首曲目 | 物理感滚动与 WebGL 未复刻，改用逐字跳动标题 + 分类跑马灯代替 |
| `namma` | Namma 弹性工作室风 | [Awwwards · Studio Namma](https://www.awwwards.com/) | Site of the Day 2026 | 网格卡片带弹性悬停动效 | 弹性 WebGL 动效未复刻，改用弹性悬停网格卡片代替 |
| `scout` | Scout 电影配置器风 | [Awwwards · Scout Motors](https://www.awwwards.com/) | E-commerce of the Year 2026 | 宽银幕 Hero + SCENE 分镜 + 规格配置区与下单表单 | 3D 车辆渲染与配置器未复刻，改用宽银幕 Hero + SCENE 分镜 + 真实规格卡代替 |
| `bruno` | Bruno 关卡地图风 | [Awwwards · Bruno Simon Portfolio](https://www.awwwards.com/) | Site of the Month 2026-01 | 作品是一关关的旅程，带一张关卡路线图 | 可驾驶的 3D 世界未复刻，改用关卡路线图 + 逐关作品代替 |

用法示例：

```bash
# 生成时选（一句话里带模板名也行，如“做个漫画叙事风作品集”）
python3 agent.py --portfolio "摄影作品集，海边度假" --template santioni
python3 agent.py --job --portfolio "求职摄影作品集" --template furuya --role 摄影师 --city 上海
python3 agent.py --portfolio "摄影作品集，海边度假" --template scout

# 改已有网站
python3 agent.py --set-template scout --site 摄影作品集
python3 agent.py --set-template bruno --site 摄影作品集

# 说话改
python3 agent.py --revise "换成漫画叙事模板" --site 摄影作品集
python3 agent.py --revise "换成动效字体模板" --site 摄影作品集
python3 agent.py --revise "换成电影配置器模板" --site 摄影作品集
```

每套模板都有一句话提示语（`TEMPLATE_HINTS`，网页版选模板时实时显示）：告诉你它适合做什么、长什么样。10 套新模板在生成、预览、导出（单文件 HTML + zip）、求职模式、模板切换（`--set-template` 与说话改版关键词）、边缘项目导航（`.edgenav`，与 work-1..N 一一对应）、SEO 与发布后管理、3 个真实示例站里都真实生效；Scout 模板在橙子示例站上出规格配置区（只用站里真实的 10斤59 / 20斤99）与真实下单表单，花店站仍不挂价、只写价格咨询。

### Agent 导航栏（v11）

网页版（`--serve`）顶部多了一条固定导航栏（桌面）/ 底部标签栏（手机），6 个入口：**首页、我的网站、真实示例站、已发布管理、订单、站点管理**。点入口平滑滚动到对应区，当前区自动高亮；订单入口带全站新订单数红点（`GET /api/published` 各站 `newOrders` 之和，打开订单列表即清未读）；订单 / 站点管理没有选中站时，自动选最近一个站（`GET /api/sites`，新增接口，列出全部站点）；还没有已发布或已部署的网站时，点“已发布管理”如实提示“还没有已发布或已部署的网站…”，并落到“我的网站”，不是死按钮。

与托管版 Agent 的区别（说清楚）：仓库版没有独立的工作区标签页，所以“订单”和“站点管理”不是打开一个新标签页，而是滚动到“发布后管理”区里的订单列表 / 站点设置控件；“我的网站”是新增的一区（`GET /api/sites`），列出全部站点、点“打开”在右侧预览。除此之外，6 个入口、红点、空态提示与托管版一致。

v11 还修了一个示例站的旧问题：先跑 `python3 agent.py "做个卖橙子的页面，10斤59，20斤99"` 会把示例站“橙子”盖成商家站，之后 `--example 橙子` 会把商家站当示例站返回，导致 `--set-template` 报错“只有作品集站点能切换网站模板”。现在 `build_example` 只认 `kind == "portfolio"` 的示例站，盖掉的站会重新生成示例站（订单文件不动）。

## 边缘项目导航（v8）

20 套模板的生成页都带一个固定在屏幕边缘的作品导航栏（`.edgenav`），不用任何设置，生成就有：

- **桌面端**：固定在右侧边缘、纵向排列，逐件列出作品（编号 + 短标题，如 `01 海边日落`），点击平滑滚动到对应作品；滚动时正在看的那件自动高亮（`IntersectionObserver`）。每件作品都有 `id="work-N"` 锚点，导航链接与之一一对应。
- **手机端**：收成底部横向条，可横向滑动，点作品同样跳转；页面本身不横向滚动，底部留白防遮挡。
- **作品少于 2 件时不显示导航**，只有一件作品没必要占一个栏。
- **共用一套实现**：`agent.py` 里一个 `edge_nav_html()` + `EDGE_NAV_CSS` + `EDGE_NAV_JS`，10 个模板共用，不是每个模板各写一套；求职模式下导航列全部作品（v9 起渲染改为展示全部作品，不再只列精选；精选仍用于标识重点作品与 3–5 件提醒）。

三处特殊处理（和站里那版一样）：

1. **Bulgari 章节探索风**：原来在右缘的章节进度轨（`.dots`）改到左缘，避开右缘的作品导航；前 5 件作品成章，章节本身就是 `work-1` 到 `work-5` 锚点，第 6 件起进“更多作品”，锚点顺延为 `work-6` 起。
2. **简历模板**：手机端底部本来已有固定标签栏，边缘导航条抬到标签栏之上（`bottom:66px`），底部留白加到 118px，不遮挡内容和标签栏。
3. **三列作品集画廊风**：分类筛选或分页可能把作品藏起来，点导航会先切回“全部”并翻到对应作品所在页，再平滑跳过去（`window.__edgeNavReveal`）。

旧网站不用重建：作品集站重新导出一次（`--export`）就带上——导出时先按 `meta.json` 重渲染一次 `index.html` 再打包，不产生新版本；改模板、说话改版也会重渲染，同样带上。商家站导出不重渲染（可能含大模型定制 HTML），不受影响。

## 真实示例站（v9）

首页（网页版“0. 真实示例站”）和命令行都有 3 个真实示例站，点一个就能看，复制成自己的站再改。全部用真实内容，不编价格、数字、联系方式和图片：

| 示例站 | 模板 | 内容与真实数据规则 |
|---|---|---|
| 橙子商家站 | Lama 获奖作品集风 | 真实价格：10斤59、20斤99；真实下单表单（规格选择 + 收货地址 + 数量）；2 件规格作品，边缘导航 2 项 |
| 花店商家站 | 三列作品集画廊风 | **没有任何核实过的花价，不挂价**：页面只写“价格咨询”，文案写明“价格按花材确认，请先咨询”；真实预订表单（姓名/电话/需求/预订日期）；2 件作品，边缘导航 2 项 |
| 吴鸿作品集求职站 | Norris 杂志编辑风 · 求职模式 | 15 件作品：6 件账号成果只写 2026-12-05 从用户分享里核实过的数字（魔塔 TapTap 9.0 分、2301 条评价、67万+下载；TikTok Nina @ninalife99 753.7K 赞、单条最高 6.5M 播放；TikTok Cc @cc997213 29K 赞、单条最高 886.2K 播放；闲鱼卖出 1549 件、赚了 137550.41 元；淘宝彩萝卜商店 4.9 分、年销量 5000+、近 3 个月好评率 100%）；9 件视觉作品用海边片 v9 的真实镜头截图（`examples/assets/shot-01.jpg` 至 `shot-09.jpg`，随仓库分发，生成时拷进 `sites/吴鸿作品集/assets/`）；定位句“把 AIGC 创意做成内容，再用数据验证结果。”；**联系方式全部留空**，不编电话/邮箱/微信 |

```bash
# 列出 3 个示例站
python3 agent.py --list-examples
# 生成 / 打开一个示例站（重复调用返回同一个站，不建新站、不产生新版本）
python3 agent.py --example 橙子
python3 agent.py --example 花店
python3 agent.py --example 作品集        # 也可以写 --example 吴鸿作品集
# 网页版：打开 http://127.0.0.1:8000，点“0. 真实示例站”里的按钮
```

- **单站作品上限从 12 件提到 15 件**：渲染、边缘导航、页脚计数、导出、手工增删都按 `MAX_WORKS = 15` 走；第 16 件会被拒（“作品已满 15 件”）。求职模式渲染也改了：**展示全部作品（最多 15 件），不再只列精选**；精选（featured）仍用于标识重点作品，求职模式精选 3–5 件的提醒照常按 featured 数判断。吴鸿作品集站有 4 件精选（前 4 件账号成果），带背景六项，前 2 件带过程材料。
- **没有原图文件的作品只做文字 + 数据卡**：6 件账号成果没有原图文件，页面上就是文字加数据，不假装有图；9 件海边镜头有真实截图，才显示图片。
- **示例站的下单 / 预订表单是真的**：橙子站的表单带规格选择与收货地址，花店站的表单带需求与预订日期，提交走 `/api/order`（网页版里进订单表，离线打开时 fallback 到 localStorage）。
- 仓库里 `sites/` 下的橙子、花店已用新模板重新生成，新增 `sites/吴鸿作品集`；旧的历史版本文件（橙子站的 v2/v3）已删掉，只留新的一版；`examples/assets/` 里的 9 张海边镜头图随仓库一起分发，在任何一台机器上 `--example 作品集` 都能生成。

## 发布后管理（v10）

网站发布后能管起来，不用每次都重新建站。网页版在“7. 发布后管理”里，命令行见下面。

```bash
# 已发布站列表：状态、链接、发布时间、上次更新、累计访问、订单数
python3 agent.py --list-published
# 一个站的访问统计：累计、今日、最近 7 天
python3 agent.py --site-stats --site 橙子
# 自定义域名（只填域名，不带 https://）
python3 agent.py --set-domain www.example.com --site 橙子
# SEO：标题、描述、关键词、分享图，写进发布/导出/部署的 HTML 头里，空着就留空
python3 agent.py --seo-title "新鲜橙子直达" --seo-description "现摘现发" --seo-keywords "橙子,新鲜水果" --site 橙子
# 统计 ID：GA 填 G-XXXX，Plausible 填域名；填了才注入官方统计脚本，不填不注入
python3 agent.py --analytics-id G-XXXXXXXX --site 橙子
# 订单：列出并清未读；把第 N 条标为已处理（从 0 数）
python3 agent.py --orders --site 橙子
python3 agent.py --mark-handled 0 --site 橙子
# 备份与恢复：导出整个项目（站点数据 + 页面 HTML + 素材原文件）
python3 agent.py --backup --site 橙子
python3 agent.py --import-backup 橙子-backup.json --import-mode new        # 导入为新网站
python3 agent.py --import-backup 橙子-backup.json --import-mode overwrite --site 橙子  # 覆盖当前网站
# 删除整个项目：必须加 --yes 二次确认
python3 agent.py --delete-site 橙子 --yes
```

- **自定义域名，诚实口径**：填域名保存后，状态先是“待确认”，并按部署目标给出要在注册商加的 DNS 记录（Netlify A + CNAME、Vercel A + CNAME、GitHub Pages 四条 A + CNAME）；**本站托管不能绑域名**，会直接告诉你要先真部署。部署到 Netlify/Vercel 时域名会自动提交给平台，**只有平台确认（Netlify 的 custom_domain 对上、Vercel 的 verified=true、GitHub Pages 的 cname 对上）才显示“已绑定”**，否则一直显示“待确认”加原因。没部署过、没配好 DNS、平台没确认时绝不假装。
- **访问统计，诚实口径**：发布页带回传计数，统计看累计、今日和最近 7 天（零填充、真实星期标签）。**只计回传成功的访问**，离线打开、回传失败、被拦截的都不计，所以可能少于实际访问量，界面和 API 都注明这一点。
- **订单通知**：新订单开始是未看、未处理，项目列表和订单页显示新订单数和待处理数；打开订单列表自动清未读；订单可按全部/未处理/已处理筛选、逐条标已处理；导出订单 CSV 新增“处理状态”列。
- **备份与恢复**：一键导出整个项目备份 JSON（站点数据 + 页面 HTML + 素材原文件），导入时由你选“导入为新网站”或“覆盖当前网站”；损坏的备份（不是 JSON、缺备份标识、缺站点数据或页面、素材解码失败）如实拒绝，不建半成品；删除项目要二次确认。
- **重新发布更新同一地址**：改完设置或内容后重新发布/部署，更新的是同一个地址；SEO 和统计脚本写进全部 10 个模板与商家站的发布/导出/部署 HTML 里，边缘导航不受影响。

## 求职模式

求职模式生成时只放最好的 3–5 件精选作品，每件都要讲清背景，简历和联系方式要一键可得。渲染时展示全部作品（v9 起，求职模式也不再只列精选），见“真实示例站（v9）”。

```bash
# 命令行：--job / --job-mode，二者一样
python3 agent.py --job --portfolio "求职摄影作品集" --title 求职摄影 --type 摄影 \
  --role 摄影师 --city 上海 --available 随时到岗 \
  --phone 13800000000 --wechat testwx --email test@example.com \
  --headline "摄影师 · 专注摄影，用画面讲故事" \
  --awards "2025 摄影大赛一等奖；2024 城市摄影展入选" \
  --recommendation "他非常靠谱。—— 前同事" \
  --resume 我的简历.pdf
```

| 选项 | 说明 |
|---|---|
| `--job` / `--job-mode` | 打开求职模式 |
| `--role` | 应聘岗位，如：摄影师 |
| `--city` | 城市，如：上海 |
| `--available` | 到岗时间，如：随时到岗 |
| `--phone` / `--wechat` / `--email` | 联系方式，页面上电话和邮箱可直接点（`tel:` / `mailto:`） |
| `--headline` | 头图定位句，可空（自动生成，如“摄影师 · 专注摄影创作”） |
| `--resume` | PDF 简历文件路径，拷进 `assets/`，页面上出现“下载 PDF 简历”按钮 |
| `--awards "A;B"` | 获奖与数据证明，用 `;` 分隔，只写你给的，不编造 |
| `--recommendation "…" ` | 推荐语，可重复；只写你给的，不编造 |

求职模式生成的东西：

- **头图定位句**：你是谁、申什么岗、能做什么，一眼看清。
- **只生成 4 件精选作品**：每件带背景六项——担任角色、解决的问题、我做了什么、结果、工具、周期；前 2 件带过程材料（选题、分镜、改稿过程）。
- **结果只写定性成果**（如“按期交付，客户确认可用”），不编造数字、奖项和推荐；没给的奖项/推荐就不出现。
- **联系区**：电话、邮箱可直接点，微信、城市、到岗时间直接可见；给了简历就有下载按钮。
- **精选不在 3–5 件时会提醒**：生成和改求职资料时都会打印提醒。

改求职资料不用重建：

```bash
# 命令行
python3 agent.py --site 求职摄影 --set-job --headline "摄影师 · 海边与城市" --city 杭州
python3 agent.py --site 求职摄影 --set-job --resume 新简历.pdf --awards "2025 摄影大赛一等奖"

# 网页版在“5. 求职模式 / 求职设置”里：填岗位和联系方式、传 PDF 简历，点“按求职模式生成作品集”或“保存求职设置到当前站”
# 说话改页面（--revise）不会冲掉求职资料、简历和作品背景
```

## 响应式双端 + 固定标签导航

生成的网站（作品集和商家站）都是电脑、手机双适配的响应式宽版，不再是手机框拉大：

- **电脑**：内容区 1120px，作品三列网格，卖点两列，头图标题 46px（`@media(min-width:900px)`）；简历模板使命大标题 52px。
- **手机**：自动收成适配排版，导航栏可横向滑动，作品一列或两列；简历模板另有底部固定标签栏。
- **顶部固定导航栏**（`position:fixed`）：按网站实际有的栏目自动生成标签——首页、关于我、作品、获奖与经历、过程与证明、推荐、更多内容、联系方式；自定义小节（插入内容区）也按标题进导航。点标签平滑滚动到对应栏目，滚动时当前栏目高亮（`IntersectionObserver`）。简历模板的导航是首页、使命、作品、获奖与证明、过程与证明、推荐、动态、更多内容、联系我。
- **边缘项目导航**（v8，见上节“边缘项目导航（v8）”）：固定在屏幕边缘的作品导航，桌面右侧纵栏、手机底部横条，点作品编号 + 短标题跳到对应作品，滚动时当前作品高亮；作品少于 2 件不显示。
- 商家站的导航是首页、卖点、规格、下单。旧网站不用重建，重新打开就是新版式；改版后导航不会重复出现。

## 作品集选项

| 选项 | 可选值 | 说明 |
|---|---|---|
| 网站模板 `--template` / `--design-template` | standard / resume / simplefolio / academic / bootstrap-resume / three-col / vast / norris / lama / bulgari | 经典作品集模板 / 简历模板 · 冰蓝宣言风 / Simplefolio 极简开发者风 / Academic 学术 CV 风 / Bootstrap Resume 侧边栏简历风 / 三列作品集画廊风 / Vast 全屏影像风 / Norris 杂志编辑风 / Lama 获奖作品集风 / Bulgari 章节探索风；已有站可用 `--set-template` 切换，见上节“新增 4 套高星模板（v6）”和“新增 4 套 Awwwards 模板（v7）” |
| 类型 `--type` | 摄影 / 视频 / 平面设计 / 插画 / 手作 / 写作 / 综合 | 决定示例作品和默认文案 |
| 风格 `--style` | 极简 / 杂志 / 日系胶片 / 暗色画廊 / 美术馆 / 活泼 | 配色、字体、圆角都跟着变 |
| 版式 `--layout` | 大图网格 / 瀑布流 / 单作大图 / 横向画廊 / 时间线 / 图文混排 | 作品区的排布方式 |
| 主色 `--color` | 橙 / 绿 / 蓝 / 红 / 粉 / 紫 / 黑 / 藏青 / 墨绿 / 棕（10 种） | 主色、背景、深色一起换（简历模板缺省为蓝） |
| 头图对齐 `--hero-align` | center / left | 头图标题居中或左对齐 |
| 标题字体 `--heading-font` | serif / sans | 衬线或无衬线 |
| 作品卡片 `--work-card` | rounded / borderless / polaroid | 圆角卡片 / 无边框 / 拍立得 |
| 关于 / 获奖 / 联系 | `--about`、`--awards "A;B"`、`--no-about`、`--no-awards`、`--no-contact` | 开关和内容都能改 |

改选项不用重建，两种方式：

```bash
# 命令行（可重复 --option）
python3 agent.py --site 摄影作品集 --option heroAlign=left --option workCard=polaroid
python3 agent.py --site 摄影作品集 --option style=杂志 --option layout=时间线
python3 agent.py --site 摄影作品集 --option designTemplate=resume

# 说话改（改版后图片和插入内容都在，不会丢）
python3 agent.py --revise "版式改成时间线" --site 摄影作品集
python3 agent.py --revise "换成简历模板" --site 摄影作品集
python3 agent.py --revise "换成绿色" --site 摄影作品集
```

作品最多 15 件，手工增删：

```bash
python3 agent.py --add-work --site 摄影作品集 --work-file 海边1.jpg --work-title "海边日落"
python3 agent.py --site 摄影作品集 --remove-work "海边日落"
python3 agent.py --add-insert --site 摄影作品集 --insert-kind link \
  --insert-url https://example.com/介绍 --insert-title "关于我链接"
python3 agent.py --list   # 列出已有站点
```

## 插入内容

作品可以挂真实图片、视频、外部链接和文件附件；网站还有独立的“插入内容”区：

- **图片**：拷进 `sites/<站点>/assets/`，相对引用 `assets/xxx.jpg`，离线也能看。
- **视频**：本地视频拷进 `assets/`，用 `<video>` 播放；视频站链接渲染成外链卡片。
- **文件附件**：PDF / 文档拷进 `assets/`，PDF 可在线查看、可下载。
- **链接**：外链卡片，点开新标签页。

加插入的两种方式：命令行见上节；网页版在“4. 定点改 / 插入”里，选文件加作品、填链接加插入。

## 它能做什么

- **一句话生成**：商家从话里拆出产品、规格和价格（“10斤59，20斤99”），生成标题、卖点、规格卡片、收货表单；作品集按类型/风格/版式生成 6 件示例作品、关于我、获奖、联系表单，手机上直接能看。
- **简历模板**：见上节，第二套网站模板（固定毛玻璃顶栏、使命宣言、价值观卡、作品矩阵、真实计数、动态列表、手机底部标签栏），生成时二选一，已有站可随时切换。
- **Awwwards 模板**：见上节，Vast、Norris、Lama、Bulgari 4 套获奖站版式，v11 再加 Santioni、Sleep Well、Renaissance、MindMarket、Landberg、Parpeix、Furuya、Namma、Scout、Bruno 10 套，20 套模板共用同一套作品、插入和求职资料，只换版式；原站 WebGL / 3D / 声音 / 可拖动探索无法在单文件页面复刻，页脚写明代替做法。
- **求职模式**：见上节，定位句 + 4 件精选作品（每件带背景六项，前 2 件带过程）+ 获奖/推荐/联系区 + PDF 简历下载，精选不在 3–5 件时提醒；求职模式在简历模板里完整保留。
- **响应式双端 + 固定导航**：见上节，电脑 1120px、作品三列、头图 46px，手机自适应；顶部固定标签导航，点标签跳栏目、滚动高亮当前栏目；边缘项目导航（v8）固定在屏幕边缘，点作品跳到对应作品、滚动高亮当前作品。
- **说话改页面**：只改提到的地方，其余原样保留。作品集改版走结构化改版，图片、插入内容、求职资料不会被改丢；商家站改版后导航不会重复。说话也能换模板（“换成简历模板”/“换成经典模板”）。
- **每次都存版本**：`sites/<站点>/v1.html`、`v2.html`……随时回滚，不怕改坏。
- **表单是真的**：商家收货表单、作品集联系表单提交后，写进 `sites/<站点>/orders.csv`，Excel 直接打开；网页版里也能导出。
- **一键识别**：见上节，一次多个文件+链接，分类后成站，也支持 `--template resume`。

## 导出与上线

**重要：导出的是一个文件夹，不是单个 `.html` 文件。**

```
sites/<站点>/
  index.html      # 当前版
  v1.html v2.html # 历史版本
  assets/         # 图片、视频、PDF 等上传文件，index.html 用相对路径引用
  meta.json       # 生成记录（类型、风格、作品、插入）
  orders.csv      # 客户提交的订单（有订单后才出现）
```

上线方式：把整个 `sites/<站点>/` 文件夹放到任何静态托管（GitHub Pages / Vercel / Netlify），或用命令打成 zip 再传上去：

```bash
python3 agent.py --export --site 摄影作品集
# 已导出：sites/摄影作品集.zip（内含 index.html + assets/）
```

只拷走 `index.html` 一个文件时，图片、视频、附件带不走——这和线上版不同：线上版的图片存在托管的 blob 里，下载的单文件 HTML 里图片仍指向托管地址，所以离线看不到；本地版把文件拷进了 `assets/`，整个文件夹一起走就没这个问题。

## 一键真部署（v5）

不用手动传 zip 了。一条命令把当前网站发到你自己的平台账号，第一次自动建站/建仓库，之后重新部署更新同一个地址，平台确认上线后才返回完整 https 长久链接，微信能打开。

```bash
# Netlify（默认）
python3 agent.py --deploy --provider netlify --site 橙子 --token <Token>
# 或先配环境变量，再部署（不用每次粘贴）
export NETLIFY_AUTH_TOKEN=<Token>
python3 agent.py --deploy --provider netlify --site 橙子

# Vercel
export VERCEL_TOKEN=<Token>
python3 agent.py --deploy --provider vercel --site 橙子

# GitHub Pages
export GITHUB_TOKEN=<Token>
python3 agent.py --deploy --provider github --site 橙子
# 已部署到 github：https://<用户名>.github.io/<站点>/
```

| 平台 | Token 怎么拿 | 环境变量 |
|---|---|---|
| Netlify | netlify.com → 右上角头像 → User settings → Applications → Personal access tokens → New access token | `NETLIFY_AUTH_TOKEN` |
| Vercel | vercel.com → 右上角头像 → Settings → Tokens → Create Token | `VERCEL_TOKEN` |
| GitHub Pages | GitHub → Settings → Developer settings → Personal access tokens → Tokens (classic) → Generate new token (classic)，勾选 `repo` | `GITHUB_TOKEN`（也认 `GH_TOKEN`） |

规则（和站里那版一样）：

- **没配 Token 不发任何请求**，直接打印中文配法，退出码 1。
- **Token 被拒（401/403）如实翻译**，告诉你 Token 不对、已过期或没有权限，重新生成再试；失败不留任何假“已部署”记录。
- **Token 只发给平台官方接口**（`api.netlify.com` / `api.vercel.com` / `api.github.com`），不存进 `meta.json`、不打印、不写日志。下次部署要重新粘贴，或配环境变量。
- **成功才记部署记录**：部署成功后，`sites/<站点>/meta.json` 的 `deployments` 里记一条（平台、链接、站点/仓库名、时间，不含 Token），重新部署更新同一个地址。
- 网页版在“6. 一键真部署”里也有同样的入口：选平台、粘贴一次 Token、点部署。

GitHub 发布仓库代码（把这个 Agent 本身发到 GitHub）和上面不是一回事，那个走 `git init / add / commit / push`，见下面“发布到 GitHub”。

## 发布到 GitHub（把这个仓库发上去）

```bash
git init
git add .
git commit -m "一键建站Agent v11：作品集优先、求职模式、20 套网站模板、Agent 导航栏、一键真部署、边缘项目导航、3 个真实示例站、发布后管理"
git branch -M main
git remote add origin https://github.com/<你的用户名>/one-click-site-agent.git
git push -u origin main
```

注意：`.env` 里有 Key 的话别传，仓库的 `.gitignore` 已经排除了 `.env`、`__pycache__` 和订单文件。推完在 GitHub 上检查一下有没有 `.env`，没有就对了。

## 接大模型（可选）

**没配 Key 也能用：内置模板 + 规则改版，上面所有命令都跑得通。**

想让生成和改版更自由（比如按文件名给作品起更像人起的标题），配一个兼容 OpenAI 接口的 Key（DeepSeek、通义、OpenAI 都行）：

```bash
cp .env.example .env   # 填入你的 Key
export OPENAI_API_KEY=sk-xxxx
export OPENAI_BASE_URL=https://api.deepseek.com/v1   # 不填默认 OpenAI
export OPENAI_MODEL=deepseek-chat
python3 agent.py "做个花店落地页，99元一束，带预约表单"
```

有 Key 时生成、改版和作品起名走大模型；**没 Key 或调用失败时自动回落到内置模板，绝不罢工**。本地版不做任何联网识别：图片起名只看文件名和你的说明，不上传图片本身。

## 目录结构

```
agent.py            # 全部逻辑：解析、生成、改版、版本、订单、网页版服务（纯标准库）
sites/              # 生成的站点，每个站点一个目录
  橙子/             # 真实示例站（v9）：Lama 模板，10斤 ¥59 / 20斤 ¥99，真实下单表单
    index.html      # 当前版
    v1.html         # 历史版本
    meta.json       # 生成记录（作品集站里还有 portfolio / works / inserts / job 求职资料；v10 起还有 settings 发布设置、visits 访问统计、deployments 部署记录）
    orders.csv      # 客户提交的订单（有订单后才出现；v10 起新增“处理状态”列）
    orders.json     # 订单原数据（v10 起每条带 seen 未读 / handled 已处理）
  橙子-backup.json  # 项目备份：python3 agent.py --backup --site 橙子 导出（站点数据 + 页面 HTML + 素材原文件）
  花店/             # 真实示例站（v9）：三列模板，不挂价、价格咨询，真实预订表单
  吴鸿作品集/       # 真实示例站（v9）：Norris 模板，求职模式，15 件作品
    assets/         # 9 张海边片真实镜头图（shot-01.jpg 至 shot-09.jpg）
examples/           # 示例站的图片源文件（海边片 9 张镜头图，随仓库分发）
.env.example        # 大模型配置模板
requirements.txt    # 零依赖说明
```

## 路线图

- [x] 一键部署到 Vercel / Netlify / GitHub Pages（v5 已做：`--deploy`，见上节）
- [x] 真实示例站（v9 已做：橙子 / 花店 / 吴鸿作品集，见“真实示例站（v9）”）
- [x] 发布后管理（v10 已做：已发布站列表、自定义域名、SEO、访问统计、订单通知、备份与恢复，见“发布后管理（v10）”）
- [x] 10 套 Awwwards 模板 + Agent 导航栏（v11 已做：Santioni / Sleep Well / Renaissance / MindMarket / Landberg / Parpeix / Furuya / Namma / Scout / Bruno，模板共 20 套；网页版 6 入口导航栏带新订单红点，见“新增 10 套 Awwwards 模板与 Agent 导航栏（v11）”）
- [ ] 微信支付 / 支付宝收款链接
- [ ] 多页站点（首页 + 商品详情 + 关于）
- [ ] 从 Excel / 聊天记录直接导入商品和订单

欢迎提 Issue 和 PR。

## v11 实测与没测到的（诚实说明）

v11 在干净目录实测过（无 Key 的模板模式，脚本 157 项检查，全部通过；测试在 /tmp 的干净副本里跑，真实仓库没进测试站）：10 套新模板逐个生成 6 件作品并导出检查——每套的专属标记（Santioni 漫画格 + 格号 + 瓶身配色条、Sleep Well 月亮 + 第 N 夜、Renaissance 画框 + 第壹章、MindMarket 真实计数带 + 研究编号、Landberg 等宽字体项目行、Parpeix 超大编号、Furuya 逐字标题 + 分类跑马灯 + 曲目行、Namma 弹性卡片、Scout 宽银幕 + SCENE 分镜、Bruno 关卡路线图 + 第 N 关）、页脚灵感来源 + 奖项/分数 + “只借鉴版式”与“未复刻”说明、`.edgenav` 6 项与 work-1..6 一一对应、work 锚点各 6 个、无空引用、导出 zip 含 index.html；10 套旧模板回归，各生成 6 件、边缘导航 6 项；求职模式 + Furuya：定位句、背景六项、动效字体、边缘导航 4 项；模板切换（CLI `--set-template` santioni → 说话改版 furuya → 说话改版 scout）作品不丢；一句话关键词生成（“漫画叙事风”“关卡地图风”）选对模板；橙子商家站生成（10斤59 / 20斤99）与“换成绿色”改版后价格还在；一键识别（真 PNG 成作品、Bilibili 链接成视频作品）建站成功；示例站：橙子切 scout 出规格配置区（¥59 / ¥99 / 10斤装 / 20斤装）+ 真实下单表单 + 边缘导航 2 项，吴鸿作品集切 bruno 出 15 关路线图 + 边缘导航 15 项、15 个核实数字都在、联系方式仍空白，花店切 sleepwell 仍只写价格咨询；SEO 标题写进导出 HTML；备份 JSON 的 `agentVersion` 为 v11；部署缺 Token 时不发请求、直接给中文配法、无部署记录，GitHub 假 Token 拿到真实 401 并正确翻译、失败后无部署记录；网页版首页显示 v11 与“20 套网站模板”、桌面导航栏与手机标签栏 6 个入口都在、新模板 10 个 key 都在选择框、空发布提示文案在、`GET /api/sites` 列出站点、`GET /api/published` 可用、`/site/橙子` 可打开；还修了示例站被同名商家站盖掉后 `--example` 误认的问题（`build_example` 只认 `kind == "portfolio"` 的示例站，盖掉的站会重新生成，订单文件不动），并在干净副本里复现验证过。

以下没测到：

- **成功部署没测到**：没有真实的平台 Token，不能伪造。三家成功流程按官方 API 文档实现，域名提交只在模拟 API 上测过，请用你自己的真 Token 与真域名第一次验证。
- **Netlify / Vercel 的假 Token 翻译这次没测到**：本机沙箱出口代理拦了 Python 直调 `api.netlify.com` / `api.vercel.com`，只报网络问题，没走到 401/403；GitHub 假 Token 这次拿到了真实 401。站里那版在它的环境里已验过三家真实拒绝（Netlify 401、Vercel 403、GitHub 401）。
- **没配 Key，大模型模式没测**，只测了模板模式；有 Key 时生成、改版和作品起名走大模型。
- **真实浏览器 / 微信里的视觉没测到**：新模板只在导出 HTML 与选择框层面核查过标记与结构，没在真机上点过导航栏、边缘导航与下单表单；Vast / Bulgari 全屏 Hero 用真实上传图片的效果也没单独跑过。
- **真实图片进新模板没测到**：10 套新模板的作品媒体区走的是同一套 `_work_media_html`，但没拿真实图片逐套跑过。

## v10 实测与没测到的（诚实说明）

v10 在干净目录实测过（无 Key 的模板模式，脚本 87 项检查，全部通过；测试在 /tmp 的干净副本里跑，真实仓库没进测试站）：域名清洗（去 https:// 与路径、空串、格式不对被拒）；发布设置保存（域名去前缀、状态待确认、没部署过如实说本站托管不能绑、Netlify/Vercel/GitHub 各有 DNS 写法）、SEO 标题/描述/关键词/分享图写进导出 HTML、GA 脚本注入、访问回传 beacon 在、ID 为空不注入、重复套用不叠加、不存在的站被拒；访问统计两次回传累计 2、今日 2、最近 7 天零填充且星期真实、口径注明已回传可能少于实际；订单两条新单都是未看未处理、CSV 有处理状态列、标已处理后待处理 1、按已处理/未处理筛选各剩 1 条、打开列表清未读 2 条、标不存在的序号被拒、老订单缺字段默认未看未处理；已发布列表含 3 个示例站与测试站、字段齐全；域名提交用模拟平台 API 测过——Netlify 平台确认后显示已绑定、Vercel verified=true 显示已绑定、未验证时待确认、Token 被拒时待确认不假装、GitHub Pages cname 对上显示已绑定、没对上待确认；部署缺 Token 时三家都不发请求、直接给中文配法、不留假记录；带域名部署时 CNAME 文件一起发出、部署记录写进 meta、域名状态待确认不假装；GitHub 假 Token 拿到真实 401 并正确翻译，失败后无部署记录；备份含备份标识/meta/HTML/素材、写文件、导入为新站得新 slug、覆盖当前站成功、坏 JSON/格式不对/素材解码失败都被拒、删除没二次确认被拒、二次确认后删掉；10 套模板导出页边缘导航各 6 项（Bulgari 章节导航另计）、模板切换作品不丢、改版换绿色后价格还在、3 个示例站模板与作品数都对、吴鸿作品集 15 个核实数字都在且联系方式空白、花店没有价格只有价格咨询、一键识别分类正确、求职模式 Norris 定位句/4 精选/背景六行 24 个/联系行都在、导出 zip 含 index.html 与 9 张图、作品集站 SEO 标题写进导出 HTML；网页版首页显示 v10、`/api/published`、`/api/stats`、`/api/visit`、`/api/site-settings`、`/site/柚子`、`/api/order`、`/api/orders` 清未读、`/api/mark-handled`、`/api/backup`、`/api/deploy` 缺 Token 返回 400 配法都通过；`agent.py` 和 `README.md` 经 grep 核查，已无已取消的那类导入内容。

以下没测到：

- **成功部署没测到**：没有真实的平台 Token，不能伪造。三家成功流程按官方 API 文档实现，域名提交（Netlify PATCH 站点查 custom_domain、Vercel 查 verified、GitHub Pages 查 cname）只在模拟 API 上测过，请用你自己的真 Token 与真域名第一次验证。
- **Netlify / Vercel 的假 Token 翻译这次没测到**：本机沙箱出口代理拦了 Python 直调 `api.netlify.com`（隧道 403）和 `api.vercel.com`（连接被关），只报网络问题，没走到 401/403；直接用 curl 测同一地址能拿到 Netlify 401 和 GitHub 401。站里那版在它的环境里已验过三家真实拒绝（Netlify 401、Vercel 403、GitHub 401）。
- **没配 Key，大模型模式没测**，只测了模板模式；有 Key 时生成、改版和作品起名走大模型。
- **没真部署到托管上，也没在微信里打开过**；发布页回传在真实微信浏览器里的到达率没法在平台外验证，界面已注明统计为已回传口径；边缘导航的滚动高亮手感、手机底条的滑动表现只在生成的 HTML 里核查过，没在真实浏览器或真机上点过；3 个示例站在真实浏览器/微信里的视觉也没走查过。
- **一键识别里没测真视频文件**，只测了图片、PDF 和视频站链接。
- **带真实图片时 Vast/Bulgari 全屏 Hero 的实图显示没测**（走与已有模板相同的媒体解析路径，Hero 取第一件带图作品）；吴鸿作品集站用的是 Norris 模板，不是 Vast/Bulgari。

## v9 实测与没测到的（诚实说明）

v9 在干净目录实测过（无 Key 的模板模式，脚本 61 项检查，全部通过）：`--list-examples` 列出 3 个示例站；`--example 橙子 / 花店 / 作品集` 各生成正确模板（lama / three-col / norris）与作品数（2 / 2 / 15），重复调用返回同一个站、不产生新版本；橙子站导出 HTML 有 ¥59、¥99、真实下单表单（规格选择 + 收货地址 + 数量）、边缘导航 2 项与 work-1/2 一一对应；花店站导出 HTML 没有任何 ¥ 或“数字+元”的价格，只有“价格咨询”和“按花材确认”，有真实预订表单，边缘导航 2 项；吴鸿作品集站导出 HTML 含全部 15 个核实过的数字（9.0、2301、67万+、753.7K、6.5M、29K、886.2K、1549、137550.41、4.9、5000+、100%、@ninalife99、@cc997213、彩萝卜商店），`assets/` 里 9 张真实 JPEG 图片且 HTML 全部引用，边缘导航 15 项与 work-1..15 一一对应、锚点各出现 1 次，定位句、背景六行 90 个 `bgrow`（15 件 × 6）、过程与证明、联系方式空白（无 `tel:` / `mailto:` /“电话：”）都对，求职模式开、精选 4 件、岗位“AIGC 内容创作者”；模板切换 norris→vast→norris、改版“换成绿色”都不丢作品、不丢价格；10 套模板各生成 6 件作品回归，边缘导航都是 6 项；求职模式生成仍是 4 件精选 + 定位句；一键识别（真 PNG 成作品、真 PDF 进附件插入、Bilibili 链接成视频作品）分类正确；导出 zip 含 `index.html`，作品集站 zip 里有 9 张图片；三家平台缺 Token 时 `--deploy` 都不发请求、直接给中文配法、无部署记录；GitHub 假 Token 拿到真实 401 并正确翻译（“Token 不对、已过期或没有 repo 权限”），失败后无部署记录；网页版 `--serve` 能起来，首页显示 v9 与“真实示例站”，`GET /api/examples` 列出 3 个，`POST /api/example` 建花店站，`/site/吴鸿作品集` 返回 200 且含 edgenav，`assets/shot-01.jpg` 返回 200 且是 JPEG；第 16 件作品被拒（“作品已满 15 件”）；`agent.py` 和 `README.md` 经 grep 核查，已无已取消的那类导入内容；仓库里 `sites/` 下的橙子、花店、吴鸿作品集已重新生成，各只有 v1，作品集站 `assets/` 有 9 张图。

以下没测到：

- **成功部署没测到**：没有真实的平台 Token，不能伪造。三家成功流程按官方 API 文档实现，请用你自己的真 Token 第一次验证。
- **Netlify / Vercel 的假 Token 翻译这次没测**：v9 这轮只测了 GitHub 假 Token（真实 401）；Netlify、Vercel 只测了缺 Token（不发请求、给中文配法）。站里那版在它的环境里已验过三家真实拒绝（Netlify 401、Vercel 403、GitHub 401）。
- **没配 Key，大模型模式没测**，只测了模板模式；有 Key 时生成、改版和作品起名走大模型。
- **没真部署到托管上，也没在微信里打开过**；边缘导航的滚动高亮手感、手机底条的滑动表现只在生成的 HTML 里核查过（CSS/JS 结构 + IntersectionObserver 逻辑），没在真实浏览器或真机上点过；3 个示例站在真实浏览器/微信里的视觉也没走查过。
- **一键识别里没测真视频文件**，只测了图片、PDF 和视频站链接。
- **带真实图片时 Vast/Bulgari 全屏 Hero 的实图显示没测**（走与已有模板相同的媒体解析路径，Hero 取第一件带图作品）；吴鸿作品集站用的是 Norris 模板，不是 Vast/Bulgari。

## v8 实测与没测到的（诚实说明）

v8 在干净目录实测过（无 Key 的模板模式，脚本 131 项检查，全部通过；另有部署假 Token 和网页版抽查，也通过）：10 个模板各生成一个作品集（各 6 件作品），逐个核查导出 HTML——每套都有 `.edgenav`、导航 6 项、href 与 work-1 到 work-6 一一对应、work-1..6 锚点各出现 1 次、导航标题与作品标题一致、EDGE_NAV CSS 与高亮脚本齐全、手机底部横条 CSS 在、无重复 id；三处特殊处理都对（简历模板手机端 edgenav 抬到 `bottom:66px`、底部留白 118px；Bulgari 章节进度轨移到左缘 `left:18px`、无旧 `chapter-N` 锚点、第 6 件在“更多作品”区、章节导航仍指向 work-1..5；三列模板 `__edgeNavReveal` 在、点导航先切回全部再翻页）；1 件和 0 件作品时无 edgenav（helper 本身也返回空）；求职模式 + bulgari 生成，导航 4 项（精选 4 件）、定位句、背景六行 24 个 `bgrow`、联系行、获奖、推荐都在；同一站点在 standard→vast→bulgari→standard 间切换，作品 6 件不丢、导航始终 6 项，共 4 个版本；旧功能回归：卖橙子生成（10斤59 / 20斤99）+ 换绿色改版价格还在、一键识别（真 PNG 成作品、真 PDF 进附件插入、Bilibili 链接成视频作品，识别站 2 件作品导航 2 项）、导出 zip 含 `index.html` 且里面有 edgenav；旧站重导出：把已生成站的 `index.html` 里 edgenav 整段删掉模拟 v7 旧站，重新 `--export` 后 zip 里的 `index.html` 又带上 edgenav，且不产生新版本；商家站导出不重渲染（手动加的标记保留）；三家平台缺 Token 时 `--deploy` 不发请求、直接给中文配法、无部署记录；GitHub 假 Token 拿到真实 401 并正确翻译（“Token 不对、已过期或没有 repo 权限”），失败后无部署记录；网页版 `--serve` 能起来，首页显示 v8，`/site/摄影作品集-vast` 返回 200 且含 edgenav；`agent.py` 和 `README.md` 经 grep 核查，已无已取消的那类导入内容。

以下没测到：

- **成功部署没测到**：没有真实的平台 Token，不能伪造。三家成功流程按官方 API 文档实现，请用你自己的真 Token 第一次验证。
- **Netlify / Vercel 的假 Token 翻译这次没测**：v8 这轮只测了 GitHub 假 Token（真实 401）；Netlify、Vercel 假 Token 在 v7 的测试环境里没走到 API（本机沙箱出口代理拦了），v8 没重测。
- **没配 Key，大模型模式没测**，只测了模板模式；有 Key 时生成、改版和作品起名走大模型。
- **没真部署到托管上，也没在微信里打开过**；边缘导航的滚动高亮手感、手机底条的滑动表现只在生成的 HTML 里核查过（CSS/JS 结构 + IntersectionObserver 逻辑），没在真实浏览器或真机上点过。
- **一键识别里没测真视频文件**，只测了图片、PDF 和视频站链接。
- **带真实图片时 Vast/Bulgari 全屏 Hero 的实图显示没测**（走与已有模板相同的媒体解析路径，Hero 取第一件带图作品）。
- 仓库里 `sites/` 下的橙子、花店示例站还是旧版本生成的 HTML，未重新生成。

## v7 实测与没测到的（诚实说明）

v7 在干净目录实测过（无 Key 的模板模式，110 项检查，全部通过）：4 套新模板各生成一个作品集（各 6 件作品），`meta.json` 的 `designTemplate` 正确，导出 HTML 含各自标志（vast：全屏 `.vast-hero` + 真实数据带作品 6/分类 1/获奖 0/动态 0 + 页脚 7.65/10 与 WebGL 未复刻说明；norris：期号行“摄影 · 2025—2026 · 6 篇作品”、01–06 描边编号、页脚 Site of the Year 2026；lama：(01)–(06) 索引编号、全幅封面、分类条、页脚 SOTM 2026-07 + Portfolio Honors 2026-06；bulgari：第一至五章编号、五章导航 + 右侧进度点、视差脚本、第 6 件进“更多作品”、页脚 SOTD 2026 与可拖动探索/WebGL 未复刻说明）与归属页脚（Awwwards 灵感来源、奖项、“只借鉴版式”）；求职模式 + norris 生成，定位句、4 件精选（背景六行共 24 个 `bgrow`、过程 2 件）、联系行（电话 `tel:` / 邮箱 `mailto:` / 微信 / 上海 / 两周内到岗）、获奖、推荐、PDF 简历下载都在；同一站点在 standard→vast→bulgari→standard 间切换，作品不丢；`--revise`“换成宝格丽章节探索模板”“换成 Vast 模板”“换成 Norris 杂志编辑模板”“换成 Lama 获奖作品集模板”都能切换；旧功能回归：卖橙子生成 + 换绿色改版、求职 + 简历模板、模板切换 standard→resume→standard、一键识别（真 PNG + 真 PDF + Bilibili 链接，图片成作品、PDF 进附件插入、Bilibili 成视频作品）、导出 zip 含 `index.html`、三家平台缺 Token 时 `--deploy` 不发请求并给中文配法且无部署记录、GitHub 假 Token 拿到真实 401 且失败后无部署记录、Token 不在 `meta.json` 里；`agent.py` 和 `README.md` 经 grep 核查，已无已取消的那类导入内容。

以下没测到：

- **成功部署没测到**：没有真实的平台 Token，不能伪造。三家成功流程按官方 API 文档实现（Netlify 用 zip 部署 + 轮询 ready、Vercel 用生产部署 + 轮询 READY、GitHub 建仓 + 提交文件 + 开通 Pages + 轮询 built），请用你自己的真 Token 第一次验证。
- **Netlify / Vercel 的假 Token 翻译在这次测试环境里没走到 API**：本机沙箱的出口代理拦了 Python 直接调 `api.netlify.com`（隧道 403）和 `api.vercel.com`（连接被关），只报了网络问题，没拿到 401/403；GitHub 假 Token 这次拿到了真实 401。站里那版在它的环境里已验过三家真实拒绝（Netlify 401、Vercel 403、GitHub 401）。
- **没配 Key，大模型模式没测**，只测了模板模式；有 Key 时生成、改版和作品起名走大模型。
- **没真部署到托管上，也没在微信里打开过**；固定导航和 1120px 响应式只在生成的 HTML 里核查过（grep），没在真实浏览器里看。
- **一键识别里没测真视频文件**，只测了图片、PDF 和视频站链接。
- 求职模式与简历模板的视觉走查只核查了 HTML 结构，没在真实浏览器里看。
- v7 的 4 套新模板只核查了生成的 HTML 结构（标志 class、归属页脚、求职字段），**没在真实浏览器里看视觉**，滚动显现、视差、章节进度点的 JS 只在代码层面核查过，没在浏览器里点过；带真实图片时 Vast/Bulgari 全屏 Hero 的实图显示也没测（走与已有模板相同的媒体解析路径，Hero 取第一件带图作品）。
- 仓库里 `sites/` 下的橙子、花店示例站还是旧版本生成的 HTML，未重新生成。

## v6 实测与没测到的（诚实说明）

v6 在干净目录实测过（无 Key 的模板模式，见下）：卖橙子生成 + 换绿色改版仍正常；4 套新模板各生成一个作品集，`meta.json` 的 `designTemplate` 正确，导出 HTML 含各自标志（simplefolio：`.proj.rv` 交错行；academic：左侧栏 + 代表作；bootstrap-resume：固定边栏 + 经历分段；three-col：分类筛选按钮 + `data-cat` + 分页脚本）与归属页脚（仓库链接/星数/MIT/“只借鉴版式，未复制代码”）；同一站点在 6 套模板间依次切换，作品不丢；求职模式 + bootstrap-resume 生成，定位句、4 件精选全背景、过程 2 件、联系行、PDF 简历下载链接都在；`--revise`“换成学术模板”和“换成三列作品集”能切换且作品不丢；一键识别（真 PNG + 真 PDF + Bilibili 链接）仍分类正确；导出 zip 含 `index.html`；`agent.py` 和 `README.md` 经 grep 核查，已无已取消的那类导入内容。

v5 在干净目录实测过（无 Key 的模板模式，25 项检查）：卖橙子生成 + 换绿色改版、求职模式 + 简历模板生成（测试岗位/城市/联系方式、简历 PDF、获奖、推荐；4 件精选、背景六项、过程 2 件、定位句、联系方式、简历下载都就位）、模板切换（标准 → 简历 → 标准，改版后资料和简历不丢）、一键识别（真 PNG + 真 PDF + Bilibili 链接，四项分类全对）、导出 zip 含 `index.html`、网页版 `--serve` 及 `/api/deploy` 接口（缺 Token 时返回中文配法）。部署部分：三家平台缺 Token 时都不发请求、直接给中文配法；GitHub 假 Token 拿到真实 401 并正确翻译，失败后无部署记录、Token 不在 `meta.json` 里；无效平台和没加 `--site` 时正确退出。以下没测到：

- **成功部署没测到**：没有真实的平台 Token，不能伪造。三家成功流程按官方 API 文档实现（Netlify 用 zip 部署 + 轮询 ready、Vercel 用生产部署 + 轮询 READY、GitHub 建仓 + 提交文件 + 开通 Pages + 轮询 built），请用你自己的真 Token 第一次验证。
- **Netlify / Vercel 的假 Token 翻译在这次测试环境里没走到 API**：本机沙箱的出口代理拦了 Python 直接调 `api.netlify.com`（隧道 403）和 `api.vercel.com`（连接被关），只报了网络问题，没拿到 401/403；直接用 curl 测同一地址能拿到 Netlify 401 和 GitHub 401，说明接口本身会拒假 Token。站里那版在它的环境里已验过三家真实拒绝（Netlify 401、Vercel 403、GitHub 401）。
- **没配 Key，大模型模式没测**，只测了模板模式；有 Key 时生成、改版和作品起名走大模型。
- **没真部署到托管上，也没在微信里打开过**；固定导航和 1120px 响应式只在生成的 HTML 里核查过（grep），没在真实浏览器里看。
- **一键识别里没测真视频文件**，只测了图片、PDF 和视频站链接。
- 求职模式与简历模板的视觉走查只核查了 HTML 结构，没在真实浏览器里看。
- v6 的 4 套新模板只核查了生成的 HTML 结构（标志 class、归属页脚、求职字段），**没在真实浏览器里看视觉**，滚动显现、分类筛选、分页的 JS 只在代码层面核查过，没在浏览器里点过。
- 仓库里 `sites/` 下的橙子、花店示例站还是旧版本生成的 HTML，未重新生成。

## License

MIT
