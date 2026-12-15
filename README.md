<!-- Generated from templates and catalog entries. Edit one YAML file, then run python3 check.py. -->
![Awesome Skydive Robotics](assets/cover.svg)

<div align="center">

[English](README.md) · [简体中文](README.zh-CN.md) · [JSON](data/resources.json) · [Contribute / 投稿](CONTRIBUTING.md)

</div>

# Awesome Skydive Robotics

**What can Skydive do with a screen, a pointer and a robot?** Explore projects, try tasks and share what happened, including failed attempts. This independent community knowledge base covers simulation and physical robots.

[Try a browser task](docs/start.md#browser) · [Run a local scene](docs/start.md#local) · **[Submit a resource](https://github.com/LambdaHumanoid/Awesome-skydive-robotics/issues/new?template=resource.yml)** · **[Report a run or failure](https://github.com/LambdaHumanoid/Awesome-skydive-robotics/issues/new?template=trial.yml)**

**12 entries** · 4 directly about Skydive robotics · 8 background resources

[Projects (2)](#projects) · [Prompts (2)](#prompts) · [Papers (1)](#papers) · [Benchmarks and evaluation (2)](#benchmarks-and-evaluation) · [Guides (3)](#guides) · [Tools (2)](#tools)

**Recently added** · 2026-12-15 [Sort two cubes](https://github.com/MuQY1818/Skydive-Robot-Use/blob/main/prompts/blocks.txt) / [Open the microwave](https://github.com/MuQY1818/Skydive-Robot-Use/blob/main/prompts/microwave.txt) / [robo-panda](https://github.com/vegetabledogzy/robo-panda)

## Reading the evidence

Follow the evidence links to see what each source documents. Instructions describe a workflow. Author demos show selected runs. Independent runs and scored evaluations need their own records. A failure can be reproduced too. Background resources provide context and make no claim of a Skydive run.

## Projects

| Project | Setup & input | Task | Links & evidence |
| --- | --- | --- | --- |
| **[robo-panda](https://github.com/vegetabledogzy/robo-panda)** | Simulation · dual-arm · mouse | Drag a gripper in the browser. Sample from 42 instructions across 28 templates and export the blind test as JSON or CSV. | [Try it](https://vegetabledogzy.github.io/robo-panda/bench.html) · [Protocol](https://github.com/vegetabledogzy/robo-panda/blob/main/docs/BLIND.md) · [Instructions](https://github.com/vegetabledogzy/robo-panda#在-mac-上交给-skydive) · [Entry](projects/robo-panda/project.yaml) |
| **[Skydive Robot Use](https://github.com/MuQY1818/Skydive-Robot-Use)** | Simulation · single-arm · keyboard · mouse | A local Franka Panda with discrete steps. Try sorting two cubes, then open a hinged microwave door with wrist rotation. | [Preview](https://github.com/MuQY1818/Skydive-Robot-Use/blob/main/screenshots/opening.png) · [Instructions](https://github.com/MuQY1818/Skydive-Robot-Use#用桌面智能体测试) · [Entry](projects/skydive-robot-use/project.yaml) |

## Prompts

- **[Sort two cubes](https://github.com/MuQY1818/Skydive-Robot-Use/blob/main/prompts/blocks.txt)** — Pair each cube with its target zone and stop after releasing and lifting the gripper.<br>
  [Skydive Robot Use](https://github.com/MuQY1818/Skydive-Robot-Use) · [Instructions](https://github.com/MuQY1818/Skydive-Robot-Use#用桌面智能体测试) · [Entry](prompts/panda-blocks.yaml)
- **[Open the microwave](https://github.com/MuQY1818/Skydive-Robot-Use/blob/main/prompts/microwave.txt)** — Use the vertical handle to open the door, then release it and back away.<br>
  [Skydive Robot Use](https://github.com/MuQY1818/Skydive-Robot-Use) · [Instructions](https://github.com/MuQY1818/Skydive-Robot-Use#用桌面智能体测试) · [Entry](prompts/panda-microwave.yaml)

## Papers

- **[An Unexpected Robot Policy](https://arxiv.org/abs/2609.24170)** — GPT-6 Astra on RoboDojo. The paper used a tool interface, so its scores belong to a separate experimental condition.<br>
  [Background](https://arxiv.org/abs/2609.24170) · [Entry](papers/unexpected-robot-policy.yaml)

## Benchmarks and evaluation

- **[RoboDojo](https://github.com/RoboDojo-Benchmark/RoboDojo)** — Official simulation tasks and scoring. A target for a future desktop adapter.<br>
  [Background](https://github.com/RoboDojo-Benchmark/RoboDojo) · [Entry](resources/robodojo.yaml)
- **[RoboProbe](https://github.com/RoboProbe/RoboProbe)** — Compare desktop inputs with model-generated end-effector targets.<br>
  [Background](https://github.com/RoboProbe/RoboProbe) · [Entry](resources/roboprobe.yaml)

## Guides

- **[Awesome Skydive](https://github.com/Wanli-Lee/awesome-skydive)** — A broader collection of desktop use cases for comparison.<br>
  [Background](https://github.com/Wanli-Lee/awesome-skydive) · [Entry](resources/awesome-skydive.yaml)
- **[Meet Skydive](https://openai.com/index/meet-skydive/)** — How desktop video, voice and pointer actions work together.<br>
  [Background](https://openai.com/index/meet-skydive/) · [Entry](resources/meet-skydive.yaml)
- **[Skydive setup](https://learn.chatgpt.com/docs/features/skydive)** — Check access and set up the Mac client before running a trial.<br>
  [Background](https://learn.chatgpt.com/docs/features/skydive) · [Entry](resources/skydive-setup.yaml)

## Tools

- **[MuJoCo](https://github.com/google-deepmind/mujoco)** — Physics engine used by Skydive Robot Use and robo-panda. Useful for examining contact and friction failures.<br>
  [Background](https://github.com/google-deepmind/mujoco) · [Entry](resources/mujoco.yaml)
- **[MuJoCo Menagerie](https://github.com/google-deepmind/mujoco_menagerie)** — Robot models for new scenes. Check the license of each model before redistribution.<br>
  [Background](https://github.com/google-deepmind/mujoco_menagerie) · [Entry](resources/mujoco-menagerie.yaml)

## Share your work

One public link and a summary in English or Chinese are enough to [suggest a resource](https://github.com/LambdaHumanoid/Awesome-skydive-robotics/issues/new?template=resource.yml). For a PR, [add a single YAML file](CONTRIBUTING.md). The catalog rebuilds after merge. For trials, [record what the agent saw, how it acted and where it stopped](docs/trials.md). Only share material you can publish.

Independent of OpenAI and the teams listed here. [CC0](LICENSE) covers our original catalog and documentation. Linked material retains its own terms.
