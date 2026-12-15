# Contribute · 参与共建

**[Suggest a resource / 推荐资源](https://github.com/LambdaHumanoid/Awesome-skydive-robotics/issues/new?template=resource.yml)** · **[Report an experiment or failure / 提交实验或失败案例](https://github.com/LambdaHumanoid/Awesome-skydive-robotics/issues/new?template=trial.yml)**

An issue is enough. Share a public link and explain the connection to Skydive in English or Chinese. A maintainer can turn it into a catalog entry. No local setup is required. For a correction, link the existing entry and explain what changed.

可以只发 Issue，用中文或英文介绍资源与 Skydive 的关系并附公开链接。维护者可以代为收录，无需安装环境。纠错时请附现有条目和变更说明。

## One file per PR entry · 每条投稿一个文件

1. Search [the catalog](data/resources.json) by name and URL. Prefer an update to a duplicate. / 按名称和网址查重，已有项目优先更新。
2. Choose the path below. Replace `id` with a unique, stable lowercase slug such as `panda-door-01`. GitHub's **Add file → Create new file** accepts the entire path, even for a new directory. / 选择下表路径并替换 `id`。可以在 GitHub 网页直接输入完整路径创建目录和文件。
3. Copy an example. Use only plain text in descriptions. Supply `en`, `zh` or both. If only one is present the other page marks the original language. / 复制示例，简介使用纯文本，中英至少填写一种。缺少译文时另一版会标注原文语言。
4. Commit the YAML only. CI builds both homepages, the project guide and JSON. [Ranking data](docs/ranking.md) is maintained separately. / 只提交 YAML。CI 会生成双语首页、项目指南和 JSON。[热度数据](docs/ranking.md)由维护者单独更新。

The source badge follows the primary URL. Use the original post and credit its creator with `author`. Related videos and trials should set `project` to the existing ID. Don't submit a score or edit the snapshot. / 来源标签按主链接自动识别。请用原帖链接并在 `author` 标明作者。已有项目的补充视频和实验请关联原项目 ID，投稿无需填写热度分或编辑快照。

| Kind / 类型 | Path / 路径 | Example / 示例 |
| --- | --- | --- |
| `project` 项目 | `projects/id/project.yaml` | [Skydive Robot Use](projects/skydive-robot-use/project.yaml) |
| `experiment` 实验 | `experiments/id.yaml` | [Trial / 实验](docs/trials.md) |
| `failure` 失败案例 | `failures/id.yaml` | [Failure / 失败](docs/trials.md) |
| `paper` 论文 | `papers/id.yaml` | [Research / 论文](papers/unexpected-robot-policy.yaml) |
| `video` 视频 | `videos/id.yaml` | [Video / 视频](#video) |
| `prompt` 提示词 | `prompts/id.yaml` | [Panda prompt / 示例](prompts/panda-blocks.yaml) |
| `guide`, `benchmark`, `tool`, `dataset` | `resources/id.yaml` | [Guide / 指南](resources/skydive-setup.yaml) |

Use `added` for the date submitted (YYYY-MM-DD). One primary HTTPS URL per entry. A follow-up can reference a stable section of the source, a public issue or a separate report. If a trial is a failure, record it once under either experiments or failures. Give videos and prompts their own public URLs. Link material instead of uploading large media, private logs or copied assets.

`added` 填投稿日期。每条记录使用唯一的 HTTPS 主链接。同一项目下的补充材料可以链接到独立章节、公开 Issue 或报告。同一次失败不重复投到两个目录。视频、提示词请链接原始页面，勿直接上传大文件、私有日志或无权转载的素材。

## Video

Link to the original post on GitHub, X, Xiaohongshu or the creator's site. Include the author and describe the visible action. A video can be submitted without hosting it here. The homepage separates recordings of Skydive from scripted simulation walkthroughs.

请提供 GitHub、X、小红书或作者网站的原帖链接，注明作者和视频中的操作。不需要把视频上传到仓库。Skydive 实测进入首页，脚本演示收录在项目指南。

### Outcomes and observations · 结果与观察

For a recorded demo, use `outcome` only when the source establishes the final result. Choose `success`, `partial` or `failure` and cite the source in `evidence`. A mid-task clip defaults to `unknown`. A correction or a warning can go in `incident` without changing the final result. Scripted walkthroughs have no result label.

演示视频的 `outcome` 依据原帖中的最终结果填写，成功用 `success`，部分完成用 `partial`，失败用 `failure`。在 `evidence` 中附来源。只有中间片段时留空，默认标为 `unknown`。可用 `incident` 记录纠错或异常，单独描述它与最终结果的关系。脚本回放不标结果。

To contribute a capability observation, use `capability.topic` with one of `retargeting`, `alignment`, `long-horizon`, `bimanual` or `hardware`. Describe the action and time in `capability.observation`. Both `observation` and `incident` accept `en`, `zh` or both. See [a change of goal](videos/panda-redirect.yaml) and [a recovered error](videos/christmas-box.yaml).

能力观察用 `capability.topic` 选择实时改指令、空间对位、长程规划、双臂协作或真机泛化，在 `capability.observation` 中描述能核对的动作和时间。`observation` 和 `incident` 均支持 `zh` 和 `en`。参考[临时换目标](videos/panda-redirect.yaml)和[中途纠错](videos/christmas-box.yaml)。

Use [the trial format](docs/trials.md) to report a replication, including failed attempts. / 独立复测请按[实验记录格式](docs/trials.md)投稿，失败的尝试也欢迎。

### Demo previews · 演示预览

Use the creator’s actual demo. An `image` can reference the original GitHub repository’s screenshot or GIF, or an X video poster. For a permitted still from the linked recording, save a JPEG of up to 512 KiB at `assets/frames/<entry-id>.jpg` and set `frame: {at: "00:15"}`. Use `clip: 2` for the second clip of a post. For a frame from a preview GIF, add `source: preview` inside `frame` and provide `links.preview`. The time refers to that GIF. Choose one preview method per entry.

只展示作者的原始演示。可用 `image` 引用同仓库截图、GIF 或 X 视频原封面。也可以把允许展示的原片截图存为 `assets/frames/<条目ID>.jpg`（最多 512 KiB），并填 `frame: {at: "00:15"}`。同帖多段视频可在 `frame` 里用 `clip: 2` 指明第二段。若截自作者的 GIF，在 `frame` 内加 `source: preview`，用 `links.preview` 标注原图，时间按 GIF 计算。两种预览方式任选其一。

Keep the action and creator credits visible. Omit signed URLs, account UI and unrelated personal details. If a preview is unavailable, submit the original link alone. / 保留关键动作和作者署名。不要提交临时签名链接、登录界面或无关个人信息。没有合适的画面时只提交原帖链接，禁止用生成图、示意图或其他项目的素材代替。

**16∶9 thumbnails · 缩略图**

Use a 16∶9 preview for both the Top 10 and the compact list. If a still has a different shape, keep the original and run the following with FFmpeg. Replace the example ID and path with your own. / 前十和缩略列表共用 16∶9 预览。其他比例的静帧请保留原图，并用 FFmpeg 居中裁剪。把下例中的 ID 和原图路径换成自己的即可。

```bash
sh scripts/thumbnail.sh server-assembly assets/frames/server-assembly.jpg
python check.py --write
```

Commit the crop at `assets/thumbnails/<entry-id>.jpg`. For a remote still, pass a local copy to the script and keep the original URL in `image`. Use an existing 16∶9 GIF directly to preserve animation. / 提交生成的缩略图。外链静图使用本地副本裁剪，`image` 保留原网址。已符合比例的 GIF 直接使用原图，保留动画。

For a scripted walkthrough use only `evidence.scripted`, link to the author's explanation, and supply `project` and `environment: [simulation]`. Use `links.demo` for the playable scene. [Example](videos/panda-stack.yaml). Optional `name_zh` localizes the title. Project maintainers can use `image` for a permitted preview hosted on raw.githubusercontent.com.

脚本演示只填 `evidence.scripted`，附原作者的脚本说明、项目 ID 和仿真环境。可用 `links.demo` 链接在线关卡，用 `name_zh` 补充中文标题。[示例](videos/panda-stack.yaml)。项目条目可用 `image` 指向允许展示的 GitHub 原始预览图。

Example only / 格式示例。Replace the URLs, names and date before submitting. / 投稿前请替换链接、名称和日期。

```yaml
kind: video
name: Example tabletop recording
url: https://example.org/tabletop/recording
added: 2026-12-15
description:
  zh: 在仿真中尝试抓取方块，画面包含鼠标操作和抓取结果。
environment: [simulation]
tasks: [manipulation]
controls: [mouse]
evidence:
  demonstrated: https://example.org/tabletop/recording
```

## Tags and evidence · 标签和证据

Each project needs `environment`, `embodiment`, `tasks` and `controls`. Add `platforms` when known. Other entries can link back with `project: skydive-robot-use`. Use the project ID from the directory name. This link is optional so work outside an existing project is welcome.

项目必须填环境、机器人形态、任务和操作方式，已知平台时也请填写。其他类型可用 `project` 关联现有项目的目录名，独立投稿无需创建父项目。

| Field / 字段 | Values / 示例 |
| --- | --- |
| environment | `[simulation]`, `[hardware]` or both for a project / 项目可以同时包含两者 |
| embodiment | `[single-arm, dual-arm, humanoid, quadruped, mobile-robot, drone, dexterous-hand]` |
| tasks | `[manipulation, navigation, locomotion, long-horizon, data-collection]` |
| platforms | `[mujoco, isaac-sim, genesis, ros2, browser]` |
| controls | `[keyboard, mouse, gui, teleoperation]` |

The task index uses `tasks`, `embodiment` and `kind`. A demo may match several groups. Use `dual-arm` for a two-arm platform, `humanoid` for a humanoid, `locomotion` for walking and `long-horizon` for a sequence of dependent steps. [Grouping rules](scripts/discovery.py)

任务索引按 `tasks`、`embodiment` 和 `kind` 自动归类。同一条目可归入多个任务。双臂平台和人形机器人分别用 `dual-arm` 和 `humanoid` 标明形态，行走和多步骤长程任务分别用 `locomotion` 和 `long-horizon` 标明任务。[查看分组规则](scripts/discovery.py)

Except for environment, tags can be extended with lowercase words and hyphens. For Skydive work involving hardware add `supervision` and describe human oversight. A maintainer checks the underlying evidence before accepting a claim. / 除环境外，标签可以用小写字母、数字和连字符扩展。涉及 Skydive 真机操作的记录请用 `supervision` 说明人工监督情况，维护者会审核证据。

Each evidence key points to a public source. The labels `related` and `scripted` must each stand alone. Other labels can coexist regardless of task outcome.

每项证据都需要公开链接。`related` 和 `scripted` 各自只能独立使用，其他证据可以并列。证据类型与任务结果分别记录。

| Key | Use / 使用条件 |
| --- | --- |
| `instructions` | Explicit Skydive workflow / 明确的 Skydive 操作说明 |
| `demonstrated` | Author's recording or documented attempt / 作者演示或过程记录 |
| `reproduced` | Independent attempt with setup and outcome / 有配置和结果的独立复现 |
| `benchmarked` | Scored evaluation with protocol and raw counts / 有评测协议和原始计数的量化结果 |
| `related` | Background paper, tool, benchmark, guide or dataset / 仅作背景的论文、工具、基准、指南或数据集 |
| `scripted` | Script-driven simulation video / 脚本驱动的仿真任务视频 |

## Local checks · 本地检查

Use Python 3.10+ from the repository root. / 在仓库根目录使用 Python 3.10 及以上版本。

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python check.py
python -m unittest discover -s tests -v
```

[Entry schema](schemas/entry.schema.json) · [Review and publishing guide / 审核与发布](docs/maintainers.md)

Only submit original catalog text you can share under [CC0](LICENSE). External work stays with its creators. Do not include secrets, private addresses or identifying information in screenshots or logs. / 原创条目说明按 CC0 分享，引用材料保留原作者许可。请清理截图和日志中的密钥、内部地址和个人信息。
