# Add a resource · 投稿指南

Open an issue using the resource form or send a pull request. English and Chinese submissions are both welcome. / 可以提交 Issue 或 PR，中文和英文均可。

1. Link the primary repository, report or public demo. Include the specific page that mentions Skydive. / 附原始链接和提到 Skydive 的具体页面。
2. Describe the robot, task, observations, controls and whether the environment is simulated. / 写明机器人、任务、观测、控制方式和仿真或真机环境。
3. Distinguish instructions, author demonstrations and independent reproduction. For a result, add a [trial card](docs/trials.md) and public evidence. A failed attempt is useful. / 区分操作说明、作者演示和独立复现。提交成绩时请附实验卡和公开证据，失败也欢迎。
4. Remove credentials, personal data and unrelated desktop content from evidence. / 请清理密钥、个人信息和无关桌面画面。

For a PR, update both READMEs and `data/resources.json`. Use `simulation` or `hardware` only for projects with explicit Skydive instructions or evidence. Use `guide`, `research` or `building` for context. Run `python3 check.py` before submitting. / PR 请同步更新双语首页和数据文件，执行本地检查。没有明确 Skydive 操作说明或证据的项目请放在背景资料区。
