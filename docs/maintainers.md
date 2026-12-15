# Maintainer guide · 维护者指南

## Review

- Check the primary source, actual operator, inputs, task, environment and evidence. Inspect any switch between `simulation` and `hardware`. A schema cannot verify a video or distinguish a scripted replay from Skydive. / 核对一手来源、操作者、输入、任务、环境和证据。特别关注仿真与真机的切换，人工判断演示是否属于脚本回放。
- Keep adjacent robotics work under `related`. Do not turn an operator's self-report into independent verification. Retain failures, interventions, resets and missing measurements. / 相邻研究使用背景标签。作者自述不能直接标为第三方复现。完整保留失败、介入、重置和缺失数据。
- Link new evidence to the project or add a trial. Use one unique ID and primary URL per item. Do not average incomparable tasks or treat a single run as a success rate. / 新证据可更新原项目或增加实验记录。保持 ID 和主链接唯一，不能由单次尝试推算成功率。
- Check the proposed diff and the **Catalog → validate → catalog** artifact. In particular review modifications to `.github/`, schemas, scripts, dependencies or templates separately from resource submissions. / 审查变更和预览产物，将自动化、依赖、模板和规则改动与普通投稿分开审查。

## Publish

`scripts/catalog.py` loads the YAML files and checks IDs, sources and relationships. `scripts/generate.py` renders the [English](../templates/README.md) and [Chinese](../templates/README.zh-CN.md) templates and the JSON export. The export preserves the old `category`, `en`, `zh` fields. Use `kind`, `environment` and `description` for new clients. A missing translation is only filled in the legacy fields and the display, never in the source.

PR checks run with read-only repository permissions. After a push to main, a separate job publishes only the three generated files if needed. A superseded run skips publication. If repository policy blocks bot pushes, keep the policy and submit the generated diff via a maintainer PR. To recover, rerun Catalog on the latest main or run the following on an up-to-date checkout.

PR 检查以只读权限运行，主分支合并后独立作业只更新三个生成文件。若保护规则阻止机器人推送，请保留保护规则，通过维护者 PR 提交最新生成差异。可以在最新 main 手动重跑 Catalog，或在本地执行以下命令。

```bash
python check.py --write
python check.py --strict
git diff -- README.md README.zh-CN.md data/resources.json
```

`--strict` verifies exact output. Default checks preview changes in memory so contributors can leave generated files untouched. CI checks local links. External URLs and their claims require human review. / 严格模式比对生成内容，默认模式只在内存中预览。CI 检查本地链接，外部链接和具体声明需人工核验。
