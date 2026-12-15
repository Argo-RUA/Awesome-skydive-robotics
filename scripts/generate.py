"""Render the two catalog views and the backward-compatible JSON export."""
import html
import json
import re
from string import Template

from .catalog import ROOT, RUNS

PAGES = {"en": "README.md", "zh": "README.zh-CN.md"}
SECTIONS = {
    "project": ("Projects", "项目"),
    "experiment": ("Experiments", "实验记录"),
    "failure": ("Failure cases", "失败案例"),
    "video": ("Videos", "视频"),
    "prompt": ("Prompts", "提示词"),
    "paper": ("Papers", "论文"),
    "benchmark": ("Benchmarks and evaluation", "基准与评测"),
    "dataset": ("Datasets", "数据集"),
    "guide": ("Guides", "使用指南"),
    "tool": ("Tools", "工具"),
}
LABELS = {
    "instructions": ("Instructions", "操作说明"), "demonstrated": ("Author demo", "作者演示"),
    "reproduced": ("Independent run", "独立复现"), "benchmarked": ("Scored run", "量化评测"),
    "related": ("Background", "背景资料"), "demo": ("Try it", "在线体验"),
    "preview": ("Preview", "画面预览"), "protocol": ("Protocol", "评测规则"),
    "paper": ("Paper", "论文"), "video": ("Watch", "视频"),
    "code": ("Code", "代码"), "dataset": ("Data", "数据"),
    "simulation": ("Simulation", "仿真"), "hardware": ("Hardware", "真机"),
    "success": ("Success", "成功"), "failure": ("Failure", "失败"),
    "timeout": ("Timeout", "超时"), "interrupted": ("Interrupted", "中断"),
    "unknown": ("Unknown", "未确定"),
}
ZH_TAGS = {
    "single-arm": "单臂", "dual-arm": "双臂", "humanoid": "人形机器人",
    "quadruped": "四足机器人", "mobile-robot": "移动机器人", "drone": "无人机",
    "dexterous-hand": "灵巧手", "keyboard": "键盘", "mouse": "鼠标",
    "gui": "图形界面", "teleoperation": "遥操作",
}


def plain(text):
    """Treat submitted descriptions as plain text, including inside GFM tables."""
    return re.sub(r"([\\|\[\]*_~\x60])", r"\\\1", html.escape(text, quote=False))


def description(item, lang):
    texts = item["description"]
    if lang in texts:
        return plain(texts[lang])
    other = "zh" if lang == "en" else "en"
    return f"({other.upper()}) {plain(texts[other])}"


def link(item):
    return f"[{plain(item['name'])}]({item['url']})"


def links(item, field, zh):
    return [f"[{LABELS[label][zh]}]({url})" for label, url in item.get(field, {}).items()]


def details(item, lang, by_id):
    zh = lang == "zh"
    fields = []
    if "project" in item:
        fields.append(link(by_id[item["project"]]))
    if item["kind"] in RUNS:
        trial = item["trial"]
        fields.append("**" + LABELS[trial["outcome"]][zh] + "**")
        fields.append(("人工干预 " if zh else "Interventions ") + str(trial["interventions"]))
    fields += links(item, "links", zh) + links(item, "evidence", zh)
    fields.append(f"[{'记录' if zh else 'Entry'}]({item['source']})")
    return " · ".join(fields)


def section(kind, group, lang, by_id):
    zh = lang == "zh"
    title = SECTIONS[kind][zh]
    lines = [f"## {title}", ""]
    if kind == "project":
        lines.extend(["| 项目 | 环境与操作 | 任务 | 入口与证据 |" if zh else
                      "| Project | Setup & input | Task | Links & evidence |",
                      "| --- | --- | --- | --- |"])
    for item in group:
        info = details(item, lang, by_id)
        summary = description(item, lang)
        if kind == "project":
            env = [LABELS[e][zh] for e in item["environment"]]
            tags = item["embodiment"] + item["controls"]
            setup = " · ".join(env + [ZH_TAGS.get(t, t) if zh else t for t in tags])
            lines.append(f"| **{link(item)}** | {setup} | {summary} | {info} |")
        else:
            lines.append(f"- **{link(item)}** — {summary}<br>\n  {info}")
    return "\n".join(lines)


def render(items, lang):
    zh = lang == "zh"
    by_id = {item["id"]: item for item in items}
    active = [x for x in items if "related" not in x["evidence"]]
    recent = []
    for item in active[:3]:
        if not recent or item["added"] != recent[-1][0]:
            recent.append((item["added"], []))
        recent[-1][1].append(link(item))
    sections = []
    nav = []
    for kind, titles in SECTIONS.items():
        group = [x for x in items if x["kind"] == kind]
        if group:
            nav.append(f"[{titles[zh]} ({len(group)})](#{titles[zh].lower().replace(' ', '-')})")
            sections.append(section(kind, group, lang, by_id))
    template = (ROOT / "templates" / PAGES[lang]).read_text(encoding="utf-8")
    return Template(template).substitute(
        total=len(items), active=len(active), background=len(items)-len(active),
        recent=" · ".join(day + " " + " / ".join(rows) for day, rows in recent)
        or ("暂无记录" if zh else "No entries yet"),
        nav=" · ".join(nav), sections="\n\n".join(sections),
    )


def export(item):
    # Retain the original flat fields for readers of data/resources.json.
    entry = item.copy()
    kind = item["kind"]
    if kind == "project":
        category = item["environment"][0]
    elif kind in {"benchmark", "paper"}:
        category = "research"
    elif kind == "tool":
        category = "building"
    else:
        category = kind
    entry["category"] = category
    for lang in PAGES:
        entry[lang] = item["description"].get(lang) or next(iter(item["description"].values()))
    return entry


def outputs(items):
    pages = {name: render(items, lang) for lang, name in PAGES.items()}
    pages["data/resources.json"] = json.dumps(
        [export(x) for x in items], indent=2, ensure_ascii=False, allow_nan=False
    ) + "\n"
    return pages
