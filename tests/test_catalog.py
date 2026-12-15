"""Examples and concurrent submissions are tested without changing the checkout."""
import json
import re
import tempfile
import unittest
from pathlib import Path

import yaml

from scripts.catalog import ROOT, FOLDERS, EntryLoader, VALIDATOR, load
from scripts.generate import PAGES, SECTIONS, outputs


def samples():
    for doc in ("CONTRIBUTING.md", "docs/trials.md"):
        text = (ROOT / doc).read_text(encoding="utf-8")
        for block in re.findall(r"```yaml\n(.*?)```", text, re.S):
            yield yaml.load(block, Loader=EntryLoader)


class CatalogTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.example = {x["kind"]: x for x in samples()}

    def put(self, name, item):
        path = self.root / name
        path.parent.mkdir(parents=True, exist_ok=True)
        text = item if isinstance(item, str) else yaml.safe_dump(item, allow_unicode=True)
        path.write_text(text, encoding="utf-8")

    def project(self, slug, **changes):
        url = "https://github.com/test/" + slug
        item = dict(kind="project", name=slug, url=url, added="2026-12-15",
                    description={"en": "Move one cube"}, evidence={"instructions": url},
                    environment=["simulation"], embodiment=["dual-arm"],
                    tasks=["manipulation"], controls=["mouse"])
        item.update(changes)
        self.put(f"projects/{slug}/project.yaml", item)

    def test_schema_and_sections_agree(self):
        VALIDATOR.check_schema(VALIDATOR.schema)
        self.assertEqual(set(SECTIONS), set(FOLDERS))
        self.assertEqual(set(FOLDERS), set(VALIDATOR.schema["properties"]["kind"]["enum"]))

    def test_documented_examples_are_accepted(self):
        self.assertEqual(set(self.example), {"experiment", "failure", "video"})
        for kind, sample in self.example.items():
            self.put(f"{FOLDERS[kind]}/example-{kind}.yaml", sample)
        views = outputs(load(self.root))
        self.assertIn("失败 · Example missed handle", views["README.zh-CN.md"])
        self.assertIn("Success · Example lift attempt", views["README.md"])
        records = json.loads(views["data/resources.json"])
        self.assertTrue(all(x["en"] and x["zh"] for x in records))

    def test_two_independent_submissions_combine_deterministically(self):
        self.project("beta")
        self.project("alpha")
        self.assertEqual([e["id"] for e in load(self.root)], ["alpha", "beta"])
        self.assertEqual(len(list(self.root.rglob("*.yaml"))), 2)
        rendered = outputs(load(self.root))
        self.assertEqual(rendered, outputs(load(self.root)))
        for page in PAGES.values():
            for name in ("alpha", "beta"):
                self.assertIn(f'href="https://github.com/test/{name}"', rendered[page])
                self.assertIn(f"projects/{name}/project.yaml", rendered["data/resources.json"])

    def test_one_source_controls_each_view_and_removal(self):
        self.project("alpha")
        self.project("beta")
        self.project("alpha", description={"zh": "描述更新"})
        before = outputs(load(self.root))
        (self.root / "projects/alpha/project.yaml").unlink()
        after = outputs(load(self.root))
        for file in ("docs/projects.md", "data/resources.json"):
            self.assertIn("描述更新", before[file])
            self.assertNotIn("描述更新", after[file])
            self.assertNotIn("projects/alpha/", after[file])
        for page in PAGES.values():
            self.assertNotIn("https://github.com/test/alpha", after[page])

    def test_normalized_duplicate(self):
        self.project("alpha")
        self.project("beta", url="https://github.com/TEST/ALPHA.git/")
        with self.assertRaisesRegex(ValueError, "duplicate primary URL"):
            load(self.root)

    def test_duplicate_ids_across_types(self):
        self.project("alpha")
        self.put("videos/alpha.yaml", self.example["video"])
        with self.assertRaisesRegex(ValueError, "duplicate ID"):
            load(self.root)

    def test_duplicate_key_or_alias(self):
        for value in ("name: A\nname: B", "a: &anchor 1\nb: *anchor"):
            self.put("videos/sample.yaml", value)
            with self.assertRaisesRegex(ValueError, "duplicate YAML key|aliases"):
                load(self.root)

    def test_hardware_requires_supervision(self):
        self.project("alpha", environment=["hardware"])
        with self.assertRaisesRegex(ValueError, "supervision"):
            load(self.root)
        self.project("alpha", environment=["hardware"], supervision="Operator present")
        self.assertEqual(load(self.root)[0]["environment"], ["hardware"])

    def test_parent_must_exist_and_support_environment(self):
        self.put("videos/sample.yaml", dict(self.example["video"], project="alpha"))
        with self.assertRaisesRegex(ValueError, "unknown project"):
            load(self.root)
        self.project("alpha", environment=["hardware"], supervision="Operator present")
        with self.assertRaisesRegex(ValueError, "environment conflicts"):
            load(self.root)

    def test_cannot_label_success_as_failure(self):
        item = self.example["failure"]
        item["trial"]["outcome"] = "success"
        self.put("failures/run.yaml", item)
        with self.assertRaisesRegex(ValueError, "outcome"):
            load(self.root)

    def test_replication_needs_a_valid_original_and_independent_evidence(self):
        trial = dict(self.example["experiment"], replication_of="demo")
        self.put("experiments/replication.yaml", trial)
        with self.assertRaisesRegex(ValueError, "replication target"):
            load(self.root)
        original = self.example["video"]
        self.put("videos/demo.yaml", original)
        views = outputs(load(self.root))
        self.assertIn(f'href="{trial["url"]}">🔵 社区已复现', views["README.zh-CN.md"])
        trial["evidence"]["reproduced"] = original["url"]
        self.put("experiments/replication.yaml", trial)
        with self.assertRaisesRegex(ValueError, "independent evidence"):
            load(self.root)

    def test_partial_is_a_valid_trial_but_not_a_failure(self):
        trial = self.example["experiment"]
        trial["trial"]["outcome"] = "partial"
        self.put("experiments/run.yaml", trial)
        self.assertIn("🟡 部分完成", outputs(load(self.root))["README.zh-CN.md"])
        failure = self.example["failure"]
        failure["trial"]["outcome"] = "partial"
        self.put("failures/partial.yaml", failure)
        with self.assertRaisesRegex(ValueError, "a failure needs outcome"):
            load(self.root)
        (self.root / "failures/partial.yaml").unlink()
        trial["outcome"] = "success"
        self.put("experiments/run.yaml", trial)
        with self.assertRaisesRegex(ValueError, "trial.outcome"):
            load(self.root)

    def test_no_trial_without_observation_or_evidence(self):
        item = self.example["experiment"]
        item["evidence"] = {"instructions": item["url"]}
        self.put("experiments/run.yaml", item)
        with self.assertRaisesRegex(ValueError, "run evidence"):
            load(self.root)
        del item["trial"]["observation"]
        self.put("experiments/run.yaml", item)
        with self.assertRaisesRegex(ValueError, "observation"):
            load(self.root)

    def test_invalid_entries_fail_with_a_path(self):
        for changes in ({"url": "http://example.org"}, {"url": "https://key@example.org"},
                        {"description": {}}, {"tasks": ["carry", "carry"]},
                        {"added": "2026-02-30"}, {"controls": []}, {"unknown": True},
                        {"evidence": {"related": "https://example.org"}},
                        {"url": "https://example.org)[bad](https://other.org"}):
            with self.subTest(changes=changes):
                self.project("alpha", **changes)
                with self.assertRaisesRegex(ValueError, "projects/alpha/project.yaml"):
                    load(self.root)

    def test_wrong_folder(self):
        self.put("papers/entry.yaml", self.example["video"])
        with self.assertRaisesRegex(ValueError, "expected path videos/entry.yaml"):
            load(self.root)

    def test_unknown_directory_does_not_silently_discard_an_entry(self):
        self.project("alpha")
        self.put("vidoes/entry.yaml", self.example["video"])
        with self.assertRaisesRegex(ValueError, "unknown catalog folder"):
            load(self.root)

    def test_scripted_and_agent_clips_stay_separate(self):
        self.project("alpha")
        self.put("videos/social.yaml", dict(self.example["video"], url="https://x.com/creator/status/123"))
        self.put("videos/test.yaml", dict(self.example["video"], project="alpha",
                 evidence={"scripted": "https://example.org/credits"}))
        pages = outputs(load(self.root))
        view = pages["README.md"]
        self.assertIn('alt="X"', view)
        self.assertIn("Scripted walkthroughs", pages["docs/projects.md"])
        self.assertNotIn("Scripted walkthroughs", view)
        self.assertNotIn("[Background]", view)
        self.assertNotIn("[Entry]", view)

    def test_mixed_evidence_is_rejected(self):
        item = self.example["video"]
        item["evidence"]["scripted"] = item["url"]
        self.put("videos/mixed.yaml", item)
        with self.assertRaisesRegex(ValueError, "exclusive"):
            load(self.root)

    def test_untrusted_image_cannot_be_embedded(self):
        self.project("alpha", image="https://example.org/track.png")
        with self.assertRaisesRegex(ValueError, "image"):
            load(self.root)

    def test_demo_frame_belongs_to_one_record(self):
        self.put("videos/entry.yaml", dict(self.example["video"], frame={"at": "01:17", "clip": 2}))
        with self.assertRaisesRegex(ValueError, "missing or linked demo frame"):
            load(self.root)
        jpg = self.root / "assets/frames/entry.jpg"
        jpg.parent.mkdir(parents=True)
        jpg.write_bytes(b"<svg></svg>")
        with self.assertRaisesRegex(ValueError, "expected a JPEG"):
            load(self.root)
        jpg.write_bytes((ROOT / "assets/frames/panda-stack.jpg").read_bytes())
        views = outputs(load(self.root))
        for page in PAGES.values():
            self.assertIn('src="assets/frames/entry.jpg"', views[page])
            self.assertIn('title="#2 · 01:17"', views[page])

    def test_center_crop_is_used_in_both_views_and_keeps_the_original(self):
        self.put("videos/entry.yaml", dict(self.example["video"], frame={"at": "00:15"}))
        original = self.root / "assets/frames/entry.jpg"
        original.parent.mkdir(parents=True)
        original.write_bytes((ROOT / "assets/frames/server-assembly.jpg").read_bytes())
        with self.assertRaisesRegex(ValueError, "16:9"):
            load(self.root)
        crop = self.root / "assets/thumbnails/entry.jpg"
        crop.parent.mkdir()
        crop.write_bytes(original.read_bytes())
        with self.assertRaisesRegex(ValueError, "16:9"):
            load(self.root)
        crop.write_bytes((ROOT / "assets/thumbnails/server-assembly.jpg").read_bytes())
        views = outputs(load(self.root))
        for page in PAGES.values():
            self.assertIn('src="assets/thumbnails/entry.jpg"', views[page])
            self.assertIn('title="00:15"', views[page])
        record, = json.loads(views["data/resources.json"])
        self.assertEqual(record["image"], "assets/frames/entry.jpg")
        self.assertEqual(record["thumbnail"], "assets/thumbnails/entry.jpg")

    def test_crop_requires_a_source_and_links_back_to_project(self):
        self.project("alpha")
        crop = self.root / "assets/thumbnails/alpha.jpg"
        crop.parent.mkdir(parents=True)
        crop.write_bytes((ROOT / "assets/thumbnails/skydive-robot-use.jpg").read_bytes())
        with self.assertRaisesRegex(ValueError, "original image"):
            load(self.root)
        self.project("alpha", image="https://raw.githubusercontent.com/test/alpha/main/camera.png")
        pages = outputs(load(self.root))
        self.assertIn('src="assets/thumbnails/alpha.jpg"', pages["README.md"])
        self.assertIn('(../assets/thumbnails/alpha.jpg)](https://github.com/test/alpha)', pages["docs/projects.md"])

    def test_generated_illustrations_and_unattributed_previews_rejected(self):
        for changes in (dict(illustration="assets/demos/voice.svg"), dict(frame={"at": "00:65"}),
                        dict(frame={"at": "00:06", "source": "preview"}),
                        dict(image="https://pbs.twimg.com/amplify_video_thumb/1/img/abc?format=jpg&name=medium")):
            with self.subTest(changes=changes):
                self.put("videos/entry.yaml", dict(self.example["video"], **changes))
                with self.assertRaises(ValueError):
                    load(self.root)

    def test_github_image_requires_same_repository(self):
        self.project("alpha", image="https://raw.githubusercontent.com/test/beta/main/preview.gif")
        with self.assertRaisesRegex(ValueError, "linked GitHub repository"):
            load(self.root)

    def test_plain_text_and_machine_export(self):
        self.project("alpha", description={"en": "<test> | [click](x)"})
        views = outputs(load(self.root))
        self.assertIn(r"&lt;test&gt; \| \[click\](x)", views["docs/projects.md"])
        record = json.loads(views["data/resources.json"])[0]
        self.assertEqual(record["category"], "simulation")
        self.assertEqual(record["en"], record["zh"])
        self.assertNotIn("zh", record["description"])

    def test_form_links_and_yaml(self):
        for path in (ROOT / ".github").rglob("*.yml"):
            data = yaml.safe_load(path.read_text(encoding="utf-8"))
            self.assertTrue(data["name"])
            if "body" in data:
                for page in PAGES.values():
                    self.assertIn(f"?template={path.name}",
                                  (ROOT / "templates" / page).read_text(encoding="utf-8"))
