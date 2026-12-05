#!/usr/bin/env python3
"""安全合并 PR：强制拦截删除他人条目的 diff，并自动解决同锚点纯新增冲突。

用法：
  python3 .github/scripts/merge_pr.py <pr_number> [--allow-update] [--dry-run]

流程：
1. 拉取 `gh pr diff <num>`，检测是否存在任何删除/修改已有非空行的 `-` 行。
   未传 `--allow-update` 且存在删除行 → 拒绝合并（硬红线 3）。
2. `--dry-run` 时仅打印检查结果与 PR 状态并退出。
3. 尝试 `gh pr merge <num> --squash`；若遇 `Base branch was modified`，等待 5 秒并
   检查 `mergeable/mergeable_state` 为 `true/clean` 后重试一次。
4. 若因同锚点新增冲突导致无法直接合并且 `maintainer_can_modify=true`：
   - 切到 `pr-<num>` 分支合并 `origin/master`
   - 仅当所有冲突块两侧均只包含作者/条目/日期标题/空行时自动保留双方条目
   - 对照 `origin/master` 验证非空行一行未少
   - 推回贡献者分支并执行 `gh pr merge <num> --merge`
   - 任何复杂冲突立即 `git merge --abort` 并退出非 0，交由人工处理。
"""

import argparse
from collections import Counter
import json
import re
import subprocess
import sys
import time
from pathlib import Path

REPO = "1c7/chinese-independent-developer"
ROOT = Path(__file__).resolve().parents[2]

CONFLICT_RE = re.compile(
    r"^<<<<<<<[^\n]*\n(.*?)^=======\n(.*?)^>>>>>>>[^\n]*\n?",
    re.MULTILINE | re.DOTALL,
)
SAFE_LINE_RE = re.compile(r"^(?:###\s*\d{4}.*|####\s+.+|\*\s+.+)$")


def find_deleted_entries(diff_text: str) -> list[tuple[str, str]]:
    """从 unified diff 中提取被删除或被改写的非空行（跳过单纯移位的等同行）。"""
    cur_file = ""
    removed: list[tuple[str, str]] = []
    added_by_file: dict[str, Counter] = {}

    for raw in diff_text.splitlines():
        if raw.startswith("+++ b/"):
            cur_file = raw[6:]
            added_by_file.setdefault(cur_file, Counter())
            continue
        if raw.startswith("--- ") or raw.startswith("@@") or raw.startswith("diff --git"):
            continue
        if raw.startswith("+") and not raw.startswith("+++"):
            line = raw[1:].strip()
            if line:
                added_by_file.setdefault(cur_file, Counter())[line] += 1
        elif raw.startswith("-") and not raw.startswith("---"):
            line = raw[1:].strip()
            if line:
                removed.append((cur_file, line))

    remaining_added = {f: c.copy() for f, c in added_by_file.items()}
    deleted: list[tuple[str, str]] = []
    for fname, line in removed:
        if remaining_added.get(fname, Counter())[line] > 0:
            remaining_added[fname][line] -= 1
        else:
            deleted.append((fname, line))
    return deleted


def _is_safe_additive_side(text: str) -> bool:
    lines = [ln.strip() for ln in text.splitlines() if ln.strip()]
    if not lines:
        return False
    return all(SAFE_LINE_RE.match(ln) for ln in lines)


def resolve_additive_conflicts(content: str) -> str | None:
    """安全解决纯新增条目冲突，保留双方内容（ours 在上，theirs 在下）。
    如果存在不安全的冲突块或未发现冲突块，返回 None。
    """
    matches = list(CONFLICT_RE.finditer(content))
    if not matches:
        return None

    out_parts = []
    last = 0
    for m in matches:
        ours, theirs = m.group(1), m.group(2)
        if not (_is_safe_additive_side(ours) and _is_safe_additive_side(theirs)):
            return None
        out_parts.append(content[last : m.start()])
        merged_block = ours.strip("\n") + "\n\n" + theirs.strip("\n") + "\n"
        out_parts.append(merged_block)
        last = m.end()

    out_parts.append(content[last:])
    resolved = "".join(out_parts)
    if "<<<<<<<" in resolved or "=======" in resolved or ">>>>>>>" in resolved:
        return None
    return resolved


def verify_master_lines_preserved(master_text: str, resolved_text: str) -> bool:
    """校验合并结果保留了 origin/master 的全部非空行。"""
    master_counts = Counter(ln.strip() for ln in master_text.splitlines() if ln.strip())
    resolved_counts = Counter(ln.strip() for ln in resolved_text.splitlines() if ln.strip())
    return not (master_counts - resolved_counts)


def _run(cmd: list[str], check: bool = False) -> subprocess.CompletedProcess:
    return subprocess.run(cmd, cwd=ROOT, capture_output=True, text=True, check=check)


def _gh_json(endpoint: str) -> dict:
    r = _run(["gh", "api", endpoint])
    if r.returncode != 0:
        raise RuntimeError(f"gh api {endpoint} 失败：{r.stderr.strip()}")
    return json.loads(r.stdout)


def _cleanup_branch(pr_branch: str) -> None:
    _run(["git", "checkout", "master"])
    _run(["git", "branch", "-D", pr_branch])


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("pr_number", type=int, help="PR 编号")
    ap.add_argument("--allow-update", action="store_true", help="允许作者更新已有条目（放行 diff 删除行）")
    ap.add_argument("--dry-run", action="store_true", help="只检查 diff 与状态，不实际合并")
    args = ap.parse_args()

    num = args.pr_number

    # 1. 红线 3 硬检查：gh pr diff 逐行审查
    diff_res = _run(["gh", "pr", "diff", str(num)])
    if diff_res.returncode != 0:
        print(f"❌ 获取 PR #{num} diff 失败：{diff_res.stderr.strip()}", file=sys.stderr)
        return 1

    deleted = find_deleted_entries(diff_res.stdout)
    if deleted and not args.allow_update:
        print(f"❌ PR #{num} 的 diff 包含 {len(deleted)} 行删除/修改已有内容（硬红线 3 拦截）：")
        for fname, line in deleted[:10]:
            print(f"  - [{fname}] {line}")
        print("若确认是作者本人更新条目，请核对原作者后传 --allow-update。")
        return 1

    pr_info = _gh_json(f"repos/{REPO}/pulls/{num}")
    if pr_info.get("state") != "open":
        print(f"❌ PR #{num} 当前状态为 {pr_info.get('state')}，无需合并。")
        return 1

    meta = {
        "number": num,
        "mergeable": pr_info.get("mergeable"),
        "mergeable_state": pr_info.get("mergeable_state"),
        "maintainer_can_modify": pr_info.get("maintainer_can_modify"),
        "head_ref": (pr_info.get("head") or {}).get("ref"),
        "head_repo_url": ((pr_info.get("head") or {}).get("repo") or {}).get("clone_url"),
    }
    print(f"PR #{num} 检查通过：{json.dumps(meta, ensure_ascii=False)}")

    if args.dry_run:
        return 0

    # 2. 尝试直接 squash 合并
    m = _run(["gh", "pr", "merge", str(num), "--squash"])
    if m.returncode == 0:
        print(m.stdout.strip())
        _run(["git", "fetch", "origin", "master"])
        return 0

    err_msg = (m.stderr + "\n" + m.stdout).strip()
    if "Base branch was modified" in err_msg:
        print("遇到 Base branch was modified，等待 5 秒后复查状态并重试...")
        time.sleep(5)
        pr_info = _gh_json(f"repos/{REPO}/pulls/{num}")
        if pr_info.get("mergeable") is True and pr_info.get("mergeable_state") == "clean":
            m2 = _run(["gh", "pr", "merge", str(num), "--squash"])
            if m2.returncode == 0:
                print(m2.stdout.strip())
                _run(["git", "fetch", "origin", "master"])
                return 0
            err_msg = (m2.stderr + "\n" + m2.stdout).strip()

    # 3. 冲突处理：仅当 maintainer_can_modify=true 时切分支安全解决
    if not meta["maintainer_can_modify"]:
        print(f"❌ PR #{num} 无法直接合并且 maintainer_can_modify=false：{err_msg}")
        return 1

    st = _run(["git", "status", "--short"])
    if st.stdout.strip():
        print("❌ 本地工作区不干净，拒绝执行分支冲突合并，请先清理工作区。")
        return 1

    pr_branch = f"pr-{num}"
    _run(["git", "fetch", "origin", "master"], check=True)
    _run(["git", "branch", "-D", pr_branch])
    _run(["git", "fetch", "origin", f"pull/{num}/head:{pr_branch}"], check=True)
    _run(["git", "checkout", pr_branch], check=True)

    merge_res = _run(["git", "merge", "origin/master", "--no-edit"])
    if merge_res.returncode != 0:
        conf_res = _run(["git", "diff", "--name-only", "--diff-filter=U"])
        conflict_files = [f.strip() for f in conf_res.stdout.splitlines() if f.strip()]
        if not conflict_files:
            _run(["git", "merge", "--abort"])
            _cleanup_branch(pr_branch)
            print(f"❌ PR #{num} 合并 origin/master 失败且未检出冲突文件。")
            return 1

        for rel in conflict_files:
            fpath = ROOT / rel
            content = fpath.read_text(encoding="utf-8")
            resolved = resolve_additive_conflicts(content)
            if resolved is None:
                _run(["git", "merge", "--abort"])
                _cleanup_branch(pr_branch)
                print(f"❌ PR #{num} 的 {rel} 含非纯新增冲突，请人工介入。")
                return 1
            master_blob = _run(["git", "show", f"origin/master:{rel}"])
            if master_blob.returncode == 0 and not verify_master_lines_preserved(
                master_blob.stdout, resolved
            ):
                _run(["git", "merge", "--abort"])
                _cleanup_branch(pr_branch)
                print(f"❌ PR #{num} 的 {rel} 合并后未完整保留 origin/master 行，已中止。")
                return 1
            fpath.write_text(resolved, encoding="utf-8")
            _run(["git", "add", rel], check=True)

        _run(["git", "commit", "--no-edit"], check=True)

    push_res = _run(["git", "push", meta["head_repo_url"], f"{pr_branch}:{meta['head_ref']}"])
    if push_res.returncode != 0:
        _cleanup_branch(pr_branch)
        print(f"❌ 推送到贡献者分支失败：{push_res.stderr.strip()}")
        return 1

    time.sleep(3)
    m3 = _run(["gh", "pr", "merge", str(num), "--merge"])
    if m3.returncode != 0:
        _cleanup_branch(pr_branch)
        print(f"❌ 推送冲突解决后仍合并失败：{m3.stderr.strip()}")
        return 1

    print(m3.stdout.strip())
    _run(["git", "fetch", "origin", "master"])
    _run(["git", "checkout", "master"])
    _run(["git", "reset", "--hard", "origin/master"])
    _run(["git", "branch", "-D", pr_branch])
    return 0


if __name__ == "__main__":
    sys.exit(main())
