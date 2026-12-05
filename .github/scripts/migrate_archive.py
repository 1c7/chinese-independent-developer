#!/usr/bin/env python3
"""把 README.md 末尾最旧的日期区块搬到 .github/pages/README-Earlier-Projects.md。

用法：
  python3 .github/scripts/migrate_archive.py            # 预演，只打印计划，不写文件
  python3 .github/scripts/migrate_archive.py --write    # 真正执行
  python3 .github/scripts/migrate_archive.py --target 487500 --threshold 489000 --write

规则来源：SKILL.md 的容量搬迁小节。
- 默认阈值 489,000 字节（490,000 线留 1 KB 余量），超线一次性剪到 --target（默认 487,500）
- 只动要搬的区块，其余内容逐字保留；不对分册做整体重排
- 兼容 `### 2024年4月24日添加`（日）和 `### 2024 年 4 月 24 号添加`（号）两种历史写法
- 同日期重复区块各算各的，不合并
- 自动同步三处年份范围文字（分册 H1、README 顶部子版面清单、README 底部引路行）
"""

import argparse
import re
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
README = ROOT / "README.md"
ARCHIVE = ROOT / ".github" / "pages" / "README-Earlier-Projects.md"

DEFAULT_THRESHOLD = 489_000
DEFAULT_TARGET = 487_500

DATE_RE = re.compile(
    r"^###\s*(\d{4})\s*年\s*(\d{1,2})\s*月\s*(\d{1,2})\s*[号日]添加\s*$",
    re.MULTILINE,
)
NEW_YEAR_RANGE_RE = re.compile(r"(?<!\d)\d{4}\s*~\s*\d{4}\s*年收录的项目")
OLD_YEAR_RANGE_RE = re.compile(r"（\d{4}\s*年\s*~\s*\d{4}\s*年）")
TAIL_MARK = "## 👉"


def date_blocks(text: str) -> list[tuple[int, int, tuple[int, int, int]]]:
    """返回 [(start, end, (year, month, day))]，start 是标题行首，end 是下一区块标题行首或文本末尾。"""
    hits = list(DATE_RE.finditer(text))
    out = []
    for i, m in enumerate(hits):
        start = m.start()
        end = hits[i + 1].start() if i + 1 < len(hits) else len(text)
        out.append((start, end, (int(m.group(1)), int(m.group(2)), int(m.group(3)))))
    return out


def _replace_year_range(text: str, lo: int, hi: int) -> str:
    text = NEW_YEAR_RANGE_RE.sub(f"{lo} ~ {hi} 年收录的项目", text)
    text = OLD_YEAR_RANGE_RE.sub(f"（{lo} 年 ~ {hi} 年）", text)
    return text


def _norm_lines(text: str) -> Counter:
    out = Counter()
    for line in text.splitlines():
        if not line.strip():
            continue
        normed = NEW_YEAR_RANGE_RE.sub("YEARS_RANGE", line)
        normed = OLD_YEAR_RANGE_RE.sub("（YEARS）", normed)
        out[normed] += 1
    return out


def migrate_texts(
    readme: str,
    archive: str,
    target: int = DEFAULT_TARGET,
    threshold: int = DEFAULT_THRESHOLD,
    force: bool = False,
) -> dict:
    """纯函数：计算搬迁后的文本及校验结果，不直接读写磁盘。"""
    size_before = len(readme.encode("utf-8"))
    if not force and size_before < threshold:
        return {
            "changed": False,
            "size_before": size_before,
            "size_after": size_before,
            "archive_before": len(archive.encode("utf-8")),
            "archive_after": len(archive.encode("utf-8")),
            "new_readme": readme,
            "new_archive": archive,
            "moved_dates": [],
            "year_range": None,
            "error": None,
        }

    if size_before <= target:
        return {
            "changed": False,
            "size_before": size_before,
            "size_after": size_before,
            "archive_before": len(archive.encode("utf-8")),
            "archive_after": len(archive.encode("utf-8")),
            "new_readme": readme,
            "new_archive": archive,
            "moved_dates": [],
            "year_range": None,
            "error": None,
        }

    cut = readme.find("\n" + TAIL_MARK)
    if cut < 0:
        return {
            "changed": False,
            "size_before": size_before,
            "size_after": size_before,
            "archive_before": len(archive.encode("utf-8")),
            "archive_after": len(archive.encode("utf-8")),
            "new_readme": readme,
            "new_archive": archive,
            "moved_dates": [],
            "year_range": None,
            "error": f"找不到尾部标记「{TAIL_MARK}」，拒绝执行（避免误剪正文）",
        }

    body, tail = readme[:cut], readme[cut:]
    blocks = date_blocks(body)
    if not blocks:
        return {
            "changed": False,
            "size_before": size_before,
            "size_after": size_before,
            "archive_before": len(archive.encode("utf-8")),
            "archive_after": len(archive.encode("utf-8")),
            "new_readme": readme,
            "new_archive": archive,
            "moved_dates": [],
            "year_range": None,
            "error": "README.md 里没解析到任何日期区块，拒绝执行",
        }

    moving = []
    cur = size_before
    for start, end, d in reversed(blocks):
        if cur <= target:
            break
        chunk_len = len(body[start:end].encode("utf-8"))
        moving.append((start, end, d, chunk_len))
        cur -= chunk_len

    if not moving:
        return {
            "changed": False,
            "size_before": size_before,
            "size_after": size_before,
            "archive_before": len(archive.encode("utf-8")),
            "archive_after": len(archive.encode("utf-8")),
            "new_readme": readme,
            "new_archive": archive,
            "moved_dates": [],
            "year_range": None,
            "error": None,
        }

    trimmed = body
    for start, end, _, _ in sorted(moving, key=lambda x: x[0], reverse=True):
        trimmed = trimmed[:start] + trimmed[end:].lstrip("\n")
        trimmed = trimmed.rstrip("\n") + "\n\n"

    new_readme = trimmed.rstrip("\n") + "\n\n" + tail.lstrip("\n")

    a_hits = list(DATE_RE.finditer(archive))
    if not a_hits:
        return {
            "changed": False,
            "size_before": size_before,
            "size_after": size_before,
            "archive_before": len(archive.encode("utf-8")),
            "archive_after": len(archive.encode("utf-8")),
            "new_readme": readme,
            "new_archive": archive,
            "moved_dates": [],
            "year_range": None,
            "error": "分册里没解析到日期区块，拒绝执行",
        }

    new_archive = archive
    for start, end, d, _ in moving:
        chunk = body[start:end].strip("\n")
        hits = list(DATE_RE.finditer(new_archive))
        insert_at = None
        for m in hits:
            cur_d = (int(m.group(1)), int(m.group(2)), int(m.group(3)))
            if cur_d < d:
                insert_at = m.start()
                break
        if insert_at is None:
            new_archive = new_archive.rstrip("\n") + "\n\n" + chunk + "\n"
        else:
            new_archive = new_archive[:insert_at] + chunk + "\n\n" + new_archive[insert_at:]

    years = [int(m.group(1)) for m in DATE_RE.finditer(new_archive)]
    year_range = None
    if years:
        lo, hi = min(years), max(years)
        year_range = (lo, hi)
        new_archive = _replace_year_range(new_archive, lo, hi)
        new_readme = _replace_year_range(new_readme, lo, hi)

    before_lines = _norm_lines(readme + "\n" + archive)
    after_lines = _norm_lines(new_readme + "\n" + new_archive)
    if before_lines != after_lines:
        lost = list((before_lines - after_lines).items())[:5]
        gained = list((after_lines - before_lines).items())[:5]
        return {
            "changed": False,
            "size_before": size_before,
            "size_after": size_before,
            "archive_before": len(archive.encode("utf-8")),
            "archive_after": len(archive.encode("utf-8")),
            "new_readme": readme,
            "new_archive": archive,
            "moved_dates": [],
            "year_range": year_range,
            "error": f"行级校验失败，未写入。丢失: {lost} 新增: {gained}",
        }

    return {
        "changed": True,
        "size_before": size_before,
        "size_after": len(new_readme.encode("utf-8")),
        "archive_before": len(archive.encode("utf-8")),
        "archive_after": len(new_archive.encode("utf-8")),
        "new_readme": new_readme,
        "new_archive": new_archive,
        "moved_dates": [(d, chunk_len) for _, _, d, chunk_len in moving],
        "year_range": year_range,
        "error": None,
    }


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--write", action="store_true", help="真正写文件（默认只预演）")
    ap.add_argument("--target", type=int, default=DEFAULT_TARGET)
    ap.add_argument("--threshold", type=int, default=DEFAULT_THRESHOLD)
    ap.add_argument("--force", action="store_true", help="忽略阈值直接剪到 --target")
    args = ap.parse_args()

    readme = README.read_text(encoding="utf-8")
    archive = ARCHIVE.read_text(encoding="utf-8")

    res = migrate_texts(
        readme,
        archive,
        target=args.target,
        threshold=args.threshold,
        force=args.force,
    )

    print(
        f"README.md 当前 {res['size_before']:,} 字节，"
        f"阈值 {args.threshold:,}，目标 {args.target:,}"
    )

    if res["error"]:
        print(f"❌ {res['error']}")
        return 1

    if not res["changed"]:
        print("未达到搬迁阈值，无需搬迁。")
        return 0

    for d, chunk_len in res["moved_dates"]:
        print(f"  剪出 {d[0]}-{d[1]:02d}-{d[2]:02d}（{chunk_len:,} 字节）")

    print(f"\n预演结果：README.md {res['size_before']:,} → {res['size_after']:,} 字节")
    print(f"分册 {res['archive_before']:,} → {res['archive_after']:,} 字节")
    if res["year_range"]:
        lo, hi = res["year_range"]
        print(f"年份范围同步为：{lo} ~ {hi} 年收录的项目")
    print(f"搬迁区块 {len(res['moved_dates'])} 个，行级校验通过（无内容丢失）")

    if not args.write:
        print("\n这是预演。确认无误后加 --write 执行。")
        return 0

    README.write_text(res["new_readme"], encoding="utf-8")
    ARCHIVE.write_text(res["new_archive"], encoding="utf-8")
    print("\n已写入 README.md 与分册。请接着跑：")
    print('  grep -c "^### " README.md .github/pages/README-Earlier-Projects.md')
    print("  git diff --stat")
    return 0


if __name__ == "__main__":
    sys.exit(main())
