# Project guides · 项目操作指南

[Back to Top 10](../README.md) · [返回中文榜单](../README.zh-CN.md) · [Setup / 环境准备](start.md)

## bigym-teleop

<img src="../assets/labels/github.svg" alt="GitHub" height="19" align="absmiddle"> [BiGym 2.0 Teleop](https://github.com/swirl-uk/BiGym2)

BiGym provides a Skydive prompt for closing a kitchen drawer with a simulated G1. The browser shows camera views and controls for walking, arms and grippers. A script drives the mouse in the 3× preview. / BiGym 提供让 Skydive 操作仿真 G1 关上厨房抽屉的提示词。网页并排展示多路相机画面和行走、双臂、夹爪控件。原项目的三倍速预览由脚本控制鼠标。

[![BiGym 2.0 Teleop](../assets/thumbnails/bigym-teleop.jpg)](https://github.com/swirl-uk/BiGym2)

[Controls / 操作说明](https://github.com/swirl-uk/BiGym2#drive-a-humanoid-with-a-computer-use-agent) · [Preview / 原图](https://github.com/swirl-uk/BiGym2/blob/main/docs/images/teleop.webp)

<img src="../assets/labels/red.svg" alt="rednote" height="19" align="absmiddle"> [A simulated Unitree G1 closes the top drawer in BiGym 2.0](https://www.xiaohongshu.com/explore/6b21f0e3000000000b0391dc) / Skydive 根据头部和双腕相机的三路画面，通过网页控件操纵 G1 推上顶层抽屉。作者称，仿真以 50 Hz 实时运行，一句指令后约 40 秒完成任务。片尾 BiGym 显示成功。

## graspdock

<img src="../assets/labels/github.svg" alt="GitHub" height="19" align="absmiddle"> [GraspDock · G1 grasping workbench](https://github.com/jinjjm/graspdock)

The author reports that Skydive used the browser controls to pick up an object with the simulated G1’s two-finger gripper. The five-finger hand is harder to control. The debug demos replay preset trajectories and do not measure Skydive performance. / 作者报告，Skydive 操作网页控件，成功用仿真 G1 的双指夹爪抓起物体，五指灵巧手更难控制。调试模式回放预设轨迹，不计入 Skydive 的抓取表现。

[![GraspDock · G1 grasping workbench](../assets/thumbnails/graspdock.jpg)](https://github.com/jinjjm/graspdock)

[Launch / 在线体验](https://jinjjm.github.io/graspdock/gripper/) · [Controls / 操作说明](https://github.com/jinjjm/graspdock#使用-skydive-抓取)

## pyrua-skydive

<img src="../assets/labels/github.svg" alt="GitHub" height="19" align="absmiddle"> [PyRUA-Skydive · Multi-camera robot control](https://github.com/DAGroup-PKU/PyRUA-Lean/tree/Skydive)

PyRUA streams multiple camera views to Skydive at 15 Hz. It uses depth to map clicks to 3D positions and turns text and hotkeys into robot commands in LIBERO, RoboDojo and RoboCasa365. The preview shows the project’s RoboDojo environment. / PyRUA 以 15 Hz 向 Skydive 传输多路相机画面，结合深度信息将点击位置映射到三维空间，并把文本与快捷键转换为机械臂指令。支持 LIBERO、RoboDojo 和 RoboCasa365。配图为项目的 RoboDojo 仿真环境。

[![PyRUA-Skydive · Multi-camera robot control](../assets/thumbnails/pyrua-skydive.jpg)](https://github.com/DAGroup-PKU/PyRUA-Lean/tree/Skydive)

[Controls / 操作说明](https://github.com/DAGroup-PKU/PyRUA-Lean/blob/Skydive/docs/skydive/RECIPE.md)

## skydive-gui

<img src="../assets/labels/github.svg" alt="GitHub" height="19" align="absmiddle"> [Skydive GUI](https://github.com/gulucaptain/skydive-GUI)

This extension of Skydive in Robotics adds fingertip contact maps and external tactile image streams alongside two camera views. The bowl transfer used pointer replay without the Skydive client. / 在 Skydive in Robotics 双相机画面旁加入双指接触热图，也可接入外部触觉图像流。取碗放盘测试使用鼠标操作回放，未调用 Skydive 客户端。

[![Skydive GUI](../assets/thumbnails/skydive-gui.jpg)](https://github.com/gulucaptain/skydive-GUI)

[Controls / 操作说明](https://github.com/gulucaptain/skydive-GUI/blob/main/docs/guide.zh-CN.md) · [Preview / 原图](https://github.com/gulucaptain/skydive-GUI/blob/main/docs/preview.png)

## skydive-humanoid

<img src="../assets/labels/github.svg" alt="GitHub" height="19" align="absmiddle"> [Skydive-Humanoid](https://github.com/ShengqianChen/Skydive-Humanoid)

Skydive uses a browser console to guide a simulated Unitree G1 as it picks up a soda can and moves it to an open drawer or a blue plate. After five attempts, the team reports that G1 placed the can in the drawer in 37 seconds but could not close it in the next 118 seconds. / Skydive 通过网页控制仿真宇树 G1，任务是抓起饮料罐，放进打开的抽屉或放到蓝色盘子上。团队报告，经过五次试错，G1 用 37 秒将罐子放入抽屉，随后 118 秒内未能关上抽屉。

[![Skydive-Humanoid](../assets/thumbnails/skydive-humanoid.jpg)](https://github.com/ShengqianChen/Skydive-Humanoid)

[Launch / 在线体验](https://shengqianchen.github.io/Skydive-Humanoid/) · [Controls / 操作说明](https://github.com/ShengqianChen/Skydive-Humanoid#controls) · [Preview / 原图](https://github.com/ShengqianChen/Skydive-Humanoid/blob/main/docs/media/carry.webp)

## skydive-robot-harness

<img src="../assets/labels/github.svg" alt="GitHub" height="19" align="absmiddle"> [Skydive Robot Harness · RoboDojo](https://github.com/by-luckk/skydive-robot-harness)

Skydive reads three camera views and types one command at a time to control two X5 arms in Isaac Sim. Seven of ten fixed-layout retests passed. The repository includes prompts, controller versions, failure traces and a script to recompute the results. / Skydive 观察头部和双腕画面，逐条输入指令控制 Isaac Sim 里的双 X5 机械臂。固定布局复测通过 7 项，共 10 项。仓库提供提示词、分版本控制器、失败记录和结果复算脚本。

[![Skydive Robot Harness · RoboDojo](../assets/thumbnails/skydive-robot-harness.jpg)](https://github.com/by-luckk/skydive-robot-harness)

[Protocol / 评测规则](https://github.com/by-luckk/skydive-robot-harness#protocol) · [Controls / 操作说明](https://github.com/by-luckk/skydive-robot-harness#live-skydive)

<img src="../assets/labels/github.svg" alt="GitHub" height="19" align="absmiddle"> [Mug hanging stops before the step limit](https://github.com/by-luckk/skydive-robot-harness/blob/38cf8546ccc0cbb56b8152f796c116f6b2fcf8cb/docs/media/hang_mugs_random.mp4) / Skydive 尝试把所有杯子挂上杯架。G12 记录在第 355 步以 policy\_eof 结束，未达到 800 步上限，得分为零。日志未说明指令中断原因。

<img src="../assets/labels/github.svg" alt="GitHub" height="19" align="absmiddle"> [Stack blue, yellow and orange blocks in order](https://github.com/by-luckk/skydive-robot-harness/blob/38cf8546ccc0cbb56b8152f796c116f6b2fcf8cb/docs/media/stack_blocks_by_language.mp4) / G12 测试要求 Skydive 从下到上按蓝、黄、橙叠放积木，再让机械臂复位。评测器在第 364 步判定通过，步数上限为 400。

## skylive-so-arm101

<img src="../assets/labels/github.svg" alt="GitHub" height="19" align="absmiddle"> [skylive-so-arm101](https://github.com/monicaffy108-alt/skylive-so-arm101)

The guide asks Skydive to move a red block into a box using browser controls for the arm and gripper. The server defaults to a mock arm. The repository includes a serial driver but shows no Skydive hardware trial. / 作者给出的 Skydive 示例任务是点击网页上的机械臂和夹爪控件，将红色方块放入盒中。服务默认模拟机械臂。仓库已提供串口驱动，尚未展示 Skydive 真机实测。

[Controls / 操作说明](https://github.com/monicaffy108-alt/skylive-so-arm101#use-with-skydive)

## skyrua

<img src="../assets/labels/github.svg" alt="GitHub" height="19" align="absmiddle"> [SkyRUA](https://github.com/HexaFuture/SkyRUA)

A browser shows RoboDojo camera views and a Python editor for controlling two arms. The simulation pauses between commands while the operator inspects the scene. / 网页并排显示 RoboDojo 相机画面和 Python 编辑器，操作者可编写代码控制双臂。代码执行间隙仿真暂停，便于观察场景。

[![SkyRUA](https://raw.githubusercontent.com/HexaFuture/SkyRUA/main/docs/skyrua_demo1.webp)](https://github.com/HexaFuture/SkyRUA)

[Controls / 操作说明](https://github.com/HexaFuture/SkyRUA) · [Preview / 原图](https://github.com/HexaFuture/SkyRUA/blob/main/docs/skyrua_demo1.webp)

<img src="../assets/labels/red.svg" alt="rednote" height="19" align="absmiddle"> [Run two RoboDojo tasks side by side](https://www.xiaohongshu.com/explore/6b215b36000000000401c17b) / Skydive 在同一网页为两个仿真场景编写 Python，按红、绿、蓝顺序揭杯，并把数字排成最大数。RoboDojo 两项均给出 100 分。

## dexjoco

<img src="../assets/labels/github.svg" alt="GitHub" height="19" align="absmiddle"> [SkyDive × DexJoCo](https://github.com/Liang-ZX/SkyDive-RUA-DexJoCo)

A browser interface and prompts let Skydive control simulated Allegro hands with a keyboard. The preview shows a scripted peg lift, not a completed insertion by Skydive. / 项目提供浏览器控制台和提示词，供 Skydive 通过键盘操控仿真 Allegro 灵巧手。预览展示脚本抬起销钉，尚无 Skydive 完成插销的实测结果。

[![SkyDive × DexJoCo](../assets/thumbnails/dexjoco.jpg)](https://github.com/Liang-ZX/SkyDive-RUA-DexJoCo)

[Controls / 操作说明](https://github.com/Liang-ZX/SkyDive-RUA-DexJoCo/blob/main/Skydive.md) · [Preview / 原图](https://github.com/Liang-ZX/SkyDive-RUA-DexJoCo/blob/main/preview.png)

<img src="../assets/labels/red.svg" alt="rednote" height="19" align="absmiddle"> [DexJoCo hand reaches for a tablet keypad](https://www.xiaohongshu.com/explore/6b217a240000000013005f4c) / 仿真灵巧手伸向倾斜平板上的数字键。梁志烜报告，Skydive 还会自主选择观察视角。片段不足以确认解锁成功。

## embodied-rua-skydive

<img src="../assets/labels/github.svg" alt="GitHub" height="19" align="absmiddle"> [Embodied RUA Skydive](https://github.com/FBddcz/Embodied-RUA-Skydive)

A browser interface for Skydive with camera views, keyboard controls and per-run logs for Panda, LIBERO and DexJoCo tasks. The author has not tested the official Skydive client yet. / 行知为 Skydive 提供多视角画面、按钮和键盘控制，可在 Panda、LIBERO 和 DexJoCo 任务中记录每轮操作。作者尚未用官方 Skydive 客户端实测。

[![Embodied RUA Skydive](../assets/thumbnails/embodied-rua-skydive.jpg)](https://github.com/FBddcz/Embodied-RUA-Skydive)

[Controls / 操作说明](https://github.com/FBddcz/Embodied-RUA-Skydive#controls) · [Preview / 原图](https://github.com/FBddcz/Embodied-RUA-Skydive/blob/main/docs/media/panda-desktop.png)

## robo-panda

<img src="../assets/labels/github.svg" alt="GitHub" height="19" align="absmiddle"> [robo-panda](https://github.com/vegetabledogzy/robo-panda)

The MuJoCo benchmark now covers 48 instructions across 28 task templates. Skydive can control the arms through the Mac desktop. The runner supports up to 16 browser workers. Six new household tasks are scored separately. The local console also supports mixed pairs such as Panda and Sawyer. / 这套 MuJoCo 基准现有 48 条指令，覆盖 28 种任务模板。Skydive 可通过 Mac 桌面操作机械臂。评测工具最多可并行运行 16 个浏览器环境。新增的六项家务任务单独计分，本地控制台还支持 Panda 和 Sawyer 等不同机械臂配对。

[![robo-panda](https://raw.githubusercontent.com/vegetabledogzy/robo-panda/main/media/preview.gif)](https://github.com/vegetabledogzy/robo-panda)

[Launch / 在线体验](https://vegetabledogzy.github.io/robo-panda/bench.html) · [Protocol / 评测规则](https://github.com/vegetabledogzy/robo-panda/blob/main/docs/BLIND.md) · [Controls / 操作说明](https://github.com/vegetabledogzy/robo-panda/blob/main/docs/README.zh-CN.md#在-mac-上交给桌面-agent)

<img src="../assets/labels/red.svg" alt="rednote" height="19" align="absmiddle"> [Stack three colors with two arms](https://www.xiaohongshu.com/explore/6b20b6b1000000001100de51) / 作者参照 RoboDojo 搭建了 MuJoCo 场景。00:35，右臂把蓝块移到红绿两块上方，腕部视角显示对齐情况。

### [Scripted walkthroughs / 脚本演示](https://github.com/vegetabledogzy/robo-panda/blob/main/docs/README.zh-CN.md#更多练习场景)

These scripted clips demonstrate the tasks. / 以下为脚本回放，不计入 Skydive 实测。

[Original frame source / 截图来自作者的演示预览](https://github.com/vegetabledogzy/robo-panda/blob/main/media/preview.gif)

<table>
<tr>
<td width="50%" valign="top"><a href="https://vegetabledogzy.github.io/robo-panda/media/stack.mp4"><img src="../assets/frames/panda-stack.jpg" width="100%" alt="三色堆叠" title="预览 00:01" align="absmiddle"></a><br><img src="../assets/labels/github.svg" alt="GitHub" height="19" align="absmiddle"> <a href="https://vegetabledogzy.github.io/robo-panda/media/stack.mp4">Stack three cubes / 三色堆叠</a><br><a href="https://vegetabledogzy.github.io/robo-panda/sim.html?task=stack">Try it / 试一试 →</a></td>
<td width="50%" valign="top"><a href="https://vegetabledogzy.github.io/robo-panda/media/swap.mp4"><img src="../assets/frames/panda-swap.jpg" width="100%" alt="交换方块" title="预览 00:03" align="absmiddle"></a><br><img src="../assets/labels/github.svg" alt="GitHub" height="19" align="absmiddle"> <a href="https://vegetabledogzy.github.io/robo-panda/media/swap.mp4">Swap the blocks / 交换方块</a><br><a href="https://vegetabledogzy.github.io/robo-panda/sim.html?task=swap">Try it / 试一试 →</a></td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://vegetabledogzy.github.io/robo-panda/media/cover.mp4"><img src="../assets/frames/panda-cover.jpg" width="100%" alt="遮挡记忆" title="预览 00:06" align="absmiddle"></a><br><img src="../assets/labels/github.svg" alt="GitHub" height="19" align="absmiddle"> <a href="https://vegetabledogzy.github.io/robo-panda/media/cover.mp4">Find the hidden colors / 遮挡记忆</a><br><a href="https://vegetabledogzy.github.io/robo-panda/sim.html?task=cover">Try it / 试一试 →</a></td>
<td width="50%" valign="top"><a href="https://vegetabledogzy.github.io/robo-panda/media/tubes.mp4"><img src="../assets/frames/panda-tubes.jpg" width="100%" alt="试管入架" title="预览 00:08" align="absmiddle"></a><br><img src="../assets/labels/github.svg" alt="GitHub" height="19" align="absmiddle"> <a href="https://vegetabledogzy.github.io/robo-panda/media/tubes.mp4">Fill the rack / 试管入架</a><br><a href="https://vegetabledogzy.github.io/robo-panda/sim.html?task=tubes">Try it / 试一试 →</a></td>
</tr>
</table>

## skydive-in-robotics

<img src="../assets/labels/github.svg" alt="GitHub" height="19" align="absmiddle"> [Skydive in Robotics](https://github.com/619lyz/skydive-in-robotics)

Try five MuJoCo tasks in a browser. Compare the main and wrist camera views as you guide a Panda arm with drag handles or buttons. / 浏览器中可选 5 个 MuJoCo 任务。对照主视角和腕部相机，用拖拽或按钮操控 Panda 机械臂，也可以用项目提供的提示词测试 Skydive。

[![Skydive in Robotics](../assets/thumbnails/skydive-in-robotics.jpg)](https://github.com/619lyz/skydive-in-robotics)

[Launch / 在线体验](https://619lyz.github.io/skydive-in-robotics/#sim) · [Protocol / 评测规则](https://www.xiaohongshu.com/explore/6b21485c000000002503b4e5) · [Controls / 操作说明](https://github.com/619lyz/skydive-in-robotics/blob/main/docs/guide.zh-CN.md) · [Preview / 原图](https://github.com/619lyz/skydive-in-robotics/blob/main/docs/preview.png)

<img src="../assets/labels/github.svg" alt="GitHub" height="19" align="absmiddle"> [Move the black bowl onto the plate](https://github.com/619lyz/skydive-in-robotics/blob/main/docs/demos/bowl-on-plate.gif) / 仿真 Panda 把黑碗移到白盘上，腕部相机能看到碗落在盘沿内侧。作者以三倍速展示操作。

<img src="../assets/labels/github.svg" alt="GitHub" height="19" align="absmiddle"> [Slide the blue ring over the peg](https://github.com/619lyz/skydive-in-robotics/blob/main/docs/demos/ring-on-peg.gif) / Panda 提起蓝色圆环并将它套到橙色立柱上。腕部视角能看到柱头从环中露出，录像为三倍速。

## skydive-robot-use

<img src="../assets/labels/github.svg" alt="GitHub" height="19" align="absmiddle"> [Skydive Robot Use](https://github.com/MuQY1818/Skydive-Robot-Use)

Use the same MuJoCo control panel as Skydive to steer a Panda arm, sort cubes or pull open a microwave door. / 你和 Skydive 可以用同一套 MuJoCo 控制面板操控 Panda 机械臂，试试分拣方块或拉开微波炉门。

[![Skydive Robot Use](../assets/thumbnails/skydive-robot-use.jpg)](https://github.com/MuQY1818/Skydive-Robot-Use)

[Controls / 操作说明](https://github.com/MuQY1818/Skydive-Robot-Use#用桌面智能体测试) · [Preview / 原图](https://github.com/MuQY1818/Skydive-Robot-Use/blob/main/screenshots/opening.png)

<img src="../assets/labels/github.svg" alt="GitHub" height="19" align="absmiddle"> [Sort two cubes](https://github.com/MuQY1818/Skydive-Robot-Use/blob/main/prompts/blocks.txt) / 把橙块放进绿框、蓝块放进黄框。等两块都完全入框，松开并抬起夹爪后停止。

<img src="../assets/labels/github.svg" alt="GitHub" height="19" align="absmiddle"> [Open the microwave](https://github.com/MuQY1818/Skydive-Robot-Use/blob/main/prompts/microwave.txt) / 抓住竖把手，把门拉到接近 90°，再松开并退离。遇阻时根据画面调整手腕，不重置场景。

## skydive2robot

<img src="../assets/labels/github.svg" alt="GitHub" height="19" align="absmiddle"> [skydive2robot](https://github.com/Hooraydaydayup/skydive2robot)

Skydive uses clicks or sustained presses to move two simulated ARX X5 arms in RoboDojo. The console shows a head camera and two wrist views. The recorded attempt did not complete the pickup. / Skydive 通过单击或长按网页按钮控制 RoboDojo 中的 ARX X5 仿真双臂。控制台同步显示头部和双腕视角，作者公开的这次尝试未能完成抓取。

[![skydive2robot](../assets/thumbnails/skydive2robot.jpg)](https://github.com/Hooraydaydayup/skydive2robot)

[Controls / 操作说明](https://github.com/Hooraydaydayup/skydive2robot/blob/main/SKYDIVE_PROMPT_HOLD.txt) · [Preview / 原图](https://github.com/Hooraydaydayup/skydive2robot/blob/main/demo/hold-control.png)
