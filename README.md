![Awesome Skydive Robotics](assets/cover.svg)

<div align="center">

[English](README.md) · [简体中文](README.zh-CN.md) · [Trial protocol / 实验记录](docs/trials.md) · [JSON](data/resources.json) · [Contribute / 投稿](CONTRIBUTING.md)

</div>

# Awesome Skydive Robotics

What can Skydive do with the same robot controls a human sees? This independent collection tracks screen-based robot experiments, the prompts behind them and the evidence for each result.

**[Try one browser task →](https://vegetabledogzy.github.io/robo-panda/sim.html#lang=en&blind=1&n=1&by=agent)** · [Watch the gripper pose in a still frame](https://github.com/MuQY1818/Skydive-Robot-Use/blob/main/screenshots/opening.png) · [Run a local scene](#local-setup)

## Choose a control style

| Task | Input | Start here | Evidence to save |
| --- | --- | --- | --- |
| Sort two cubes | Step buttons or keys | [Task prompt](https://github.com/MuQY1818/Skydive-Robot-Use/blob/main/prompts/blocks.txt) | Final frame and placement log |
| Pull a microwave door open | Translation, wrist and grip | [Task prompt](https://github.com/MuQY1818/Skydive-Robot-Use/blob/main/prompts/microwave.txt) | Door angle and release frame |
| Solve a hidden tabletop task | Mouse drag | [Blind test lobby](https://vegetabledogzy.github.io/robo-panda/bench.html?lang=en) | [First attempt report](https://github.com/vegetabledogzy/robo-panda/blob/main/docs/BLIND.md) |

### Projects with Skydive instructions

- **[Skydive Robot Use](https://github.com/MuQY1818/Skydive-Robot-Use)** — A local Franka Panda with discrete steps. Try sorting two cubes, then open a hinged microwave door with wrist rotation.
- **[robo-panda](https://github.com/vegetabledogzy/robo-panda)** — Drag the gripper in a browser. The blind test samples 42 instructions across 28 templates and exports JSON or CSV.

**Evidence as of 2026-12-15** · Both maintainers document a desktop workflow. We reviewed their instructions. No independent Skydive scores or physical robot runs have been verified here. A scripted physics check alone cannot establish agent performance.

### Local setup

For the first two tasks use a graphical Python environment with Tk support. The project documents macOS with Python 3.13.

```bash
git clone https://github.com/MuQY1818/Skydive-Robot-Use.git
cd Skydive-Robot-Use
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python stride.py
```

Close the first window and run `python microwave.py` for the second task. Start Skydive separately in ChatGPT for Mac. Show only the task window and give it the linked prompt. For blind tests use the lobby's own instructions in a fresh session. [Record a trial](docs/trials.md).

## Skydive essentials

- **[Meet Skydive](https://openai.com/index/meet-skydive/)** — How desktop video, voice and pointer actions work together.
- **[Skydive setup](https://learn.chatgpt.com/docs/features/skydive)** — Check access and set up the Mac client before running a trial.
- **[Awesome Skydive](https://github.com/Wanli-Lee/awesome-skydive)** — A broader collection of desktop use cases for comparison.

## Benchmarks and related research

The [robo-panda task catalog](https://vegetabledogzy.github.io/robo-panda/tasks.html) includes RoboDojo Lite. These tasks have their own scenes and scoring. Keep them separate from official RoboDojo results.

- **[RoboDojo](https://github.com/RoboDojo-Benchmark/RoboDojo)** — Official simulation tasks and scoring. A target for a future desktop adapter.
- **[RoboProbe](https://github.com/RoboProbe/RoboProbe)** — Compare desktop inputs with model-generated end-effector targets.
- **[An Unexpected Robot Policy](https://arxiv.org/abs/2609.24170)** — GPT-6 Astra on RoboDojo. The paper used a tool interface, so its scores belong to a separate experimental condition.

## Build a new scene

- **[MuJoCo](https://github.com/google-deepmind/mujoco)** — Physics engine used by both demos. Useful for examining contact and friction failures.
- **[MuJoCo Menagerie](https://github.com/google-deepmind/mujoco_menagerie)** — Robot models for new scenes. Check the license of each model before redistribution.

## Help extend the collection

We welcome documented failures, new interfaces, mobile robots and supervised hardware reports. [Submit a resource](CONTRIBUTING.md) with a primary link and an explicit description of what the agent saw and controlled.

Independent community project. No affiliation with OpenAI or the cited teams. [CC0](LICENSE) applies to our original catalog and documentation. Linked projects retain their own terms.
