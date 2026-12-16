# Maintainer guide · 维护者指南

## Review

- For a video, keep the ranked post in `url`. Link a separate author report with `evidence.demonstrated` or a second upload of the same clip with `links.video`. Count engagement only on the primary post. / 同一演示的主帖填在 `url`，作者另发的实测说明用 `evidence.demonstrated`，跨平台的同一视频用 `links.video`。热度只取主帖数据。
- Verify the final outcome separately from the observed action. For `replication_of`, compare the task, environment and success criterion with the original and check that an independent operator published the linked report. / 区分过程动作和最终结果。审核 `replication_of` 时，请对照原任务、环境与成功标准，并确认复测报告来自独立操作者。
- Compare every preview against the original recording, repository or linked GIF. Check timestamps and attribution before merging. Leave the title linked if no usable preview exists. / 逐条对照原片、项目仓库或作者 GIF，确认画面、时间和来源一致。缺图时保留标题和原帖链接，禁止用生成图补位。
- Check the primary source, actual operator, inputs, task, environment and evidence. Inspect any switch between `simulation` and `hardware`. A schema cannot verify a video or distinguish a scripted replay from Skydive. / 核对一手来源、操作者、输入、任务、环境和证据。特别关注仿真与真机的切换，人工判断演示是否属于脚本回放。
- Keep adjacent robotics work under `related`. Do not turn an operator's self-report into independent verification. Retain failures, interventions, resets and missing measurements. / 相邻研究使用背景标签。作者自述不能直接标为第三方复现。完整保留失败、介入、重置和缺失数据。
- Link new evidence to the project or add a trial. Use one unique ID and primary URL per item. Do not average incomparable tasks or treat a single run as a success rate. / 新证据可更新原项目或增加实验记录。保持 ID 和主链接唯一，不能由单次尝试推算成功率。
- Check the proposed diff and the **Catalog → validate → catalog** artifact. In particular review modifications to `.github/`, schemas, scripts, dependencies or templates separately from resource submissions. / 审查变更和预览产物，将自动化、依赖、模板和规则改动与普通投稿分开审查。

## Homepage layout · 首页布局

Refreshes may change entries, scores and ordering. Keep both homepages in the same format. The Top 10 always uses five rows of two equal-width cards, in rank order. If a preview is missing, keep the linked title in its card and flag the missing original for follow-up. Never switch the whole board to a list or promote a lower rank to fill a gap. Keep compact previews on the right and references text-only. Review layout changes separately from catalog updates.

日常更新只改变内容、分数和排序。中英文首页的前十按排名排成五行，每行两张等宽卡片。缺图时保留原位标题和原链，记录待补的原片。禁止整榜切换为列表或用低排名条目替位。缩略列表图片靠右，论文、评测、指南和工具保持纯文字。版式变更须单独审查。

## Publish

The task and capability tables reuse the original 16∶9 previews. On screens up to 767 CSS pixels wide, a transparent source keeps the tables text-only. Check that the title still opens the same source and that the Top 10 and compact list keep their images. / 任务索引和能力表复用原演示的 16∶9 预览。屏幕宽度不超过 767 CSS 像素时，这两个表格用透明占位图切换为纯文字。请确认标题仍能打开对应原帖，热榜和缩略列表保持有图。

`scripts/catalog.py` loads the YAML files and checks IDs, sources and relationships. `scripts/generate.py` renders the [English](../templates/README.md) and [Chinese](../templates/README.zh-CN.md) templates and the JSON export. The export preserves the old `category`, `en`, `zh` fields. Use `kind`, `environment` and `description` for new clients. A missing translation is only filled in the legacy fields and the display, never in the source.

PR checks run with read-only repository permissions. A separate job publishes generated views on main. It skips superseded runs. For [ranking](ranking.md), review original URLs and counts before accepting changes. If branch policy blocks bot pushes, submit generated changes in a maintainer PR.

PR 检查以只读权限运行，主分支合并后独立作业只更新生成文件。审核[排行榜](ranking.md)时请核对原始链接与互动数据。若保护规则阻止机器人推送，请通过维护者 PR 提交最新生成差异。

```bash
python check.py --write
python check.py --strict
git diff -- README.md README.zh-CN.md docs/projects.md data/resources.json
```

`--strict` verifies exact output. Default checks preview changes in memory so contributors can leave generated files untouched. CI checks local links. External URLs and their claims require human review. / 严格模式比对生成内容，默认模式只在内存中预览。CI 检查本地链接，外部链接和具体声明需人工核验。
