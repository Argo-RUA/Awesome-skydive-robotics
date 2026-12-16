import json
import re
import unittest
from copy import deepcopy

from check import check_homepage_layout
from scripts.catalog import ROOT, load
from scripts.generate import outputs
from scripts.ranking import rank, score, source


def fixture(n=12):
    items = []
    observations = {}
    for i in range(n):
        key = f"fixture-{i:02}"
        url = f"https://x.com/author/status/{100+i}"
        items.append(dict(id=key, name=key, url=url, kind="video",
                          description={"en": "A recording"}, evidence={"demonstrated": url}))
        observations[key] = dict(url=url, published="2026-12-08", checked="2026-12-15", likes=i)
    return items, {"as_of": "2026-12-15", "observations": observations}


class RankingTests(unittest.TestCase):
    def test_domains(self):
        for host, expected in (("www.xiaohongshu.com", "小红书"), ("xhslink.com", "小红书"),
                               ("x.com", "X"), ("twitter.com", "X"), ("github.com", "GitHub"),
                               ("lab.github.io", "GitHub"), ("example.com", "Others"),
                               ("www.x.com.example.org", "Others"), ("notx.com", "Others")):
            self.assertEqual(source(f"https://{host}/p"), expected)

    def test_decay_and_ties(self):
        pool = [1, 5, 5, 19]
        points = score(pool, 5, 0, 0)
        self.assertAlmostEqual(points, 20 + 80 * (2 + 5 * 5 / 55) / 9)
        self.assertAlmostEqual(score(pool, 5, 7, 2), points / 2)
        self.assertAlmostEqual(score(pool, 5, 7, 9), points / 4)
        self.assertLess(score(pool, 1, 0, 0), points)
        self.assertGreater(score(pool, 19, 0, 0), points)

    def test_only_ten_large_cards_and_other_titles_are_compact(self):
        items, snapshot = fixture()
        for item in items:
            item["image"] = f'assets/frames/{item["id"]}.jpg'
        views = outputs(items, snapshot)
        for page in ("README.md", "README.zh-CN.md"):
            text = views[page]
            self.assertEqual(text.count('valign="top"'), 10)
            self.assertEqual(text.count('width="100%"'), 10)
            self.assertEqual(text.count('align="bottom"></a><br><b>#'), 10)
            self.assertEqual(text.count('width="112"'), 2)
            self.assertEqual(text.count('<td align="right"'), 2)
            self.assertEqual(text.count('alt="X"'), 12)
            self.assertIn("#01", text)
            self.assertIn("#12", text)
            self.assertLess(text.index("fixture-11"), text.index("fixture-00"))

    def test_no_generated_fallback_for_missing_media(self):
        items, snapshot = fixture()
        for name, text in outputs(items, snapshot).items():
            if name.startswith("README"):
                self.assertNotIn('width="100%"', text)
                self.assertNotIn('width="112"', text)
                self.assertIn('href="https://x.com/author/status/111"', text)
                self.assertNotIn('assets/mini/', text)
                self.assertNotIn('assets/skydive-robotics.jpg', text)

    def test_same_thumbnail_follows_an_entry_into_the_top_ten(self):
        items, snapshot = fixture(11)
        for item in items:
            item["image"] = f'assets/frames/{item["id"]}.jpg'
        items[0]["thumbnail"] = "assets/thumbnails/fixture-00.jpg"
        for count, width in [(0, "112"), (999, "100%")]:
            snapshot["observations"]["fixture-00"]["likes"] = count
            views = outputs(items, snapshot)
            for page in ("README.md", "README.zh-CN.md"):
                self.assertIn(f'src="assets/thumbnails/fixture-00.jpg" width="{width}"', views[page])
                self.assertNotIn('src="assets/frames/fixture-00.jpg"', views[page])

    def test_compact_previews_follow_titles_and_translated_descriptions(self):
        items, snapshot = fixture(0)
        for kind in ("project", "video", "prompt"):
            items.append(dict(id=kind, kind=kind, name=f"{kind} title", url=f"https://example.org/{kind}",
                              image=f"assets/frames/{kind}.jpg", evidence={"instructions": "https://example.org"},
                              environment=["simulation"], description={"en": "Watch <this>", "zh": "查看演示"}))
        views = outputs(items, snapshot)
        for page, caption in (("README.md", "Watch &lt;this&gt;"), ("README.zh-CN.md", "查看演示")):
            for item in items:
                row = next(line for line in views[page].splitlines() if item["image"] in line)
                left, right = row.split('<td align="right"')
                self.assertIn(item["name"], left)
                self.assertIn(caption, left)
                self.assertIn(item["image"], right)
                self.assertIn(f'href="{item["url"]}"', right)

    def test_reference_sections_never_render_images(self):
        items, snapshot = fixture(0)
        for kind in ("paper", "benchmark", "guide", "tool", "dataset"):
            url = f"https://github.com/test/{kind}"
            items.append(dict(id=kind, name=kind, kind=kind, url=url, evidence={"related": url},
                              image=f"https://raw.githubusercontent.com/test/{kind}/main/preview.png",
                              description={"en": f"Read about {kind}.", "zh": f"介绍 {kind}。"}))
        views = outputs(items, snapshot)
        for page, desc in (("README.md", "Read about {}."), ("README.zh-CN.md", "介绍 {}。")):
            text = views[page]
            self.assertNotIn("<img", text)
            self.assertNotIn("preview.png", text)
            self.assertEqual(text.count("`GitHub`"), len(items))
            for item in items:
                self.assertIn(f'[{item["name"]}]({item["url"]})', text)
                self.assertIn("<br>\n  " + desc.format(item["kind"]), text)

    def test_mixed_board_preserves_each_rank_and_original_link(self):
        items, snapshot = fixture(2)
        items[0]["image"] = "assets/frames/fixture-00.jpg"
        text = outputs(items, snapshot)["README.md"]
        self.assertEqual(text.count('width="100%"'), 1)
        self.assertIn('<td width="50%" valign="top"><b>#01', text)
        self.assertIn('href="https://x.com/author/status/101"', text)
        self.assertLess(text.index("#01"), text.index("#02"))

    def test_top_ten_layout_is_independent_of_preview_coverage(self):
        items, snapshot = fixture()
        for missing in (set(), {11}, {2, 4, 6, 9, 11}, set(range(12))):
            for i, item in enumerate(items):
                item.pop("image", None)
                if i not in missing:
                    item["image"] = f'assets/frames/{item["id"]}.jpg'
            views = outputs(items, snapshot)
            check_homepage_layout(views)
            for page in ("README.md", "README.zh-CN.md"):
                with self.subTest(page=page, missing=missing):
                    board = views[page].split("<table>", 1)[1].split("</table>", 1)[0]
                    rows = board.strip().split("<tr>")[1:]
                    self.assertEqual(len(rows), 5)
                    for i, row in enumerate(rows):
                        cells = row.split('<td width="50%" valign="top">')[1:]
                        self.assertEqual(len(cells), 2)
                        for j, cell in enumerate(cells):
                            rank = 2 * i + j + 1
                            idx = len(items) - rank
                            self.assertIn(f"#{rank:02}", cell)
                            self.assertIn(items[idx]["url"], cell)
                            self.assertEqual(cell.count('width="100%"'), int(idx not in missing))

    def test_more_expands_in_batches_without_hiding_other_sections(self):
        for total, sizes in [(11, [1]), (30, [20]), (31, [20, 1]), (50, [20, 20]),
                             (51, [20, 20, 1]), (81, [20, 20, 20, 11])]:
            items, snapshot = fixture(total)
            for item in items:
                item["image"] = f'assets/frames/{item["id"]}.jpg'
            views = outputs(items, snapshot)
            for path, title in (("README.md", "More projects and recordings"),
                                ("README.zh-CN.md", "更多项目与演示")):
                with self.subTest(total=total, path=path):
                    text = views[path]
                    section = text.split("## " + title, 1)[1].split("\n## ", 1)[0]
                    tables = re.findall(r"<table>(.*?)</table>", section, re.S)
                    self.assertEqual([t.count("<tr>") for t in tables], sizes)
                    self.assertEqual(section.count('<td align="right"'), total - 10)
                    self.assertEqual([int(n) for n in re.findall(r"<b>#(\d+) ", section)],
                                     list(range(11, total + 1)))
                    self.assertEqual(section.count("<details>"), len(sizes) - 1)
                    self.assertEqual(section.count("</details>"), len(sizes) - 1)
                    self.assertNotIn("</details>", section.rsplit("</table>", 1)[0])
                    for i, table in enumerate(tables):
                        self.assertEqual(section[:section.index(table)].count("<details>"), i)
                    if len(sizes) > 1:
                        label = (f"Show {sizes[-1]} more" if path == "README.md"
                                 else f"查看更多（{sizes[-1]} 条）")
                        self.assertIn(f"<summary><b>{label}</b></summary>", section)

    def test_publish_check_rejects_a_single_column_regression(self):
        views = outputs(*fixture())
        for page in ("README.md", "README.zh-CN.md"):
            broken = dict(views)
            broken[page] = views[page].replace('width="50%"', 'colspan="2"', 1)
            with self.assertRaisesRegex(ValueError, "two equal-width cards"):
                check_homepage_layout(broken)

    def test_equal_signals_are_stable_and_share_one_rank_per_project(self):
        items, snapshot = fixture(3)
        for row in snapshot["observations"].values():
            row["likes"] = 7
        for item in items[:2]:
            item["project"] = "one-platform"
        self.assertEqual([x["heat"].get("rank") for x in rank(list(reversed(items)), snapshot)],
                         [2, None, 1])

    def test_stale_missing_and_scripted_are_unranked(self):
        items, snap = fixture(5)
        snap["observations"]["fixture-00"].update(published="2026-11-01", checked="2026-11-30")
        del snap["observations"]["fixture-01"]
        items[2]["evidence"] = {"scripted": items[2]["url"]}
        items[3]["evidence"] = {"related": items[3]["url"]}
        result = rank(items, snap)
        self.assertTrue(all("heat" not in x for x in result[:4]))
        self.assertEqual(result[4]["heat"]["rank"], 1)

    def test_counts_cannot_be_attached_to_unrelated_links(self):
        items, snap = fixture(1)
        for changes in ({"likes": -1}, {"likes": True}, {"checked": "2026-12-16"},
                        {"published": "2026-12-17"}, {"url": "https://example.org"},
                        {"stars": 15}, {"score": 99}):
            bad = deepcopy(snap)
            bad["observations"]["fixture-00"].update(changes)
            with self.assertRaises(ValueError):
                rank(items, bad)

    def test_source_normalization_is_independent(self):
        items, snap = fixture(3)
        row = snap["observations"]["fixture-02"]
        items[2]["url"] = row["url"] = "https://github.com/test/repo"
        row["stars"] = row.pop("likes")
        mixed = rank(items, snap)[2]["heat"]
        isolated = rank(items[2:], snap)[0]["heat"]
        self.assertEqual(mixed["score"], isolated["score"])
        self.assertEqual(mixed["metric"], "stars")
        self.assertEqual((mixed["rank"], isolated["rank"]), (2, 1))

    def test_all_catalog_records_are_attributed(self):
        data = json.loads(outputs(load())["data/resources.json"])
        self.assertTrue(all(x["source_platform"] == source(x["url"]) for x in data))
        self.assertTrue((ROOT / "data/heat.json").is_file())
