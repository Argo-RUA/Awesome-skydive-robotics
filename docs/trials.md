# One task, one record · 单次实验记录

Use the upstream benchmark's own instructions and scorer whenever available. This page describes the metadata needed to interpret a run. It does not define a new benchmark.

优先使用原项目的提示词和判分规则。以下模板用于说明一次实验的条件，方便其他人判断结果是否可比。

## Before starting · 开始前

- Save the project commit, task and initial layout or seed. If a link resamples a layout, record that fact. / 记下版本、任务和布局。链接会重新抽题时请注明。
- Use a fresh session. Keep solution notes, logs and unrelated private windows out of view. / 使用新会话，隐藏攻略、日志和私人窗口。
- Set a time limit in advance. Record the client version, speed setting, visible cameras and permitted inputs. / 提前约定时间上限，记录客户端版本、速度档位、可见相机和允许的输入。

## Trial card · 可复制模板

```yaml
project_url:
commit_or_version:
task:
layout_or_seed:
environment: simulation
operator: Skydive
client_version_and_speed:
visible_observations:
allowed_controls:
prompt_or_link:
time_limit_seconds:
elapsed_wall_seconds:
simulated_seconds:
action_count_and_unit:
human_interventions:
resets:
outcome: # success | failure | timeout | interrupted | unknown
scorer_and_raw_result:
evidence_url:
failure_observation:
```

## After the run · 完成后

Keep the first attempt even if a retry works. Report successes and total starts together. Flag interrupted trials and assisted runs separately. Compare action counts only when one action means the same thing. A drag can contain hundreds of pointer updates.

保留第一次尝试，包括失败。汇报成功数与总启动次数，单列中断和人工干预。一次拖动可能产生几百次指针更新，比较动作数前先统一口径。

**Example observation / 观察描述示例** — “The fingers closed above the handle. The door angle stayed unchanged.” This is an illustration of wording, not a recorded trial. “夹爪在把手上方闭合，门角度没有变化。” 这只是写法示例。

For physical robots, link an existing supervised report and describe operator intervention. The simulation instructions here cover software only. / 真机条目请引用已有的受监督实验并注明人工干预情况。本文的复现说明仅适用于仿真。
