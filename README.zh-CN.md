<!-- 由模板和 YAML 生成。投稿请看 CONTRIBUTING.md。 -->
![Awesome Skydive Robotics](assets/skydive-robotics.jpg)

<div align="center">

**只看屏幕、只用鼠标和键盘，Skydive 能指挥机械臂拉开微波炉门吗？**

[浏览器里试一题](https://vegetabledogzy.github.io/robo-panda/sim.html#lang=zh&blind=1&n=1&by=agent)　·　[在 Mac 上运行](docs/start.md#local)　·　[分享演示](https://github.com/LambdaHumanoid/Awesome-skydive-robotics/issues/new?template=resource.yml)　·　[English](README.md)

</div>

<table>
<tr>
<td width="50%" valign="top"><a href="https://vegetabledogzy.github.io/robo-panda/bench.html"><img src="https://raw.githubusercontent.com/vegetabledogzy/robo-panda/main/media/preview.gif" alt="robo-panda" width="100%"></a><br><b><a href="https://github.com/vegetabledogzy/robo-panda">robo-panda</a></b>　<a href="https://vegetabledogzy.github.io/robo-panda/bench.html">进入仿真 →</a><br>在浏览器里拖动夹爪，从 42 条指令中抽一题。自己试一次，或交给 Skydive。</td>
<td width="50%" valign="top"><a href="https://github.com/MuQY1818/Skydive-Robot-Use#用桌面智能体测试"><img src="https://raw.githubusercontent.com/MuQY1818/Skydive-Robot-Use/main/screenshots/opening.png" alt="Skydive Robot Use" width="100%"></a><br><b><a href="https://github.com/MuQY1818/Skydive-Robot-Use">Skydive Robot Use</a></b>　<a href="https://github.com/MuQY1818/Skydive-Robot-Use#用桌面智能体测试">查看操作方法 →</a><br>在本地仿真里用按键转动手腕，夹住竖把手，沿着铰链的弧线拉开微波炉门。</td>
</tr>
</table>

*预览来自项目作者。脚本回放仅展示操作过程，不计入 Skydive 实测。*

## 看一遍，再自己试

[robo-panda](https://github.com/vegetabledogzy/robo-panda) 的[脚本演示](https://github.com/vegetabledogzy/robo-panda#视频与练习)。点击示意图看视频，或进入同一关卡操作。

<table>
<tr>
<td width="50%" valign="top"><a href="https://vegetabledogzy.github.io/robo-panda/media/stack.mp4"><img src="assets/tasks/01-stack.svg" alt="三色堆叠" width="100%"></a><br><b><a href="https://vegetabledogzy.github.io/robo-panda/media/stack.mp4">▶ 三色堆叠</a></b>　<a href="https://vegetabledogzy.github.io/robo-panda/sim.html?task=stack">自己试试 →</a><br>按指定色序把三个方块叠成塔。</td>
<td width="50%" valign="top"><a href="https://vegetabledogzy.github.io/robo-panda/media/swap.mp4"><img src="assets/tasks/02-swap.svg" alt="交换方块" width="100%"></a><br><b><a href="https://vegetabledogzy.github.io/robo-panda/media/swap.mp4">▶ 交换方块</a></b>　<a href="https://vegetabledogzy.github.io/robo-panda/sim.html?task=swap">自己试试 →</a><br>借空垫交换红蓝方块，每搬一次按一次黄钮。</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://vegetabledogzy.github.io/robo-panda/media/cover.mp4"><img src="assets/tasks/03-cover.svg" alt="遮挡记忆" width="100%"></a><br><b><a href="https://vegetabledogzy.github.io/robo-panda/media/cover.mp4">▶ 遮挡记忆</a></b>　<a href="https://vegetabledogzy.github.io/robo-panda/sim.html?task=cover">自己试试 →</a><br>盖住三个色块，再按红、绿、蓝的顺序揭杯。</td>
<td width="50%" valign="top"><a href="https://vegetabledogzy.github.io/robo-panda/media/tubes.mp4"><img src="assets/tasks/04-tubes.svg" alt="试管入架" width="100%"></a><br><b><a href="https://vegetabledogzy.github.io/robo-panda/media/tubes.mp4">▶ 试管入架</a></b>　<a href="https://vegetabledogzy.github.io/robo-panda/sim.html?task=tubes">自己试试 →</a><br>竖直夹住管帽，把三支试管逐一放入架孔。</td>
</tr>
</table>

## 复制提示词给 Skydive

- [方块分拣](https://github.com/MuQY1818/Skydive-Robot-Use/blob/main/prompts/blocks.txt) — 把两个方块放进各自的目标区域，松开并抬起夹爪后停止。
- [拉开微波炉门](https://github.com/MuQY1818/Skydive-Robot-Use/blob/main/prompts/microwave.txt) — 抓住竖把手拉开微波炉门，松开后退离。

## 你的机械臂卡在哪一步？

夹爪擦过了把手，还是滑落后又抓了回来？[记录一次成功或失败](https://github.com/LambdaHumanoid/Awesome-skydive-robotics/issues/new?template=trial.yml)，写明任务、操作方式和人工介入情况。只有一段短录屏也欢迎投稿。

在 **GitHub、X 或小红书** 上看到好玩的演示？[贴上作者的原帖链接](https://github.com/LambdaHumanoid/Awesome-skydive-robotics/issues/new?template=resource.yml)，或者[提交一份 YAML 文件](CONTRIBUTING.md)，中英文都可以。

<details>
<summary><b>展开论文、评测与工具</b></summary>

### 论文

- [An Unexpected Robot Policy](https://arxiv.org/abs/2609.24170) — GPT-6 Astra 在 RoboDojo 上的研究。论文使用工具调用，成绩需与桌面实验分开统计。

### 基准与评测

- [RoboDojo](https://github.com/RoboDojo-Benchmark/RoboDojo) — 官方仿真任务与判分，可作为未来桌面适配的目标。
- [RoboProbe](https://github.com/RoboProbe/RoboProbe) — 可用来对照桌面操作与模型直接输出末端位姿两种方式。
- [Skydive-RUA](https://github.com/VisionChengzhuo/skydive-embodied-harness) — 对照 LIBERO 上通过模型 API 和仿真状态控制机械臂的方案，了解它与看屏操作的区别。

### 使用指南

- [Awesome Skydive](https://github.com/Wanli-Lee/awesome-skydive) — 对照其他桌面任务，寻找可迁移的交互方式。
- [Meet Skydive](https://openai.com/index/meet-skydive/) — 了解桌面视频、语音和鼠标操作如何配合。
- [Skydive setup](https://learn.chatgpt.com/docs/features/skydive) — 检查账号是否可用，配置 Mac 客户端。

### 工具

- [MuJoCo](https://github.com/google-deepmind/mujoco) — Skydive Robot Use 和 robo-panda 使用的物理引擎，便于研究接触和摩擦导致的失败。
- [MuJoCo Menagerie](https://github.com/google-deepmind/mujoco_menagerie) — 可用来搭建新场景的机器人模型，二次分发前请检查各模型的许可。

</details>

---

[如何对比实验](docs/trials.md) · [下载完整目录](data/resources.json) · [投稿指南](CONTRIBUTING.md) · [CC0](LICENSE)

社区独立维护。封面和任务图为示意插画，项目预览与视频来自标注的原作者。
