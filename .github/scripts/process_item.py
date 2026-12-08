# 自动扫描 GitHub Issues 中被标记为 🚀 的项目提交，通过 AI 格式化后批量添加到 README 并创建 Pull Request。
import os
import re
import sys
import datetime
from pathlib import Path
from github import Github 
from openai import OpenAI
from datetime import datetime, timedelta, timezone

# 允许以 `python .github/scripts/process_item.py` 和测试里动态加载两种方式导入
sys.path.insert(0, str(Path(__file__).resolve().parent))
from check_links import filter_entry, format_problems  # noqa: E402

# ================= 配置区 =================
PAT_TOKEN = os.getenv("PAT_TOKEN")  # GitHub Personal Access Token
API_KEY = os.getenv("LLM_API_KEY")  # LLM API 密钥（如 DeepSeek、OpenAI）
BASE_URL = os.getenv("LLM_BASE_URL", "https://api.openai.com/v1")  # LLM API 基础 URL
REPO_NAME = "1c7/chinese-independent-developer"  # GitHub 仓库名称
ISSUE_NUMBER = 2217  # 用于收集项目提交的 Issue 编号（旧入口 #160 已于 2026-12-08 关闭）
ADMIN_HANDLE = "1c7"  # 管理员 GitHub 用户名
TRIGGER_EMOJI = "rocket"  # 触发处理的表情符号 🚀
SUCCESS_EMOJI = "hooray"  # 处理成功的表情符号 🎉
# ==========================================

def check_environment():
    """检查必需的环境变量是否存在"""
    if not PAT_TOKEN:
        raise ValueError("❌ 缺少环境变量 PAT_TOKEN！请设置 GitHub Personal Access Token。")
    if not API_KEY:
        raise ValueError("❌ 缺少环境变量 LLM_API_KEY！请设置 LLM API Key。")

    print(f"✅ 环境变量检查通过")
    print(f"   - PAT_TOKEN: {'*' * 10}{PAT_TOKEN[-4:]}")
    print(f"   - API_KEY: {'*' * 10}{API_KEY[-4:]}")
    print(f"   - BASE_URL: {BASE_URL}\n")

def remove_quote_blocks(text: str) -> str:
    """移除 GitHub 引用回复块"""
    lines = text.split('\n')
    cleaned_lines = []
    for line in lines:
        if not line.lstrip().startswith('>'):
            cleaned_lines.append(line)
    result = '\n'.join(cleaned_lines)
    result = re.sub(r'\n{3,}', '\n\n', result)
    return result.strip()

def fix_nested_links(text: str) -> str:
    """修复 GitHub 富文本编辑器产生的双重嵌套链接 [[text](url)](url) -> [text](url)"""
    return re.sub(r'\[\[([^\]]+)\]\(([^)]+)\)\]\([^)]+\)', r'[\1](\2)', text)

def get_ai_project_line(raw_text):
    """让 AI 提取项目名称、链接和描述（支持多个产品）"""
    client = OpenAI(api_key=API_KEY, base_url=BASE_URL)
    prompt = f"""
任务：将用户的项目介绍转换为 Markdown 格式。

要求：
1. 识别文本中的所有产品/项目（可能有多个）
2. 每个项目占一行
3. 在文字的开头，去掉"一款、一个、高效、简洁、强大、快速、好用、安全"等营销废话；如果"免费"是该产品的核心特征（如作者明确强调免费），则保留"免费"这个词
4. 严禁使用加粗格式（不要使用 **）
5. 将产品名称从文字的后面提升到最前面
6. 每行格式：* :white_check_mark: [项目名](网址)：用途描述
7. 【重要】跳过 GitHub 个人主页链接（即链接格式为 github.com/用户名 且描述为"项目主页"、"个人主页"等）——这类链接已在 Header 行中展示，不需要重复列为产品条目

示例 1：
输入：https://example.com：一款基于 AI 的高效视频生成网站
输出：* :white_check_mark: [example.com](https://example.com)：AI 视频生成网站

示例 2（去掉"强大"等废话，但保留"完全免费"因为作者明确强调）：
输入：[MyApp](https://myapp.com) 完全免费、无需注册的强大任务管理工具
输出：* :white_check_mark: [MyApp](https://myapp.com)：完全免费，无需注册的任务管理工具

示例 3（多个项目）：
输入：
[ProductA](https://a.com)：AI 绘画工具
[ProductB](https://b.com)：AI 写作助手
输出：
* :white_check_mark: [ProductA](https://a.com)：AI 绘画工具
* :white_check_mark: [ProductB](https://b.com)：AI 写作助手

待处理文本：
{raw_text}
"""
    response = client.chat.completions.create(
        model="deepseek-v4-pro",
        messages=[{"role": "user", "content": prompt}],
        temperature=0.3
    )
    return response.choices[0].message.content.strip()

def check_reactions(item):
    """检查对象（Issue 或 IssueComment）是否有触发表情且没有成功标记"""
    reactions = item.get_reactions()
    has_trigger = any(r.content == TRIGGER_EMOJI and r.user.login == ADMIN_HANDLE for r in reactions)
    has_success = any(
        r.content == SUCCESS_EMOJI and r.user.login == ADMIN_HANDLE
        for r in reactions
    )
    return has_trigger, has_success

def collect_pending_items(repo, now=None):
    """收集管理员标记的 Issue 和评论，排除 Pull Request。"""
    pending_items = [] # 存储 (item_object, parent_issue_object)
    current_time = now or datetime.now(timezone.utc)

    entry_issue = repo.get_issue(ISSUE_NUMBER)
    time_threshold = current_time - timedelta(days=3)
    entry_comments = entry_issue.get_comments(since=time_threshold)
    for comment in entry_comments:
        has_t, has_s = check_reactions(comment)
        if has_t and not has_s:
            pending_items.append((comment, entry_issue))

    comment_time_threshold = current_time - timedelta(days=7)
    for issue in repo.get_issues(state='open'):
        if issue.number == ISSUE_NUMBER or issue.pull_request is not None:
            continue

        has_t, has_s = check_reactions(issue)
        if has_t and not has_s:
            pending_items.append((issue, issue))

        comments = issue.get_comments(since=comment_time_threshold)
        for comment in comments:
            has_t, has_s = check_reactions(comment)
            if has_t and not has_s:
                pending_items.append((comment, issue))

    return pending_items

def main():
    # 检查环境变量
    check_environment()

    g = Github(PAT_TOKEN)
    repo = g.get_repo(REPO_NAME)

    # ===== 阶段 1：收集待处理项 (投稿入口 #2217 评论 + 其他 Open Issue) =====
    pending_items = collect_pending_items(repo)

    if not pending_items:
        print("无待处理项")
        return

    print(f"\n共收集 {len(pending_items)} 个待处理项")

    # ===== 阶段 2：格式化和 AI 处理 =====
    formatted_entries = []
    processed_items = []  # 已收录：(item, parent, entry)
    rejected_items = []  # 全部条目链接都打不开、整条跳过：(item, parent, problems)
    dropped_links = {}  # parent -> [(item, problems)]，部分条目因链接失效被摘掉
    link_cache = {}  # 同一次运行里同一个链接只查一次

    for obj, parent in pending_items:
        print(f"\n{'='*60}")
        print(f"处理项目：来自 {parent.html_url}")
        print(f"内容：\n{obj.body[:200]}...")
        print(f"{'='*60}\n")

        cleaned_body = remove_quote_blocks(obj.body)

        # 判断用户是否自带了 Header
        # 支持两种格式：
        #   标准格式：#### 名字(城市) - [Github](url)
        #   无前缀：  名字(城市) - [Github](url)
        header_line = None
        body_for_ai = cleaned_body

        # 先找有 #### 前缀的
        m = re.search(r'^#{1,4}\s+.+', cleaned_body, re.MULTILINE)
        if m:
            raw = m.group(0).strip()
            # 统一规范为 ####
            header_line = re.sub(r'^#{1,3}\s+', '#### ', raw) if not raw.startswith('#### ') else raw
            body_for_ai = cleaned_body.replace(m.group(0), '', 1).strip()
            print(f"检测到用户自带 Header: {header_line}")
        else:
            # 找第一个非空行，检查是否为"名字 - [链接](url)"格式
            for line in cleaned_body.split('\n'):
                s = line.strip()
                if s and s[0] not in ('*', '✅', '✓', '>', '-', '#') \
                        and re.search(r'\s+-\s+\[.+?\]\(https?://', s):
                    header_line = f"#### {s}"
                    body_for_ai = cleaned_body.replace(line, '', 1).strip()
                    print(f"检测到用户自带 Header（无前缀）: {header_line}")
                    break

        if header_line is None:
            author_name = obj.user.login
            author_url = obj.user.html_url
            header_line = f"#### {author_name} - [Github]({author_url})"
            body_for_ai = cleaned_body
            print(f"自动生成 Header: {header_line}")

        # 净化 header 中的双重嵌套链接（GitHub 富文本编辑器有时产生 [[text](url)](url)）
        header_line = fix_nested_links(header_line)

        # AI 处理项目详情行
        project_line = get_ai_project_line(body_for_ai)
        formatted_entry = f"{header_line}\n{project_line}"

        # 链接必须能打开：打不开的产品行摘掉，记下原因用于回复
        formatted_entry, dropped = filter_entry(formatted_entry, link_cache)
        if dropped:
            print(f"⚠️ 摘掉 {len(dropped)} 条链接打不开的条目：")
            for problem in dropped:
                print(f"   - {problem.url}：{problem.reason}")

        if not any(line.lstrip().startswith('*') for line in formatted_entry.splitlines()):
            print("❌ 所有条目链接都打不开，整条跳过")
            rejected_items.append((obj, parent, dropped))
            continue

        if dropped:
            dropped_links.setdefault(parent, []).append((obj, dropped))

        formatted_entries.append(formatted_entry)
        processed_items.append((obj, parent, formatted_entry))

    # ===== 阶段 3：批量提交 =====
    pr = None
    if formatted_entries:
        # 更新 README
        content = repo.get_contents("README.md", ref="master")
        readme_text = content.decoded_content.decode("utf-8")

        today_str = datetime.now().strftime("%Y 年 %-m 月 %-d 号添加")
        date_header = f"### {today_str}"

        if date_header not in readme_text:
            new_readme = readme_text.replace("3. 项目列表\n", f"3. 项目列表\n\n{date_header}\n")
        else:
            new_readme = readme_text

        # 插入所有条目（用两个换行分隔）
        insertion_point = new_readme.find(date_header) + len(date_header)
        all_entries_str = "\n\n".join(formatted_entries)
        # 确保新条目和原有内容之间有两个换行（原有内容可能只有一个 \n）
        remaining = new_readme[insertion_point:].lstrip('\n')
        final_readme = new_readme[:insertion_point] + "\n\n" + all_entries_str + "\n\n" + remaining

        # 创建分支
        branch_name = f"batch-add-projects-{datetime.now().strftime('%Y%m%d-%H%M%S')}"
        base = repo.get_branch("master")

        try:
            repo.get_git_ref(f"heads/{branch_name}").delete()
        except:
            pass

        repo.create_git_ref(ref=f"refs/heads/{branch_name}", sha=base.commit.sha)
        repo.update_file(
            "README.md",
            f"docs: batch add {len(processed_items)} projects",
            final_readme,
            content.sha,
            branch=branch_name
        )

        # 构建 PR body
        item_links = "\n".join([
            f"- [{obj.user.login}]({obj.html_url})"
            for obj, parent, entry in processed_items
        ])

        skipped = [
            problem
            for entries in dropped_links.values()
            for _, problems in entries
            for problem in problems
        ]
        skipped += [problem for _, _, problems in rejected_items for problem in problems]
        skipped_section = ""
        if skipped:
            skipped_section = "\n## 链接不可访问（未收录）\n" + "\n".join(
                f"- [{problem.label}]({problem.url})：{problem.reason}"
                for problem in skipped
            ) + "\n"

        pr_body = f"""批量添加 {len(processed_items)} 个项目

## 原始链接
{item_links}
{skipped_section}
---
自动生成，触发机制：用户 {ADMIN_HANDLE} 点击 🚀
"""

        pr = repo.create_pull(
            title=f"新增项目：批量添加 {len(processed_items)} 个项目",
            body=pr_body,
            head=branch_name,
            base="master"
        )

        print(f"\n✅ PR 创建成功：{pr.html_url}")
    else:
        print("\n⚠️ 没有可收录的条目（链接全部不可访问），跳过 PR")

    # ===== 阶段 4：标记成功并回复 =====
    replies = {}  # parent_issue -> set of users

    for obj, parent, entry in processed_items:
        # 标记所有条目（添加 🎉 表情）
        obj.create_reaction(SUCCESS_EMOJI)

        # 收集需要回复的 Issue 和用户
        if parent not in replies:
            replies[parent] = set()
        replies[parent].add(obj.user.login)

    # 把每个 Issue 下被摘掉的链接汇总起来，一并回复
    problems_by_parent = {}
    for parent, entries in dropped_links.items():
        for _, problems in entries:
            problems_by_parent.setdefault(parent, []).extend(problems)
    for obj, parent, problems in rejected_items:
        problems_by_parent.setdefault(parent, []).extend(problems)

    # 分别在各 Issue 回复
    for parent in set(replies) | set(problems_by_parent):
        users = replies.get(parent, set())
        problems = problems_by_parent.get(parent, [])

        parts = []
        if users:
            user_mentions = " ".join([f"@{u}" for u in users])
            parts.append(f"{user_mentions} 感谢提交，已添加！")
            if pr:
                parts.append(f"PR 链接：{pr.html_url}")
        else:
            parts.append("感谢提交，这条暂时没有收录。")
        if problems:
            parts.append(format_problems(problems))

        parent.create_comment("\n\n".join(parts))
        # 只有全部收录才关 Issue；有待补链接的留着等提交者回话
        if parent.number != ISSUE_NUMBER and not problems:
            parent.edit(state='closed')

    print(f"\n✅ 已在 {len(set(replies) | set(problems_by_parent))} 个 Issue 中标记并回复")

if __name__ == "__main__":
    main()
