![Awesome Skydive Robotics](assets/cover.svg)

<div align="center">

[English](README.md) · [简体中文](README.zh-CN.md) · [Trial protocol / 实验记录](docs/trials.md) · [JSON](data/resources.json) · [Contribute / 投稿](CONTRIBUTING.md)

</div>

# Awesome Skydive Robotics

只给 Skydive 看屏幕，用人类也能操作的控件，它能让机器人完成什么任务？这里收集项目入口、提示词、复现方法和可核查的实验记录。

**[浏览器直接挑战一题 →](https://vegetabledogzy.github.io/robo-panda/sim.html#lang=zh&blind=1&n=1&by=agent)** · [查看开门时的夹爪画面](https://github.com/MuQY1818/Skydive-Robot-Use/blob/main/screenshots/opening.png) · [记录一次实验](docs/trials.md)

## 从一个任务开始

| 任务 | 操作方式 | 入口 | 建议保留 |
| --- | --- | --- | --- |
| 双色方块分拣 | 步长按钮或键盘 | [分拣提示词](https://github.com/MuQY1818/Skydive-Robot-Use/blob/main/prompts/blocks.txt) | 最终画面、方块落区日志 |
| 拉开微波炉门 | 平移、转腕、开合 | [开门提示词](https://github.com/MuQY1818/Skydive-Robot-Use/blob/main/prompts/microwave.txt) | 门角度、夹爪松开时的画面 |
| 随机桌面盲测 | 鼠标拖动 | [盲测大厅](https://vegetabledogzy.github.io/robo-panda/bench.html?lang=zh) | [首试报告](https://github.com/vegetabledogzy/robo-panda/blob/main/docs/BLIND.md) |

### 已提供 Skydive 操作说明的项目

- **[Skydive Robot Use](https://github.com/MuQY1818/Skydive-Robot-Use)** — 本地 Franka Panda 仿真。先用定步幅按钮分拣两个方块，再转动手腕拉开微波炉门。
- **[robo-panda](https://github.com/vegetabledogzy/robo-panda)** — 在浏览器拖动夹爪。盲测从 28 种模板、42 条指令中抽题，支持导出 JSON 或 CSV。

截至 2026-12-15，已查阅两个项目的操作说明。本合集暂未独立验证 Skydive 成功率或真机实验。固定脚本能验证物理行为，无法证明智能体自主完成任务。

### 在 Mac 上运行本地场景

前两项任务需要图形桌面和带 Tk 的 Python。原项目记录的环境是 macOS 和 Python 3.13。

```bash
git clone https://github.com/MuQY1818/Skydive-Robot-Use.git
cd Skydive-Robot-Use
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python stride.py
```

关闭分拣窗口后，用 `python microwave.py` 切换到微波炉。单独启动 Mac 版 ChatGPT 的 Skydive，只展示仿真窗口，发送表里的对应提示词。做盲测时新开会话，使用大厅生成的指令，避免提前展示解题过程。

## Skydive 使用指南

- **[Meet Skydive](https://openai.com/index/meet-skydive/)** — 了解桌面视频、语音和鼠标操作如何配合。
- **[Skydive setup](https://learn.chatgpt.com/docs/features/skydive)** — 检查账号是否可用，配置 Mac 客户端。
- **[Awesome Skydive](https://github.com/Wanli-Lee/awesome-skydive)** — 对照其他桌面任务，寻找可迁移的交互方式。

## 评测与相关研究

[robo-panda 题库](https://vegetabledogzy.github.io/robo-panda/tasks.html)中的 RoboDojo Lite 使用独立场景和判分规则，成绩要与官方 RoboDojo 分开记录。

- **[RoboDojo](https://github.com/RoboDojo-Benchmark/RoboDojo)** — 官方仿真任务与判分，可作为未来桌面适配的目标。
- **[RoboProbe](https://github.com/RoboProbe/RoboProbe)** — 可用来对照桌面操作与模型直接输出末端位姿两种方式。
- **[An Unexpected Robot Policy](https://arxiv.org/abs/2609.24170)** — GPT-6 Astra 在 RoboDojo 上的研究。论文使用工具调用，成绩需与桌面实验分开统计。

## 搭建新场景

- **[MuJoCo](https://github.com/google-deepmind/mujoco)** — 两个项目共用的物理引擎，便于研究接触和摩擦导致的失败。
- **[MuJoCo Menagerie](https://github.com/google-deepmind/mujoco_menagerie)** — 可用来搭建新场景的机器人模型，二次分发前请检查各模型的许可。

## 参与共建

欢迎提交失败案例、新的控制界面、移动机器人和有人监督的真机实验。请在[投稿](CONTRIBUTING.md)时附原始来源，写清智能体看到了什么、能操作哪些控件。

本项目由社区独立整理，与 OpenAI 和收录团队无隶属关系。原创目录和文档采用 [CC0](LICENSE)，外部项目保留各自的许可。
