<!-- Generated from templates and YAML. See CONTRIBUTING.md. -->
![Awesome Skydive Robotics](assets/skydive-robotics.jpg)

<div align="center">

**Can Skydive open a microwave with just a screen, a mouse and a keyboard?**

[Try a blind task](https://vegetabledogzy.github.io/robo-panda/sim.html#lang=en&blind=1&n=1&by=agent)　·　[Run it on your Mac](docs/start.md#local)　·　[Share a demo](https://github.com/LambdaHumanoid/Awesome-skydive-robotics/issues/new?template=resource.yml)　·　[简体中文](README.zh-CN.md)

</div>

<table>
<tr>
<td width="50%" valign="top"><a href="https://vegetabledogzy.github.io/robo-panda/bench.html"><img src="https://raw.githubusercontent.com/vegetabledogzy/robo-panda/main/media/preview.gif" alt="robo-panda" width="100%"></a><br><b><a href="https://github.com/vegetabledogzy/robo-panda">robo-panda</a></b>　<a href="https://vegetabledogzy.github.io/robo-panda/bench.html">Launch simulator →</a><br>Drag the gripper in a browser. Try one of 42 instructions with the mouse or hand the controls to Skydive.</td>
<td width="50%" valign="top"><a href="https://github.com/MuQY1818/Skydive-Robot-Use#用桌面智能体测试"><img src="https://raw.githubusercontent.com/MuQY1818/Skydive-Robot-Use/main/screenshots/opening.png" alt="Skydive Robot Use" width="100%"></a><br><b><a href="https://github.com/MuQY1818/Skydive-Robot-Use">Skydive Robot Use</a></b>　<a href="https://github.com/MuQY1818/Skydive-Robot-Use#用桌面智能体测试">See controls →</a><br>Rotate the wrist, grasp the handle and pull the door open with keyboard steps on a simulated Panda.</td>
</tr>
</table>

*Previews by the project authors. Scripted replays illustrate the task and do not count as Skydive results.*

## Watch the move, then try it

[Scripted walkthroughs](https://github.com/vegetabledogzy/robo-panda#视频与练习) from [robo-panda](https://github.com/vegetabledogzy/robo-panda). Click an illustration to watch the clip or try the same scene.

<table>
<tr>
<td width="50%" valign="top"><a href="https://vegetabledogzy.github.io/robo-panda/media/stack.mp4"><img src="assets/tasks/01-stack.svg" alt="Stack three cubes" width="100%"></a><br><b><a href="https://vegetabledogzy.github.io/robo-panda/media/stack.mp4">▶ Stack three cubes</a></b>　<a href="https://vegetabledogzy.github.io/robo-panda/sim.html?task=stack">Try the task →</a><br>Build the tower in the requested color order.</td>
<td width="50%" valign="top"><a href="https://vegetabledogzy.github.io/robo-panda/media/swap.mp4"><img src="assets/tasks/02-swap.svg" alt="Swap the blocks" width="100%"></a><br><b><a href="https://vegetabledogzy.github.io/robo-panda/media/swap.mp4">▶ Swap the blocks</a></b>　<a href="https://vegetabledogzy.github.io/robo-panda/sim.html?task=swap">Try the task →</a><br>Use the spare pad and press the button after each move.</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://vegetabledogzy.github.io/robo-panda/media/cover.mp4"><img src="assets/tasks/03-cover.svg" alt="Find the hidden colors" width="100%"></a><br><b><a href="https://vegetabledogzy.github.io/robo-panda/media/cover.mp4">▶ Find the hidden colors</a></b>　<a href="https://vegetabledogzy.github.io/robo-panda/sim.html?task=cover">Try the task →</a><br>Cover all three blocks, then reveal red, green and blue in order.</td>
<td width="50%" valign="top"><a href="https://vegetabledogzy.github.io/robo-panda/media/tubes.mp4"><img src="assets/tasks/04-tubes.svg" alt="Fill the rack" width="100%"></a><br><b><a href="https://vegetabledogzy.github.io/robo-panda/media/tubes.mp4">▶ Fill the rack</a></b>　<a href="https://vegetabledogzy.github.io/robo-panda/sim.html?task=tubes">Try the task →</a><br>Keep each tube upright as it slides into the rack.</td>
</tr>
</table>

## Give Skydive a prompt

- [Sort two cubes](https://github.com/MuQY1818/Skydive-Robot-Use/blob/main/prompts/blocks.txt) — Pair each cube with its target zone and stop after releasing and lifting the gripper.
- [Open the microwave](https://github.com/MuQY1818/Skydive-Robot-Use/blob/main/prompts/microwave.txt) — Use the vertical handle to open the door, then release it and back away.

## Share an attempt

What did the gripper miss? Where did the agent recover? [Report a success or failure](https://github.com/LambdaHumanoid/Awesome-skydive-robotics/issues/new?template=trial.yml) with the task, controls and any human help. A short recording is enough to start.

Found a demo on **GitHub, X or Xiaohongshu**? [Send the original post](https://github.com/LambdaHumanoid/Awesome-skydive-robotics/issues/new?template=resource.yml) with credit to the creator. You can also [contribute one YAML file](CONTRIBUTING.md) in English or Chinese.

<details>
<summary><b>Explore papers, benchmarks and tools</b></summary>

### Papers

- [An Unexpected Robot Policy](https://arxiv.org/abs/2609.24170) — GPT-6 Astra on RoboDojo. The paper used a tool interface, so its scores belong to a separate experimental condition.

### Benchmarks and evaluation

- [RoboDojo](https://github.com/RoboDojo-Benchmark/RoboDojo) — Official simulation tasks and scoring. A target for a future desktop adapter.
- [RoboProbe](https://github.com/RoboProbe/RoboProbe) — Compare desktop inputs with model-generated end-effector targets.
- [Skydive-RUA](https://github.com/VisionChengzhuo/skydive-embodied-harness) — Compare a LIBERO controller that uses a model API and simulator state with screen-only control.

### Guides

- [Awesome Skydive](https://github.com/Wanli-Lee/awesome-skydive) — A broader collection of desktop use cases for comparison.
- [Meet Skydive](https://openai.com/index/meet-skydive/) — How desktop video, voice and pointer actions work together.
- [Skydive setup](https://learn.chatgpt.com/docs/features/skydive) — Check access and set up the Mac client before running a trial.

### Tools

- [MuJoCo](https://github.com/google-deepmind/mujoco) — Physics engine used by Skydive Robot Use and robo-panda. Useful for examining contact and friction failures.
- [MuJoCo Menagerie](https://github.com/google-deepmind/mujoco_menagerie) — Robot models for new scenes. Check the license of each model before redistribution.

</details>

---

[How to compare runs](docs/trials.md) · [Download the catalog](data/resources.json) · [Contributing](CONTRIBUTING.md) · [CC0](LICENSE)

Independent community project. Cover and task diagrams are illustrations. Project previews and videos belong to their credited sources.
