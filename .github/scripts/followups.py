#!/usr/bin/env python3
"""列出窗口内「已关闭 issue / PR」下的新评论，判断是否值得处理。

配合 SKILL.md「1c. 检查一之三：已收录条目的后续通知」使用：
  gh api "repos/1c7/chinese-independent-developer/issues/comments?sort=created&direction=desc&per_page=100&since=$SINCE" \
    --paginate --slurp > /tmp/followups.json
  python3 .github/scripts/followups.py /tmp/followups.json

排除：我方账号、#2217（§1 负责）、仍 open 的 issue/PR（§2 / §3 负责）。
分类：
  [作者更新]  评论者 == 原 issue/PR 作者，且条目已在 README 系列 → 按作者原文更新条目并回复确认
  [他人留言]  已收录条目、评论者不是作者 → 不处置，按 1b 登记进「需要你处理的意见/建议」
  [未见收录]  条目域名不在 README 系列 → 先 grep 产品名复核，多为被拒 issue 下的追问
退出码：0 = 无候选；1 = 有候选待处理。
"""

import json
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
REPO = "1c7/chinese-independent-developer"
ENTRY_ISSUE = 2217
OURS = {"1c7", "claude[bot]", "github-actions[bot]"}

SERIES = [
    ROOT / "README.md",
    ROOT / ".github" / "pages" / "README-Programmer-Edition.md",
    ROOT / ".github" / "pages" / "README-Game.md",
    ROOT / ".github" / "pages" / "README-Earlier-Projects.md",
    ROOT / ".github" / "pages" / "README-Earlier-Projects-2.md",
]

URL_RE = re.compile(r"https?://[^\s\)\](<>\"'，。、；：！？）：》]+")

# 多产品共用的公共域名：host 必然大量出现，只能看完整 URL
SHARED_HOSTS = {
    "github.com", "gist.github.com", "gitlab.com", "gitee.com",
    "bitbucket.org", "codeberg.org", "sourceforge.net",
    "marketplace.visualstudio.com", "apps.apple.com", "play.google.com",
    "huggingface.co", "npmjs.com", "www.npmjs.com", "pypi.org",
    "greasyfork.org", "chromewebstore.google.com", "addons.mozilla.org",
}


def norm_url(url: str) -> str:
    """去掉协议与首尾斜杠；host 转小写，路径保持原大小写。"""
    u = re.sub(r"^https?://", "", url.strip()).rstrip("/")
    host, sep, path = u.partition("/")
    host = re.sub(r"^www\.", "", host).lower()
    return host + sep + path


def load_series():
    urls, hosts = set(), set()
    for p in SERIES:
        if not p.exists():
            continue
        for raw in URL_RE.findall(p.read_text(encoding="utf-8")):
            n = norm_url(raw)
            urls.add(n)
            hosts.add(n.split("/", 1)[0])
    return urls, hosts


def entry_listed(issue, readme_urls, readme_hosts) -> bool:
    """原 issue 的产品链接是否已在 README 系列里。"""
    blob = (issue.get("title") or "") + " " + (issue.get("body") or "")
    for raw in URL_RE.findall(blob):
        n = norm_url(raw)
        if not n:
            continue
        host = n.split("/", 1)[0]
        if host in SHARED_HOSTS:
            if n in readme_urls:
                return True
        elif host in readme_hosts:
            return True
        elif n in readme_urls:
            return True
    return False


def flatten(data):
    if isinstance(data, dict):
        return [data]
    out = []
    for x in data:
        if isinstance(x, list):
            out.extend(flatten(x))
        else:
            out.append(x)
    return out


def comment_number(c):
    m = re.search(r"/issues/(\d+)$", c.get("issue_url") or "")
    if m:
        return int(m.group(1))
    m = re.search(r"/issues/(\d+)", c.get("html_url") or "")
    return int(m.group(1)) if m else None


def gh_issue(number):
    r = subprocess.run(
        ["gh", "api", f"repos/{REPO}/issues/{number}"],
        capture_output=True, text=True,
    )
    if r.returncode != 0:
        return None
    return json.loads(r.stdout)


def collect(comments, readme_urls, readme_hosts, fetch_issue):
    """把窗口内评论分成三类候选，返回 [(ts, kind, num, cid, user, author, is_pr, title, body)]。"""
    cache = {}
    rows = []
    for c in flatten(comments):
        user = (c.get("user") or {}).get("login", "")
        if user in OURS:
            continue
        body = (c.get("body") or "").strip()
        if not body or body.startswith("感谢提交") or "已将你的产品" in body[:120]:
            continue
        num = comment_number(c)
        if not num or num == ENTRY_ISSUE:
            continue
        if num not in cache:
            cache[num] = fetch_issue(num)
        issue = cache[num]
        if not issue or issue.get("state") == "open":
            continue  # 仍 open 的 issue/PR 归 §2 / §3

        author = (issue.get("user") or {}).get("login", "")
        listed = entry_listed(issue, readme_urls, readme_hosts)
        if listed and user == author:
            kind = "作者更新"
        elif listed:
            kind = "他人留言"
        else:
            kind = "未见收录"
        rows.append((c.get("created_at", ""), kind, num, c.get("id"), user, author,
                     bool(issue.get("pull_request")), issue.get("title", ""), body))
    rows.sort(key=lambda r: r[0])
    return rows


def main() -> int:
    if len(sys.argv) < 2:
        sys.exit(__doc__)

    data = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
    readme_urls, readme_hosts = load_series()
    rows = collect(data, readme_urls, readme_hosts, gh_issue)

    if not rows:
        print("无后续通知：窗口内已关闭 issue/PR 下没有非我方新评论。")
        return 0

    print(f"候选 {len(rows)} 条（窗口内已关闭 issue/PR 下非我方的新评论）：")
    for ts, kind, num, cid, user, author, is_pr, title, body in rows:
        flag = "PR" if is_pr else "issue"
        who = f"@{user}（原提交者 @{author}）"
        preview = re.sub(r"\s+", " ", body)[:240]
        print(f"[{kind}] #{num} {flag} 评论id={cid} {ts[:16]} {who}｜{title}")
        print(f"    > {preview}")
    return 1


if __name__ == "__main__":
    sys.exit(main())
