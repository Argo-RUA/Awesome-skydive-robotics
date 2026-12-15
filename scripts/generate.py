"""Render the two catalog views and the backward-compatible JSON export."""
import html
import json
import re
from string import Template
from urllib.parse import urlsplit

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
RESULTS = {
    "success": ("Success", "成功"), "failure": ("Failure", "失败"),
    "timeout": ("Timeout", "超时"), "interrupted": ("Interrupted", "中断"),
    "unknown": ("Unknown", "未确定"),
}
EVIDENCE = {
    "instructions": ("Setup", "操作说明"), "demonstrated": ("Author demo", "作者演示"),
    "reproduced": ("Independent run", "独立复现"), "benchmarked": ("Scores", "量化评测"),
}
VIDEO_HOSTS = {
    "x.com": "X", "twitter.com": "X", "github.com": "GitHub",
    "xiaohongshu.com": "小红书", "xhslink.com": "小红书",
    "youtube.com": "YouTube", "youtu.be": "YouTube", "bilibili.com": "Bilibili",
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


def title(item, lang):
    return item.get("name_zh", item["name"]) if lang == "zh" else item["name"]


def link(item, lang):
    return f"[{plain(title(item, lang))}]({item['url']})"


def grid(cards):
    """Two clickable previews per row, with a text action for blocked images."""
    rows = ["<table>"]
    for i in range(0, len(cards), 2):
        rows.append("<tr>")
        pair = cards[i:i+2]
        for card in pair:
            size = 'width="50%"' if len(pair) == 2 else 'colspan="2"'
            rows.append(f'<td {size} valign="top">{card}</td>')
        rows.append("</tr>")
    return "\n".join([*rows, "</table>"])


def anchor(url, label):
    return f'<a href="{html.escape(url)}">{html.escape(label)}</a>'


def card(item, lang):
    zh = lang == "zh"
    dest = item["url"]
    name = title(item, lang)
    demo = item.get("links", {}).get("demo")
    text = item["description"]
    caption = html.escape(text.get(lang) or ("(EN) " + text["en"] if zh else "(ZH) " + text["zh"]))
    if item["kind"] == "project":
        src = item["image"]
        dest = demo or item["evidence"].get("instructions", item["url"])
        heading = anchor(item["url"], name)
        action = ("进入仿真" if zh else "Launch simulator") if demo else (
            "查看操作方法" if zh else "See controls")
        footer = anchor(dest, action + " →")
    else:
        src = item["illustration"]
        heading = anchor(dest, "▶ " + name)
        footer = anchor(demo, "自己试试 →" if zh else "Try the task →") if demo else ""
    return (f'<a href="{html.escape(dest)}"><img src="{html.escape(src)}" alt="{html.escape(name)}" '
            f'width="100%"></a><br><b>{heading}</b>　{footer}<br>{caption}')


def line(item, lang):
    zh = lang == "zh"
    title = link(item, lang)
    if item["kind"] == "video":
        host = urlsplit(item["url"]).hostname.removeprefix("www.")
        title = f"▶ {title} · {VIDEO_HOSTS.get(host, host)}"
    if item["kind"] in RUNS:
        trial = item["trial"]
        outcome = RESULTS[trial["outcome"]][zh]
        assists = ("人工干预 " if zh else "Interventions ") + str(trial["interventions"])
        title += f" · **{outcome}** · {assists}"
    info = [f"[{EVIDENCE[k][zh]}]({v})" for k, v in item["evidence"].items()
            if k in EVIDENCE and v != item["url"] and item["kind"] != "prompt"]
    demo = item.get("links", {}).get("demo")
    if demo:
        info.append(f"[{'试一试' if zh else 'Try it'}]({demo})")
    extra = " · " + " · ".join(info) if info else ""
    return f"- {title} — {description(item, lang)}{extra}"


def listing(group, lang, heading):
    if not group:
        return ""
    return heading + "\n\n" + "\n".join(line(x, lang) for x in group)


def render(items, lang):
    zh = lang == "zh"
    direct = [x for x in items if not {"related", "scripted"}.intersection(x["evidence"])]
    projects = [x for x in direct if x["kind"] == "project"]
    featured = [x for x in projects if "image" in x][:2]
    top = []
    if featured:
        caption = ("*预览来自项目作者。脚本回放仅展示操作过程，不计入 Skydive 实测。*" if zh else
                   "*Previews by the project authors. Scripted replays illustrate the task and do not count as Skydive results.*")
        top.extend([grid([card(x, lang) for x in featured]), caption])
    more = [x for x in projects if x not in featured]
    if more:
        top.append(listing(more, lang, "## " + SECTIONS["project"][zh]))

    community = []
    for kind in ("video", "experiment", "failure", "paper", "benchmark", "dataset", "guide", "tool"):
        group = [x for x in direct if x["kind"] == kind]
        if group:
            heading = "## " + SECTIONS[kind][zh]
            if kind == "video":
                heading = "## 社区实测视频" if zh else "## Community recordings"
            if kind == "video":
                rows = [f"- {x['added']} · {line(x, lang)[2:]}" for x in group]
                community.append(heading + "\n\n" + "\n".join(rows))
            else:
                community.append(listing(group, lang, heading))

    # Keep scripted demonstrations distinct from actual desktop-agent recordings.
    walkthroughs = []
    scripted = [x for x in items if "scripted" in x["evidence"]]
    for project in projects:
        clips = [x for x in scripted if x["project"] == project["id"]]
        if not clips:
            continue
        title = "## 看一遍，再自己试" if zh else "## Watch the move, then try it"
        credit = link(project, lang)
        source = clips[0]["evidence"]["scripted"]
        note = (f"{credit} 的[脚本演示]({source})。点击示意图看视频，或进入同一关卡操作。"
                if zh else f"[Scripted walkthroughs]({source}) from {credit}. Click an illustration to watch the clip or try the same scene.")
        walkthroughs.extend([title, note])
        illustrated = sorted((x for x in clips if "illustration" in x), key=lambda x: x["illustration"])
        if illustrated:
            walkthroughs.append(grid([card(x, lang) for x in illustrated]))
        walkthroughs.extend(line(x, lang) for x in clips if x not in illustrated)

    prompts = listing([x for x in direct if x["kind"] == "prompt"], lang,
                      "## 复制提示词给 Skydive" if zh else "## Give Skydive a prompt")
    reference = []
    for kind in SECTIONS:
        group = [x for x in items if x["kind"] == kind and "related" in x["evidence"]]
        if group:
            reference.append(listing(group, lang, "### " + SECTIONS[kind][zh]))
    if reference:
        label = "展开论文、评测与工具" if zh else "Explore papers, benchmarks and tools"
        reference = [f"<details>\n<summary><b>{label}</b></summary>", *reference, "</details>"]
    template = (ROOT / "templates" / PAGES[lang]).read_text(encoding="utf-8")
    page = Template(template).substitute(
        projects="\n\n".join(top), community="\n\n".join(community),
        walkthroughs="\n\n".join(walkthroughs), prompts=prompts,
        reference="\n\n".join(reference),
    )
    return re.sub(r"\n{3,}", "\n\n", page)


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
