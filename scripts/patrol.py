"""Private discovery checkpoints. Run from a trusted checkout on the maintainer's Mac."""
import argparse
import fcntl
import json
import os
import tempfile
from datetime import datetime, timedelta, timezone
from pathlib import Path

CN = timezone(timedelta(hours=8))
SOURCES = ("x", "rednote", "github")
STATES = ("ok", "login", "offline", "limited", "network", "partial", "publish_failed")
ROOT = Path.home() / ".local/state/skydive-robotics"


def plan(data, now):
    result = {}
    for name in SOURCES:
        row = data.get(name, {})
        last = row.get("last_discovery") or row.get("first_attempt")
        start = datetime.fromisoformat(last) if last else now
        result[name] = dict(row, since=(start - timedelta(hours=2)).isoformat())
    return {"started": now.isoformat(), "sources": result}


def record(data, name, status, started, now):
    if started.tzinfo is None or started > now:
        raise ValueError("Expected an offset-aware scan start no later than now")
    row = data.setdefault(name, {})
    if "attempt" in row and started <= datetime.fromisoformat(row["attempt"]):
        raise ValueError("Duplicate or older scan")
    previous = row.get("status")
    alert = previous != status and (status != "ok" or previous is not None)
    row.update(attempt=started.astimezone(CN).isoformat(), status=status)
    row.setdefault("first_attempt", row["attempt"])
    if status == "ok":
        row["last_discovery"] = row["attempt"]
    return {"source": name, "notify": alert, **row}


CHECK_FILE = Path(__file__).resolve().parents[1] / "data/last-check.json"


def stamp(started, statuses, now, path=CHECK_FILE):
    """Publish only the coverage time of a complete, successful discovery pass."""
    if set(statuses) != set(SOURCES) or any(v != "ok" for v in statuses.values()):
        raise ValueError("Incomplete discovery pass")
    if started.tzinfo is None or started > now:
        raise ValueError("Invalid check time")
    if path.exists():
        previous = datetime.fromisoformat(json.loads(path.read_text())["last_check"])
        if started < previous:
            raise ValueError("Cannot roll the clock back")
    public = {"last_check": started.astimezone(CN).isoformat(timespec="seconds")}
    path.write_text(json.dumps(public, indent=2) + "\n", encoding="utf-8")
    return public


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="action", required=True)
    sub.add_parser("plan")
    clock = sub.add_parser("stamp")
    clock.add_argument("started", type=datetime.fromisoformat)
    for name in SOURCES:
        clock.add_argument("--" + name, required=True, choices=STATES)
    save = sub.add_parser("record")
    save.add_argument("source", choices=SOURCES)
    save.add_argument("status", choices=STATES)
    save.add_argument("started", type=datetime.fromisoformat)
    args = parser.parse_args()
    ROOT.mkdir(mode=0o700, parents=True, exist_ok=True)
    path = ROOT / "discovery.json"
    with (ROOT / "discovery.lock").open("a") as lock:
        fcntl.flock(lock, fcntl.LOCK_EX)
        data = json.loads(path.read_text()) if path.exists() else {}
        now = datetime.now(CN).replace(microsecond=0)
        if args.action == "plan":
            result = plan(data, now)
        elif args.action == "stamp":
            result = stamp(args.started, {k: getattr(args, k) for k in SOURCES}, now)
        else:
            result = record(data, args.source, args.status, args.started, now)
            with tempfile.NamedTemporaryFile("w", dir=ROOT, delete=False) as fp:
                json.dump(data, fp, indent=2)
            os.replace(fp.name, path)
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
