"""Deterministic daily ranking. Inputs are public counts, never arbitrary weights in a PR."""
from bisect import bisect_left, bisect_right
from collections import defaultdict
from datetime import date
from urllib.parse import urlsplit

HOSTS = {
    "X": ("x.com", "twitter.com"),
    "小红书": ("xiaohongshu.com", "xhslink.com", "rednote.com"),
    "GitHub": ("github.com", "github.io"),
}
TOP_N = 10


def source(url):
    host = urlsplit(url).hostname or ""
    for name, domains in HOSTS.items():
        if any(host == d or host.endswith("." + d) for d in domains):
            return name
    return "Others"


def day(value):
    if not isinstance(value, str):
        raise ValueError("heat dates must be YYYY-MM-DD")
    return date.fromisoformat(value)


def eligible(item):
    return (item["kind"] in {"project", "video", "experiment", "failure"}
            and not {"related", "scripted"}.intersection(item["evidence"]))


def score(pool, count, age, stale):
    """Midrank with a five-observation prior, plus a modest discovery allowance."""
    mid = (bisect_left(pool, count) + bisect_right(pool, count)) / 2
    signal = (mid + 5 * count / (count + 50)) / (len(pool) + 5) if count else 0
    return (20 + 80 * signal) * 2 ** (-(age + max(0, stale - 2)) / 7)


def rank(items, snapshot):
    today = day(snapshot["as_of"])
    observations = snapshot["observations"]
    if not isinstance(observations, dict):
        raise ValueError("heat observations must be keyed by entry ID")
    pools = defaultdict(list)
    candidates = []
    enriched = []
    for item in items:
        platform = source(item["url"])
        record = dict(item, source_platform=platform)
        enriched.append(record)
        if not eligible(item) or item["id"] not in observations:
            continue
        row = observations[item["id"]]
        metric = "stars" if platform == "GitHub" else "likes"
        keys = {"url", "published", "checked", metric}
        if not isinstance(row, dict) or set(row) != keys or row["url"] != item["url"]:
            raise ValueError(f"{item['id']}: check heat URL and required fields {sorted(keys)}")
        count = row[metric]
        published, checked = day(row["published"]), day(row["checked"])
        if type(count) is not int or count < 0 or not published <= checked <= today:
            raise ValueError(f"{item['id']}: invalid public count or dates")
        age, stale = (today - published).days, (today - checked).days
        if stale > 14:
            continue
        record["heat"] = dict(metric=metric, count=count, published=row["published"],
                              checked=row["checked"], as_of=snapshot["as_of"])
        pools[platform].append(count)
        candidates.append((record, count, age, stale))
    for pool in pools.values():
        pool.sort()
    ordered = []
    for record, count, age, stale in candidates:
        points = score(pools[record["source_platform"]], count, age, stale)
        record["heat"]["score"] = round(points, 1)
        ordered.append((-points, age, record["id"], record))
    # A project's best recording can represent it. Never sum reposts or trials.
    seen = set()
    for _, _, _, record in sorted(ordered):
        work = record.get("project", record["id"])
        if work not in seen:
            seen.add(work)
            record["heat"]["rank"] = len(seen)
    return enriched
