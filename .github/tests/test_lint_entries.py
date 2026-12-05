import sys
import unittest
from pathlib import Path

SCRIPTS_DIR = Path(__file__).resolve().parents[1] / "scripts"
sys.path.insert(0, str(SCRIPTS_DIR))

import lint_entries  # noqa: E402


class LintEntriesTests(unittest.TestCase):
    def test_valid_entries_pass(self):
        cases = [
            "* :white_check_mark: [POSEGUIDE](https://example.com)：给朋友拍照用的 iPhone 构图引导 App，免费版含 20 个基础构图（中文/英文）",
            "* :clock8: [FloatLens 浮镜](https://example.com/info.html)：macOS 窗口置顶工具。切换应用后仍可见，适用于 macOS 15.2+ - [更多介绍](https://github.com/a/b)",
            "* :white_check_mark: [Wizmade](https://wizmade.si)：AI 图像、视频一站式生成平台，支持免登录试玩",
            "* :x: [OldTool](https://old.test)：命令行工具 - [源码](https://github.com/a/b) · [在线演示](https://demo.test)",
        ]
        for line in cases:
            self.assertEqual(lint_entries.lint_entry_line(line), [], f"Should pass: {line}")

    def test_banned_prefix_rejected_only_at_start(self):
        bad = "* :white_check_mark: [X](https://x.test)：一款真正意义上的工具"
        errs = lint_entries.lint_entry_line(bad)
        self.assertTrue(any("[PREFIX]" in e for e in errs))

        bad2 = "* :white_check_mark: [X](https://x.test)：一站式 AI 创作工作台"
        errs2 = lint_entries.lint_entry_line(bad2)
        self.assertTrue(any("[PREFIX]" in e for e in errs2))

        bad3 = "* :white_check_mark: [X](https://x.test)：免费的间歇计时器"
        errs3 = lint_entries.lint_entry_line(bad3)
        self.assertTrue(any("[PREFIX]" in e for e in errs3))

    def test_trailing_period_colon_bold_icon_english_link_sep(self):
        # 句尾句号（含附注前）
        e_period1 = lint_entries.lint_entry_line("* :white_check_mark: [A](https://a.test)：中文描述内容。")
        e_period2 = lint_entries.lint_entry_line(
            "* :white_check_mark: [A](https://a.test)：中文描述内容。 - [更多介绍](https://a.test/doc)"
        )
        self.assertTrue(any("[PERIOD]" in e for e in e_period1))
        self.assertTrue(any("[PERIOD]" in e for e in e_period2))

        # 半角冒号
        e_colon = lint_entries.lint_entry_line("* :white_check_mark: [A](https://a.test): 中文描述内容")
        self.assertTrue(any("[COLON]" in e for e in e_colon))

        # 加粗
        e_bold = lint_entries.lint_entry_line("* :white_check_mark: **[A](https://a.test)**：中文描述内容")
        self.assertTrue(any("[BOLD]" in e for e in e_bold))

        # 原生 emoji
        e_icon = lint_entries.lint_entry_line("* ✅ [A](https://a.test)：中文描述内容")
        self.assertTrue(any("[ICON]" in e for e in e_icon))

        # 纯英文
        e_en = lint_entries.lint_entry_line(
            "* :white_check_mark: [A](https://a.test)：Academic English polishing tool for researchers"
        )
        self.assertTrue(any("[ENGLISH]" in e for e in e_en))

        # 附注缺少分隔符
        e_sep = lint_entries.lint_entry_line(
            "* :white_check_mark: [A](https://a.test)：中文描述内容[更多介绍](https://a.test/doc)"
        )
        self.assertTrue(any("[LINK_SEP]" in e for e in e_sep))

    def test_subsection_external_link_caught(self):
        readme = """## 列表
### 子版面
- [程序员版面](./.github/pages/README-Programmer-Edition.md)：说明
- [外部产品](https://bad.test)：不该放在这里

## 3. 项目列表
"""
        errs = lint_entries.check_subsection_links(readme)
        self.assertEqual(len(errs), 1)
        self.assertIn("[SUBSECTION]", errs[0])

    def test_duplicate_author_in_date_block(self):
        text = """### 2026 年 12 月 5 号添加

#### Alice - [GitHub](https://github.com/alice)
* :white_check_mark: [App1](https://a1.test)：中文描述一

#### alice - [GitHub](https://github.com/alice)
* :white_check_mark: [App2](https://a2.test)：中文描述二
"""
        errs = lint_entries.lint_date_block(text, "2026 年 12 月 5 号", "README.md")
        self.assertTrue(any("[DUP_AUTHOR]" in e for e in errs))

    def test_diff_detects_deleted_entry_unless_moved_or_allowed(self):
        diff_delete = """diff --git a/README.md b/README.md
--- a/README.md
+++ b/README.md
@@ -30,1 +30,1 @@
-* :white_check_mark: [Old](https://old.test)：旧条目
+* :white_check_mark: [New](https://new.test)：新条目
"""
        errs = lint_entries.lint_unified_diff(diff_delete)
        self.assertTrue(any("[DELETE]" in e for e in errs))
        self.assertEqual(lint_entries.lint_unified_diff(diff_delete, allow_delete=True), [])

        diff_move = """diff --git a/README.md b/README.md
--- a/README.md
+++ b/README.md
@@ -30,2 +30,2 @@
+* :white_check_mark: [Moved](https://m.test)：移位条目
 * :white_check_mark: [Stay](https://s.test)：保留条目
-* :white_check_mark: [Moved](https://m.test)：移位条目
"""
        self.assertEqual(lint_entries.lint_unified_diff(diff_move), [])


if __name__ == "__main__":
    unittest.main()
