#!/usr/bin/env python3
"""一键建站Agent v11 (one-click-site-agent)

一句话生成一个能用的网站，作品集优先，也做商家落地页；带求职模式与响应式固定导航。
没有 API Key 也能用（内置模板 + 规则改版）；设置 OPENAI_API_KEY 后
走兼容 OpenAI 接口的大模型生成 / 定点改版（支持 DeepSeek 等）。
简历模板（v4）：第二套网站模板“简历模板 · 冰蓝宣言风”，固定毛玻璃顶栏、
居中使命宣言、价值观卡、作品矩阵、真实计数、动态列表，手机底部标签栏。
新增 4 套高星模板（v6）：Simplefolio 极简开发者风、Academic 学术 CV 风、
Bootstrap Resume 侧边栏简历风、三列作品集画廊风。只借鉴版式、原创实现，
原仓库与星数见 TEMPLATE_ATTRIBUTION；生成页面页脚与网页版选择界面都注明。
新增 4 套 Awwwards 模板（v7）：Vast 全屏影像风、Norris 杂志编辑风、
Lama 获奖作品集画廊风、Bulgari 章节探索风。只借鉴版式与动效思路，原创实现，
未复制原站代码、图片、品牌和文案；奖项与分数见 TEMPLATE_ATTRIBUTION。
原站的 WebGL / 3D / 可拖动探索无法在单文件页面里复刻，模板页脚写明代替做法。

商家模式：
    python3 agent.py "做个卖橙子的页面，10斤59，20斤99，带收货表单"
    python3 agent.py --revise "换成绿色" --site 橙子
作品集模式：
    python3 agent.py --portfolio "摄影作品集，海边度假" --type 摄影 --style 日系胶片 --layout 大图网格
    python3 agent.py "做个摄影作品集，海边度假" --style 暗色画廊 --layout 时间线
一键识别建站（多文件+多链接，一次分类成站）：
    python3 agent.py --smart-build 海边1.jpg 海边2.jpg 作品.pdf --links https://www.bilibili.com/video/BV1xxxx --note "海边度假作品集" --type 摄影
网页版：
    python3 agent.py --serve            # 打开 http://127.0.0.1:8000 用网页版
求职模式：
    python3 agent.py --job --portfolio "求职摄影作品集" --role 摄影师 --city 上海 --available 随时到岗 --phone 13800000000 --email test@example.com
    python3 agent.py --site 求职摄影作品集 --set-job --headline "摄影师 · 专注摄影"
简历模板（第二套网站模板）：
    python3 agent.py --portfolio "摄影作品集，海边度假" --template resume
    python3 agent.py --job --portfolio "求职摄影作品集" --design-template resume --role 摄影师 --city 上海
    python3 agent.py --set-template resume --site 摄影作品集
    python3 agent.py --revise "换成简历模板" --site 摄影作品集
新增 4 套高星模板（v6）：
    python3 agent.py --portfolio "摄影作品集，海边度假" --template simplefolio
    python3 agent.py --job --portfolio "求职摄影作品集" --template bootstrap-resume --role 摄影师 --city 上海
    python3 agent.py --set-template three-col --site 摄影作品集
    python3 agent.py --revise "换成学术模板" --site 摄影作品集
新增 4 套 Awwwards 模板（v7）：
    python3 agent.py --portfolio "摄影作品集，海边度假" --template vast
    python3 agent.py --job --portfolio "求职摄影作品集" --template norris --role 摄影师 --city 上海
    python3 agent.py --set-template bulgari --site 摄影作品集
    python3 agent.py --revise "换成宝格丽章节探索模板" --site 摄影作品集
新增 10 套 Awwwards 模板（v11）：Santioni 漫画叙事、Sleep Well 平静编辑、
    Shopify 文艺复兴画廊、MindMarket 轻量研究、Jesper Landberg 开发者作品集、
    Léo Parpeix 艺术总监、Victor Furuya 动效字体、Studio Namma 弹性工作室、
    Scout 电影配置器、Bruno 关卡地图。只借鉴版式与动效思路，原创实现，
    未复制原站代码、图片、品牌和文案；奖项与分数见 TEMPLATE_ATTRIBUTION。
    原站的 WebGL / 3D / 声音 / 可拖动探索无法在单文件页面里复刻，
    各模板页脚与模板说明里写明了代替做法。
    python3 agent.py --portfolio "摄影作品集，海边度假" --template santioni
    python3 agent.py --job --portfolio "求职摄影作品集" --template furuya --role 摄影师 --city 上海
    python3 agent.py --set-template scout --site 摄影作品集
    python3 agent.py --revise "换成漫画叙事模板" --site 摄影作品集
Agent 导航栏（v11）：网页版（--serve）顶部固定导航栏（桌面）/ 底部标签栏（手机），
    6 个入口：首页、我的网站、真实示例站、已发布管理、订单、站点管理；
    订单入口带全站新订单数红点；没有已发布站时，已发布管理如实提示并落到“我的网站”。
    与托管版 Agent 的区别见 README“Agent 导航栏（v11）”：仓库版没有独立的工作区
    标签页，订单/站点管理是滚动到“发布后管理”区里的对应控件。
发布后管理（v10）：已发布站列表、自定义域名、SEO、访问统计、订单通知、备份与恢复
    python3 agent.py --list-published
    python3 agent.py --site-stats --site 橙子
    python3 agent.py --set-domain example.com --site 橙子
    python3 agent.py --seo-title "新鲜橙子直达" --seo-description "现摘现发" --site 橙子
    python3 agent.py --analytics-id G-XXXXXXXX --site 橙子
    python3 agent.py --orders --site 橙子
    python3 agent.py --mark-handled 0 --site 橙子
    python3 agent.py --backup --site 橙子
    python3 agent.py --import-backup 橙子-backup.json --import-mode new
    python3 agent.py --delete-site 橙子 --yes

导出：每个站点是一个文件夹 sites/<站点>/（index.html + assets/），
把整个文件夹放到任何静态托管（GitHub Pages / Vercel / Netlify）就能访问，
或用 --export 打成 zip。只拷走 index.html 一个文件时，图片/视频/附件带不走。
一键真部署（v5）：python3 agent.py --deploy --provider netlify|vercel|github --site 橙子
  --token <平台 Token>（也可配环境变量 NETLIFY_AUTH_TOKEN / VERCEL_TOKEN / GITHUB_TOKEN），
  第一次自动建站/建仓库，之后重新部署更新同一个地址，平台确认上线后才返回完整 https 链接，
  微信能打开；没配 Token 或 Token 被拒时如实报错并给配法，绝不假装成功。Token 只发给平台
  官方接口，不存进站点数据、不打印、不写日志。
"""
import argparse
import base64
import csv
import hashlib
import html as htmlmod
import json
import mimetypes
import os
import re
import time
import shutil
import urllib.request
import zipfile
from datetime import datetime
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import parse_qs, quote, unquote, urlparse

BASE = Path(__file__).resolve().parent
SITES = BASE / "sites"

# 10 种主色：名字 -> (主色, 背景, 深色)
PALETTES = {
    "橙": ("#ea580c", "#fff7ed", "#431407"),
    "绿": ("#15803d", "#f0fdf4", "#14532d"),
    "蓝": ("#1d4ed8", "#eff6ff", "#172554"),
    "红": ("#dc2626", "#fef2f2", "#450a0a"),
    "粉": ("#db2777", "#fdf2f8", "#500724"),
    "紫": ("#7c3aed", "#f5f3ff", "#2e1065"),
    "黑": ("#111827", "#f9fafb", "#111827"),
    "藏青": ("#1e3a5f", "#eef4fb", "#0f2038"),
    "墨绿": ("#14532d", "#eef7f0", "#0b2e1a"),
    "棕": ("#92400e", "#fdf6ec", "#451a03"),
}
COLORS = list(PALETTES.keys())

PORTFOLIO_TYPES = ["摄影", "视频", "平面设计", "插画", "手作", "写作", "综合"]
PORTFOLIO_STYLES = ["极简", "杂志", "日系胶片", "暗色画廊", "美术馆", "活泼"]
PORTFOLIO_LAYOUTS = ["大图网格", "瀑布流", "单作大图", "横向画廊", "时间线", "图文混排"]

# 网站模板：20 套。经典作品集模板（已有）、简历模板 · 冰蓝宣言风（v4 新增）、
# v6 新增 4 套高星模板（只借鉴版式，原创实现，未复制上游代码）、
# v7 新增 4 套 Awwwards 模板（只借鉴版式与动效思路，原创实现，未复制原站代码与素材）
# v11 新增 10 套 Awwwards 模板（同上；见 render_new_awwwards_html 与 TEMPLATE_ATTRIBUTION）
DESIGN_TEMPLATES = {
    "standard": "经典作品集模板",
    "resume": "简历模板 · 冰蓝宣言风",
    "simplefolio": "Simplefolio · 极简开发者风",
    "academic": "Academic · 学术 CV 风",
    "bootstrap-resume": "Bootstrap Resume · 侧边栏简历风",
    "three-col": "三列作品集画廊风",
    "vast": "Vast 全屏影像风",
    "norris": "Norris 杂志编辑风",
    "lama": "Lama 获奖作品集风",
    "bulgari": "Bulgari 章节探索风",
    "santioni": "Santioni 漫画叙事风",
    "sleepwell": "Sleep Well 平静编辑风",
    "renaissance": "Renaissance 文艺复兴画廊风",
    "mindmarket": "MindMarket 轻量研究风",
    "landberg": "Landberg 开发者作品集风",
    "parpeix": "Parpeix 艺术总监风",
    "furuya": "Furuya 动效字体风",
    "namma": "Namma 弹性工作室风",
    "scout": "Scout 电影配置器风",
    "bruno": "Bruno 关卡地图风",
}

# 单站作品上限（v9：12 → 15，为 15 件的作品集示例站留出位置）。
# 渲染、边缘导航、页脚计数、导出、手工增删都按这一个常量走。
MAX_WORKS = 15

# 模板版式参考来源：只借鉴版式，原创实现，未复制上游代码。
# 生成页面页脚与网页版选择界面据此注明原仓库、星数与协议。
TEMPLATE_ATTRIBUTION = {
    "standard": {"repo": "", "repo_name": "一键建站Agent（原创模板）", "stars": "—",
                 "license": "MIT", "note": "原创实现"},
    "resume": {"repo": "", "repo_name": "一键建站Agent（原创模板）", "stars": "—",
               "license": "MIT", "note": "原创实现"},
    "simplefolio": {"repo": "https://github.com/cobiwave/simplefolio",
                    "repo_name": "cobiwave/simplefolio", "stars": "14.2K",
                    "license": "MIT", "note": "只借鉴版式，未复制代码"},
    "academic": {"repo": "https://github.com/academicpages/academicpages.github.io",
                 "repo_name": "academicpages/academicpages.github.io", "stars": "17.8K",
                 "license": "MIT", "note": "只借鉴版式，未复制代码"},
    "bootstrap-resume": {"repo": "https://github.com/StartBootstrap/startbootstrap-resume",
                         "repo_name": "StartBootstrap/startbootstrap-resume", "stars": "约 2.2K",
                         "license": "MIT", "note": "只借鉴版式，未复制代码"},
    "three-col": {"repo": "https://github.com/learning-zone/website-templates",
                  "repo_name": "learning-zone/website-templates（3-col-portfolio）", "stars": "6.0K",
                  "license": "MIT", "note": "只借鉴版式，未复制代码"},
    "vast": {"repo": "https://www.awwwards.com/",
             "repo_name": "Awwwards · Vast", "stars": "7.65/10",
             "license": "SOTD 2026-04-01", "note": "只借鉴版式，未复制代码与素材；原站 WebGL 未复刻",
             "award": "Site of the Day 2026-04-01 · 7.65/10（本榜最高分）"},
    "norris": {"repo": "https://www.awwwards.com/",
               "repo_name": "Awwwards · Lando Norris", "stars": "—",
               "license": "Awwwards", "note": "只借鉴版式，未复制代码与素材",
               "award": "Site of the Year 2026"},
    "lama": {"repo": "https://www.awwwards.com/",
             "repo_name": "Awwwards · Lama Lama", "stars": "—",
             "license": "Awwwards", "note": "只借鉴版式，未复制代码与素材",
             "award": "Site of the Month 2026-07 · Portfolio Honors 2026-06"},
    "bulgari": {"repo": "https://www.awwwards.com/",
                "repo_name": "Awwwards · Bulgari Eclettica “Emerald Strata”", "stars": "—",
                "license": "Awwwards", "note": "只借鉴版式，未复制代码与素材；原站可拖动探索与 WebGL 未复刻",
                "award": "Site of the Day 2026"},
    "santioni": {"repo": "https://www.awwwards.com/",
                 "repo_name": "Awwwards · Santioni Spirits", "stars": "8.09/10",
                 "license": "Awwwards", "note": "只借鉴版式，未复制代码与素材；原站 3D 漫画叙事与按瓶换全站配色未复刻，改用漫画格 + 主色配色条代替",
                 "award": "Site of the Month 2026-10 · 8.09/10"},
    "sleepwell": {"repo": "https://www.awwwards.com/",
                  "repo_name": "Awwwards · Sleep Well Creative", "stars": "8.03/10",
                  "license": "Awwwards", "note": "只借鉴版式，未复制代码与素材；原站声音与沉浸式交互未复刻，改用平静排版与呼吸动效代替",
                  "award": "Site of the Day 2026-01-28 · 8.03/10"},
    "renaissance": {"repo": "https://www.awwwards.com/",
                    "repo_name": "Awwwards · Shopify Renaissance Edition", "stars": "7.92/10",
                    "license": "Awwwards", "note": "只借鉴版式，未复制代码与素材；原站会动的 3D 油画未复刻，改用缓慢平移缩放的画框代替",
                    "award": "Site of the Month 2026-02 · 7.92/10"},
    "mindmarket": {"repo": "https://www.awwwards.com/",
                   "repo_name": "Awwwards · MindMarket", "stars": "7.85/10",
                   "license": "Awwwards", "note": "只借鉴版式，未复制代码与素材；原站 2D 画布动效未复刻，改用干净排版与真实计数带代替",
                   "award": "Site of the Month 2025-12 · 7.85/10"},
    "landberg": {"repo": "https://www.awwwards.com/",
                 "repo_name": "Awwwards · Jesper Landberg", "stars": "7.73/10",
                 "license": "Awwwards", "note": "只借鉴版式，未复制代码与素材；原站 WebGL 作品展示未复刻，改用等宽字体项目列表代替",
                 "award": "Site of the Day 2026-09-29 · 7.73/10"},
    "parpeix": {"repo": "https://www.awwwards.com/",
                "repo_name": "Awwwards · Léo Parpeix", "stars": "7.69/10",
                "license": "Awwwards", "note": "只借鉴版式，未复制代码与素材；原站 WebGL / 3D 动效未复刻，改用超大编号与色块画廊代替",
                "award": "Site of the Day 2026-09-14 · 7.69/10"},
    "furuya": {"repo": "https://www.awwwards.com/",
               "repo_name": "Awwwards · Victor Furuya ’26", "stars": "—",
               "license": "Awwwards", "note": "只借鉴版式，未复制代码与素材；原站物理感滚动与 WebGL 未复刻，改用逐字跳动标题 + 分类跑马灯代替",
               "award": "Site of the Day 2026"},
    "namma": {"repo": "https://www.awwwards.com/",
              "repo_name": "Awwwards · Studio Namma", "stars": "—",
              "license": "Awwwards", "note": "只借鉴版式，未复制代码与素材；原站弹性 WebGL 动效未复刻，改用弹性悬停网格卡片代替",
              "award": "Site of the Day 2026"},
    "scout": {"repo": "https://www.awwwards.com/",
              "repo_name": "Awwwards · Scout Motors", "stars": "—",
              "license": "Awwwards", "note": "只借鉴版式，未复制代码与素材；原站 3D 车辆渲染与配置器未复刻，改用宽银幕 Hero + SCENE 分镜 + 真实规格卡代替",
              "award": "E-commerce of the Year 2026"},
    "bruno": {"repo": "https://www.awwwards.com/",
              "repo_name": "Awwwards · Bruno Simon Portfolio", "stars": "—",
              "license": "Awwwards", "note": "只借鉴版式，未复制代码与素材；原站可驾驶的 3D 世界未复刻，改用关卡路线图 + 逐关作品代替",
              "award": "Site of the Month 2026-01"},
}

# 简历模板的价值观文案（模板示例文案，按类型取 3 条；生成时可由用户说明覆盖）
RESUME_VALUES = {
    "摄影": [("专注", "每一张照片都先想清楚要讲什么，再按快门。"),
             ("真实", "不摆拍、不修过头，保留现场的光和情绪。"),
             ("交付", "按期出片，成片和原片一起给，随时能改。")],
    "视频": [("节奏", "先定节奏再剪，30 秒也要有起承转合。"),
             ("真实", "实拍为主，少用模板套话。"),
             ("交付", "成片、工程文件和字幕一起交付。")],
    "平面设计": [("先想再画", "先定信息层级，再动手排版。"),
                 ("克制", "少用装饰，让内容自己说话。"),
                 ("落地", "同时考虑印刷和线上传播两种落点。")],
    "插画": [("手感", "线条和色彩保留手绘的温度。"),
             ("系列", "按系列出图，风格统一、可延展。"),
             ("可用", "可直接用于包装、周边和线上。")],
    "手作": [("材料", "先选对材料，再谈造型。"),
             ("耐用", "做能天天用的东西，不只摆着看。"),
             ("定制", "可按尺寸和颜色定制。")],
    "写作": [("准确", "先核实，再下笔。"),
             ("克制", "删掉多余的词，只留必要的。"),
             ("可读", "段落短，手机上读着不累。")],
    "综合": [("专注", "每件作品都先想清楚要解决什么。"),
             ("真实", "不夸大，只写做过的。"),
             ("交付", "按期交付，改到可用为止。")],
}

FOOD_POINTS = ["产地直发，新鲜现摘", "坏果包赔，不好吃退", "顺丰包邮，48小时达"]
GENERAL_POINTS = ["现货直发，下单即发", "品质保证，支持验货", "售后无忧，客服在线"]

IMAGE_EXTS = {".jpg", ".jpeg", ".png", ".webp", ".gif", ".bmp", ".svg"}
VIDEO_EXTS = {".mp4", ".mov", ".webm", ".avi", ".mkv"}
DOC_EXTS = {".pdf", ".doc", ".docx", ".txt", ".md", ".xls", ".xlsx", ".ppt", ".pptx"}
VIDEO_SITES = ("bilibili.com", "youtube.com", "youtu.be", "douyin.com", "vimeo.com",
               "xiaohongshu.com", "weibo.com")

SAMPLE_WORKS = {
    "摄影": ["海边日落", "山间雾", "城市夜", "人像", "街角", "海浪"],
    "视频": ["海边度假短片", "城市漫步", "手作过程", "日落延时", "街头采访", "旅行 vlog"],
    "平面设计": ["品牌海报", "包装设计", "字体实验", "版式练习", "活动主视觉", "名片设计"],
    "插画": ["海边小镇", "植物图鉴", "人物速写", "梦境系列", "四季", "童话插图"],
    "手作": ["陶艺茶杯", "编织包", "木刻摆件", "手帐本", "香薰蜡烛", "刺绣画"],
    "写作": ["海边散文", "城市观察", "旅行手记", "短篇小说", "书评", "诗歌"],
    "综合": ["作品一", "作品二", "作品三", "作品四", "作品五", "作品六"],
}


def palette_for(text):
    for key, pal in PALETTES.items():
        if key in text:
            return pal
    return PALETTES["橙"]


def color_for(name):
    if name in PALETTES:
        return PALETTES[name]
    return palette_for(name or "")


def slugify(prompt):
    s = re.sub(r"[做帮我个请要的网站页面落地页下单表单，,。！!、\s]+", "", prompt or "")
    s = re.sub(r"[^0-9a-zA-Z\u4e00-\u9fa5\-]+", "-", s).strip("-") or "site"
    return s[:24]


def safe_filename(name):
    """把上传文件名变成安全的相对文件名，防目录穿越。"""
    base = Path(name or "file").name
    base = re.sub(r"[^0-9a-zA-Z\u4e00-\u9fa5._\-]+", "-", base).strip("-.")
    return base or "file"


def unique_path(directory, name):
    directory.mkdir(parents=True, exist_ok=True)
    name = safe_filename(name)
    p = directory / name
    if not p.exists():
        return p
    stem, suffix = p.stem, p.suffix
    i = 1
    while True:
        p = directory / ("%s_%d%s" % (stem, i, suffix))
        if not p.exists():
            return p
        i += 1


def copy_to_assets(slug, src_path):
    """把本地文件拷进 sites/<slug>/assets/，返回相对引用 assets/<名>。"""
    src = Path(src_path)
    dest = unique_path(site_dir(slug) / "assets", src.name)
    shutil.copyfile(str(src), str(dest))
    return "assets/" + dest.name, dest.name


def title_from_filename(path, note=""):
    """从文件名/上下文给作品起名：IMG_1234 这类无意义名字用 note + 序号兜底。"""
    stem = Path(path).stem
    stem = re.sub(r"^(IMG|DSC|PXL|Screenshot|截屏|微信图片|mmexport)[_\- ]*\d*", "", stem, flags=re.I)
    stem = stem.replace("_", " ").replace("-", " ").strip()
    stem = re.sub(r"\d{4}[-_]\d{2}[-_]\d{2}", "", stem).strip()
    if len(stem) >= 2:
        return stem[:24]
    return ""


def parse_prompt(prompt):
    """商家：从一句话里拆出产品、规格价格、配色。"""
    m = re.search(r"卖([\u4e00-\u9fa5]{1,6}?)(的|页面|网站|落地页|，|、|$)", prompt)
    if m:
        product = m.group(1)
    else:
        m = re.search(r"做([\u4e00-\u9fa5]{1,8}?)(的|页面|网站|落地页|，|、|$)", prompt)
        product = re.sub(r"^[个一]", "", m.group(1)) if m else (prompt[:6] or "好物")
    prices = []
    for weight, price in re.findall(r"(\d+)\s*斤(?:装)?\D{0,6}?(\d+)\s*元?", prompt):
        prices.append((f"{weight}斤装", int(price)))
    if not prices:
        for price in re.findall(r"[¥￥]\s*(\d+)", prompt):
            prices.append(("标准装", int(price)))
    if not prices:
        prices = [("标准装", 99)]
    brand, bg, dark = palette_for(prompt)
    return {
        "product": product,
        "title": "%s · 新鲜直达" % product,
        "tagline": "一句话下单，产地直发到家。",
        "prices": prices,
        "points": FOOD_POINTS if "斤" in prompt or "卖" in prompt else GENERAL_POINTS,
        "brand": brand, "bg": bg, "dark": dark,
        "prompt": prompt,
    }


# ---------------- 作品集 ----------------

def detect_portfolio(prompt, args=None):
    if args is not None and getattr(args, "portfolio", False):
        return True
    if "作品集" in (prompt or ""):
        return True
    return False


def pick_from_text(prompt, options, default):
    for opt in options:
        if opt in (prompt or ""):
            return opt
    return default


def portfolio_defaults(prompt="", ptype=None, style=None, layout=None, color=None,
                       title=None, note="", design_template=None):
    text = " ".join([prompt or "", note or ""])
    ptype = ptype or pick_from_text(text, PORTFOLIO_TYPES, "综合")
    style = style or pick_from_text(text, PORTFOLIO_STYLES, "极简")
    layout = layout or pick_from_text(text, PORTFOLIO_LAYOUTS, "大图网格")
    template = design_template if design_template in DESIGN_TEMPLATES else "standard"
    if template == "standard":
        # 一句话里带模板名时直接用该模板（如“做个漫画叙事风作品集”）。
        # TEMPLATE_KEYWORDS 在文件后部定义，调用时才查，不影响模块加载顺序。
        low_text = text.lower()
        for _k, _phrases in TEMPLATE_KEYWORDS.items():
            if any(p.lower() in low_text for p in _phrases):
                template = _k
                break
    if template == "resume" and not color and not any(c in text for c in PALETTES):
        color = "蓝"  # 简历模板默认冰蓝
    brand, bg, dark = color_for(color or text)
    if title:
        clean_title = title
    else:
        clean_text = re.sub(r"^[做帮请生成建个一\s]+", "", text)
        m = re.search(r"([\u4e00-\u9fa5a-zA-Z0-9]{2,12}?)(作品集|的作品集)", clean_text)
        clean_title = (m.group(1) + "作品集") if m else ("%s作品集" % ptype)
    pf = {
        "type": ptype, "style": style, "layout": layout, "color": color or "橙",
        "brand": brand, "bg": bg, "dark": dark,
        "title": clean_title,
        "tagline": note or ("%s · 作品与记录" % ptype),
        "heroAlign": "center", "headingFont": "serif", "workCard": "rounded",
        "showAbout": True, "showAwards": True, "showContact": True,
        "about": note or "",
        "awards": [],
        "designTemplate": template,
        "mission": "",
        "values": [],
        "keywords": [],
        "news": [],
    }
    if template == "resume":
        resume_defaults_fill(pf, note)
    return pf


def resume_defaults_fill(pf, note=""):
    """简历模板的文案缺省值：使命一句、3 条价值观、关键词条、2-3 条动态。
    只写模板示例文案，不编造奖项、数据和推荐；真实计数另由渲染时从作品里数。"""
    ptype = pf.get("type", "综合")
    if not pf.get("mission"):
        pf["mission"] = note or ("用%s，把好内容做成好作品。" % ptype)
    if not pf.get("values"):
        pf["values"] = [{"title": t, "desc": d} for t, d in RESUME_VALUES.get(ptype, RESUME_VALUES["综合"])]
    if not pf.get("keywords"):
        pf["keywords"] = [ptype, pf.get("style", "极简"), "作品集"]
    if not pf.get("news"):
        title = pf.get("title", "作品集")
        pf["news"] = ["%s已上线，欢迎查看与联系。" % title,
                      "最近在做：%s新作筹备中。" % ptype,
                      "合作与约拍，请在页面下方留言。"]
    return pf


def sample_works(ptype, note=""):
    names = list(SAMPLE_WORKS.get(ptype, SAMPLE_WORKS["综合"]))
    # note 里出现具体词时，优先用作第一件作品名
    works = []
    for i, name in enumerate(names):
        works.append({"id": "w%d" % (i + 1), "title": name, "kind": "image",
                      "src": "", "caption": "", "category": ptype})
    return works



def split_lines(text):
    if isinstance(text, list):
        return [str(t).strip() for t in text if str(t).strip()]
    return [a.strip() for a in str(text or "").replace(";", "\n").splitlines() if a.strip()]


def job_background(title, ptype, role=""):
    """求职作品背景六项：通用描述，不编造数字、奖项和推荐。"""
    return {
        "role": role or "主创",
        "problem": "按%s的要求完成“%s”，在有限时间内交付可用成果。" % (ptype, title),
        "contribution": "负责整体构思与执行：选题、拍摄/制作、剪辑/排版与最终交付。",
        "result": "按期交付，客户确认可用。",
        "tools": "相机、剪辑与排版工具",
        "duration": "按项目排期",
        "making": "",
    }


def sample_works_job(ptype, role=""):
    """求职模式：只取 4 件精选作品，每件带背景六项，前 2 件带过程材料。"""
    names = list(SAMPLE_WORKS.get(ptype, SAMPLE_WORKS["综合"]))[:4]
    works = []
    for i, name in enumerate(names):
        w = {"id": "w%d" % (i + 1), "title": name, "kind": "image",
             "src": "", "caption": "", "category": ptype, "featured": True}
        w.update(job_background(name, ptype, role))
        if i < 2:
            w["making"] = "过程：先定选题与分镜/草稿，再做初版，改两轮后定稿交付。"
        works.append(w)
    return works


def job_featured_warning(meta):
    """求职模式精选作品不在 3-5 件时提醒。"""
    job = meta.get("job") or {}
    if not job.get("jobMode"):
        return ""
    n = sum(1 for w in meta.get("works", []) if w.get("featured"))
    if n < 3 or n > 5:
        return "提醒：求职模式精选作品为 %d 件，建议 3-5 件。" % n
    return ""


def style_css(portfolio):
    """风格 -> 配色/字体/圆角等真实 CSS 变量。"""
    style = portfolio.get("style", "极简")
    base = {"bg": portfolio.get("bg", "#fff7ed"), "brand": portfolio.get("brand", "#ea580c"),
            "dark": portfolio.get("dark", "#431407")}
    if style == "暗色画廊":
        return dict(base, page_bg="#111827", surface="#1f2937", text="#f9fafb",
                    muted="#9ca3af", font="serif" if portfolio.get("headingFont") == "serif"
                    else "sans", radius="4px")
    if style == "杂志":
        return dict(base, page_bg="#ffffff", surface="#fafafa", text="#111827",
                    muted="#6b7280", font="serif", radius="2px")
    if style == "日系胶片":
        return dict(base, page_bg="#fdf6ec", surface="#fffdf7", text="#3f2d20",
                    muted="#8a7a68", font="serif", radius="14px")
    if style == "美术馆":
        return dict(base, page_bg="#ffffff", surface="#ffffff", text="#111827",
                    muted="#6b7280", font="serif", radius="0px")
    if style == "活泼":
        return dict(base, page_bg="#fffbeb", surface="#ffffff", text="#1f2937",
                    muted="#6b7280", font="sans", radius="20px")
    # 极简
    return dict(base, page_bg="#ffffff", surface="#f9fafb", text="#111827",
                muted="#6b7280", font="serif" if portfolio.get("headingFont") == "serif"
                else "sans", radius="12px")


def layout_class(layout):
    return {"大图网格": "layout-grid", "瀑布流": "layout-masonry",
            "单作大图": "layout-single", "横向画廊": "layout-horizontal",
            "时间线": "layout-timeline", "图文混排": "layout-mixed"}.get(layout, "layout-grid")


def card_class(work_card):
    return {"rounded": "card-rounded", "borderless": "card-borderless",
            "polaroid": "card-polaroid"}.get(work_card, "card-rounded")



NAV_CSS = """
html{scroll-behavior:smooth}
section,form{scroll-margin-top:64px}
body{padding-top:52px}
.sitenav{position:fixed;top:0;left:0;right:0;z-index:50;background:rgba(255,255,255,.96);border-bottom:1px solid #e5e7eb;box-shadow:0 1px 8px rgba(0,0,0,.06)}
.sitenav .nav-inner{max-width:1120px;margin:0 auto;display:flex;gap:4px;overflow-x:auto;padding:0 12px;scrollbar-width:none}
.sitenav a{display:block;padding:14px 14px;font-size:15px;color:#374151;text-decoration:none;white-space:nowrap;border-bottom:2px solid transparent}
.sitenav a.active{color:var(--navc,#ea580c);border-bottom-color:var(--navc,#ea580c);font-weight:700}
"""

NAV_JS = """
(function(){var links=[].slice.call(document.querySelectorAll('.sitenav a'));if(!links.length)return;var secs=links.map(function(a){return document.querySelector(a.getAttribute('href'))}).filter(Boolean);if(!('IntersectionObserver' in window))return;var obs=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){links.forEach(function(a){a.classList.toggle('active',a.getAttribute('href')==='#'+e.target.id)})}})},{rootMargin:'-80px 0px -60% 0px'});secs.forEach(function(s){obs.observe(s)})})();
"""

EDGE_NAV_CSS = """
.edgenav{position:fixed;right:0;top:50%;transform:translateY(-50%);z-index:70;display:flex;flex-direction:column;gap:2px;background:rgba(255,255,255,.94);border:1px solid #e5e7eb;border-right:0;border-radius:12px 0 0 12px;box-shadow:-2px 0 12px rgba(0,0,0,.08);padding:6px 0;max-height:80vh;overflow-y:auto;max-width:240px}
.edgenav a{display:flex;align-items:center;gap:8px;padding:7px 12px 7px 10px;color:#374151;text-decoration:none;font-size:13px;white-space:nowrap;border-left:3px solid transparent}
.edgenav a .en-num{font-weight:700;color:#9ca3af;font-size:12px;flex:none}
.edgenav a .en-title{min-width:0;overflow:hidden;text-overflow:ellipsis}
.edgenav a.active{color:var(--navc,#ea580c);border-left-color:var(--navc,#ea580c);background:#fff7ed;font-weight:700}
.edgenav a.active .en-num{color:var(--navc,#ea580c)}
.work{scroll-margin-top:76px}
article[id^="work-"],section[id^="work-"],div[id^="work-"]{scroll-margin-top:76px}
@media(max-width:700px){.edgenav{top:auto;bottom:0;left:0;right:0;transform:none;flex-direction:row;overflow-x:auto;overflow-y:hidden;border-radius:0;border-left:0;border-right:0;border-bottom:0;padding:4px 8px;max-height:none;max-width:none} .edgenav a{border-left:0;border-bottom:3px solid transparent;padding:8px 10px} .edgenav a.active{border-bottom-color:var(--navc,#ea580c)} body{padding-bottom:56px}}
"""

EDGE_NAV_JS = """
(function(){var nav=document.querySelector('.edgenav');if(!nav)return;var links=[].slice.call(nav.querySelectorAll('a'));links.forEach(function(a){a.addEventListener('click',function(e){var id=a.getAttribute('href').slice(1);var t=document.getElementById(id);if(!t)return;if(typeof window.__edgeNavReveal==='function'){try{window.__edgeNavReveal(id)}catch(_){}}e.preventDefault();setTimeout(function(){var el=document.getElementById(id);if(el)el.scrollIntoView({behavior:'smooth',block:'start'})},30)})});var secs=links.map(function(a){return document.querySelector(a.getAttribute('href'))}).filter(Boolean);if(!('IntersectionObserver' in window))return;var obs=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){links.forEach(function(a){a.classList.toggle('active',a.getAttribute('href')==='#'+e.target.id)})}})},{rootMargin:'-40% 0px -55% 0px'});secs.forEach(function(s){obs.observe(s)})})();
"""


def edge_nav_html(works, brand="#ea580c"):
    """边缘项目导航（v8）：所有模板共用的一个 helper。
    作品少于 2 件不显示；其余逐件编号 + 短标题，href 与 work-N 一一对应。
    桌面右侧固定纵栏、手机底部横向条、点击平滑跳转、滚动高亮（见 EDGE_NAV_CSS / EDGE_NAV_JS）。
    三处特殊处理：Bulgari 的章节进度轨移到左缘（见 render_bulgari_html 的 .dots），
    简历模板手机端导航条抬到底部标签栏之上（见 render_resume_html 的媒体查询），
    三列模板点导航先切回全部并翻到对应页再跳（见 render_three_col_html 的 __edgeNavReveal）。"""
    if not works or len(works) < 2:
        return ""
    links = "".join(
        "<a href='#work-%d'><span class='en-num'>%02d</span><span class='en-title'>%s</span></a>"
        % (i + 1, i + 1, htmlmod.escape(w.get("title", "未命名作品")))
        for i, w in enumerate(works))
    return "<nav class='edgenav' aria-label='作品导航' style='--navc:%s'>%s</nav>" % (brand, links)


CONTACT_FORM = """<form id='contactform'><label>姓名</label><input name='name' required placeholder='你的姓名'>
<label>联系方式</label><input name='phone' required placeholder='电话或微信'>
<label>想说的</label><textarea name='address' rows='2' placeholder='约拍 / 合作需求'></textarea>
<input type='hidden' name='spec' value='作品集联系'>
<button class='btn' type='submit'>发送</button>
<div class='ok' id='ok'>已收到，谢谢！我会尽快回复。</div></form>"""

CONTACT_JS = """
document.getElementById('contactform') && document.getElementById('contactform').addEventListener('submit', async e => {
  e.preventDefault();
  const d = Object.fromEntries(new FormData(e.target).entries());
  try { await fetch('/api/order', {method:'POST', headers:{'Content-Type':'application/json'}, body: JSON.stringify({site: location.pathname, ...d, qty: 1})}); } catch(_){
    const all = JSON.parse(localStorage.getItem('orders') || '[]'); all.push(d); localStorage.setItem('orders', JSON.stringify(all));
  }
  document.getElementById('ok').style.display = 'block'; e.target.reset();
});
"""


def nav_html(items, brand="#ea580c"):
    """固定标签导航：items 是 (锚点 id, 标签) 列表，按实际栏目生成。"""
    links = "".join("<a href='#%s' class='%s'>%s</a>" % (i, "active" if j == 0 else "", htmlmod.escape(t))
                    for j, (i, t) in enumerate(items))
    return "<nav class='sitenav' style='--navc:%s'><div class='nav-inner'>%s</div></nav>" % (brand, links)


def inject_nav(html, items, brand="#ea580c"):
    """给商家站等已有 HTML 注入固定导航 + 响应式覆盖 CSS（不改原模板的生成逻辑）。"""
    if "sitenav" in html:
        return html
    extra_css = (NAV_CSS + "\n@media(min-width:900px){.wrap{max-width:1120px}"
                 ".hero h1{font-size:46px}.points{grid-template-columns:repeat(2,1fr)}}\n")
    html = html.replace("</style>", extra_css + "</style>", 1)
    html = html.replace("<body>", "<body>\n" + nav_html(items, brand), 1)
    html = html.replace("</body>", "<script>" + NAV_JS + "</script>\n</body>", 1)
    return html


def decorate_merchant_html(html, brand):
    """商家站注入固定导航：给 hero/卖点/规格加锚点 id，再调 inject_nav。已注入过则不动。"""
    if "sitenav" in html:
        return html
    html = html.replace('<section class="hero">', '<section class="hero" id="home">', 1)
    html = html.replace('<div class="points">', '<div class="points" id="points">', 1)
    html = html.replace('<div class="cards">', '<div class="cards" id="cards">', 1)
    items = [("home", "首页"), ("points", "卖点"), ("cards", "规格"), ("order", "下单")]
    return inject_nav(html, items, brand)


def _work_media_html(work):
    """作品媒体区（图片 / 视频 / 外链卡片 / 占位），供 render_work 与新模板的交错/列表排布共用。"""
    title = htmlmod.escape(work.get("title", "未命名作品"))
    kind = work.get("kind", "image")
    src = work.get("src", "")
    url = work.get("url", "")
    if kind == "video" and src:
        return "<video controls preload='metadata' src='%s'></video>" % htmlmod.escape(src)
    if kind == "video" and url:
        return ("<a class='videolink' href='%s' target='_blank' rel='noopener'>"
                "<span class='play'>▶</span><span>在视频站观看 →</span></a>" % htmlmod.escape(url))
    if kind == "link" and url:
        return ("<a class='videolink' href='%s' target='_blank' rel='noopener'>"
                "<span>↗</span><span>打开链接 →</span></a>" % htmlmod.escape(url))
    if kind == "image" and src:
        return "<img src='%s' alt='%s' loading='lazy'>" % (htmlmod.escape(src), title)
    return "<div class='placeholder'>%s</div>" % title


def _work_bg_html(work):
    """求职作品背景六项（担任角色/解决的问题/我做了什么/结果/工具/周期）。"""
    rows = [("担任角色", work.get("role", "")), ("解决的问题", work.get("problem", "")),
            ("我做了什么", work.get("contribution", "")), ("结果", work.get("result", "")),
            ("工具", work.get("tools", "")), ("周期", work.get("duration", ""))]
    items = "".join("<div class='bgrow'><span>%s</span>%s</div>" % (k, htmlmod.escape(v) if v else "—")
                    for k, v in rows)
    return "<div class='wbg'>%s</div>" % items


def render_work(work, card_cls="card-rounded", show_bg=False, anchor=""):
    title = htmlmod.escape(work.get("title", "未命名作品"))
    caption = htmlmod.escape(work.get("caption", ""))
    kind = work.get("kind", "image")
    src = work.get("src", "")
    url = work.get("url", "")
    cap_html = ("<div class='wcap'>%s</div>" % caption) if caption else ""
    media = _work_media_html(work)
    bg_html = _work_bg_html(work) if show_bg else ""
    inner = media + "<div class='wtitle'>%s</div>%s%s" % (title, cap_html, bg_html)
    aid = (" id='%s'" % anchor) if anchor else ""
    return "<article class='work %s'%s>%s</article>" % (card_cls, aid, inner)


def render_insert(ins):
    title = htmlmod.escape(ins.get("title", "附件"))
    kind = ins.get("kind", "link")
    src = ins.get("src", "")
    url = ins.get("url", "")
    href = src or url
    if kind == "image" and src:
        return ("<div class='insert'><img src='%s' alt='%s'>"
                "<div><b>%s</b><br><a href='%s' target='_blank'>查看原图</a></div></div>"
                % (htmlmod.escape(src), title, title, htmlmod.escape(src)))
    if kind == "video" and src:
        return ("<div class='insert'><video controls preload='metadata' src='%s'></video>"
                "<div><b>%s</b></div></div>" % (htmlmod.escape(src), title))
    if kind == "file" and src and src.lower().endswith(".pdf"):
        return ("<div class='insert file'><b>%s</b><br>"
                "<a href='%s' target='_blank'>在线查看 PDF</a> · "
                "<a href='%s' download>下载</a>"
                "<iframe src='%s' loading='lazy'></iframe></div>"
                % (title, htmlmod.escape(src), htmlmod.escape(src), htmlmod.escape(src)))
    if href:
        label = "打开链接" if kind == "link" else "下载 / 查看"
        return ("<div class='insert file'><b>%s</b><br>"
                "<a href='%s' target='_blank' rel='noopener'>%s →</a></div>"
                % (title, htmlmod.escape(href), label))
    return "<div class='insert file'><b>%s</b></div>" % title


def render_portfolio_html(site, version=1):
    pf = site.get("portfolio") or {}
    job = site.get("job") or {}
    job_mode = bool(job.get("jobMode"))
    works_all = site.get("works") or []
    # v9：求职模式也展示全部作品（最多 15 件）；精选（featured）只用于标识重点作品，
    # 求职模式精选 3-5 件的提醒另由 job_featured_warning 按 meta 里的 featured 数判断。
    works = works_all
    inserts = site.get("inserts") or []
    css = style_css(pf)
    align = "left" if pf.get("heroAlign") == "left" else "center"
    heading_font = ("Georgia, 'Songti SC', serif" if css["font"] == "serif"
                    else "-apple-system, 'PingFang SC', 'Microsoft YaHei', sans-serif")
    brand = css["brand"]
    jobline = ""
    if job_mode and job.get("headline"):
        jobline = "<div class='jobline'>%s</div>" % htmlmod.escape(job["headline"])
    role_chip = ""
    if job_mode and (job.get("role") or job.get("city")):
        bits = [b for b in (job.get("role", ""), job.get("city", "")) if b]
        role_chip = "<div class='rolechip'>%s</div>" % htmlmod.escape(" · ".join(bits))
    hero = ("<section class='hero' id='home'><span class='tag'>%s · %s</span>%s"
            "<h1>%s</h1><p>%s</p>%s</section>" % (
                htmlmod.escape(pf.get("type", "综合")), htmlmod.escape(pf.get("style", "极简")),
                jobline, htmlmod.escape(pf.get("title", "作品集")),
                htmlmod.escape(pf.get("tagline", "")), role_chip))
    # 各栏目按页面顺序组装，导航由实际有的栏目生成
    secs = []
    if pf.get("showAbout"):
        about = htmlmod.escape(pf.get("about") or ("关于我：点击作品集设置填写介绍。" if not job_mode else "关于我：点击求职设置填写介绍。"))
        secs.append(("about", "关于我",
                     "<section class='about' id='about'><h2>关于我</h2><p>%s</p></section>" % about))
    works_html = "\n".join(render_work(w, card_class(pf.get("workCard")), job_mode, anchor="work-%d" % (i + 1)) for i, w in enumerate(works[:MAX_WORKS]))
    secs.append(("works", "作品",
                 "<section class='works %s' id='works'>%s</section>" % (
                     layout_class(pf.get("layout", "大图网格")), works_html)))
    if job_mode:
        awards = job.get("awards") or []
        if awards:
            items = "".join("<li>%s</li>" % htmlmod.escape(a) for a in awards)
            secs.append(("awards", "获奖与经历",
                         "<section class='awards' id='awards'><h2>获奖与数据证明</h2><ul>%s</ul></section>" % items))
    elif pf.get("showAwards"):
        awards = pf.get("awards") or []
        if awards:
            items = "".join("<li>%s</li>" % htmlmod.escape(a) for a in awards)
            secs.append(("awards", "获奖与经历",
                         "<section class='awards' id='awards'><h2>获奖与展览</h2><ul>%s</ul></section>" % items))
        else:
            secs.append(("awards", "获奖与经历",
                         "<section class='awards' id='awards'><h2>获奖与展览</h2>"
                         "<p class='muted'>暂无获奖记录，可在作品集设置里添加。</p></section>"))
    if job_mode:
        making_works = [w for w in works if w.get("making")][:2]
        if making_works:
            parts = []
            for w in making_works:
                msrc = ""
                if w.get("making_src"):
                    msrc = "<img src='%s' alt='过程图'>" % htmlmod.escape(w["making_src"])
                parts.append("<div class='making-item'><h3>%s</h3><p>%s</p>%s</div>" % (
                    htmlmod.escape(w.get("title", "")), htmlmod.escape(w.get("making", "")), msrc))
            secs.append(("making", "过程与证明",
                         "<section class='making' id='making'><h2>过程与证明</h2>%s</section>" % "\n".join(parts)))
        recs = job.get("recommendations") or []
        if recs:
            qs = "".join("<blockquote>%s</blockquote>" % htmlmod.escape(r) for r in recs)
            secs.append(("recommendations", "推荐",
                         "<section class='recommendations' id='recommendations'><h2>推荐</h2>%s</section>" % qs))
    inserts_html = "\n".join(render_insert(i) for i in inserts)
    if inserts_html:
        secs.append(("inserts", "更多内容",
                     "<section class='inserts' id='inserts'><h2>插入内容 · 附件与链接</h2>"
                     "<div class='insert-list'>%s</div></section>" % inserts_html))
    if pf.get("showContact"):
        if job_mode:
            lines = []
            if job.get("phone"):
                lines.append("<div>电话：<a href='tel:%s'>%s</a></div>" % (
                    htmlmod.escape(job["phone"]), htmlmod.escape(job["phone"])))
            if job.get("email"):
                lines.append("<div>邮箱：<a href='mailto:%s'>%s</a></div>" % (
                    htmlmod.escape(job["email"]), htmlmod.escape(job["email"])))
            if job.get("wechat"):
                lines.append("<div>微信：%s</div>" % htmlmod.escape(job["wechat"]))
            if job.get("city"):
                lines.append("<div>城市：%s</div>" % htmlmod.escape(job["city"]))
            if job.get("available"):
                lines.append("<div>到岗时间：%s</div>" % htmlmod.escape(job["available"]))
            resume_btn = ""
            if job.get("resume"):
                resume_btn = ("<p><a class='btn' href='%s' download>⬇ 下载 PDF 简历（%s）</a></p>" % (
                    htmlmod.escape(job["resume"]), htmlmod.escape(job.get("resumeName") or "简历.pdf")))
            info = ("<div class='contact-info'>%s</div>%s" % ("\n".join(lines), resume_btn)) if (lines or resume_btn) else ""
            contact = ("<section class='contact' id='contact'><h2>联系我</h2>%s" % info
                       + CONTACT_FORM + "</section>")
        else:
            contact = "<section class='contact' id='contact'><h2>联系我</h2>" + CONTACT_FORM + "</section>"
        secs.append(("contact", "联系方式", contact))
    nav_items = [("home", "首页")] + [(i, t) for i, t, _ in secs]
    nav = nav_html(nav_items, brand)
    style = (NAV_CSS + EDGE_NAV_CSS +
        "*{box-sizing:border-box} body{margin:0;font-family:-apple-system,\"PingFang SC\",\"Microsoft YaHei\",sans-serif;color:" + css["text"] + ";background:" + css["page_bg"] + "}\n"
        + "h1,h2{font-family:" + heading_font + "} .jobline{font-size:20px;font-weight:700;margin:0 0 12px} .rolechip{color:" + css["muted"] + ";margin-top:12px}\n"
        + ".hero{padding:64px 20px 40px;text-align:" + align + ";border-bottom:1px solid #e5e7eb}\n"
        + ".hero .tag{display:inline-block;background:" + brand + ";color:#fff;border-radius:999px;padding:4px 12px;font-size:13px;margin-bottom:16px}\n"
        + ".hero h1{margin:0 0 12px;font-size:36px} .hero p{color:" + css["muted"] + ";margin:0}\n"
        + ".wrap{max-width:1120px;margin:0 auto;padding:28px 16px}\n"
        + ".works{display:grid;grid-template-columns:repeat(3,1fr);gap:16px}\n"
        + ".layout-masonry{columns:3;column-gap:16px;display:block} .layout-masonry .work{break-inside:avoid;margin-bottom:16px}\n"
        + ".layout-single{grid-template-columns:1fr} .layout-single .work img,.layout-single .work video{max-height:560px;object-fit:cover}\n"
        + ".layout-horizontal{display:flex;overflow-x:auto;scroll-snap-type:x mandatory} .layout-horizontal .work{min-width:320px;scroll-snap-align:start}\n"
        + ".layout-timeline{grid-template-columns:1fr} .layout-timeline .work{border-left:3px solid " + brand + ";padding-left:16px}\n"
        + ".layout-mixed .work:nth-child(even){grid-column:span 2}\n"
        + ".work{background:" + css["surface"] + ";border-radius:" + css["radius"] + ";overflow:hidden;box-shadow:0 2px 12px rgba(0,0,0,.06)}\n"
        + ".work img,.work video{width:100%;display:block;aspect-ratio:4/3;object-fit:cover}\n"
        + ".work .placeholder{aspect-ratio:4/3;display:flex;align-items:center;justify-content:center;background:linear-gradient(135deg," + brand + ",#e5e7eb);font-size:18px;padding:20px;text-align:center}\n"
        + ".work .wtitle{padding:14px 16px 4px;font-weight:700} .work .wcap{padding:0 16px 14px;color:" + css["muted"] + ";font-size:14px}\n"
        + ".wbg{padding:0 16px 14px;font-size:13px;color:" + css["muted"] + "} .bgrow{margin:4px 0} .bgrow span{font-weight:700;color:" + css["text"] + ";margin-right:6px}\n"
        + ".card-borderless{box-shadow:none;background:transparent} .card-borderless img,.card-borderless video{border-radius:" + css["radius"] + "}\n"
        + ".card-polaroid{background:#fff;padding:10px 10px 0} .card-polaroid img,.card-polaroid video{border-radius:2px} .card-polaroid .wtitle{text-align:center;padding-bottom:16px}\n"
        + ".videolink{display:flex;gap:12px;align-items:center;justify-content:center;min-height:180px;background:#111827;color:#fff;text-decoration:none;font-size:16px}\n"
        + ".videolink .play{font-size:28px}\n"
        + ".inserts,.about,.awards,.contact,.making,.recommendations{margin-top:40px} .insert-list{display:grid;grid-template-columns:1fr 1fr;gap:12px}\n"
        + ".insert{background:" + css["surface"] + ";border-radius:12px;padding:16px} .insert img,.insert video{width:100%;border-radius:8px} .insert iframe{width:100%;height:360px;border:0;margin-top:12px}\n"
        + ".making-item{background:" + css["surface"] + ";border-radius:12px;padding:20px;margin-bottom:12px} .making-item img{max-width:100%;border-radius:8px;margin-top:12px}\n"
        + "blockquote{border-left:3px solid " + brand + ";margin:12px 0;padding:8px 16px;background:" + css["surface"] + ";border-radius:0 12px 12px 0}\n"
        + ".contact-info div{margin:6px 0} .contact-info a{color:" + brand + "}\n"
        + "form{background:" + css["surface"] + ";border-radius:16px;padding:24px;margin-top:16px} label{display:block;font-size:14px;margin:12px 0 4px}\n"
        + "input,select,textarea{width:100%;padding:12px;border:1px solid #d1d5db;border-radius:10px;font-size:16px}\n"
        + ".btn{display:inline-block;background:" + brand + ";color:#fff;border:0;border-radius:999px;padding:12px 28px;font-size:16px;cursor:pointer;text-decoration:none}\n"
        + ".ok{display:none;background:#dcfce7;color:#166534;border-radius:10px;padding:12px;margin-top:16px;text-align:center}\n"
        + ".muted{color:" + css["muted"] + "} footer{text-align:center;color:" + css["muted"] + ";font-size:13px;padding:24px}\n"
        + "@media(min-width:900px){.works{grid-template-columns:repeat(3,1fr)} .hero h1{font-size:46px} .insert-list{grid-template-columns:1fr 1fr}}\n"
        + "@media(max-width:700px){.works{grid-template-columns:1fr 1fr} .layout-masonry{columns:2} .insert-list{grid-template-columns:1fr} .hero h1{font-size:30px}}\n"
        + "@media(max-width:480px){.works{grid-template-columns:1fr} .layout-masonry{columns:1}}\n")
    js = CONTACT_JS + NAV_JS + EDGE_NAV_JS
    body = hero + "<div class='wrap'>" + "".join(h for _, _, h in secs) + "</div>"
    footer = "<footer>一键建站Agent 生成 · 第 %d 版 · 作品 %d 件</footer>" % (version, len(works[:MAX_WORKS]))
    return ("<!DOCTYPE html>\n<html lang=\"zh-CN\"><head><meta charset=\"utf-8\">\n"
            "<meta name=\"viewport\" content=\"width=device-width, initial-scale=1\">\n"
            "<title>" + htmlmod.escape(pf.get("title", "作品集")) + "</title>\n"
            "<style>" + style + "</style></head><body>\n" + nav + "\n" + edge_nav_html(works[:MAX_WORKS], brand) + "\n" + body + "\n" + footer
            + "\n<script>" + js + "</script></body></html>")



def render_resume_html(site, version=1):
    """简历模板 · 冰蓝宣言风：固定毛玻璃顶栏、居中使命宣言 Hero、
    关键词条、使命 + 3 条价值观卡、作品三列矩阵、深蓝真实计数区、
    动态列表、联系表单与页脚，手机底部固定标签栏。
    数据区只显示从作品里数出来的真实计数，不编数字。"""
    pf = site.get("portfolio") or {}
    resume_defaults_fill(pf)
    job = site.get("job") or {}
    job_mode = bool(job.get("jobMode"))
    works_all = site.get("works") or []
    # v9：求职模式也展示全部作品（最多 15 件）；精选（featured）只用于标识重点作品，
    # 求职模式精选 3-5 件的提醒另由 job_featured_warning 按 meta 里的 featured 数判断。
    works = works_all
    inserts = site.get("inserts") or []
    css = style_css(pf)
    brand = css["brand"]
    jobline = ""
    if job_mode and job.get("headline"):
        jobline = "<div class='jobline'>%s</div>" % htmlmod.escape(job["headline"])
    role_chip = ""
    if job_mode and (job.get("role") or job.get("city")):
        bits = [b for b in (job.get("role", ""), job.get("city", "")) if b]
        role_chip = "<div class='rolechip'>%s</div>" % htmlmod.escape(" · ".join(bits))
    keywords = "".join("<span class='kw'>%s</span>" % htmlmod.escape(k)
                       for k in (pf.get("keywords") or []))
    hero = ("<section class='hero' id='home'><span class='tag'>%s · %s</span>%s"
            "<h1 class='mission-big'>%s</h1>"
            "<p class='mission'>%s</p>"
            "<div class='keywords'>%s</div>%s</section>" % (
                htmlmod.escape(pf.get("type", "综合")), htmlmod.escape(pf.get("style", "极简")),
                jobline, htmlmod.escape(pf.get("title", "作品集")),
                htmlmod.escape(pf.get("mission") or pf.get("tagline", "")),
                keywords, role_chip))
    # 真实计数：只数，不编
    categories = sorted({w.get("category", "") for w in works if w.get("category")})
    awards_n = len(job.get("awards") or []) if job_mode else len(pf.get("awards") or [])
    stats = [("%d" % len(works), "件作品"),
             ("%d" % len(categories), "个分类"),
             ("%d" % awards_n, "条获奖与证明"),
             ("%d" % len(pf.get("news") or []), "条动态")]
    stats_html = "".join("<div class='stat'><b>%s</b><span>%s</span></div>" % (n, t) for n, t in stats)
    secs = [("stats", None,
             "<section class='stats' id='stats'><div class='stat-grid'>%s</div></section>" % stats_html)]
    values = []
    for v in (pf.get("values") or [])[:3]:
        if isinstance(v, dict):
            values.append((v.get("title", ""), v.get("desc", "")))
        else:
            parts = str(v).split("：", 1)
            values.append((parts[0], parts[1] if len(parts) > 1 else ""))
    value_cards = "".join(
        "<div class='value-card'><span class='num'>%02d</span><h3>%s</h3><p>%s</p></div>"
        % (i + 1, htmlmod.escape(t), htmlmod.escape(d)) for i, (t, d) in enumerate(values))
    secs.append(("mission", "使命",
                 "<section class='mission-sec' id='mission'><h2>使命</h2>"
                 "<p class='mission-text'>%s</p><div class='value-grid'>%s</div></section>"
                 % (htmlmod.escape(pf.get("mission") or ""), value_cards)))
    works_html = "\n".join(render_work(w, card_class(pf.get("workCard")), job_mode, anchor="work-%d" % (i + 1)) for i, w in enumerate(works[:MAX_WORKS]))
    secs.append(("works", "作品",
                 "<section class='works %s' id='works'>%s</section>" % (
                     layout_class(pf.get("layout", "大图网格")), works_html)))
    if job_mode:
        awards = job.get("awards") or []
        if awards:
            items = "".join("<li>%s</li>" % htmlmod.escape(a) for a in awards)
            secs.append(("awards", "获奖与证明",
                         "<section class='awards' id='awards'><h2>获奖与数据证明</h2><ul>%s</ul></section>" % items))
    elif pf.get("showAwards"):
        awards = pf.get("awards") or []
        if awards:
            items = "".join("<li>%s</li>" % htmlmod.escape(a) for a in awards)
            secs.append(("awards", "获奖与证明",
                         "<section class='awards' id='awards'><h2>获奖与展览</h2><ul>%s</ul></section>" % items))
    if job_mode:
        making_works = [w for w in works if w.get("making")][:2]
        if making_works:
            parts = []
            for w in making_works:
                msrc = ""
                if w.get("making_src"):
                    msrc = "<img src='%s' alt='过程图'>" % htmlmod.escape(w["making_src"])
                parts.append("<div class='making-item'><h3>%s</h3><p>%s</p>%s</div>" % (
                    htmlmod.escape(w.get("title", "")), htmlmod.escape(w.get("making", "")), msrc))
            secs.append(("making", "过程与证明",
                         "<section class='making' id='making'><h2>过程与证明</h2>%s</section>" % "\n".join(parts)))
        recs = job.get("recommendations") or []
        if recs:
            qs = "".join("<blockquote>%s</blockquote>" % htmlmod.escape(r) for r in recs)
            secs.append(("recommendations", "推荐",
                         "<section class='recommendations' id='recommendations'><h2>推荐</h2>%s</section>" % qs))
    news = pf.get("news") or []
    if news:
        items = "".join("<li>%s</li>" % htmlmod.escape(n) for n in news)
        secs.append(("news", "动态",
                     "<section class='news' id='news'><h2>动态</h2>"
                     "<ul class='news-list'>%s</ul></section>" % items))
    inserts_html = "\n".join(render_insert(i) for i in inserts)
    if inserts_html:
        secs.append(("inserts", "更多内容",
                     "<section class='inserts' id='inserts'><h2>插入内容 · 附件与链接</h2>"
                     "<div class='insert-list'>%s</div></section>" % inserts_html))
    if pf.get("showContact"):
        if job_mode:
            lines = []
            if job.get("phone"):
                lines.append("<div>电话：<a href='tel:%s'>%s</a></div>" % (
                    htmlmod.escape(job["phone"]), htmlmod.escape(job["phone"])))
            if job.get("email"):
                lines.append("<div>邮箱：<a href='mailto:%s'>%s</a></div>" % (
                    htmlmod.escape(job["email"]), htmlmod.escape(job["email"])))
            if job.get("wechat"):
                lines.append("<div>微信：%s</div>" % htmlmod.escape(job["wechat"]))
            if job.get("city"):
                lines.append("<div>城市：%s</div>" % htmlmod.escape(job["city"]))
            if job.get("available"):
                lines.append("<div>到岗时间：%s</div>" % htmlmod.escape(job["available"]))
            resume_btn = ""
            if job.get("resume"):
                resume_btn = ("<p><a class='btn' href='%s' download>⬇ 下载 PDF 简历（%s）</a></p>" % (
                    htmlmod.escape(job["resume"]), htmlmod.escape(job.get("resumeName") or "简历.pdf")))
            info = ("<div class='contact-info'>%s</div>%s" % ("\n".join(lines), resume_btn)) if (lines or resume_btn) else ""
            contact = ("<section class='contact' id='contact'><h2>联系我</h2>%s" % info
                       + CONTACT_FORM + "</section>")
        else:
            contact = "<section class='contact' id='contact'><h2>联系我</h2>" + CONTACT_FORM + "</section>"
        secs.append(("contact", "联系我", contact))
    nav_items = [("home", "首页")] + [(i, t) for i, t, _ in secs if t]
    nav = nav_html(nav_items, brand)
    tabbar = ("<nav class='sitenav tabbar' style='--navc:%s'><div class='nav-inner'>%s</div></nav>"
              % (brand, "".join("<a href='#%s'>%s</a>" % (i, htmlmod.escape(t)) for i, t in nav_items)))
    heading_font = ("Georgia, 'Songti SC', serif" if css["font"] == "serif"
                    else "-apple-system, 'PingFang SC', 'Microsoft YaHei', sans-serif")
    style = (NAV_CSS + EDGE_NAV_CSS +
        ".sitenav{background:rgba(255,255,255,.82);backdrop-filter:blur(12px);-webkit-backdrop-filter:blur(12px)}\n"
        ".sitenav.tabbar{top:auto;bottom:0;border-top:1px solid #e5e7eb;border-bottom:0;display:none}\n"
        "*{box-sizing:border-box} body{margin:0;font-family:-apple-system,\"PingFang SC\",\"Microsoft YaHei\",sans-serif;color:" + css["text"] + ";background:" + css["page_bg"] + "}\n"
        + "h1,h2,h3{font-family:" + heading_font + "} .jobline{font-size:20px;font-weight:700;margin:0 0 12px} .rolechip{color:" + css["muted"] + ";margin-top:12px}\n"
        + ".hero{padding:72px 20px 44px;text-align:center;background:linear-gradient(180deg,#eef4fb,#ffffff);border-bottom:1px solid #e5e7eb}\n"
        + ".hero .tag{display:inline-block;background:" + brand + ";color:#fff;border-radius:999px;padding:4px 12px;font-size:13px;margin-bottom:16px}\n"
        + ".mission-big{margin:0 0 16px;font-size:44px;line-height:1.2} .mission{font-size:18px;color:" + css["muted"] + ";margin:0 0 20px}\n"
        + ".keywords{display:flex;gap:8px;justify-content:center;flex-wrap:wrap} .kw{border:1px solid #dbeafe;background:#eff6ff;color:#1e40af;border-radius:999px;padding:4px 12px;font-size:13px}\n"
        + ".wrap{max-width:1120px;margin:0 auto;padding:28px 16px}\n"
        + ".stats{background:" + css["dark"] + ";color:#fff} .stat-grid{max-width:1120px;margin:0 auto;display:grid;grid-template-columns:repeat(4,1fr);gap:12px;padding:28px 16px;text-align:center}\n"
        + ".stat b{display:block;font-size:32px} .stat span{font-size:14px;opacity:.85}\n"
        + ".mission-sec{margin-top:40px} .mission-text{font-size:18px}\n"
        + ".value-grid{display:grid;grid-template-columns:repeat(3,1fr);gap:16px;margin-top:20px}\n"
        + ".value-card{background:" + css["surface"] + ";border-radius:12px;padding:20px;box-shadow:0 2px 12px rgba(0,0,0,.06)}\n"
        + ".value-card .num{font-size:13px;color:" + brand + ";font-weight:700} .value-card h3{margin:8px 0}\n"
        + ".works{display:grid;grid-template-columns:repeat(3,1fr);gap:16px}\n"
        + ".layout-masonry{columns:3;column-gap:16px;display:block} .layout-masonry .work{break-inside:avoid;margin-bottom:16px}\n"
        + ".layout-single{grid-template-columns:1fr} .layout-single .work img,.layout-single .work video{max-height:560px;object-fit:cover}\n"
        + ".layout-horizontal{display:flex;overflow-x:auto;scroll-snap-type:x mandatory} .layout-horizontal .work{min-width:320px;scroll-snap-align:start}\n"
        + ".layout-timeline{grid-template-columns:1fr} .layout-timeline .work{border-left:3px solid " + brand + ";padding-left:16px}\n"
        + ".layout-mixed .work:nth-child(even){grid-column:span 2}\n"
        + ".work{background:" + css["surface"] + ";border-radius:" + css["radius"] + ";overflow:hidden;box-shadow:0 2px 12px rgba(0,0,0,.06)}\n"
        + ".work img,.work video{width:100%;display:block;aspect-ratio:4/3;object-fit:cover}\n"
        + ".work .placeholder{aspect-ratio:4/3;display:flex;align-items:center;justify-content:center;background:linear-gradient(135deg," + brand + ",#e5e7eb);font-size:18px;padding:20px;text-align:center}\n"
        + ".work .wtitle{padding:14px 16px 4px;font-weight:700} .work .wcap{padding:0 16px 14px;color:" + css["muted"] + ";font-size:14px}\n"
        + ".wbg{padding:0 16px 14px;font-size:13px;color:" + css["muted"] + "} .bgrow{margin:4px 0} .bgrow span{font-weight:700;color:" + css["text"] + ";margin-right:6px}\n"
        + ".card-borderless{box-shadow:none;background:transparent} .card-borderless img,.card-borderless video{border-radius:" + css["radius"] + "}\n"
        + ".card-polaroid{background:#fff;padding:10px 10px 0} .card-polaroid img,.card-polaroid video{border-radius:2px} .card-polaroid .wtitle{text-align:center;padding-bottom:16px}\n"
        + ".videolink{display:flex;gap:12px;align-items:center;justify-content:center;min-height:180px;background:#111827;color:#fff;text-decoration:none;font-size:16px}\n"
        + ".videolink .play{font-size:28px}\n"
        + ".inserts,.about,.awards,.contact,.making,.recommendations,.news{margin-top:40px} .insert-list{display:grid;grid-template-columns:1fr 1fr;gap:12px}\n"
        + ".insert{background:" + css["surface"] + ";border-radius:12px;padding:16px} .insert img,.insert video{width:100%;border-radius:8px} .insert iframe{width:100%;height:360px;border:0;margin-top:12px}\n"
        + ".making-item{background:" + css["surface"] + ";border-radius:12px;padding:20px;margin-bottom:12px} .making-item img{max-width:100%;border-radius:8px;margin-top:12px}\n"
        + "blockquote{border-left:3px solid " + brand + ";margin:12px 0;padding:8px 16px;background:" + css["surface"] + ";border-radius:0 12px 12px 0}\n"
        + ".news-list{list-style:none;padding:0} .news-list li{padding:12px 0;border-bottom:1px solid #e5e7eb}\n"
        + ".contact-info div{margin:6px 0} .contact-info a{color:" + brand + "}\n"
        + "form{background:" + css["surface"] + ";border-radius:16px;padding:24px;margin-top:16px} label{display:block;font-size:14px;margin:12px 0 4px}\n"
        + "input,select,textarea{width:100%;padding:12px;border:1px solid #d1d5db;border-radius:10px;font-size:16px}\n"
        + ".btn{display:inline-block;background:" + brand + ";color:#fff;border:0;border-radius:999px;padding:12px 28px;font-size:16px;cursor:pointer;text-decoration:none}\n"
        + ".ok{display:none;background:#dcfce7;color:#166534;border-radius:10px;padding:12px;margin-top:16px;text-align:center}\n"
        + ".muted{color:" + css["muted"] + "} footer{text-align:center;color:" + css["muted"] + ";font-size:13px;padding:24px}\n"
        + "@media(min-width:900px){.works{grid-template-columns:repeat(3,1fr)} .mission-big{font-size:52px}}\n"
        + "@media(max-width:700px){.works{grid-template-columns:1fr 1fr} .layout-masonry{columns:2} .value-grid{grid-template-columns:1fr} .insert-list{grid-template-columns:1fr} .mission-big{font-size:30px} .stat-grid{grid-template-columns:repeat(2,1fr)} .sitenav.tabbar{display:block} body{padding-bottom:118px} .edgenav{bottom:66px}}\n"
        + "@media(max-width:480px){.works{grid-template-columns:1fr} .layout-masonry{columns:1}}\n")
    js = CONTACT_JS + NAV_JS + EDGE_NAV_JS
    body = hero + "<div class='wrap'>" + "".join(h for _, _, h in secs) + "</div>"
    footer = ("<footer>一键建站Agent 生成 · 简历模板 · 第 %d 版 · 作品 %d 件</footer>"
              % (version, len(works[:MAX_WORKS])))
    return ("<!DOCTYPE html>\n<html lang=\"zh-CN\"><head><meta charset=\"utf-8\">\n"
            "<meta name=\"viewport\" content=\"width=device-width, initial-scale=1\">\n"
            "<title>" + htmlmod.escape(pf.get("title", "作品集")) + "</title>\n"
            "<style>" + style + "</style></head><body>\n" + nav + "\n" + edge_nav_html(works[:MAX_WORKS], brand) + "\n" + body + "\n" + footer + "\n" + tabbar
            + "\n<script>" + js + "</script></body></html>")


# ---------------- 新增 4 套高星模板（v6） ----------------
# 版式参考来源见 TEMPLATE_ATTRIBUTION：只借鉴版式，原创实现，未复制上游代码。
# 每套模板的生成页面页脚与网页版选择界面都注明原仓库、星数与协议。

REVEAL_JS = """
(function(){var els=document.querySelectorAll('.rv');if(!els.length)return;if(!('IntersectionObserver' in window)){els.forEach(function(e){e.classList.add('in')});return;}var o=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add('in');o.unobserve(e.target)}})},{threshold:.15});els.forEach(function(e){o.observe(e)})})();
"""

SIDEBAR_JS = """
(function(){var links=[].slice.call(document.querySelectorAll('.side-links a'));if(!links.length)return;var secs=links.map(function(a){return document.querySelector(a.getAttribute('href'))}).filter(Boolean);if(!('IntersectionObserver' in window))return;var obs=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){links.forEach(function(a){a.classList.toggle('active',a.getAttribute('href')==='#'+e.target.id)})}})},{rootMargin:'-80px 0px -60% 0px'});secs.forEach(function(s){obs.observe(s)})})();
"""


def _split_portfolio_site(site):
    """拆作品集站点：求职模式与普通模式都取全部作品；作品最多 MAX_WORKS（15）件。"""
    pf = site.get("portfolio") or {}
    job = site.get("job") or {}
    job_mode = bool(job.get("jobMode"))
    works_all = site.get("works") or []
    # v9：求职模式也展示全部作品（最多 15 件）；精选（featured）只用于标识重点作品，
    # 求职模式精选 3-5 件的提醒另由 job_featured_warning 按 meta 里的 featured 数判断。
    works = works_all
    return pf, job, job_mode, works[:MAX_WORKS], site.get("inserts") or []


def _job_contact_html(job):
    """求职联系方式块：电话 tel: / 邮箱 mailto: / 微信 / 城市 / 到岗时间 + PDF 简历下载。"""
    lines = []
    if job.get("phone"):
        lines.append("<div>电话：<a href='tel:%s'>%s</a></div>" % (
            htmlmod.escape(job["phone"]), htmlmod.escape(job["phone"])))
    if job.get("email"):
        lines.append("<div>邮箱：<a href='mailto:%s'>%s</a></div>" % (
            htmlmod.escape(job["email"]), htmlmod.escape(job["email"])))
    if job.get("wechat"):
        lines.append("<div>微信：%s</div>" % htmlmod.escape(job["wechat"]))
    if job.get("city"):
        lines.append("<div>城市：%s</div>" % htmlmod.escape(job["city"]))
    if job.get("available"):
        lines.append("<div>到岗时间：%s</div>" % htmlmod.escape(job["available"]))
    resume_btn = ""
    if job.get("resume"):
        resume_btn = ("<p><a class='btn' href='%s' download>⬇ 下载 PDF 简历（%s）</a></p>" % (
            htmlmod.escape(job["resume"]), htmlmod.escape(job.get("resumeName") or "简历.pdf")))
    if not lines and not resume_btn:
        return ""
    return "<div class='contact-info'>%s</div>%s" % ("\n".join(lines), resume_btn)


def _job_extra_sections(works, job, pf, job_mode):
    """获奖 / 过程 / 推荐三组栏目（id, 标签, html）。
    求职模式：奖项只写给的，过程取前 2 件，推荐只写给的；普通模式按开关显示获奖。"""
    secs = []
    if job_mode:
        awards = job.get("awards") or []
        if awards:
            items = "".join("<li>%s</li>" % htmlmod.escape(a) for a in awards)
            secs.append(("awards", "获奖与经历",
                         "<section class='awards' id='awards'><h2>获奖与数据证明</h2><ul>%s</ul></section>" % items))
    elif pf.get("showAwards"):
        awards = pf.get("awards") or []
        if awards:
            items = "".join("<li>%s</li>" % htmlmod.escape(a) for a in awards)
            secs.append(("awards", "获奖与经历",
                         "<section class='awards' id='awards'><h2>获奖与展览</h2><ul>%s</ul></section>" % items))
        else:
            secs.append(("awards", "获奖与经历",
                         "<section class='awards' id='awards'><h2>获奖与展览</h2>"
                         "<p class='muted'>暂无获奖记录，可在作品集设置里添加。</p></section>"))
    if job_mode:
        making_works = [w for w in works if w.get("making")][:2]
        if making_works:
            parts = []
            for w in making_works:
                msrc = ""
                if w.get("making_src"):
                    msrc = "<img src='%s' alt='过程图'>" % htmlmod.escape(w["making_src"])
                parts.append("<div class='making-item'><h3>%s</h3><p>%s</p>%s</div>" % (
                    htmlmod.escape(w.get("title", "")), htmlmod.escape(w.get("making", "")), msrc))
            secs.append(("making", "过程与证明",
                         "<section class='making' id='making'><h2>过程与证明</h2>%s</section>" % "\n".join(parts)))
        recs = job.get("recommendations") or []
        if recs:
            qs = "".join("<blockquote>%s</blockquote>" % htmlmod.escape(r) for r in recs)
            secs.append(("recommendations", "推荐",
                         "<section class='recommendations' id='recommendations'><h2>推荐</h2>%s</section>" % qs))
    return secs


def _inserts_section(inserts):
    inserts_html = "\n".join(render_insert(i) for i in inserts)
    if not inserts_html:
        return None
    return ("inserts", "更多内容",
            "<section class='inserts' id='inserts'><h2>插入内容 · 附件与链接</h2>"
            "<div class='insert-list'>%s</div></section>" % inserts_html)


def _order_form_html(pf):
    """示例站的真实下单 / 预订表单（v9）。
    橙子站：规格选择（10斤59 / 20斤99）+ 收货地址 + 数量，走 /api/order。
    花店站：没有任何核实过的花价，不挂价——表单只有姓名/电话/需求/预订日期，
    文案写明“价格按花材确认，请先咨询”，不编价格。
    离线打开时提交失败会 fallback 到 localStorage，与商家站表单同一套逻辑。"""
    prices = pf.get("prices") or []
    if prices:
        options = "\n".join(
            '<option value="%s">%s ¥%s</option>' % (htmlmod.escape(sp), htmlmod.escape(sp), pr)
            for sp, pr in prices)
        spec_field = ("<label>规格</label><select name='spec'>%s</select>"
                      "<label>数量</label><input name='qty' type='number' value='1' min='1'>" % options)
        btn = "提交订单"
        note = "<p class='muted'>%s</p>" % htmlmod.escape(
            " · ".join("%s ¥%s" % (sp, pr) for sp, pr in prices))
    else:
        spec_field = ("<label>想要的花材、数量和预算</label>"
                      "<textarea name='spec' rows='2' placeholder='比如：日常花束，每周一束'></textarea>"
                      "<label>预订日期（可空）</label><input name='date' type='date'>")
        btn = "提交预订"
        note = "<p class='muted'>价格按花材确认，请先咨询。</p>"
    return ("""<form id='orderform'><label>姓名</label><input name='name' required placeholder='收货人姓名'>"""
            "<label>电话</label><input name='phone' required placeholder='11 位手机号'>"
            "<label>收货地址</label><textarea name='address' required rows='2' placeholder='省市区 + 详细地址'></textarea>"
            + spec_field +
            "<button class='btn' style='width:100%%;margin-top:20px' type='submit'>%s</button>"
            "<div class='ok' id='order-ok'>提交成功！我们会尽快联系你确认。</div></form>%s"
            "<script>document.getElementById('orderform') && document.getElementById('orderform').addEventListener('submit', async e => {"
            "e.preventDefault();const d=Object.fromEntries(new FormData(e.target).entries());"
            "try{await fetch('/api/order',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({site:location.pathname,...d})});}catch(_){"
            "const all=JSON.parse(localStorage.getItem('orders')||'[]');all.push(d);localStorage.setItem('orders',JSON.stringify(all));}"
            "document.getElementById('order-ok').style.display='block';e.target.reset();});</script>" % (btn, note))


def _contact_section(job, job_mode, pf=None):
    if pf and pf.get("orderForm"):
        title = "下单" if pf.get("prices") else "预订"
        return ("<section class='contact' id='contact'><h2>%s</h2>" % title
                + _order_form_html(pf) + "</section>")
    if job_mode:
        return ("<section class='contact' id='contact'><h2>联系我</h2>"
                + _job_contact_html(job) + CONTACT_FORM + "</section>")
    return "<section class='contact' id='contact'><h2>联系我</h2>" + CONTACT_FORM + "</section>"


def attribution_footer(template, version, n_works):
    """生成页面页脚：注明模板名、版本、作品数，并按 TEMPLATE_ATTRIBUTION
    注明原仓库、星数与协议（原创模板则注明原创实现）。"""
    a = TEMPLATE_ATTRIBUTION.get(template) or TEMPLATE_ATTRIBUTION["standard"]
    name = DESIGN_TEMPLATES.get(template, template)
    base = "一键建站Agent 生成 · %s · 第 %d 版 · 作品 %d 件" % (name, version, n_works)
    if a.get("award"):
        ref = ("模板版式灵感：<a href=\"%s\">%s</a>（%s）——%s"
               % (a["repo"], htmlmod.escape(a["repo_name"]), a["award"], a["note"]))
    elif a.get("repo"):
        ref = ("模板版式参考：<a href=\"%s\">%s</a>（%s stars，%s）——%s"
               % (a["repo"], htmlmod.escape(a["repo_name"]), a["stars"], a["license"], a["note"]))
    else:
        ref = "模板：%s（%s）" % (htmlmod.escape(a["repo_name"]), a["note"])
    return "<footer>%s<br>%s</footer>" % (base, ref)


def _jobline_html(job, job_mode):
    if job_mode and job.get("headline"):
        return "<div class='jobline'>%s</div>" % htmlmod.escape(job["headline"])
    return ""


def _rolechip_html(job, job_mode):
    if job_mode and (job.get("role") or job.get("city")):
        bits = [b for b in (job.get("role", ""), job.get("city", "")) if b]
        return "<div class='rolechip'>%s</div>" % htmlmod.escape(" · ".join(bits))
    return ""


def render_simplefolio_html(site, version=1):
    """Simplefolio 极简开发者风（版式参考 cobiwave/simplefolio，14.2K stars，MIT，
    只借鉴版式，未复制代码）：居中大标题 Hero、作品左右交错行、滚动显现动画、
    技能/分类条。求职模式完整保留。"""
    pf, job, job_mode, works, inserts = _split_portfolio_site(site)
    css = style_css(pf)
    brand = css["brand"]
    hero = ("<section class='hero' id='home'><span class='tag'>%s · %s</span>%s"
            "<h1>%s</h1><p>%s</p>%s</section>" % (
                htmlmod.escape(pf.get("type", "综合")), htmlmod.escape(pf.get("style", "极简")),
                _jobline_html(job, job_mode), htmlmod.escape(pf.get("title", "作品集")),
                htmlmod.escape(pf.get("tagline", "")), _rolechip_html(job, job_mode)))
    secs = []
    if pf.get("showAbout"):
        about = htmlmod.escape(pf.get("about") or "关于我：点击作品集设置填写介绍。")
        secs.append(("about", "关于我",
                     "<section class='about' id='about'><h2>关于我</h2><p>%s</p></section>" % about))
    rows = []
    for i, w in enumerate(works):
        title = htmlmod.escape(w.get("title", "未命名作品"))
        caption = htmlmod.escape(w.get("caption", ""))
        cap = ("<p class='wcap'>%s</p>" % caption) if caption else ""
        bg = _work_bg_html(w) if job_mode else ""
        text = "<h3>%s</h3>%s%s" % (title, cap, bg)
        rows.append("<div class='proj rv%s' id='work-%d'><div class='proj-media'>%s</div>"
                    "<div class='proj-text'>%s</div></div>"
                    % (" rev" if i % 2 else "", i + 1, _work_media_html(w), text))
    secs.append(("works", "作品",
                 "<section class='works' id='works'><h2>作品</h2>%s</section>" % "\n".join(rows)))
    cats = sorted({w.get("category", "") for w in works if w.get("category")})
    if cats:
        chips = "".join("<span class='skill'>%s</span>" % htmlmod.escape(c) for c in cats)
        secs.append(("skills", "技能",
                     "<section class='skills' id='skills'><h2>技能 / 分类</h2>"
                     "<div class='skill-list'>%s</div></section>" % chips))
    secs.extend(_job_extra_sections(works, job, pf, job_mode))
    ins = _inserts_section(inserts)
    if ins:
        secs.append(ins)
    if pf.get("showContact"):
        secs.append(("contact", "联系方式", _contact_section(job, job_mode, pf)))
    nav_items = [("home", "首页")] + [(i, t) for i, t, _ in secs]
    nav = nav_html(nav_items, brand)
    heading_font = ("Georgia, 'Songti SC', serif" if css["font"] == "serif"
                    else "-apple-system, 'PingFang SC', 'Microsoft YaHei', sans-serif")
    style = (NAV_CSS + EDGE_NAV_CSS +
        "*{box-sizing:border-box} body{margin:0;font-family:-apple-system,\"PingFang SC\",\"Microsoft YaHei\",sans-serif;color:" + css["text"] + ";background:" + css["page_bg"] + "}\n"
        + "h1,h2,h3{font-family:" + heading_font + "} .jobline{font-size:20px;font-weight:700;margin:0 0 12px} .rolechip{color:" + css["muted"] + ";margin-top:12px}\n"
        + ".hero{padding:72px 20px 48px;text-align:center;border-bottom:1px solid #e5e7eb}\n"
        + ".hero .tag{display:inline-block;background:" + brand + ";color:#fff;border-radius:999px;padding:4px 12px;font-size:13px;margin-bottom:16px}\n"
        + ".hero h1{margin:0 0 12px;font-size:56px} .hero p{color:" + css["muted"] + ";margin:0}\n"
        + ".wrap{max-width:1120px;margin:0 auto;padding:28px 16px}\n"
        + ".proj{display:grid;grid-template-columns:1.2fr 1fr;gap:28px;align-items:center;margin-bottom:48px}\n"
        + ".proj.rev .proj-media{order:2}\n"
        + ".proj-media img,.proj-media video{width:100%;display:block;aspect-ratio:4/3;object-fit:cover;border-radius:12px}\n"
        + ".proj-media .placeholder{aspect-ratio:4/3;display:flex;align-items:center;justify-content:center;background:linear-gradient(135deg," + brand + ",#e5e7eb);font-size:18px;padding:20px;text-align:center;border-radius:12px}\n"
        + ".proj-text h3{margin:0 0 8px;font-size:24px} .proj-text .wcap{color:" + css["muted"] + ";font-size:14px;margin:0 0 8px}\n"
        + ".rv{opacity:0;transform:translateY(24px);transition:opacity .6s ease,transform .6s ease} .rv.in{opacity:1;transform:none}\n"
        + ".skill-list{display:flex;gap:8px;flex-wrap:wrap} .skill{border:1px solid #d1d5db;border-radius:999px;padding:6px 14px;font-size:14px}\n"
        + ".wbg{font-size:13px;color:" + css["muted"] + "} .bgrow{margin:4px 0} .bgrow span{font-weight:700;color:" + css["text"] + ";margin-right:6px}\n"
        + ".videolink{display:flex;gap:12px;align-items:center;justify-content:center;min-height:180px;background:#111827;color:#fff;text-decoration:none;font-size:16px;border-radius:12px}\n"
        + ".videolink .play{font-size:28px}\n"
        + ".inserts,.about,.awards,.contact,.making,.recommendations,.skills{margin-top:40px} .insert-list{display:grid;grid-template-columns:1fr 1fr;gap:12px}\n"
        + ".insert{background:" + css["surface"] + ";border-radius:12px;padding:16px} .insert img,.insert video{width:100%;border-radius:8px} .insert iframe{width:100%;height:360px;border:0;margin-top:12px}\n"
        + ".making-item{background:" + css["surface"] + ";border-radius:12px;padding:20px;margin-bottom:12px} .making-item img{max-width:100%;border-radius:8px;margin-top:12px}\n"
        + "blockquote{border-left:3px solid " + brand + ";margin:12px 0;padding:8px 16px;background:" + css["surface"] + ";border-radius:0 12px 12px 0}\n"
        + ".contact-info div{margin:6px 0} .contact-info a{color:" + brand + "}\n"
        + "form{background:" + css["surface"] + ";border-radius:16px;padding:24px;margin-top:16px} label{display:block;font-size:14px;margin:12px 0 4px}\n"
        + "input,select,textarea{width:100%;padding:12px;border:1px solid #d1d5db;border-radius:10px;font-size:16px}\n"
        + ".btn{display:inline-block;background:" + brand + ";color:#fff;border:0;border-radius:999px;padding:12px 28px;font-size:16px;cursor:pointer;text-decoration:none}\n"
        + ".ok{display:none;background:#dcfce7;color:#166534;border-radius:10px;padding:12px;margin-top:16px;text-align:center}\n"
        + ".muted{color:" + css["muted"] + "} footer{text-align:center;color:" + css["muted"] + ";font-size:13px;padding:24px}\n"
        + "@media(max-width:700px){.proj{grid-template-columns:1fr} .proj.rev .proj-media{order:0} .hero h1{font-size:34px} .insert-list{grid-template-columns:1fr}}\n")
    js = CONTACT_JS + NAV_JS + REVEAL_JS + EDGE_NAV_JS
    body = hero + "<div class='wrap'>" + "".join(h for _, _, h in secs) + "</div>"
    footer = attribution_footer("simplefolio", version, len(works))
    return ("<!DOCTYPE html>\n<html lang=\"zh-CN\"><head><meta charset=\"utf-8\">\n"
            "<meta name=\"viewport\" content=\"width=device-width, initial-scale=1\">\n"
            "<title>" + htmlmod.escape(pf.get("title", "作品集")) + "</title>\n"
            "<style>" + style + "</style></head><body>\n" + nav + "\n" + edge_nav_html(works, brand) + "\n" + body + "\n" + footer
            + "\n<script>" + js + "</script></body></html>")


def render_academic_html(site, version=1):
    """Academic 学术 CV 风（版式参考 academicpages/academicpages.github.io，17.8K stars，MIT，
    只借鉴版式，未复制代码）：左侧个人信息栏（姓名/角色/城市/联系方式）+ 右侧代表作列表、
    发表与动态列表。求职模式完整保留。"""
    pf, job, job_mode, works, inserts = _split_portfolio_site(site)
    css = style_css(pf)
    brand = css["brand"]
    side_lines = []
    if job.get("city"):
        side_lines.append("<div>城市：%s</div>" % htmlmod.escape(job["city"]))
    if job.get("phone"):
        side_lines.append("<div>电话：<a href='tel:%s'>%s</a></div>" % (
            htmlmod.escape(job["phone"]), htmlmod.escape(job["phone"])))
    if job.get("email"):
        side_lines.append("<div>邮箱：<a href='mailto:%s'>%s</a></div>" % (
            htmlmod.escape(job["email"]), htmlmod.escape(job["email"])))
    if job.get("wechat"):
        side_lines.append("<div>微信：%s</div>" % htmlmod.escape(job["wechat"]))
    if job.get("available"):
        side_lines.append("<div>到岗时间：%s</div>" % htmlmod.escape(job["available"]))
    resume_btn = ""
    if job.get("resume"):
        resume_btn = ("<p><a class='btn' href='%s' download>⬇ 下载 PDF 简历（%s）</a></p>" % (
            htmlmod.escape(job["resume"]), htmlmod.escape(job.get("resumeName") or "简历.pdf")))
    sidebar = ("<aside class='side' id='home'><h1>%s</h1>"
               "<div class='side-role'>%s</div>"
               "<div class='side-meta'>%s · %s</div>"
               "<div class='side-contact'>%s</div>%s</aside>" % (
                   htmlmod.escape(pf.get("title", "作品集")),
                   htmlmod.escape(job.get("role", "") or pf.get("type", "综合")),
                   htmlmod.escape(pf.get("type", "综合")), htmlmod.escape(pf.get("style", "极简")),
                   "\n".join(side_lines), resume_btn))
    secs = []
    head = (_jobline_html(job, job_mode)
            + "<p class='tagline'>%s</p>" % htmlmod.escape(pf.get("tagline", ""))
            + _rolechip_html(job, job_mode))
    if head.strip():
        secs.append(("head", None, "<div class='acad-head'>%s</div>" % head))
    if pf.get("showAbout"):
        about = htmlmod.escape(pf.get("about") or "关于我：点击作品集设置填写介绍。")
        secs.append(("about", "关于我",
                     "<section class='about' id='about'><h2>关于我</h2><p>%s</p></section>" % about))
    pubs = []
    for i, w in enumerate(works):
        title = htmlmod.escape(w.get("title", "未命名作品"))
        caption = htmlmod.escape(w.get("caption", ""))
        cap = ("<p class='wcap'>%s</p>" % caption) if caption else ""
        bg = _work_bg_html(w) if job_mode else ""
        pubs.append("<article class='pub' id='work-%d'><div class='pub-media'>%s</div>"
                    "<div class='pub-text'><h3>%s</h3>%s%s</div></article>"
                    % (i + 1, _work_media_html(w), title, cap, bg))
    secs.append(("works", "代表作",
                 "<section class='works' id='works'><h2>代表作</h2>%s</section>" % "\n".join(pubs)))
    news = pf.get("news") or []
    if news:
        items = "".join("<li>%s</li>" % htmlmod.escape(n) for n in news)
        secs.append(("news", "发表与动态",
                     "<section class='news' id='news'><h2>发表与动态</h2>"
                     "<ul class='news-list'>%s</ul></section>" % items))
    secs.extend(_job_extra_sections(works, job, pf, job_mode))
    ins = _inserts_section(inserts)
    if ins:
        secs.append(ins)
    if pf.get("showContact"):
        secs.append(("contact", "联系方式", _contact_section(job, job_mode, pf)))
    nav_items = [("home", "首页")] + [(i, t) for i, t, _ in secs if t]
    nav = nav_html(nav_items, brand)
    heading_font = ("Georgia, 'Songti SC', serif" if css["font"] == "serif"
                    else "-apple-system, 'PingFang SC', 'Microsoft YaHei', sans-serif")
    style = (NAV_CSS + EDGE_NAV_CSS +
        "*{box-sizing:border-box} body{margin:0;font-family:-apple-system,\"PingFang SC\",\"Microsoft YaHei\",sans-serif;color:" + css["text"] + ";background:" + css["page_bg"] + "}\n"
        + "h1,h2,h3{font-family:" + heading_font + "} .jobline{font-size:20px;font-weight:700;margin:0 0 12px} .rolechip{color:" + css["muted"] + ";margin-top:12px}\n"
        + ".wrap{max-width:1120px;margin:0 auto;padding:28px 16px} .acad{display:grid;grid-template-columns:280px 1fr;gap:32px}\n"
        + ".side{position:sticky;top:72px;align-self:start;background:" + css["surface"] + ";border-radius:16px;padding:24px;box-shadow:0 2px 12px rgba(0,0,0,.06)}\n"
        + ".side h1{font-size:26px;margin:0 0 8px} .side-role{font-weight:700;color:" + brand + ";margin-bottom:8px}\n"
        + ".side-meta{color:" + css["muted"] + ";font-size:14px;margin-bottom:16px} .side-contact div{margin:6px 0;font-size:14px} .side-contact a{color:" + brand + "}\n"
        + ".acad-head{margin-bottom:8px} .acad-head .tagline{color:" + css["muted"] + ";font-size:18px}\n"
        + ".pub{display:grid;grid-template-columns:180px 1fr;gap:16px;padding:20px 0;border-bottom:1px solid #e5e7eb}\n"
        + ".pub-media img,.pub-media video{width:100%;display:block;aspect-ratio:4/3;object-fit:cover;border-radius:8px}\n"
        + ".pub-media .placeholder{aspect-ratio:4/3;display:flex;align-items:center;justify-content:center;background:linear-gradient(135deg," + brand + ",#e5e7eb);font-size:14px;padding:12px;text-align:center;border-radius:8px}\n"
        + ".pub-text h3{margin:0 0 6px;font-size:18px} .pub-text .wcap{color:" + css["muted"] + ";font-size:14px;margin:0 0 6px}\n"
        + ".wbg{font-size:13px;color:" + css["muted"] + "} .bgrow{margin:4px 0} .bgrow span{font-weight:700;color:" + css["text"] + ";margin-right:6px}\n"
        + ".videolink{display:flex;gap:8px;align-items:center;justify-content:center;min-height:120px;background:#111827;color:#fff;text-decoration:none;font-size:14px;border-radius:8px}\n"
        + ".news-list{list-style:none;padding:0} .news-list li{padding:12px 0;border-bottom:1px solid #e5e7eb}\n"
        + ".inserts,.about,.awards,.contact,.making,.recommendations,.news{margin-top:40px} .insert-list{display:grid;grid-template-columns:1fr 1fr;gap:12px}\n"
        + ".insert{background:" + css["surface"] + ";border-radius:12px;padding:16px} .insert img,.insert video{width:100%;border-radius:8px} .insert iframe{width:100%;height:360px;border:0;margin-top:12px}\n"
        + ".making-item{background:" + css["surface"] + ";border-radius:12px;padding:20px;margin-bottom:12px} .making-item img{max-width:100%;border-radius:8px;margin-top:12px}\n"
        + "blockquote{border-left:3px solid " + brand + ";margin:12px 0;padding:8px 16px;background:" + css["surface"] + ";border-radius:0 12px 12px 0}\n"
        + ".contact-info div{margin:6px 0} .contact-info a{color:" + brand + "}\n"
        + "form{background:" + css["surface"] + ";border-radius:16px;padding:24px;margin-top:16px} label{display:block;font-size:14px;margin:12px 0 4px}\n"
        + "input,select,textarea{width:100%;padding:12px;border:1px solid #d1d5db;border-radius:10px;font-size:16px}\n"
        + ".btn{display:inline-block;background:" + brand + ";color:#fff;border:0;border-radius:999px;padding:12px 28px;font-size:16px;cursor:pointer;text-decoration:none}\n"
        + ".ok{display:none;background:#dcfce7;color:#166534;border-radius:10px;padding:12px;margin-top:16px;text-align:center}\n"
        + ".muted{color:" + css["muted"] + "} footer{text-align:center;color:" + css["muted"] + ";font-size:13px;padding:24px}\n"
        + "@media(max-width:700px){.acad{grid-template-columns:1fr} .side{position:static} .pub{grid-template-columns:1fr} .insert-list{grid-template-columns:1fr}}\n")
    js = CONTACT_JS + NAV_JS + EDGE_NAV_JS
    main = "".join(h for _, _, h in secs)
    body = "<div class='wrap acad'>" + sidebar + "<main>" + main + "</main></div>"
    footer = attribution_footer("academic", version, len(works))
    return ("<!DOCTYPE html>\n<html lang=\"zh-CN\"><head><meta charset=\"utf-8\">\n"
            "<meta name=\"viewport\" content=\"width=device-width, initial-scale=1\">\n"
            "<title>" + htmlmod.escape(pf.get("title", "作品集")) + "</title>\n"
            "<style>" + style + "</style></head><body>\n" + nav + "\n" + edge_nav_html(works, brand) + "\n" + body + "\n" + footer
            + "\n<script>" + js + "</script></body></html>")


def render_bootstrap_resume_html(site, version=1):
    """Bootstrap Resume 侧边栏简历风（版式参考 Start Bootstrap Resume，约 2.2K stars，MIT，
    只借鉴版式，未复制代码）：固定彩色左栏边栏 + 关于/经历/作品/技能/荣誉分段。
    求职模式完整保留。"""
    pf, job, job_mode, works, inserts = _split_portfolio_site(site)
    css = style_css(pf)
    brand = css["brand"]
    secs = []
    if pf.get("showAbout"):
        about = htmlmod.escape(pf.get("about") or "关于我：点击作品集设置填写介绍。")
        secs.append(("about", "关于",
                     "<section class='about' id='about'><h2>关于</h2><p>%s</p></section>" % about))
    if job_mode:
        exp = []
        for w in works:
            exp.append("<div class='exp-item'><h3>%s</h3><div class='exp-meta'>%s · %s</div>"
                       "<p>%s</p><p>%s</p></div>" % (
                           htmlmod.escape(w.get("title", "")),
                           htmlmod.escape(w.get("role", "") or "主创"),
                           htmlmod.escape(w.get("duration", "") or "按项目排期"),
                           htmlmod.escape(w.get("problem", "")),
                           htmlmod.escape(w.get("contribution", ""))))
        secs.append(("experience", "经历",
                     "<section class='experience' id='experience'><h2>经历</h2>%s</section>" % "\n".join(exp)))
    works_html = "\n".join(render_work(w, card_class(pf.get("workCard")), job_mode, anchor="work-%d" % (i + 1)) for i, w in enumerate(works))
    secs.append(("works", "作品",
                 "<section class='works' id='works'><h2>作品</h2>"
                 "<div class='works-grid'>%s</div></section>" % works_html))
    cats = sorted({w.get("category", "") for w in works if w.get("category")})
    tools = []
    for w in works:
        for t in str(w.get("tools", "")).split("、"):
            t = t.strip()
            if t and t not in tools:
                tools.append(t)
    chips = cats + tools
    if chips:
        items = "".join("<span class='skill'>%s</span>" % htmlmod.escape(c) for c in chips)
        secs.append(("skills", "技能",
                     "<section class='skills' id='skills'><h2>技能</h2>"
                     "<div class='skill-list'>%s</div></section>" % items))
    secs.extend(_job_extra_sections(works, job, pf, job_mode))
    ins = _inserts_section(inserts)
    if ins:
        secs.append(ins)
    if pf.get("showContact"):
        secs.append(("contact", "联系方式", _contact_section(job, job_mode, pf)))
    nav_links = "".join("<a href='#%s'>%s</a>" % (i, htmlmod.escape(t)) for i, t, _ in secs)
    sidebar = ("<aside class='sidebar'><h1>%s</h1>%s%s"
               "<nav class='side-links'>%s</nav>"
               "<div class='side-contact'>%s</div></aside>" % (
                   htmlmod.escape(pf.get("title", "作品集")),
                   _jobline_html(job, job_mode), _rolechip_html(job, job_mode),
                   nav_links, _job_contact_html(job)))
    heading_font = ("Georgia, 'Songti SC', serif" if css["font"] == "serif"
                    else "-apple-system, 'PingFang SC', 'Microsoft YaHei', sans-serif")
    style = (NAV_CSS + EDGE_NAV_CSS + "body{padding-top:0}\n"
        + "*{box-sizing:border-box} body{margin:0;font-family:-apple-system,\"PingFang SC\",\"Microsoft YaHei\",sans-serif;color:" + css["text"] + ";background:" + css["page_bg"] + "}\n"
        + "h1,h2,h3{font-family:" + heading_font + "} .jobline{font-size:18px;font-weight:700;margin:12px 0} .rolechip{color:rgba(255,255,255,.85);margin-bottom:16px}\n"
        + ".sidebar{position:fixed;left:0;top:0;bottom:0;width:260px;background:" + brand + ";color:#fff;padding:32px 24px;overflow-y:auto}\n"
        + ".sidebar h1{font-size:26px;margin:0 0 8px} .sidebar .jobline{color:#fff}\n"
        + ".side-links{margin:24px 0} .side-links a{display:block;color:rgba(255,255,255,.85);text-decoration:none;padding:8px 0;font-size:15px}\n"
        + ".side-links a.active{color:#fff;font-weight:700}\n"
        + ".side-contact div{margin:6px 0;font-size:14px} .side-contact a{color:#fff}\n"
        + ".main{margin-left:260px;max-width:900px;padding:40px 32px}\n"
        + ".works-grid{display:grid;grid-template-columns:1fr 1fr;gap:16px}\n"
        + ".work{background:" + css["surface"] + ";border-radius:" + css["radius"] + ";overflow:hidden;box-shadow:0 2px 12px rgba(0,0,0,.06)}\n"
        + ".work img,.work video{width:100%;display:block;aspect-ratio:4/3;object-fit:cover}\n"
        + ".work .placeholder{aspect-ratio:4/3;display:flex;align-items:center;justify-content:center;background:linear-gradient(135deg," + brand + ",#e5e7eb);font-size:18px;padding:20px;text-align:center}\n"
        + ".work .wtitle{padding:14px 16px 4px;font-weight:700} .work .wcap{padding:0 16px 14px;color:" + css["muted"] + ";font-size:14px}\n"
        + ".wbg{padding:0 16px 14px;font-size:13px;color:" + css["muted"] + "} .bgrow{margin:4px 0} .bgrow span{font-weight:700;color:" + css["text"] + ";margin-right:6px}\n"
        + ".card-borderless{box-shadow:none;background:transparent} .card-borderless img,.card-borderless video{border-radius:" + css["radius"] + "}\n"
        + ".card-polaroid{background:#fff;padding:10px 10px 0} .card-polaroid img,.card-polaroid video{border-radius:2px} .card-polaroid .wtitle{text-align:center;padding-bottom:16px}\n"
        + ".videolink{display:flex;gap:12px;align-items:center;justify-content:center;min-height:180px;background:#111827;color:#fff;text-decoration:none;font-size:16px}\n"
        + ".videolink .play{font-size:28px}\n"
        + ".exp-item{border-left:3px solid " + brand + ";padding:4px 0 4px 16px;margin-bottom:20px}\n"
        + ".exp-item h3{margin:0 0 4px} .exp-meta{color:" + css["muted"] + ";font-size:14px;margin-bottom:8px}\n"
        + ".skill-list{display:flex;gap:8px;flex-wrap:wrap} .skill{border:1px solid #d1d5db;border-radius:999px;padding:6px 14px;font-size:14px}\n"
        + ".inserts,.about,.awards,.contact,.making,.recommendations,.skills,.experience,.works{margin-top:40px} .insert-list{display:grid;grid-template-columns:1fr 1fr;gap:12px}\n"
        + ".insert{background:" + css["surface"] + ";border-radius:12px;padding:16px} .insert img,.insert video{width:100%;border-radius:8px} .insert iframe{width:100%;height:360px;border:0;margin-top:12px}\n"
        + ".making-item{background:" + css["surface"] + ";border-radius:12px;padding:20px;margin-bottom:12px} .making-item img{max-width:100%;border-radius:8px;margin-top:12px}\n"
        + "blockquote{border-left:3px solid " + brand + ";margin:12px 0;padding:8px 16px;background:" + css["surface"] + ";border-radius:0 12px 12px 0}\n"
        + ".contact-info div{margin:6px 0} .contact-info a{color:" + brand + "}\n"
        + "form{background:" + css["surface"] + ";border-radius:16px;padding:24px;margin-top:16px} label{display:block;font-size:14px;margin:12px 0 4px}\n"
        + "input,select,textarea{width:100%;padding:12px;border:1px solid #d1d5db;border-radius:10px;font-size:16px}\n"
        + ".btn{display:inline-block;background:" + brand + ";color:#fff;border:0;border-radius:999px;padding:12px 28px;font-size:16px;cursor:pointer;text-decoration:none}\n"
        + ".ok{display:none;background:#dcfce7;color:#166534;border-radius:10px;padding:12px;margin-top:16px;text-align:center}\n"
        + ".muted{color:" + css["muted"] + "} footer{text-align:center;color:" + css["muted"] + ";font-size:13px;padding:24px}\n"
        + "@media(max-width:700px){.sidebar{position:static;width:auto} .main{margin-left:0;padding:24px 16px} .works-grid{grid-template-columns:1fr} .insert-list{grid-template-columns:1fr}}\n")
    js = CONTACT_JS + SIDEBAR_JS + EDGE_NAV_JS
    body = sidebar + "<div class='main'>" + "".join(h for _, _, h in secs) + "</div>"
    footer = attribution_footer("bootstrap-resume", version, len(works))
    return ("<!DOCTYPE html>\n<html lang=\"zh-CN\"><head><meta charset=\"utf-8\">\n"
            "<meta name=\"viewport\" content=\"width=device-width, initial-scale=1\">\n"
            "<title>" + htmlmod.escape(pf.get("title", "作品集")) + "</title>\n"
            "<style>" + style + "</style></head><body>\n" + edge_nav_html(works, brand) + "\n" + body + "\n" + footer
            + "\n<script>" + js + "</script></body></html>")


THREE_COL_PER_PAGE = 6


def render_three_col_html(site, version=1):
    """三列作品集画廊风（版式参考 learning-zone/website-templates 的 3-col-portfolio，
    6.0K stars，MIT，只借鉴版式，未复制代码）：深色顶栏 + 可用的分类筛选（按作品
    category，data-cat）+ 三列网格 + 分页脚本（每页 6 件）。求职模式完整保留。"""
    pf, job, job_mode, works, inserts = _split_portfolio_site(site)
    css = style_css(pf)
    brand = css["brand"]
    hero = ("<section class='hero' id='home'><span class='tag'>%s · %s</span>%s"
            "<h1>%s</h1><p>%s</p>%s</section>" % (
                htmlmod.escape(pf.get("type", "综合")), htmlmod.escape(pf.get("style", "极简")),
                _jobline_html(job, job_mode), htmlmod.escape(pf.get("title", "作品集")),
                htmlmod.escape(pf.get("tagline", "")), _rolechip_html(job, job_mode)))
    secs = []
    if pf.get("showAbout"):
        about = htmlmod.escape(pf.get("about") or "关于我：点击作品集设置填写介绍。")
        secs.append(("about", "关于我",
                     "<section class='about' id='about'><h2>关于我</h2><p>%s</p></section>" % about))
    cats = sorted({w.get("category", "") for w in works if w.get("category")})
    btns = "<button class='filter-btn active' data-filter='全部'>全部</button>" + "".join(
        "<button class='filter-btn' data-filter='%s'>%s</button>"
        % (htmlmod.escape(c), htmlmod.escape(c)) for c in cats)
    cards = []
    for i, w in enumerate(works):
        cards.append("<div class='work-wrap' data-cat='%s' id='work-%d'>%s</div>"
                     % (htmlmod.escape(w.get("category", "")), i + 1,
                        render_work(w, card_class(pf.get("workCard")), job_mode)))
    secs.append(("works", "作品",
                 "<section class='works' id='works'><h2>作品</h2>"
                 "<div class='filter-bar'>%s</div>"
                 "<div class='works-grid' id='worksGrid'>%s</div>"
                 "<div class='pager' id='pager'></div></section>"
                 % (btns, "\n".join(cards))))
    secs.extend(_job_extra_sections(works, job, pf, job_mode))
    ins = _inserts_section(inserts)
    if ins:
        secs.append(ins)
    if pf.get("showContact"):
        secs.append(("contact", "联系方式", _contact_section(job, job_mode, pf)))
    nav_links = "".join("<a href='#%s'>%s</a>" % (i, htmlmod.escape(t)) for i, t, _ in secs)
    topbar = ("<header class='topbar'><div class='topbar-inner'><b>%s</b>"
              "<nav class='topbar-nav'>%s</nav></div></header>"
              % (htmlmod.escape(pf.get("title", "作品集")), nav_links))
    heading_font = ("Georgia, 'Songti SC', serif" if css["font"] == "serif"
                    else "-apple-system, 'PingFang SC', 'Microsoft YaHei', sans-serif")
    style = (NAV_CSS + EDGE_NAV_CSS + "body{padding-top:0}\n"
        + "*{box-sizing:border-box} body{margin:0;font-family:-apple-system,\"PingFang SC\",\"Microsoft YaHei\",sans-serif;color:" + css["text"] + ";background:" + css["page_bg"] + "}\n"
        + "h1,h2,h3{font-family:" + heading_font + "} .jobline{font-size:20px;font-weight:700;margin:0 0 12px} .rolechip{color:" + css["muted"] + ";margin-top:12px}\n"
        + ".topbar{position:sticky;top:0;z-index:50;background:#111827;color:#fff}\n"
        + ".topbar-inner{max-width:1120px;margin:0 auto;display:flex;gap:16px;align-items:center;justify-content:space-between;padding:14px 16px}\n"
        + ".topbar-nav{display:flex;gap:4px;overflow-x:auto} .topbar-nav a{color:#d1d5db;text-decoration:none;padding:6px 10px;font-size:14px;white-space:nowrap}\n"
        + ".topbar-nav a:hover{color:#fff}\n"
        + ".hero{padding:56px 20px 40px;text-align:center;border-bottom:1px solid #e5e7eb}\n"
        + ".hero .tag{display:inline-block;background:" + brand + ";color:#fff;border-radius:999px;padding:4px 12px;font-size:13px;margin-bottom:16px}\n"
        + ".hero h1{margin:0 0 12px;font-size:44px} .hero p{color:" + css["muted"] + ";margin:0}\n"
        + ".wrap{max-width:1120px;margin:0 auto;padding:28px 16px}\n"
        + ".filter-bar{display:flex;gap:8px;flex-wrap:wrap;margin-bottom:20px}\n"
        + ".filter-btn{border:1px solid #d1d5db;background:#fff;border-radius:999px;padding:6px 16px;font-size:14px;cursor:pointer}\n"
        + ".filter-btn.active{background:#111827;color:#fff;border-color:#111827}\n"
        + ".works-grid{display:grid;grid-template-columns:repeat(3,1fr);gap:16px}\n"
        + ".work{background:" + css["surface"] + ";border-radius:" + css["radius"] + ";overflow:hidden;box-shadow:0 2px 12px rgba(0,0,0,.06)}\n"
        + ".work img,.work video{width:100%;display:block;aspect-ratio:4/3;object-fit:cover}\n"
        + ".work .placeholder{aspect-ratio:4/3;display:flex;align-items:center;justify-content:center;background:linear-gradient(135deg," + brand + ",#e5e7eb);font-size:18px;padding:20px;text-align:center}\n"
        + ".work .wtitle{padding:14px 16px 4px;font-weight:700} .work .wcap{padding:0 16px 14px;color:" + css["muted"] + ";font-size:14px}\n"
        + ".wbg{padding:0 16px 14px;font-size:13px;color:" + css["muted"] + "} .bgrow{margin:4px 0} .bgrow span{font-weight:700;color:" + css["text"] + ";margin-right:6px}\n"
        + ".card-borderless{box-shadow:none;background:transparent} .card-borderless img,.card-borderless video{border-radius:" + css["radius"] + "}\n"
        + ".card-polaroid{background:#fff;padding:10px 10px 0} .card-polaroid img,.card-polaroid video{border-radius:2px} .card-polaroid .wtitle{text-align:center;padding-bottom:16px}\n"
        + ".videolink{display:flex;gap:12px;align-items:center;justify-content:center;min-height:180px;background:#111827;color:#fff;text-decoration:none;font-size:16px}\n"
        + ".videolink .play{font-size:28px}\n"
        + ".pager{display:flex;gap:8px;justify-content:center;margin-top:24px}\n"
        + ".page-btn{border:1px solid #d1d5db;background:#fff;border-radius:8px;padding:6px 12px;cursor:pointer}\n"
        + ".page-btn.active{background:#111827;color:#fff;border-color:#111827}\n"
        + ".inserts,.about,.awards,.contact,.making,.recommendations{margin-top:40px} .insert-list{display:grid;grid-template-columns:1fr 1fr;gap:12px}\n"
        + ".insert{background:" + css["surface"] + ";border-radius:12px;padding:16px} .insert img,.insert video{width:100%;border-radius:8px} .insert iframe{width:100%;height:360px;border:0;margin-top:12px}\n"
        + ".making-item{background:" + css["surface"] + ";border-radius:12px;padding:20px;margin-bottom:12px} .making-item img{max-width:100%;border-radius:8px;margin-top:12px}\n"
        + "blockquote{border-left:3px solid " + brand + ";margin:12px 0;padding:8px 16px;background:" + css["surface"] + ";border-radius:0 12px 12px 0}\n"
        + ".contact-info div{margin:6px 0} .contact-info a{color:" + brand + "}\n"
        + "form{background:" + css["surface"] + ";border-radius:16px;padding:24px;margin-top:16px} label{display:block;font-size:14px;margin:12px 0 4px}\n"
        + "input,select,textarea{width:100%;padding:12px;border:1px solid #d1d5db;border-radius:10px;font-size:16px}\n"
        + ".btn{display:inline-block;background:" + brand + ";color:#fff;border:0;border-radius:999px;padding:12px 28px;font-size:16px;cursor:pointer;text-decoration:none}\n"
        + ".ok{display:none;background:#dcfce7;color:#166534;border-radius:10px;padding:12px;margin-top:16px;text-align:center}\n"
        + ".muted{color:" + css["muted"] + "} footer{text-align:center;color:" + css["muted"] + ";font-size:13px;padding:24px}\n"
        + "@media(min-width:900px){.hero h1{font-size:46px}}\n"
        + "@media(max-width:700px){.works-grid{grid-template-columns:1fr 1fr} .insert-list{grid-template-columns:1fr} .hero h1{font-size:30px}}\n"
        + "@media(max-width:480px){.works-grid{grid-template-columns:1fr}}\n")
    pager_js = """
(function(){var grid=document.getElementById('worksGrid');if(!grid)return;var per=%d,page=1,filter='全部';
function items(){return [].slice.call(grid.querySelectorAll('.work-wrap')).filter(function(el){return filter==='全部'||el.getAttribute('data-cat')===filter})}
function render(){var all=[].slice.call(grid.querySelectorAll('.work-wrap'));all.forEach(function(el){el.style.display='none'});var list=items();var pages=Math.max(1,Math.ceil(list.length/per));if(page>pages)page=pages;list.forEach(function(el,i){el.style.display=(i>=(page-1)*per&&i<page*per)?'':'none'});var pg=document.getElementById('pager');pg.innerHTML='';for(var p=1;p<=pages;p++){var b=document.createElement('button');b.textContent=p;b.className='page-btn'+(p===page?' active':'');b.onclick=(function(n){return function(){page=n;render()}})(p);pg.appendChild(b)}}
document.querySelectorAll('.filter-btn').forEach(function(b){b.addEventListener('click',function(){filter=b.getAttribute('data-filter');page=1;document.querySelectorAll('.filter-btn').forEach(function(x){x.classList.toggle('active',x===b)});render()})});
window.__edgeNavReveal=function(id){var m=/work-([0-9]+)/.exec(id||'');if(!m)return;var idx=parseInt(m[1],10);filter='全部';document.querySelectorAll('.filter-btn').forEach(function(x){x.classList.toggle('active',x.getAttribute('data-filter')==='全部')});page=Math.max(1,Math.ceil(idx/per));render();};
render();})();
""" % THREE_COL_PER_PAGE
    js = CONTACT_JS + pager_js + EDGE_NAV_JS
    body = topbar + hero + "<div class='wrap'>" + "".join(h for _, _, h in secs) + "</div>"
    footer = attribution_footer("three-col", version, len(works))
    return ("<!DOCTYPE html>\n<html lang=\"zh-CN\"><head><meta charset=\"utf-8\">\n"
            "<meta name=\"viewport\" content=\"width=device-width, initial-scale=1\">\n"
            "<title>" + htmlmod.escape(pf.get("title", "作品集")) + "</title>\n"
            "<style>" + style + "</style></head><body>\n" + edge_nav_html(works, brand) + "\n" + body + "\n" + footer
            + "\n<script>" + js + "</script></body></html>")


# ---------------- 新增 4 套 Awwwards 模板（v7） ----------------
# 版式灵感来源见 TEMPLATE_ATTRIBUTION：只借鉴版式与动效思路，原创实现，
# 未复制原站代码、图片、品牌和文案。原站的 WebGL / 3D / 可拖动探索无法在
# 单文件页面里复刻，各模板页脚与模板说明里写明了代替做法。

PARALLAX_JS = """
(function(){var bgs=document.querySelectorAll('.chapter-bg');if(!bgs.length)return;function onScroll(){var h=window.innerHeight;bgs.forEach(function(bg){var r=bg.parentElement.getBoundingClientRect();var p=(r.top+r.height/2-h/2)/h;bg.style.transform='translateY('+(p*60)+'px)'})}window.addEventListener('scroll',onScroll,{passive:true});onScroll();var dots=[].slice.call(document.querySelectorAll('.dots a'));var chaps=dots.map(function(a){return document.querySelector(a.getAttribute('href'))}).filter(Boolean);if(!('IntersectionObserver' in window))return;var obs=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){dots.forEach(function(a){a.classList.toggle('active',a.getAttribute('href')==='#'+e.target.id)})}})},{rootMargin:'-45% 0px -45% 0px'});chaps.forEach(function(s){obs.observe(s)})})();
"""

CN_NUM = ["一", "二", "三", "四", "五"]


def _real_counts(works, job, pf, job_mode):
    """真实计数（只数作品/分类/奖项/动态，不编数字）：作品数、分类数、获奖数、动态数。"""
    cats = {w.get("category", "") for w in works if w.get("category")}
    awards = (job.get("awards") or []) if job_mode else (pf.get("awards") or [])
    news = pf.get("news") or []
    return [("作品", len(works)), ("分类", len(cats)),
            ("获奖", len(awards)), ("动态", len(news))]


def render_vast_html(site, version=1):
    """Vast 全屏影像风（版式灵感：Awwwards · Vast，Site of the Day 2026-04-01，
    7.65/10 本榜最高分；只借鉴版式，未复制代码与素材；原站 WebGL 未复刻）：
    全屏 Hero（第一件作品的大图/视频满屏）+ 真实数据带 + 全幅大图作品。
    求职模式完整保留。"""
    pf, job, job_mode, works, inserts = _split_portfolio_site(site)
    css = style_css(pf)
    brand = css["brand"]
    hero_media = _work_media_html(works[0]) if works else "<div class='placeholder'>%s</div>" % htmlmod.escape(pf.get("title", "作品集"))
    hero = ("<section class='vast-hero' id='home'><div class='vast-hero-media'>%s</div>"
            "<div class='vast-hero-veil'></div><div class='vast-hero-text'>"
            "<span class='tag'>%s · %s</span>%s<h1>%s</h1><p>%s</p>%s"
            "<div class='scroll-hint'>向下滚动 ↓</div></div></section>" % (
                hero_media,
                htmlmod.escape(pf.get("type", "综合")), htmlmod.escape(pf.get("style", "极简")),
                _jobline_html(job, job_mode), htmlmod.escape(pf.get("title", "作品集")),
                htmlmod.escape(pf.get("tagline", "")), _rolechip_html(job, job_mode)))
    counts = "".join("<div class='stat'><b>%d</b><span>%s</span></div>" % (n, label)
                     for label, n in _real_counts(works, job, pf, job_mode))
    secs = [("stats", None,
             "<section class='stats' id='stats'><div class='stats-inner'>%s</div></section>" % counts)]
    if pf.get("showAbout"):
        about = htmlmod.escape(pf.get("about") or "关于我：点击作品集设置填写介绍。")
        secs.append(("about", "关于我",
                     "<section class='about' id='about'><h2>关于我</h2><p>%s</p></section>" % about))
    big = []
    for i, w in enumerate(works):
        title = htmlmod.escape(w.get("title", "未命名作品"))
        caption = htmlmod.escape(w.get("caption", ""))
        cap = ("<p class='wcap'>%s</p>" % caption) if caption else ""
        bg = _work_bg_html(w) if job_mode else ""
        big.append("<article class='vast-work rv' id='work-%d'><div class='vast-work-media'>%s</div>"
                   "<div class='vast-work-text'><h3>%s</h3>%s%s</div></article>"
                   % (i + 1, _work_media_html(w), title, cap, bg))
    secs.append(("works", "作品",
                 "<section class='works' id='works'><h2>作品</h2>%s</section>" % "\n".join(big)))
    secs.extend(_job_extra_sections(works, job, pf, job_mode))
    ins = _inserts_section(inserts)
    if ins:
        secs.append(ins)
    if pf.get("showContact"):
        secs.append(("contact", "联系方式", _contact_section(job, job_mode, pf)))
    nav_items = [("home", "首页")] + [(i, t) for i, t, _ in secs if t]
    nav = nav_html(nav_items, brand)
    style = (NAV_CSS + EDGE_NAV_CSS +
        "*{box-sizing:border-box} body{margin:0;font-family:-apple-system,\"PingFang SC\",\"Microsoft YaHei\",sans-serif;color:" + css["text"] + ";background:" + css["page_bg"] + "}\n"
        + "h1,h2,h3{font-family:Georgia,'Songti SC',serif} .jobline{font-size:20px;font-weight:700;margin:0 0 12px} .rolechip{color:rgba(255,255,255,.85);margin-top:12px}\n"
        + ".vast-hero{position:relative;min-height:100vh;display:flex;align-items:flex-end;overflow:hidden;background:#111827}\n"
        + ".vast-hero-media{position:absolute;inset:0} .vast-hero-media img,.vast-hero-media video{width:100%;height:100%;object-fit:cover;display:block}\n"
        + ".vast-hero-media .placeholder{width:100%;height:100%;display:flex;align-items:center;justify-content:center;background:linear-gradient(135deg," + brand + ",#111827);color:#fff;font-size:24px}\n"
        + ".vast-hero-veil{position:absolute;inset:0;background:linear-gradient(180deg,rgba(0,0,0,.15),rgba(0,0,0,.72))}\n"
        + ".vast-hero-text{position:relative;color:#fff;max-width:1120px;width:100%;margin:0 auto;padding:80px 20px 64px}\n"
        + ".vast-hero .tag{display:inline-block;background:" + brand + ";color:#fff;border-radius:999px;padding:4px 12px;font-size:13px;margin-bottom:16px}\n"
        + ".vast-hero h1{margin:0 0 12px;font-size:clamp(44px,9vw,96px);line-height:1.05} .vast-hero p{color:rgba(255,255,255,.85);margin:0;font-size:18px}\n"
        + ".scroll-hint{margin-top:32px;font-size:14px;color:rgba(255,255,255,.75)}\n"
        + ".stats{background:#111827;color:#fff} .stats-inner{max-width:1120px;margin:0 auto;display:grid;grid-template-columns:repeat(4,1fr);gap:16px;padding:28px 20px}\n"
        + ".stat b{display:block;font-size:36px} .stat span{color:#9ca3af;font-size:14px}\n"
        + ".wrap{max-width:1120px;margin:0 auto;padding:28px 16px}\n"
        + ".vast-work{margin-bottom:56px} .vast-work-media img,.vast-work-media video{width:100%;display:block;aspect-ratio:16/9;object-fit:cover;border-radius:12px}\n"
        + ".vast-work-media .placeholder{aspect-ratio:16/9;display:flex;align-items:center;justify-content:center;background:linear-gradient(135deg," + brand + ",#e5e7eb);font-size:20px;border-radius:12px}\n"
        + ".vast-work-media .videolink{min-height:320px;border-radius:12px}\n"
        + ".vast-work-text h3{margin:16px 0 8px;font-size:28px} .vast-work-text .wcap{color:" + css["muted"] + ";font-size:15px;margin:0 0 8px}\n"
        + ".rv{opacity:0;transform:translateY(24px);transition:opacity .6s ease,transform .6s ease} .rv.in{opacity:1;transform:none}\n"
        + ".wbg{font-size:13px;color:" + css["muted"] + "} .bgrow{margin:4px 0} .bgrow span{font-weight:700;color:" + css["text"] + ";margin-right:6px}\n"
        + ".videolink{display:flex;gap:12px;align-items:center;justify-content:center;min-height:180px;background:#111827;color:#fff;text-decoration:none;font-size:16px;border-radius:12px}\n"
        + ".videolink .play{font-size:28px}\n"
        + ".inserts,.about,.awards,.contact,.making,.recommendations{margin-top:40px} .insert-list{display:grid;grid-template-columns:1fr 1fr;gap:12px}\n"
        + ".insert{background:" + css["surface"] + ";border-radius:12px;padding:16px} .insert img,.insert video{width:100%;border-radius:8px} .insert iframe{width:100%;height:360px;border:0;margin-top:12px}\n"
        + ".making-item{background:" + css["surface"] + ";border-radius:12px;padding:20px;margin-bottom:12px} .making-item img{max-width:100%;border-radius:8px;margin-top:12px}\n"
        + "blockquote{border-left:3px solid " + brand + ";margin:12px 0;padding:8px 16px;background:" + css["surface"] + ";border-radius:0 12px 12px 0}\n"
        + ".contact-info div{margin:6px 0} .contact-info a{color:" + brand + "}\n"
        + "form{background:" + css["surface"] + ";border-radius:16px;padding:24px;margin-top:16px} label{display:block;font-size:14px;margin:12px 0 4px}\n"
        + "input,select,textarea{width:100%;padding:12px;border:1px solid #d1d5db;border-radius:10px;font-size:16px}\n"
        + ".btn{display:inline-block;background:" + brand + ";color:#fff;border:0;border-radius:999px;padding:12px 28px;font-size:16px;cursor:pointer;text-decoration:none}\n"
        + ".ok{display:none;background:#dcfce7;color:#166534;border-radius:10px;padding:12px;margin-top:16px;text-align:center}\n"
        + ".muted{color:" + css["muted"] + "} footer{text-align:center;color:" + css["muted"] + ";font-size:13px;padding:24px}\n"
        + "@media(max-width:700px){.stats-inner{grid-template-columns:repeat(2,1fr)} .vast-hero h1{font-size:44px} .insert-list{grid-template-columns:1fr}}\n")
    js = CONTACT_JS + NAV_JS + REVEAL_JS + EDGE_NAV_JS
    body = hero + "<div class='wrap'>" + "".join(h for _, _, h in secs) + "</div>"
    footer = attribution_footer("vast", version, len(works))
    return ("<!DOCTYPE html>\n<html lang=\"zh-CN\"><head><meta charset=\"utf-8\">\n"
            "<meta name=\"viewport\" content=\"width=device-width, initial-scale=1\">\n"
            "<title>" + htmlmod.escape(pf.get("title", "作品集")) + "</title>\n"
            "<style>" + style + "</style></head><body>\n" + nav + "\n" + edge_nav_html(works, brand) + "\n" + body + "\n" + footer
            + "\n<script>" + js + "</script></body></html>")


def render_norris_html(site, version=1):
    """Norris 杂志编辑风（版式灵感：Awwwards · Lando Norris，Site of the Year 2026；
    只借鉴版式，未复制代码与素材）：期号行、超大衬线标题、01–06 描边编号作品条目、
    专栏双栏。求职模式完整保留。"""
    pf, job, job_mode, works, inserts = _split_portfolio_site(site)
    css = style_css(pf)
    brand = css["brand"]
    year = datetime.now().year
    issue = ("<div class='issue'>%s · %d—%d · %d 篇作品 · 第 %d 期</div>" % (
        htmlmod.escape(pf.get("type", "综合")), year - 1, year, len(works), version))
    masthead = ("<header class='masthead' id='home'>%s%s<h1>%s</h1><p class='standfirst'>%s</p>%s</header>" % (
        issue, _jobline_html(job, job_mode), htmlmod.escape(pf.get("title", "作品集")),
        htmlmod.escape(pf.get("tagline", "")), _rolechip_html(job, job_mode)))
    secs = []
    if pf.get("showAbout"):
        about = htmlmod.escape(pf.get("about") or "关于我：点击作品集设置填写介绍。")
        secs.append(("about", "专栏",
                     "<section class='about' id='about'><h2>专栏</h2><div class='columns'><p>%s</p></div></section>" % about))
    entries = []
    for i, w in enumerate(works):
        title = htmlmod.escape(w.get("title", "未命名作品"))
        caption = htmlmod.escape(w.get("caption", ""))
        cap = ("<p class='wcap'>%s</p>" % caption) if caption else ""
        bg = _work_bg_html(w) if job_mode else ""
        entries.append("<article class='entry rv' id='work-%d'><div class='entry-num'>%02d</div>"
                       "<div class='entry-media'>%s</div>"
                       "<div class='entry-text'><h3>%s</h3>%s%s</div></article>"
                       % (i + 1, i + 1, _work_media_html(w), title, cap, bg))
    secs.append(("works", "作品",
                 "<section class='works' id='works'><h2>作品</h2>%s</section>" % "\n".join(entries)))
    secs.extend(_job_extra_sections(works, job, pf, job_mode))
    ins = _inserts_section(inserts)
    if ins:
        secs.append(ins)
    if pf.get("showContact"):
        secs.append(("contact", "联系方式", _contact_section(job, job_mode, pf)))
    nav_items = [("home", "首页")] + [(i, t) for i, t, _ in secs]
    nav = nav_html(nav_items, brand)
    style = (NAV_CSS + EDGE_NAV_CSS +
        "*{box-sizing:border-box} body{margin:0;font-family:-apple-system,\"PingFang SC\",\"Microsoft YaHei\",sans-serif;color:" + css["text"] + ";background:" + css["page_bg"] + "}\n"
        + "h1,h2,h3{font-family:Georgia,'Songti SC',serif} .jobline{font-size:20px;font-weight:700;margin:0 0 12px} .rolechip{color:" + css["muted"] + ";margin-top:12px}\n"
        + ".masthead{max-width:1120px;margin:0 auto;padding:64px 20px 32px;border-bottom:3px solid " + css["text"] + "}\n"
        + ".issue{font-size:13px;letter-spacing:.12em;text-transform:uppercase;color:" + css["muted"] + ";border-top:1px solid #d1d5db;border-bottom:1px solid #d1d5db;padding:10px 0;margin-bottom:24px}\n"
        + ".masthead h1{margin:0 0 16px;font-size:clamp(56px,11vw,120px);line-height:1.02;letter-spacing:-.01em}\n"
        + ".masthead .standfirst{font-size:20px;color:" + css["muted"] + ";margin:0;max-width:640px}\n"
        + ".wrap{max-width:1120px;margin:0 auto;padding:28px 16px}\n"
        + ".columns{column-count:2;column-gap:32px} .columns p{margin-top:0}\n"
        + ".entry{display:grid;grid-template-columns:120px 1fr 1fr;gap:24px;align-items:start;padding:32px 0;border-bottom:1px solid #e5e7eb}\n"
        + ".entry-num{font-family:Georgia,serif;font-size:72px;line-height:1;color:transparent;-webkit-text-stroke:1.5px " + brand + ";font-weight:700}\n"
        + ".entry-media img,.entry-media video{width:100%;display:block;aspect-ratio:4/3;object-fit:cover;border-radius:4px}\n"
        + ".entry-media .placeholder{aspect-ratio:4/3;display:flex;align-items:center;justify-content:center;background:linear-gradient(135deg," + brand + ",#e5e7eb);font-size:16px;padding:16px;text-align:center;border-radius:4px}\n"
        + ".entry-text h3{margin:0 0 8px;font-size:26px} .entry-text .wcap{color:" + css["muted"] + ";font-size:14px;margin:0 0 8px}\n"
        + ".rv{opacity:0;transform:translateY(24px);transition:opacity .6s ease,transform .6s ease} .rv.in{opacity:1;transform:none}\n"
        + ".wbg{font-size:13px;color:" + css["muted"] + "} .bgrow{margin:4px 0} .bgrow span{font-weight:700;color:" + css["text"] + ";margin-right:6px}\n"
        + ".videolink{display:flex;gap:12px;align-items:center;justify-content:center;min-height:180px;background:#111827;color:#fff;text-decoration:none;font-size:16px;border-radius:4px}\n"
        + ".videolink .play{font-size:28px}\n"
        + ".inserts,.about,.awards,.contact,.making,.recommendations{margin-top:40px} .insert-list{display:grid;grid-template-columns:1fr 1fr;gap:12px}\n"
        + ".insert{background:" + css["surface"] + ";border-radius:12px;padding:16px} .insert img,.insert video{width:100%;border-radius:8px} .insert iframe{width:100%;height:360px;border:0;margin-top:12px}\n"
        + ".making-item{background:" + css["surface"] + ";border-radius:12px;padding:20px;margin-bottom:12px} .making-item img{max-width:100%;border-radius:8px;margin-top:12px}\n"
        + "blockquote{border-left:3px solid " + brand + ";margin:12px 0;padding:8px 16px;background:" + css["surface"] + ";border-radius:0 12px 12px 0}\n"
        + ".contact-info div{margin:6px 0} .contact-info a{color:" + brand + "}\n"
        + "form{background:" + css["surface"] + ";border-radius:16px;padding:24px;margin-top:16px} label{display:block;font-size:14px;margin:12px 0 4px}\n"
        + "input,select,textarea{width:100%;padding:12px;border:1px solid #d1d5db;border-radius:10px;font-size:16px}\n"
        + ".btn{display:inline-block;background:" + brand + ";color:#fff;border:0;border-radius:999px;padding:12px 28px;font-size:16px;cursor:pointer;text-decoration:none}\n"
        + ".ok{display:none;background:#dcfce7;color:#166534;border-radius:10px;padding:12px;margin-top:16px;text-align:center}\n"
        + ".muted{color:" + css["muted"] + "} footer{text-align:center;color:" + css["muted"] + ";font-size:13px;padding:24px}\n"
        + "@media(max-width:700px){.entry{grid-template-columns:64px 1fr} .entry-media{grid-column:2} .entry-text{grid-column:2} .entry-num{font-size:40px} .columns{column-count:1} .masthead h1{font-size:52px} .insert-list{grid-template-columns:1fr}}\n")
    js = CONTACT_JS + NAV_JS + REVEAL_JS + EDGE_NAV_JS
    body = masthead + "<div class='wrap'>" + "".join(h for _, _, h in secs) + "</div>"
    footer = attribution_footer("norris", version, len(works))
    return ("<!DOCTYPE html>\n<html lang=\"zh-CN\"><head><meta charset=\"utf-8\">\n"
            "<meta name=\"viewport\" content=\"width=device-width, initial-scale=1\">\n"
            "<title>" + htmlmod.escape(pf.get("title", "作品集")) + "</title>\n"
            "<style>" + style + "</style></head><body>\n" + nav + "\n" + edge_nav_html(works, brand) + "\n" + body + "\n" + footer
            + "\n<script>" + js + "</script></body></html>")


def render_lama_html(site, version=1):
    """Lama 获奖作品集风（版式灵感：Awwwards · Lama Lama，Site of the Month 2026-07 +
    Portfolio Honors 2026-06；只借鉴版式，未复制代码与素材）：
    (01)–(06) 索引编号、全幅封面、分类条、荣誉大字列表。求职模式完整保留。"""
    pf, job, job_mode, works, inserts = _split_portfolio_site(site)
    css = style_css(pf)
    brand = css["brand"]
    cover_media = _work_media_html(works[0]) if works else "<div class='placeholder'>%s</div>" % htmlmod.escape(pf.get("title", "作品集"))
    hero = ("<section class='lama-hero' id='home'><span class='tag'>%s · %s</span>%s"
            "<h1>%s</h1><p>%s</p>%s<div class='lama-cover'>%s</div></section>" % (
                htmlmod.escape(pf.get("type", "综合")), htmlmod.escape(pf.get("style", "极简")),
                _jobline_html(job, job_mode), htmlmod.escape(pf.get("title", "作品集")),
                htmlmod.escape(pf.get("tagline", "")), _rolechip_html(job, job_mode), cover_media))
    secs = []
    if pf.get("showAbout"):
        about = htmlmod.escape(pf.get("about") or "关于我：点击作品集设置填写介绍。")
        secs.append(("about", "关于我",
                     "<section class='about' id='about'><h2>关于我</h2><p>%s</p></section>" % about))
    cats = sorted({w.get("category", "") for w in works if w.get("category")})
    catbar = ""
    if cats:
        catbar = "<div class='catbar'>%s</div>" % "".join(
            "<span class='cat'>%s</span>" % htmlmod.escape(c) for c in cats)
    rows = []
    for i, w in enumerate(works):
        title = htmlmod.escape(w.get("title", "未命名作品"))
        caption = htmlmod.escape(w.get("caption", ""))
        cap = ("<p class='wcap'>%s</p>" % caption) if caption else ""
        bg = _work_bg_html(w) if job_mode else ""
        rows.append("<article class='lama-row rv' id='work-%d'><div class='lama-index'>(%02d)</div>"
                    "<div class='lama-media'>%s</div>"
                    "<div class='lama-text'><h3>%s</h3>%s%s</div></article>"
                    % (i + 1, i + 1, _work_media_html(w), title, cap, bg))
    secs.append(("works", "作品",
                 "<section class='works' id='works'><h2>作品</h2>%s%s</section>"
                 % (catbar, "\n".join(rows))))
    secs.extend(_job_extra_sections(works, job, pf, job_mode))
    ins = _inserts_section(inserts)
    if ins:
        secs.append(ins)
    if pf.get("showContact"):
        secs.append(("contact", "联系方式", _contact_section(job, job_mode, pf)))
    nav_items = [("home", "首页")] + [(i, t) for i, t, _ in secs]
    nav = nav_html(nav_items, brand)
    style = (NAV_CSS + EDGE_NAV_CSS +
        "*{box-sizing:border-box} body{margin:0;font-family:-apple-system,\"PingFang SC\",\"Microsoft YaHei\",sans-serif;color:" + css["text"] + ";background:" + css["page_bg"] + "}\n"
        + "h1,h2,h3{font-family:Georgia,'Songti SC',serif} .jobline{font-size:20px;font-weight:700;margin:0 0 12px} .rolechip{color:" + css["muted"] + ";margin-top:12px}\n"
        + ".lama-hero{max-width:1120px;margin:0 auto;padding:64px 20px 32px}\n"
        + ".lama-hero .tag{display:inline-block;background:" + brand + ";color:#fff;border-radius:999px;padding:4px 12px;font-size:13px;margin-bottom:16px}\n"
        + ".lama-hero h1{margin:0 0 12px;font-size:clamp(48px,9vw,88px);line-height:1.05} .lama-hero p{color:" + css["muted"] + ";margin:0;font-size:18px}\n"
        + ".lama-cover{margin-top:32px} .lama-cover img,.lama-cover video{width:100%;display:block;aspect-ratio:16/9;object-fit:cover;border-radius:16px}\n"
        + ".lama-cover .placeholder{aspect-ratio:16/9;display:flex;align-items:center;justify-content:center;background:linear-gradient(135deg," + brand + ",#e5e7eb);font-size:20px;border-radius:16px}\n"
        + ".lama-cover .videolink{min-height:320px;border-radius:16px}\n"
        + ".wrap{max-width:1120px;margin:0 auto;padding:28px 16px}\n"
        + ".catbar{display:flex;gap:8px;flex-wrap:wrap;margin-bottom:8px} .cat{border:1px solid #d1d5db;border-radius:999px;padding:6px 14px;font-size:14px}\n"
        + ".lama-row{display:grid;grid-template-columns:90px 1.1fr 1fr;gap:24px;align-items:start;padding:32px 0;border-bottom:1px solid #e5e7eb}\n"
        + ".lama-index{font-family:Georgia,serif;font-size:28px;font-weight:700;color:" + brand + "}\n"
        + ".lama-media img,.lama-media video{width:100%;display:block;aspect-ratio:4/3;object-fit:cover;border-radius:12px}\n"
        + ".lama-media .placeholder{aspect-ratio:4/3;display:flex;align-items:center;justify-content:center;background:linear-gradient(135deg," + brand + ",#e5e7eb);font-size:16px;padding:16px;text-align:center;border-radius:12px}\n"
        + ".lama-text h3{margin:0 0 8px;font-size:26px} .lama-text .wcap{color:" + css["muted"] + ";font-size:14px;margin:0 0 8px}\n"
        + ".rv{opacity:0;transform:translateY(24px);transition:opacity .6s ease,transform .6s ease} .rv.in{opacity:1;transform:none}\n"
        + ".wbg{font-size:13px;color:" + css["muted"] + "} .bgrow{margin:4px 0} .bgrow span{font-weight:700;color:" + css["text"] + ";margin-right:6px}\n"
        + ".videolink{display:flex;gap:12px;align-items:center;justify-content:center;min-height:180px;background:#111827;color:#fff;text-decoration:none;font-size:16px;border-radius:12px}\n"
        + ".videolink .play{font-size:28px}\n"
        + ".awards ul{list-style:none;padding:0} .awards li{font-family:Georgia,serif;font-size:24px;padding:14px 0;border-bottom:1px solid #e5e7eb}\n"
        + ".inserts,.about,.awards,.contact,.making,.recommendations{margin-top:40px} .insert-list{display:grid;grid-template-columns:1fr 1fr;gap:12px}\n"
        + ".insert{background:" + css["surface"] + ";border-radius:12px;padding:16px} .insert img,.insert video{width:100%;border-radius:8px} .insert iframe{width:100%;height:360px;border:0;margin-top:12px}\n"
        + ".making-item{background:" + css["surface"] + ";border-radius:12px;padding:20px;margin-bottom:12px} .making-item img{max-width:100%;border-radius:8px;margin-top:12px}\n"
        + "blockquote{border-left:3px solid " + brand + ";margin:12px 0;padding:8px 16px;background:" + css["surface"] + ";border-radius:0 12px 12px 0}\n"
        + ".contact-info div{margin:6px 0} .contact-info a{color:" + brand + "}\n"
        + "form{background:" + css["surface"] + ";border-radius:16px;padding:24px;margin-top:16px} label{display:block;font-size:14px;margin:12px 0 4px}\n"
        + "input,select,textarea{width:100%;padding:12px;border:1px solid #d1d5db;border-radius:10px;font-size:16px}\n"
        + ".btn{display:inline-block;background:" + brand + ";color:#fff;border:0;border-radius:999px;padding:12px 28px;font-size:16px;cursor:pointer;text-decoration:none}\n"
        + ".ok{display:none;background:#dcfce7;color:#166534;border-radius:10px;padding:12px;margin-top:16px;text-align:center}\n"
        + ".muted{color:" + css["muted"] + "} footer{text-align:center;color:" + css["muted"] + ";font-size:13px;padding:24px}\n"
        + "@media(max-width:700px){.lama-row{grid-template-columns:56px 1fr} .lama-media{grid-column:2} .lama-text{grid-column:2} .lama-hero h1{font-size:44px} .insert-list{grid-template-columns:1fr}}\n")
    js = CONTACT_JS + NAV_JS + REVEAL_JS + EDGE_NAV_JS
    body = hero + "<div class='wrap'>" + "".join(h for _, _, h in secs) + "</div>"
    footer = attribution_footer("lama", version, len(works))
    return ("<!DOCTYPE html>\n<html lang=\"zh-CN\"><head><meta charset=\"utf-8\">\n"
            "<meta name=\"viewport\" content=\"width=device-width, initial-scale=1\">\n"
            "<title>" + htmlmod.escape(pf.get("title", "作品集")) + "</title>\n"
            "<style>" + style + "</style></head><body>\n" + nav + "\n" + edge_nav_html(works, brand) + "\n" + body + "\n" + footer
            + "\n<script>" + js + "</script></body></html>")


def render_bulgari_html(site, version=1):
    """Bulgari 章节探索风（版式灵感：Awwwards · Bulgari Eclettica “Emerald Strata”，
    Site of the Day 2026；只借鉴版式，未复制代码与素材；原站可拖动探索与 WebGL
    未复刻，改用滚动视差 + 章节导航代替）：五章导航 + 右侧进度点、第一至五章
    编号、视差脚本。求职模式完整保留。"""
    pf, job, job_mode, works, inserts = _split_portfolio_site(site)
    css = style_css(pf)
    brand = css["brand"]
    chapters = works[:5]
    rest = works[5:]
    chap_secs = []
    for i, w in enumerate(chapters):
        title = htmlmod.escape(w.get("title", "未命名作品"))
        caption = htmlmod.escape(w.get("caption", ""))
        cap = ("<p class='wcap'>%s</p>" % caption) if caption else ""
        bg = _work_bg_html(w) if job_mode else ""
        chap_secs.append("<section class='chapter' id='work-%d'>"
                         "<div class='chapter-bg'>%s</div>"
                         "<div class='chapter-veil'></div>"
                         "<div class='chapter-text'><div class='chapter-no'>第%s章</div>"
                         "<h2>%s</h2>%s%s</div></section>"
                         % (i + 1, _work_media_html(w), CN_NUM[i], title, cap, bg))
    secs = []
    if pf.get("showAbout"):
        about = htmlmod.escape(pf.get("about") or "关于我：点击作品集设置填写介绍。")
        secs.append(("about", "关于我",
                     "<section class='about' id='about'><h2>关于我</h2><p>%s</p></section>" % about))
    if rest:
        cards = "\n".join(render_work(w, card_class(pf.get("workCard")), job_mode, anchor="work-%d" % (6 + j)) for j, w in enumerate(rest))
        secs.append(("more", "更多作品",
                     "<section class='more' id='more'><h2>更多作品</h2>"
                     "<div class='works-grid'>%s</div></section>" % cards))
    secs.extend(_job_extra_sections(works, job, pf, job_mode))
    ins = _inserts_section(inserts)
    if ins:
        secs.append(ins)
    if pf.get("showContact"):
        secs.append(("contact", "联系方式", _contact_section(job, job_mode, pf)))
    chap_nav = "".join("<a href='#work-%d'>第%s章</a>" % (i + 1, CN_NUM[i])
                       for i in range(len(chapters)))
    dots = "".join("<a href='#work-%d' aria-label='第%s章'></a>" % (i + 1, CN_NUM[i])
                   for i in range(len(chapters)))
    hero = ("<section class='bulgari-hero' id='home'><span class='tag'>%s · %s</span>%s"
            "<h1>%s</h1><p>%s</p>%s<nav class='chap-nav'>%s</nav></section>" % (
                htmlmod.escape(pf.get("type", "综合")), htmlmod.escape(pf.get("style", "极简")),
                _jobline_html(job, job_mode), htmlmod.escape(pf.get("title", "作品集")),
                htmlmod.escape(pf.get("tagline", "")), _rolechip_html(job, job_mode), chap_nav))
    nav_items = [("home", "首页")] + [("work-%d" % (i + 1), "第%s章" % CN_NUM[i])
                                      for i in range(len(chapters))] + [(i, t) for i, t, _ in secs]
    nav = nav_html(nav_items, brand)
    style = (NAV_CSS + EDGE_NAV_CSS +
        "*{box-sizing:border-box} body{margin:0;font-family:-apple-system,\"PingFang SC\",\"Microsoft YaHei\",sans-serif;color:" + css["text"] + ";background:" + css["page_bg"] + "}\n"
        + "h1,h2,h3{font-family:Georgia,'Songti SC',serif} .jobline{font-size:20px;font-weight:700;margin:0 0 12px} .rolechip{color:" + css["muted"] + ";margin-top:12px}\n"
        + ".bulgari-hero{padding:72px 20px 48px;text-align:center;background:linear-gradient(180deg,#0b3d2e,#0f5132);color:#fff}\n"
        + ".bulgari-hero .tag{display:inline-block;background:#d4af37;color:#0b3d2e;border-radius:999px;padding:4px 12px;font-size:13px;margin-bottom:16px}\n"
        + ".bulgari-hero h1{margin:0 0 12px;font-size:clamp(44px,8vw,84px)} .bulgari-hero p{color:rgba(255,255,255,.85);margin:0}\n"
        + ".chap-nav{display:flex;gap:8px;justify-content:center;flex-wrap:wrap;margin-top:28px}\n"
        + ".chap-nav a{color:#fff;border:1px solid rgba(255,255,255,.6);border-radius:999px;padding:8px 18px;text-decoration:none;font-size:14px}\n"
        + ".chap-nav a:hover{background:rgba(255,255,255,.15)}\n"
        + ".dots{position:fixed;left:18px;top:50%;transform:translateY(-50%);z-index:60;display:flex;flex-direction:column;gap:10px}\n"
        + ".dots a{width:12px;height:12px;border-radius:50%;border:2px solid " + brand + ";background:transparent}\n"
        + ".dots a.active{background:" + brand + "}\n"
        + ".chapter{position:relative;min-height:100vh;display:flex;align-items:flex-end;overflow:hidden;background:#111827}\n"
        + ".chapter-bg{position:absolute;inset:-80px 0} .chapter-bg img,.chapter-bg video{width:100%;height:100%;object-fit:cover;display:block}\n"
        + ".chapter-bg .placeholder{width:100%;height:100%;display:flex;align-items:center;justify-content:center;background:linear-gradient(135deg,#0b3d2e,#d4af37);color:#fff;font-size:22px}\n"
        + ".chapter-bg .videolink{min-height:100%;border-radius:0}\n"
        + ".chapter-veil{position:absolute;inset:0;background:linear-gradient(180deg,rgba(0,0,0,.1),rgba(0,0,0,.7))}\n"
        + ".chapter-text{position:relative;color:#fff;max-width:1120px;width:100%;margin:0 auto;padding:80px 20px 72px}\n"
        + ".chapter-no{font-size:14px;letter-spacing:.2em;color:#d4af37;margin-bottom:12px}\n"
        + ".chapter-text h2{margin:0 0 12px;font-size:clamp(36px,6vw,64px)} .chapter-text .wcap{color:rgba(255,255,255,.85);margin:0;font-size:17px}\n"
        + ".wrap{max-width:1120px;margin:0 auto;padding:28px 16px}\n"
        + ".works-grid{display:grid;grid-template-columns:repeat(3,1fr);gap:16px}\n"
        + ".work{background:" + css["surface"] + ";border-radius:" + css["radius"] + ";overflow:hidden;box-shadow:0 2px 12px rgba(0,0,0,.06)}\n"
        + ".work img,.work video{width:100%;display:block;aspect-ratio:4/3;object-fit:cover}\n"
        + ".work .placeholder{aspect-ratio:4/3;display:flex;align-items:center;justify-content:center;background:linear-gradient(135deg," + brand + ",#e5e7eb);font-size:18px;padding:20px;text-align:center}\n"
        + ".work .wtitle{padding:14px 16px 4px;font-weight:700} .work .wcap{padding:0 16px 14px;color:" + css["muted"] + ";font-size:14px}\n"
        + ".wbg{padding:0 16px 14px;font-size:13px;color:" + css["muted"] + "} .bgrow{margin:4px 0} .bgrow span{font-weight:700;color:" + css["text"] + ";margin-right:6px}\n"
        + ".card-borderless{box-shadow:none;background:transparent} .card-borderless img,.card-borderless video{border-radius:" + css["radius"] + "}\n"
        + ".card-polaroid{background:#fff;padding:10px 10px 0} .card-polaroid img,.card-polaroid video{border-radius:2px} .card-polaroid .wtitle{text-align:center;padding-bottom:16px}\n"
        + ".videolink{display:flex;gap:12px;align-items:center;justify-content:center;min-height:180px;background:#111827;color:#fff;text-decoration:none;font-size:16px}\n"
        + ".videolink .play{font-size:28px}\n"
        + ".inserts,.about,.awards,.contact,.making,.recommendations,.more{margin-top:40px} .insert-list{display:grid;grid-template-columns:1fr 1fr;gap:12px}\n"
        + ".insert{background:" + css["surface"] + ";border-radius:12px;padding:16px} .insert img,.insert video{width:100%;border-radius:8px} .insert iframe{width:100%;height:360px;border:0;margin-top:12px}\n"
        + ".making-item{background:" + css["surface"] + ";border-radius:12px;padding:20px;margin-bottom:12px} .making-item img{max-width:100%;border-radius:8px;margin-top:12px}\n"
        + "blockquote{border-left:3px solid " + brand + ";margin:12px 0;padding:8px 16px;background:" + css["surface"] + ";border-radius:0 12px 12px 0}\n"
        + ".contact-info div{margin:6px 0} .contact-info a{color:" + brand + "}\n"
        + "form{background:" + css["surface"] + ";border-radius:16px;padding:24px;margin-top:16px} label{display:block;font-size:14px;margin:12px 0 4px}\n"
        + "input,select,textarea{width:100%;padding:12px;border:1px solid #d1d5db;border-radius:10px;font-size:16px}\n"
        + ".btn{display:inline-block;background:" + brand + ";color:#fff;border:0;border-radius:999px;padding:12px 28px;font-size:16px;cursor:pointer;text-decoration:none}\n"
        + ".ok{display:none;background:#dcfce7;color:#166534;border-radius:10px;padding:12px;margin-top:16px;text-align:center}\n"
        + ".muted{color:" + css["muted"] + "} footer{text-align:center;color:" + css["muted"] + ";font-size:13px;padding:24px}\n"
        + "@media(max-width:700px){.works-grid{grid-template-columns:1fr} .insert-list{grid-template-columns:1fr} .bulgari-hero h1{font-size:44px} .dots{display:none}}\n")
    js = CONTACT_JS + NAV_JS + PARALLAX_JS + EDGE_NAV_JS
    body = hero + "".join(chap_secs) + "<nav class='dots'>%s</nav>" % dots + "<div class='wrap'>" + "".join(h for _, _, h in secs) + "</div>"
    footer = attribution_footer("bulgari", version, len(works))
    return ("<!DOCTYPE html>\n<html lang=\"zh-CN\"><head><meta charset=\"utf-8\">\n"
            "<meta name=\"viewport\" content=\"width=device-width, initial-scale=1\">\n"
            "<title>" + htmlmod.escape(pf.get("title", "作品集")) + "</title>\n"
            "<style>" + style + "</style></head><body>\n" + nav + "\n" + edge_nav_html(works, brand) + "\n" + body + "\n" + footer
            + "\n<script>" + js + "</script></body></html>")


# ---------------- 新增 10 套 Awwwards 模板（v11） ----------------
# 版式灵感来源见 TEMPLATE_ATTRIBUTION：只借鉴版式与动效思路，原创实现，
# 未复制原站代码、图片、品牌和文案。原站的 WebGL / 3D / 声音 / 可拖动探索
# 无法在单文件页面里复刻，各模板页脚与模板说明里写明了代替做法。

# 一句话生成时的提示语：每套模板一句话，写在网页版模板选择旁与 README 里，
# 告诉用户这套模板适合做什么、长什么样。
TEMPLATE_HINTS = {
    "santioni": "漫画叙事风：作品像一格格漫画一样往下讲，带格号与瓶身配色条。",
    "sleepwell": "平静编辑风：深夜蓝底、安静大字，适合睡眠、冥想与慢内容。",
    "renaissance": "文艺复兴画廊风：每件作品是一章，配一幅会缓缓移动的“油画”。",
    "mindmarket": "轻量研究风：干净快速的白底排版，数字与结论先行。",
    "landberg": "开发者作品集风：等宽字体、代码注释感的项目列表。",
    "parpeix": "艺术总监风：超大编号与色块画廊，作品一张比一张大。",
    "furuya": "动效字体风：标题逐字跳动、分类跑马灯、作品像一首首曲目。",
    "namma": "弹性工作室风：网格卡片带弹性悬停动效，工作室站首选。",
    "scout": "电影配置器风：宽银幕 Hero + SCENE 分镜，带规格选择与下单表单。",
    "bruno": "关卡地图风：作品是一关关的旅程，带一张关卡路线图。",
}

# 一句话 / 说话改版里识别新模板的关键词：短语或 slug。只在用户明确说
# “换成…模板”或一句话里带模板名时才触发，不抢普通词（如“睡眠”单独出现不触发）。
TEMPLATE_KEYWORDS = {
    "santioni": ("漫画叙事", "漫画模板", "santioni", "santioni spirits"),
    "sleepwell": ("睡眠指南", "sleepwell", "sleep well"),
    "renaissance": ("文艺复兴", "renaissance"),
    "mindmarket": ("轻量研究", "mindmarket"),
    "landberg": ("开发者作品集", "landberg"),
    "parpeix": ("艺术总监", "parpeix"),
    "furuya": ("动效字体", "furuya"),
    "namma": ("弹性工作室", "namma"),
    "scout": ("电影配置", "配置器", "scout"),
    "bruno": ("关卡地图", "bruno"),
}

NEW_TEMPLATE_KEYS = ("santioni", "sleepwell", "renaissance", "mindmarket", "landberg",
                     "parpeix", "furuya", "namma", "scout", "bruno")


def _new_work_label(key, i):
    """新模板每件作品前面的标签：漫画格 / 夜 / 章 / 研究编号 / 项目编号 /
    作品编号 / 曲目 / SCENE 分镜 / 关卡。"""
    if key == "santioni":
        return "第%d格" % (i + 1)
    if key == "sleepwell":
        return "第%d夜" % (i + 1)
    if key == "renaissance":
        _rn = ["壹", "贰", "叁", "肆", "伍"]
        return "第%s章" % _rn[i] if i < len(_rn) else "第%d章" % (i + 1)
    if key == "mindmarket":
        return "研究 %02d" % (i + 1)
    if key == "landberg":
        return "项目 %02d" % (i + 1)
    if key == "parpeix":
        return "作品 %02d" % (i + 1)
    if key == "furuya":
        return "曲目 %02d" % (i + 1)
    if key == "namma":
        return "项目 %02d" % (i + 1)
    if key == "scout":
        return "SCENE %02d" % (i + 1)
    if key == "bruno":
        return "第%d关" % (i + 1)
    return "%02d" % (i + 1)


def _new_base_css(css, brand):
    """10 套新模板共用的基础样式：作品卡、媒体、求职背景、插入、表单、页脚。
    各模板的 Hero 与作品排布样式另见 _NEW_TEMPLATE_CSS。"""
    return (
        "*{box-sizing:border-box} body{margin:0;font-family:-apple-system,\"PingFang SC\",\"Microsoft YaHei\",sans-serif;color:" + css["text"] + ";background:" + css["page_bg"] + "}\n"
        + "h1,h2,h3{font-family:Georgia,'Songti SC',serif} .jobline{font-size:20px;font-weight:700;margin:0 0 12px} .rolechip{color:" + css["muted"] + ";margin-top:12px}\n"
        + ".wrap{max-width:1120px;margin:0 auto;padding:28px 16px}\n"
        + ".work{background:" + css["surface"] + ";border-radius:" + css["radius"] + ";overflow:hidden;box-shadow:0 2px 12px rgba(0,0,0,.06)}\n"
        + ".work img,.work video{width:100%;display:block;aspect-ratio:4/3;object-fit:cover}\n"
        + ".work .placeholder{aspect-ratio:4/3;display:flex;align-items:center;justify-content:center;background:linear-gradient(135deg," + brand + ",#e5e7eb);font-size:18px;padding:20px;text-align:center}\n"
        + ".videolink{display:flex;gap:12px;align-items:center;justify-content:center;min-height:180px;background:#111827;color:#fff;text-decoration:none;font-size:16px;border-radius:12px}\n"
        + ".videolink .play{font-size:28px}\n"
        + ".wbg{padding:0 16px 14px;font-size:13px;color:" + css["muted"] + "} .bgrow{margin:4px 0} .bgrow span{font-weight:700;color:" + css["text"] + ";margin-right:6px}\n"
        + ".rv{opacity:0;transform:translateY(24px);transition:opacity .6s ease,transform .6s ease} .rv.in{opacity:1;transform:none}\n"
        + ".inserts,.about,.awards,.contact,.making,.recommendations{margin-top:40px} .insert-list{display:grid;grid-template-columns:1fr 1fr;gap:12px}\n"
        + ".insert{background:" + css["surface"] + ";border-radius:12px;padding:16px} .insert img,.insert video{width:100%;border-radius:8px} .insert iframe{width:100%;height:360px;border:0;margin-top:12px}\n"
        + ".making-item{background:" + css["surface"] + ";border-radius:12px;padding:20px;margin-bottom:12px} .making-item img{max-width:100%;border-radius:8px;margin-top:12px}\n"
        + "blockquote{border-left:3px solid " + brand + ";margin:12px 0;padding:8px 16px;background:" + css["surface"] + ";border-radius:0 12px 12px 0}\n"
        + ".contact-info div{margin:6px 0} .contact-info a{color:" + brand + "}\n"
        + "form{background:" + css["surface"] + ";border-radius:16px;padding:24px;margin-top:16px} label{display:block;font-size:14px;margin:12px 0 4px}\n"
        + "input,select,textarea{width:100%;padding:12px;border:1px solid #d1d5db;border-radius:10px;font-size:16px}\n"
        + ".btn{display:inline-block;background:" + brand + ";color:#fff;border:0;border-radius:999px;padding:12px 28px;font-size:16px;cursor:pointer;text-decoration:none}\n"
        + ".ok{display:none;background:#dcfce7;color:#166534;border-radius:10px;padding:12px;margin-top:16px;text-align:center}\n"
        + ".muted{color:" + css["muted"] + "} footer{text-align:center;color:" + css["muted"] + ";font-size:13px;padding:24px}\n"
        + "@media(max-width:700px){.insert-list{grid-template-columns:1fr}}\n")


# 每套新模板的专属样式（Hero + 作品排布 + 专属动效），品牌色用 {brand} 占位。
_NEW_TEMPLATE_CSS = {
    "santioni": (
        ".santioni-hero{background:#fdf6e3;padding:72px 20px 48px} .santioni-hero h1{font-size:clamp(44px,8vw,80px)} "
        ".santioni-theme{display:flex;gap:8px;align-items:center;margin-top:24px;font-size:14px} .santioni-theme i{width:28px;height:28px;border-radius:50%;display:inline-block;border:2px solid #fff;box-shadow:0 0 0 1px #d1d5db} "
        ".santioni-note{font-size:13px;color:#6b7280;margin-top:12px} "
        ".santioni-works{display:grid;grid-template-columns:1fr 1fr;gap:20px} .santioni-panel{border:3px solid #111827;border-radius:4px;background:#fff} "
        ".santioni-panel-no{font-family:Georgia,serif;font-size:26px;font-weight:700;background:#111827;color:#fff;display:inline-block;padding:4px 14px} "
        ".santioni-text{padding:16px} .santioni-text h3{margin:8px 0;font-size:24px} "
        "@media(max-width:700px){.santioni-works{grid-template-columns:1fr}}"),
    "sleepwell": (
        ".sleepwell-hero{background:#1e2a4a;color:#fff;text-align:center;padding:96px 20px 64px} .sleepwell-hero h1{font-size:clamp(40px,7vw,72px);color:#fff} .sleepwell-hero p{color:rgba(255,255,255,.8)} "
        ".sleepwell-moon{font-size:56px;animation:sleep-breathe 6s ease-in-out infinite} @keyframes sleep-breathe{0%,100%{opacity:.6;transform:translateY(0)}50%{opacity:1;transform:translateY(-8px)}} "
        ".sleepwell-note{font-size:14px;color:rgba(255,255,255,.7)} "
        ".sleepwell-works{display:grid;grid-template-columns:1fr;gap:20px;max-width:760px;margin:0 auto} .sleepwell-work{border-radius:20px} "
        ".sleepwell-label{font-family:Georgia,serif;font-size:15px;letter-spacing:.15em;color:{brand};padding:16px 20px 0} "
        ".sleepwell-text{padding:8px 20px 20px} .sleepwell-text h3{margin:8px 0;font-size:26px}"),
    "renaissance": (
        ".renaissance-hero{background:#f7ead7;text-align:center;padding:72px 20px 48px} .renaissance-hero h1{font-size:clamp(44px,8vw,80px)} "
        ".renaissance-note{font-size:13px;color:#6b7280;max-width:640px;margin:16px auto 0} "
        ".renaissance-works{display:grid;grid-template-columns:1fr;gap:32px} .renaissance-chapter{border-radius:4px} "
        ".renaissance-painting{overflow:hidden;border:8px solid #8b6f47;border-radius:4px} .renaissance-painting img,.renaissance-painting video{animation:ren-pan 18s ease-in-out infinite alternate} "
        "@keyframes ren-pan{from{transform:scale(1.05) translateX(-1%)}to{transform:scale(1.15) translateX(1%)}} "
        ".renaissance-no{font-family:Georgia,serif;letter-spacing:.25em;color:#8b6f47;font-size:14px;padding:16px 20px 0} "
        ".renaissance-text{padding:8px 20px 20px} .renaissance-text h3{margin:8px 0;font-size:28px}"),
    "mindmarket": (
        ".mindmarket-hero{background:#fff;border-bottom:1px solid #e5e7eb;padding:64px 20px 40px} .mindmarket-hero h1{font-size:clamp(40px,7vw,68px)} "
        ".mindmarket-stats{display:flex;gap:32px;margin-top:24px;flex-wrap:wrap} .mindmarket-stats .stat b{display:block;font-size:32px} .mindmarket-stats .stat span{color:#6b7280;font-size:14px} "
        ".mindmarket-works{display:grid;grid-template-columns:1fr;gap:16px} .mindmarket-work{display:grid;grid-template-columns:220px 1fr;gap:20px;align-items:start;padding:20px} "
        ".mindmarket-label{font-family:ui-monospace,Menlo,monospace;font-size:13px;color:{brand}} "
        ".mindmarket-text h3{margin:0 0 8px;font-size:24px} "
        "@media(max-width:700px){.mindmarket-work{grid-template-columns:1fr}}"),
    "landberg": (
        ".landberg-hero{background:#0d1117;color:#e6edf3;padding:72px 20px 48px} .landberg-hero h1{font-family:ui-monospace,Menlo,monospace;font-size:clamp(36px,6vw,64px);color:#e6edf3} .landberg-hero p{color:#8b949e} "
        ".landberg-works{display:grid;grid-template-columns:1fr;gap:16px} .landberg-work{font-family:ui-monospace,Menlo,monospace;background:#161b22;color:#e6edf3;border:1px solid #30363d;display:grid;grid-template-columns:200px 1fr;gap:20px;padding:20px} "
        ".landberg-label{color:#7ee787;font-size:13px;margin-bottom:8px} .landberg-text h3{margin:0 0 8px;font-size:20px;color:#e6edf3} .landberg-text .wcap{color:#8b949e} "
        "@media(max-width:700px){.landberg-work{grid-template-columns:1fr}}"),
    "parpeix": (
        ".parpeix-hero{padding:72px 20px 40px} .parpeix-hero h1{font-size:clamp(56px,10vw,110px);line-height:1} "
        ".parpeix-works{display:grid;grid-template-columns:1fr 1fr;gap:20px} .parpeix-work:nth-child(odd){background:{brand};color:#fff} .parpeix-work:nth-child(odd) .wcap{color:rgba(255,255,255,.85)} "
        ".parpeix-label{font-size:64px;font-weight:800;line-height:1;color:transparent;-webkit-text-stroke:1.5px {brand};padding:16px 20px 0} .parpeix-work:nth-child(odd) .parpeix-label{-webkit-text-stroke:1.5px #fff} "
        ".parpeix-text{padding:8px 20px 20px} .parpeix-text h3{margin:8px 0;font-size:26px} "
        "@media(max-width:700px){.parpeix-works{grid-template-columns:1fr}}"),
    "furuya": (
        ".furuya-hero{padding:72px 20px 40px;overflow:hidden} .furuya-hero h1{font-size:clamp(48px,9vw,96px);line-height:1.05} "
        ".kl{display:inline-block;animation:kl-bounce 1.2s ease-in-out infinite alternate} @keyframes kl-bounce{from{transform:translateY(0) rotate(0)}to{transform:translateY(-8px) rotate(-2deg)}} "
        ".furuya-marquee{overflow:hidden;white-space:nowrap;border-top:1px solid #e5e7eb;border-bottom:1px solid #e5e7eb;padding:10px 0;margin-top:24px} "
        ".furuya-marquee span{display:inline-block;padding-right:32px;animation:furuya-scroll 12s linear infinite} @keyframes furuya-scroll{from{transform:translateX(0)}to{transform:translateX(-50%)}} "
        ".furuya-works{display:grid;grid-template-columns:1fr;gap:12px} .furuya-track{display:grid;grid-template-columns:110px 1fr 1fr;gap:20px;align-items:center;padding:16px;border-bottom:1px solid #e5e7eb} "
        ".furuya-index{font-family:Georgia,serif;font-size:20px;font-weight:700;color:{brand}} .furuya-text h3{margin:0 0 8px;font-size:24px} "
        "@media(max-width:700px){.furuya-track{grid-template-columns:80px 1fr}}"),
    "namma": (
        ".namma-hero{padding:72px 20px 40px} .namma-hero h1{font-size:clamp(44px,8vw,80px)} "
        ".namma-works{display:grid;grid-template-columns:repeat(2,1fr);gap:20px} .namma-work{transition:transform .45s cubic-bezier(.34,1.56,.64,1),box-shadow .45s ease} "
        ".namma-work:hover{transform:translateY(-8px) scale(1.02) rotate(-.5deg);box-shadow:0 16px 32px rgba(0,0,0,.14)} "
        ".namma-label{font-size:13px;letter-spacing:.15em;color:{brand};padding:16px 20px 0} .namma-text{padding:8px 20px 20px} .namma-text h3{margin:8px 0;font-size:24px} "
        "@media(max-width:700px){.namma-works{grid-template-columns:1fr}}"),
    "scout": (
        ".scout-hero{position:relative;min-height:80vh;background:#0f172a;color:#fff;display:flex;align-items:flex-end;padding:80px 20px 56px} .scout-hero h1{font-size:clamp(44px,8vw,88px);color:#fff} .scout-hero p{color:rgba(255,255,255,.85)} .scout-hint{margin-top:24px;font-size:14px;color:rgba(255,255,255,.7)} "
        ".scout-works{display:grid;grid-template-columns:1fr;gap:32px} .scout-scene{border-radius:12px} .scout-scene img,.scout-scene video,.scout-scene .placeholder{aspect-ratio:16/9} "
        ".scout-scene-label{font-family:ui-monospace,Menlo,monospace;letter-spacing:.2em;color:{brand};padding:16px 20px 0;font-size:14px} "
        ".scout-text{padding:8px 20px 20px} .scout-text h3{margin:8px 0;font-size:28px} "
        ".scout-config{display:grid;grid-template-columns:repeat(2,1fr);gap:12px;margin-top:16px} .scout-spec{background:#fff;border:2px solid {brand};border-radius:12px;padding:20px;text-align:center} .scout-spec b{display:block;font-size:20px} .scout-spec span{font-size:28px;font-weight:800;color:{brand}} "
        "@media(max-width:700px){.scout-config{grid-template-columns:1fr}}"),
    "bruno": (
        ".bruno-hero{padding:72px 20px 48px;background:linear-gradient(180deg,#fef3c7,#fff)} .bruno-hero h1{font-size:clamp(44px,8vw,80px)} "
        ".bruno-map{display:flex;gap:8px;flex-wrap:wrap;margin-top:24px} .bruno-dot{border:2px solid {brand};border-radius:999px;padding:6px 14px;font-size:13px;background:#fff} "
        ".bruno-note{font-size:13px;color:#6b7280;margin-top:12px} "
        ".bruno-works{display:grid;grid-template-columns:1fr;gap:20px} .bruno-level{border-left:6px solid {brand};border-radius:8px} "
        ".bruno-level-no{font-family:Georgia,serif;font-size:22px;font-weight:700;color:{brand};padding:16px 20px 0} "
        ".bruno-text{padding:8px 20px 20px} .bruno-text h3{margin:8px 0;font-size:26px}"),
}


def render_new_awwwards_html(site, version=1, key="santioni"):
    """v11 新增 10 套 Awwwards 模板的通用渲染（只借鉴版式与动效思路，原创实现，
    未复制原站代码、图片、品牌和文案；原站 WebGL / 3D / 声音 / 可拖动探索
    未复刻，代替做法见各模板 Hero 注释与页脚）：
    Santioni 漫画格叙事 / Sleep Well 平静编辑 / Renaissance 文艺复兴画廊 /
    MindMarket 轻量研究 / Landberg 开发者作品集 / Parpeix 艺术总监 /
    Furuya 动效字体 / Namma 弹性工作室网格 / Scout 电影配置器 /
    Bruno 关卡地图旅程。求职模式、边缘项目导航、插入、联系/下单表单完整保留；
    Scout 模板在有真实价格时另出规格配置区（只用 pf["prices"] 里的真实价）。"""
    pf, job, job_mode, works, inserts = _split_portfolio_site(site)
    css = style_css(pf)
    brand = css["brand"]
    title_text = pf.get("title", "作品集")
    if key == "furuya":
        title = "".join("<span class='kl' style='animation-delay:%dms'>%s</span>" % (i * 70, htmlmod.escape(ch))
                        for i, ch in enumerate(title_text))
    else:
        title = htmlmod.escape(title_text)
    hero_extra = ""
    if key == "santioni":
        hero_extra = ("<div class='santioni-theme'><span>瓶身配色</span><i style='background:%s'></i><i style='background:#f5e6c8'></i><i style='background:#7fb069'></i></div>"
                      "<p class='santioni-note'>原站按瓶子换全站配色；单文件版用本站主色作瓶身配色，换色请说“换成绿色”。</p>" % brand)
    elif key == "sleepwell":
        hero_extra = "<div class='sleepwell-moon'>☾</div><p class='sleepwell-note'>睡个好觉，明天再看。</p>"
    elif key == "renaissance":
        hero_extra = "<p class='renaissance-note'>原站每章是一幅会动的油画；单文件版用缓慢平移缩放的画框代替 3D 油画。</p>"
    elif key == "mindmarket":
        counts = "".join("<div class='stat'><b>%d</b><span>%s</span></div>" % (n, label)
                         for label, n in _real_counts(works, job, pf, job_mode))
        hero_extra = "<div class='mindmarket-stats'>%s</div>" % counts
    elif key == "furuya":
        cats = sorted({w.get("category", "") for w in works if w.get("category")}) or [pf.get("type", "综合")]
        marq = " · ".join(cats)
        hero_extra = ("<div class='furuya-marquee'><span>%s</span><span>%s</span></div>"
                      % (htmlmod.escape(marq), htmlmod.escape(marq)))
    elif key == "scout":
        hero_extra = "<div class='scout-hint'>向下滚动，看分镜与配置器 ↓</div>"
    elif key == "bruno":
        dots = "".join("<a class='bruno-dot' href='#work-%d'>%s</a>" % (i + 1, _new_work_label(key, i))
                       for i in range(len(works)))
        hero_extra = ("<div class='bruno-map'>%s</div>"
                      "<p class='bruno-note'>原站是可驾驶的 3D 世界；单文件版改成一张关卡路线图，点一关跳到对应作品。</p>" % dots)
    hero = ("<section class='new-hero %s-hero' id='home'><span class='tag'>%s · %s</span>%s"
            "<h1>%s</h1><p>%s</p>%s%s</section>" % (
                key, htmlmod.escape(pf.get("type", "综合")), htmlmod.escape(pf.get("style", "极简")),
                _jobline_html(job, job_mode), title,
                htmlmod.escape(pf.get("tagline", "")), _rolechip_html(job, job_mode), hero_extra))
    secs = []
    if pf.get("showAbout"):
        about = htmlmod.escape(pf.get("about") or "关于我：点击作品集设置填写介绍。")
        secs.append(("about", "关于我",
                     "<section class='about' id='about'><h2>关于我</h2><p>%s</p></section>" % about))
    items = []
    for i, w in enumerate(works):
        t = htmlmod.escape(w.get("title", "未命名作品"))
        caption = htmlmod.escape(w.get("caption", ""))
        cap = ("<p class='wcap'>%s</p>" % caption) if caption else ""
        bg = _work_bg_html(w) if job_mode else ""
        label = _new_work_label(key, i)
        media = _work_media_html(w)
        if key == "furuya":
            items.append("<article class='work furuya-track rv' id='work-%d'><div class='furuya-index'>%s</div>"
                         "<div class='furuya-media'>%s</div>"
                         "<div class='furuya-text'><h3>%s</h3>%s%s</div></article>"
                         % (i + 1, label, media, t, cap, bg))
        elif key in ("landberg", "mindmarket"):
            items.append("<article class='work %s-work rv' id='work-%d'><div class='%s-media'>%s</div>"
                         "<div class='%s-text'><div class='%s-label'>%s</div><h3>%s</h3>%s%s</div></article>"
                         % (key, i + 1, key, media, key, key, label, t, cap, bg))
        else:
            items.append("<article class='work %s-%s rv' id='work-%d'><div class='%s-%s'>%s</div>"
                         "<div class='%s-media'>%s</div>"
                         "<div class='%s-text'><h3>%s</h3>%s%s</div></article>"
                         % (key, {"santioni": "panel", "sleepwell": "work", "renaissance": "chapter",
                                "parpeix": "work", "namma": "work", "scout": "scene",
                                "bruno": "level"}[key], i + 1,
                            key, {"santioni": "panel-no", "sleepwell": "label", "renaissance": "no",
                                  "parpeix": "label", "namma": "label", "scout": "scene-label",
                                  "bruno": "level-no"}[key], label,
                            key, media, key, t, cap, bg))
    secs.append(("works", "作品",
                 "<section class='works %s-works' id='works'><h2>作品</h2>%s</section>"
                 % (key, "\n".join(items))))
    if key == "scout" and pf.get("prices"):
        cards = "".join("<div class='scout-spec'><b>%s</b><span>¥%s</span><br>"
                        "<a class='btn' href='#contact'>选这个规格</a></div>"
                        % (htmlmod.escape(sp), pr) for sp, pr in pf["prices"])
        secs.append(("config", "配置器",
                     "<section class='config' id='config'><h2>配置器</h2>"
                     "<div class='scout-config'>%s</div>"
                     "<p class='muted'>价格来自本站真实规格，未另编价；原站 3D 车辆渲染未复刻，改用分镜与规格卡代替。</p></section>" % cards))
    secs.extend(_job_extra_sections(works, job, pf, job_mode))
    ins = _inserts_section(inserts)
    if ins:
        secs.append(ins)
    if pf.get("showContact"):
        secs.append(("contact", "联系方式", _contact_section(job, job_mode, pf)))
    nav_items = [("home", "首页")] + [(i, t) for i, t, _ in secs]
    nav = nav_html(nav_items, brand)
    style = (NAV_CSS + EDGE_NAV_CSS + _new_base_css(css, brand)
             + _NEW_TEMPLATE_CSS[key].replace("{brand}", brand))
    js = CONTACT_JS + NAV_JS + REVEAL_JS + EDGE_NAV_JS
    body = hero + "<div class='wrap'>" + "".join(h for _, _, h in secs) + "</div>"
    footer = attribution_footer(key, version, len(works))
    return ("<!DOCTYPE html>\n<html lang=\"zh-CN\"><head><meta charset=\"utf-8\">\n"
            "<meta name=\"viewport\" content=\"width=device-width, initial-scale=1\">\n"
            "<title>" + htmlmod.escape(title_text) + "</title>\n"
            "<style>" + style + "</style></head><body>\n" + nav + "\n" + edge_nav_html(works, brand) + "\n" + body + "\n" + footer
            + "\n<script>" + js + "</script></body></html>")


def set_template(slug, template):
    """切换已有站点的网站模板：standard 经典作品集 / resume 简历模板 /
    simplefolio 极简开发者风 / academic 学术 CV 风 / bootstrap-resume 侧边栏简历风 /
    three-col 三列作品集画廊风 / vast 全屏影像风 / norris 杂志编辑风 /
    lama 获奖作品集风 / bulgari 章节探索风 / v11 新增 10 套：
    santioni 漫画叙事风 / sleepwell 平静编辑风 / renaissance 文艺复兴画廊风 /
    mindmarket 轻量研究风 / landberg 开发者作品集风 / parpeix 艺术总监风 /
    furuya 动效字体风 / namma 弹性工作室风 / scout 电影配置器风 / bruno 关卡地图风。
    切到简历模板时缺失的使命、价值观、动态按类型补缺省文案；作品、插入、求职资料原样保留。"""
    if template not in DESIGN_TEMPLATES:
        raise ValueError("模板只能是 %s。" % " / ".join(DESIGN_TEMPLATES))
    meta = load_meta(slug)
    if meta.get("kind") != "portfolio":
        raise ValueError("只有作品集站点能切换网站模板。")
    pf = meta.setdefault("portfolio", {})
    pf["designTemplate"] = template
    if template == "resume":
        resume_defaults_fill(pf)
    html = render_site(meta, len(meta["versions"]) + 1)
    n, _ = save_version(slug, html, meta.get("prompt", ""), "切换模板：%s" % DESIGN_TEMPLATES[template],
                        {"kind": "portfolio", "portfolio": pf,
                         "works": meta.get("works", []), "inserts": meta.get("inserts", []), "job": meta.get("job")})
    return n, ["已切换到%s" % DESIGN_TEMPLATES[template]]


def render_html(plan, version=1):
    cards = "\n".join(
        """<div class="card"><div class="spec">%s</div>
        <div class="price" data-spec="%s">¥%s</div>
        <button class="btn ghost" onclick="pick('%s')">选这个规格</button></div>"""
        % (htmlmod.escape(spec), htmlmod.escape(spec), price, htmlmod.escape(spec))
        for spec, price in plan["prices"]
    )
    options = "\n".join(
        '<option value="%s">%s ¥%s</option>' % (htmlmod.escape(spec), htmlmod.escape(spec), price)
        for spec, price in plan["prices"]
    )
    points = "\n".join('<div class="point">✓ %s</div>' % p for p in plan["points"])
    return """<!DOCTYPE html>
<html lang="zh-CN"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>%s</title>
<style>
:root{--brand:%s;--bg:%s;--dark:%s}
*{box-sizing:border-box} body{margin:0;font-family:-apple-system,"PingFang SC","Microsoft YaHei",sans-serif;color:#1f2937;background:var(--bg)}
.hero{background:var(--brand);color:#fff;padding:56px 20px;text-align:center}
.hero h1{margin:0 0 12px;font-size:32px} .hero p{opacity:.92;margin:0 0 24px}
.btn{display:inline-block;background:var(--brand);color:#fff;border:0;border-radius:999px;padding:12px 28px;font-size:16px;cursor:pointer;text-decoration:none}
.btn.ghost{background:#fff;color:var(--brand);border:2px solid var(--brand)}
.wrap{max-width:720px;margin:0 auto;padding:28px 16px}
.points{display:grid;grid-template-columns:repeat(3,1fr);gap:12px;margin-bottom:28px}
.point{background:#fff;border-radius:12px;padding:16px;text-align:center;font-size:14px}
.cards{display:grid;grid-template-columns:1fr 1fr;gap:12px;margin-bottom:28px}
.card{background:#fff;border-radius:16px;padding:24px;text-align:center;box-shadow:0 2px 12px rgba(0,0,0,.06)}
.spec{font-size:18px;font-weight:700} .price{font-size:30px;color:var(--brand);font-weight:800;margin:10px 0 16px}
form{background:#fff;border-radius:16px;padding:24px;box-shadow:0 2px 12px rgba(0,0,0,.06)}
form h2{margin:0 0 16px;font-size:20px} label{display:block;font-size:14px;margin:12px 0 4px}
input,select,textarea{width:100%%;padding:12px;border:1px solid #d1d5db;border-radius:10px;font-size:16px}
.ok{display:none;background:#dcfce7;color:#166534;border-radius:10px;padding:12px;margin-top:16px;text-align:center}
footer{text-align:center;color:#6b7280;font-size:13px;padding:24px}
@media(max-width:560px){.points,.cards{grid-template-columns:1fr}}
</style></head><body>
<section class="hero"><h1>%s</h1><p>%s</p>
<a class="btn" href="#order" style="background:#fff;color:var(--brand)">立即下单</a></section>
<div class="wrap"><div class="points">%s</div>
<div class="cards">%s</div>
<form id="order"><h2>收货信息</h2>
<label>姓名</label><input name="name" required placeholder="收货人姓名">
<label>电话</label><input name="phone" required placeholder="11 位手机号">
<label>收货地址</label><textarea name="address" required rows="2" placeholder="省市区 + 详细地址"></textarea>
<label>规格</label><select name="spec">%s</select>
<label>数量</label><input name="qty" type="number" value="1" min="1">
<button class="btn" style="width:100%%;margin-top:20px" type="submit">提交订单</button>
<div class="ok" id="ok">提交成功！我们会尽快联系你发货。</div></form></div>
<footer>一键建站Agent 生成 · 第 %d 版</footer>
<script>
function pick(s){document.querySelector('select[name=spec]').value=s;document.getElementById('order').scrollIntoView({behavior:'smooth'})}
document.getElementById('order').addEventListener('submit', async e => {
  e.preventDefault();
  const d = Object.fromEntries(new FormData(e.target).entries());
  try { await fetch('/api/order', {method:'POST', headers:{'Content-Type':'application/json'}, body: JSON.stringify({site: location.pathname, ...d})}); } catch(_){
    const all = JSON.parse(localStorage.getItem('orders') || '[]'); all.push(d); localStorage.setItem('orders', JSON.stringify(all));
  }
  document.getElementById('ok').style.display = 'block'; e.target.reset();
});
</script></body></html>""" % (
        htmlmod.escape(plan['title']), plan['brand'], plan['bg'], plan['dark'],
        htmlmod.escape(plan['title']), htmlmod.escape(plan['tagline']),
        points, cards, options, version,
    )


def call_llm(system, user):
    """可选：有 OPENAI_API_KEY 时走兼容接口，否则返回 None。"""
    key = os.environ.get("OPENAI_API_KEY")
    if not key:
        return None
    url = os.environ.get("OPENAI_BASE_URL", "https://api.openai.com/v1").rstrip("/") + "/chat/completions"
    body = json.dumps({"model": os.environ.get("OPENAI_MODEL", "gpt-4o-mini"),
                       "messages": [{"role": "system", "content": system},
                                    {"role": "user", "content": user}],
                       "temperature": 0.3}).encode()
    req = urllib.request.Request(url, data=body,
                                 headers={"Authorization": "Bearer " + key, "Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(req, timeout=120) as r:
            return json.loads(r.read())["choices"][0]["message"]["content"]
    except Exception:
        return None


def llm_titles(filenames, note=""):
    """有 Key 时请大模型按文件名+说明给作品起名；失败返回 None 走规则起名。"""
    if not filenames:
        return None
    out = call_llm("你给作品起名，每行一个标题，只返回标题，不要编号和解释。",
                   "说明：%s\n文件：%s" % (note or "", "\n".join(filenames)))
    if not out:
        return None
    titles = [t.strip("0123456789.、 ") for t in out.strip().splitlines() if t.strip()]
    return titles or None


def apply_revise(html, instruction):
    """商家站定点改版：只改提到的地方，其余原样保留。无 Key 时走规则，有 Key 时走大模型。"""
    notes = []
    llm = call_llm("你是一个网页编辑，只按用户要求修改给定的 HTML，其他内容一字不动，只返回完整 HTML。",
                   "修改要求：%s\n\n%s" % (instruction, html))
    if llm and "</html>" in llm:
        return llm, ["已用大模型按要求改版"]
    for key, (brand, bg, dark) in PALETTES.items():
        if key in instruction and "色" in instruction:
            html = re.sub(r"--brand:#[0-9a-fA-F]{6}", "--brand:" + brand, html)
            html = re.sub(r"--bg:#[0-9a-fA-F]{6}", "--bg:" + bg, html)
            html = re.sub(r"--dark:#[0-9a-fA-F]{6}", "--dark:" + dark, html)
            notes.append("配色已换成%s色" % key)
    m = re.search(r"把(.+?)改成(.+)", instruction)
    if m and len(m.group(1)) <= 12 and len(m.group(2)) <= 12:
        old, new = m.group(1).strip(), m.group(2).strip()
        if old in ("标题", "题目", "名字", "产品名", "店名"):
            html = re.sub(r"<title>[^<]*</title>", "<title>%s · 新鲜直达</title>" % htmlmod.escape(new), html)
            html = re.sub(r"<h1>[^<]*</h1>", "<h1>%s · 新鲜直达</h1>" % htmlmod.escape(new), html)
            notes.append("标题已改成“%s”" % new)
        elif old in html:
            html = html.replace(old, new)
            notes.append("已把“%s”改成“%s”" % (old, new))
    if "按钮" in instruction and "大" in instruction:
        html = html.replace("padding:12px 28px", "padding:16px 36px").replace(
            "font-size:16px;cursor:pointer", "font-size:18px;cursor:pointer")
        notes.append("按钮已改大")
    m = re.search(r"(\d+)\s*斤.*?改成\s*(\d+)", instruction)
    if m:
        spec = "%s斤装" % m.group(1)
        html = re.sub(r'(data-spec="%s">¥)\d+' % re.escape(spec), r"\g<1>" + m.group(2), html)
        html = re.sub(r'(%s ¥)\d+' % re.escape(spec), r"\g<1>" + m.group(2), html)
        notes.append("%s价格已改成 ¥%s" % (spec, m.group(2)))
    if not notes:
        notes.append("没找到可改的地方：请说具体一点，如“换成绿色”“把标题改成XX”“按钮改大”")
    return html, notes


def apply_portfolio_revise(site, instruction):
    """作品集改版：在 meta 结构上改，再整体重渲染，图片/插入内容不会丢。"""
    pf = site.setdefault("portfolio", {})
    notes = []
    # 配色
    for key in PALETTES:
        if key in instruction and "色" in instruction:
            brand, bg, dark = PALETTES[key]
            pf["color"] = key
            pf["brand"], pf["bg"], pf["dark"] = brand, bg, dark
            notes.append("配色已换成%s色" % key)
    # 类型 / 风格 / 版式
    for opt in PORTFOLIO_TYPES:
        if opt in instruction:
            pf["type"] = opt
            notes.append("类型已改成%s" % opt)
    for opt in PORTFOLIO_STYLES:
        if opt in instruction:
            pf["style"] = opt
            notes.append("风格已改成%s" % opt)
    for opt in PORTFOLIO_LAYOUTS:
        if opt in instruction:
            pf["layout"] = opt
            notes.append("版式已改成%s" % opt)
    # 网站模板切换：“换成简历模板” / “换成经典模板” / 4 套新模板
    low = instruction.lower()
    if "全屏影像" in instruction or "vast" in low:
        pf["designTemplate"] = "vast"
        notes.append("网站模板已换成 Vast 全屏影像风")
    elif "杂志编辑" in instruction or "norris" in low:
        pf["designTemplate"] = "norris"
        notes.append("网站模板已换成 Norris 杂志编辑风")
    elif "获奖作品集" in instruction or "lama" in low:
        pf["designTemplate"] = "lama"
        notes.append("网站模板已换成 Lama 获奖作品集风")
    elif "章节探索" in instruction or "宝格丽" in instruction or "bulgari" in low:
        pf["designTemplate"] = "bulgari"
        notes.append("网站模板已换成 Bulgari 章节探索风")
    elif "漫画叙事" in instruction or "santioni" in low:
        pf["designTemplate"] = "santioni"
        notes.append("网站模板已换成 Santioni 漫画叙事风")
    elif "睡眠指南" in instruction or "sleepwell" in low:
        pf["designTemplate"] = "sleepwell"
        notes.append("网站模板已换成 Sleep Well 平静编辑风")
    elif "文艺复兴" in instruction or "renaissance" in low:
        pf["designTemplate"] = "renaissance"
        notes.append("网站模板已换成 Renaissance 文艺复兴画廊风")
    elif "轻量研究" in instruction or "mindmarket" in low:
        pf["designTemplate"] = "mindmarket"
        notes.append("网站模板已换成 MindMarket 轻量研究风")
    elif "开发者作品集" in instruction or "landberg" in low:
        pf["designTemplate"] = "landberg"
        notes.append("网站模板已换成 Landberg 开发者作品集风")
    elif "艺术总监" in instruction or "parpeix" in low:
        pf["designTemplate"] = "parpeix"
        notes.append("网站模板已换成 Parpeix 艺术总监风")
    elif "动效字体" in instruction or "furuya" in low:
        pf["designTemplate"] = "furuya"
        notes.append("网站模板已换成 Furuya 动效字体风")
    elif "弹性工作室" in instruction or "namma" in low:
        pf["designTemplate"] = "namma"
        notes.append("网站模板已换成 Namma 弹性工作室风")
    elif "电影配置" in instruction or "配置器" in instruction or "scout" in low:
        pf["designTemplate"] = "scout"
        notes.append("网站模板已换成 Scout 电影配置器风")
    elif "关卡地图" in instruction or "bruno" in low:
        pf["designTemplate"] = "bruno"
        notes.append("网站模板已换成 Bruno 关卡地图风")
    elif "极简模板" in instruction or "simplefolio" in low:
        pf["designTemplate"] = "simplefolio"
        notes.append("网站模板已换成 Simplefolio · 极简开发者风")
    elif "学术模板" in instruction or "academic" in low:
        pf["designTemplate"] = "academic"
        notes.append("网站模板已换成 Academic · 学术 CV 风")
    elif "侧边栏简历" in instruction or "bootstrap" in low:
        pf["designTemplate"] = "bootstrap-resume"
        notes.append("网站模板已换成 Bootstrap Resume · 侧边栏简历风")
    elif "三列作品集" in instruction or "三列模板" in instruction or "three-col" in low or "三列" in instruction:
        pf["designTemplate"] = "three-col"
        notes.append("网站模板已换成三列作品集画廊风")
    elif "简历模板" in instruction or "resume" in low:
        pf["designTemplate"] = "resume"
        resume_defaults_fill(pf)
        notes.append("网站模板已换成简历模板 · 冰蓝宣言风")
    elif "经典模板" in instruction or "标准模板" in instruction:
        pf["designTemplate"] = "standard"
        notes.append("网站模板已换成经典作品集模板")
    if "左对齐" in instruction or "标题靠左" in instruction:
        pf["heroAlign"] = "left"
        notes.append("头图标题已改成左对齐")
    if "居中" in instruction:
        pf["heroAlign"] = "center"
        notes.append("头图标题已改成居中")
    if "衬线" in instruction:
        pf["headingFont"] = "serif"
        notes.append("标题字体已改成衬线")
    if "无衬线" in instruction:
        pf["headingFont"] = "sans"
        notes.append("标题字体已改成无衬线")
    for name, val in (("拍立得", "polaroid"), ("无边框", "borderless"), ("圆角", "rounded")):
        if name in instruction:
            pf["workCard"] = val
            notes.append("作品卡片已改成%s" % name)
    m = re.search(r"把(.+?)改成(.+)", instruction)
    if m and len(m.group(1)) <= 12 and len(m.group(2)) <= 12:
        old, new = m.group(1).strip(), m.group(2).strip()
        if old in ("标题", "题目", "名字", "作品集名"):
            pf["title"] = new
            notes.append("标题已改成“%s”" % new)
        elif old in ("关于我", "介绍"):
            pf["about"] = new
            notes.append("关于我已更新")
    if not notes:
        notes.append("没找到可改的地方：请说具体一点，如“换成绿色”“版式改成时间线”“标题改成XX”")
    return notes


# ---------------- 站点 / 版本 ----------------

def site_dir(slug):
    d = SITES / slug
    d.mkdir(parents=True, exist_ok=True)
    return d


def meta_path(slug):
    return site_dir(slug) / "meta.json"


def load_meta(slug):
    p = meta_path(slug)
    if not p.exists():
        return {"slug": slug, "kind": "merchant", "versions": [], "works": [], "inserts": []}
    try:
        meta = json.loads(p.read_text(encoding="utf-8"))
    except Exception:
        meta = {"slug": slug, "kind": "merchant", "versions": []}
    meta.setdefault("versions", [])
    meta.setdefault("works", [])
    meta.setdefault("inserts", [])
    meta.setdefault("kind", "merchant")
    meta.setdefault("settings", default_settings())
    meta.setdefault("visits", {"total": 0, "days": {}})
    meta.setdefault("deployments", [])
    return meta


def save_meta(slug, meta):
    meta_path(slug).write_text(json.dumps(meta, ensure_ascii=False, indent=2), encoding="utf-8")


def save_version(slug, html, prompt, note, extra=None):
    meta = load_meta(slug)
    if extra:
        for k, v in extra.items():
            meta[k] = v
    n = len(meta["versions"]) + 1
    (site_dir(slug) / ("v%d.html" % n)).write_text(html, encoding="utf-8")
    (site_dir(slug) / "index.html").write_text(html, encoding="utf-8")
    meta.setdefault("prompt", prompt)
    meta["versions"].append({"n": n, "file": "v%d.html" % n, "note": note,
                             "time": datetime.now().isoformat(timespec="seconds")})
    save_meta(slug, meta)
    return n, meta


def render_site(meta, version):
    """渲染站点完整 HTML；v10 起统一套用发布后管理设置（SEO / 统计脚本 / 访问回传）。"""
    html = _render_site_inner(meta, version)
    return apply_site_settings(html, meta)


def _render_site_inner(meta, version):
    if meta.get("kind") == "portfolio":
        pf = meta.get("portfolio") or {}
        template = pf.get("designTemplate", "standard")
        if template == "resume":
            return render_resume_html(meta, version)
        if template == "simplefolio":
            return render_simplefolio_html(meta, version)
        if template == "academic":
            return render_academic_html(meta, version)
        if template == "bootstrap-resume":
            return render_bootstrap_resume_html(meta, version)
        if template == "three-col":
            return render_three_col_html(meta, version)
        if template == "vast":
            return render_vast_html(meta, version)
        if template == "norris":
            return render_norris_html(meta, version)
        if template == "lama":
            return render_lama_html(meta, version)
        if template == "bulgari":
            return render_bulgari_html(meta, version)
        if template in NEW_TEMPLATE_KEYS:
            return render_new_awwwards_html(meta, version, template)
        return render_portfolio_html(meta, version)
    plan = parse_prompt(meta.get("prompt", ""))
    return decorate_merchant_html(render_html(plan, version), plan["brand"])


def generate(prompt):
    plan = parse_prompt(prompt)
    llm = call_llm("你是一个建站助手。按用户需求返回一个完整的单文件 HTML 落地页，"
                   "含标题、卖点、商品规格卡片和收货表单（姓名/电话/地址/规格），只返回 HTML。",
                   "需求：%s\n商品：%s，规格价格：%s" % (prompt, plan['product'], plan['prices']))
    html = llm if (llm and "</html>" in llm and "<form" in llm) else render_html(plan, 1)
    html = decorate_merchant_html(html, plan["brand"])
    slug = plan["product"]
    n, _ = save_version(slug, html, prompt, "首次生成", {"kind": "merchant"})
    return slug, n, plan


def generate_portfolio(prompt="", ptype=None, style=None, layout=None, color=None,
                       title=None, note="", options=None, job=None, design_template=None):
    pf = portfolio_defaults(prompt, ptype, style, layout, color, title, note,
                            design_template=design_template)
    if options:
        for k, v in options.items():
            if k in pf:
                pf[k] = v
        if options.get("designTemplate") in DESIGN_TEMPLATES:
            pf["designTemplate"] = options["designTemplate"]
            if pf["designTemplate"] == "resume":
                resume_defaults_fill(pf, note)
    slug = slugify(pf["title"] or prompt or "作品集")
    base_slug, i = slug, 2
    while meta_path(slug).exists() and load_meta(slug).get("kind") == "portfolio":
        slug = "%s-%d" % (base_slug, i)
        i += 1
    resume_path = None
    resume_name = None
    if job:
        job = dict(job)
        job["jobMode"] = True
        job.setdefault("awards", [])
        job.setdefault("recommendations", [])
        resume_path = job.pop("resumePath", None)
        resume_name = job.pop("resumeName", None)
        if not job.get("headline"):
            role = job.get("role", "")
            job["headline"] = ("%s · 专注%s创作" % (role, pf["type"])) if role else ("%s创作者 · 用作品说话" % pf["type"])
        works = sample_works_job(pf["type"], job.get("role", ""))
    else:
        job = {}
        works = sample_works(pf["type"], note)
    meta = {"slug": slug, "kind": "portfolio", "prompt": prompt or pf["title"],
            "portfolio": pf, "works": works, "inserts": [], "versions": [], "job": job}
    save_meta(slug, meta)
    if resume_path:
        rel, name = copy_to_assets(slug, resume_path)
        job["resume"] = rel
        job["resumeName"] = resume_name or name
        meta["job"] = job
        save_meta(slug, meta)
    html = render_site(meta, 1)
    n, meta = save_version(slug, html, prompt or pf["title"], "首次生成",
                           {"kind": "portfolio", "portfolio": pf, "works": works,
                            "inserts": [], "job": job})
    return slug, n, pf, works



# ---------------- 真实示例站（v9） ----------------
# 3 个一键生成的真实示例站，全部用真实内容，不编价格、数字、联系方式和图片：
# 橙子（Lama）：真实价格 10斤59 / 20斤99 + 真实下单表单；
# 花店（三列）：没有任何核实过的花价，不挂价，只写“价格咨询”，文案写明按花材确认；
# 吴鸿作品集（Norris，求职模式）：6 件账号成果只写 2026-12-05 从用户分享里核实过的数字，
# 9 件视觉作品用用户海边片 v9 的真实镜头截图（随仓库放在 examples/assets/ 里），
# 联系方式全部留空，不编电话/邮箱/微信。
# 示例站的图片源文件在 examples/assets/ 里随仓库走，--example 在任何一台机器上都能生成；
# 生成时拷进 sites/<站点>/assets/，导出 zip 里一起带走。

EXAMPLE_SEASIDE_SHOTS = [
    # (assets 文件名, 标题, 说明)：海边度假短片 v9 的 9 个真实镜头
    ("shot-01.jpg", "海湾推镜", "海边度假短片 · 第 1 镜：海湾推镜"),
    ("shot-02.jpg", "白色躺椅", "海边度假短片 · 第 2 镜：白色躺椅"),
    ("shot-03.jpg", "沙滩坐姿", "海边度假短片 · 第 3 镜：沙滩坐姿"),
    ("shot-04.jpg", "面部特写", "海边度假短片 · 第 4 镜：面部特写"),
    ("shot-05.jpg", "白色栏杆", "海边度假短片 · 第 5 镜：白色栏杆"),
    ("shot-06.jpg", "海面漂浮", "海边度假短片 · 第 6 镜：海面漂浮"),
    ("shot-07.jpg", "海边笑声", "海边度假短片 · 第 7 镜：海边笑声"),
    ("shot-08.jpg", "红色泳衣", "海边度假短片 · 第 8 镜：红色泳衣"),
    ("shot-09.jpg", "浅滩赤脚", "海边度假短片 · 第 9 镜：浅滩赤脚"),
]

EXAMPLES = {
    "橙子": {"slug": "橙子", "title": "橙子", "template": "lama",
             "desc": "橙子商家站 · Lama 模板 · 真实价格 10斤59 / 20斤99 · 真实下单表单"},
    "花店": {"slug": "花店", "title": "花店", "template": "three-col",
             "desc": "花店商家站 · 三列模板 · 不挂价，价格咨询 · 真实预订表单"},
    "作品集": {"slug": "吴鸿作品集", "title": "吴鸿作品集", "template": "norris",
               "desc": "吴鸿作品集求职站 · Norris 模板 · 求职模式 · 15 件作品"},
}
EXAMPLE_ALIASES = {"吴鸿作品集": "作品集"}


def example_list():
    """3 个真实示例站的清单（命令行 --list-examples 与网页版共用）。"""
    return [{"key": k, "slug": v["slug"], "title": v["title"], "template": v["template"],
             "templateName": DESIGN_TEMPLATES[v["template"]], "desc": v["desc"]}
            for k, v in EXAMPLES.items()]


def _example_work(i, title, caption, category, kind="image", src="", featured=False,
                  bg=None, making=""):
    w = {"id": "w%d" % i, "title": title, "kind": kind, "src": src, "url": "",
         "caption": caption, "category": category, "featured": bool(featured)}
    if bg:
        w.update(bg)
    if making:
        w["making"] = making
    return w


def _account_bg(role, problem, contribution, result):
    """账号成果作品的背景六项：只写核实过的数字，工具与周期写通用描述，不编数据。"""
    return {"role": role, "problem": problem, "contribution": contribution,
            "result": result, "tools": "账号后台与数据看板", "duration": "按项目排期"}


def _seaside_bg(title):
    """海边镜头作品的背景六项：每镜 10 秒、24fps 是实测过的成片参数。"""
    return {"role": "出镜 / 拍摄", "problem": "拍一段海边度假短片（%s）。" % title,
            "contribution": "出镜、拍摄与剪辑。", "result": "成片每镜 10 秒，24fps。",
            "tools": "相机、剪辑工具", "duration": "按拍摄排期"}


def _example_orange_meta():
    pf = portfolio_defaults("橙子", "综合", "极简", "大图网格", "橙",
                            title="橙子", note="新鲜橙子 · 产地直发",
                            design_template="lama")
    pf["tagline"] = "新鲜橙子 · 产地直发 · 10斤59，20斤99"
    pf["about"] = "新鲜橙子，产地直发，坏果包赔。"
    pf["orderForm"] = True
    pf["prices"] = [("10斤装", 59), ("20斤装", 99)]
    works = [
        _example_work(1, "10斤装", "10斤装 · ¥59", "橙子"),
        _example_work(2, "20斤装", "20斤装 · ¥99", "橙子"),
    ]
    return {"slug": "橙子", "kind": "portfolio", "prompt": "橙子商家站示例站",
            "portfolio": pf, "works": works, "inserts": [], "versions": [],
            "job": {}, "exampleKey": "橙子"}


def _example_flower_meta():
    pf = portfolio_defaults("花店", "综合", "极简", "大图网格", "粉",
                            title="花店", note="花价按花材确认 · 请先咨询",
                            design_template="three-col")
    pf["tagline"] = "花价按花材确认 · 请先咨询"
    pf["about"] = "鲜花按花材与数量确认价格，下单前请先咨询。"
    pf["orderForm"] = True
    pf["prices"] = []
    works = [
        _example_work(1, "日常鲜花", "价格咨询 · 按花材确认", "鲜花"),
        _example_work(2, "节日花礼", "价格咨询 · 按花材确认", "花礼"),
    ]
    return {"slug": "花店", "kind": "portfolio", "prompt": "花店商家站示例站",
            "portfolio": pf, "works": works, "inserts": [], "versions": [],
            "job": {}, "exampleKey": "花店"}


def _example_portfolio_meta():
    pf = portfolio_defaults("吴鸿作品集", "视频", "杂志", "大图网格", "橙",
                            title="吴鸿作品集",
                            note="把 AIGC 创意做成内容，再用数据验证结果。",
                            design_template="norris")
    pf["tagline"] = "把 AIGC 创意做成内容，再用数据验证结果。"
    pf["about"] = "AIGC 短视频 / TikTok 内容 / 电商视觉作品集。"
    job = {"role": "AIGC 内容创作者", "city": "", "available": "", "phone": "",
           "wechat": "", "email": "", "headline": "把 AIGC 创意做成内容，再用数据验证结果。",
           "awards": [], "recommendations": [], "jobMode": True}
    works = [
        # 6 件账号成果：只写核实过的数字；没有原图文件的只做文字 + 数据卡，不假装有图。
        _example_work(1, "《了不起的魔塔》游戏官方 TapTap 运营",
                      "TapTap 9.0 分 · 2301 条评价 · 67万+下载", "游戏运营", featured=True,
                      bg=_account_bg("游戏运营", "让一款独立游戏在 TapTap 上被更多人看到并下载。",
                                     "负责官方详情页与评论区运营：素材、评价跟进与活动位。",
                                     "TapTap 9.0 分，2301 条评价，67万+下载。"),
                      making="过程：先整理 TapTap 详情页与评论区反馈，再定运营位与素材，复盘后迭代。"),
        _example_work(2, "《了不起的魔塔》游戏官方 TapTap 运营 · 评论页",
                      "TapTap 评论页 · 评分 9.0", "游戏运营", featured=True,
                      bg=_account_bg("游戏运营", "让评分与评论成为新玩家的信任依据。",
                                     "跟进评论区：评分分布、长评展示与回复。",
                                     "评论页展示评分分布与长评，评分 9.0。"),
                      making="过程：先看评分分布与长评，再跟进回复与素材更新。"),
        _example_work(3, "TikTok 账号运营 · Nina",
                      "@ninalife99 · 753.7K 赞 · 单条最高 6.5M 播放", "短视频运营", featured=True,
                      bg=_account_bg("短视频运营", "把 iPhone 配件开箱做成能爆的内容。",
                                     "负责账号内容：选题、拍摄、剪辑与发布节奏。",
                                     "账号 753.7K 赞，单条最高 6.5M 播放。")),
        _example_work(4, "TikTok 账号运营 · Cc",
                      "@cc997213 · 29K 赞 · 单条最高 886.2K 播放", "短视频运营", featured=True,
                      bg=_account_bg("短视频运营", "把 iPhone 配件内容做成稳定的账号系列。",
                                     "负责账号内容：选题、拍摄、剪辑与发布节奏。",
                                     "账号 29K 赞，单条最高 886.2K 播放。")),
        _example_work(5, "闲鱼店铺精细化运营与成交提升",
                      "卖出 1549 件 · 赚了 137550.41 元", "电商运营",
                      bg=_account_bg("电商运营", "把闲鱼店铺从零散上架做成稳定成交。",
                                     "负责店铺精细化运营：上架、客服、复购与成交跟进。",
                                     "卖出 1549 件，赚了 137550.41 元。")),
        _example_work(6, "游戏官方淘宝店铺运营",
                      "彩萝卜商店 · 4.9 分 · 年销量 5000+ · 近 3 个月好评率 100%", "电商运营",
                      bg=_account_bg("电商运营", "把游戏官方淘宝店做成可信赖的店铺。",
                                     "负责店铺运营：商品、评价与售后跟进。",
                                     "店铺 4.9 分，年销量 5000+，近 3 个月好评率 100%。")),
    ]
    for i, (fname, title, caption) in enumerate(EXAMPLE_SEASIDE_SHOTS):
        works.append(_example_work(7 + i, title, caption, "视频", kind="image",
                                   src="assets/" + fname, bg=_seaside_bg(title)))
    return {"slug": "吴鸿作品集", "kind": "portfolio", "prompt": "吴鸿作品集示例站",
            "portfolio": pf, "works": works, "inserts": [], "versions": [],
            "job": job, "exampleKey": "作品集"}


def build_example(key):
    """生成（或打开）一个真实示例站：重复调用返回同一个站，不建新站、不产生新版本。
    重新生成示例站时删掉旧的历史版本文件（v1/v2/v3……），只留新的一版；
    订单文件（orders.csv）是用户数据，不动。"""
    key = EXAMPLE_ALIASES.get(key, key)
    if key not in EXAMPLES:
        raise ValueError("示例站只有：%s；也可以用“吴鸿作品集”指作品集站。" % " / ".join(EXAMPLES))
    spec = EXAMPLES[key]
    slug = spec["slug"]
    meta = load_meta(slug)
    # v11：早返回只认作品集示例站。同名商家站（如用户先跑了“做个卖橙子的页面”）
    # 会把示例站盖成 merchant，exampleKey 虽在但 kind 不对，这时必须重新生成示例站，
    # 而不是把商家站当示例站返回（否则 --set-template 会报“只有作品集站点能切换”）。
    if meta.get("exampleKey") == key and meta.get("versions") and meta.get("kind") == "portfolio":
        return slug, len(meta["versions"]), meta
    if key == "橙子":
        meta = _example_orange_meta()
    elif key == "花店":
        meta = _example_flower_meta()
    else:
        meta = _example_portfolio_meta()
    d = site_dir(slug)
    for f in d.glob("v*.html"):
        f.unlink()
    if key == "作品集":
        assets = d / "assets"
        assets.mkdir(parents=True, exist_ok=True)
        for fname, _t, _c in EXAMPLE_SEASIDE_SHOTS:
            src = BASE / "examples" / "assets" / fname
            if not src.exists():
                raise ValueError("示例图片缺失：%s（仓库里 examples/assets/ 应随仓库一起分发）。" % src)
            shutil.copyfile(str(src), str(assets / fname))
    save_meta(slug, meta)
    html = render_site(meta, 1)
    n, meta = save_version(slug, html, meta.get("prompt", ""), "示例站：%s" % spec["desc"],
                           {"kind": "portfolio", "portfolio": meta["portfolio"],
                            "works": meta["works"], "inserts": [], "job": meta.get("job"),
                            "exampleKey": key})
    return slug, n, meta

def revise(slug, instruction):
    meta = load_meta(slug)
    if not meta["versions"]:
        raise SystemExit("站点 %s 不存在，先生成一次。" % slug)
    if meta.get("kind") == "portfolio":
        notes = apply_portfolio_revise(meta, instruction)
        html = render_site(meta, len(meta["versions"]) + 1)
        n, _ = save_version(slug, html, meta.get("prompt", ""), "；".join(notes),
                           {"kind": "portfolio", "portfolio": meta.get("portfolio"),
                            "works": meta.get("works", []), "inserts": meta.get("inserts", []), "job": meta.get("job")})
        return n, notes
    current = (site_dir(slug) / "index.html").read_text(encoding="utf-8")
    html, notes = apply_revise(current, instruction)
    html = decorate_merchant_html(html, parse_prompt(meta.get("prompt", ""))["brand"])
    n, _ = save_version(slug, html, meta.get("prompt", ""), "；".join(notes), {"kind": "merchant"})
    return n, notes


# ---------------- 插入 / 作品管理 ----------------

def set_job_profile(slug, updates, resume_path=None, resume_name=None):
    """更新已有作品集站的求职资料：定位、联系、获奖、推荐、简历；作品与插入原样保留。"""
    meta = load_meta(slug)
    if meta.get("kind") != "portfolio":
        raise ValueError("只有作品集站点能设求职资料。")
    job = meta.setdefault("job", {})
    job["jobMode"] = True
    for k in ("role", "city", "available", "phone", "wechat", "email", "headline"):
        if updates.get(k):
            job[k] = updates[k]
    if updates.get("awards") is not None:
        job["awards"] = list(updates["awards"])
    if updates.get("recommendations") is not None:
        job["recommendations"] = list(updates["recommendations"])
    if resume_path:
        rel, name = copy_to_assets(slug, resume_path)
        job["resume"] = rel
        job["resumeName"] = resume_name or name
    for w in meta.get("works", []):
        w.setdefault("role", job.get("role", ""))
        w.setdefault("problem", "")
        w.setdefault("contribution", "")
        w.setdefault("result", "")
        w.setdefault("tools", "")
        w.setdefault("duration", "")
    meta["job"] = job
    html = render_site(meta, len(meta["versions"]) + 1)
    notes = ["求职资料已更新"]
    warn = job_featured_warning(meta)
    if warn:
        notes.append(warn)
    n, _ = save_version(slug, html, meta.get("prompt", ""), "；".join(notes),
                        {"kind": "portfolio", "portfolio": meta.get("portfolio"),
                         "works": meta.get("works", []), "inserts": meta.get("inserts", []),
                         "job": job})
    return n, notes


def add_work(slug, title=None, kind="image", src="", url="", caption="", file_path=None, bg=None, featured=None, making=""):
    meta = load_meta(slug)
    if len(meta.get("works", [])) >= MAX_WORKS:
        raise ValueError("作品已满 15 件，先删除一件再加。")
    if file_path:
        src, _name = copy_to_assets(slug, file_path)
        ext = Path(file_path).suffix.lower()
        kind = "video" if ext in VIDEO_EXTS else "image"
    if not title:
        title = title_from_filename(file_path or url or "", meta.get("prompt", "")) or "未命名作品"
    work = {"id": "w%d" % (len(meta["works"]) + 1), "title": title, "kind": kind,
            "src": src, "url": url, "caption": caption,
            "category": (meta.get("portfolio") or {}).get("type", "综合"),
            "featured": bool(featured) if featured is not None else False}
    if bg:
        for k in ("role", "problem", "contribution", "result", "tools", "duration"):
            if bg.get(k):
                work[k] = bg[k]
    if making:
        work["making"] = making
    meta["works"].append(work)
    html = render_site(meta, len(meta["versions"]) + 1)
    n, _ = save_version(slug, html, meta.get("prompt", ""), "新增作品：%s" % title,
                       {"kind": meta.get("kind"), "portfolio": meta.get("portfolio"),
                        "works": meta["works"], "inserts": meta.get("inserts", []), "job": meta.get("job")})
    return n, work


def add_insert(slug, kind="link", title=None, url="", file_path=None, note=""):
    meta = load_meta(slug)
    src = ""
    if file_path:
        src, name = copy_to_assets(slug, file_path)
        ext = Path(file_path).suffix.lower()
        kind = "video" if ext in VIDEO_EXTS else ("image" if ext in IMAGE_EXTS else "file")
        title = title or name
    if not title:
        title = url or "未命名插入"
    ins = {"id": "i%d" % (len(meta.get("inserts", [])) + 1), "kind": kind,
           "title": title, "src": src, "url": url, "note": note}
    meta.setdefault("inserts", []).append(ins)
    html = render_site(meta, len(meta["versions"]) + 1)
    n, _ = save_version(slug, html, meta.get("prompt", ""), "新增插入：%s" % title,
                       {"kind": meta.get("kind"), "portfolio": meta.get("portfolio"),
                        "works": meta.get("works", []), "inserts": meta["inserts"], "job": meta.get("job")})
    return n, ins


def remove_work(slug, ident):
    meta = load_meta(slug)
    before = len(meta.get("works", []))
    meta["works"] = [w for w in meta["works"]
                     if w.get("id") != ident and w.get("title") != ident]
    if len(meta["works"]) == before:
        raise ValueError("没找到作品：%s" % ident)
    html = render_site(meta, len(meta["versions"]) + 1)
    n, _ = save_version(slug, html, meta.get("prompt", ""), "删除作品：%s" % ident,
                       {"kind": meta.get("kind"), "portfolio": meta.get("portfolio"),
                        "works": meta["works"], "inserts": meta.get("inserts", []), "job": meta.get("job")})
    return n


def set_options(slug, options):
    meta = load_meta(slug)
    if meta.get("kind") != "portfolio":
        raise ValueError("只有作品集站点能改作品集选项。")
    pf = meta.setdefault("portfolio", {})
    applied = []
    for k, v in options.items():
        if k == "color" and v in PALETTES:
            brand, bg, dark = PALETTES[v]
            pf["color"], pf["brand"], pf["bg"], pf["dark"] = v, brand, bg, dark
            applied.append("配色=%s" % v)
        elif k in ("type", "style", "layout", "heroAlign", "headingFont", "workCard",
                   "title", "tagline", "about"):
            pf[k] = v
            applied.append("%s=%s" % (k, v))
        elif k in ("showAbout", "showAwards", "showContact"):
            pf[k] = v in (True, "true", "True", "1", "是")
            applied.append("%s=%s" % (k, pf[k]))
        elif k in ("designTemplate", "template") and v in DESIGN_TEMPLATES:
            pf["designTemplate"] = v
            if v == "resume":
                resume_defaults_fill(pf)
            applied.append("网站模板=%s" % DESIGN_TEMPLATES[v])
        elif k == "awards":
            pf["awards"] = [a.strip() for a in str(v).split(";") if a.strip()]
            applied.append("获奖已更新（%d 条）" % len(pf["awards"]))
    html = render_site(meta, len(meta["versions"]) + 1)
    n, _ = save_version(slug, html, meta.get("prompt", ""), "改选项：" + "；".join(applied),
                       {"kind": "portfolio", "portfolio": pf,
                        "works": meta.get("works", []), "inserts": meta.get("inserts", []), "job": meta.get("job")})
    return n, applied


def export_site(slug):
    """把站点文件夹打成 zip：index.html + assets/，可直接丢到静态托管。
    作品集站先按 meta 重渲染一次 index.html 再打包（不产生新版本），旧站重新导出一次就带上新版式；
    商家站不重渲染（可能含大模型定制 HTML）。"""
    d = site_dir(slug)
    meta = load_meta(slug)
    if meta.get("kind") == "portfolio" and meta.get("versions"):
        (d / "index.html").write_text(render_site(meta, len(meta["versions"])), encoding="utf-8")
    if not (d / "index.html").exists():
        raise ValueError("站点 %s 不存在。" % slug)
    out = SITES / ("%s.zip" % slug)
    with zipfile.ZipFile(str(out), "w", zipfile.ZIP_DEFLATED) as z:
        z.write(str(d / "index.html"), "index.html")
        assets = d / "assets"
        if assets.exists():
            for p in sorted(assets.iterdir()):
                if p.is_file():
                    z.write(str(p), "assets/" + p.name)
    return out


# ---------------- 一键真部署（v5） ----------------
# 纯标准库调用三家官方 API：Netlify / Vercel / GitHub Pages。
# Token 只在本次调用里发给平台官方接口，不存进 meta.json、不打印、不写日志。
# 没配 Token：不发任何请求，直接返回中文配法。Token 被拒（401/403）：如实翻译，
# 不留任何假“已部署”记录。成功：轮询到平台确认上线（ready / READY / built）
# 后才返回完整 https 链接；重新部署更新同一个地址。

DEPLOY_PROVIDERS = ("netlify", "vercel", "github")

DEPLOY_INSTRUCTIONS = {
    "netlify": (
        "没配 Netlify Token，无法部署。配法：登录 netlify.com → 右上角头像 → "
        "User settings → Applications → Personal access tokens → New access token，"
        "复制后这样部署：python3 agent.py --deploy --provider netlify --site <站点> "
        "--token <刚才复制的 Token>，或先 export NETLIFY_AUTH_TOKEN=<Token> 再部署。"
        "Token 只发给 api.netlify.com，不存、不打印。"),
    "vercel": (
        "没配 Vercel Token，无法部署。配法：登录 vercel.com → 右上角头像 → "
        "Settings → Tokens → Create Token（选 No Expiration 或 30 天以上），复制后这样部署："
        "python3 agent.py --deploy --provider vercel --site <站点> --token <刚才复制的 Token>，"
        "或先 export VERCEL_TOKEN=<Token> 再部署。Token 只发给 api.vercel.com，不存、不打印。"),
    "github": (
        "没配 GitHub Token，无法部署。配法：GitHub 右上角头像 → Settings → "
        "Developer settings → Personal access tokens → Tokens (classic) → "
        "Generate new token (classic)，勾选 repo，复制后这样部署："
        "python3 agent.py --deploy --provider github --site <站点> --token <刚才复制的 Token>，"
        "或先 export GITHUB_TOKEN=<Token> 再部署。Token 只发给 api.github.com，不存、不打印。"
        "细粒度 Token 也行，但要给 Contents 和 Pages 的写权限；最稳是用经典 Token 勾选 repo。"),
}

DEPLOY_TOKEN_ENVS = {"netlify": "NETLIFY_AUTH_TOKEN", "vercel": "VERCEL_TOKEN",
                     "github": "GITHUB_TOKEN"}


class DeployError(ValueError):
    pass


def _api(method, url, token, json_body=None, raw_body=None, content_type=None):
    """调一家官方 API，返回 (status, 解析后的 JSON 或文本)。401/403 不抛错，由调用方翻译。"""
    headers = {"User-Agent": "one-click-site-agent/5.0", "Accept": "application/json"}
    if token:
        headers["Authorization"] = "Bearer %s" % token
    data = None
    if json_body is not None:
        data = json.dumps(json_body).encode()
        headers["Content-Type"] = "application/json"
    elif raw_body is not None:
        data = raw_body
        if content_type:
            headers["Content-Type"] = content_type
    req = urllib.request.Request(url, data=data, headers=headers, method=method)
    try:
        with urllib.request.urlopen(req, timeout=60) as r:
            body = r.read()
    except urllib.error.HTTPError as e:
        body = e.read()
        status = e.code
    except Exception as e:
        raise DeployError("调用 %s 失败（网络问题）：%s。请检查网络后重试。" % (urlparse(url).netloc, e))
    else:
        status = r.status
    try:
        return status, json.loads(body.decode("utf-8", "ignore") or "{}")
    except Exception:
        return status, body.decode("utf-8", "ignore")


def _site_files(slug):
    """部署用的文件：index.html + assets/ 下所有文件（不含订单、meta、历史版本）。"""
    d = site_dir(slug)
    if not (d / "index.html").exists():
        raise DeployError("站点 %s 不存在：先生成一次再部署。" % slug)
    files = [("index.html", (d / "index.html").read_bytes())]
    assets = d / "assets"
    if assets.exists():
        for fp in sorted(assets.iterdir()):
            if fp.is_file():
                files.append(("assets/" + fp.name, fp.read_bytes()))
    total = sum(len(b) for _, b in files)
    if total > 90 * 1024 * 1024:
        raise DeployError("站点文件共 %.1fMB，超过 90MB，三个平台的单次部署都可能失败。"
                          "请先删掉大视频/大附件再部署。" % (total / 1024 / 1024))
    return files


def _slug_site_name(slug):
    name = re.sub(r"[^a-z0-9-]", "-", slug.lower()).strip("-") or "site"
    return name[:50]


def _deploy_netlify(slug, token, files):
    name = _slug_site_name(slug)
    status, site = _api("POST", "https://api.netlify.com/api/v1/sites", token,
                        json_body={"name": name})
    if status in (401, 403):
        raise DeployError("Netlify 拒绝了 Token（%d）：Token 不对或已过期。请重新在 Netlify "
                          "User settings → Personal access tokens 生成一个新 Token 再试。"
                          % status)
    if status == 422:
        # 名字已被别人占了：加时间后缀再建一次
        name = "%s-%s" % (name[:40], datetime.now().strftime("%m%d%H%M"))
        status, site = _api("POST", "https://api.netlify.com/api/v1/sites", token,
                            json_body={"name": name})
    if status not in (200, 201) or not isinstance(site, dict) or not site.get("id"):
        raise DeployError("Netlify 建站失败（%s）：%s" % (status, str(site)[:200]))
    site_id = site["id"]
    buf = __import__("io").BytesIO()
    with zipfile.ZipFile(buf, "w", zipfile.ZIP_DEFLATED) as z:
        for rel, data in files:
            z.writestr(rel, data)
    status, dep = _api("POST", "https://api.netlify.com/api/v1/sites/%s/deploys" % site_id,
                       token, raw_body=buf.getvalue(), content_type="application/zip")
    if status in (401, 403):
        raise DeployError("Netlify 拒绝了 Token（%d）：Token 不对或已过期，请重新生成。" % status)
    if status not in (200, 201) or not isinstance(dep, dict) or not dep.get("id"):
        raise DeployError("Netlify 部署失败（%s）：%s" % (status, str(dep)[:200]))
    for _ in range(40):
        status, cur = _api("GET", "https://api.netlify.com/api/v1/deploys/%s" % dep["id"], token)
        if isinstance(cur, dict) and cur.get("state") == "ready":
            return (cur.get("ssl_url") or cur.get("url") or site.get("ssl_url") or site.get("url"),
                    name, site_id)
        if isinstance(cur, dict) and cur.get("state") == "error":
            raise DeployError("Netlify 部署失败：平台返回 error 状态，请稍后重新部署。")
        time.sleep(3)
    raise DeployError("Netlify 还没确认上线（轮询超时）：请到 Netlify 后台看 %s 的部署状态，"
                      "上线后再用这个地址访问。" % (site.get("url") or name))


def _deploy_vercel(slug, token, files):
    name = _slug_site_name(slug)
    payload = {"name": name, "target": "production",
               "projectSettings": {"framework": None},
               "files": [{"file": rel, "data": base64.b64encode(data).decode()} for rel, data in files]}
    status, dep = _api("POST", "https://api.vercel.com/v13/deployments", token, json_body=payload)
    if status in (401, 403):
        raise DeployError("Vercel 拒绝了 Token（%d）：Token 不对、已过期或没有部署权限。"
                          "请重新在 Vercel Settings → Tokens 生成一个新 Token 再试。" % status)
    if status not in (200, 201) or not isinstance(dep, dict) or not dep.get("id"):
        raise DeployError("Vercel 部署失败（%s）：%s" % (status, str(dep)[:300]))
    dep_id = dep["id"]
    for _ in range(60):
        status, cur = _api("GET", "https://api.vercel.com/v13/deployments/%s" % dep_id, token)
        if isinstance(cur, dict) and cur.get("readyState") == "READY":
            url = cur.get("url") or dep.get("url")
            return "https://" + url, name, name
        if isinstance(cur, dict) and cur.get("readyState") == "ERROR":
            raise DeployError("Vercel 部署失败：平台返回 ERROR 状态，常见原因是文件太大或 Token "
                              "权限不足，请检查后重新部署。")
        time.sleep(3)
    raise DeployError("Vercel 还没确认上线（轮询超时）：请到 Vercel 后台看部署状态，上线后用 "
                      "https://%s 访问。" % dep.get("url", name + ".vercel.app"))


def _deploy_github(slug, token, files, repo_name=None):
    gh_headers = {"User-Agent": "one-click-site-agent/5.0", "Accept": "application/vnd.github+json"}
    # GitHub 用 token 认证（经典 Token 勾选 repo 即可）
    def gh(method, url, body=None):
        headers = dict(gh_headers)
        headers["Authorization"] = "token %s" % token
        data = json.dumps(body).encode() if body is not None else None
        if data:
            headers["Content-Type"] = "application/json"
        req = urllib.request.Request(url, data=data, headers=headers, method=method)
        try:
            with urllib.request.urlopen(req, timeout=60) as r:
                raw = r.read()
                return r.status, json.loads(raw.decode("utf-8", "ignore") or "{}")
        except urllib.error.HTTPError as e:
            raw = e.read()
            try:
                return e.code, json.loads(raw.decode("utf-8", "ignore") or "{}")
            except Exception:
                return e.code, raw.decode("utf-8", "ignore")
        except Exception as e:
            raise DeployError("调用 api.github.com 失败（网络问题）：%s。请检查网络后重试。" % e)
    status, me = gh("GET", "https://api.github.com/user")
    if status in (401, 403):
        raise DeployError("GitHub 拒绝了 Token（%d）：Token 不对、已过期或没有 repo 权限。"
                          "请重新生成经典 Token 并勾选 repo 再试。" % status)
    if status != 200 or not isinstance(me, dict) or not me.get("login"):
        raise DeployError("GitHub 取用户信息失败（%s）：%s" % (status, str(me)[:200]))
    owner = me["login"]
    repo = repo_name or _slug_site_name(slug)
    repo = re.sub(r"[^A-Za-z0-9_.-]", "-", repo).strip("-") or "site"
    status, existing = gh("GET", "https://api.github.com/repos/%s/%s" % (owner, repo))
    if status == 404:
        status, created = gh("POST", "https://api.github.com/user/repos",
                             {"name": repo, "private": False, "auto_init": False,
                              "description": "一键建站Agent 生成的网站"})
        if status not in (200, 201):
            raise DeployError("GitHub 建仓库失败（%s）：%s。常见原因是仓库名已被你自己的同名"
                              "仓库占用，换个 --repo 名字再试。" % (status, str(created)[:200]))
    elif status != 200:
        raise DeployError("GitHub 查仓库失败（%s）：%s" % (status, str(existing)[:200]))
    for rel, data in files:
        enc_rel = "/".join(quote(part) for part in rel.split("/"))
        status, cur = gh("GET", "https://api.github.com/repos/%s/%s/contents/%s?ref=main"
                         % (owner, repo, enc_rel))
        sha = cur.get("sha") if isinstance(cur, dict) else None
        body = {"message": "部署：%s" % slug, "content": base64.b64encode(data).decode(),
                "branch": "main"}
        if sha:
            body["sha"] = sha
        status, res = gh("PUT", "https://api.github.com/repos/%s/%s/contents/%s"
                         % (owner, repo, enc_rel), body)
        if status in (401, 403):
            raise DeployError("GitHub 拒绝了 Token（%d）：Token 没有 repo 写权限。请用经典 Token "
                              "并勾选 repo 再试。" % status)
        if status not in (200, 201):
            raise DeployError("GitHub 提交文件 %s 失败（%s）：%s" % (rel, status, str(res)[:200]))
    # 开通 Pages（已开通时会返回 409，忽略）
    gh("POST", "https://api.github.com/repos/%s/%s/pages" % (owner, repo),
       {"source": {"branch": "main", "path": "/"}})
    for _ in range(60):
        status, pages = gh("GET", "https://api.github.com/repos/%s/%s/pages" % (owner, repo))
        if isinstance(pages, dict) and pages.get("status") == "built":
            return pages.get("html_url") or "https://%s.github.io/%s/" % (owner, repo), repo, owner
        time.sleep(3)
    return "https://%s.github.io/%s/" % (owner, repo), repo, owner


def deploy_site(slug, provider, token=None, repo=None):
    """一键真部署：返回（url, 平台站点/仓库名）。失败只抛 DeployError，绝不记假记录。
    站点填了自定义域名时：先把 CNAME 文件一起部署（GitHub Pages 用），部署成功后
    再把域名提交给平台查确认；只有平台确认才写“已绑定”，否则写“待确认”加原因。"""
    provider = (provider or "netlify").lower()
    if provider not in DEPLOY_PROVIDERS:
        raise DeployError("不支持的平台 %s：可选 netlify / vercel / github。" % provider)
    token = (token or os.environ.get(DEPLOY_TOKEN_ENVS[provider]) or "").strip()
    if not token and provider == "github":
        token = os.environ.get("GH_TOKEN", "").strip()
    if not token:
        raise DeployError(DEPLOY_INSTRUCTIONS[provider])
    meta = load_meta(slug)
    settings = meta.get("settings") or {}
    domain = (settings.get("domain") or "").strip()
    files = _site_files(slug)
    if domain:
        files = files + [("CNAME", (domain + "\n").encode())]
    if provider == "netlify":
        url, name, ident = _deploy_netlify(slug, token, files)
    elif provider == "vercel":
        url, name, ident = _deploy_vercel(slug, token, files)
    else:
        url, name, ident = _deploy_github(slug, token, files, repo)
    meta = load_meta(slug)
    meta.setdefault("deployments", [])
    meta["deployments"].append({"provider": provider, "url": url, "name": name,
                                "time": datetime.now().isoformat(timespec="seconds")})
    if domain:
        status, note = submit_domain(provider, token, domain, ident)
        settings = meta.setdefault("settings", default_settings())
        settings["domain_status"] = status
        settings["domain_note"] = note
    save_meta(slug, meta)
    return url, name


# ---------------- 发布后管理（v10） ----------------
# 已发布站管理、自定义域名、SEO、访问统计、订单通知、备份与恢复。
# 诚实口径：域名“已绑定”只在平台确认后才写；没部署过、没配好 DNS、平台没确认时
# 一律写“待确认”加原因，绝不假装。访问统计只计回传成功的访问，可能少于实际，
# 界面与 API 都注明这一点。SEO/统计留空就不写，绝不编内容。

def default_settings():
    """发布后管理设置的缺省值：域名、SEO、统计 ID 都空着，不编造。"""
    return {"domain": "", "domain_status": "未绑定", "domain_note": "",
            "seo": {"title": "", "description": "", "keywords": "", "og_image": ""},
            "analytics_id": "", "analytics_kind": "ga"}


def normalize_domain(raw):
    """域名清洗：去掉 https:// 与路径，只留裸域名；格式不对抛错并给示例。空串返回空串。"""
    d = (raw or "").strip().lower()
    d = re.sub(r"^https?://", "", d)
    d = re.split(r"[/?#]", d)[0].split(":")[0].rstrip(".")
    if not d:
        return ""
    label = r"(?!-)[A-Za-z0-9-]{1,63}(?<!-)"
    if (" " in d or "_" in d or len(d) > 253
            or not re.match(r"^%s(\.%s)+$" % (label, label), d)):
        raise ValueError("域名格式不对：%s。示例：www.example.com（只填域名，不带 https:// 和路径）。"
                         % (raw or ""))
    return d


DNS_INSTRUCTIONS = {
    "netlify": ("Netlify：到域名注册商加两条记录——A 记录：主机 @ → 75.2.60.5；"
                "CNAME 记录：主机 www → <你的 Netlify 站点名>.netlify.app。"
                "解析生效后 Netlify 会自动发证书。"),
    "vercel": ("Vercel：到域名注册商加两条记录——A 记录：主机 @ → 76.76.21.21；"
               "CNAME 记录：主机 www → cname.vercel-dns.com。"
               "解析生效后 Vercel 会自动验证并发证书。"),
    "github": ("GitHub Pages：到域名注册商加四条 A 记录：主机 @ → 185.199.108.153、"
               "185.199.109.153、185.199.110.153、185.199.111.153；再加 CNAME 记录："
               "主机 www → <你的 GitHub 用户名>.github.io。部署时会自动写 CNAME 文件。"),
    "builtin": ("本站托管（Agent 内置发布）不能绑定自定义域名：请先用一键真部署发到 "
                "Netlify / Vercel / GitHub Pages，部署成功后再回来填域名。"),
}


def dns_instructions_for(meta):
    """按最近一次部署平台给 DNS 说明；没部署过就如实说本站托管不能绑域名。"""
    deps = meta.get("deployments") or []
    provider = deps[-1].get("provider") if deps else ""
    return DNS_INSTRUCTIONS.get(provider, DNS_INSTRUCTIONS["builtin"])


def apply_site_settings(html, meta):
    """把发布后管理设置写进已生成的 HTML：SEO 标题/描述/关键词/分享图、统计脚本、访问回传。
    幂等：先去掉上次注入的同类标签再写，重复套用不会叠加；留空的字段不写，绝不编内容。"""
    settings = meta.get("settings") or {}
    seo = settings.get("seo") or {}
    html = re.sub(r'<meta name="(?:description|keywords)"[^>]*>\s*', "", html)
    html = re.sub(r'<meta property="og:(?:title|image)"[^>]*>\s*', "", html)
    html = re.sub(r'<script[^>]*id="site-analytics"[^>]*>.*?</script>\s*', "", html, flags=re.S)
    html = re.sub(r'<script[^>]*id="site-visit-beacon"[^>]*>.*?</script>\s*', "", html, flags=re.S)
    title = (seo.get("title") or "").strip()
    if title:
        if re.search(r"<title>.*?</title>", html, flags=re.S):
            html = re.sub(r"<title>.*?</title>", "<title>%s</title>" % htmlmod.escape(title),
                          html, count=1, flags=re.S)
        elif "<head>" in html:
            html = html.replace("<head>", "<head><title>%s</title>" % htmlmod.escape(title), 1)
    head_bits = []
    desc = (seo.get("description") or "").strip()
    if desc:
        head_bits.append('<meta name="description" content="%s">' % htmlmod.escape(desc, quote=True))
    kw = (seo.get("keywords") or "").strip()
    if kw:
        head_bits.append('<meta name="keywords" content="%s">' % htmlmod.escape(kw, quote=True))
    if title:
        head_bits.append('<meta property="og:title" content="%s">' % htmlmod.escape(title, quote=True))
    og = (seo.get("og_image") or "").strip()
    if og:
        head_bits.append('<meta property="og:image" content="%s">' % htmlmod.escape(og, quote=True))
    aid = (settings.get("analytics_id") or "").strip()
    kind = settings.get("analytics_kind") or "ga"
    if aid and kind == "ga":
        head_bits.append(
            '<script id="site-analytics" async src="https://www.googletagmanager.com/gtag/js?id=%s"></script>'
            % htmlmod.escape(aid, quote=True))
        head_bits.append(
            '<script id="site-analytics">window.dataLayer=window.dataLayer||[];'
            'function gtag(){dataLayer.push(arguments)}gtag("js",new Date());'
            'gtag("config","%s");</script>' % htmlmod.escape(aid, quote=True))
    elif aid and kind == "plausible":
        head_bits.append(
            '<script id="site-analytics" defer data-domain="%s" '
            'src="https://plausible.io/js/script.js"></script>' % htmlmod.escape(aid, quote=True))
    if head_bits:
        blob = "\n".join(head_bits) + "\n"
        if "</head>" in html:
            html = html.replace("</head>", blob + "</head>", 1)
        elif "<head>" in html:
            html = html.replace("<head>", "<head>\n" + blob, 1)
    slug = meta.get("slug", "")
    beacon = ('<script id="site-visit-beacon">(function(){try{var b={site:%s};'
              'if(navigator.sendBeacon){navigator.sendBeacon("/api/visit",'
              'new Blob([JSON.stringify(b)],{type:"application/json"}))}'
              'else{fetch("/api/visit",{method:"POST",headers:{"Content-Type":"application/json"},'
              'body:JSON.stringify(b),keepalive:true}).catch(function(){})}}catch(_){}})();</script>'
              % json.dumps(slug, ensure_ascii=False))
    if "</body>" in html:
        html = html.replace("</body>", beacon + "\n</body>", 1)
    else:
        html += "\n" + beacon
    return html


def set_site_settings(slug, domain=None, seo_title=None, seo_description=None,
                      seo_keywords=None, seo_og_image=None, analytics_id=None,
                      analytics_kind=None):
    """改一个站的发布后管理设置（只改传了的参数），改完重渲染一版。
    域名换了就回到“待确认”并附 DNS 说明；统计 ID 格式不对直接报错，不写脏数据。
    返回（新版本号，settings，说明）。"""
    meta = load_meta(slug)
    if not (site_dir(slug) / "index.html").exists() and not meta.get("versions"):
        raise ValueError("站点 %s 不存在：先生成一次再设置。" % slug)
    settings = meta.setdefault("settings", default_settings())
    settings.setdefault("seo", {"title": "", "description": "", "keywords": "", "og_image": ""})
    note = ""
    if domain is not None:
        d = normalize_domain(domain)
        if not d:
            settings["domain"] = ""
            settings["domain_status"] = "未绑定"
            settings["domain_note"] = ""
            note = "已清除自定义域名。"
        elif d != settings.get("domain"):
            settings["domain"] = d
            settings["domain_status"] = "待确认"
            settings["domain_note"] = dns_instructions_for(meta)
            note = "域名已保存为 %s，状态：待确认。%s" % (d, settings["domain_note"])
        else:
            note = "域名没变：%s（%s）。" % (d, settings.get("domain_status", "待确认"))
    if seo_title is not None:
        settings["seo"]["title"] = seo_title.strip()
    if seo_description is not None:
        settings["seo"]["description"] = seo_description.strip()
    if seo_keywords is not None:
        settings["seo"]["keywords"] = seo_keywords.strip()
    if seo_og_image is not None:
        settings["seo"]["og_image"] = seo_og_image.strip()
    if analytics_id is not None:
        kind = (analytics_kind or settings.get("analytics_kind") or "ga").lower()
        if kind not in ("ga", "plausible"):
            raise ValueError("统计类型只能是 ga（Google Analytics）或 plausible。")
        aid = analytics_id.strip()
        if aid and kind == "ga" and not re.match(r"^(G-[A-Z0-9]{4,}|UA-\d+-\d+)$", aid):
            raise ValueError("Google Analytics ID 格式不对：应为 G-XXXXXXXX 或 UA-123456-1。")
        if aid and kind == "plausible" and not re.match(r"^[A-Za-z0-9.-]+\.[A-Za-z]{2,}$", aid):
            raise ValueError("Plausible 域名格式不对：填你的网站域名，如 example.com。")
        settings["analytics_id"] = aid
        settings["analytics_kind"] = kind
        note += ("已设置 %s 统计 ID。%s" % (kind.upper(), "" if aid else "（ID 为空，不注入统计脚本。）"))
    save_meta(slug, meta)
    if meta.get("kind") == "portfolio":
        html = render_site(meta, len(meta["versions"]) + 1)
    else:
        cur = (site_dir(slug) / "index.html").read_text(encoding="utf-8")
        html = apply_site_settings(cur, meta)
    n, _ = save_version(slug, html, meta.get("prompt", ""), "改发布设置",
                        {"kind": meta.get("kind"), "portfolio": meta.get("portfolio"),
                         "works": meta.get("works", []), "inserts": meta.get("inserts", []),
                         "job": meta.get("job"), "settings": settings})
    return n, settings, (note or "发布设置已保存。")


def record_visit(slug):
    """记一次访问（发布页回传成功才调）：累计 + 当天计数。不产生新版本。"""
    meta = load_meta(slug)
    if not meta_path(slug).exists():
        raise ValueError("站点 %s 不存在。" % slug)
    visits = meta.setdefault("visits", {"total": 0, "days": {}})
    today = datetime.now().date().isoformat()
    visits["total"] = int(visits.get("total") or 0) + 1
    days = visits.setdefault("days", {})
    days[today] = int(days.get(today) or 0) + 1
    save_meta(slug, meta)
    return visits["total"]


def get_site_stats(slug):
    """访问统计：累计、今日、最近 7 天（零填充、真实星期标签）。
    口径说明：只计回传成功的访问，可能少于实际访问量。"""
    meta = load_meta(slug)
    visits = meta.get("visits") or {"total": 0, "days": {}}
    days = visits.get("days") or {}
    today = datetime.now().date()
    week = ["周一", "周二", "周三", "周四", "周五", "周六", "周日"]
    last7 = []
    for i in range(6, -1, -1):
        d = today.fromordinal(today.toordinal() - i)
        key = d.isoformat()
        last7.append({"date": key, "weekday": week[d.weekday()], "views": int(days.get(key) or 0)})
    return {"slug": slug, "totalViews": int(visits.get("total") or 0),
            "todayViews": int(days.get(today.isoformat()) or 0), "last7": last7,
            "note": "统计口径为已回传访问（发布页回传成功才计入），可能少于实际访问量。"}


def _normalize_order(row):
    """订单行补齐 v10 字段：老订单没有 seen/handled，默认都是未看、未处理。"""
    row = dict(row)
    row.setdefault("seen", False)
    row.setdefault("handled", False)
    for k in ("name", "phone", "address", "spec", "qty", "time"):
        row.setdefault(k, "")
    return row


def list_orders(slug, handled=None):
    """读订单列表；handled=None 全部，True 只看已处理，False 只看未处理。返回带序号的行。"""
    p = site_dir(slug) / "orders.json"
    rows = json.loads(p.read_text(encoding="utf-8")) if p.exists() else []
    out = []
    for i, r in enumerate(rows):
        r = _normalize_order(r)
        r["index"] = i
        if handled is None or bool(r["handled"]) == bool(handled):
            out.append(r)
    return out


def orders_csv_text(slug):
    """订单 CSV（UTF-8 BOM）：v10 起新增“处理状态”列（未处理/已处理）。"""
    rows = list_orders(slug)
    buf = __import__("io").StringIO()
    w = csv.writer(buf)
    w.writerow(["姓名", "电话", "地址", "规格", "数量", "时间", "处理状态"])
    for r in rows:
        w.writerow([r["name"], r["phone"], r["address"], r["spec"], r["qty"], r["time"],
                    "已处理" if r["handled"] else "未处理"])
    return "\ufeff" + buf.getvalue()


def _rewrite_orders_csv(slug):
    (site_dir(slug) / "orders.csv").write_text(orders_csv_text(slug), encoding="utf-8")


def mark_order_handled(slug, index, handled=True):
    """把一条订单标为已处理/未处理；返回（待处理数，新订单数）。"""
    p = site_dir(slug) / "orders.json"
    if not p.exists():
        raise ValueError("站点 %s 还没有订单。" % slug)
    rows = [_normalize_order(r) for r in json.loads(p.read_text(encoding="utf-8"))]
    if index < 0 or index >= len(rows):
        raise ValueError("没有第 %d 条订单（共 %d 条）。" % (index, len(rows)))
    rows[index]["handled"] = bool(handled)
    p.write_text(json.dumps(rows, ensure_ascii=False, indent=2), encoding="utf-8")
    _rewrite_orders_csv(slug)
    return (sum(1 for r in rows if not r["handled"]),
            sum(1 for r in rows if not r["seen"]))


def mark_orders_seen(slug):
    """打开订单列表时清未读：把所有未看订单标为已看。返回清掉的条数。"""
    p = site_dir(slug) / "orders.json"
    if not p.exists():
        return 0
    rows = [_normalize_order(r) for r in json.loads(p.read_text(encoding="utf-8"))]
    n = sum(1 for r in rows if not r["seen"])
    for r in rows:
        r["seen"] = True
    p.write_text(json.dumps(rows, ensure_ascii=False, indent=2), encoding="utf-8")
    return n


def list_all_sites():
    """我的网站（v11）：全部站点按最近更新排，含 slug / 标题 / 类型 / 版本数 / 模板。
    供网页版 Agent 导航栏“我的网站”与订单/站点管理的“最近一个站”选用。"""
    out = []
    if not SITES.exists():
        return out
    for d in sorted((p for p in SITES.iterdir() if p.is_dir()),
                    key=lambda p: p.stat().st_mtime, reverse=True):
        meta = load_meta(d.name)
        pf = meta.get("portfolio") or {}
        title = pf.get("title") or meta.get("prompt") or d.name
        out.append({"slug": d.name, "title": title, "kind": meta.get("kind", ""),
                    "versions": len(meta.get("versions", [])),
                    "template": pf.get("designTemplate", "") if meta.get("kind") == "portfolio" else ""})
    return out


def list_published_sites():
    """已发布站管理列表：状态、链接、发布时间、上次更新、累计访问、订单数。"""
    out = []
    if not SITES.exists():
        return out
    for d in sorted(SITES.iterdir()):
        if not d.is_dir() or not (d / "meta.json").exists():
            continue
        meta = load_meta(d.name)
        versions = meta.get("versions") or []
        deps = meta.get("deployments") or []
        pf = meta.get("portfolio") or {}
        title = pf.get("title") or meta.get("prompt") or d.name
        orders = list_orders(d.name)
        visits = meta.get("visits") or {}
        settings = meta.get("settings") or {}
        out.append({"slug": d.name, "title": title, "kind": meta.get("kind"),
                    "template": pf.get("designTemplate", "standard") if meta.get("kind") == "portfolio" else "",
                    "versions": len(versions),
                    "publishedAt": versions[0].get("time", "") if versions else "",
                    "updatedAt": versions[-1].get("time", "") if versions else "",
                    "deployments": deps,
                    "url": deps[-1].get("url") if deps else "/site/" + d.name,
                    "totalViews": int(visits.get("total") or 0),
                    "orders": len(orders),
                    "newOrders": sum(1 for r in orders if not r["seen"]),
                    "pendingOrders": sum(1 for r in orders if not r["handled"]),
                    "domain": settings.get("domain", ""),
                    "domainStatus": settings.get("domain_status", "未绑定")})
    return out


def export_backup(slug):
    """导出整个项目备份（字典）：站点数据 + 当前页面 HTML + 素材原文件（base64）。"""
    meta = load_meta(slug)
    d = site_dir(slug)
    if not (d / "index.html").exists():
        raise ValueError("站点 %s 不存在：先生成一次再备份。" % slug)
    assets = {}
    adir = d / "assets"
    if adir.exists():
        for p in sorted(adir.iterdir()):
            if p.is_file():
                assets[p.name] = base64.b64encode(p.read_bytes()).decode()
    return {"format": "one-click-site-agent-backup", "agentVersion": "v11",
            "slug": slug, "exportedAt": datetime.now().isoformat(timespec="seconds"),
            "meta": meta, "html": (d / "index.html").read_text(encoding="utf-8"),
            "assets": assets}


def write_backup(slug):
    """把备份写成 sites/<站点>-backup.json，返回路径。"""
    data = export_backup(slug)
    out = SITES / ("%s-backup.json" % slug)
    out.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")
    return out


def import_backup(path, mode="new", target=None):
    """从备份文件恢复：mode=new 导入为新网站（重名自动加 -2），mode=overwrite 覆盖指定站。
    损坏的备份（不是 JSON、缺备份标识、缺站点数据/页面）如实拒绝，不建半成品。
    返回（slug, mode）。"""
    try:
        data = json.loads(Path(path).read_text(encoding="utf-8"))
    except Exception:
        raise ValueError("备份文件损坏：不是有效的 JSON，请检查文件是否完整。")
    if (not isinstance(data, dict) or data.get("format") != "one-click-site-agent-backup"
            or not isinstance(data.get("meta"), dict) or not isinstance(data.get("html"), str)
            or not data.get("slug")):
        raise ValueError("备份文件损坏或格式不对：缺少备份标识、站点数据或页面内容。")
    meta = data["meta"]
    if mode == "overwrite":
        slug = target or meta.get("slug")
        if not slug or not meta_path(slug).exists():
            raise ValueError("要覆盖的站点不存在：%s，请先生成，或改用导入为新网站。" % slug)
    elif mode == "new":
        slug = meta.get("slug") or "site"
        base, i = slug, 2
        while meta_path(slug).exists():
            slug = "%s-%d" % (base, i)
            i += 1
    else:
        raise ValueError("导入方式只能是 new（导入为新网站）或 overwrite（覆盖当前网站）。")
    meta = dict(meta)
    meta["slug"] = slug
    d = site_dir(slug)
    d.mkdir(parents=True, exist_ok=True)
    try:
        assets = {}
        for name, b64 in (data.get("assets") or {}).items():
            assets[name] = base64.b64decode(b64)
    except Exception:
        raise ValueError("备份文件损坏：素材解码失败。")
    adir = d / "assets"
    if assets:
        adir.mkdir(exist_ok=True)
        for name, raw in assets.items():
            (adir / Path(name).name).write_bytes(raw)
    (d / "index.html").write_text(data["html"], encoding="utf-8")
    (d / "v1.html").write_text(data["html"], encoding="utf-8")
    if not meta.get("versions"):
        meta["versions"] = [{"n": 1, "file": "v1.html", "note": "从备份恢复",
                             "time": datetime.now().isoformat(timespec="seconds")}]
    save_meta(slug, meta)
    return slug, mode


def delete_site(slug, confirm=False):
    """删除整个项目：必须二次确认（confirm=True），否则拒绝。返回 slug。"""
    if not confirm:
        raise ValueError("删除项目要二次确认：请勾选确认后再删，删掉的项目和订单、备份记录一起没了。")
    d = site_dir(slug)
    if not meta_path(slug).exists() or not d.exists():
        raise ValueError("站点 %s 不存在。" % slug)
    shutil.rmtree(str(d))
    return slug


def _submit_domain_netlify(token, site_id, domain):
    """把域名提交给 Netlify 并查平台确认：只有 custom_domain 对得上才算已绑定。
    返回（status, note）。失败只记“待确认”加原因，绝不假装成功。"""
    try:
        status, res = _api("PATCH", "https://api.netlify.com/api/v1/sites/%s" % site_id,
                           token, json_body={"custom_domain": domain})
        if status in (401, 403):
            return "待确认", "Netlify 拒绝了 Token（%d），域名没提交成功。" % status
        if status not in (200, 201, 204):
            return "待确认", "Netlify 提交域名失败（%s），请稍后在 Netlify 后台手动加域名。" % status
        status, site = _api("GET", "https://api.netlify.com/api/v1/sites/%s" % site_id, token)
        if isinstance(site, dict) and site.get("custom_domain") == domain:
            return "已绑定", "Netlify 已确认自定义域名 %s。" % domain
        return "待确认", "域名已提交给 Netlify，平台还在验证 DNS，请按 DNS 说明解析后稍等。"
    except DeployError as e:
        return "待确认", "提交域名时网络失败：%s" % e


def _submit_domain_vercel(token, project, domain):
    """把域名提交给 Vercel 并查 verified：只有 verified=true 才算已绑定。"""
    try:
        status, res = _api("POST", "https://api.vercel.com/v10/projects/%s/domains" % project,
                           token, json_body={"name": domain})
        if status in (401, 403):
            return "待确认", "Vercel 拒绝了 Token（%d），域名没提交成功。" % status
        if status not in (200, 201):
            return "待确认", "Vercel 提交域名失败（%s），请稍后在 Vercel 后台手动加域名。" % status
        status, info = _api("GET", "https://api.vercel.com/v9/projects/%s/domains/%s"
                            % (project, domain), token)
        if isinstance(info, dict) and info.get("verified"):
            return "已绑定", "Vercel 已确认自定义域名 %s。" % domain
        return "待确认", "域名已提交给 Vercel，平台还在验证 DNS，请按 DNS 说明解析后稍等。"
    except DeployError as e:
        return "待确认", "提交域名时网络失败：%s" % e


def _github_pages_cname(token, owner, repo):
    """查 GitHub Pages 的 cname：只有平台返回的 cname 和域名一致才算已绑定。"""
    headers = {"User-Agent": "one-click-site-agent/10.0",
               "Accept": "application/vnd.github+json", "Authorization": "token %s" % token}
    req = urllib.request.Request("https://api.github.com/repos/%s/%s/pages" % (owner, repo),
                                 headers=headers, method="GET")
    try:
        with urllib.request.urlopen(req, timeout=60) as r:
            pages = json.loads(r.read().decode("utf-8", "ignore") or "{}")
    except urllib.error.HTTPError as e:
        return None, "GitHub 查 Pages 失败（%d）。" % e.code
    except Exception as e:
        return None, "查 GitHub Pages 失败（网络问题）：%s。" % e
    if isinstance(pages, dict) and pages.get("cname"):
        return pages.get("cname"), ""
    return None, "GitHub 已收到 CNAME 文件，正在验证 DNS，请按 DNS 说明解析后稍等。"


def submit_domain(provider, token, domain, identifiers):
    """部署后把域名提交给平台并查确认。identifiers：netlify 传 site_id，
    vercel 传项目名，github 传 (owner, repo)。返回（status, note）。"""
    if provider == "netlify":
        return _submit_domain_netlify(token, identifiers, domain)
    if provider == "vercel":
        return _submit_domain_vercel(token, identifiers, domain)
    if provider == "github":
        owner, repo = identifiers
        cname, note = _github_pages_cname(token, owner, repo)
        if cname == domain:
            return "已绑定", "GitHub Pages 已确认自定义域名 %s。" % domain
        return "待确认", note or "GitHub 还没确认自定义域名。"
    return "待确认", "不支持的平台：%s。" % provider


# ---------------- 一键识别建站 ----------------

def classify_link(url):
    host = urlparse(url).netloc.lower()
    if any(s in host for s in VIDEO_SITES):
        return "video", "视频作品（视频站链接）"
    return "link", "链接插入"


def classify_file(path):
    ext = Path(path).suffix.lower()
    if ext in IMAGE_EXTS:
        return "image", "图片作品"
    if ext in VIDEO_EXTS:
        return "video", "视频作品"
    if ext in DOC_EXTS:
        return "file", "附件插入（文档）"
    return "file", "附件插入"


def smart_build(files, links, note="", ptype=None, style=None, layout=None,
                color=None, title=None, design_template=None):
    """一次收多个文件+链接，分类后建成作品集站，返回（slug, 版本, 报告）。"""
    files = [f for f in (files or []) if f]
    links = [l for l in (links or []) if l]
    if not files and not links:
        raise ValueError("请至少给一个文件或一个链接。")
    pf = portfolio_defaults("", ptype, style, layout, color, title, note,
                            design_template=design_template)
    slug = slugify(title or note or "作品集")
    base_slug, i = slug, 2
    while meta_path(slug).exists():
        slug = "%s-%d" % (base_slug, i)
        i += 1
    meta = {"slug": slug, "kind": "portfolio", "prompt": note or pf["title"],
            "portfolio": pf, "works": [], "inserts": [], "versions": []}
    save_meta(slug, meta)
    report = []
    image_names = [Path(f).name for f in files if classify_file(f)[0] == "image"]
    llm_names = llm_titles(image_names, note) if image_names else None
    llm_i = 0
    work_n = 0
    for f in files:
        kind, label = classify_file(f)
        path = Path(f)
        if not path.exists():
            report.append({"source": str(f), "kind": "skip", "title": "",
                           "dest": "文件不存在，已跳过"})
            continue
        if kind in ("image", "video"):
            if work_n >= MAX_WORKS:
                report.append({"source": str(f), "kind": kind, "title": "",
                               "dest": "作品已满 15 件，已跳过"})
                continue
            rel, _name = copy_to_assets(slug, f)
            if kind == "image" and llm_names and llm_i < len(llm_names):
                t = llm_names[llm_i]
                llm_i += 1
            else:
                t = title_from_filename(f, note)
                if kind == "image":
                    llm_i += 1
            if not t:
                work_n += 1
                t = "%s · 作品 %d" % ((note or pf["type"]), work_n)
            else:
                work_n += 1
            meta["works"].append({"id": "w%d" % work_n, "title": t, "kind": kind,
                                  "src": rel, "url": "", "caption": "",
                                  "category": pf["type"]})
            report.append({"source": str(f), "kind": kind, "title": t,
                           "dest": "作品（%s）" % label})
        else:
            rel, name = copy_to_assets(slug, f)
            meta["inserts"].append({"id": "i%d" % (len(meta["inserts"]) + 1),
                                    "kind": "file", "title": name, "src": rel,
                                    "url": "", "note": ""})
            report.append({"source": str(f), "kind": "file", "title": name,
                           "dest": "附件插入（%s）" % label})
    for url in links:
        kind, label = classify_link(url)
        host = urlparse(url).netloc or url
        if kind == "video":
            if work_n >= MAX_WORKS:
                report.append({"source": url, "kind": "video", "title": "",
                               "dest": "作品已满 15 件，已跳过"})
                continue
            work_n += 1
            t = "%s · 视频 %d" % (host, work_n)
            meta["works"].append({"id": "w%d" % work_n, "title": t, "kind": "video",
                                  "src": "", "url": url, "caption": "",
                                  "category": pf["type"]})
            report.append({"source": url, "kind": "video", "title": t,
                           "dest": "视频作品（%s）" % label})
        else:
            meta["inserts"].append({"id": "i%d" % (len(meta["inserts"]) + 1),
                                    "kind": "link", "title": host, "src": "",
                                    "url": url, "note": ""})
            report.append({"source": url, "kind": "link", "title": host,
                           "dest": "链接插入"})
    if not meta["works"] and not meta["inserts"]:
        raise ValueError("没有可用的输入：文件不存在或链接无效。")
    save_meta(slug, meta)
    html = render_site(meta, 1)
    n, _ = save_version(slug, html, note or pf["title"], "一键识别建站",
                        {"kind": "portfolio", "portfolio": pf,
                         "works": meta["works"], "inserts": meta["inserts"], "job": meta.get("job")})
    return slug, n, report, meta


def append_order(data):
    slug = (data.get("site", "") or "site").strip("/").split("/")[-1] or "site"
    slug = slugify(slug) if slug == "site" else slug
    d = site_dir(slug)
    row = {k: data.get(k, "") for k in ("name", "phone", "address", "spec", "qty")}
    row["time"] = datetime.now().isoformat(timespec="seconds")
    row["seen"] = False
    row["handled"] = False
    p = d / "orders.json"
    rows = json.loads(p.read_text(encoding="utf-8")) if p.exists() else []
    rows.append(row)
    p.write_text(json.dumps(rows, ensure_ascii=False, indent=2), encoding="utf-8")
    _rewrite_orders_csv(slug)
    return len(rows)


def parse_multipart(body, boundary):
    """最小 multipart 解析（stdlib），返回 (fields, files)。files 每项含 name/filename/data。"""
    fields, files = {}, []
    if not boundary:
        return fields, files
    sep = b"--" + boundary.encode()
    for part in body.split(sep):
        if not part or part in (b"--", b"--\r\n", b"\r\n"):
            continue
        head, sep2, data = part.partition(b"\r\n\r\n")
        if not sep2:
            continue
        data = data[:-2] if data.endswith(b"\r\n") else data
        m_name = re.search(r'name="([^"]+)"', head.decode("utf-8", "ignore"))
        m_file = re.search(r'filename="([^"]*)"', head.decode("utf-8", "ignore"))
        if not m_name:
            continue
        name = m_name.group(1)
        if m_file and m_file.group(1):
            files.append({"name": name, "filename": m_file.group(1), "data": data})
        else:
            fields[name] = data.decode("utf-8", "ignore")
    return fields, files


BUILDER_HTML = """<!DOCTYPE html><html lang="zh-CN"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1"><title>一键建站Agent v11</title>
<style>body{font-family:-apple-system,"PingFang SC",sans-serif;margin:0;background:#f9fafb;color:#111;padding-top:52px}
header{background:#111827;color:#fff;padding:16px 20px}header b{font-size:18px}
main{display:grid;grid-template-columns:380px 1fr;gap:0;height:calc(100vh - 109px)}
.left{padding:20px;background:#fff;border-right:1px solid #e5e7eb;overflow:auto}
textarea,input,select{width:100%;padding:10px;border:1px solid #d1d5db;border-radius:8px;font-size:15px;margin-top:6px}
button{background:#ea580c;color:#fff;border:0;border-radius:999px;padding:10px 20px;font-size:15px;cursor:pointer;margin-top:10px}
h3{margin:20px 0 4px;font-size:16px} .row{display:grid;grid-template-columns:1fr 1fr;gap:8px}
iframe{width:100%;height:100%;border:0;background:#fff}
.ex{color:#6b7280;font-size:13px;margin:8px 0;cursor:pointer;text-decoration:underline}
#msg{font-size:14px;color:#15803d;margin-top:10px;white-space:pre-line}
.agentnav{position:fixed;top:0;left:0;right:0;z-index:200;background:#111827;color:#fff;display:flex;align-items:center;gap:2px;padding:0 16px;height:52px}
.agentnav .agentlogo{font-weight:700;margin-right:16px;white-space:nowrap}
.agentnav a{color:#d1d5db;text-decoration:none;padding:8px 12px;border-radius:8px;cursor:pointer;font-size:14px;white-space:nowrap}
.agentnav a:hover{background:#1f2937;color:#fff}
.agentnav a.active{background:#ea580c;color:#fff}
.agenttab{display:none}
.navbadge{background:#dc2626;color:#fff;border-radius:999px;font-size:11px;padding:1px 6px;margin-left:4px}
@media(max-width:700px){main{grid-template-columns:1fr}iframe{height:60vh}body{padding-top:0;padding-bottom:56px}.agentnav{display:none}.agenttab{position:fixed;bottom:0;left:0;right:0;z-index:200;background:#111827;color:#fff;display:flex;justify-content:space-around;padding:6px 0}.agenttab a{color:#d1d5db;text-decoration:none;font-size:12px;text-align:center;cursor:pointer}.agenttab a.active{color:#fff;font-weight:700}}</style></head><body>
<nav class="agentnav" aria-label="Agent 导航"><span class="agentlogo">🍊 一键建站Agent <b>v11</b></span><a data-nav="home" class="active">首页</a><a data-nav="sites">我的网站</a><a data-nav="examples">真实示例站</a><a data-nav="published">已发布管理</a><a data-nav="orders">订单 <span class="navbadge" style="display:none">0</span></a><a data-nav="manage">站点管理</a></nav>
<nav class="agenttab" aria-label="Agent 导航"><a data-nav="home">🏠 首页</a><a data-nav="sites">📁 我的网站</a><a data-nav="examples">⭐ 真实示例站</a><a data-nav="published">📢 已发布管理</a><a data-nav="orders">🧾 订单 <span class="navbadge" style="display:none">0</span></a><a data-nav="manage">⚙️ 站点管理</a></nav>
<header id="sec-home"><b>一键建站Agent v11</b> · 作品集优先 · 求职模式 · 20 套网站模板 · Agent 导航栏 · 一键真部署 · 3 个真实示例站 · 发布后管理 · 一句话 / 一键识别建站</header>
<main><div class="left">
<h3 id="sec-sites">我的网站</h3>
<p style="font-size:13px;color:#6b7280">本站点的全部网站，点“打开”在右侧预览，再去订单或站点管理。</p>
<button onclick="loadSites()">刷新我的网站</button>
<div id="sitelist" style="font-size:13px;margin-top:8px"></div>
<h3 id="sec-examples">0. 真实示例站</h3>
<p style="font-size:13px;color:#6b7280">点一个就能看，复制成自己的站再改；数字和价格都是真实的，花店不挂价、只写价格咨询。</p>
<button onclick="openExample('橙子')">橙子商家站 · Lama 模板</button>
<button onclick="openExample('花店')">花店商家站 · 三列模板</button>
<button onclick="openExample('作品集')">吴鸿作品集 · Norris 模板 · 求职模式</button>
<h3>1. 一句话建站（商家 / 作品集）</h3>
<textarea id="p" rows="3" placeholder="做个卖橙子的页面，10斤59，20斤99，带收货表单"></textarea>
<div class="ex" onclick="setP(this)">做个卖橙子的页面，10斤59，20斤99，带收货表单</div>
<div class="ex" onclick="setP(this)">做个摄影作品集，海边度假，日系胶片风格</div>
<button onclick="gen()">生成网站</button>
<h3>2. 作品集选项</h3>
<div class="row"><select id="ptype"><option>摄影</option><option>视频</option><option>平面设计</option><option>插画</option><option>手作</option><option>写作</option><option selected>综合</option></select>
<select id="pstyle"><option>极简</option><option>杂志</option><option>日系胶片</option><option>暗色画廊</option><option>美术馆</option><option>活泼</option></select></div>
<div class="row"><select id="playout"><option>大图网格</option><option>瀑布流</option><option>单作大图</option><option>横向画廊</option><option>时间线</option><option>图文混排</option></select>
<select id="pcolor"><option>橙</option><option>绿</option><option>蓝</option><option>红</option><option>粉</option><option>紫</option><option>黑</option><option>藏青</option><option>墨绿</option><option>棕</option></select></div>
<div class="row"><select id="ptemplate"><option value="standard">经典作品集模板</option><option value="resume">简历模板 · 冰蓝宣言风</option><option value="simplefolio">Simplefolio · 极简开发者风（cobiwave/simplefolio，14.2K stars，MIT，只借鉴版式）</option><option value="academic">Academic · 学术 CV 风（academicpages，17.8K stars，MIT，只借鉴版式）</option><option value="bootstrap-resume">Bootstrap Resume · 侧边栏简历风（Start Bootstrap，约 2.2K stars，MIT，只借鉴版式）</option><option value="three-col">三列作品集画廊风（learning-zone/website-templates，6.0K stars，MIT，只借鉴版式）</option><option value="vast">Vast 全屏影像风（Awwwards · Vast，SOTD 2026-04-01，7.65/10，只借鉴版式）</option><option value="norris">Norris 杂志编辑风（Awwwards · Lando Norris，Site of the Year 2026，只借鉴版式）</option><option value="lama">Lama 获奖作品集风（Awwwards · Lama Lama，SOTM 2026-07，只借鉴版式）</option><option value="bulgari">Bulgari 章节探索风（Awwwards · Bulgari Eclettica，SOTD 2026，只借鉴版式）</option><option value="santioni">Santioni 漫画叙事风（Awwwards · Santioni Spirits，SOTM 2026-10，8.09/10，只借鉴版式）</option><option value="sleepwell">Sleep Well 平静编辑风（Awwwards · Sleep Well Creative，SOTD 2026-01-28，8.03/10，只借鉴版式）</option><option value="renaissance">Renaissance 文艺复兴画廊风（Awwwards · Shopify Renaissance Edition，SOTM 2026-02，7.92/10，只借鉴版式）</option><option value="mindmarket">MindMarket 轻量研究风（Awwwards · MindMarket，SOTM 2025-12，7.85/10，只借鉴版式）</option><option value="landberg">Landberg 开发者作品集风（Awwwards · Jesper Landberg，SOTD 2026-09-29，7.73/10，只借鉴版式）</option><option value="parpeix">Parpeix 艺术总监风（Awwwards · Léo Parpeix，SOTD 2026-09-14，7.69/10，只借鉴版式）</option><option value="furuya">Furuya 动效字体风（Awwwards · Victor Furuya ’26，SOTD 2026，只借鉴版式）</option><option value="namma">Namma 弹性工作室风（Awwwards · Studio Namma，SOTD 2026，只借鉴版式）</option><option value="scout">Scout 电影配置器风（Awwwards · Scout Motors，E-commerce of the Year 2026，只借鉴版式）</option><option value="bruno">Bruno 关卡地图风（Awwwards · Bruno Simon Portfolio，SOTM 2026-01，只借鉴版式）</option></select>
<button onclick="setTemplate()" style="margin-top:0">切换当前站模板</button></div>
<div id="thint" style="font-size:13px;color:#6b7280;margin-top:6px">模板提示：选一个模板，这里会告诉你它适合做什么；每套模板只借鉴获奖站的版式与动效思路，原站 WebGL / 3D / 声音 / 可拖动探索无法在单文件页面里复刻，生成页页脚会写明代替做法。</div>
<button onclick="genPortfolio()">按选项生成作品集</button>
<h3>3. 一键识别建站</h3>
<p style="font-size:13px;color:#6b7280">一次放多个文件+链接，Agent 分类后直接成站。</p>
<input id="files" type="file" multiple>
<textarea id="links" rows="2" placeholder="一行一个链接，如 https://www.bilibili.com/video/BV1xxxx"></textarea>
<input id="note" placeholder="补充说明，如：海边度假作品集">
<button onclick="smart()">一键识别并建站</button>
<h3>4. 定点改 / 插入</h3>
<input id="r" placeholder="换成绿色 / 版式改成时间线 / 把标题改成XX">
<button onclick="rev()">修改当前网站</button>
<input id="wfile" type="file"><input id="wtitle" placeholder="作品标题（可空，自动起名）">
<button onclick="addWork()">给当前站加一件作品</button>
<input id="ilink" placeholder="插入链接，如 https://example.com/作品介绍">
<button onclick="addInsert()">加一条链接插入</button>
<h3>5. 求职模式 / 求职设置</h3>
<p style="font-size:13px;color:#6b7280">填好岗位和联系方式，按求职模式生成；或保存到当前站（可上传 PDF 简历）。</p>
<div class="row"><input id="jrole" placeholder="应聘岗位，如：摄影师"><input id="jcity" placeholder="城市，如：上海"></div>
<div class="row"><input id="javailable" placeholder="到岗时间，如：随时到岗"><input id="jphone" placeholder="电话"></div>
<div class="row"><input id="jwechat" placeholder="微信"><input id="jemail" placeholder="邮箱"></div>
<input id="jheadline" placeholder="定位句（可空，自动生成），如：摄影师 · 专注摄影">
<textarea id="jawards" rows="2" placeholder="获奖与数据证明，一行一条"></textarea>
<textarea id="jrecs" rows="2" placeholder="推荐语，一行一条"></textarea>
<input id="jresume" type="file" accept=".pdf">
<button onclick="genJob()">按求职模式生成作品集</button>
<button onclick="setJob()">保存求职设置到当前站</button>
<h3>6. 一键真部署（Netlify / Vercel / GitHub Pages）</h3>
<p style="font-size:13px;color:#6b7280">选平台、粘贴一次 Token、点部署，就发到你自己的平台账号，返回完整 https 长久链接，微信能打开。Token 只发给平台官方接口，不存。没配 Token 会先告诉你怎么配。</p>
<div class="row"><select id="dprovider"><option value="netlify">Netlify</option><option value="vercel">Vercel</option><option value="github">GitHub Pages</option></select>
<input id="drepo" placeholder="仓库名（GitHub 用，可空）"></div>
<input id="dtoken" type="password" placeholder="平台 Token（粘贴一次，用完不存）">
<button onclick="deploy()">一键部署当前网站</button>
<div style="font-size:13px;margin-top:8px"><a id="deployed" href="#" target="_blank"></a></div>
<h3 id="sec-published">7. 发布后管理</h3>
<p style="font-size:13px;color:#6b7280">已发布站列表、自定义域名、SEO、访问统计、订单通知、备份与恢复。域名“已绑定”只在平台确认后才显示；统计只计回传成功的访问，可能少于实际。</p>
<button onclick="loadPublished()">刷新已发布列表</button>
<div id="publist" style="font-size:13px;margin-top:8px;white-space:pre-line"></div>
<input id="mdomain" placeholder="自定义域名，如 www.example.com（不填就不改）">
<label style="font-size:13px"><input type="checkbox" id="mcleardomain" style="width:auto"> 清除自定义域名</label>
<div class="row"><input id="mseotitle" placeholder="SEO 标题（可空）"><input id="mseodesc" placeholder="SEO 描述（可空）"></div>
<div class="row"><input id="mseokeywords" placeholder="SEO 关键词，逗号分隔（可空）"><input id="mseoog" placeholder="分享图地址（可空）"></div>
<div class="row"><select id="manakind"><option value="ga">Google Analytics</option><option value="plausible">Plausible</option></select>
<input id="manaid" placeholder="统计 ID：GA 填 G-XXXX，Plausible 填域名（可空）"></div>
<button id="sec-manage" onclick="saveSettings()">保存站点设置到当前站</button>
<button onclick="loadStats()">查看当前站访问统计</button>
<div id="stats" style="font-size:13px;margin-top:8px;white-space:pre-line"></div>
<button id="sec-orders" onclick="loadOrders()">查看当前站订单（打开即清未读）</button>
<div id="orders" style="font-size:13px;margin-top:8px"></div>
<button onclick="downloadBackup()">导出当前站备份 JSON</button>
<input id="bfile" type="file" accept=".json">
<div class="row"><select id="bmode"><option value="new">导入为新网站</option><option value="overwrite">覆盖当前网站</option></select>
<button onclick="importBackup()" style="margin-top:0">导入备份恢复</button></div>
<label style="font-size:13px"><input type="checkbox" id="delconfirm" style="width:auto"> 我确认要删除当前站（项目、订单、备份记录一起没了）</label>
<button onclick="deleteSite()" style="background:#dc2626">删除当前站</button>
<hr><a id="dl" href="#" target="_blank">打开当前网站</a> ·
<a id="zip" href="#" target="_blank">导出站点 zip（含 assets）</a> ·
<a id="csv" href="#" target="_blank">导出订单 CSV</a>
<div id="msg"></div></div>
<iframe id="pv" src="about:blank"></iframe></main>
<script>let slug='';
function setP(el){document.getElementById('p').value=el.textContent}
async function post(url,body){const r=await fetch(url,{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify(body)});return r.json()}
async function gen(){const prompt=document.getElementById('p').value.trim();if(!prompt)return;
 const j=await post('/api/generate',{prompt});slug=j.slug;show(j);}
async function genPortfolio(){const j=await post('/api/generate-portfolio',{prompt:document.getElementById('p').value.trim()||'作品集',type:document.getElementById('ptype').value,style:document.getElementById('pstyle').value,layout:document.getElementById('playout').value,color:document.getElementById('pcolor').value,template:document.getElementById('ptemplate').value});slug=j.slug;show(j);}
async function openExample(key){const j=await post('/api/example',{key});slug=j.slug;show(j);}
async function setTemplate(){if(!slug){document.getElementById('msg').textContent='请先生成或打开一个作品集站。';return}
 const j=await post('/api/set-template',{slug,template:document.getElementById('ptemplate').value});show(j);}
async function smart(){const fd=new FormData();
 for(const f of document.getElementById('files').files) fd.append('files',f);
 fd.append('links',document.getElementById('links').value);
 fd.append('note',document.getElementById('note').value);
 fd.append('type',document.getElementById('ptype').value);fd.append('style',document.getElementById('pstyle').value);fd.append('layout',document.getElementById('playout').value);fd.append('template',document.getElementById('ptemplate').value);
 const r=await fetch('/api/smart-build',{method:'POST',body:fd});const j=await r.json();slug=j.slug;show(j);}
async function rev(){const ins=document.getElementById('r').value.trim();if(!slug||!ins)return;
 const j=await post('/api/revise',{slug,instruction:ins});show(j);}
async function addWork(){if(!slug)return;const fd=new FormData();fd.append('slug',slug);
 const f=document.getElementById('wfile').files[0];if(f)fd.append('file',f);
 fd.append('title',document.getElementById('wtitle').value);
 const r=await fetch('/api/add-work',{method:'POST',body:fd});const j=await r.json();show(j);}
async function addInsert(){if(!slug)return;const j=await post('/api/add-insert',{slug,url:document.getElementById('ilink').value});show(j);}
async function genJob(){const fd=new FormData();
 fd.append('prompt',document.getElementById('p').value.trim()||'求职作品集');
 fd.append('type',document.getElementById('ptype').value);fd.append('style',document.getElementById('pstyle').value);
 fd.append('layout',document.getElementById('playout').value);fd.append('color',document.getElementById('pcolor').value);
 fd.append('template',document.getElementById('ptemplate').value);
 fd.append('role',document.getElementById('jrole').value);fd.append('city',document.getElementById('jcity').value);
 fd.append('available',document.getElementById('javailable').value);fd.append('phone',document.getElementById('jphone').value);
 fd.append('wechat',document.getElementById('jwechat').value);fd.append('email',document.getElementById('jemail').value);
 fd.append('headline',document.getElementById('jheadline').value);
 fd.append('awards',document.getElementById('jawards').value);fd.append('recommendations',document.getElementById('jrecs').value);
 const f=document.getElementById('jresume').files[0];if(f)fd.append('resume',f);
 const r=await fetch('/api/generate-job',{method:'POST',body:fd});const j=await r.json();slug=j.slug;show(j);}
async function deploy(){if(!slug){document.getElementById('msg').textContent='请先生成或打开一个网站。';return}
 const j=await post('/api/deploy',{slug,provider:document.getElementById('dprovider').value,token:document.getElementById('dtoken').value,repo:document.getElementById('drepo').value});
 if(j.error){document.getElementById('msg').textContent='部署失败：'+j.error;return}
 document.getElementById('deployed').href=j.url;document.getElementById('deployed').textContent='已部署：'+j.url;
 document.getElementById('msg').textContent=j.note;}
async function setJob(){if(!slug)return;const fd=new FormData();fd.append('slug',slug);
 fd.append('role',document.getElementById('jrole').value);fd.append('city',document.getElementById('jcity').value);
 fd.append('available',document.getElementById('javailable').value);fd.append('phone',document.getElementById('jphone').value);
 fd.append('wechat',document.getElementById('jwechat').value);fd.append('email',document.getElementById('jemail').value);
 fd.append('headline',document.getElementById('jheadline').value);
 fd.append('awards',document.getElementById('jawards').value);fd.append('recommendations',document.getElementById('jrecs').value);
 const f=document.getElementById('jresume').files[0];if(f)fd.append('resume',f);
 const r=await fetch('/api/set-job',{method:'POST',body:fd});const j=await r.json();show(j);}
async function loadPublished(){const r=await fetch('/api/published');const j=await r.json();
 document.getElementById('publist').textContent=j.sites.map(s=>s.title+' · '+s.slug+' · '+s.url+' · '+s.versions+' 版 · 访问 '+s.totalViews+' · 订单 '+s.orders+'（新 '+s.newOrders+'，待处理 '+s.pendingOrders+'）'+(s.domain?' · 域名 '+s.domain+'（'+s.domainStatus+'）':'')).join('\n')||'还没有网站。';}
async function saveSettings(){if(!slug){document.getElementById('msg').textContent='请先生成或打开一个网站。';return}
 const dv=document.getElementById('mdomain').value.trim();
 const body={slug,seoTitle:document.getElementById('mseotitle').value,seoDescription:document.getElementById('mseodesc').value,seoKeywords:document.getElementById('mseokeywords').value,seoOgImage:document.getElementById('mseoog').value,analyticsId:document.getElementById('manaid').value,analyticsKind:document.getElementById('manakind').value};
 if(document.getElementById('mcleardomain').checked)body.domain='';
 else if(dv)body.domain=dv;
 const j=await post('/api/site-settings',body);show(j);}
async function loadStats(){if(!slug)return;const r=await fetch('/api/stats?site='+encodeURIComponent(slug));const j=await r.json();
 document.getElementById('stats').textContent='累计访问 '+j.totalViews+' · 今日 '+j.todayViews+'\n'+j.last7.map(d=>d.date+' '+d.weekday+'：'+d.views).join('\n')+'\n'+j.note;}
async function loadOrders(){if(!slug)return;const r=await fetch('/api/orders?site='+encodeURIComponent(slug));const j=await r.json();
 document.getElementById('orders').innerHTML=j.orders.map(o=>'<div>'+o.time+' · '+(o.name||'')+' '+(o.phone||'')+' '+(o.spec||'')+' ×'+(o.qty||'')+' · '+(o.handled?'已处理':'未处理')+' <button onclick="markHandled('+o.index+',true)">标为已处理</button></div>').join('')||'还没有订单。';updateNavBadge();}
async function markHandled(i,h){const j=await post('/api/mark-handled',{slug,index:i,handled:h});loadOrders();}
function downloadBackup(){if(!slug)return;window.open('/api/backup?site='+encodeURIComponent(slug));}
async function importBackup(){const f=document.getElementById('bfile').files[0];if(!f)return;const fd=new FormData();fd.append('backup',f);fd.append('mode',document.getElementById('bmode').value);fd.append('target',slug);
 const r=await fetch('/api/import-backup',{method:'POST',body:fd});const j=await r.json();if(j.slug)slug=j.slug;show(j);}
async function deleteSite(){if(!slug)return;if(!document.getElementById('delconfirm').checked){document.getElementById('msg').textContent='删除要先勾选确认。';return}
 const j=await post('/api/delete-site',{slug,confirm:true});if(j.error){document.getElementById('msg').textContent='出错：'+j.error;return}document.getElementById('msg').textContent=j.note;slug='';}
function show(j){updateNavBadge();if(j.error){document.getElementById('msg').textContent='出错：'+j.error;return}
 document.getElementById('pv').src=j.url+'?t='+Date.now();
 document.getElementById('dl').href=j.url;document.getElementById('zip').href='/api/export-zip?site='+slug;document.getElementById('csv').href='/api/export?site='+slug;
 document.getElementById('msg').textContent=(j.note||'')+'\n'+(j.report?j.report.map(x=>x.source+' → '+x.dest).join('\n'):'')+'\n第 '+j.version+' 版 · '+j.slug;}
const THINTS={santioni:'漫画叙事风：作品像一格格漫画一样往下讲，带格号与瓶身配色条。',sleepwell:'平静编辑风：深夜蓝底、安静大字，适合睡眠、冥想与慢内容。',renaissance:'文艺复兴画廊风：每件作品是一章，配一幅会缓缓移动的“油画”。',mindmarket:'轻量研究风：干净快速的白底排版，数字与结论先行。',landberg:'开发者作品集风：等宽字体、代码注释感的项目列表。',parpeix:'艺术总监风：超大编号与色块画廊，作品一张比一张大。',furuya:'动效字体风：标题逐字跳动、分类跑马灯、作品像一首首曲目。',namma:'弹性工作室风：网格卡片带弹性悬停动效，工作室站首选。',scout:'电影配置器风：宽银幕 Hero + SCENE 分镜，带规格选择与下单表单。',bruno:'关卡地图风：作品是一关关的旅程，带一张关卡路线图。'};
document.getElementById('ptemplate').addEventListener('change',e=>{document.getElementById('thint').textContent=THINTS[e.target.value]||'';});
function setActiveNav(t){document.querySelectorAll('[data-nav]').forEach(a=>a.classList.toggle('active',a.getAttribute('data-nav')===t));}
async function loadSites(){const r=await fetch('/api/sites');const j=await r.json();
 document.getElementById('sitelist').innerHTML=(j.sites||[]).map(s=>'<div style="margin:6px 0">'+s.title+' · '+s.slug+' · '+(s.kind==='portfolio'?'作品集':'商家')+' · '+s.versions+' 版 <button onclick="openSite(\''+s.slug+'\')">打开</button></div>').join('')||'还没有网站，先生成一个或打开示例站。';}
async function openSite(s){slug=s;document.getElementById('pv').src='/site/'+s;document.getElementById('dl').href='/site/'+s;document.getElementById('zip').href='/api/export-zip?site='+s;document.getElementById('csv').href='/api/export?site='+s;document.getElementById('msg').textContent='已打开：'+s;}
async function updateNavBadge(){try{const r=await fetch('/api/published');const j=await r.json();const n=(j.sites||[]).reduce((a,s)=>a+(s.newOrders||0),0);document.querySelectorAll('.navbadge').forEach(b=>{b.style.display=n?'':'none';b.textContent=n;});}catch(_){}}
async function ensureSite(){if(slug)return slug;const r=await fetch('/api/sites');const j=await r.json();if(!j.sites||!j.sites.length){document.getElementById('msg').textContent='还没有网站，先生成一个或打开示例站。';return null}slug=j.sites[0].slug;document.getElementById('pv').src='/site/'+slug;document.getElementById('dl').href='/site/'+slug;document.getElementById('zip').href='/api/export-zip?site='+slug;document.getElementById('csv').href='/api/export?site='+slug;return slug}
async function agentNav(t){setActiveNav(t);const left=document.querySelector('.left');
 if(t==='home'){left.scrollTo({top:0,behavior:'smooth'});return}
 if(t==='sites'){loadSites();document.getElementById('sec-sites').scrollIntoView({behavior:'smooth'});return}
 if(t==='examples'){document.getElementById('sec-examples').scrollIntoView({behavior:'smooth'});return}
 if(t==='published'){const r=await fetch('/api/published');const j=await r.json();if(!j.sites||!j.sites.length){document.getElementById('msg').textContent='还没有已发布或已部署的网站，先去“我的网站”打开一个站，或生成一个新站。';document.getElementById('sec-sites').scrollIntoView({behavior:'smooth'});loadSites();return}loadPublished();document.getElementById('sec-published').scrollIntoView({behavior:'smooth'});return}
 if(t==='orders'){const s=await ensureSite();if(!s)return;await loadOrders();document.getElementById('sec-orders').scrollIntoView({behavior:'smooth'});return}
 if(t==='manage'){const s=await ensureSite();if(!s)return;await loadStats();document.getElementById('sec-manage').scrollIntoView({behavior:'smooth'});return}}
document.querySelectorAll('[data-nav]').forEach(a=>a.addEventListener('click',()=>agentNav(a.getAttribute('data-nav'))));
(function(){const map={'sec-sites':'sites','sec-examples':'examples','sec-published':'published','sec-orders':'orders','sec-manage':'manage'};const left=document.querySelector('.left');if(!('IntersectionObserver' in window)||!left)return;const obs=new IntersectionObserver(es=>{es.forEach(e=>{if(e.isIntersecting&&map[e.target.id])setActiveNav(map[e.target.id]);}})},{root:left,rootMargin:'-20% 0px -70% 0px'});Object.keys(map).forEach(id=>{const el=document.getElementById(id);if(el)obs.observe(el);});})();
loadSites();updateNavBadge();
</script></body></html>"""


class Handler(BaseHTTPRequestHandler):
    def log_message(self, *a):
        pass

    def _json(self, obj, code=200):
        b = json.dumps(obj, ensure_ascii=False).encode()
        self.send_response(code)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(b)))
        self.end_headers()
        self.wfile.write(b)

    def _read_body(self):
        n = int(self.headers.get("Content-Length", 0) or 0)
        return self.rfile.read(n) if n else b""

    def _read_json(self):
        try:
            return json.loads(self._read_body() or b"{}")
        except Exception:
            return {}

    def do_GET(self):
        u = urlparse(self.path)
        path = unquote(u.path)
        if path == "/":
            b = BUILDER_HTML.encode()
            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Content-Length", str(len(b)))
            self.end_headers()
            self.wfile.write(b)
        elif path == "/api/export":
            slug = parse_qs(u.query).get("site", ["site"])[0]
            b = orders_csv_text(slug).encode("utf-8")
            self.send_response(200)
            self.send_header("Content-Type", "text/csv; charset=utf-8")
            self.send_header("Content-Disposition", 'attachment; filename="orders.csv"')
            self.send_header("Content-Length", str(len(b)))
            self.end_headers()
            self.wfile.write(b)
        elif path == "/api/sites":
            return self._json({"sites": list_all_sites()})
        elif path == "/api/published":
            return self._json({"sites": list_published_sites()})
        elif path == "/api/stats":
            slug = parse_qs(u.query).get("site", [""])[0]
            return self._json(get_site_stats(slug))
        elif path == "/api/orders":
            slug = parse_qs(u.query).get("site", [""])[0]
            cleared = mark_orders_seen(slug)
            rows = list_orders(slug)
            return self._json({"orders": rows,
                               "newOrders": sum(1 for r in rows if not r["seen"]),
                               "pendingOrders": sum(1 for r in rows if not r["handled"]),
                               "cleared": cleared})
        elif path == "/api/backup":
            slug = parse_qs(u.query).get("site", [""])[0]
            try:
                data = export_backup(slug)
            except Exception as e:
                return self._json({"error": str(e)}, 400)
            b = json.dumps(data, ensure_ascii=False, indent=2).encode()
            self.send_response(200)
            self.send_header("Content-Type", "application/json; charset=utf-8")
            self.send_header("Content-Disposition",
                             'attachment; filename="%s-backup.json"' % quote(slug))
            self.send_header("Content-Length", str(len(b)))
            self.end_headers()
            self.wfile.write(b)
        elif path == "/api/export-zip":
            slug = parse_qs(u.query).get("site", ["site"])[0]
            try:
                out = export_site(slug)
            except Exception as e:
                return self._json({"error": str(e)}, 400)
            b = out.read_bytes()
            self.send_response(200)
            self.send_header("Content-Type", "application/zip")
            self.send_header("Content-Disposition",
                             "attachment; filename=\"site.zip\"; filename*=UTF-8''%s" % quote(slug + ".zip"))
            self.send_header("Content-Length", str(len(b)))
            self.end_headers()
            self.wfile.write(b)
        elif path == "/api/examples":
            return self._json({"examples": example_list()})
        elif path == "/api/site":
            slug = parse_qs(u.query).get("slug", [""])[0]
            return self._json(load_meta(slug))
        elif path.startswith("/site/"):
            parts = [p for p in path.split("/")[2:] if p not in ("", ".", "..")]
            if not parts:
                return self.send_error(404)
            slug = parts[0]
            rel = "/".join(parts[1:]) or "index.html"
            base = (SITES / slug).resolve()
            target = (base / rel).resolve()
            if not str(target).startswith(str(base)) or not target.exists() or not target.is_file():
                return self.send_error(404, "site not found")
            b = target.read_bytes()
            mime = mimetypes.guess_type(str(target))[0] or "application/octet-stream"
            self.send_response(200)
            self.send_header("Content-Type", mime + ("; charset=utf-8" if mime.startswith("text/") else ""))
            self.send_header("Content-Length", str(len(b)))
            self.end_headers()
            self.wfile.write(b)
        else:
            self.send_error(404)

    def do_POST(self):
        u = urlparse(self.path)
        ctype = self.headers.get("Content-Type", "")
        if ctype.startswith("multipart/form-data"):
            boundary = ""
            m = re.search(r"boundary=(.+)", ctype)
            if m:
                boundary = m.group(1).strip()
            fields, files = parse_multipart(self._read_body(), boundary)
            data = fields
        else:
            fields, files = {}, []
            data = self._read_json()
        try:
            if u.path == "/api/example":
                slug, n, meta = build_example(data.get("key", ""))
                return self._json({"slug": slug, "version": n, "url": "/site/" + slug,
                                   "note": "示例站已就绪：%s（%s · 作品 %d 件）" % (
                                       meta.get("portfolio", {}).get("title", slug),
                                       DESIGN_TEMPLATES.get(meta.get("portfolio", {}).get("designTemplate", "standard"), ""),
                                       len(meta.get("works", [])))})
            if u.path == "/api/generate":
                prompt = data.get("prompt", "")
                if detect_portfolio(prompt):
                    slug, n, pf, _w = generate_portfolio(prompt)
                    return self._json({"slug": slug, "version": n, "url": "/site/" + slug,
                                       "note": "已生成作品集：%s（%s/%s/%s）" % (pf["title"], pf["type"], pf["style"], pf["layout"])})
                slug, n, plan = generate(prompt)
                return self._json({"slug": slug, "version": n, "url": "/site/" + slug,
                                   "note": "已生成：%s，规格 %s" % (plan["title"], plan["prices"])})
            if u.path == "/api/generate-portfolio":
                slug, n, pf, _w = generate_portfolio(
                    data.get("prompt", ""), data.get("type"), data.get("style"),
                    data.get("layout"), data.get("color"), data.get("title"), data.get("note", ""),
                    design_template=data.get("template") or data.get("designTemplate"))
                return self._json({"slug": slug, "version": n, "url": "/site/" + slug,
                                   "note": "已生成作品集：%s（%s/%s/%s · %s）" % (pf["title"], pf["type"], pf["style"], pf["layout"], DESIGN_TEMPLATES.get(pf.get("designTemplate", "standard"), ""))})
            if u.path == "/api/set-template":
                n, notes = set_template(data.get("slug", ""), data.get("template") or data.get("designTemplate") or "standard")
                return self._json({"slug": data["slug"], "version": n, "url": "/site/" + data["slug"],
                                   "note": "；".join(notes)})
            if u.path == "/api/generate-job":
                import tempfile
                job = {"role": data.get("role", ""), "city": data.get("city", ""),
                       "available": data.get("available", ""), "phone": data.get("phone", ""),
                       "wechat": data.get("wechat", ""), "email": data.get("email", ""),
                       "headline": data.get("headline", ""),
                       "awards": split_lines(data.get("awards", "")),
                       "recommendations": split_lines(data.get("recommendations", ""))}
                tmp = None
                try:
                    if files:
                        tmp = Path(tempfile.mkdtemp(prefix="resume-"))
                        p = tmp / safe_filename(files[0]["filename"] or "resume.pdf")
                        p.write_bytes(files[0]["data"])
                        job["resumePath"] = str(p)
                        job["resumeName"] = files[0]["filename"]
                    slug, n, pf, _w = generate_portfolio(
                        data.get("prompt", "") or "求职作品集", data.get("type") or None,
                        data.get("style") or None, data.get("layout") or None,
                        data.get("color") or None, data.get("title") or None,
                        data.get("note", ""), job=job,
                        design_template=data.get("template") or data.get("designTemplate"))
                    meta = load_meta(slug)
                    featured = sum(1 for w in meta.get("works", []) if w.get("featured"))
                    note = "已生成求职作品集：%s（精选 %d 件）" % (pf["title"], featured)
                    warn = job_featured_warning(meta)
                    if warn:
                        note += "；" + warn
                    return self._json({"slug": slug, "version": n, "url": "/site/" + slug, "note": note})
                finally:
                    if tmp is not None:
                        shutil.rmtree(str(tmp), ignore_errors=True)
            if u.path == "/api/set-job":
                import tempfile
                slug = data.get("slug", "")
                updates = {k: data.get(k, "") for k in
                           ("role", "city", "available", "phone", "wechat", "email", "headline")}
                if data.get("awards") not in (None, ""):
                    updates["awards"] = split_lines(data.get("awards", ""))
                if data.get("recommendations") not in (None, ""):
                    updates["recommendations"] = split_lines(data.get("recommendations", ""))
                tmp = None
                try:
                    resume_path = resume_name = None
                    if files:
                        tmp = Path(tempfile.mkdtemp(prefix="resume-"))
                        p = tmp / safe_filename(files[0]["filename"] or "resume.pdf")
                        p.write_bytes(files[0]["data"])
                        resume_path, resume_name = str(p), files[0]["filename"]
                    n, notes = set_job_profile(slug, updates, resume_path, resume_name)
                    return self._json({"slug": slug, "version": n, "url": "/site/" + slug,
                                       "note": "；".join(notes)})
                finally:
                    if tmp is not None:
                        shutil.rmtree(str(tmp), ignore_errors=True)
            if u.path == "/api/revise":
                n, notes = revise(data.get("slug", ""), data.get("instruction", ""))
                return self._json({"slug": data["slug"], "version": n, "url": "/site/" + data["slug"],
                                   "note": "；".join(notes)})
            if u.path == "/api/deploy":
                try:
                    url, name = deploy_site(data.get("slug", ""), data.get("provider", "netlify"),
                                            data.get("token", ""), data.get("repo", "") or None)
                except DeployError as e:
                    return self._json({"error": str(e)}, 400)
                meta = load_meta(data.get("slug", ""))
                return self._json({"slug": data.get("slug", ""), "version": len(meta.get("versions", [])),
                                   "url": "/site/" + data.get("slug", ""),
                                   "deploy_url": url,
                                   "note": "已部署到 %s：%s，微信可打开；重新部署更新同一个地址。" % (data.get("provider", "netlify"), url)})
            if u.path == "/api/order":
                n = append_order(data)
                return self._json({"ok": True, "orders": n})
            if u.path == "/api/visit":
                site = (data.get("site", "") or "").strip("/").split("/")[-1] or ""
                total = record_visit(site)
                return self._json({"ok": True, "totalViews": total})
            if u.path == "/api/site-settings":
                n, settings, note = set_site_settings(
                    data.get("slug", ""), domain=data.get("domain"),
                    seo_title=data.get("seoTitle"), seo_description=data.get("seoDescription"),
                    seo_keywords=data.get("seoKeywords"), seo_og_image=data.get("seoOgImage"),
                    analytics_id=data.get("analyticsId"),
                    analytics_kind=data.get("analyticsKind"))
                return self._json({"slug": data["slug"], "version": n,
                                   "url": "/site/" + data["slug"], "settings": settings,
                                   "note": note})
            if u.path == "/api/mark-handled":
                pending, new = mark_order_handled(data.get("slug", ""), int(data.get("index", -1)),
                                                  bool(data.get("handled", True)))
                return self._json({"ok": True, "pendingOrders": pending, "newOrders": new})
            if u.path == "/api/delete-site":
                slug = delete_site(data.get("slug", ""), bool(data.get("confirm", False)))
                return self._json({"ok": True, "slug": slug, "note": "已删除项目：%s" % slug})
            if u.path == "/api/import-backup":
                import tempfile
                if not files:
                    return self._json({"error": "请先选择备份文件（.json）。"}, 400)
                tmp = Path(tempfile.mkdtemp(prefix="import-backup-"))
                try:
                    p = tmp / safe_filename(files[0]["filename"] or "backup.json")
                    p.write_bytes(files[0]["data"])
                    slug, mode = import_backup(str(p), data.get("mode", "new"),
                                               data.get("target") or None)
                    return self._json({"slug": slug, "version": 1, "url": "/site/" + slug,
                                       "note": "已从备份恢复：%s（%s）" % (
                                           slug, "导入为新网站" if mode == "new" else "覆盖当前网站")})
                finally:
                    shutil.rmtree(str(tmp), ignore_errors=True)
            if u.path == "/api/smart-build":
                import tempfile
                tmp = Path(tempfile.mkdtemp(prefix="smart-build-"))
                try:
                    saved = []
                    for f in files:
                        p = tmp / safe_filename(f["filename"] or "file")
                        p.write_bytes(f["data"])
                        saved.append(str(p))
                    links = [l.strip() for l in data.get("links", "").splitlines() if l.strip()]
                    slug, n, report, _m = smart_build(
                        saved, links, data.get("note", ""), data.get("type") or None,
                        data.get("style") or None, data.get("layout") or None,
                        data.get("color") or None, data.get("title") or None,
                        design_template=data.get("template") or data.get("designTemplate"))
                    return self._json({"slug": slug, "version": n, "url": "/site/" + slug,
                                       "note": "一键识别完成：作品 %d 件，插入 %d 条" % (
                                           len(_m.get("works", [])), len(_m.get("inserts", []))),
                                       "report": report})
                finally:
                    shutil.rmtree(str(tmp), ignore_errors=True)
            if u.path == "/api/add-work":
                import tempfile
                slug = data.get("slug", "")
                if files:
                    tmp = Path(tempfile.mkdtemp(prefix="add-work-"))
                    try:
                        p = tmp / safe_filename(files[0]["filename"] or "file")
                        p.write_bytes(files[0]["data"])
                        n, work = add_work(slug, data.get("title") or None, file_path=str(p))
                    finally:
                        shutil.rmtree(str(tmp), ignore_errors=True)
                else:
                    n, work = add_work(slug, data.get("title") or None,
                                       url=data.get("url", ""), kind="link")
                return self._json({"slug": slug, "version": n, "url": "/site/" + slug,
                                   "note": "已加作品：%s" % work["title"]})
            if u.path == "/api/add-insert":
                slug = data.get("slug", "")
                n, ins = add_insert(slug, "link", url=data.get("url", ""),
                                    title=data.get("title") or data.get("url", ""))
                return self._json({"slug": slug, "version": n, "url": "/site/" + slug,
                                   "note": "已加插入：%s" % ins["title"]})
            if u.path == "/api/set-options":
                n, applied = set_options(data.get("slug", ""), data.get("options", {}))
                return self._json({"slug": data["slug"], "version": n, "url": "/site/" + data["slug"],
                                   "note": "已改选项：" + "；".join(applied)})
            if u.path == "/api/remove-work":
                n = remove_work(data.get("slug", ""), data.get("ident", ""))
                return self._json({"slug": data["slug"], "version": n, "url": "/site/" + data["slug"],
                                   "note": "已删除作品"})
            return self.send_error(404)
        except Exception as e:
            return self._json({"error": str(e)}, 400)


def main():
    ap = argparse.ArgumentParser(description="一键建站Agent v11：作品集优先，求职模式，20 套网站模板，Agent 导航栏，一键真部署，发布后管理，一句话 / 一键识别建站")
    ap.add_argument("prompt", nargs="?", help="一句话需求，如：做个卖橙子的页面，10斤59，20斤99")
    ap.add_argument("--revise", help="定点修改当前网站，如：换成绿色")
    ap.add_argument("--site", help="站点 slug（配合 --revise / --add-work 等）")
    ap.add_argument("--serve", action="store_true", help="启动网页版")
    ap.add_argument("--port", type=int, default=8000)
    ap.add_argument("--portfolio", action="store_true", help="按作品集生成")
    ap.add_argument("--type", dest="ptype", choices=PORTFOLIO_TYPES, help="作品集类型")
    ap.add_argument("--style", choices=PORTFOLIO_STYLES, help="作品集风格")
    ap.add_argument("--layout", choices=PORTFOLIO_LAYOUTS, help="作品集版式")
    ap.add_argument("--color", choices=COLORS, help="主色（10 种）")
    ap.add_argument("--template", dest="template",
                    choices=["standard", "resume", "simplefolio", "academic", "bootstrap-resume", "three-col", "vast", "norris", "lama", "bulgari", "santioni", "sleepwell", "renaissance", "mindmarket", "landberg", "parpeix", "furuya", "namma", "scout", "bruno"],
                    help="网站模板：standard 经典作品集模板 / resume 简历模板 · 冰蓝宣言风 / simplefolio 极简开发者风 / academic 学术 CV 风 / bootstrap-resume 侧边栏简历风 / three-col 三列作品集画廊风 / vast 全屏影像风 / norris 杂志编辑风 / lama 获奖作品集风 / bulgari 章节探索风 / santioni 漫画叙事风 / sleepwell 平静编辑风 / renaissance 文艺复兴画廊风 / mindmarket 轻量研究风 / landberg 开发者作品集风 / parpeix 艺术总监风 / furuya 动效字体风 / namma 弹性工作室风 / scout 电影配置器风 / bruno 关卡地图风")
    ap.add_argument("--design-template", dest="template",
                    choices=["standard", "resume", "simplefolio", "academic", "bootstrap-resume", "three-col", "vast", "norris", "lama", "bulgari", "santioni", "sleepwell", "renaissance", "mindmarket", "landberg", "parpeix", "furuya", "namma", "scout", "bruno"],
                    help="同 --template")
    ap.add_argument("--set-template", dest="set_template",
                    choices=["standard", "resume", "simplefolio", "academic", "bootstrap-resume", "three-col", "vast", "norris", "lama", "bulgari", "santioni", "sleepwell", "renaissance", "mindmarket", "landberg", "parpeix", "furuya", "namma", "scout", "bruno"],
                    help="切换已有作品集站的网站模板（配合 --site）")
    ap.add_argument("--title", help="站点标题")
    ap.add_argument("--tagline", help="副标题")
    ap.add_argument("--about", help="关于我文字")
    ap.add_argument("--awards", help="获奖，用 ; 分隔")
    ap.add_argument("--hero-align", choices=["center", "left"], help="头图标题对齐")
    ap.add_argument("--heading-font", choices=["serif", "sans"], help="标题字体")
    ap.add_argument("--work-card", choices=["rounded", "borderless", "polaroid"], help="作品卡片样式")
    ap.add_argument("--no-about", action="store_true", help="不显示关于我")
    ap.add_argument("--no-awards", action="store_true", help="不显示获奖")
    ap.add_argument("--no-contact", action="store_true", help="不显示联系表单")
    ap.add_argument("--job", dest="job", action="store_true", help="求职模式：生成求职作品集")
    ap.add_argument("--job-mode", dest="job", action="store_true", help="同 --job")
    ap.add_argument("--set-job", action="store_true", help="更新已有作品集站的求职资料")
    ap.add_argument("--role", default="", help="求职：应聘岗位")
    ap.add_argument("--city", default="", help="求职：城市")
    ap.add_argument("--available", default="", help="求职：到岗时间")
    ap.add_argument("--phone", default="", help="求职：电话")
    ap.add_argument("--wechat", default="", help="求职：微信")
    ap.add_argument("--email", default="", help="求职：邮箱")
    ap.add_argument("--headline", default="", help="求职：头图定位句")
    ap.add_argument("--resume", help="求职：PDF 简历文件路径")
    ap.add_argument("--recommendation", dest="recommendation", action="append", default=[], help="求职：推荐语，可重复")
    ap.add_argument("--smart-build", nargs="*", metavar="FILE",
                    help="一键识别建站：多个文件（图片/视频/PDF/文档）")
    ap.add_argument("--links", nargs="*", default=[], help="一键识别用的链接（多个）")
    ap.add_argument("--note", default="", help="一键识别 / 作品集的补充说明")
    ap.add_argument("--add-work", action="store_true", help="给站点加一件作品")
    ap.add_argument("--work-title", help="作品标题")
    ap.add_argument("--work-file", help="作品文件路径（图片/视频）")
    ap.add_argument("--work-url", default="", help="作品链接")
    ap.add_argument("--work-caption", default="", help="作品说明")
    ap.add_argument("--add-insert", action="store_true", help="给站点加一条插入")
    ap.add_argument("--insert-kind", default="link", choices=["link", "image", "video", "file"])
    ap.add_argument("--insert-title", help="插入标题")
    ap.add_argument("--insert-url", default="", help="插入链接")
    ap.add_argument("--insert-file", help="插入文件路径")
    ap.add_argument("--remove-work", help="按标题或 id 删除一件作品")
    ap.add_argument("--option", dest="options", action="append", default=[],
                    help="改作品集选项，可重复：--option heroAlign=left --option workCard=polaroid")
    ap.add_argument("--set-options", dest="options", action="append", default=[],
                    help="同 --option")
    ap.add_argument("--export", action="store_true", help="把站点打成 zip（含 assets）")
    ap.add_argument("--deploy", action="store_true", help="一键真部署当前站点到 Netlify / Vercel / GitHub Pages")
    ap.add_argument("--provider", choices=["netlify", "vercel", "github"], default="netlify",
                    help="部署平台（默认 netlify）")
    ap.add_argument("--token", default="", help="平台 Token（也可配环境变量，见 --deploy 说明）")
    ap.add_argument("--repo", default="", help="GitHub 部署时的仓库名（可空，默认用站点名）")
    ap.add_argument("--list", action="store_true", help="列出已有站点")
    ap.add_argument("--example", choices=["橙子", "花店", "作品集", "吴鸿作品集"],
                    help="生成一个真实示例站：橙子 / 花店 / 作品集（吴鸿作品集）")
    ap.add_argument("--list-examples", action="store_true", help="列出 3 个真实示例站")
    ap.add_argument("--list-published", action="store_true", help="列出已发布站（状态/链接/访问/订单）")
    ap.add_argument("--site-stats", action="store_true", help="看一个站的访问统计（配合 --site）")
    ap.add_argument("--set-domain", default=None, help="给站点设自定义域名（配合 --site），如 www.example.com")
    ap.add_argument("--seo-title", default=None, help="SEO 标题（配合 --site）")
    ap.add_argument("--seo-description", default=None, help="SEO 描述（配合 --site）")
    ap.add_argument("--seo-keywords", default=None, help="SEO 关键词，逗号分隔（配合 --site）")
    ap.add_argument("--seo-og-image", default=None, help="SEO 分享图地址（配合 --site）")
    ap.add_argument("--analytics-id", default=None, help="统计 ID：GA 填 G-XXXX，Plausible 填域名（配合 --site）")
    ap.add_argument("--analytics-kind", default="ga", choices=["ga", "plausible"], help="统计类型（默认 ga）")
    ap.add_argument("--record-visit", action="store_true", help="给站点记一次访问（配合 --site）")
    ap.add_argument("--orders", action="store_true", help="列出一个站的订单并清未读（配合 --site）")
    ap.add_argument("--mark-handled", type=int, default=None, help="把第 N 条订单标为已处理（配合 --site，从 0 数）")
    ap.add_argument("--backup", action="store_true", help="导出整个项目备份 JSON（配合 --site）")
    ap.add_argument("--import-backup", default=None, help="从备份文件恢复，填备份 JSON 路径")
    ap.add_argument("--import-mode", default="new", choices=["new", "overwrite"],
                    help="导入方式：new 导入为新网站（默认），overwrite 覆盖当前网站（配合 --site）")
    ap.add_argument("--delete-site", default=None, help="删除整个项目，填站点名（必须同时加 --yes 二次确认）")
    ap.add_argument("--yes", action="store_true", help="二次确认（如删除项目）")
    args = ap.parse_args()

    def portfolio_options():
        opts = {}
        if args.hero_align:
            opts["heroAlign"] = args.hero_align
        if args.heading_font:
            opts["headingFont"] = args.heading_font
        if args.work_card:
            opts["workCard"] = args.work_card
        if args.tagline:
            opts["tagline"] = args.tagline
        if args.about:
            opts["about"] = args.about
        if args.awards:
            opts["awards"] = [a.strip() for a in args.awards.split(";") if a.strip()]
        if args.no_about:
            opts["showAbout"] = False
        if args.no_awards:
            opts["showAwards"] = False
        if args.no_contact:
            opts["showContact"] = False
        return opts

    if args.serve or (not any([args.prompt, args.revise, args.smart_build is not None,
                               args.add_work, args.add_insert, args.remove_work,
                               args.options, args.export, args.deploy, args.list, args.portfolio, args.job, args.set_job,
                               args.set_template, args.example, args.list_examples,
                               args.list_published, args.site_stats, args.set_domain is not None,
                               args.seo_title is not None, args.seo_description is not None,
                               args.seo_keywords is not None, args.seo_og_image is not None,
                               args.analytics_id is not None, args.record_visit, args.orders,
                               args.mark_handled is not None, args.backup, args.import_backup,
                               args.delete_site])):
        srv = ThreadingHTTPServer(("127.0.0.1", args.port), Handler)
        print("一键建站Agent v11 已启动：http://127.0.0.1:%d" % args.port)
        print("在网页里输一句话就能生成网站；“一键识别建站”可一次上传多个文件+链接；订单自动进 sites/<站点>/orders.csv")
        srv.serve_forever()
    elif args.deploy:
        if not args.site:
            print("请加 --site <站点>，如：python3 agent.py --deploy --provider github --site 橙子 --token <Token>")
            raise SystemExit(2)
        try:
            url, name = deploy_site(args.site, args.provider, args.token, args.repo or None)
        except DeployError as e:
            print("部署失败：%s" % e)
            raise SystemExit(1)
        print("已部署到 %s：%s" % (args.provider, url))
        print("这个链接是长久链接，微信能打开；改完再跑一次同一条命令，更新同一个地址。")
        print("Token 没有存下来，下次部署要重新粘贴，或配环境变量 %s。" % DEPLOY_TOKEN_ENVS[args.provider])
    elif args.smart_build is not None:
        slug, n, report, meta = smart_build(
            args.smart_build, args.links, args.note, args.ptype, args.style,
            args.layout, args.color, args.title, design_template=args.template)
        print("已生成作品集：第 %d 版 · %s" % (n, meta["portfolio"]["title"]))
        print("文件：sites/%s/index.html（图片/附件在 sites/%s/assets/，相对引用，离线可用）" % (slug, slug))
        print("分类报告：")
        for r in report:
            print("  %s -> %s · %s" % (r["source"], r["dest"], r["title"]))
        print("本地预览：python3 agent.py --serve 后打开 http://127.0.0.1:8000/site/%s" % slug)
    elif args.list:
        for d in sorted(SITES.iterdir()) if SITES.exists() else []:
            if d.is_dir():
                m = load_meta(d.name)
                print("%s · %s · %d 版 · 作品 %d 件 · 插入 %d 条" % (
                    d.name, m.get("kind"), len(m.get("versions", [])),
                    len(m.get("works", [])), len(m.get("inserts", []))))
    elif args.list_examples:
        for e in example_list():
            print("%s · %s · %s · %s" % (e["key"], e["title"], e["templateName"], e["desc"]))
    elif args.list_published:
        for s in list_published_sites():
            print("%s · %s · %s · %d 版 · 访问 %d · 订单 %d（新 %d，待处理 %d）%s" % (
                s["slug"], s["title"], s["url"], s["versions"], s["totalViews"],
                s["orders"], s["newOrders"], s["pendingOrders"],
                (" · 域名 %s（%s）" % (s["domain"], s["domainStatus"])) if s["domain"] else ""))
    elif args.site_stats:
        st = get_site_stats(args.site)
        print("%s · 累计访问 %d · 今日 %d" % (args.site, st["totalViews"], st["todayViews"]))
        for d in st["last7"]:
            print("  %s %s：%d" % (d["date"], d["weekday"], d["views"]))
        print(st["note"])
    elif (args.set_domain is not None or args.seo_title is not None or args.seo_description is not None
          or args.seo_keywords is not None or args.seo_og_image is not None
          or args.analytics_id is not None):
        n, settings, note = set_site_settings(
            args.site, domain=args.set_domain, seo_title=args.seo_title,
            seo_description=args.seo_description, seo_keywords=args.seo_keywords,
            seo_og_image=args.seo_og_image, analytics_id=args.analytics_id,
            analytics_kind=args.analytics_kind)
        print("发布设置已保存：第 %d 版 · %s" % (n, args.site))
        print(note)
        if settings.get("domain"):
            print("域名：%s（%s）" % (settings["domain"], settings.get("domain_status", "")))
    elif args.record_visit:
        print("已记一次访问：%s 累计 %d" % (args.site, record_visit(args.site)))
    elif args.orders:
        cleared = mark_orders_seen(args.site)
        rows = list_orders(args.site)
        print("%s · 订单 %d 条（打开列表已清未读 %d 条）" % (args.site, len(rows), cleared))
        for r in rows:
            print("  [%d] %s · %s · %s · %s ×%s · %s · %s" % (
                r["index"], r["time"], r["name"], r["phone"], r["spec"], r["qty"],
                r["address"], "已处理" if r["handled"] else "未处理"))
    elif args.mark_handled is not None:
        pending, new = mark_order_handled(args.site, args.mark_handled)
        print("已标记：第 %d 条订单已处理 · 待处理 %d 条 · 新订单 %d 条" % (
            args.mark_handled, pending, new))
    elif args.backup:
        out = write_backup(args.site)
        print("备份已导出：%s" % out)
        print("恢复：python3 agent.py --import-backup %s --import-mode new" % out)
    elif args.import_backup:
        slug, mode = import_backup(args.import_backup, args.import_mode, args.site)
        print("已从备份恢复：%s（%s）" % (slug, "导入为新网站" if mode == "new" else "覆盖当前网站"))
        print("文件：sites/%s/index.html" % slug)
    elif args.delete_site:
        if not args.yes:
            print("删除项目要二次确认：请加上 --yes 再跑一次。")
            raise SystemExit(2)
        delete_site(args.delete_site, confirm=True)
        print("已删除项目：%s" % args.delete_site)
    elif args.example:
        slug, n, meta = build_example(args.example)
        print("示例站已就绪：第 %d 版 · %s（%s · 作品 %d 件）" % (
            n, meta.get("portfolio", {}).get("title", slug),
            DESIGN_TEMPLATES.get(meta.get("portfolio", {}).get("designTemplate", "standard"), ""),
            len(meta.get("works", []))))
        print("文件：sites/%s/index.html" % slug)
        print("本地预览：python3 agent.py --serve 后打开 http://127.0.0.1:8000/site/%s" % slug)
    elif args.export:
        out = export_site(args.site)
        print("已导出：%s" % out)
        print("把 zip 解压后整个文件夹放到静态托管即可；只拷 index.html 一个文件时图片带不走。")
    elif args.add_work:
        n, work = add_work(args.site, args.work_title, file_path=args.work_file,
                           url=args.work_url, caption=args.work_caption)
        print("已加作品：第 %d 版 · %s" % (n, work["title"]))
    elif args.add_insert:
        n, ins = add_insert(args.site, args.insert_kind, args.insert_title,
                            args.insert_url, args.insert_file)
        print("已加插入：第 %d 版 · %s" % (n, ins["title"]))
    elif args.remove_work:
        n = remove_work(args.site, args.remove_work)
        print("已删除作品：第 %d 版" % n)
    elif args.options:
        opts = {}
        for kv in args.options:
            if "=" in kv:
                k, v = kv.split("=", 1)
                opts[k] = v
        n, applied = set_options(args.site, opts)
        print("已改选项：第 %d 版 · %s" % (n, "；".join(applied)))
    elif args.set_job:
        updates = {k: getattr(args, k) for k in
                   ("role", "city", "available", "phone", "wechat", "email", "headline")}
        if args.awards is not None:
            updates["awards"] = [a.strip() for a in args.awards.split(";") if a.strip()]
        if args.recommendation:
            updates["recommendations"] = list(args.recommendation)
        n, notes = set_job_profile(args.site, updates, args.resume,
                                   Path(args.resume).name if args.resume else None)
        print("已更新求职资料：第 %d 版 · %s" % (n, "；".join(notes)))
        print("预览：sites/%s/index.html" % args.site)
    elif args.set_template:
        n, notes = set_template(args.site, args.set_template)
        print("已切换模板：第 %d 版 · %s" % (n, "；".join(notes)))
        print("预览：sites/%s/index.html" % args.site)
    elif args.revise:
        n, notes = revise(args.site, args.revise)
        print("已改版：第 %d 版 · %s" % (n, "；".join(notes)))
        print("预览：sites/%s/index.html" % args.site)
    elif args.portfolio or args.job or detect_portfolio(args.prompt or "", args):
        job = None
        if args.job:
            job = {"role": args.role, "city": args.city, "available": args.available,
                   "phone": args.phone, "wechat": args.wechat, "email": args.email,
                   "headline": args.headline,
                   "awards": [a.strip() for a in (args.awards or "").split(";") if a.strip()],
                   "recommendations": list(args.recommendation or [])}
            if args.resume:
                job["resumePath"] = args.resume
                job["resumeName"] = Path(args.resume).name
        slug, n, pf, works = generate_portfolio(
            args.prompt or "", args.ptype, args.style, args.layout, args.color,
            args.title, args.note, portfolio_options(), job=job,
            design_template=args.template)
        print("已生成作品集：第 %d 版 · %s（%s/%s/%s，作品 %d 件 · %s）" % (
            n, pf["title"], pf["type"], pf["style"], pf["layout"], len(works),
            DESIGN_TEMPLATES.get(pf.get("designTemplate", "standard"), "")))
        if job:
            print("求职模式：定位句“%s”，精选作品 %d 件" % (
                (load_meta(slug).get("job") or {}).get("headline", ""),
                sum(1 for w in works if w.get("featured"))))
            warn = job_featured_warning(load_meta(slug))
            if warn:
                print(warn)
        print("文件：sites/%s/index.html" % slug)
        print("本地预览：python3 agent.py --serve 后打开 http://127.0.0.1:8000/site/%s" % slug)
    elif args.prompt:
        slug, n, plan = generate(args.prompt)
        print("已生成：第 %d 版 · %s" % (n, plan["title"]))
        print("文件：sites/%s/index.html" % slug)
        print("本地预览：python3 agent.py --serve 后打开 http://127.0.0.1:8000/site/%s" % slug)
    else:
        ap.print_help()


if __name__ == "__main__":
    main()
