import sys
import unittest
from pathlib import Path

SCRIPTS_DIR = Path(__file__).resolve().parents[1] / "scripts"
sys.path.insert(0, str(SCRIPTS_DIR))

import migrate_archive  # noqa: E402


SAMPLE_README_HEADER = """## 中国独立开发者项目列表

### 子版面
- [程序员版面](./.github/pages/README-Programmer-Edition.md)：使用需要命令行或写代码
- [2018 ~ 2025 年收录的项目](./.github/pages/README-Earlier-Projects.md)：项目太多，从主列表单独分出一册

## 3. 项目列表

"""

SAMPLE_README_TAIL = """## 👉 2018 ~ 2025 年收录的项目在[这里单独一册](./.github/pages/README-Earlier-Projects.md)

## 其他信息
* [Indie Hackers](https://www.indiehackers.com)
"""

SAMPLE_ARCHIVE = """# 2018 ~ 2025 年收录的项目

[← 返回主列表](../../README.md)

---

### 2025 年 12 月 30 号添加

#### OldAuthor
* :white_check_mark: [OldApp](https://old.example.com)：旧条目

### 2024年4月24日添加

#### LegacyAuthor
* :white_check_mark: [LegacyApp](https://legacy.example.com)：更早条目
"""


class MigrateArchiveTests(unittest.TestCase):
    def test_skips_when_below_threshold(self):
        readme = (
            SAMPLE_README_HEADER
            + "### 2026 年 1 月 5 号添加\n\n#### A\n* :white_check_mark: [A](https://a.test)：描述A\n\n"
            + SAMPLE_README_TAIL
        )
        res = migrate_archive.migrate_texts(
            readme, SAMPLE_ARCHIVE, target=500, threshold=10_000
        )
        self.assertFalse(res["changed"])
        self.assertIsNone(res["error"])
        self.assertEqual(res["new_readme"], readme)

    def test_migrates_cross_year_and_updates_all_three_year_ranges(self):
        readme = (
            SAMPLE_README_HEADER
            + "### 2026 年 1 月 5 号添加\n\n#### NewA\n* :white_check_mark: [NewA](https://newa.test)：新条目A\n\n"
            + "### 2026 年 1 月 2 号添加\n\n#### NewB\n* :white_check_mark: [NewB](https://newb.test)：新条目B"
            + (" padding" * 20)
            + "\n\n"
            + SAMPLE_README_TAIL
        )
        size = len(readme.encode("utf-8"))
        res = migrate_archive.migrate_texts(
            readme, SAMPLE_ARCHIVE, target=size - 100, threshold=size - 50
        )
        self.assertIsNone(res["error"])
        self.assertTrue(res["changed"])
        self.assertEqual(res["year_range"], (2024, 2026))

        # 三处年份文字全部更新
        self.assertIn("[2024 ~ 2026 年收录的项目]", res["new_readme"])
        self.assertIn("## 👉 2024 ~ 2026 年收录的项目在[这里单独一册]", res["new_readme"])
        self.assertIn("# 2024 ~ 2026 年收录的项目", res["new_archive"])
        self.assertNotIn("2018 ~ 2025", res["new_readme"])
        self.assertNotIn("2018 ~ 2025", res["new_archive"])

        # 搬迁区块在分册中位于最顶部（比 2025-12-30 新）
        idx_2026 = res["new_archive"].index("### 2026 年 1 月 2 号添加")
        idx_2025 = res["new_archive"].index("### 2025 年 12 月 30 号添加")
        idx_2024 = res["new_archive"].index("### 2024年4月24日添加")
        self.assertLess(idx_2026, idx_2025)
        self.assertLess(idx_2025, idx_2024)

        # 尾部保留且主列表不再保留 2026-01-02
        self.assertNotIn("### 2026 年 1 月 2 号添加", res["new_readme"])
        self.assertIn("### 2026 年 1 月 5 号添加", res["new_readme"])
        self.assertIn("[Indie Hackers](https://www.indiehackers.com)", res["new_readme"])

    def test_inserts_into_middle_of_archive_and_handles_ri_format(self):
        readme = (
            SAMPLE_README_HEADER
            + "### 2026 年 1 月 5 号添加\n\n#### NewA\n* :white_check_mark: [NewA](https://newa.test)：新条目A\n\n"
            + "### 2025年3月1日添加\n\n#### Mid\n* :white_check_mark: [Mid](https://mid.test)：中间条目"
            + (" padding" * 20)
            + "\n\n"
            + SAMPLE_README_TAIL
        )
        size = len(readme.encode("utf-8"))
        res = migrate_archive.migrate_texts(
            readme, SAMPLE_ARCHIVE, target=size - 100, threshold=size - 50
        )
        self.assertIsNone(res["error"])
        self.assertTrue(res["changed"])

        idx_2025_12 = res["new_archive"].index("### 2025 年 12 月 30 号添加")
        idx_2025_03 = res["new_archive"].index("### 2025年3月1日添加")
        idx_2024_04 = res["new_archive"].index("### 2024年4月24日添加")
        self.assertLess(idx_2025_12, idx_2025_03)
        self.assertLess(idx_2025_03, idx_2024_04)


if __name__ == "__main__":
    unittest.main()
