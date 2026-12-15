"""Group catalog entries for browsing without changing their rank or evidence."""
from collections import defaultdict

from .catalog import RUNS
from .ranking import eligible

TASKS = {
    "manipulation": (("Manipulation", "物体操作"),
                     ("How does the arm line up with the target?", "机械臂怎样对准目标、调整位置？")),
    "bimanual": (("Dual arms", "双臂操作"),
                 ("Which arm does what?", "左右臂分别承担哪些动作？")),
    "humanoid": (("Humanoids", "人形机器人"),
                 ("How do keyboard inputs control the hands and feet?", "键盘指令如何控制手脚？")),
    "locomotion": (("Locomotion", "行走与移动"),
                   ("What controls the gait and direction?", "谁在控制步态和前进方向？")),
    "long-horizon": (("Long horizon", "长程任务"),
                     ("How does the robot track steps and recover from errors?", "如何跟踪进度、衔接步骤和纠错？")),
    "benchmarks": (("Benchmarks", "基准评测"),
                   ("What counts as success? How are attempts scored?", "任务怎样判定成功，如何计分？")),
}
CAPABILITIES = {
    "retargeting": (
        ("Live corrections", "实时纠错"),
        ("How reliably can the robot switch targets during grasping, transport or release?",
         "分别在抓取、搬运或松手时改口，机器人能稳定换对目标吗？")),
    "alignment": (
        ("Spatial alignment", "空间对位"),
        ("How often does placement succeed from different starting positions?",
         "换几个初始位置，有几次能准确放到目标区域？")),
    "long-horizon": (
        ("Long sequences", "长程规划"),
        ("Which steps use preset skills? How many finish without human help?",
         "哪些步骤调用了预设技能？有几步无需人接手？")),
    "bimanual": (
        ("Two-arm coordination", "双臂协作"),
        ("Which steps require both arms to move together?",
         "哪些步骤需要两只手臂同步动作？")),
    "hardware": (
        ("Hardware generalization", "真机泛化"),
        ("Does the same instruction work after moving the camera or changing the object?",
         "换相机位置或更换物体后，同一句指令还能奏效吗？")),
}
FAILURES = {"failure", "timeout", "interrupted"}


def outcome(item):
    if item["kind"] in RUNS:
        return item["trial"]["outcome"]
    if item["kind"] == "video" and "scripted" not in item["evidence"]:
        return item.get("outcome", "unknown")
    return None


def with_replications(items):
    """Attach independent attempts to the exact work they tested, for display only."""
    reports = defaultdict(list)
    for item in items:
        if original := item.get("replication_of"):
            reports[original].append(item)
    return [dict(item, replications=reports.get(item["id"], [])) for item in items]


def count_works(items):
    """Count unranked work too. A replication always links to an existing project or demo."""
    return len({item.get("project", item["id"]) for item in items
                if eligible(item) and "replication_of" not in item})


def task_keys(item):
    if item["kind"] == "benchmark":
        return {"benchmarks"}
    if not eligible(item):
        return set()
    tasks = set(item.get("tasks", []))
    body = set(item.get("embodiment", []))
    groups = set()
    if tasks & {"manipulation", "pick-and-place", "assembly", "sorting", "stacking",
                "door-opening", "drawing", "grasping"}:
        groups.add("manipulation")
    if "dual-arm" in body or "bimanual" in tasks:
        groups.add("bimanual")
    if "humanoid" in body:
        groups.add("humanoid")
    if tasks & {"locomotion", "navigation"}:
        groups.add("locomotion")
    if "long-horizon" in tasks:
        groups.add("long-horizon")
    return groups


def task_groups(items):
    """Use a project's highest-ranked example in each matching task."""
    groups = {key: {} for key in TASKS}
    for item in sorted(items, key=lambda x: x.get("heat", {}).get("rank", float("inf"))):
        for key in task_keys(item):
            work = item.get("project") or item.get("replication_of") or item["id"]
            groups[key].setdefault(work, item)
    return [(*TASKS[key], list(group.values())) for key, group in groups.items() if group]
