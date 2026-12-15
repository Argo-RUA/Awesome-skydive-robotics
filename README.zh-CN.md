<!-- Generated from templates and catalog entries. Edit one YAML file, then run python3 check.py. -->
![Awesome Skydive Robotics](assets/cover.svg)

<div align="center">

[English](README.md) · [简体中文](README.zh-CN.md) · [JSON](data/resources.json) · [Contribute / 投稿](CONTRIBUTING.md)

</div>

# Awesome Skydive Robotics

**只给 Skydive 看屏幕和操作控件，它能让机器人完成哪些任务？** 这里是社区共建的 Skydive 具身智能知识库，收录仿真与真机项目、实验、论文、视频、提示词和失败案例。

[浏览器挑战一题](docs/start.md#browser) · [本地运行仿真](docs/start.md#local) · **[推荐资源](https://github.com/LambdaHumanoid/Awesome-skydive-robotics/issues/new?template=resource.yml)** · **[提交实验或失败案例](https://github.com/LambdaHumanoid/Awesome-skydive-robotics/issues/new?template=trial.yml)**

**共 12 条** · 4 条直接涉及 Skydive 机器人操作 · 8 条背景资料

[项目 (2)](#项目) · [提示词 (2)](#提示词) · [论文 (1)](#论文) · [基准与评测 (2)](#基准与评测) · [使用指南 (3)](#使用指南) · [工具 (2)](#工具)

**最近收录** · 2026-12-15 [Sort two cubes](https://github.com/MuQY1818/Skydive-Robot-Use/blob/main/prompts/blocks.txt) / [Open the microwave](https://github.com/MuQY1818/Skydive-Robot-Use/blob/main/prompts/microwave.txt) / [robo-panda](https://github.com/vegetabledogzy/robo-panda)

## 如何看证据

点击证据链接可以查阅原始材料。操作说明记录了如何尝试，作者演示展示了选定的过程，独立复现和量化评测各需提供记录。失败也可以被复现。标为“背景资料”的条目不代表已有 Skydive 实验。

## 项目

| 项目 | 环境与操作 | 任务 | 入口与证据 |
| --- | --- | --- | --- |
| **[robo-panda](https://github.com/vegetabledogzy/robo-panda)** | 仿真 · 双臂 · 鼠标 | 在浏览器拖动夹爪。盲测从 28 种模板、42 条指令中抽题，支持导出 JSON 或 CSV。 | [在线体验](https://vegetabledogzy.github.io/robo-panda/bench.html) · [评测规则](https://github.com/vegetabledogzy/robo-panda/blob/main/docs/BLIND.md) · [操作说明](https://github.com/vegetabledogzy/robo-panda#在-mac-上交给-skydive) · [记录](projects/robo-panda/project.yaml) |
| **[Skydive Robot Use](https://github.com/MuQY1818/Skydive-Robot-Use)** | 仿真 · 单臂 · 键盘 · 鼠标 | 用按键或按钮控制 Franka Panda。先分拣两个方块，再转动手腕拉开微波炉门。 | [画面预览](https://github.com/MuQY1818/Skydive-Robot-Use/blob/main/screenshots/opening.png) · [操作说明](https://github.com/MuQY1818/Skydive-Robot-Use#用桌面智能体测试) · [记录](projects/skydive-robot-use/project.yaml) |

## 提示词

- **[Sort two cubes](https://github.com/MuQY1818/Skydive-Robot-Use/blob/main/prompts/blocks.txt)** — 把两个方块放进各自的目标区域，松开并抬起夹爪后停止。<br>
  [Skydive Robot Use](https://github.com/MuQY1818/Skydive-Robot-Use) · [操作说明](https://github.com/MuQY1818/Skydive-Robot-Use#用桌面智能体测试) · [记录](prompts/panda-blocks.yaml)
- **[Open the microwave](https://github.com/MuQY1818/Skydive-Robot-Use/blob/main/prompts/microwave.txt)** — 抓住竖把手拉开微波炉门，松开后退离。<br>
  [Skydive Robot Use](https://github.com/MuQY1818/Skydive-Robot-Use) · [操作说明](https://github.com/MuQY1818/Skydive-Robot-Use#用桌面智能体测试) · [记录](prompts/panda-microwave.yaml)

## 论文

- **[An Unexpected Robot Policy](https://arxiv.org/abs/2609.24170)** — GPT-6 Astra 在 RoboDojo 上的研究。论文使用工具调用，成绩需与桌面实验分开统计。<br>
  [背景资料](https://arxiv.org/abs/2609.24170) · [记录](papers/unexpected-robot-policy.yaml)

## 基准与评测

- **[RoboDojo](https://github.com/RoboDojo-Benchmark/RoboDojo)** — 官方仿真任务与判分，可作为未来桌面适配的目标。<br>
  [背景资料](https://github.com/RoboDojo-Benchmark/RoboDojo) · [记录](resources/robodojo.yaml)
- **[RoboProbe](https://github.com/RoboProbe/RoboProbe)** — 可用来对照桌面操作与模型直接输出末端位姿两种方式。<br>
  [背景资料](https://github.com/RoboProbe/RoboProbe) · [记录](resources/roboprobe.yaml)

## 使用指南

- **[Awesome Skydive](https://github.com/Wanli-Lee/awesome-skydive)** — 对照其他桌面任务，寻找可迁移的交互方式。<br>
  [背景资料](https://github.com/Wanli-Lee/awesome-skydive) · [记录](resources/awesome-skydive.yaml)
- **[Meet Skydive](https://openai.com/index/meet-skydive/)** — 了解桌面视频、语音和鼠标操作如何配合。<br>
  [背景资料](https://openai.com/index/meet-skydive/) · [记录](resources/meet-skydive.yaml)
- **[Skydive setup](https://learn.chatgpt.com/docs/features/skydive)** — 检查账号是否可用，配置 Mac 客户端。<br>
  [背景资料](https://learn.chatgpt.com/docs/features/skydive) · [记录](resources/skydive-setup.yaml)

## 工具

- **[MuJoCo](https://github.com/google-deepmind/mujoco)** — Skydive Robot Use 和 robo-panda 使用的物理引擎，便于研究接触和摩擦导致的失败。<br>
  [背景资料](https://github.com/google-deepmind/mujoco) · [记录](resources/mujoco.yaml)
- **[MuJoCo Menagerie](https://github.com/google-deepmind/mujoco_menagerie)** — 可用来搭建新场景的机器人模型，二次分发前请检查各模型的许可。<br>
  [背景资料](https://github.com/google-deepmind/mujoco_menagerie) · [记录](resources/mujoco-menagerie.yaml)

## 参与共建

有公开链接和一段中文或英文介绍，就可以[推荐资源](https://github.com/LambdaHumanoid/Awesome-skydive-robotics/issues/new?template=resource.yml)。通过 PR 投稿只需[新增一份 YAML 文件](CONTRIBUTING.md)，合并后自动生成目录。分享实验时，请[记录智能体看到了什么、做了什么、在哪一步停止](docs/trials.md)。请只分享有权公开的材料。

本项目由社区独立整理，与 OpenAI 及收录团队无隶属关系。[CC0](LICENSE) 适用于原创目录和文档，外部内容保留各自许可。
