# Record one attempt · 记录一次尝试

**[Submit without Git / 直接提交 Issue](https://github.com/LambdaHumanoid/Awesome-skydive-robotics/issues/new?template=trial.yml)** · [Contributor guide / 投稿指南](../CONTRIBUTING.md)

Use the original scorer when available. Save the task, initial layout, project version, visible cameras, allowed controls and time limit. Start a fresh session with solution notes and logs out of view. Record any intervention or reset, including zero. Remove private data before sharing links.

优先使用原项目的判分方式，保存任务、初始布局、版本、可见相机、允许的操作和时限。新开会话并隐藏攻略和日志，记录包括零次在内的人工干预和重置次数。发布前请清理隐私信息。

## Experiment · 实验

Save as `experiments/your-id.yaml`. Both examples on this page are fictional format examples and are excluded from the catalog. Use one public report URL per attempt. / 文件放在 `experiments/your-id.yaml`。本页两个例子都是虚构的格式示例，不计入目录。每次尝试应有独立的公开报告链接。

```yaml
kind: experiment
name: Example lift attempt
url: https://example.org/reports/lift-01
added: 2026-12-15
description:
  en: Lift one cube and hold it for two seconds.
environment: [simulation]
controls: [keyboard]
tasks: [manipulation]
evidence:
  reproduced: https://example.org/reports/lift-01
trial:
  version: "v1.0"
  task: Lift one cube
  layout: seed-13
  client: Skydive on macOS
  outcome: success
  interventions: 0
  resets: 0
  seconds: 43
  scorer: Two seconds above the marked line
  observation: The cube stayed above the line for three seconds.
```

## Failure · 失败案例

Save as `failures/your-id.yaml`. Describe what you observed at the point of failure. Separate suspected causes from observations. / 文件放在 `failures/your-id.yaml`。说明失败发生时画面里出现了什么，把推测与实际观察分开。

```yaml
kind: failure
name: Example missed handle
url: https://example.org/reports/door-02
added: 2026-12-15
description:
  zh: 尝试开门时夹爪在把手上方闭合。
environment: [simulation]
controls: [mouse]
evidence:
  demonstrated: https://example.org/reports/door-02
trial:
  version: "v1.0"
  task: 拉开柜门
  outcome: failure
  interventions: 0
  observation: 夹爪闭合时没有接触把手，门角度保持不变。
```

## Interpreting a trial · 如何解读

- Use `success`, `partial`, `failure`, `timeout`, `interrupted` or `unknown`. Reserve `partial` for a confirmed subset of goals at the end of the run. Failure entries accept only `failure`, `timeout` and `interrupted`. / 尝试结束时明确完成了部分目标才填 `partial`。失败案例限失败、超时或中断。结局不明的尝试填 `unknown`，放在实验目录。
- For an independent test of a catalog entry, set top-level `replication_of` to its video or project ID. Point `evidence.reproduced` to the new report. Only `trial.outcome: success` earns a blue replication label. Other attempts keep their own outcome. / 复测已有演示或项目时，在顶层用 `replication_of` 填原条目 ID，在 `evidence.reproduced` 中填独立报告链接。只有成功的复测才显示蓝色复现标签，其他复测按实际结果展示。
- Record one environment per file. Include `supervision` for hardware. In `trial`, `version`, `task`, `outcome`, `interventions` and `observation` are required. `seconds` measures wall time. Put a prompt URL in `trial.prompt` if public. / 每条记录只对应一种环境。真机需说明监督方式。保留版本、任务、结果、干预次数和观察记录。用时按实际经过时间计算，可附公开提示词链接。
- Keep the first attempt even when a retry works. Put action units, simulation time, full scoring data and raw counts in the linked report. A drag may contain many pointer updates. / 重试成功后仍应保留首试结果。动作统计口径、仿真时间、原始分数与总次数写进链接中的报告。一次拖动可能包含许多指针更新。
- Link an existing supervised hardware report only. These instructions cover reporting and simulation. / 真机条目请引用已有的受监督实验，本文只涉及记录方式与仿真。
