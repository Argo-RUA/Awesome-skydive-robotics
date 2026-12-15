"""Read one safe, independently reviewable YAML file per entry."""
import json
import math
import re
from datetime import date, datetime
from pathlib import Path
from urllib.parse import urlsplit

import imagesize
import yaml
from jsonschema import Draft202012Validator, FormatChecker
from .ranking import source

ROOT = Path(__file__).resolve().parents[1]
SCHEMA = json.loads((ROOT / "schemas/entry.schema.json").read_text(encoding="utf-8"))
VALIDATOR = Draft202012Validator(SCHEMA, format_checker=FormatChecker())
FOLDERS = {
    "project": "projects", "experiment": "experiments", "failure": "failures",
    "prompt": "prompts", "paper": "papers", "video": "videos",
    "tool": "resources", "guide": "resources", "benchmark": "resources",
    "dataset": "resources",
}
RUNS = {"experiment", "failure"}


class EntryLoader(yaml.SafeLoader):
    """Keep dates as strings and reject ambiguous or recursive YAML."""

    def compose_node(self, parent, index):
        if self.check_event(yaml.AliasEvent):
            raise ValueError("YAML aliases are not allowed")
        return super().compose_node(parent, index)

    def construct_mapping(self, node, deep=False):
        seen = set()
        for key, _ in node.value:
            if not isinstance(key, yaml.ScalarNode) or key.tag != "tag:yaml.org,2002:str":
                raise ValueError("use plain string keys")
            if key.value in seen:
                raise ValueError(f"duplicate YAML key: {key.value}")
            seen.add(key.value)
        return super().construct_mapping(node, deep)


EntryLoader.add_constructor("tag:yaml.org,2002:timestamp", EntryLoader.construct_scalar)


def url_key(value):
    """Ignore URL spelling differences without merging distinct prompt files."""
    parsed = urlsplit(value)
    if not parsed.hostname or parsed.username is not None or parsed.port == 0:
        raise ValueError("use a public HTTPS URL without credentials")
    host = parsed.hostname
    path = parsed.path.rstrip("/")
    if source(value) == "X" and (m := re.fullmatch(r"/(?:[^/]+|i/web)/status/([0-9]+)", path)):
        return "x.com", 443, "/status/" + m[1], "", ""
    if source(value) == "小红书" and (m := re.fullmatch(
            r"/(?:explore|search_result|discovery/item)/([0-9a-f]{24})", path)):
        return "xiaohongshu.com", 443, "/explore/" + m[1], "", ""
    if host in ("github.com", "www.github.com"):
        host = "github.com"
        pieces = path.split("/")
        if len(pieces) >= 3:
            pieces[1] = pieces[1].lower()
            pieces[2] = pieces[2].lower().removesuffix(".git")
            path = "/".join(pieces)
    return host, parsed.port or 443, path, parsed.query, parsed.fragment


def require(entry, fields):
    missing = set(fields) - entry.keys()
    if missing:
        raise ValueError("missing fields: " + ", ".join(sorted(missing)))


def validate(entry):
    """Check the schema first, then rules that depend on the type of claim."""
    error = next(VALIDATOR.iter_errors(entry), None)
    if error:
        raise ValueError(f"{error.json_path}: {error.message}")
    for url in [entry["url"], *entry["evidence"].values(), *entry.get("links", {}).values()]:
        url_key(url)
    kind = entry["kind"]
    evidence = set(entry["evidence"])
    if "indexed_at" in entry:
        if (kind not in RUNS | {"video"} or source(entry["url"]) not in {"X", "小红书"}
                or evidence.intersection({"scripted", "related"})
                or datetime.fromisoformat(entry["indexed_at"]).date().isoformat() != entry["added"]):
            raise ValueError("indexed_at requires an original social post and its first catalog date")
    if "image" in entry:
        image = urlsplit(entry["image"])
        origin = urlsplit(entry["url"])
        if image.hostname == "raw.githubusercontent.com":
            repo = "/".join(origin.path.split("/")[:3]) + "/"
            if (origin.hostname != "github.com" or not image.path.lower().startswith(repo.lower())
                    or ".." in image.path.split("/")):
                raise ValueError("image must come from the linked GitHub repository")
        elif image.hostname == "pbs.twimg.com":
            if kind != "video" or source(entry["url"]) != "X":
                raise ValueError("X posters require an X video")
    if "frame" in entry and ("image" in entry or kind not in RUNS | {"video"}):
        raise ValueError("use a frame only for a recording without another image")
    if entry.get("frame", {}).get("source") == "preview" and not entry.get("links", {}).get("preview"):
        raise ValueError("a frame from a preview must include links.preview")
    if "order" in entry and "scripted" not in evidence:
        raise ValueError("order is only for scripted walkthroughs")
    if "scripted" in evidence:
        if evidence != {"scripted"} or kind != "video":
            raise ValueError("scripted is exclusive to task walkthroughs")
        require(entry, ["project", "environment"])
        if entry["environment"] != ["simulation"]:
            raise ValueError("scripted walkthroughs must use simulation")
    if "related" in evidence:
        if len(evidence) != 1 or kind in RUNS | {"project", "prompt", "video"}:
            raise ValueError("related is exclusive and only for background resources")
    elif "hardware" in entry.get("environment", []):
        require(entry, ["supervision"])
    if kind == "project":
        require(entry, ["environment", "embodiment", "tasks", "controls"])
        if "project" in entry:
            raise ValueError("a project cannot be a child of another project")
    if kind == "video" and not evidence.intersection({"demonstrated", "reproduced", "benchmarked", "scripted"}):
        raise ValueError("a video needs demo or run evidence")
    if "outcome" in entry and (kind != "video" or "scripted" in evidence):
        raise ValueError("outcome is for recorded demos only, use trial.outcome for trials")
    if {"capability", "incident"}.intersection(entry) and (
            kind not in RUNS | {"video"} or "scripted" in evidence):
        raise ValueError("a capability or incident needs a recording or trial")
    if "replication_of" in entry and (kind not in RUNS or "reproduced" not in evidence):
        raise ValueError("replication_of requires an independent trial with reproduced evidence")
    if kind in RUNS:
        require(entry, ["environment", "controls", "trial"])
        if len(entry["environment"]) != 1:
            raise ValueError("record one environment per trial")
        if not evidence.intersection({"demonstrated", "reproduced", "benchmarked"}):
            raise ValueError("a trial needs demo or run evidence")
        trial = entry["trial"]
        if kind == "failure" and trial["outcome"] not in {"failure", "timeout", "interrupted"}:
            raise ValueError("a failure needs outcome failure, timeout or interrupted")
        if "prompt" in trial:
            url_key(trial["prompt"])
        if not math.isfinite(trial.get("seconds", 0)):
            raise ValueError("trial seconds must be finite")
    elif "trial" in entry:
        raise ValueError("only an experiment or failure can have a trial")


def check_jpeg(root, rel, label):
    file = root / rel
    if not file.is_file() or file.resolve() != root.resolve() / rel:
        raise ValueError(f"missing or linked {label}: {rel}")
    if file.stat().st_size > 512 * 1024:
        raise ValueError(f"{label} must be at most 512 KiB")
    data = file.read_bytes()
    if not (data.startswith(b"\xff\xd8\xff") and data.endswith(b"\xff\xd9")):
        raise ValueError(f"expected a JPEG {label}")
    width, height = imagesize.get(str(file))
    if width <= 0 or height <= 0:
        raise ValueError(f"invalid dimensions for {rel}")
    return width, height


def attach_preview(entry, root, slug):
    """Keep the source in image. A separate crop follows the entry through rank changes."""
    dimensions = None
    if "frame" in entry:
        entry["image"] = f"assets/frames/{slug}.jpg"
        dimensions = check_jpeg(root, entry["image"], "demo frame")
    thumb = f"assets/thumbnails/{slug}.jpg"
    if (root / thumb).exists() or (root / thumb).is_symlink():
        if "image" not in entry:
            raise ValueError(f"{thumb} needs an original image or frame")
        dimensions = check_jpeg(root, thumb, "thumbnail")
        entry["thumbnail"] = thumb
    if dimensions and dimensions[0] * 9 != dimensions[1] * 16:
        raise ValueError(f"expected a 16:9 preview, run sh scripts/thumbnail.sh {slug} SOURCE-IMAGE")


def read_entry(path, root):
    if path.is_symlink() or path.stat().st_size > 65536:
        raise ValueError("use a regular YAML file up to 64 KiB")
    entry = yaml.load(path.read_text(encoding="utf-8"), Loader=EntryLoader)
    validate(entry)
    kind = entry["kind"]
    slug = path.parent.name if kind == "project" else path.stem
    if not re.fullmatch(SCHEMA["$defs"]["slug"]["pattern"], slug) or len(slug) > 72:
        raise ValueError("use a lowercase hyphenated ID (max 72 characters)")
    expected = Path(FOLDERS[kind]) / (f"{slug}/project.yaml" if kind == "project" else f"{slug}.yaml")
    if path.relative_to(root) != expected:
        raise ValueError(f"expected path {expected}")
    attach_preview(entry, root, slug)
    return dict(entry, id=slug, source=expected.as_posix())


def load(root=ROOT):
    entries, urls, errors = {}, {}, []
    folders = set(FOLDERS.values())
    for top in root.iterdir():
        if top.name.startswith(".") or top.name in folders or top.name in {"venv", "node_modules"}:
            continue
        for path in (top.rglob("*") if top.is_dir() else [top]):
            if path.suffix.lower() in {".yml", ".yaml"} and path.is_file():
                errors.append(f"{path.relative_to(root)}: unknown catalog folder, see CONTRIBUTING.md")
    for folder in sorted(folders):
        for path in sorted((root / folder).rglob("*")):
            if path.is_dir():
                continue
            rel = path.relative_to(root)
            try:
                item = read_entry(path, root)
                key = url_key(item["url"])
                if item["id"] in entries:
                    raise ValueError(f"duplicate ID from {entries[item['id']]['source']}")
                if key in urls:
                    raise ValueError(f"duplicate primary URL from {urls[key]}")
                entries[item["id"]] = item
                urls[key] = rel
            except (ValueError, yaml.YAMLError, OSError, RecursionError, OverflowError) as exc:
                errors.append(f"{rel}: {exc}")
    for item in entries.values():
        if "replication_of" in item:
            original = entries.get(item["replication_of"])
            if not original or original["kind"] not in {"video", "project"} or "scripted" in original["evidence"]:
                errors.append(f"{item['source']}: unknown or invalid replication target {item['replication_of']}")
            elif not set(item["environment"]) <= set(original.get("environment", item["environment"])):
                errors.append(f"{item['source']}: replication environment differs from original")
            elif url_key(item["evidence"]["reproduced"]) == url_key(original["url"]):
                errors.append(f"{item['source']}: independent evidence must differ from the original source")
        if "project" in item:
            parent = entries.get(item["project"])
            if not parent or parent["kind"] != "project":
                errors.append(f"{item['source']}: unknown project {item['project']}")
            elif not set(item.get("environment", [])) <= set(parent["environment"]):
                errors.append(f"{item['source']}: environment conflicts with parent project")
    if errors:
        raise ValueError("\n".join(errors))
    if not entries:
        raise ValueError("empty catalog")
    return sorted(entries.values(), key=lambda x: (-date.fromisoformat(x["added"]).toordinal(), x["id"]))
