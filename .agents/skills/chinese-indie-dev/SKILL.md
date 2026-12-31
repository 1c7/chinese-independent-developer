---
name: chinese-indie-dev
description: >
  处理 1c7/chinese-independent-developer 仓库的项目提交与后续通知。
  检查投稿入口 issue #2217 的新评论、新开的 Issue、新开的 PR，以及已关闭 issue/PR 下的新评论
  （已收录条目作者本人要求更新简介/链接、他人的纠错与追问），
  将有效项目添加到对应 README，按作者原文更新已收录条目，关闭垃圾内容，并把评论区的意见与建议上报维护者。
  历史判例与事故记录在同目录的 references/precedents.md，遇到边界判断时按需查阅。
  当用户要求“收录项目”“处理提交”“处理 issue”“处理通知/处理新消息”“跑一下列表”或运行中国独立开发者列表维护流程时使用。
---

# 中国独立开发者列表：处理项目提交与后续通知

处理 `1c7/chinese-independent-developer` 的项目提交与后续通知：扫 #2217 评论、open issue、open PR，**以及已关闭 issue/PR 下的新评论**（已收录条目作者的更新请求、他人留言）。有效的收进对应 README，作者本人要求更新自己条目的按原文改 README，无效的按类别拒绝，评论区里的意见与建议单独上报。

**投稿入口是 #2217**（2026-12-08 新开）。旧入口 #160 因评论数顶到 2500 上限、GitHub 拒绝再回复，已于 2026-12-08 关闭，仅作历史存档，**不再扫描、不再回复**。本文所有 `2217` 都是投稿入口号，替换 #2217 时只改这一处即可。

**阅读顺序**：本文是流程和硬约束，每次运行完整读一遍。遇到「→ 判例：X」时按需读 `references/precedents.md` 对应小节，**不要全量加载判例库**。

## 硬红线（与任何下文冲突时，以本节为准）

1. **不得调用添加 reaction 的 API。**
2. **不得删除或修改他人已有条目**；唯一例外是产品作者本人处理自己的条目（换 URL、改描述、**删除 / 下架**都行），走 §1c 按作者给的原文改。**2026-12-24 维护者定：作者本人要求处理自己的项目自动同意，删也行；非作者（无关第三方）一概不能动别人的条目。**
3. **合并 PR 前必须 `gh pr diff` 逐行审查**（或运行 `merge_pr.py` 拦截 `-` 行），绝不让删除他人条目的改动落进 `master`。
4. **所有 GitHub 操作只能走 shell 里的 `gh` / `git`**（用维护者 1c7 的 PAT）；不用 GitHub Connector 或平台原生 GitHub 工具。
5. **格式问题绝不能作为拒绝 / 关闭理由。** 允许拒绝的只有：垃圾广告、非中国开发者、大厂产品、返佣链接、刷量平台。**链接打不开是「暂不收录、等补链」，既不是拒绝也不是关闭理由**（→ 判例：M）。
6. **状态图标、描述文字以提交者为准。** 提交者写 🕗 就是 `:clock8:`，不许改成 ✅；不许拿官网资料重写他的简介。
7. **版面名称固定写「主版面」「程序员版面」「游戏版面」**，带「面」字。
8. **每一次拒绝都必须在最终汇报里单列**，不许悄悄处理掉；致谢评论不用列。
9. **评论区里的意见与建议只上报、不处置**：不改、不删、不回复、不关闭。
10. 版面判断必须点开产品链接实际看一眼，不能凭标题猜。
11. **遇到身份、拒绝、版面、格式、去重、PR、容量、签名、接口任一类边界判断，先读 `references/precedents.md` 对应小节再拍板。**

---

## 0. 预检

### 0.1 环境自检（不通过就停）

```bash
export PATH="/opt/homebrew/bin:$PATH"
git status --short                                                   # 必须为空
git fetch origin master && git rev-list --count HEAD..origin/master   # 必须为 0
gh auth status | head -5                                             # 必须是 1c7 本人的 PAT
```

- 落后远端 → `git pull --rebase origin master` 再开始。
- 工作区有改动 → 先 `git diff` 看清是补完还是丢弃，不要直接 `checkout --`。

### 0.2 三个计数与差集

```bash
SINCE=$(date -u -d '72 hours ago' +%Y-%m-%dT%H:%M:%SZ 2>/dev/null || date -u -v-72H +%Y-%m-%dT%H:%M:%SZ)
COUNT_COMMENTS=$(gh api "repos/1c7/chinese-independent-developer/issues/2217/comments?since=$SINCE&per_page=100" | tee /tmp/c2217.json | jq 'length')
COUNT_ISSUES=$(gh api "repos/1c7/chinese-independent-developer/issues?state=open&per_page=50" \
  | jq '[.[] | select(.number != 2217 and .pull_request == null)] | length')
COUNT_PRS=$(gh api "repos/1c7/chinese-independent-developer/pulls?state=open&per_page=50" \
  | jq '[.[] | select(.head.ref | startswith("auto-add-") | not)] | length')
echo "新评论: $COUNT_COMMENTS  新Issue: $COUNT_ISSUES  待处理PR: $COUNT_PRS"
wc -c README.md
python3 .github/scripts/pending_submissions.py /tmp/c2217.json; echo "EXIT=$?"
```

- 时间窗默认 **72 小时**，距上次超过 3 天就临时改 `-v-240H`。
- **三个数字全为 0 仍要跑完 1b、1c 与 §8 收尾扫描**。
- **`wc -c README.md` ≥ 489,000（余量不足 1 KB）就地跑 `migrate_archive.py --write`**，即使空跑也要单独发一条搬迁 commit（→ 判例：H）。
- 查重**只看产品域名与产品名**，禁止用「提交者用户名差集」查重（→ 判例：F）。`pending_submissions.py` 输出 `[新]` / `[同名]` / `[无链接]`，作者主页与社交页看一眼跳过。

### 0.3 大批量运行节奏（open issue + PR > 15 项时）

1. 一次性拉全部 issue / PR 正文到 `/tmp` 统一看。
2. 所有 URL 抽成清单，一条 `grep -rFi` 打主版面 / 程序员版面 / 游戏版面 / 分册。
3. 先 `export https_proxy=http://127.0.0.1:7897`，一条 `check_links.py` 批量跑全部 URL。
4. 中文自然留言直接收，只对英文留言 / 外文名 / 空 profile 查 `gh api users/<u>` 与仓库描述。
5. 一次插入 → `lint_entries.py` 校验 → 容量迁移 → `commit + push` → `reply.py` 批量致谢与关闭（§7）。

---

## 1. 检查一：#2217 的新评论

- 对非我方评论提取产品 URL，用 `grep -rF "<完整URL>" README.md .github/pages/` 查重。
- URL 已存在 → 先看是不是作者本人的新文案：若评论/提交者就是该条目作者本人，且正文文案、价格、链接或功能说明与原条目有变化 → **不是重复提交，直接按 §1c 改原条目那一行**，回复说明已按新文案更新并关闭；**绝不**要求作者使用任何特定标签或按「更新已收录条目」之类的格式单独重提。只有文案与现条目基本一致的纯重复提交 → 不发致谢，回一句「此前已收录」并写明原收录日期与原链接，独立 issue 可关闭。
- URL 不存在 → 进 §6。同产品换域名照常收录，描述写独有功能点（→ 判例：F）。
- **72h 窗口重叠**：被判「拒绝」的评论不会在 README 留痕；发拒绝回复前先查该评论之后有无 `1c7` / `claude[bot]` `@` 过他：

```bash
gh api "repos/1c7/chinese-independent-developer/issues/2217/comments?per_page=100" \
  | jq --arg since "<created_at>" '[.[] | select(.created_at > $since and (.user.login=="1c7" or .user.login=="claude[bot]"))]'
```

---

## 1b. 检查一之二：评论区的意见与建议（只上报，不处置）

> 每次运行都跑，空跑也跑（→ 判例：K）。单 issue 评论接口 `sort`/`direction` 无效，必须按总页数倒着取（→ 判例：J）。

```bash
TOTAL=$(gh api repos/1c7/chinese-independent-developer/issues/2217 --jq .comments)
if [ "$TOTAL" -eq 0 ]; then
  echo "#2217 暂无评论，1b 跳过"
else
  LAST=$(( (TOTAL + 99) / 100 ))
  PAGES="$LAST"; [ "$LAST" -gt 1 ] && PAGES="$((LAST-1)) $LAST"
  for p in $PAGES; do
    gh api "repos/1c7/chinese-independent-developer/issues/2217/comments?per_page=100&page=$p"
  done | jq -s 'add' \
    | jq -r '.[] | select(.user.login != "1c7" and .user.login != "claude[bot]")
             | "\(.created_at[0:10])\t\(.id)\t@\(.user.login)\n\(.body[0:300])\n---"'
fi
```

- **判据**：无「产品名 + 可访问 URL + 描述」三元组、讨论列表本身（纠错、改链接/下架、质疑标准、投诉）→ 登记进汇报。
- **去重状态**：本地运行可用 `~/.cache/chinese-indie-dev/state.json`（`{"reported_opinion_ids": [], "pinned_issue_numbers": []}`，Routine 环境用 automation memory）排除已上报的 `comment id`。
- **动作**：不改、不删、不回复、不关闭。登记链接（`https://github.com/1c7/chinese-independent-developer/issues/2217#issuecomment-<id>`）、作者、时间、原文摘要（保留原措辞）、类别与建议选项；涉及版权/侵权/删他人条目/指认刷量返佣标「紧急」并置顶。

---

## 1c. 检查一之三：已关闭 issue / PR 下的新评论（后续通知，每次必跑）

已收录条目的作者常在原 issue 被关闭后回来留言（改简介、更新试玩方式、换链接、补充新上线的产品），**这不是新提交**，§1 / §2 都扫不到。用仓库级评论接口补扫窗口内全部评论（支持 `since` 与排序，含已关闭 issue/PR）：

```bash
gh api "repos/1c7/chinese-independent-developer/issues/comments?sort=created&direction=desc&per_page=100&since=$SINCE" \
  --paginate --slurp > /tmp/followups.json
python3 .github/scripts/followups.py /tmp/followups.json; echo "EXIT=$?"
```

- 脚本自动排除我方账号、#2217（§1 管）与仍 open 的 issue/PR（§2 / §3 管），按三类输出：`[作者更新]`（评论者 == 原 issue/PR 作者且条目已收录）、`[他人留言]`、`[未见收录]`。
- 去重：先查 `~/.cache/chinese-indie-dev/state.json` 的 `handled_followup_comment_ids`，已处理的 comment id 跳过；处理完把 id 追加进去（Routine 环境用 automation memory）。
- **`[作者更新]` → 按红线 2 的例外处理**：
  1. `grep -rnF "<产品链接或产品名>" README.md .github/pages/` 定位到具体文件和那一行，只改这一个条目。
  2. **按作者给的原文改**：给整行就整行替换，只给句子就只换那句；不顺手改状态图标、不重写其余描述（红线 6）。作者没给现成文案时，只按他明确说的点改，不扩写。
  3. 更新后 `python3 .github/scripts/lint_entries.py --allow-delete` 校验（改写已有条目必须带 `--allow-delete`，否则会被防删检查拦下）→ commit（`更新 <产品名>（作者本人：<一句话改了什么>）`）→ push。
  4. 在**那条后续评论所属的 issue/PR 号**回复确认一条（不是发新顶层评论），无签名，例：
     `@<用户名> 已按你的说明更新 <产品名> 的<版面名>介绍，感谢告知！`
  5. 边界：作者要求**删除 / 下架**自己条目 → **直接照办**（2026-12-24 起自动同意，无需回报；PR 用 `merge_pr.py --allow-update` 合并，issue 评论里的请求直接改 README 并在原处回复确认）；作者要求改**他人条目或多个条目** → 只做他本人那一条，其余按 1b 上报；作者顺带提交**其他新产品**（补充收录）→ 新产品**先查重**：未收录的按 §6 正常走新收录，不混进更新；**已在前几批收录、只是没回复作者的，回一条确认已收录位置（版面名），不要重复收录、不发致谢**。
- **`[他人留言]`** → 不处置（不改、不回复、不关闭），按 1b 的登记格式进汇报「需要你处理的意见/建议」。
- **`[未见收录]`** → 先 `grep` 产品名确认是否真的没收录（可能是换域名请求）；仍无法定位 → 按 1b 登记，不自动改。

---

## 2. 检查二：所有未关闭的 Issue（排除 #2217，不限时间窗）

```bash
gh api "repos/1c7/chinese-independent-developer/issues?state=open&per_page=50" \
  | jq '[.[] | select(.number != 2217 and .pull_request == null)]'
```

- **有效提交** → 进 §6 → 在**该 issue 本身**发致谢并关闭（不再进 §7 重复 `@`）。
- **垃圾广告 / 无关内容** → `gh issue close <number>`。
- **已收录条目的作者要求更新自己条目，或作者重投同一产品但文案/价格/链接有变化**（含直接贴整行新条目的形式）→ 按 §1c `[作者更新]` 流程改 README，在**该 issue** 回复确认后关闭；不要求作者按特定标题/标签格式重提。
- **对列表的意见 / 纠错 / 投诉** → 保持 open，按 1b 格式登记进汇报。
- **信息缺漏** → 尽力提取；纯广告无任何可定位产品才关。**确凿老外** → 按 §4 拒绝并关闭。
- **维护者公告 / 置顶帖** → 保持 open，记入 `state.json` 的 `pinned_issue_numbers` 下次跳过。
- **同作者一次多条** → 逐个收录并在各自 issue 致谢关闭，README 当天合并为同一作者行；**合集门户且子项已全收** → 在该 issue 说明后关闭，**不发致谢**（→ 判例：F、M）。

---

## 3. 检查三：所有未关闭的 PR（排除 `auto-add-` 分支）

```bash
gh api "repos/1c7/chinese-independent-developer/pulls?state=open&per_page=50" \
  | jq '[.[] | select(.head.ref | startswith("auto-add-") | not)]'
```

多个 PR **必须串行处理**，优先使用安全合并脚本（自动执行红线 3 拦截、retry 与纯新增冲突解决）：

```bash
python3 .github/scripts/merge_pr.py <number>                  # 普通新增 PR
python3 .github/scripts/merge_pr.py <number> --allow-update   # 作者更新类 PR（先核对原收录 issue 作者一致）
```

1. **更新类 PR**：先查 `gh api repos/1c7/chinese-independent-developer/issues/<原号> --jq .user.login`，确认与 PR 作者为同一人/团队 bot 再传 `--allow-update`；对不上不合并（→ 判例：G）。
2. **新增在「### 子版面」或写错版面/格式乱**：照常合并，合并后在 `master` 挪位置、整理格式、按「最新在最上」重排当天区块。
3. **`maintainer_can_modify=false` 且冲突**，或 `merge_pr.py` 报复杂冲突退出：若确认只是纯新增冲突，可本地 `git merge --no-ff` + `git push` + `gh pr close <number>` 兜底（评论不提冲突过程）；若改坏了已有结构，说明原因并保持 PR 打开等人工介入。
4. 合并后在**该 PR 自己的号**发致谢（PR 与 issue 共用编号，严防串号 → 判例：L）。

---

## 4. 身份判断：只收中国独立开发者

默认**能收就收**，只有确凿证据是老外才拒绝。满足任一条即判为中国人：
1. 中文留言通顺自然，非机翻腔。
2. 名字为拼音或明显中国人姓名（含港澳台）。
3. `gh api users/<username>` / 最近 10 个仓库含中文 bio、中文仓库描述或中国要素（→ 判例：A）。

三条都拿不到结论 → **照常收录**。确凿是老外时：#2217 只回评论、Issue 评论后关闭、PR 评论后关闭（不 merge）；用提交者语言只给结论，POST → PATCH → GET 验证，并在最终汇报单列：

```text
感谢分享 <产品名>！不过本仓库只收录中国独立开发者的项目（README 开头写明"聚合所有中国独立开发者的项目"），所以暂时不在收录范围内，抱歉。祝 <产品名> 发展顺利！
Thanks for sharing <product>! This repo specifically curates projects made by Chinese independent developers, so it's outside the scope of this list. Good luck with <product>!
```

---

## 5. 补充拒绝类别（核查后单列上报）

除垃圾广告和老外，仅以下三类可拒（判据逐条比对，不扩大化；超范围默认收录或问维护者 → 判例：B3）：

1. **大厂 / 上市公司产品**：官网归属上市公司或规模团队；`*.pages.dev` / `*.github.io` / `*.vercel.app` / `*.netlify.app` / `*.chatgpt.site` 只是托管，不算大厂。
2. **分销返佣链接**：落地 URL 带返佣渠道参数（`cg_click_id`、`cgv`、`utm_source=cakegrowth_gzh`、`ref=`、`invite=`、`aff=`）；作者自己的来源追踪 `ref=` 且全站无联盟计划不拒（→ 判例：B4）。
3. **刷量 / 互赞平台**：按 Star/Watch/Fork 计价、承诺掉赞返积分、仓库 Star/Watch 数完全一致（→ 判例：B2）。

可疑链接必查最终落地域名与 `<title>` / `meta description`；`curl` 返回 `000` / `403` / `503` 不代表挂了，换 `WebFetch` 或根域复核（→ 判例：C）。拒绝话术只给结论，走 POST → PATCH → GET：

```text
@<用户名> 感谢推荐！不过本仓库只收录中国独立开发者自己的项目，<产品名> 是 <公司名> 的产品，暂时不在收录范围内，抱歉。祝 <产品名> 发展顺利！
```

---

## 6. 通用处理流程

### 6.1 链接检查与提取

```bash
export https_proxy=http://127.0.0.1:7897
python3 .github/scripts/check_links.py <url1> <url2> ...
```

- `OK` → 收录；`无法连接` → `WebFetch` 复核（→ 判例：C）。
- App Store 国内区 404 / 死链 → **不收录、不关 issue**，回评论让补链（美/港区链接或注明仅海外区）（→ 判例：M）。
- 深链内容页改收域名首页，描述可引深链内容；同一人换署名沿用已有作者行（→ 判例：B5、F）。

### 6.2 格式规范与版面分类

```markdown
#### 制作者名字(城市) - [Github](url)
* :white_check_mark: [产品名](url)：一句话描述 - [更多介绍](url)
```

- **全中文描述**：英文提交按原意译成中文（保留技术名词与产品原名），禁止原文英文入列（→ 判例：E）。
- **作者名字行**：只写名字（可带城市/GitHub 链接），不写「（由 OpenAI Codex 协助制作并投稿）」这类括号说明（2026-12-29 维护者要求）；描述里的同类说明不动。
- **状态与原意**：沿用提交者图标（🕗→`:clock8:`、✅→`:white_check_mark:`、❌→`:x:`）；明确说「不要改我的简介」一字不动；已是 README 格式的只修标点/缺失 ` - `/英译中。
- **句式与标点**：全角冒号「：」、禁用 `**` 加粗、描述末尾不加句号、不以「免费的」开头（放句尾括号）、删掉句首「一个 / 一款 / 一种 / 一份 / 一套 / 一部 / 一站式 / 一体化」（**只删句首**，句中不动）。
- **版面**：打开即用非游戏 → **主版面**（`README.md`）；需命令行/写代码/开发工作流/AI API 中转站/会员代充站/卡密 → **程序员版面**（`.github/pages/README-Programmer-Edition.md`）；任何游戏 → **游戏版面**（`.github/pages/README-Game.md`）；个人博客/专栏不单收（→ 判例：B5、D）。

### 6.3 插入、自检、容量迁移与提交

1. 插在**当天日期区块顶部**（`TZ=Asia/Shanghai date +"%Y 年 %-m 月 %-d 号添加"`），当天区块按「最新收录在最上」排序；同作者并入同一 `####` 行；**绝不写进「### 子版面」**。
2. **提交前必跑格式与防删校验**：
   ```bash
   python3 .github/scripts/lint_entries.py
   ```
3. 先 `git add` 并 commit 新增/整理；再检查容量，≥ 489,000 字节即搬迁到 487,500（自动同步三处年份文字与行级守恒校验）：
   ```bash
   python3 .github/scripts/migrate_archive.py
   python3 .github/scripts/migrate_archive.py --write   # 若需搬迁，单独发一条搬迁 commit
   ```
4. `git pull --rebase origin master`（如有 rebase 需 `grep` 确认新增条目仍在）→ `git push origin master`。

---

## 7. 致谢评论（逐人一条，严防串号）

```text
@<用户名> 感谢提交，已将你的产品 <产品名> 添加到 <主版面/程序员版面/游戏版面>！
```

整理 TSV（`编号<TAB>close|keep<TAB>正文`，PR 与 #2217 用 `keep`，独立 Issue 用 `close`）后执行，脚本自动完成 `POST → PATCH → GET 校验正文与 issue_url 归属 → 可选 close`：

```bash
python3 .github/scripts/reply.py /tmp/replies.tsv --close
```

---

## 8. 收尾扫描（每次必跑，含空跑）

1. 重查 `issues?state=open`（排除 #2217）与 `pulls?state=open`（排除 `auto-add-`），有运行期间新冒出的提交立刻按 §2 / §3 补完再汇报。
2. 5 页签名扫描（发现带 `Generated by` 的我方评论立刻 PATCH 清除并重扫归零 → 判例：I）：

```bash
for p in 1 2 3 4 5; do
  for try in 1 2 3; do
    gh api "repos/1c7/chinese-independent-developer/issues/comments?sort=created&direction=desc&per_page=100&page=$p" \
      > /tmp/sig_scan_$p.json 2>/dev/null && break
    sleep 3
  done
done
jq -s 'add' /tmp/sig_scan_[1-5].json > /tmp/sig_scan_all.json
jq -e 'type == "array" and length > 0' /tmp/sig_scan_all.json >/dev/null || exit 1
jq -r '[.[] | select(.body | test("Generated by")) | select(.user.login as $u | ["1c7","claude[bot]"] | index($u)) | .id] | unique | .[]' \
  /tmp/sig_scan_all.json > /tmp/sig_dirty.txt
echo "已扫评论: $(jq 'length' /tmp/sig_scan_all.json) 条  检出待修: $(grep -c . /tmp/sig_dirty.txt) 条"
```

---

## 9. 运行结束向维护者的汇报（只讲对维护者有用的，越短越好）

**不写**：过程叙述、「已按 SKILL.md 执行」、commit / PR 哈希、README 字节数、容量/搬迁细节、致谢与签名扫描、记忆已更新、结语（「共 N 项收录…全部处理完毕」）。**没有内容的区块直接省略，不写「无」。**

```markdown
**主版面新增**：A、B
**主版面更新**：X（作者本人改的，写一句改了什么）
**主版面移除**：Y（作者本人下架）
**程序员版面新增**：C
**游戏版面新增**：D
**未收录**：E（原因：老外 / 垃圾广告 / 大厂产品 / 带返佣链接 / 刷量平台 / 重复提交 / 信息无法定位）

**需要你处理**
- [🔗 原链接](完整 URL) @someone：一句话说明是什么事、要他决定什么
```

- 没有需要维护者处理的事项时，最后那一节整节省略；有的话每一条都必须给可直接点开的原链接（issue / PR / 评论 URL），不要只写编号或摘要。
- 待复核项（如按 B3 照收的可疑条目）算作「需要你处理」，同样给原链接。

---

## 10. 定时运行策略（配置参考，非运行流程）

> 本节只记录推荐的定时配置与依据，供以后重建定时器（换平台 / 换账号）时参考；**每次运行的 agent 不需要自己排期，也不要按本节改触发方式**。

- **推荐**：每天 3 次，北京时间 07:00 / 16:00 / 23:00，cron `0 7,16,23 * * *` + `Asia/Shanghai`；凌晨 0–7 点不跑。
- **依据**（2026-12-31 按近 14 天到达量统计）：日均约 60 件投稿（#2217 评论 ~20 + 新 issue/PR ~40）；0–7 点到达占 17%、22–23 点占 10%，故 7:00 清过夜积压、23:00 收晚间高峰、16:00 分摊白天；平均等待约 3.9 小时（9/15/21 方案为 4.6 小时）。
- **不要更高频**：每次运行有固定开销（完整读本文件 + §1b 评论扫描 + §8 五页 500 条评论签名扫描，空跑也照扫），每小时一次约 3 次/天的 6 倍固定开销；也不做 webhook / 事件驱动的「10 分钟收录」（日均 60+ 次运行，且定时器通常只支持 cron）。
- **频率下限**：距上次超过 72 小时才运行的话，按 §0.2 把 `SINCE` 时间窗临时加大。
- **重建时给定时任务的指令**：先完整读本 SKILL.md，按 §0→§1/1b/1c→§2→§3→§6→§7→§8→§9 执行，读写 `~/.cache/chinese-indie-dev/state.json` 去重，全程自动不中途问人，最后按 §9 格式汇报。
- 当前部署（2026-12-31）：Qoder 本地自动化「独立开发者列表投稿收录」（本仓库目录、独立会话、Full Access）。
