"""Render the two catalog views and the backward-compatible JSON export."""
import html
import json
import re
from string import Template
from .ranking import TOP_N, rank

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
BADGES = {"X": "x", "小红书": "red", "GitHub": "github", "Others": "others"}
ENV = {"simulation": ("Simulation", "仿真"), "hardware": ("Hardware", "真机")}
RESULTS = {
    "success": ("Success", "成功"), "failure": ("Failure", "失败"),
    "timeout": ("Timeout", "超时"), "interrupted": ("Interrupted", "中断"),
    "unknown": ("Unknown", "未确定"),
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


def badge(item, prefix=""):
    label = item["source_platform"]
    return (f'<img src="{prefix}assets/labels/{BADGES[label]}.svg" '
            f'alt="{label}" height="19" align="absmiddle">')


def thumb(item, lang, compact=False, prefix=""):
    """Show a verified preview or leave the original title link on its own."""
    if not item.get("image"):
        return ""
    width = "56" if compact else "100%"
    src, name = html.escape(item["image"]), html.escape(title(item, lang))
    if not src.startswith("https://"):
        src = prefix + src
    hint = ""
    if frame := item.get("frame"):
        clip = f'#{frame["clip"]} · ' if "clip" in frame else ""
        label = ("预览" if lang == "zh" else "Preview") if frame.get("source") == "preview" else ""
        timestamp = f'{label} {clip}{frame["at"]}'.strip()
        hint = f' title="{timestamp}"'
    separator = "　" if compact else "<br>"
    return (f'<a href="{html.escape(item["url"])}">'
            f'<img src="{src}" width="{width}" alt="{name}"{hint} align="absmiddle"></a>{separator}')


def card(item, lang):
    zh = lang == "zh"
    heat = item["heat"]
    place = heat["rank"]
    score = heat["score"]
    unit = "★" if heat["metric"] == "stars" else "♥"
    author = html.escape(item.get("author", ""))
    env = " / ".join(ENV[e][zh] for e in item.get("environment", []))
    name = ("▶ " if item["kind"] == "video" else "") + title(item, lang)
    action = anchor(item["url"], name)
    text = item["description"]
    caption = html.escape(text.get(lang) or ("(EN) " + text["en"] if zh else "(ZH) " + text["zh"]))
    meta = " · ".join(v for v in [env, author, f"{unit} {heat['count']:,}"] if v)
    return (f'<b>#{place:02d}　{action}</b>　🔥 {score:.1f}'
            f'<br>{badge(item)}　{meta}<br>{caption}')


def leaderboard(top, lang):
    """Keep rank order without leaving an empty half-card beside a recording."""
    if not top:
        return ""
    if all(x.get("image") for x in top):
        return grid([thumb(x, lang) + card(x, lang) for x in top])
    rows = ["<table>"]
    for x in top:
        img = thumb(x, lang).removesuffix("<br>")
        if img:
            cells = f'<td width="38%">{img}</td><td valign="middle">'
        else:
            cells = '<td colspan="2">'
        rows.append(f'<tr>{cells}{card(x, lang)}</td></tr>')
    return "\n".join([*rows, "</table>"])


def compact_row(item, lang):
    zh = lang == "zh"
    place = item.get("heat", {}).get("rank")
    prefix = f"#{place:02d} " if place else ""
    label = title(item, lang)
    if item["kind"] in RUNS:
        label = RESULTS[item["trial"]["outcome"]][zh] + " · " + label
    detail = ""
    if item["kind"] == "project":
        detail = " · " + anchor(f"docs/projects.md#{item['id']}", "操作指南" if zh else "How to run")
    return (f'{thumb(item, lang, True)}{badge(item)}　{prefix}'
            f'{anchor(item["url"], label)}{detail}')


def render(items, lang, as_of):
    zh = lang == "zh"
    ranked = sorted((x for x in items if "rank" in x.get("heat", {})),
                    key=lambda x: x["heat"]["rank"])
    top = ranked[:TOP_N]
    board = leaderboard(top, lang)
    # Only one large card per work. Additional evidence remains discoverable.
    sections = []
    direct = [x for x in items if x not in top and not {"scripted", "related"}.intersection(x["evidence"])]
    direct.sort(key=lambda x: x.get("heat", {}).get("rank", float("inf")))
    for kinds, names in [
        ({"video", "project", "failure", "experiment"}, ("More projects and recordings", "更多项目与演示")),
        ({"prompt"}, ("Prompts", "提示词")),
        ({"paper", "benchmark"}, ("Papers and benchmarks", "论文与评测")),
        ({"guide", "tool", "dataset"}, ("Guides and tools", "指南与工具")),
    ]:
        pool = direct + [x for x in items if "related" in x["evidence"]]
        rows = [compact_row(x, lang) for x in pool if x["kind"] in kinds]
        if rows:
            sections.append("## " + names[zh] + "\n\n" + "<br>\n".join(rows))
    template = (ROOT / "templates" / PAGES[lang]).read_text(encoding="utf-8")
    return Template(template).substitute(as_of=as_of, board=board, sections="\n\n".join(sections))


def project_guide(items):
    """One stable section per project. Walkthroughs never affect popularity."""
    lines = ["# Project guides · 项目操作指南",
             "[Back to Top 10](../README.md) · [返回中文榜单](../README.zh-CN.md) · [Setup / 环境准备](start.md)"]
    for project in (x for x in items if x["kind"] == "project"):
        pid = project["id"]
        lines.extend([f"## {pid}", f"{badge(project, '../')} {link(project, 'en')}",
                      description(project, "en") + " / " + description(project, "zh")])
        if "image" in project:
            lines.append(f'[![{plain(project["name"])}]({project["image"]})]({project["url"]})')
        links = {"demo": "Launch / 在线体验", "protocol": "Protocol / 评测规则",
                 "instructions": "Controls / 操作说明", "preview": "Preview / 原图"}
        targets = {**project.get("links", {}), **project["evidence"]}
        actions = [f"[{text}]({targets[k]})" for k, text in links.items() if k in targets]
        if actions:
            lines.append(" · ".join(actions))
        children = [x for x in items if x.get("project") == pid]
        for child in children:
            if "scripted" not in child["evidence"]:
                lines.append(f"{badge(child, '../')} {link(child, 'en')} / {description(child, 'zh')}")
        clips = sorted((x for x in children if "scripted" in x["evidence"]),
                       key=lambda x: (x.get("order", 1000), x["id"]))
        if clips:
            note = "Scripted walkthroughs / 脚本演示"
            lines.append(f"### [{note}]({clips[0]['evidence']['scripted']})")
            lines.append("These scripted clips demonstrate the tasks. / 以下为脚本回放，不计入 Skydive 实测。")
            sources = sorted({x["links"]["preview"] for x in clips if x.get("frame", {}).get("source") == "preview"})
            for url in sources:
                lines.append(f"[Original frame source / 截图来自作者的演示预览]({url})")
            cards = []
            for item in clips:
                name = item["name"] + " / " + title(item, "zh")
                img = thumb(item, "zh", prefix="../")
                demo = item.get("links", {}).get("demo")
                action = "<br>" + anchor(demo, "Try it / 试一试 →") if demo else ""
                cards.append(f'{img}{badge(item, "../")} {anchor(item["url"], name)}{action}')
            lines.append(grid(cards))
    return "\n\n".join(lines) + "\n"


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


def outputs(items, snapshot=None):
    if snapshot is None:
        snapshot = json.loads((ROOT / "data/heat.json").read_text(encoding="utf-8"))
    records = rank(items, snapshot)
    pages = {name: render(records, lang, snapshot["as_of"]) for lang, name in PAGES.items()}
    pages["docs/projects.md"] = project_guide(records)
    pages["data/resources.json"] = json.dumps(
        [export(x) for x in records], indent=2, ensure_ascii=False, allow_nan=False
    ) + "\n"
    return pages
