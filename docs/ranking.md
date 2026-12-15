# How the Top 10 works · 综合热度榜

[English homepage](../README.md) · [中文首页](../README.zh-CN.md) · [Public observations / 公开快照](../data/heat.json) · [Scoring code / 计算代码](../scripts/ranking.py)

## Project count · 项目总数

The homepage counts each project once, including its linked demos and trials. Standalone demos and attempts count even without public engagement data. Replications, scripted walkthroughs and reference materials add no extra projects.

首页按项目去重，同一项目及其关联演示、实验合计一次。独立演示和独立实验即使没有公开热度数据也计入总数。关联复测、脚本回放和参考资料不额外计数。

## What the score measures · 分数含义

The board helps readers discover recent work. It measures attention to a public post or repository. A high score says nothing about success rates, autonomy or safety. Videos link to creator reports. No independent replication is implied.

榜单帮助读者发现近期值得看的工作。分数反映原帖或仓库受到的关注，不能用于判断任务成功率、自主性或安全性。视频来自作者，未作独立复现实验的背书。

- **X / 小红书** — likes on the original post. / 原帖点赞，不累加搬运、引用和评论。
- **GitHub** — repository stars. The earliest published commit date is used when the creation date is unavailable. / 仓库 Star。创建日期无法取得时采用最早公开提交日。
- **Others** — public likes if available. / 其他平台只使用可核实的公开点赞。
- **Scope / 范围** — Skydive projects, recordings, experiments and failures. Papers, prompts, scripted walkthroughs and related tools stay outside the rankings. Linked records share one slot per project, using the strongest entry. / 收录直接使用 Skydive 的项目、视频、实验和失败案例。同一项目多个关联记录只取最高分占一席。论文、提示词、背景工具和脚本演示不参与竞争。
- **Missing data / 缺失值** — an unavailable count is never recorded as zero. Items without a public count and publication date remain in the compact list. / 缺少可验证的发布日期或互动数时，保留在带缩略图的列表里，缺失数据不记作零。

## Formula · 公式

For a count **n** within one source, **N** is the number of eligible records with recent measurements. **L** counts records with fewer interactions, **E** counts all ties including the record itself. Dates use Asia/Shanghai calendar days. We use publication date, not the date added to the catalog.

在同一来源内，**n** 为该条目的互动数，**N** 为有近期有效快照的候选记录数，**L** 为比它低的记录数，**E** 为与它相同的记录数（含自身）。以北京时间的自然日计算，时间从原始发布日算起。

```text
signal = (L + E/2 + 5 × n/(n+50)) / (N+5)       if n > 0
signal = 0                                     if n = 0
age    = as_of − published
lag    = max(0, as_of − checked − 2)
score  = (20 + 80 × signal) × 2^(-(age + lag)/7)
```

The five-observation adjustment reduces the advantage of leading a tiny platform sample. The count term reaches half strength at 50 interactions. New work gets 20 discovery points before decay. Scores halve every seven days at unchanged engagement and relative standing. For example, a fresh score of 80 falls to 40 after a week of up-to-date observations. Sort by unrounded score, newer date, then ID. Show one decimal place.

五条等效样本用于缓解小平台样本过少导致的偏差，原始互动数在 50 时达到一半权重。新作有 20 分发现基础分。若互动和相对位置不变、数据持续更新，7 天后 80 分会变成 40 分。按未舍入分数排序，同分优先较新作品，再按 ID 排序。页面显示一位小数。

## Refresh · 维护

The public snapshot stores the canonical URL, original publication date, last successful check and one count per ID. The page date is the snapshot date, not a live feed. If refreshing a source fails, keep its original check date and count. After two days an additional age penalty applies. After 14 days without a successful check, remove it from the ranked pool until refreshed.

公开快照只保留原始链接、发布日期、最近成功核对日期和互动数。页面显示的是快照日期。刷新失败时保留旧计数与原检查日，超过两天后增加同等天数的衰减，超过 14 天暂时退出榜单，核对成功后自动恢复。

For a correction, [submit the original source](https://github.com/LambdaHumanoid/Awesome-skydive-robotics/issues/new?template=resource.yml). Maintainers verify counts, update the snapshot, run `python check.py --write`, then review the diff and run `python check.py --strict`. Never store cookies, signed links or account tokens. / 如需纠错请提交原始来源。维护者核对数据后更新快照并检查生成差异，禁止提交 Cookie、签名链接或登录凭据。
