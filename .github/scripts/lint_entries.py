#!/usr/bin/env python3
"""校验 README 系列新增/修改条目的格式规范与硬红线。

用法：
  python3 .github/scripts/lint_entries.py                        # 校验 git diff HEAD 中的改动
  python3 .github/scripts/lint_entries.py --ref HEAD~1           # 校验相对指定 ref 的改动
  python3 .github/scripts/lint_entries.py --date "2026 年 12 月 5 号"  # 校验指定日期区块全部条目
  python3 .github/scripts/lint_entries.py --allow-delete         # 允许 diff 中删除产品行（作者更新/搬迁时）
"""

import argparse
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
TARGET_FILES = [
    "README.md",
    ".github/pages/README-Programmer-Edition.md",
    ".github/pages/README-Game.md",
    ".github/pages/README-International.md",
]

DATE_HEADER_RE = re.compile(
    r"^###\s*(\d{4}\s*年\s*\d{1,2}\s*月\s*\d{1,2}\s*[号日])添加\s*$"
)
ENTRY_PREFIX_RE = re.compile(r"^\*\s+")
VALID_ENTRY_RE = re.compile(
    r"^\*\s+:(?:white_check_mark|clock8|x):\s+\[([^\]]+)\]\((https?://[^)\s]+)\)(.*)$"
)
BANNED_PREFIX_RE = re.compile(
    r"^(?:一个|一款|一种|一份|一套|一部|一站式|一体化|免费的)"
)
CHINESE_RE = re.compile(r"[\u4e00-\u9fff]")
TRAILING_NOTES_RE = re.compile(
    r"\s+-\s+\[[^\]]+\]\(https?://[^)\s]+\)(?:\s*[·\-]\s+\[[^\]]+\]\(https?://[^)\s]+\))*\s*$"
)
NOTE_LABELS = (
    "更多介绍|源码|开源仓库|官网|GitHub|Github|项目介绍|在线演示|下载|开发者介绍|接入文档|下载与在线体验|中国区 App Store|国际站"
)
BAD_NOTE_SEP_RE = re.compile(
    rf"(?<! - )(?<! · )\[(?:{NOTE_LABELS})(?:（[^）]*）)?\]\(https?://[^)\s]+\)"
)
SUBSECTION_URL_RE = re.compile(r"\[[^\]]+\]\((https?://[^)\s]+)\)")


def _extract_author_key(line: str) -> str:
    """从 `#### 作者...` 行提取归一化作者名用于同区块判重。"""
    body = line[4:].strip()
    if " - " in body:
        body = body.split(" - ", 1)[0]
    elif " · " in body:
        body = body.split(" · ", 1)[0]
    return re.sub(r"\s+", " ", body).strip().lower()


def lint_entry_line(line: str, location: str = "") -> list[str]:
    """校验单条产品条目行，返回错误列表。"""
    errors = []
    prefix = f"{location}: " if location else ""

    if not ENTRY_PREFIX_RE.match(line):
        return errors

    if "**" in line:
        errors.append(f"{prefix}[BOLD] 条目严禁加粗（含 **）：{line[:80]}")

    if any(ch in line[:20] for ch in ("✅", "🕗", "❌")):
        errors.append(
            f"{prefix}[ICON] 必须使用 :white_check_mark: / :clock8: / :x:，不要用原生 emoji：{line[:60]}"
        )
        return errors

    m = VALID_ENTRY_RE.match(line)
    if not m:
        if re.match(r"^\*\s+:[a-z0-9_]+:", line):
            errors.append(f"{prefix}[FORMAT] 条目链接格式异常：{line[:80]}")
        else:
            errors.append(
                f"{prefix}[ICON] 状态图标或产品链接格式不正确（应为 `* :white_check_mark: [名](url)：描述`）：{line[:80]}"
            )
        return errors

    rest = m.group(3)
    if not rest.startswith("："):
        errors.append(f"{prefix}[COLON] 产品链接后必须紧跟全角冒号「：」：{line[:80]}")
        desc_raw = rest.lstrip(":： ").strip()
    else:
        desc_raw = rest[1:].strip()

    # 检查附注链接前是否缺失「 - 」或「 · 」
    if BAD_NOTE_SEP_RE.search(desc_raw):
        errors.append(f"{prefix}[LINK_SEP] 附注链接前缺少「 - 」或「 · 」分隔符：{line[:90]}")

    # 提取描述主干（去掉末尾的 ` - [附注](url)`）
    core_desc = TRAILING_NOTES_RE.sub("", desc_raw).strip()

    if BANNED_PREFIX_RE.match(core_desc):
        errors.append(f"{prefix}[PREFIX] 描述开头不能出现「一X / 一站式 / 一体化 / 免费的」：{core_desc[:60]}")

    if core_desc.endswith("。"):
        errors.append(f"{prefix}[PERIOD] 描述末尾不能加句号「。」：{core_desc[-40:]}")

    if len(core_desc) >= 15 and not CHINESE_RE.search(core_desc):
        errors.append(f"{prefix}[ENGLISH] 描述必须使用中文（检测到纯英文）：{core_desc[:60]}")

    return errors


def check_subsection_links(readme_text: str) -> list[str]:
    """检查 README.md 顶部「### 子版面」区块是否混入外部产品链接。"""
    start = readme_text.find("### 子版面")
    end = readme_text.find("## 3. 项目列表")
    if start < 0 or end < 0 or end <= start:
        return []
    errors = []
    block = readme_text[start:end]
    base_line = readme_text[:start].count("\n") + 1
    for idx, line in enumerate(block.splitlines()):
        m = SUBSECTION_URL_RE.search(line)
        if m:
            errors.append(
                f"README.md:{base_line + idx}: [SUBSECTION] 外部产品不得放进「### 子版面」清单：{m.group(1)}"
            )
    return errors


def lint_date_block(text: str, date_label: str, filename: str = "") -> list[str]:
    """校验指定日期区块内的所有条目以及同区块作者重复情况。"""
    lines = text.splitlines()
    target_norm = re.sub(r"\s+", "", date_label).rstrip("日号")
    in_block = False
    found = False
    errors = []
    seen_authors: dict[str, int] = {}

    for idx, line in enumerate(lines, start=1):
        m = DATE_HEADER_RE.match(line.strip())
        if m:
            hdr_norm = re.sub(r"\s+", "", m.group(1)).rstrip("日号")
            if hdr_norm == target_norm:
                in_block = True
                found = True
                seen_authors = {}
                continue
            elif in_block:
                in_block = False
        if not in_block:
            continue

        loc = f"{filename}:{idx}" if filename else f"L{idx}"
        stripped = line.strip()
        if stripped.startswith("#### "):
            if "**" in stripped:
                errors.append(f"{loc}: [BOLD] 作者行严禁加粗：{stripped[:60]}")
            key = _extract_author_key(stripped)
            if key in seen_authors:
                errors.append(
                    f"{loc}: [DUP_AUTHOR] 同一日期区块内作者重复（首次出现在第 {seen_authors[key]} 行）：{stripped}"
                )
            else:
                seen_authors[key] = idx
        elif stripped.startswith("* "):
            errors.extend(lint_entry_line(stripped, loc))

    if not found:
        return []
    return errors


def lint_unified_diff(diff_text: str, allow_delete: bool = False) -> list[str]:
    """解析 unified diff，校验删除行与新增条目格式。"""
    errors = []
    cur_file = None
    removed_entries: list[tuple[str, str]] = []
    added_lines_set_by_file: dict[str, set[str]] = {}
    added_entries: list[tuple[str, str]] = []

    for raw in diff_text.splitlines():
        if raw.startswith("+++ b/"):
            cur_file = raw[6:]
            added_lines_set_by_file.setdefault(cur_file, set())
            continue
        if raw.startswith("--- ") or raw.startswith("@@") or raw.startswith("diff --git"):
            continue
        if cur_file not in TARGET_FILES:
            continue
        if raw.startswith("+") and not raw.startswith("+++"):
            line = raw[1:].strip()
            added_lines_set_by_file[cur_file].add(line)
            if line.startswith("* ") or line.startswith("#### "):
                added_entries.append((cur_file, line))
        elif raw.startswith("-") and not raw.startswith("---"):
            line = raw[1:].strip()
            if line.startswith("* "):
                removed_entries.append((cur_file, line))

    if not allow_delete:
        for fname, line in removed_entries:
            if line not in added_lines_set_by_file.get(fname, set()):
                errors.append(
                    f"{fname}: [DELETE] diff 中删除或改写了已有条目（如属作者本人更新或搬迁请传 --allow-delete）：{line[:80]}"
                )

    for fname, line in added_entries:
        if line.startswith("#### "):
            if "**" in line:
                errors.append(f"{fname}: [BOLD] 作者行严禁加粗：{line[:60]}")
        else:
            errors.extend(lint_entry_line(line, fname))

    return errors


def _touched_date_headers(diff_text: str) -> dict[str, list[str]]:
    """找出 diff 中被触及的日期区块标题，用于补检同区块重复作者。"""
    touched: dict[str, list[str]] = {}
    cur_file = None
    for raw in diff_text.splitlines():
        if raw.startswith("+++ b/"):
            cur_file = raw[6:]
            continue
        if cur_file not in TARGET_FILES:
            continue
        if raw.startswith("@@"):
            # 取上下文里的 ### 日期，如果上下文没带，就默认检查最新日期块
            m = re.search(r"###\s*(\d{4}\s*年\s*\d{1,2}\s*月\s*\d{1,2}\s*[号日])添加", raw)
            if m:
                touched.setdefault(cur_file, []).append(m.group(1))
        elif raw.startswith("+") and not raw.startswith("+++"):
            m = DATE_HEADER_RE.match(raw[1:].strip())
            if m:
                touched.setdefault(cur_file, []).append(m.group(1))
    return touched


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--date", help='直接检查指定日期区块，如 "2026 年 12 月 5 号"')
    ap.add_argument("--ref", default="HEAD", help="git diff 目标 ref（默认 HEAD，含暂存与工作区改动）")
    ap.add_argument("--allow-delete", action="store_true", help="允许 diff 中出现删除/修改已有产品行")
    args = ap.parse_args()

    errors: list[str] = []

    readme_path = ROOT / "README.md"
    if readme_path.exists():
        errors.extend(check_subsection_links(readme_path.read_text(encoding="utf-8")))

    if args.date:
        for rel in TARGET_FILES:
            p = ROOT / rel
            if p.exists():
                errors.extend(lint_date_block(p.read_text(encoding="utf-8"), args.date, rel))
    else:
        r = subprocess.run(
            ["git", "diff", args.ref, "--", *TARGET_FILES],
            cwd=ROOT,
            capture_output=True,
            text=True,
        )
        if r.returncode != 0:
            print(f"❌ git diff 失败：{r.stderr.strip()}", file=sys.stderr)
            return 2
        if not r.stdout.strip():
            if not errors:
                print("工作区无待检改动（子版面校验通过）。")
                return 0
        else:
            errors.extend(lint_unified_diff(r.stdout, allow_delete=args.allow_delete))
            # 对涉及的新建/修改日期区块也检查重复作者
            for rel, dates in _touched_date_headers(r.stdout).items():
                p = ROOT / rel
                if p.exists():
                    txt = p.read_text(encoding="utf-8")
                    for d in dict.fromkeys(dates):
                        # 避免重复报告条目行错误，只提取 DUP_AUTHOR
                        for err in lint_date_block(txt, d, rel):
                            if "[DUP_AUTHOR]" in err:
                                errors.append(err)

    if errors:
        print(f"❌ 发现 {len(errors)} 处格式或红线问题：")
        for e in errors:
            print(f"  - {e}")
        return 1

    print("✅ 格式与红线检查全部通过（0 问题）。")
    return 0


if __name__ == "__main__":
    sys.exit(main())
