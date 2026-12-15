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
