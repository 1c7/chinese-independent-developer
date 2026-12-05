import sys
import unittest
from pathlib import Path

SCRIPTS_DIR = Path(__file__).resolve().parents[1] / "scripts"
sys.path.insert(0, str(SCRIPTS_DIR))

import merge_pr  # noqa: E402


class MergePrTests(unittest.TestCase):
    def test_find_deleted_entries_pure_add_vs_delete(self):
        pure_add = """diff --git a/README.md b/README.md
--- a/README.md
+++ b/README.md
@@ -26,0 +27,3 @@
+#### Alice - [GitHub](https://github.com/alice)
+* :white_check_mark: [App](https://app.test)：工具说明
"""
        self.assertEqual(merge_pr.find_deleted_entries(pure_add), [])

        with_delete = """diff --git a/README.md b/README.md
--- a/README.md
+++ b/README.md
@@ -26,2 +26,4 @@
+#### Alice - [GitHub](https://github.com/alice)
+* :white_check_mark: [App](https://app.test)：工具说明
-* :white_check_mark: [Victim](https://victim.test)：被误删的条目
"""
        deleted = merge_pr.find_deleted_entries(with_delete)
        self.assertEqual(len(deleted), 1)
        self.assertEqual(deleted[0][0], "README.md")
        self.assertIn("Victim", deleted[0][1])

    def test_resolve_additive_conflicts_preserves_both_sides(self):
        conflicted = """### 2026 年 12 月 5 号添加

<<<<<<< HEAD
#### Alice - [GitHub](https://github.com/alice)
* :white_check_mark: [App1](https://a1.test)：描述1
=======
#### Bob - [GitHub](https://github.com/bob)
* :white_check_mark: [App2](https://a2.test)：描述2
>>>>>>> origin/master

#### Existing
* :white_check_mark: [Old](https://old.test)：旧条目
"""
        resolved = merge_pr.resolve_additive_conflicts(conflicted)
        self.assertIsNotNone(resolved)
        self.assertNotIn("<<<<<<<", resolved)
        self.assertNotIn("=======", resolved)
        self.assertNotIn(">>>>>>>", resolved)
        self.assertIn("[App1](https://a1.test)", resolved)
        self.assertIn("[App2](https://a2.test)", resolved)
        self.assertIn("[Old](https://old.test)", resolved)

        master_text = """### 2026 年 12 月 5 号添加

#### Bob - [GitHub](https://github.com/bob)
* :white_check_mark: [App2](https://a2.test)：描述2

#### Existing
* :white_check_mark: [Old](https://old.test)：旧条目
"""
        self.assertTrue(merge_pr.verify_master_lines_preserved(master_text, resolved))

    def test_resolve_additive_conflicts_rejects_unsafe_or_empty_side(self):
        unsafe = """<<<<<<< HEAD
这是普通说明段落，不是条目
=======
#### Bob
* :white_check_mark: [App2](https://a2.test)：描述2
>>>>>>> origin/master
"""
        self.assertIsNone(merge_pr.resolve_additive_conflicts(unsafe))

        empty_side = """<<<<<<< HEAD
=======
#### Bob
* :white_check_mark: [App2](https://a2.test)：描述2
>>>>>>> origin/master
"""
        self.assertIsNone(merge_pr.resolve_additive_conflicts(empty_side))


if __name__ == "__main__":
    unittest.main()
