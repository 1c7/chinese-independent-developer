import importlib.util
import unittest
from pathlib import Path

SCRIPT_PATH = Path(__file__).resolve().parents[2] / ".github" / "scripts" / "followups.py"


def load_script():
    spec = importlib.util.spec_from_file_location("followups", SCRIPT_PATH)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def comment(cid, user, body="请帮我改一下简介", num=1842, ts="2026-12-16T10:37:04Z"):
    return {
        "id": cid,
        "user": {"login": user},
        "body": body,
        "created_at": ts,
        "issue_url": f"https://api.github.com/repos/1c7/chinese-independent-developer/issues/{num}",
    }


class FollowupsTests(unittest.TestCase):
    def setUp(self):
        self.script = load_script()
        self.urls = {"hidaydream.com"}
        self.hosts = {"hidaydream.com"}
        self.issues = {
            1842: {
                "state": "closed",
                "title": "添加项目：白日梦想家 Story（中文互动小说）",
                "body": "https://hidaydream.com/",
                "user": {"login": "hesay77-cmyk"},
            },
            2299: {
                "state": "closed",
                "title": "添加项目：士恒钣金 SheetMetal OS",
                "body": "https://sheetmetal.example/",
                "user": {"login": "MuadibUsul"},
                "pull_request": {"merged_at": "2026-12-13T00:00:00Z"},
            },
            2300: {
                "state": "open",
                "title": "添加项目：Open 产品",
                "body": "https://open.example/",
                "user": {"login": "someone"},
            },
        }

    def collect(self, comments):
        return self.script.collect(
            comments, self.urls, self.hosts, lambda n: self.issues.get(n)
        )

    def test_author_update_on_closed_listed_issue(self):
        rows = self.collect([comment(1, "hesay77-cmyk")])
        self.assertEqual(len(rows), 1)
        self.assertEqual(rows[0][1], "作者更新")
        self.assertEqual(rows[0][2], 1842)
        self.assertFalse(rows[0][6])

    def test_other_user_on_closed_listed_issue_is_opinion(self):
        rows = self.collect([comment(2, "passerby")])
        self.assertEqual(rows[0][1], "他人留言")

    def test_unlisted_closed_issue_is_marked(self):
        rows = self.collect([comment(3, "MuadibUsul", num=2299)])
        self.assertEqual(rows[0][1], "未见收录")
        self.assertTrue(rows[0][6])

    def test_open_issue_is_left_to_section_2(self):
        self.assertEqual(self.collect([comment(4, "x", num=2300)]), [])

    def test_entry_issue_and_our_accounts_are_skipped(self):
        comments = [
            comment(5, "x", num=2217),
            comment(6, "1c7", num=1842),
            comment(7, "claude[bot]", num=1842),
        ]
        self.assertEqual(self.collect(comments), [])

    def test_reply_to_our_thanks_is_skipped(self):
        rows = self.collect(
            [comment(8, "hesay77-cmyk", body="感谢提交，已将你的产品 X 添加到了")]
        )
        self.assertEqual(rows, [])

    def test_one_issue_queried_once(self):
        calls = []
        rows = self.script.collect(
            [comment(9, "hesay77-cmyk"), comment(10, "hesay77-cmyk", "再补一句")],
            self.urls, self.hosts, lambda n: calls.append(n) or self.issues.get(n),
        )
        self.assertEqual(len(rows), 2)
        self.assertEqual(len(calls), 1)

    def test_rows_sorted_by_time(self):
        rows = self.collect([
            comment(11, "hesay77-cmyk", ts="2026-12-16T11:00:00Z"),
            comment(12, "hesay77-cmyk", ts="2026-12-16T10:00:00Z"),
        ])
        self.assertEqual([r[3] for r in rows], [12, 11])

    def test_shared_host_needs_full_url_match(self):
        self.urls = {"github.com/other/repo"}
        self.hosts = {"github.com"}
        self.issues[1842] = {
            "state": "closed",
            "title": "某 GitHub 仓库",
            "body": "https://github.com/hesay/repo",
            "user": {"login": "hesay77-cmyk"},
        }
        rows = self.collect([comment(13, "hesay77-cmyk")])
        self.assertEqual(rows[0][1], "未见收录")


if __name__ == "__main__":
    unittest.main()
