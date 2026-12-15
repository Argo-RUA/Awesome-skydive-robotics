import json
import unittest

from scripts.catalog import SCHEMA, validate
from scripts.discovery import CAPABILITIES, task_groups, with_replications
from scripts.generate import (capability_table, demo_details, failure_list, outputs,
                              task_index)


def demo(key, **fields):
    url = "https://example.org/" + key
    return dict(id=key, name=key, kind="video", url=url, added="2026-12-15",
                environment=["simulation"], description={"en": "A clip", "zh": "演示"},
                evidence={"demonstrated": url}, **fields)


class DiscoveryTests(unittest.TestCase):
    def test_author_notes_and_alternate_video_share_one_rank_and_primary_count(self):
        item = demo("assembly", outcome="success")
        item["links"] = {"video": "https://x.com/author/status/123"}
        item["evidence"]["demonstrated"] = "https://example.org/assembly/notes"
        snapshot = {"as_of": item["added"], "observations": {
            "assembly": dict(url=item["url"], likes=17, published=item["added"], checked=item["added"])}}
        views = outputs([item], snapshot)
        for page, notes, label in [("README.md", "Author notes", "Watch on X"),
                                   ("README.zh-CN.md", "作者说明", "X 版")]:
            self.assertIn(f'href="https://example.org/assembly/notes">{notes}', views[page])
            self.assertIn(f'href="https://x.com/author/status/123">{label}', views[page])
            self.assertIn("♥17" if page == "README.zh-CN.md" else "♥ 17", views[page])
        self.assertIn('<br><b><a href="https://example.org/assembly">assembly</a></b><br>',
                      views["README.zh-CN.md"])
        record, = json.loads(views["data/resources.json"])
        self.assertEqual(record["url"], item["url"])
        self.assertEqual(record["heat"]["rank"], 1)

    def test_chinese_cards_and_list_use_body_size_for_metadata(self):
        entries = [demo(f"clip-{i}", author="Kun Song", embodiment=["single-arm"])
                   for i in range(11)]
        snapshot = {"as_of": entries[0]["added"], "observations": {
            item["id"]: dict(url=item["url"], likes=185, published=item["added"],
                             checked=item["added"]) for item in entries}}
        page = outputs(entries, snapshot)["README.zh-CN.md"]
        board, listing = page.split("## 更多项目与演示", 1)
        for section in (board, listing):
            table = section.split("<table>", 1)[1].split("</table>", 1)[0]
            self.assertNotIn("<sub>", table)
            self.assertIn("Kun Song<br>仿真 · 单臂", table)
        self.assertIn("♥185<br>", board)

    def test_homepage_counts_distinct_work_even_without_engagement(self):
        project = dict(demo("arm"), kind="project")
        clip = demo("lift", project="arm", tasks=["sorting", "long-horizon"])
        repeat = dict(demo("repeat", replication_of="lift"), kind="experiment",
                      trial={"outcome": "success"}, evidence={"reproduced": "https://example.org/repeat"})
        replay = dict(demo("replay", project="arm"), evidence={"scripted": "https://example.org/replay"})
        paper = dict(demo("paper"), kind="paper", evidence={"related": "https://example.org/paper"})
        entries = [project, clip, repeat, replay, paper, demo("independent")]
        snapshot = {"as_of": project["added"], "observations": {}}
        for expected, catalog in [(2, entries), (3, entries + [demo("new-demo")])]:
            views = outputs(catalog, snapshot)
            self.assertIn(f"**{expected} Skydive projects and demos**", views["README.md"])
            self.assertIn(f"**{expected} 个项目与演示**", views["README.zh-CN.md"])

    def test_video_results_do_not_affect_ranking_or_assume_completion(self):
        clip = demo("lift", embodiment=["single-arm"])
        snapshot = {"as_of": clip["added"], "observations": {
            "lift": dict(url=clip["url"], likes=25, published=clip["added"], checked=clip["added"])}}
        heat = []
        for outcome, zh, en in [(None, "⚪ 结果未知", "⚪ Outcome unknown"),
                                ("success", "🟢 作者报告成功", "🟢 Author reports success"),
                                ("partial", "🟡 部分完成", "🟡 Partially completed"),
                                ("failure", "🔴 失败", "🔴 Failure")]:
            if outcome:
                clip["outcome"] = outcome
            views = outputs([clip], snapshot)
            for page, text in [("README.md", en), ("README.zh-CN.md", zh)]:
                card = views[page].split("</table>")[0]
                self.assertIn(text, card)
                self.assertNotIn("🔵", card)
            record, = json.loads(views["data/resources.json"])
            self.assertEqual(record["outcome"], outcome or "unknown")
            heat.append(record["heat"])
        self.assertTrue(all(h == heat[0] for h in heat))

    def test_categories_are_ranked_folded_and_deduplicated(self):
        clips = [demo(f"lift-{i}", tasks=["sorting"], heat={"rank": i}) for i in [4, 2, 1, 3]]
        clips[1]["project"] = clips[0]["project"] = "one-work"
        index = task_index(clips, "en")
        first, more = index.split("<details>")
        self.assertIn("lift-1", first)
        self.assertIn("lift-2", first)
        self.assertLess(first.index("lift-1"), first.index("lift-2"))
        self.assertNotIn("lift-3", first)
        self.assertIn("lift-3", more)
        self.assertNotIn("lift-4", index)
        self.assertIn("另有 1 条", task_index(clips, "zh"))

    def test_overlap_benchmarks_and_scripted_walkthroughs(self):
        walker = demo("walk", embodiment=["humanoid"], tasks=["locomotion"])
        replay = demo("replay", tasks=["sorting"])
        replay["evidence"] = {"scripted": replay["url"]}
        benchmark = dict(demo("baseline"), kind="benchmark", evidence={"related": "https://example.org"})
        groups = task_groups([walker, replay, benchmark])
        self.assertEqual([names[1] for names, _, _ in groups], ["人形机器人", "行走与移动", "基准评测"])
        self.assertEqual(demo_details(replay, "zh"), "")

    def test_task_previews_follow_visible_sources_and_reuse_adjacent_clips(self):
        lift = demo("lift", tasks=["sorting"], embodiment=["dual-arm"],
                    image="lift.jpg", thumbnail="lift-wide.jpg")
        other = demo("other", embodiment=["dual-arm"], image="other.jpg")
        walker = demo("walk", tasks=["locomotion"], embodiment=["humanoid"], image="walk.jpg")
        benchmark = dict(demo("baseline", image="paper.jpg"), kind="benchmark")
        for lang in ("en", "zh"):
            index = task_index([lift, other, walker, benchmark], lang)
            self.assertIn('href="https://example.org/lift"><picture>', index)
            self.assertIn('src="lift-wide.jpg"', index)
            self.assertIn('href="https://example.org/other">▶ other</a>', index)
            self.assertIn('href="https://example.org/other"><picture>', index)
            self.assertIn('src="other.jpg"', index)
            self.assertEqual(index.count('src="walk.jpg"'), 1)
            self.assertIn('rowspan="2"', index)
            self.assertNotIn("paper.jpg", index)
            self.assertNotIn("colspan", index)

    def test_only_discovery_tables_switch_to_text_on_phones(self):
        clip = demo("bowl", tasks=["grasping"], image="frame.jpg",
                    capability={"topic": "hardware", "observation": {"en": "The arm lifts a bowl."}})
        snap = {"as_of": clip["added"], "observations": {}}
        switch = '<source media="(max-width: 767px)" srcset="assets/text-only.svg"'
        for lang in ("en", "zh"):
            for table in (task_index([clip], lang), capability_table([clip], lang)):
                self.assertEqual(table.count(switch), 1)
                self.assertIn('width="160" alt="bowl" align="right"', table)
                self.assertIn('href="https://example.org/bowl">', table.split("</picture>")[1])
                self.assertEqual(table.count("<th "), 2)
        for ranked in (False, True):
            if ranked:
                snap["observations"]["bowl"] = dict(url=clip["url"], likes=17,
                                                    published=clip["added"], checked=clip["added"])
            views = outputs([clip], snap)
            for page in ("README.md", "README.zh-CN.md"):
                self.assertEqual(views[page].count(switch), 2)
                self.assertNotIn("<picture>", views[page].split("</table>")[0])
                width = "100%" if ranked else "112"
                self.assertIn(f'src="frame.jpg" width="{width}"', views[page])

    def test_task_preview_never_uses_a_hidden_source(self):
        group = [demo(str(i), tasks=["sorting"]) for i in range(3)]
        group[2]["image"] = "hidden.jpg"
        index = task_index(group, "en")
        self.assertNotIn("<img", index)
        self.assertNotIn("Preview", index)
        self.assertIn("1 more", index)

    def test_capability_picture_matches_the_visible_observation(self):
        topic = {"topic": "alignment", "observation": {"en": "The gripper moves."}}
        first = demo("first", capability=topic, name_zh="对位", frame={"at": "08:51"},
                     image="frame.jpg", thumbnail="wide.jpg")
        next_clip = demo("second", capability=topic, image="other.jpg")
        preview = capability_table([first, next_clip], "zh")
        self.assertIn('href="https://example.org/first"><picture>', preview)
        self.assertIn('<img src="wide.jpg" width="160"', preview)
        self.assertIn('alt="对位" title="08:51"', preview)
        self.assertNotIn("other.jpg", preview)
        self.assertIn(next_clip["url"], preview)
        del first["image"]
        self.assertNotIn("<img", capability_table([first, next_clip], "en"))

    def test_incident_is_not_a_failed_run_and_escapes_html(self):
        clip = demo("lift", outcome="success", incident={"zh": "重试后完成 <b>"},
                    capability={"topic": "alignment", "observation": {"zh": "靠近 <img> 目标"}})
        section = failure_list([clip], "zh")
        self.assertIn("暂未收录", section)
        self.assertIn("重试后完成 &lt;b&gt;", section)
        observation = capability_table([clip], "en")
        self.assertIn("(ZH) 靠近 &lt;img&gt; 目标", observation)
        self.assertIn(clip["url"], observation)
        self.assertNotIn("<img>", observation)

    def test_multiple_retests_keep_distinct_links_and_results(self):
        original = demo("sort", outcome="success",
                        capability={"topic": "retargeting", "observation": {"en": "Changed target"}})
        reports = []
        for result in ["timeout", "partial", "success"]:
            report = demo(result, replication_of="sort")
            report.update(kind="experiment", evidence={"reproduced": report["url"]},
                          trial={"outcome": result})
            reports.append(report)
            items = with_replications([original, *reports])
            for rendered in [demo_details(items[0], "zh"), capability_table(items, "zh")]:
                self.assertIn("独立复测 · 🔴 超时", rendered)
                self.assertEqual("🔵 社区已复现" in rendered, result == "success")
                self.assertTrue(all(r["url"] in rendered for r in reports))
        self.assertIn("🔴 Timeout", failure_list(items, "en"))
        self.assertNotIn("example.org/partial", failure_list(items, "en"))

    def test_mixed_tasks_keep_the_reported_issue_without_failing_the_whole_post(self):
        example = demo("two-tasks", outcome="partial",
                       incident={"en": "Sorted the digits but missed the moving object."})
        section = failure_list([example], "en")
        self.assertIn("🟡 Partially completed", section)
        self.assertIn("missed the moving object", section)
        self.assertNotIn("No confirmed failures", section)
        self.assertNotIn("🔴", section)

    def test_topics_match_schema_and_reject_invalid_claims(self):
        topics = SCHEMA["properties"]["capability"]["properties"]["topic"]["enum"]
        self.assertEqual(set(topics), set(CAPABILITIES))
        item = demo("demo")
        del item["id"]
        validate(item)
        for extra in ({"outcome": "maybe"}, {"replication_of": "lift"},
                      {"outcome": "success", "project": "sim", "evidence": {"scripted": item["url"]}},
                      {"incident": {"zh": "问题"}, "project": "sim", "evidence": {"scripted": item["url"]}}):
            with self.assertRaises(ValueError):
                validate(dict(item, **extra))
