"""Render the two catalog views and the backward-compatible JSON export."""
import html
import json
import re
from datetime import datetime
from itertools import groupby
from string import Template
from .ranking import TOP_N, rank, source

from .catalog import ROOT, RUNS
from .discovery import CAPABILITIES, FAILURES, outcome, task_groups, with_replications

PAGES = {"en": "README.md", "zh": "README.zh-CN.md"}
POST_CLOCK = "https://skydive-robotics-clock.neatorchid1.chatgpt.site"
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
    "partial": ("Partially completed", "部分完成"),
    "timeout": ("Timeout", "超时"), "interrupted": ("Interrupted", "中断"),
    "unknown": ("Outcome unknown", "结果未知"),
}
STATUS = {"success": "🟢", "partial": "🟡", "failure": "🔴", "unknown": "⚪",
          "timeout": "🔴", "interrupted": "🔴"}
BODY = {"single-arm": ("Single arm", "单臂"), "dual-arm": ("Dual arm", "双臂"),
        "humanoid": ("Humanoid", "人形")}


def plain(text):
    """Treat submitted descriptions as plain text, including inside GFM tables."""
    return re.sub(r"([\\|\[\]*_~\x60])", r"\\\1", html.escape(text, quote=False))


def localized(texts, lang):
    if lang in texts:
        return texts[lang]
    other = "zh" if lang == "en" else "en"
    return f"({other.upper()}) {texts[other]}"


def localized_description(item, lang):
    return localized(item["description"], lang)


def description(item, lang):
    return plain(localized_description(item, lang))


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
    platform = item.get("source_platform") or source(item["url"])
    label = "rednote" if platform == "小红书" else platform
    return (f'<img src="{prefix}assets/labels/{BADGES[platform]}.svg" '
            f'alt="{label}" height="19" align="absmiddle">')


def preview_src(item, prefix=""):
    src = item.get("thumbnail") or item["image"]
    return src if src.startswith("https://") else prefix + src


def thumb(item, lang, *, width=None, prefix="", align="absmiddle", desktop_only=False):
    """Show a verified preview or leave the original title link on its own."""
    if not item.get("image"):
        return ""
    src, name = html.escape(preview_src(item, prefix)), html.escape(title(item, lang))
    hint = ""
    if frame := item.get("frame"):
        clip = f'#{frame["clip"]} · ' if "clip" in frame else ""
        label = ("预览" if lang == "zh" else "Preview") if frame.get("source") == "preview" else ""
        timestamp = f'{label} {clip}{frame["at"]}'.strip()
        hint = f' title="{timestamp}"'
    img = f'<img src="{src}" width="{width or "100%"}" alt="{name}"{hint} align="{align}">'
    if desktop_only:
        # GitHub READMEs cannot use custom CSS. Keep the preview in the text cell
        # so switching to the empty source on phones leaves no image column.
        img = ('<picture><source media="(max-width: 767px)" srcset="assets/text-only.svg" '
               f'width="1" height="1">{img}</picture>')
    separator = "" if width else "<br>"
    return f'<a href="{html.escape(item["url"])}">{img}</a>{separator}'


def result_label(item, lang):
    zh = lang == "zh"
    result = outcome(item)
    if not result:
        return ""
    label = RESULTS[result][zh]
    evidence = item["evidence"]
    if result == "success" and "demonstrated" in evidence and "reproduced" not in evidence:
        label = "作者报告成功" if zh else "Author reports success"
    return f"{STATUS[result]} {label}"


def replication_links(item, lang):
    """A failed independent attempt is evidence, but does not confirm success."""
    zh = lang == "zh"
    attempts = item.get("replications", [])
    if item["kind"] in RUNS and "reproduced" in item["evidence"]:
        attempts = [item]
    links = []
    for report in attempts:
        if outcome(report) == "success":
            label = "🔵 社区已复现" if zh else "🔵 Independently reproduced"
        else:
            label = "独立复测" if zh else "Independent run"
            if report is not item:
                label += " · " + result_label(report, lang)
        links.append(anchor(report["evidence"]["reproduced"], label))
    return links


def demo_details(item, lang, *, split_result=False):
    zh = lang == "zh"
    body = [BODY[b][zh] for b in item.get("embodiment", []) if b in BODY]
    labels = [result_label(item, lang)]
    if item["kind"] == "video":
        notes = item["evidence"].get("demonstrated")
        if notes and notes != item["url"]:
            labels.append(anchor(notes, "作者说明" if zh else "Author notes"))
        video = item.get("links", {}).get("video")
        if video and video not in {item["url"], notes}:
            platform = source(video)
            label = ("视频" if zh else "Video") if platform == "Others" else (
                f"{platform} 版" if zh else f"Watch on {platform}")
            labels.append(anchor(video, label))
    if item["kind"] == "project":
        labels.append("项目" if zh else "Project")
    if reports := replication_links(item, lang):
        labels.append(folded_links(reports, lang, 1))
    summary = " · ".join(label for label in labels if label)
    separator = "<br>" if split_result else " · "
    return separator.join(part for part in (" · ".join(body), summary) if part)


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
    caption = html.escape(localized_description(item, lang))
    meta = " · ".join(v for v in [env, author, f"{unit} {heat['count']:,}"] if v)
    details = demo_details(item, lang, split_result=zh)
    status = f'<br>{details}' if details else ""
    if zh:
        # Keep the title on its own line inside narrow two-column cards.
        credit = f" {author}" if author else ""
        tags = " · ".join(v for v in (env, details) if v)
        return (f'<b>#{place:02d}</b> {score:.1f}&thinsp;{unit}{heat["count"]:,}'
                f'<br><b>{anchor(item["url"], title(item, lang))}</b>'
                f'<br>{badge(item)}{credit}'
                f'<br>{tags}<br>{caption}')
    return (f'<b>#{place:02d}　{action}</b>　🔥 {score:.1f}'
            f'<br>{badge(item)}　{meta}{status}<br>{caption}')


def leaderboard(top, lang):
    """Keep the same two-column gallery even when a new entry lacks a still."""
    if not top:
        return ""
    return grid([thumb(x, lang, align="bottom") + card(x, lang) for x in top])


def compact_row(item, lang, projects, position=None):
    zh = lang == "zh"
    prefix = f"#{position:02d} " if position is not None else ""
    label = title(item, lang)
    if item["kind"] in RUNS:
        label = result_label(item, lang) + " · " + label
    details = [ENV[e][zh] for e in item.get("environment", [])]
    credit = ""
    if item["kind"] in RUNS:
        details.extend(replication_links(item, lang))
    elif item["kind"] in {"project", "video"} and (info := demo_details(item, lang)):
        details.append(info)
    if item["kind"] == "project":
        details.append(anchor(f"docs/projects.md#{item['id']}", "操作指南" if zh else "How to run"))
    elif item.get("project") in projects:
        project = projects[item["project"]]
        details.append(anchor(f"docs/projects.md#{project['id']}", title(project, lang)))
    elif item.get("author"):
        author = html.escape(item["author"])
        if zh:
            credit = f" {author}"
        else:
            details.append(author)
    caption = html.escape(localized_description(item, lang))
    if zh:
        body = (f'<b>{prefix}{anchor(item["url"], label)}</b>'
                f'<br>{badge(item)}{credit}<br>{" · ".join(details)}<br>{caption}')
    else:
        meta = " · ".join([badge(item), *details])
        body = f'<b>{prefix}{anchor(item["url"], label)}</b>　{meta}<br>{caption}'
    image = thumb(item, lang, width=112)
    if not image:
        return f'<tr><td colspan="2">{body}</td></tr>'
    text_width = "72%" if zh else "84%"
    return (f'<tr><td width="{text_width}" valign="middle">{body}</td>'
            f'<td align="right" valign="middle">{image}</td></tr>')


def reference_row(item, lang):
    """Keep linked resources text-only even if a contributor supplies a preview."""
    return (f'- **{link(item, lang)}**　`{item["source_platform"]}`<br>\n'
            f'  {description(item, lang)}')


def folded_links(links, lang, limit=2, *, separator=" · "):
    visible = separator.join(links[:limit])
    if len(links) <= limit:
        return visible
    count = len(links) - limit
    more = f"另有 {count} 条" if lang == "zh" else f"{count} more"
    return visible + f'<details><summary>{more}</summary>' + "<br>".join(links[limit:]) + "</details>"


def discovery_table(headings, records):
    """Combine neighboring rows only when both the links and the preview match."""
    if not records:
        return ""
    rows = ["<table>", f'<tr><th width="36%">{headings[0]}</th><th width="64%">{headings[1]}</th></tr>']
    for sources, group in groupby(records, key=lambda row: row[1]):
        chunk = list(group)
        span = f' rowspan="{len(chunk)}"' if len(chunk) > 1 else ""
        for i, (label, _) in enumerate(chunk):
            cell = f'<td{span}>{sources}</td>' if i == 0 else ""
            rows.append(f'<tr><td>{label}</td>{cell}</tr>')
    return "\n".join([*rows, "</table>"])


def task_index(items, lang):
    zh = lang == "zh"
    headings = ("任务与看点", "项目与原帖") if zh else ("Task and focus", "Original sources")
    rows, seen = [], set()
    for names, prompts, group in task_groups(items):
        # Choose among visible sources without reordering the ranking or illustrating benchmarks.
        candidates = [x for x in group[:2] if x["kind"] != "benchmark" and x.get("image")]
        chosen = min(candidates, key=lambda x: preview_src(x) in seen, default=None)
        if chosen:
            seen.add(preview_src(chosen))
        links = [anchor(x["url"], ("▶ " if x is chosen else "") + title(x, lang)) for x in group]
        preview = thumb(chosen, lang, width=160, align="right", desktop_only=True) if chosen else ""
        rows.append((f'<b>{names[zh]}</b> · {len(links)}<br>{prompts[zh]}',
                     preview + folded_links(links, lang, separator="<br>")))
    return discovery_table(headings, rows)


def capability_table(items, lang):
    zh = lang == "zh"
    headings = ("能力与待验证的问题", "原帖与观察") if zh else (
        "Capability and open question", "What the source shows")
    rows = []
    for topic, (names, questions) in CAPABILITIES.items():
        observations, preview = [], ""
        for item in items:
            if item.get("capability", {}).get("topic") != topic:
                continue
            if not observations:
                preview = thumb(item, lang, width=160, align="right", desktop_only=True)
            name = anchor(item["url"], title(item, lang))
            note = html.escape(localized(item["capability"]["observation"], lang))
            details = [name]
            if outcome(item) in FAILURES or item["kind"] in RUNS:
                details.append(result_label(item, lang))
            if reports := replication_links(item, lang):
                details.append(folded_links(reports, lang, 1))
            observations.append(" · ".join(details) + "<br>" + note)
        if observations:
            rows.append((f'<b>{names[zh]}</b><br>{questions[zh]}',
                         preview + folded_links(observations, lang, 1)))
    return discovery_table(headings, rows)


def failure_list(items, lang):
    zh = lang == "zh"
    failed, partial, incidents = [], [], []
    for item in items:
        if outcome(item) in FAILURES:
            failed.append(f'{result_label(item, lang)} · {link(item, lang)} — {description(item, lang)}')
        elif "incident" in item:
            note = plain(localized(item["incident"], lang))
            if outcome(item) == "partial":
                partial.append(f'{result_label(item, lang)} · {link(item, lang)} — {note}')
            else:
                incidents.append(f'{link(item, lang)} — {note}')
    lines = []
    if failed or partial:
        lines.extend(f"- {line}" for line in failed + partial)
    else:
        lines.append("暂未收录明确失败、超时或中断的记录。" if zh else
                     "No confirmed failures, timeouts or interrupted runs have been submitted yet.")
    if incidents:
        lines.append("\n**过程中出现的问题**\n" if zh else "\n**Issues during a run**\n")
        lines.extend(f"- {line}" for line in incidents)
    return "\n".join(lines)


def freshness(items, lang, checked=None):
    """Keep the discovery clock independent of the latest original post."""
    last = max((x for x in items if "indexed_at" in x and source(x["url"]) in {"X", "小红书"}
                and x["kind"] in RUNS | {"video"} and not {"scripted", "related"}.intersection(x["evidence"])),
               key=lambda x: (x["indexed_at"], x["id"]), default=None)
    if not last:
        return ""
    if checked is None:
        checked = json.loads((ROOT / "data/last-check.json").read_text(encoding="utf-8"))["last_check"]
    stamp = datetime.fromisoformat(checked)
    if stamp.tzinfo is None or not checked.endswith("+08:00"):
        raise ValueError("Expected Beijing time for last_check")
    clock_label = "上次巡检" if lang == "zh" else "Last check"
    label = "最近更新" if lang == "zh" else "Latest update"
    src = f"{POST_CLOCK}/{lang}/{int(stamp.timestamp())}/elapsed.svg"
    exact = stamp.strftime("%Y-%m-%d %H:%M:%S") + " UTC+8"
    clock = (f'<a href="{html.escape(last["url"])}"><img src="{html.escape(src)}" '
             f'alt="{clock_label} {exact}" title="{exact}" width="440"></a>')
    lead = f'<b>{label}</b> · {badge(last)}'
    post = f'<b>{anchor(last["url"], title(last, lang))}</b>'
    if lang == "zh":
        return f'{clock}\n\n{lead}<br>\n{post}\n\n'
    return f'{clock}<br>\n{lead} {post}\n\n'


MORE_BATCH = 20


def expandable_list(rows, lang):
    """Nest each next batch inside the previous one, leaving other sections outside."""
    blocks = []
    starts = range(0, len(rows), MORE_BATCH)
    for start in starts:
        batch = rows[start:start + MORE_BATCH]
        if start:
            count = len(batch)
            label = f"查看更多（{count} 条）" if lang == "zh" else f"Show {count} more"
            blocks.append(f"<details>\n<summary><b>{label}</b></summary>")
        blocks.append("\n".join(["<table>", *batch, "</table>"]))
    blocks.extend("</details>" for _ in starts[1:])
    return "\n\n".join(blocks)


def render(items, lang, as_of, checked):
    zh = lang == "zh"
    items = with_replications(items)
    ranked = sorted((x for x in items if "rank" in x.get("heat", {})),
                    key=lambda x: x["heat"]["rank"])
    top = ranked[:TOP_N]
    board = leaderboard(top, lang)
    # Count each displayed card or compact listing, including unranked recordings.
    work_count = len(top)
    sections, more = [], ""
    direct = [x for x in items if x not in top and not {"scripted", "related"}.intersection(x["evidence"])]
    pool = direct + [x for x in items if "related" in x["evidence"]]
    projects = {x["id"]: x for x in items if x["kind"] == "project"}
    for kinds, names, previews in [
        ({"video", "project", "failure", "experiment"}, ("More projects and recordings", "更多项目与演示"), True),
        ({"prompt"}, ("Prompts", "提示词"), True),
        ({"paper", "benchmark"}, ("Papers and benchmarks", "论文与评测"), False),
        ({"guide", "tool", "dataset"}, ("Guides and tools", "指南与工具"), False),
    ]:
        records = [x for x in pool if x["kind"] in kinds]
        if not records:
            continue
        numbered = "video" in kinds
        if numbered:
            # Keep ranks in the heat snapshot separate from positions in the full list.
            unranked = [x for x in records if "rank" not in x.get("heat", {})]
            unranked.sort(key=lambda x: (x.get("indexed_at") or x.get("added", ""), x["id"]),
                          reverse=True)
            records = ranked[TOP_N:] + unranked
        if previews:
            rows = [compact_row(x, lang, projects, i if numbered else None)
                    for i, x in enumerate(records, start=len(top) + 1)]
            body = expandable_list(rows, lang) if numbered else "\n".join(["<table>", *rows, "</table>"])
        else:
            body = "\n\n".join(reference_row(x, lang) for x in records)
        section = "## " + names[zh] + "\n\n" + body
        if numbered:
            work_count += len(records)
            more = section + "\n\n"
        else:
            sections.append(section)
    template = (ROOT / "templates" / PAGES[lang]).read_text(encoding="utf-8")
    return Template(template).substitute(
        as_of=as_of, freshness=freshness(items, lang, checked), work_count=work_count,
        board=board, more=more, tasks=task_index(items, lang),
        capabilities=capability_table(items, lang), failures=failure_list(items, lang),
        sections="\n\n".join(sections))


def project_guide(items):
    """One stable section per project. Walkthroughs never affect popularity."""
    lines = ["# Project guides · 项目操作指南",
             "[Back to Top 10](../README.md) · [返回中文榜单](../README.zh-CN.md) · [Setup / 环境准备](start.md)"]
    for project in (x for x in items if x["kind"] == "project"):
        pid = project["id"]
        lines.extend([f"## {pid}", f"{badge(project, '../')} {link(project, 'en')}",
                      description(project, "en") + " / " + description(project, "zh")])
        if "image" in project:
            src = preview_src(project, "../")
            lines.append(f'[![{plain(project["name"])}]({src})]({project["url"]})')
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
    if kind == "video" and outcome(item) is not None:
        entry["outcome"] = outcome(item)
    for lang in PAGES:
        entry[lang] = item["description"].get(lang) or next(iter(item["description"].values()))
    return entry


def outputs(items, snapshot=None, *, checked=None):
    if snapshot is None:
        snapshot = json.loads((ROOT / "data/heat.json").read_text(encoding="utf-8"))
    records = rank(items, snapshot)
    pages = {name: render(records, lang, snapshot["as_of"], checked) for lang, name in PAGES.items()}
    pages["docs/projects.md"] = project_guide(records)
    pages["data/resources.json"] = json.dumps(
        [export(x) for x in records], indent=2, ensure_ascii=False, allow_nan=False
    ) + "\n"
    return pages
