#!/usr/bin/env python3
"""批量发致谢评论，逐条校验归属，可选关闭。

用法:
  python3 reply.py /tmp/replies.tsv [--close]

TSV 每行三列（tab 分隔）: 编号<TAB>close|keep<TAB>正文
- close: 致谢验证通过后把该 issue/PR 置为 closed
- keep:  只发评论，不关闭
- 正文里的换行写成 \\n，正文内不要出现 tab
- 空行和 # 开头的行忽略

每条流程: POST 评论 → PATCH 同正文覆写 → GET 校验正文相等且
issue_url 尾号 == 目标编号（PR 与 issue 共享编号，防串号）。
任一异常（POST/PATCH 失败、MISMATCH）计入异常并以非 0 退出。
"""
import json
import subprocess
import sys

REPO = "1c7/chinese-independent-developer"


def gh(*args):
    return subprocess.run(["gh", *args], capture_output=True, text=True)


def main():
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    do_close = "--close" in sys.argv
    rows = []
    with open(sys.argv[1], encoding="utf-8") as f:
        for line in f:
            line = line.rstrip("\n")
            if not line.strip() or line.startswith("#"):
                continue
            num, action, body = line.split("\t", 2)
            rows.append((int(num), action.strip(), body.replace("\\n", "\n")))

    bad = 0
    for num, action, body in rows:
        r = gh("api", f"repos/{REPO}/issues/{num}/comments", "-f", f"body={body}")
        if r.returncode != 0:
            print(f"#{num} POST 失败: {r.stderr.strip()}")
            bad += 1
            continue
        cid = json.loads(r.stdout)["id"]

        r = gh("api", "-X", "PATCH", f"repos/{REPO}/issues/comments/{cid}",
               "-f", f"body={body}")
        if r.returncode != 0:
            print(f"#{num} PATCH 失败: {r.stderr.strip()}")
            bad += 1
            continue

        r = gh("api", f"repos/{REPO}/issues/comments/{cid}")
        c = json.loads(r.stdout)
        owner = int(c["issue_url"].rsplit("/", 1)[-1])
        ok = owner == num and c["body"] == body
        print(f"#{num} -> comment {cid} issue_url={owner} {'OK' if ok else 'MISMATCH'}")
        if not ok:
            bad += 1
            continue

        if do_close and action == "close":
            r = gh("api", "-X", "PATCH", f"repos/{REPO}/issues/{num}",
                   "-f", "state=closed")
            print(f"#{num} close {'OK' if r.returncode == 0 else 'FAIL: ' + r.stderr.strip()}")

    print(f"共 {len(rows)} 条，异常 {bad} 条")
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
