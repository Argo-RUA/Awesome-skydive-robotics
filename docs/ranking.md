# How the Top 10 works · 综合热度榜

[English homepage](../README.md) · [中文首页](../README.zh-CN.md) · [Public observations / 公开快照](../data/heat.json) · [Scoring code / 计算代码](../scripts/ranking.py)

## Project count · 项目总数

The homepage total adds the cards in **Top 10** and the rows in **More projects and recordings**. Each displayed entry counts once, including unranked demos and separate recordings from the same project. Links in task indexes and other sections do not add to the total.

首页总数等于「热度前十」的卡片数加上「更多项目与演示」的列表行数。同一项目的不同演示只要单独展示就分别计数，未上榜的条目也计入总数。任务索引等其他版块的链接不重复计数。

Display numbers run continuously across both sections. Ranked entries come first in heat order. Entries without their own rank follow, newest first by initial catalog time (`indexed_at`) or date (`added`). Ties use descending entry ID. A display number alone does not give a recording a heat score.

两个版块连续编号。已有热度排名的条目按排名展示，其余条目排在后面，按首次收录时间（`indexed_at`）从新到旧排列。没有精确时间时用收录日期（`added`），时间相同时按条目 ID 降序排列。展示序号不参与热度计算。

## What the score measures · 分数含义

The board helps readers discover recent work. It measures attention to a public post or repository. A high score says nothing about success rates, autonomy or safety. Videos link to creator reports. No independent replication is implied.

榜单帮助读者发现近期值得看的工作。分数反映原帖或仓库受到的关注，不能用于判断任务成功率、自主性或安全性。视频来自作者，未作独立复现实验的背书。

- **X / rednote** — likes on the original post. / 原帖点赞，不累加搬运、引用和评论。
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

## New posts · 新帖收录

We currently check X, rednote and GitHub every 30 minutes. Look for original Skydive robot experiments, including failed attempts. Check the author, original URL, media and related projects before adding a post. Skip reposts, speculation and duplicate demonstrations. Follow the [contribution guide](../CONTRIBUTING.md) for bilingual descriptions and previews.

目前每 30 分钟查找 X、rednote 和 GitHub 的新内容。核对原作者、原链、演示画面和项目关联，跳过转载、猜测和重复演示。按[投稿指南](../CONTRIBUTING.md)收录。新帖可先进入列表，待核对公开互动量后再参加热榜。

For a newly accepted X or rednote recording or trial, set `indexed_at` once, for example `"2026-12-15T18:10:28+08:00"`. Use the Beijing time of first inclusion and match the `added` date. Keep this time unchanged during edits, empty checks and count refreshes.

新收录的 X 或 rednote 演示与实验在 YAML 里填写一次 `indexed_at`，采用首次收录的北京时间，与 `added` 同日。空巡检、修订、单独新增 GitHub 项目及热度刷新均不改动新帖时间。

The clock shows the coverage time of the last successful X, rednote and GitHub check. Use the exact `started` from `python -m scripts.patrol plan`. After all three searches succeed, run `python -m scripts.patrol stamp "$started" --x ok --rednote ok --github ok` before generating the pages. Publish `data/last-check.json` and both READMEs even on an empty pass. Keep the previous clock on partial coverage, login failure or a heat refresh. The featured link follows the newest original post.

计时牌显示距上次成功巡检的时间。三平台均查完后，用本轮开始时间作为已覆盖到的时间，写入独立文件。即使没有新帖，也更新两版首页。登录失效、覆盖不全或单独刷新热度时不重置。下方链接仍指向最近收录的原帖，分平台断点保存在仓库外。

## Refresh · 维护

Refresh public engagement once a day at 10:00 Beijing time. Cloud jobs collect public leads. The maintainer’s device checks signed-in sources and coordinates publication. GitHub Actions validates the resulting catalog. Keep browser sessions and any temporary readings outside the repository.

每天北京时间 10 点集中核对一次互动量。云端收集公开线索，维护者设备核对登录来源并统一发布，GitHub Actions 负责校验目录。临时数据和登录信息不入库。

1. Run `python -m scripts.refresh plan` to list eligible IDs and canonical URLs. 生成分平台核对清单。
2. Pipe the plan to `python -m scripts.refresh github` for public GitHub stars. 对 GitHub 仓库读取公开 Star，核对仓库名称。
3. Match X and rednote cards by post ID and verify missing values on the original post. Use explicit public likes only. 按原帖 ID 匹配公开点赞，缺失再看原帖。不要拿收藏、转发或评论的点赞替代。The optional `x` command needs a separate bearer token and incurs API costs. It is disabled in scheduled checks.
4. Save each source's verified counts as a temporary JSON object keyed by the exact catalog URL. Include `published` for a new observation. 新数据需要核对首次发布时间，日期按北京时间计算。Example input follows.

```json
{
  "https://x.com/author/status/123": {"likes": 8, "published": "2026-12-15"}
}
```

5. Preview with `python -m scripts.refresh apply counts.json stars.json`, then repeat with `--write` to update the snapshot. For either job, run `python check.py --write`, `python check.py --strict`, `python -m unittest discover -s tests` and `git diff --check` before publishing. Skip empty commits. 发布前先预览并检查变更，无变化不提交。

The public snapshot stores the canonical URL, original publication date, last successful check and one count per ID. The page date is the snapshot date, not a live feed. If refreshing a source fails, keep its original check date and count. After two days an additional age penalty applies. After 14 days without a successful check, remove it from the ranked pool until refreshed.

公开快照只保留原始链接、发布日期、最近成功核对日期和互动数。页面显示的是快照日期。刷新失败时保留旧计数与原检查日，超过两天后增加同等天数的衰减，超过 14 天暂时退出榜单，核对成功后自动恢复。

For a correction, [submit the original source](https://github.com/LambdaHumanoid/Awesome-skydive-robotics/issues/new?template=resource.yml). Maintainers verify counts, update the snapshot, run `python check.py --write`, then review the diff and run `python check.py --strict`. Never store cookies, signed links or account tokens. / 如需纠错请提交原始来源。维护者核对数据后更新快照并检查生成差异，禁止提交 Cookie、签名链接或登录凭据。
