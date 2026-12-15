# First experiment · 第一次尝试

Choose a route below. Start [Skydive in ChatGPT for Mac](https://learn.chatgpt.com/docs/features/skydive) separately. Keep only the task visible. / 任选一种方式，单独启动 Mac 版 ChatGPT 的 Skydive，只展示任务窗口。

## Browser

[One task in English](https://vegetabledogzy.github.io/robo-panda/sim.html#lang=en&blind=1&n=1&by=agent) · [中文随机一题](https://vegetabledogzy.github.io/robo-panda/sim.html#lang=zh&blind=1&n=1&by=agent) · [Lobby / 盲测大厅](https://vegetabledogzy.github.io/robo-panda/bench.html)

For a blind test, choose Computer Use Agent in the lobby. Start a fresh session, use the lobby's instructions and save the [first attempt report](https://github.com/vegetabledogzy/robo-panda/blob/main/docs/BLIND.md). [RoboDojo Lite](https://vegetabledogzy.github.io/robo-panda/tasks.html) uses independent scenes and scoring. Keep these results separate from official RoboDojo.

盲测时在大厅选择 Computer Use Agent，新开会话并使用大厅给出的指令，保存首试报告。RoboDojo Lite 有独立场景和评分规则，成绩需与官方 RoboDojo 分开记录。

## Local

[Skydive Robot Use](https://github.com/MuQY1818/Skydive-Robot-Use) documents macOS, Python 3.13 and Tk. Review the upstream code and dependencies before running. / 上游验证的环境为 macOS、Python 3.13 和 Tk。运行前请检查原项目代码和依赖。

```bash
git clone https://github.com/MuQY1818/Skydive-Robot-Use.git
cd Skydive-Robot-Use
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python stride.py
```

| Task / 任务 | Prompt / 提示词 | Save / 保留 |
| --- | --- | --- |
| Sort two cubes / 方块分拣 | [blocks.txt](https://github.com/MuQY1818/Skydive-Robot-Use/blob/main/prompts/blocks.txt) | Final frame and placement log / 最终画面和落区日志 |
| Open the door / 微波炉开门 | [microwave.txt](https://github.com/MuQY1818/Skydive-Robot-Use/blob/main/prompts/microwave.txt) | Door angle and release frame / 门角度和夹爪松开时的画面 |

Close the first window, then run `python microwave.py` for the second task. Send only the matching prompt to Skydive. / 关闭第一个窗口后，执行 `python microwave.py` 切换任务，只把对应的提示词发给 Skydive。

[Record the attempt / 记录实验](trials.md) · [Back to catalog / 返回目录](../README.md)
