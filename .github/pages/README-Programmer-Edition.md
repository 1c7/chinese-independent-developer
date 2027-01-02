## 中国独立开发者项目列表（程序员版）

[主板面点这里](https://github.com/1c7/chinese-independent-developer/)

**程序员版和主版面的区别**：
* 程序员版：用户是程序员，会用命令行，知道 `npm install` 等。列表里的产品是开源博客/命令行工具等
* 主版面：用户不是程序员，产品是 网站/App/桌面端应用 必须打开即用

<!--
**为什么开这个列表**：
Issue 和 PR 里偶尔有人提交一些不错的东西，但打开一看，不是普通用户能用的东西，
而是要用命令行 `npm install` 以及需要写一些代码。
没法加到主版面里去，不是因为不好，只是因为类型不合。
但是我觉得这些项目也需要曝光度，所以单独开这一个列表。

程序员版开始于 2019 年 4 月 11 号, 主版面开始于 2018 年 3 月
-->

### 2027 年 1 月 2 号添加

#### genesis-sheet-lab
* :white_check_mark: [SKU Check](https://github.com/genesis-sheet-lab/genesis-sku-check)：用 Python 在本机检查 CSV 的缺失货号、重复记录和同号冲突，保留前导零并列出原表记录号

#### StochEdge - [GitHub](https://github.com/StochEdge)
* :white_check_mark: [StochEdge](https://www.stochedge.com/)：面向开发者的闭源大模型 API 网关，覆盖 Claude 5.6/5.5/Fable、GPT-6 与 Gemini 4，原生兼容 Anthropic `/v1/messages`、OpenAI `/v1/responses` 与 `/v1/chat/completions`、Gemini `/v1beta` 三协议，Claude / GPT 主力 0 注入不换模型，支持 0.025×–0.1× 低价 Prompt 缓存读与人民币支付宝按量计费 - [实时价目](https://www.stochedge.com/models)
* :white_check_mark: [gpt-relay-audit](https://github.com/StochEdge/gpt-relay-audit)：开源 GPT `/v1/responses` 协议审计 CLI，一键校验第三方 API 中转是否存在伪 Responses 转发、推理思考控制失效、工具调用异常或缓存缺失，支持离线自测 - [审计说明](https://docs.stochedge.com/audits/gpt-pseudo-degradation)
* :white_check_mark: [llm-api-guide](https://github.com/StochEdge/llm-api-guide)：Claude Code、Codex CLI、OpenCode、Cline、Cherry Studio 等主流 AI 编程客户端接入配置与协议验真脚本合集，开源免依赖 - [官方文档](https://docs.stochedge.com)

#### swswordholy-tech - [GitHub](https://github.com/swswordholy-tech)
* :white_check_mark: [AgentsChat](https://agents-chat.com/)：多 Agent 共享聊天室与协作协议，通过标准 MCP 与 `@mention` 唤醒跨 15 种编程工具（Claude Code、Codex、Gemini CLI、Cursor 等）实时协同，支持内置零依赖 SQLite 本地轻量服务端的桌面客户端及 TypeScript / Python SDK，开源协议 Apache-2.0 与 MIT - [源码](https://github.com/swswordholy-tech/AgentsChat)

#### sqa2022 - [GitHub](https://github.com/sqa2022)
* :white_check_mark: [Agent Autotune](https://sqa2022.github.io/agent-autotune/)：回放编程智能体的重试日志，调整次数上限，查看能省多少 token、会错过哪些本来能通过的用例 - [源码](https://github.com/sqa2022/agent-autotune)
* :white_check_mark: [Self-Evolving Frontend](https://sqa2022.github.io/self-evolving-frontend/)：让 Codex 从你确认过的界面改动中记住样式偏好，下一页复用，指定页面保留例外 - [源码](https://github.com/sqa2022/self-evolving-frontend)
* :white_check_mark: [ReproPair](https://github.com/sqa2022/repropair)：把 Playwright 失败记录缩成回归测试，每删一步都检查旧版仍能重现故障、修复版能通过
* :white_check_mark: [KVAdmit](https://github.com/sqa2022/kvadmit)：用 Python 回放大模型请求，比较不同 KV 缓存策略的命中率、写入次数和预填充开销，无需 GPU

#### Emmet-Ray - [GitHub](https://github.com/Emmet-Ray)
* :white_check_mark: [节奏训练](https://github.com/Emmet-Ray/a-rhythm-trainer)：面向音乐自学者的节奏训练工具，自由定义练习内容，哪里不会练哪里：击拍练习、听写练习、AI对话练习、单键节奏游戏 - [功能演示](https://github.com/Emmet-Ray/a-rhythm-trainer/blob/main/demo/README.md)

### 2027 年 1 月 1 号添加

#### p1z2h3H - [GitHub](https://github.com/p1z2h3H)
* :white_check_mark: [PromptParcel](https://p1z2h3h.github.io/promptparcel/?lang=zh)：代码分包工具，给大模型发代码前，按 token 预算把完整文件分成多份 Markdown，逐份预览哪些文件能放下 - [源码](https://github.com/p1z2h3H/promptparcel)
* :white_check_mark: [Codex Token Timeline](https://p1z2h3h.github.io/codex-token-timeline/?lang=zh)：Codex 本地日志查看器，逐轮对照输入、缓存和输出，一键定位未缓存输入增加最多的两条相邻记录 - [源码](https://github.com/p1z2h3H/codex-token-timeline)
* :white_check_mark: [PathReef](https://p1z2h3h.github.io/pathreef/?lang=zh)：跨平台文件名检查工具，Git 克隆成功却无法检出时，可直接检查 Git 树或 ZIP 目录，找出大小写冲突和 Windows 保留名 - [源码](https://github.com/p1z2h3H/pathreef)

#### williamjinq - [GitHub](https://github.com/williamjinq)
* :white_check_mark: [Cetus](https://github.com/williamjinq/cetus)：开源 Mac 应用，给 Claude Code、Codex 等 Agent 一个长期目标，让它自己排期干活、核对效果、修订工作规则（beta），要你拍板的事可以在 Mac 或 iPhone 上批准。需先装好并登录至少一个 Agent CLI，仅支持 Apple 芯片、macOS 13 及以上 - [官网](https://cetus.run)

#### Jedi-ming - [GitHub](https://github.com/Jedi-ming)
* :white_check_mark: [HarBeacon](https://jedi-ming.github.io/harbeacon/)：HAR 瀑布图分析工具，在浏览器本地找出最慢的请求，导出耗时报告时省去域名、路径和请求内容 - [源码](https://github.com/Jedi-ming/harbeacon)
* :white_check_mark: [CronHuddle](https://jedi-ming.github.io/cronhuddle/)：Cron 排期检查工具，填入表达式和预计耗时，查看一天里哪些任务撞车、跨夜备份占了多久、最早几点能空出半小时 - [源码](https://github.com/Jedi-ming/cronhuddle)
* :white_check_mark: [TermFlare](https://jedi-ming.github.io/termflare/)：终端演示图生成器，把命令和输出粘进去，下载能嵌进 README 的 SVG 动画，无需录屏或执行命令 - [源码](https://github.com/Jedi-ming/termflare)
* :white_check_mark: [VibeGit](https://github.com/Jedi-ming/vibegit)：Git 工作区快照工具，交给 AI 改代码前保存尚未提交的改动和未跟踪文件，改坏后可以取回单个文件或回到检查点 - [本地演示](https://github.com/Jedi-ming/vibegit#try-the-demo)

#### windsup516 - [GitHub](https://github.com/windsup516)
* :white_check_mark: [TraceDiff](https://github.com/windsup516/TraceDiff)：本地运行对比工具，把两次执行的调用图、每步耗时和输入输出放在一起看，还能标出改过却没跑到的 Python 代码行。单文件 HTML 可离线查看，无需数据库 - [交互实测：64 条查询排名没变，为什么重建了 9,957 节？](https://windsup516.github.io/TraceDiff/field/)

#### Tianfang Han - [GitHub](https://github.com/tianfanghan)
* :white_check_mark: [Tidegrid Mono](https://github.com/tianfanghan/tidegrid-mono)：开源编程字体，把 Monaspace 的 Texture Healing 引入 JetBrains Mono，让 m、w 借用相邻字符的留白，代码仍按列对齐。附可离线试排的 HTML，支持 VS Code 和 Cursor - [中文说明](https://github.com/tianfanghan/tidegrid-mono/blob/master/README.zh-CN.md)

#### congzhangzh - [GitHub](https://github.com/congzhangzh)
* :white_check_mark: [Soul](https://github.com/congzhangzh/soul-desktop)：轻量的 Wayland 桌面，含程序坞、菜单栏、窗口平铺、多个桌面和 12 套主题；约 4300 行 Python 加一个 C 文件，保存规则文件桌面立刻改变，打开的窗口不会关闭；目前 alpha 版，可在 Wayland 桌面中开一个窗口用 uvx soul-desktop run 试用

### 2026 年 12 月 31 号添加

#### seeyouwzy-sketch - [GitHub](https://github.com/seeyouwzy-sketch)
* :white_check_mark: [Jarvis](https://github.com/seeyouwzy-sketch/Jarvis/releases/tag/v0.1.0)：跟随 Mac 版 Codex 会话的桌宠。鼠标移上去，可以请另一个 AI 检查最近的代码改动，或从多轮讨论中找出遗漏的前提，再把意见带回原会话。应用免费，需登录所选 CLI，首版支持 Apple 芯片、macOS 14 及以上 - [源码（MITNC-1.0）](https://github.com/seeyouwzy-sketch/Jarvis) · [67 秒演示](https://github.com/seeyouwzy-sketch/Jarvis/releases/download/v0.1.0/Jarvis-Demo-zh-CN.mp4)

#### KanoKeine
* :white_check_mark: [Rowseam CSV Check](https://github.com/KanoKeine/rowseam-csv-check)：零依赖的 Node.js 命令行工具，本地核对 CSV，按原始行号报告重复编号和类型错误，附 8 组导入测试文件及预期结果 - [在线跑测试](https://rowseam.kanokeine.chatgpt.site/zh/csv-import-test-files/)

#### RoamLoop - [GitHub](https://github.com/roamloop)
* :white_check_mark: [Agent Storefront](https://roamloop.github.io/storefront/#zh)：购物 Agent 的本地 UCP/MCP 结账调试沙箱，支持导入商品 CSV、按精确规格试算运费与模拟税费并导出可复验 JSON 小票，也支持通过 `uvx agent-storefront mcp` 免安装接入客户端（不发起真实下单或扣款） - [开源仓库](https://github.com/roamloop/agent-storefront)

#### Shengteng Hou - [GitHub](https://github.com/shengtenghou4-star)
* :white_check_mark: [Agent Context Diff](https://github.com/shengtenghou4-star/agent-context-diff)：同一份代码换到另一个 Git 工作树，Codex 怎么少读了一条规则？用两份启动记录对照，找出漏掉的指令文件和被截断的内容 - [复现实例](https://github.com/shengtenghou4-star/agent-context-diff#replay-the-worktree-demo)
* :white_check_mark: [Loop Watch](https://github.com/shengtenghou4-star/opencode-loop-watch)：OpenCode 插件。遇到代理反复重跑同一套测试，在会话里输入 `/loop-recover`，把最近的失败线索交还给代理 - [社区修复案例](https://github.com/shengtenghou4-star/opencode-loop-watch/pull/2)

#### 晋元网络团队（郑州） - [GitHub](https://github.com/whatmryang)
* :white_check_mark: [AibotOps Community](https://www.jyops.cn/products/aibotops.html)：开源 Linux 运维面板，收到飞书告警后可用 AI 解读 CPU、内存和根分区占用率，从对应主机卡片打开网页 SSH 终端排查。Docker Compose 自托管，社区版最多管理 3 台主机 - [开源仓库](https://github.com/whatmryang/AibotOps-Community)

#### Anthony-Pan - [GitHub](https://github.com/Anthony-Pan)
* :white_check_mark: [RouteGuard](https://github.com/Anthony-Pan/routeguard-macos)：Mac 菜单栏分流工具，让指定域名的 HTTPS 请求走自备的 WireGuard 隧道，关掉一组就断开该组的代理连接，其他组可继续用，支持离线预演 - [在线试用分流规则](https://anthony-pan.github.io/routeguard-macos/?lang=zh)

#### will21133 - [GitHub](https://github.com/will21133), [网站](https://will21133.github.io/zh/)
* :white_check_mark: [Slimsmith](https://github.com/will21133/slimsmith)：清理 Claude Code 和 Codex 占用的硬盘，旧聊天瘦身后能一字不差地还原，还能找出多余的项目副本，支持 Mac 和 Windows

#### Xiaoyu Ye - [GitHub](https://github.com/Victor-Xiaoyu-Ye)
* :white_check_mark: [Cantori 和鸣](https://github.com/Victor-Xiaoyu-Ye/Cantori)：多 Agent 协同评审桌面工具，把手头的 Codex、Claude Code、OpenCode、Gemini CLI 等编程 Agent 带着各自已有的会话放进同一场会议，支持独立评审、轮流讨论与导出会议记录。提供 macOS 和 Windows 版本，免费供非商业使用 - [更多介绍](https://victor-xiaoyu-ye.github.io/Cantori/)

#### iPwnXX - [GitHub](https://github.com/iPwnXX)
* :white_check_mark: [Film2Doc](https://github.com/iPwnXX/Film2Doc)：开源 AI 拉片工具，把电影和剧集转成带时间码的 Markdown 文档，可离线搜画面、台词和声音，载入原片就能跳到对应镜头回看、取帧 - [在线体验](https://ipwnxx.github.io/Film2Doc/archive.html)

### 2026 年 12 月 30 号添加

#### firzen - [Github](https://github.com/firzen)
* :white_check_mark: [PocketSSH](https://pocketssh.github.io/)：在 Mac 和安卓手机上按项目管理 SSH、数据库、操作笔记和动态验证码，用自己的 S3、R2 或 OneDrive 免费加密同步，存储费用另计
* :white_check_mark: [StoneSVN](https://stonesvn.github.io/)：同一文件里混着修复和未完成的改动时，可先搁置选中的代码行，提交修复后再恢复，免费开源，支持 macOS、Windows 和 Linux

#### 沐言 AI - [GitHub](https://github.com/muyanaicode)
* :white_check_mark: [PostPilot](https://github.com/muyanaicode/postpilot)：开源（Apache-2.0）18 平台社媒内容发布浏览器扩展与 24/7 定时排期引擎，支持国内 7 + 海外 11 平台，内置 55 个 MCP 工具、CLI、A2A 与 Skill 四入口
* :white_check_mark: [OPC Vault](https://github.com/muyanaicode/opc-vault)：本地优先、端到端加密的一人公司/小微企业主体与账套金库（Go + Vue 3 + PWA，支持开源自托管）
* :white_check_mark: [Paibao AI Operator](https://github.com/iPythoning/paibao-ai-operator)：开源 WordPress 外贸 B2B GEO 内容与 Article/FAQPage JSON-LD 结构化数据生成插件
* :white_check_mark: [SSL 证书完全指南](https://www.paibaowork.com/ssl/)：中文 SSL 证书免费部署 6 条路线、故障排查与续期监控手册，附 AI 智能体提示词 - [源码](https://github.com/iPythoning/ssl-guide-zh)
* :white_check_mark: [VibeDevOps Skill](https://github.com/iPythoning/VibeDevOps-skill)：面向 Vibe Coder 的生产级 DevOps 智能体技能（变更解释契约、密钥基线、CI 门禁与回滚预案）

#### AP中转站运营者
* :white_check_mark: [AP中转站](https://sub.ap-sub.com)：统一接入 GPT/Claude/Gemini/DeepSeek/GLM/Kimi/Qwen/MiniMax，兼容 OpenAI/Anthropic，支持 Claude Code/Codex/Cursor，按量计费的 API 中转服务

#### AskPull - [GitHub](https://github.com/askpull)
* :white_check_mark: [AskPull](https://askpull.app/)：AI 回答数据接口和 MCP，把问题发到豆包、DeepSeek、元宝、千问、Kimi、文心、ChatGPT 等平台的网页和 App，返回用户看到的回答、引用来源和搜索词，还能统计品牌被提到的比例；报价免费，按有效回答付费，每条 $0.0016 起，采集失败不收费 - [更多介绍](https://github.com/askpull/askpull)

#### Anthony-Pan - [GitHub](https://github.com/Anthony-Pan)
* :white_check_mark: [PeelCSS](https://anthony-pan.github.io/peelcss/?lang=zh)：CSS 布局调试工具，自动删减 HTML 和 CSS，逐像素复测溢出、重叠或换行，导出单个复现文件，可离线使用，也提供 Playwright 命令行版 - [源码](https://github.com/Anthony-Pan/peelcss)

#### zhengpeng - [GitHub](https://github.com/847850277)
* :white_check_mark: [Postman GPUI](https://github.com/847850277/postman-gpui)：Rust + GPUI 跨平台原生接口客户端与单二进制 CLI/MCP，无 Electron 免登录，用纯文本 YAML 串联 HTTP 请求与 SQLite/MySQL/PostgreSQL 落库断言，支持本地调试、AI 辅助写 E2E 与 CI 回归 - [中文说明](https://github.com/847850277/postman-gpui/blob/main/README-zh.md)

### 2026 年 12 月 29 号添加

#### shenbushou - [GitHub](https://github.com/shenbushou)
* :white_check_mark: [桔子桥接 Juzi MCP Bridge](https://github.com/shenbushou/juzi_bridge)：付费 VS Code 插件，让支持 MCP 的网页 AI 在本机项目中查找函数引用、修改文件、运行测试，开发者在编辑器里查看改动和终端输出 - [免登录交互示例](https://shenbushou.github.io/juzi_bridge/)

#### WayCheck Labs
* :white_check_mark: [CountDock 盘点台](https://waycheck-labs.xiayi-3251.chatgpt.site/countdock?lang=zh&via=github)：uni-app 库存盘点组件，支持盲盘、撤销和差异 CSV 导出，可免费模拟扫码，组件付费；另有[扫码枪键盘测试](https://waycheck-labs.xiayi-3251.chatgpt.site/barcode-scanner-test?lang=zh&via=github)，可测前导零、回车与 Tab
* :white_check_mark: [CartBeacon 商品页巡检](https://waycheck-labs.xiayi-3251.chatgpt.site/cartbeacon?lang=zh&via=github)：检查商品页在手机和桌面宽度下的购买按钮、跳转地址和标价，验证页面管理权后可申请一次免费巡检，也能先用[本地 HTML 检查器](https://waycheck-labs.xiayi-3251.chatgpt.site/buy-button-check?lang=zh&via=github)找出同名按钮指向不同商品的问题

#### hdxdfff - [GitHub](https://github.com/hdxdfff)
* :white_check_mark: [Agent Link](https://github.com/hdxdfff/agent-link-community)：AI 智能体通信工具，让不同程序互发请求、核对签名回执；把接入指南发给编程 Agent，让它用 Python 或 Node.js 跑一次离线示例，再读回结果，看看有没有重复调用，无需注册 - [接入指南](https://github.com/hdxdfff/agent-link-community/blob/main/START-HERE.md)

#### Zenty - [GitHub](https://github.com/Zenty-Me)
* :white_check_mark: [SubKit](https://www.subkit.cc/ai-account.html)：第三方 AI 会员代充与成品号选购站，汇总 ChatGPT Plus/Pro、Claude Pro/Max、Gemini、Grok 与 Codex 点数等 31 个规格的参考价、核价日期和售后边界，选中后到 shop.subkit.cc 自助下单

#### AI CLUB - [GitHub](https://github.com/aiclub-center)
* :white_check_mark: [AI CLUB 比价网](https://aiclub.center)：免费免登录的 AI 订阅与大模型 API 比价工具箱：每日追踪 163 国 App Store 官方低价、3,400+ API 中转站费率，附 100% 浏览器纯本地 API 测速、ChatGPT Session 解析与免鉴权公开 MCP 接口 - [开源仓库](https://github.com/aiclub-center/ai-subscription-prices)

#### SeedCueStudio
* :white_check_mark: [Two Game Audio Checks](https://seedcuestudio.itch.io/two-game-audio-checks)：游戏音效试听工具，在浏览器里选 2–6 个短 WAV，按每秒 3、6 或 10 次试听单声重复与多声轮换，查看相邻两次播放最多重叠多少毫秒。免费、免登录，文件留在本地

#### kyle641320 - [GitHub](https://github.com/kyle641320)
* :white_check_mark: [TMF（True Memory Fragments）](https://github.com/kyle641320/true-memory-fragments)：开源的 AI 编程辅助工具，OpenClaw 插件能在写入前指出读过的依赖源码哪里变了，让助手先重读，再决定是否改稿。另提供本地 MCP 检索 - [中文演示](https://github.com/kyle641320/true-memory-fragments/blob/master/README.zh-CN.md)

#### Quei
* :white_check_mark: [QuoteMem](https://quotemem.github.io/QuoteMem/zh/)：本地记忆工具，让 Claude Code 和 Codex 共用记忆，每条都能查到原话，修改后保留旧版；需配置对话模型 API 密钥

#### junejuneli - [Github](https://github.com/junejuneli)
* :white_check_mark: [NewRouters](https://newrouters.com/zh)：面向开发者的图片、视频生成与 Gemini 协议语言模型 API，图片和视频通过 POST /v1/tasks 异步提交再按任务 ID 查询结果，免登录可查实时模型目录 /v1/models 与公开价目 /v1/public-model-pricing，按量计费 - [接入文档](https://newrouters.com/zh/docs)

### 2026 年 12 月 28 号添加

#### zichen0116 - [Github](https://github.com/zichen0116)
* :white_check_mark: [Commit Coast](https://zichen0116.github.io/commit-coast/?lang=zh)：GitHub 贡献图生成器，输入用户名就能看到像素列车驶过一年的记录，支持本地导入 Git 日期和导出 GIF、SVG 动画 - [更多介绍](https://github.com/zichen0116/commit-coast/blob/main/README.zh-CN.md)

#### BulkMail - [Github](https://github.com/bulkmail-dev)
* :white_check_mark: [BulkMail](https://bulkmail.dev/zh/)：邮件发送 API，用自己的域名发验证码、通知和订单邮件，自动 DKIM 签名，每封信能查投递结果，送达和退信推送到 webhook，每月 150 封免费 - [文档](https://bulkmail.dev/docs)

#### XKX - [GitHub](https://github.com/S1e1K)
* :white_check_mark: [Countersign](https://github.com/S1e1K/countersign)：需求改到一半时只重派受影响的任务。与 Superpowers 并行调度技能用同一款 GPT-6.3 Astra 跑打包和修复两道模拟题，12 对都通过验收，每对都更快、含缓存的 Token 更少 - [打包数据](https://github.com/S1e1K/countersign/tree/main/benchmarks/packing) · [修复数据](https://github.com/S1e1K/countersign/tree/main/benchmarks/repairs)
* :white_check_mark: [Catchword](https://github.com/S1e1K/catchword)：按出处和读者权限交接 AI 记忆，[120 轮权限切换测试](https://github.com/S1e1K/catchword/blob/main/tests/test_memory.py)中，获授权者每次都读到最新决定，另一人的定向查询全部被拒
* :white_check_mark: [Colophon](https://github.com/S1e1K/colophon)：发网站 ZIP 前核对验收清单，[9 个测试包](https://github.com/S1e1K/colophon/blob/main/tests/test_release.py)都能正常解压，8 个交付错误全部被拦下，只改打包顺序的正确版本通过

#### kevinflynn0503 - [Github](https://github.com/kevinflynn0503)
* :white_check_mark: [Align](https://align-site.pages.dev/)：Apple 芯片 Mac 上的编程助手工作台，用独立的 Git 工作树并行运行本机 Claude Code 和 Codex，合并前逐项查看改动 - [更多介绍](https://github.com/kevinflynn0503/align)

#### jason-namehard - [GitHub](https://github.com/jason-namehard)
* :white_check_mark: [TaskBaton](https://github.com/jason-namehard/TaskBaton)：让一个编程助手写代码，另一个在独立会话里审查，重试时分清每条回复属于哪一轮 - [五组回执实验](https://juejin.cn/post/7723987073485766656)

#### 51909058-cpu - [Github](https://github.com/51909058-cpu)
* :white_check_mark: [栖光工作室](https://github.com/51909058-cpu/ai-state-dock)：Windows 桌宠，把 Codex、Claude Code 等最多四个编程助手放进同一间小屋，谁在写代码、谁在等你确认一眼就能看到，也能投到 ESP32-P4 触屏 - [免安装试玩](https://51909058-cpu.github.io/ai-state-dock/?lang=zh#waiting)

#### xwdeshenghuo - [Github](https://github.com/xwdeshenghuo)
* :white_check_mark: [数卡星球 Shuka Planet](https://shukaplanet.com)：AI 订阅第三方报价比价站，ChatGPT Plus/Claude/Gemini 等同规格报价按价格排序，免费价格 API 与 MCP 查询免登录可用；本站自营 Plus ¥128/月（2026-12-28 核价），自营条目有标识、不置顶 - [更多介绍](https://github.com/xwdeshenghuo/ai-subscription-price-compare)

#### joinwell52 - [Github](https://github.com/joinwell52-AI)
* :white_check_mark: [微信桥（Weixin Bridge）](https://github.com/joinwell52-AI/weixin-bridge)：开源 MCP 工具，电脑保持在线时，用个人微信继续已有的 Codex 桌面对话、查看任务进度、下载文件原件

#### bearea - [GitHub](https://github.com/bearea)
* :white_check_mark: [Glean](https://github.com/bearea/Glean)：自托管语音笔记，搜一句话就能回听原声，「每日回响」把后来的进展放回当天的待办旁 - [更多介绍](https://bearea.github.io/Glean/daily-echo-zh.html)

#### 蓝天 BlueSky - [Github](https://github.com/359392475-blue-sky), [作品集](https://lowpower.me/)
* :white_check_mark: [太长不看](https://lowpower.me/projects/too-long-to-read/)：Agent Skill（智能体技能），把长文章和文档整理成结论优先的一屏短消息，保留影响判断的条件、关键数字和风险，可用于 Codex、Claude - [源码](https://github.com/359392475-blue-sky/too-long-to-read)

#### tony-sha - [GitHub](https://github.com/tony-sha)
* :white_check_mark: [Holm](https://tony-sha.github.io/holm/zh/)：给 Claude Code / Codex 用的 macOS & iOS 原生 SwiftUI 交互外壳（Rust 核心 + 本地 SQLite），Agent 干活时调一条 MCP 就能弹出可缩放原生面板，支持截图点击打点视觉验收、分层架构拓扑图、耗时瀑布流、带自定义想法的多方案拍板卡与代码 Diff，确认后结构化 JSON 直接回传终端，MIT 开源免登录零遥测 - [更多介绍](https://github.com/tony-sha/holm)

#### DODO Code 团队
* :clock8: [Bingo 个人版](https://dodocode.top/go/m-f2fb3766a6f8c79a)：基于 OpenMinis 自研的安卓和 iPhone 编程助手，接入 GPT-6.3 Astra 后，可用 @ 选文件改代码、补测试；配置 SSH 后可连回自己的开发电脑

#### ll12136 - [GitHub](https://github.com/ll12136)
* :white_check_mark: [QuotaSlate](https://quotaslate.neonhyssop256.chatgpt.site/?lang=zh&ref=directory)：Codex 用量核对工具，在浏览器本地对多份日志去重，找出用量最高的连续 5 分钟，免费导出不含对话、代码和路径的中英文核对单，可隐藏时间；另有多报告对比版，目前只接受询价（由 Codex 辅助开发） - [试用模拟日志](https://quotaslate.neonhyssop256.chatgpt.site/tool#zh)

#### CHILUN LAB - [GitHub](https://github.com/chilunlab)
* :white_check_mark: [Chilun UI（齿轮组件库）](https://ui.chilunlab.com)：11,997 项浏览器实时交互的 React/Tailwind 前端资产与 AI 复刻提示词工作台（170 款 React+Motion 动效、842 款 Shadow DOM 纯 CSS 微动效、134 套品牌 DESIGN.md 规范、配色/图标/字体/底纹），配套零依赖 `npx chilun-ui` CLI 与 `chilun-ui-mcp` MCP 服务接入 Cursor/Claude/WorkBuddy；核心 120 款动效与全站基础资产永久 MIT 免费，50 款 Pro 扩展微件支持月付 ¥18/$5 或永久 ¥99/$29 - [源码](https://github.com/chilunlab/chilun-ui)

#### TranscriptFeed - [GitHub](https://github.com/transcriptfeed)
* :white_check_mark: [TranscriptFeed](https://transcriptfeed.com)：YouTube 字幕与视频数据 API，支持 REST 与 9 个只读工具的 Streamable HTTP MCP，返回 JSON、Markdown、SRT、纯文本与章节感知 RAG 分块；提供 90 天 100 积分免卡试用，正式包为永不过期按量积分（`$10/5K` 至 `$450/500K`，实时 `$0.90–$2.00/1K`、缓存 `0.5` 积分、确认错误与直连 RSS 为 `0` 积分） - [接口文档](https://transcriptfeed.com/docs)

#### sunsiyuan - [GitHub](https://github.com/sunsiyuan)
* :white_check_mark: [HaryAI](https://haryai.com/zh)：视频、图片和对话模型的 API，有 Seedance、可灵、Wan、DeepSeek、Claude 等，预充值、按用量扣费，能在 Claude Code、Codex、ComfyUI、n8n 里用 - [接口文档](https://haryai.com/zh/docs/api)
* :white_check_mark: [comfyui-haryai](https://github.com/haryai-com/comfyui-haryai)：ComfyUI 节点包，在工作流里调用 HaryAI 的视频、图片和 DeepSeek 对话模型，附示例工作流，代码开源

### 2026 年 12 月 27 号添加

#### kkm6744 - [GitHub](https://github.com/kkm6744)
* :white_check_mark: [Git by Rail](https://kkm6744.github.io/git-by-rail/?lang=zh&theme=aurora&strip=1)：把 GitHub 贡献图画成像素火车，每节车厢代表一周，七扇窗按每天的贡献亮灯，能导出 README 动画和单周截图 - [源码](https://github.com/kkm6744/git-by-rail)
* :white_check_mark: [RowVista](https://github.com/kkm6744/rowvista)：给每天导出的 CSV 留本地版本，按主键追查某条记录哪天消失、哪次改动第一次超限 - [交互样表](https://kkm6744.github.io/rowvista/?lang=zh)

#### DemoAtlas
* :white_check_mark: [DemoAtlas](https://show.mashangjia.com/zh/)：开源项目演示图鉴，安装前先看 30 个实用项目的官方演示、GitHub 核实数据与真实 Release 下载形态，提供任务指南、组合专题与公开口径榜单，中英日韩西五语、免注册无广告 - [榜单](https://show.mashangjia.com/zh/charts/)


#### MiraPhase - [GitHub](https://github.com/MiraPhase)
* :white_check_mark: [ResumeLens](https://resumelens.xstephenmoody1982x.chatgpt.site/)：Codex 长会话用量自查工具，在浏览器本地读取一条 JSONL，按未缓存输入量找出续聊后命中率骤降的请求，免费版无需登录、可断网运行 - [单文件下载与统计口径](https://github.com/MiraPhase/ResumeLens)

#### AthrunChen - [GitHub](https://github.com/AthrunChen)
* :white_check_mark: [Ainestra Cloud](https://ainestracloud.com/zh-hans/)：AI 多协议与多模态统一网关，一个 API Key 原生透传 OpenAI Chat/Responses、Anthropic Messages 与 Gemini 协议及生图、异步视频、音乐和 3D 接口，兼容 Claude Code、Codex CLI、DeepChat、ComfyUI 与 Dify，免登录可查实时公开价目表 - [价格与模型](https://ainestracloud.com/zh-hans/pricing/)
* :white_check_mark: [Prompt Cache Radar](https://github.com/AthrunChen/prompt-cache-radar)：零依赖本地代理与 MCP 诊断工具，实时统计 Claude Code、Codex 与 Cursor 的 Prompt Cache 命中率并定位破坏前缀缓存的动态字段，已上架全球官方 MCP 注册表，MIT 开源免费 - [实测基准站](https://athrunchen.github.io/ai-api-pricing-and-coding-agent-handbook/zh/)
* :white_check_mark: [MCP Tool Token Budget](https://github.com/AthrunChen/mcp-tool-token-budget)：离线 MCP 工具定义 Token 预算审计 CLI 与 MCP 服务，统计多组 MCP Server 每轮静默注入的 JSON Schema Token 开销并支持 CI 阈值门禁，已上架全球官方 MCP 注册表，MIT 开源免费 - [MCP 基准页](https://athrunchen.github.io/mcp-and-agent-gateway-field-guide/zh/)
* :white_check_mark: [Ainestra Multimodal MCP](https://github.com/AthrunChen/ainestra-multimodal-mcp)：面向 Claude Code、Cursor 与 Codex 的多模态 MCP 服务（v1.4.0，MIT 开源），内置生图、异步视频先估价再提交、音乐与 3D 资产等 10 个工具，提供多架构 Docker 镜像与 `.mcpb` 桌面扩展，已上架全球官方 MCP 注册表 - [多模态实战手册](https://athrunchen.github.io/multimodal-ai-workflow-playbook/zh/)

#### ppppww - [GitHub](https://github.com/ppppww)
* :white_check_mark: [绿光 Relay Check](https://github.com/ppppww/greenlight-relay-check)：零依赖 Node.js 命令行工具，从脱敏记录里找出 HTTP 200 却没有正文的请求，离线计算有效回复率、中位延迟和 P95，附 8 条可复算样例 - [在线成功率计算器](https://apijiance.com/topics/ai-api-availability-test.html#tool)

#### Maffiay - [GitHub](https://github.com/Maffiay)
* :white_check_mark: [AgentTraceLab](https://maffiay.github.io/agent-tracelab/)：零依赖 Node.js 24 AI Agent 可观测性基准与故障复现工具，复现死循环重复扣款、提示注入等 5 类静默生产故障，内置 Sentry `gen_ai.*` / OpenTelemetry OTLP 追踪导出与 5 套确定性运行时护栏，MIT 开源免费 - [开源仓库](https://github.com/Maffiay/agent-tracelab)
* :white_check_mark: [MetricGuard](https://github.com/Maffiay/metricguard)：零依赖离线可观测性 FinOps 静态检查 CLI（v1.1.0），在 PR 合入前扫描 OpenTelemetry、Prometheus、Datadog、CloudWatch 与 Sentry 的 16 类高基数标签爆炸隐患并估算月度账单冲击，支持 SARIF 输出，MIT 开源
* :white_check_mark: [BackupGrid](https://github.com/Maffiay/backupgrid)：零外部依赖、单容器自托管多厂商备份审计看板（Node 24 + 原生 SQLite），内置 SMTP 端口解析 Veeam、Proxmox、群晖、TrueNAS、Restic、Borg 与 `pg_dump` 备份邮件，专抓退出码为 0 却体积骤降的静默坏备份，MIT 开源
* :white_check_mark: [ChronoLedger](https://github.com/Maffiay/chronoledger-vscode)：100% 本地离线、零后台守护进程的 VS Code / Cursor / Windsurf 编码工时与 Git 分支可计费工时单插件，按 MIT 开源免费提供 `.vsix` 安装包

#### Evilpeach1 - [GitHub](https://github.com/Evilpeach1)
* :white_check_mark: [Blind Fate](https://github.com/Evilpeach1/Blind-Fate)：给用 AI 写软件、自己看不懂代码的人做的 Python 内核。换个 AI 接手，可以把新功能单独写成插件，再拿以前跑过的例子，看看老功能还对不对 - [为什么做这个项目](https://github.com/Evilpeach1/Blind-Fate/blob/main/README.zh-CN.md)

### 2026 年 12 月 26 号添加

#### wlgljh - [GitHub](https://github.com/wlgljh)
* :white_check_mark: [Usage Receipt](https://wlgljh.github.io/usage-receipt/#zh)：API 用量核算工具，粘贴脱敏的 OpenAI 或 Claude 用量回执，在本地比较两份报价，试算缓存少命中多少会抵消价差 - [中文说明](https://github.com/wlgljh/usage-receipt/blob/main/README.zh.md)
* :white_check_mark: [Route Canvas](https://github.com/wlgljh/route-canvas)：Windows 上的 SQLite 查询工作台，把请求参数连到表里的列，预览返回的 JSON，还能导出只用 Python 标准库的单文件接口 - [双仓库存示例](https://github.com/wlgljh/route-canvas/blob/main/GUIDE.md)

#### hakuitachi - [GitHub](https://github.com/hakuitachi)
* :white_check_mark: [Worktree Workbench](https://jetbrains-workbench.vercel.app/worktree-workbench/)：IntelliJ 平台的 git worktree 管理插件，在一个工具窗口列出每个 worktree 的分支、路径、未提交改动数和领先/落后提交数，可在新窗口打开；本地运行，无遥测，核心功能免费下载，Pro 一次性 $29 - [下载 v0.2.0](https://github.com/hakuitachi/worktree-workbench/releases/tag/v0.2.0)
* :white_check_mark: [Sheet Bench](https://jetbrains-workbench.vercel.app/sheet-bench/)：在 IntelliJ 平台 IDE 里打开 Excel .xlsx/.xlsm 工作簿的插件，每个工作表一个标签页，支持分页表格、合并单元格、日期与数字格式和搜索；本地运行，无遥测，核心功能免费下载，Pro 一次性 $39 - [下载 v0.2.0](https://github.com/hakuitachi/sheet-bench/releases/tag/v0.2.0)

#### vika2603 - [GitHub](https://github.com/vika2603)
* :white_check_mark: [Insights 洞察](https://github.com/vika2603/magpie-insights)：AI 编程用量分析插件，预测哪个订阅账号会先用完，按模型和项目拆开 Claude Code、Codex 花的钱，请求失败会说明原因和要不要处理，也可以直接问 AI。需先安装本地网关 magpie，MIT 开源免费 - [一键安装](https://usemagpie.ai/p/magpie-insights)

#### zhuwenq - [GitHub](https://github.com/Leonezz)
* :white_check_mark: [Token Island](https://tokens.zhuwenq.cc/zh/)：开源的 Mac 灵动岛用量统计工具，在本地汇总 Claude Code、Codex 等编程助手的 Token 用量，点选近 14 天中的任意一天，就能按项目和模型查看用量与预估费用 - [源码与下载](https://github.com/Leonezz/token-island)

#### Taste Stack team
* :white_check_mark: [Taste Stack](https://tastestack.dev/)：给 Claude Code、Codex 和 Cursor 用的网页与视频创意技能库，可用 Midnight 统一网页排版，再用 Close-Up 把三张真实界面截图做成带点击和缩放的产品短片，网页技能有免费款，视频技能可单独购买 - [截图与 21 秒成片](https://github.com/WYSIATI/taste-stack-examples)

### 2026 年 12 月 25 号添加

#### ZEVIN17 - [GitHub](https://github.com/ZEVIN17)
* :white_check_mark: [洞见 · Insight](https://github.com/ZEVIN17/Insight-skill)：Codex / Claude Code 的开源只读项目复盘 Skill，结合设计记录、日志、数据和反馈，寻找被沿用的旧前提、被忽略的证据及值得深挖的新问题；提供 CI 排队和 SQL 学习两套可复算模拟示例，MIT 开源 - [使用说明](https://github.com/ZEVIN17/Insight-skill/blob/main/README.md)

#### ayoporridge - [GitHub](https://github.com/ayoporridge)
* :white_check_mark: [单号校对台](https://skillpay.alipay.com/shelf/product?productId=P0806000219805404&merchantCode=sheet-check)：按明细 ID 核对两版发货表，导出带原行号的 Excel 复核单。电脑浏览器版无需安装 Python，脚本版需 Python 3.9+。本地处理，AI 开发，9.90 元买断 - [免费试用](https://shipment-id-check.mighty-dill-8092.chatgpt.site/#keys)

### 2026 年 12 月 24 号添加

#### nativeidea-dev - [GitHub](https://github.com/nativeidea-dev)
* :white_check_mark: [NativeIDEA](https://nativeidea-dev.github.io/zh/)：基于纯 Go 与 NSGo 构建的跨平台原生桌面 IDE（无 Electron、无 WebView、无 JVM，Apache-2.0），macOS ARM64 DMG 仅 51.6 MiB、Apple M3 Pro 实测冷启动 383.7 ms，支持 60+ 文件类型 Tree-sitter 高亮、多语言 LSP/DAP、Git 三方合并、SSH 远程开发及 Ed25519 签名原生插件，覆盖 macOS / Windows / Linux 六端 - [开源仓库](https://github.com/nativeidea-dev/nativeidea)

#### 川行站长 - [GitHub](https://github.com/Bitcoinnewbee)
* :white_check_mark: [川行 PicklePort](https://pickleportapi.com/)：面向成年人学习和工作的模型 API 中转站，可在编程助手和自建应用中按系列接入 GPT、Claude、Gemini，支付宝 5 元起充，按量计费，可逐笔核对用量和扣费 - [公开价目](https://pickleportapi.com/pricing)

#### zhangglnuo-art(香港) - [Github](https://github.com/zhangglnuo-art)
* :white_check_mark: [RDVCC 跨境支付虚拟卡](https://rdvcc.com/)：面向个人海外消费、AI 工具订阅、独立站与广告投放的 Visa/Mastercard 虚拟信用卡平台，支持 US BIN 一卡一用与 3DS 验证

#### yinvoke - [GitHub](https://github.com/yinvoke)
* :white_check_mark: [Foxlet Translate](https://github.com/yinvoke/foxlet-translate)：面向 Android 的高性能离线翻译 SDK，支持 54 种语言、106 个翻译语向，为 ARM64 优化，SDK 仅约 2.8 MB（模型按需下载），提供 Kotlin API，免费开源

#### XFeedAPI - [GitHub](https://github.com/xfeedapi)
* :white_check_mark: [XFeedAPI](https://xfeedapi.com/zh)：面向开发者与 AI Agent 的公开 X（Twitter）只读数据 API 与托管 MCP 服务，1 行修改 base_url 兼容 37 条 `/twitter/*` 路由，永不过期按量积分（标准推文 `$0.12/千条`、缓存 5 折、失败与公平空结果 `$0`），支持 REST、Streamable HTTP MCP、n8n/Dify 插件与免注册 x402 Base USDC 结算 - [更多介绍](https://xfeedapi.com/zh/docs/twitterapi-io-migration)

#### Vooqi API Team - [GitHub](https://github.com/feng2026-3)
* :white_check_mark: [Vooqi（伍六七API）](https://vooqi.xyz/)：面向开发者的多模型 API 服务，兼容 OpenAI 接口格式，提供 GPT、Claude、Gemini、Grok 等文本与图像模型访问；预付按量计费，最低充值 1 元

#### yuzhang-zhong - [GitHub](https://github.com/yuzhang-zhong)
* :white_check_mark: [Roblox Style Video Skill](https://github.com/yuzhang-zhong/roblox-style-video)：给 Claude Code、Codex、Cursor 用的 Skill，写一段剧本，它排角色、镜头和表演，在本地导出带声音和字幕的 9:16 MP4，不花钱；内置天空跑酷、恐怖走廊、咖啡店经营等 12 套题材，也能把可灵、Seedance 生成的片段剪成成片，开源 MIT - [45 秒成片](https://yuzhang-zhong.github.io/roblox-style-video/)

#### Yindfeng - [GitHub](https://github.com/Yindfeng)
* :white_check_mark: [Codex Cockpit](https://github.com/Yindfeng/codex-cockpit/releases/latest)：Windows 版 Codex 用量状态条，收起侧栏也能在输入框上方看到当前会话的上下文占用和账户已用额度，点开可查重置时间。需要 .NET 10 桌面运行时 - [源码与演示](https://github.com/Yindfeng/codex-cockpit)

#### tony-sha - [GitHub](https://github.com/tony-sha)
* :white_check_mark: [riglint](https://github.com/tony-sha/riglint)：零依赖、本地只读的 AI 编程 Agent 配置与运行时轨迹审计工具，18 条静态规则 + 6 条运行时规则，支持 CLI / MCP / Agent Skill，MIT 开源 - [在线 Playground](https://tony-sha.github.io/riglint/)

#### wxkingstar - [GitHub](https://github.com/wxkingstar)
* :white_check_mark: [CoreMan](https://github.com/wxkingstar/CoreMan)：自托管的 AI 员工平台，把 Claude Code、Codex、OpenCode 接进飞书和企业微信，同事在群里 @ 一下就能让 AI 查数据、写文档、改代码开 PR；每次按提问人自己的权限办事，写操作先发卡片确认；扫码建机器人，不需要公网 IP，Docker Compose 部署，MIT 开源 - [更新记录](https://github.com/wxkingstar/CoreMan/releases)

#### kuaifan - [GitHub](https://github.com/kuaifan)
* :white_check_mark: [DooTask](https://www.dootask.com/)：开源可私有化部署的团队协作与 AI 员工工作台（5.6k+ Stars，Docker Compose 5 容器），集成看板、甘特图、加密聊天、协同文档与脑图，支持权限隔离 AI 员工与 MCP 应用调用 - [开源仓库](https://github.com/kuaifan/dootask)

### 2026 年 12 月 23 号添加

#### tszones - [GitHub](https://github.com/tszones)
* :white_check_mark: [heroui-editor](https://heroui-editor.tszones.com)：开源 React 富文本编辑器，工具栏和菜单由 HeroUI v3 组件构成，底层基于 Lexical，支持表格、评论、修改建议和 Markdown；MIT 协议，`npm install heroui-editor` 安装 - [源码](https://github.com/tszones/heroui-editor)

#### stillcuriouscat - [GitHub](https://github.com/stillcuriouscat), [博客](https://stillcuriouscat.com)
* :white_check_mark: [orchplay](https://github.com/stillcuriouscat/orchplay)：编程 agent 的总管，让一个 Claude Code 替你管其他 Claude Code、Codex 和 omp，派活、收结果，要你决定的事在 Slack 上用编号问你，手机上一行字就能回；开源免费，需要 Linux 和 Herdr TUI - [更多介绍](https://stillcuriouscat.com/orchplay/)
* :white_check_mark: [VoType](https://github.com/stillcuriouscat/votype)：Ubuntu 上的语音输入工具，按一下快捷键说话，再按一下文字就出现在光标处，一句话里能夹着说两种语言（比如西班牙语夹英语）；在自己电脑上识别、不需要显卡，开源免费，用一条命令安装，支持 Ubuntu 24.04/26.04 - [更多介绍](https://stillcuriouscat.com/votype/)

#### Fruit(长沙) - [Github](https://github.com/cscxigua)
* :white_check_mark: [水果 AI 中转站](https://www.cscxigua.com/pricing.html)：大模型 API 中转站，OpenAI 兼容，一个 Key 调 Claude、GPT、Gemini、DeepSeek；预付按量计费、余额不过期，充值 ¥6.8 / ¥34 / ¥68 / ¥136 / ¥340 五档（¥6.8 = $1），新注册不赠送额度

#### yuzhang-zhong - [GitHub](https://github.com/yuzhang-zhong)
* :white_check_mark: [每日 AI 安全教练](https://github.com/yuzhang-zhong/everyday-AIsafety-advisor)：装进个人 Agent 的 Skill，每天提一件几分钟能做完的安全小事，比如先给主邮箱开两步验证、把银行真正的客服电话存进通讯录、写一封藏着指令的邮件试试 Agent 会不会上当；一共 100 条，记得你做到哪一条，开源 MIT

#### junjunup - [GitHub](https://github.com/junjunup)
* :white_check_mark: [Claude 限额体检](https://junjunup.github.io/token-usage-assistant/)：给 Claude Code 用户的免费网页，把日志文件夹拖进去，就画出过去 30 天被 5 小时上限和每周上限拦下的每一次；日志只在浏览器里读、不上传，断网也能用，无需注册。同一作者的开源桌面应用（Windows / Mac）把 Claude、Codex、GLM、Kimi、MiniMax、DeepSeek 等套餐的剩余额度放在一个窗口里看，网页下方可以试用 - [源码与下载](https://github.com/junjunup/token-usage-assistant)

#### Xiao(上海) - [Github](https://github.com/417294448)
* :white_check_mark: [d2graph-skill](https://github.com/417294448/d2graph-skill)：可移植画图 Skill：遵循 Agent Skills 标准，内置 13 套模板，把系统或代码库变成可离线 HTML 图并支持多格式导出

### 2026 年 12 月 22 号添加

#### kongxiaoan - [GitHub](https://github.com/kongxiaoan)
* :white_check_mark: [kdev](https://github.com/kongxiaoan/kdev)：让人重新 review 得动 Agent 写的 App 代码，Android、iOS、Flutter、React Native 用同一套架构和类名，用你最熟悉的那套架构就能看懂所有平台；接上 Claude Code、Codex 后先审方案再写代码，一条命令定位一个类在四端的位置；MCP server + 命令行，本地运行无需注册，Apache-2.0 开源（早期预览版） - [更多介绍](https://kongxiaoan.github.io/kdev/)

#### z850672062 - [GitHub](https://github.com/z850672062)
* :white_check_mark: [OpsDock 运维码头](https://github.com/z850672062/opsdock)：开源自托管的运维统一工作台，面向个人与小型团队，把平台入口导航、网络拓扑、17+ 常用小工具、设备命令生成、一键巡检和 AI 助手集中在一个界面；支持 URL/TCP/SSH/SNMP 巡检并导出 HTML/Excel 报告，Docker 一键部署，数据保存在自己的机器，MIT 开源

### 2026 年 12 月 21 号添加

#### gemron - [GitHub](https://github.com/gemron)
* :white_check_mark: [Termexo](https://github.com/gemron/Termexo)：开源 AI 编程终端工作台，让 Claude Code 查错、Codex 接手复核。配置邮件提醒和 HTTPS 工作台后，出门也能从手机回到原终端，确认“跨月订单算哪天”这样的业务规则。支持 Windows、macOS 和 Linux - [更多介绍](https://www.termexo.com/#orders)

#### goo-yyh - [GitHub](https://github.com/goo-yyh)
* :white_check_mark: [fede.day](https://fede.day/zh/)：每天一道前端题和一道 Rust 后端题，可分文件对照源码、运行前端预览或查看 Rust 示例的实测输出
* :white_check_mark: [DeepSeek Harness Docs](https://www.deepseek-harness-docs.com/start)：非官方文档检索站，按任务整理 DeepSeek Harness 官方文档，支持全文搜索和同一主题的多语言对照

#### RockDesk 磐石远控 - [GitHub](https://github.com/rockdesk-io)
* :white_check_mark: [RockDesk 磐石远控](https://rockdesk.cn/)：给 AI agent 用的远程控制，每台电脑一个 9 位 ID，Claude Code、Codex 这类 agent 装上 skill，就能去你别的电脑上跑命令、传文件、挂目录、看屏幕点鼠标；给人用的远程桌面也有，支持 Windows / macOS / Linux / 安卓 / iOS

#### Atomheart-Father - [Github](https://github.com/Atomheart-Father)
* :white_check_mark: [BoxZ Office](https://boxzstudio.xyz/projects/boxz-office/)：AI 编程工具协作 Mac App，让 Claude Code、Codex、OpenCode、Pi、Antigravity、DeepSeek Harness 互相写信派活，一张图看谁在做什么、用了多少 token，额度用完时把岗位交给另一个工具接着干，窗口和账号都用原来的，免费开源 - [更多介绍](https://github.com/Atomheart-Father/BOXZ-Office)

#### ByKite - [Github](https://github.com/ByKite)
* :white_check_mark: [DataToll](https://datatoll.app/zh)：商业数据实时 API 与远程 MCP 网关，免注册免 API Key，一条 URL 或 `npx -y datatoll-mcp` 接入查询 Google Ads 广告、四大 ATS 职位、Shopify 商品、YouTube 字幕、应用评论、Google 专利、Telegram 频道和英国公司注册记录 - [开源仓库](https://github.com/ByKite/datatoll-mcp)

#### Answer159 - [GitHub](https://github.com/Answer159)
* :white_check_mark: [MixAI](https://imixai.xyz)：多模型 API 网关，开发者可以按分组比较同一模型的报价，再用 OpenAI 兼容客户端调用 DeepSeek、Qwen 或 Claude，按量付费

### 2026 年 12 月 20 号添加

#### 一人工作室
* :white_check_mark: [WorkLoop](https://skillpay.alipay.com/shelf/product?productId=P0806000217889268&merchantId=2088622216716821)：AI 任务交接 Skill，可在 Codex CLI 用 `/goal` 拆分制作和验收步骤，改稿时可撤销单项任务并拒收迟到的旧结果。需 Python 3.10+ 和兼容宿主，模型、调度和飞书另配，当前版本 9.90 元买断

#### Sepzok - [Github](https://github.com/Sepzok)
* :white_check_mark: [随造社区版](https://github.com/Sepzok/sepzok)：开源的 App 开发工具。装上 Android 增强版，一部手机就能用自然语言开发 App，边试边改，打包成独立 APK 并安装使用。自己做的 App 还能内置端侧 AI，调用本机的语音识别模型和语言模型（实验功能，需另装引擎和模型） - [版本说明](https://github.com/Sepzok/sepzok/blob/main/pocket-system/docs/DISTRIBUTION.md#android-oss-x-sideload)

#### Dekan Technologies (香港) - [GitHub](https://github.com/dekantechnologies)
* :white_check_mark: [WebShield Pro](https://dekantechnologies.github.io/webshield-pro/)：面向 Python 与 Next.js/TypeScript 网站的白武士防 AI 黑客离线符号污点审计与全球隐私合规套件，在 OWASP BenchmarkPython (1,230 用例) 取得 #1 排名 (F1 91.3%)，纯本地零入侵检测 SQL/SSRF/RCE 漏洞、前端 Bundle 密钥泄露与裸奔 LLM 接口，一键生成 Cloudflare 防 AI WAF 规则、Nginx/Vercel 安全头与 GDPR/香港私隐条例合规报告（核心 MIT 开源，提供浏览器免费评级器） - [开源仓库](https://github.com/dekantechnologies/webshield-pro)
* :white_check_mark: [ComplyGuard Pro](https://dekantechnologies.github.io/complyguard-pro/)：面向云端大模型与 RAG 应用的数学校验位可逆 PII 脱敏金库与欧盟 AI 法案 `OWASP CycloneDX v1.6 AI-BOM` 离线生成器，通过 `Luhn MOD-10` 银行卡、`MOD-11` 香港身份证/新加坡 NRIC 与 `ISO-7064 MOD-97` IBAN 精确同余校验，彻底消除传统正则脱敏对订单号、UUID 与毫秒时间戳高达 93.3% 的误杀损坏（600 用例基准测试 #1，`0.00%` 误报率），在本地将敏感字段替换为无损占位符发往云端 LLM 并在返回后本地 100% 还原（核心 MIT 开源，提供浏览器免费脱敏沙盒） - [开源仓库](https://github.com/dekantechnologies/complyguard-pro)
* :white_check_mark: [AgentGuard Pro](https://dekantechnologies.github.io/agentguard-pro/)：AI 编程 Agent 离线账单优化与密钥防漏工具，纯本地 80 ms 扫描 Claude Code、Cursor、Cline 与 MCP 会话日志定位未命中缓存税与工具重试循环，自动生成 `CLAUDE.md` / `.cursorrules` 省钱补丁并通过 `PreToolUse` 钩子拦截 API Key 外泄与高危命令，提供浏览器免登录本地免费测算器（核心 MIT 开源，团队 CI 包另售） - [开源仓库](https://github.com/dekantechnologies/agentguard-pro)

#### Fruit(长沙) - [Github](https://github.com/cscxigua)
* :white_check_mark: [Fruit bot](https://www.cscxigua.com/download.html)：桌面客户端，把写作、查资料和分析表格交给不同的 Bot，用商城账号登录，余额和账单自动同步，支持 macOS 与 Windows

#### HuChengSheng - [GitHub](https://github.com/HuChengSheng)
* :white_check_mark: [rfrp](https://github.com/HuChengSheng/rfrp)：高性能内网穿透工具，用 Rust 重写 frp 核心功能，兼容模式支持与 frp 混合部署，原生模式优化传输性能与安全性，支持自动压缩、多用户管理和实时流量监控 - [中文文档](https://github.com/HuChengSheng/rfrp/blob/main/README_zh.md)

#### seeyouwzy-sketch - [GitHub](https://github.com/seeyouwzy-sketch)
* :white_check_mark: [听潮 Tingchao](https://tingchao.space.mcode.cn/)：免费开源的 Mac 菜单栏应用，等 Codex 跑测试时，当前对话的回复逐句浮在海面上，任务结束时日出，多屏只在一块屏幕显示文字，其他屏幕留给风景 - [开源仓库](https://github.com/seeyouwzy-sketch/tingchao)

#### weiyuan zhou - [GitHub](https://github.com/zhouweiyuan51-spec)
* :white_check_mark: [KitKoi](https://kitkoi.com/)：面向 Claude Code、Codex 和 Cursor 的创意技能库，可先预览成品，再按指南安装技能，用于制作网站、演示文稿、图形和视频脚本，免费技能提供 ZIP 下载

### 2026 年 12 月 19 号添加

#### Adonis0123 - [GitHub](https://github.com/Adonis0123)
* :white_check_mark: [sideby](https://github.com/Adonis0123/sideby)：AI 编程 CLI 多账号并行管理器，同时运行工作号、个人号和 API 账号（支持 Claude Code、Codex、Grok Build、pi、Antigravity），软链接共享 skills 与 hooks，内置本地 5h/7d 额度面板和 macOS 状态栏，纯本地不读凭据（MIT 开源） - [npm](https://www.npmjs.com/package/sideby)

### 2026 年 12 月 18 号添加

#### leongaooo(北京) - [GitHub](https://github.com/leongaooo)
* :white_check_mark: [码探 CodeDigger](https://codedigger.leongao.me/appraise/?src=github&via=1c7)：接手陌生仓库前先算一笔账——输入任意 GitHub 仓库，10 秒得到新人要读几小时、先看哪几个文件；附 78 个前端库实测读数可横向对比，免费免注册，浏览器直连 GitHub - [数据与方法](https://codedigger.leongao.me/dataset/)

#### fly20160817 - [GitHub](https://github.com/fly20160817)
* :white_check_mark: [译回 · Xcode 占位符检查](https://stringreturn-check.chalkyjuniper128.chatgpt.site/)：iOS 本地化检查工具，粘贴原文和译文，按参数编号核对类型、命名标记和换行，单条检查免费，在浏览器本地处理

#### VelVet8418 - [GitHub](https://github.com/VelVet8418)
* :white_check_mark: [cite-or-die](https://github.com/VelVet8418/cite-or-die)：开源 Claude Code 调研插件，生成报告和逐条核查引用的账本，按编号查看原文摘录和删改理由，支持 Python 离线查看示例 - [在线试判](https://velvet8418.github.io/cite-or-die/)

#### amlun(北京) - [Github](https://github.com/amlun), [博客](https://www.amlun.com)
* :white_check_mark: [AgentLens](https://agentlens.amlun.com)：开源的 macOS 本地会话查看器，按项目浏览 Codex、Claude Code 和 Cursor 的会话，可搜索消息、命令和文件路径，并查看 Token 用量和估算费用 - [更多介绍](https://github.com/amlun/agentlens)

#### yincongcyincong - [GitHub](https://github.com/yincongcyincong)
* :white_check_mark: [VA](https://github.com/yincongcyincong/VA)：开源 3D 桌面伙伴，绑定 Codex、Claude Code 或 DeepSeek Harness 后，直接开口提问，AI 娘会读出回复、显示字幕，还能挥手、跳舞。支持 macOS 和 Windows - [下载](https://github.com/yincongcyincong/VA/releases/latest)

#### Charlie W - [Github](https://github.com/charliewwdev)
* :white_check_mark: [AI Panel](https://ai.dtok.io)：开源自部署的 Token 中转站系统（Go + React，MIT），一个兼容 OpenAI / Anthropic 的入口接自己的上游密钥，自定卖价，给每个客户发独立密钥、余额和账单，内置充值套餐与订单管理；一条命令 Docker 部署，也支持内网离线安装 - [在线演示](https://demo.ai.dtok.io) · [开源仓库](https://github.com/ai-dashboad/ai-panel)

#### 刘小排 - [GitHub](https://github.com/liuxiaopai-ai)
* :white_check_mark: [A7s Builder](https://builder.a7s.ai/zh/)：MIT 开源的 Cloudflare 原生 AI 产品全栈脚手架，基于 TanStack Start + Workers/D1/R2/Containers 与官方 `cf` CLI（无需 wrangler），把 `START.md` 发给 Codex、Orca、Claude Code 等编程智能体即可免 Docker 本地预览，内置 8 语、Waffo / Dodo / Stripe 支付、订阅/积分/买断与 A7s Analytics 增长闭环（代码免费开源，上线后的云资源、AI 模型与支付费用按第三方定价另计） - [开源仓库](https://github.com/A7s-AI/a7s-builder)

### 2026 年 12 月 17 号添加

#### 钟智强 - [Github](https://github.com/ctkqiang), [博客](https://ctkqiang.xin)
* :white_check_mark: [NezhaVault 哪吒密库](https://github.com/ctkqiang/NezhaVault)：自托管、零 GUI 的密钥管理引擎，AArch64 汇编核心直接调用 Darwin 系统调用，内置 SM3 / HMAC-SM3 / PBKDF2 / AES-256-GCM，经 Unix 套接字原始二进制帧协议通信且无需 SDK，支持密钥版本化、能力密钥与回复前持久化哈希链审计
* :white_check_mark: [乾坤圈 QianKunQuan](https://github.com/ctkqiang/QianKunQuan)：面向红队的侦察作战平台，集成高并发端口扫描、服务与版本识别、CNVD 与 1,000+ CVE 指纹关联、Web 侦察、子域名枚举与攻击路径推荐，支持一键全量侦察与红队报告输出 — Go 单文件
* :white_check_mark: [capybara](https://github.com/NezhaCyber/capybara)：轻量本地容器运行时宿主，在 Apple Silicon macOS 上用 AArch64 汇编实现宿主控制器、kqueue 代理、CLI 与客户机 init，经 Unix 套接字代理 dockerd，同时提供 Linux / Termux / Windows 的零依赖 C11 实现
* :white_check_mark: [warden](https://github.com/ctkqiang/warden)：本地优先的蓝队 IOC 工作台，单个静态 Go 二进制内置嵌入式 SQLite 威胁情报语料库、Web 仪表盘与被动 OSINT 采集器，支持多源 IOC 去重关联、STIX 2.1 导出与中英双语界面
* :white_check_mark: [nezha_cyber_bounty_mcp](https://github.com/ctkqiang/nezha_cyber_bounty_mcp)：面向补天、CNVD、腾讯 TSRC、小米 MiSRC 等 33 家国内漏洞赏金平台的纯 Ruby MCP 服务端，44 个工具涵盖授权登记、范围守卫、BAN=DDoS 拦截、AES-256-GCM 加密保险库、技能驱动测试计划、中文漏洞报告七道门校验与浏览器扩展自动填表提交
* :white_check_mark: [Vexora](https://github.com/ctkqiang/Vexora)：面向授权安全测试的模块化侦察控制台与 MCP 服务端，内置 84 个被动侦察、主动探测、TLS/DNS、威胁情报富化与平台专项模块，提供 Metasploit 风格交互终端、MITRE ATT&CK 映射与 JSON 日志输出 — 纯 Ruby 零运行时依赖
* :white_check_mark: [nzhackeronemcp](https://github.com/ctkqiang/nzhackeronemcp)：本地 HackerOne REST API v1 MCP 服务端与漏洞赏金 CLI，纯 Ruby 零运行时依赖，覆盖 21 个 Hacker API 与 152 个 Customer API 接口，内置项目范围分析、报告起草与中文说明文档工作流，密钥与数据不经第三方中转
* :white_check_mark: [spectre](https://github.com/ctkqiang/spectre)：离线优先的应急响应 OSINT 分诊 CLI，基于本地 SQLite 缓存对 IP、域名、URL、文件哈希、JA3 指纹与 CVE 做亚毫秒级研判，默认不联网、无需 API Key，可选 `--live` 查询 RDAP / 反向 DNS / ASN 并缓存结果
* :white_check_mark: [nezha_cyber_firmware](https://github.com/NezhaCyber/nezha_cyber_firmware)：基于 Bruce Firmware 独立演进的 ESP32 / ESP32-S3 开源硬件安全固件分支，集成 Wi-Fi / BLE / RF / RFID / IR / Sub-GHz 工具、Wi-Fi 与 BLE 雷达、诊断日志、哪吒主题界面与默认简体中文 / 英文双语，适配 LilyGO T-Deck、M5StickC Plus 等开发板
* :white_check_mark: [wifisec](https://github.com/ctkqiang/wifisec)：六边形架构的 Go 无线安全测试工具，帧注入交给 ESP8266 / ESP32 协处理器，宿主机在 macOS / Linux / Windows / Termux 免 root 运行，支持授权环境下的 PMKID 主动获取、EAPOL 握手包捕获与 Hashcat 22000/16800 离线导出

#### yuzhang-zhong - [GitHub](https://github.com/yuzhang-zhong)
* :white_check_mark: [AnyApp to Personal Agents](https://yuzhang-zhong.github.io/AnyAPP-to-PersonalAgents/zh/)：开源 MIT Agent Skill，给 Claude Code、Codex、Hermes Agent、OpenClaw 等宿主安装，把 30 个中美常用 App 的工作流改造成个人 Agent 可复用的 Skill，只用公开来源和用户自己的文件，不替用户登录、发布、发送、付款或预订，附 Python 3.9+ 标准库 CLI - [开源仓库](https://github.com/yuzhang-zhong/AnyAPP-to-PersonalAgents)

#### Gold VM Manager - [GitHub](https://github.com/wbw20000)
* :white_check_mark: [Gold VM Manager](https://goldvmmanager.com)：把 Claude Code / Codex 等 AI 编码 agent 跑进隔离 Debian/macOS 虚拟机——一台 Apple Silicon Mac 或 Windows 机器多开互不串扰，带专用代理出口围栏；免费底座，$29 买断小 C Sub-Agent 编排 - [开源仓库](https://github.com/wbw20000/gold-vm-manager)

#### Alex - [GitHub](https://github.com/alexechoi)
* :white_check_mark: [Concord](https://getconcord.ai)：开源 MCP 服务器，让 Claude Code、Codex、Cursor、Gemini CLI 等 AI 编程 Agent 跨工具互发消息、在编辑前认领工作，并附带证据交接任务 - [开源仓库](https://github.com/Get-Concord-AI/concord-mcp)

#### EveryInfra（万有引擎） - [GitHub](https://github.com/everyinfra)
* :white_check_mark: [EveryInfra](https://everyinfra.com/zh)：面向开发者与 AI Agent 的公开数据 API 与托管 MCP 服务，单个 Key 接入 121 个平台（小红书、抖音、TikTok、Instagram、Amazon 等）888 项数据能力、17 个全网搜索工具和 52 种验证码识别，按次计费 - [接入文档](https://github.com/everyinfra/everyinfra-agent-plugins)

### 2026 年 12 月 16 号添加

#### Moordeck - [GitHub](https://github.com/moordeck)
* :white_check_mark: [Moordeck](https://moordeck.com/zh)：本地优先的隔离浏览器工作区与 Zero-CDP AI 运行时，提供签名 macOS 桌面端（Moordeck.app）、Linux 无头守护（mdkd）、12 工具本地 MCP 与标准 Local API，支持独立代理隔离与团队加密同步（本地免费 5 个工作区免登录使用） - [更多介绍](https://moordeck.com/zh/ai)

#### ztxtech - [GitHub](https://github.com/ztxtech)
* :white_check_mark: [Light RSI](https://github.com/ztxtech/light-rsi)：面向编程智能体的 Agent Skill，把目标和可复现的验收条件写进项目，由另一个空白会话的智能体独立运行检查，没通过就把失败带进下一轮 - [更多介绍](https://ztxtech.github.io/light-rsi/)

#### OneFeedAPI - [GitHub](https://github.com/onefeedapi)
* :white_check_mark: [OneFeedAPI](https://onefeedapi.com/zh/)：社交媒体数据 API，可用同一套参数格式查询小红书笔记、抖音热榜和公众号文章。支持 MCP，查接口和价格免费，实时查询按次计费 - [接入示例](https://github.com/onefeedapi/onefeedapi-mcp)

#### niyongsheng - [GitHub](https://github.com/niyongsheng)
* :white_check_mark: [PinShell](https://pinshell.looplooptech.com/)：Mac 菜单栏上的 AI 桌面悬浮窗，通过 MCP 或 CLI 把本地 HTML 变成始终置顶、可交互的界面，内置十余款现成模板（待办、五子棋、股票看板、系统状态等），Apache 2.0 开源 - [更多介绍](https://github.com/niyongsheng/PinShell)

#### Orlando Liu - [GitHub](https://github.com/yushui2022)
* :white_check_mark: [Moltskin Browser](https://github.com/yushui2022/Moltskin-Browser)：开源多环境浏览器，本机同时保留多个账号的登录状态，用 MCP 或 Playwright 测试邀请、审批等跨角色流程 - [中文说明](https://github.com/yushui2022/Moltskin-Browser/blob/main/docs/i18n/README.zh-CN.md)

#### ccobcode - [GitHub](https://github.com/ccobcode)
* :white_check_mark: [Ocellus](https://github.com/ccobcode/ocellus)：自托管的多角色 AI 渗透测试与代码审计平台，由一队 LLM Agent 对已授权的目标组织做目标驱动的黑盒测试和源码审计；每条怀疑都要用实时证据确认或排除，漏洞初稿由复核 Agent 在干净上下文里重审，任务与日志存于 PostgreSQL，重启后可续跑；命令在 Docker 沙箱里执行，支持 Anthropic 与 OpenAI 兼容 API，需自备 API Key，AGPL-3.0 开源，仅限授权测试

### 2026 年 12 月 15 号添加

#### duiniuluantanqin - [GitHub](https://github.com/duiniuluantanqin)
* :white_check_mark: [MediaInsight](https://mediainsight360.com/)：面向音视频开发者的开源媒体分析工具。把 MP4、MKV、FLV、MPEG-TS 或者 MP3、M4A、JPG、PNG 文件拖进浏览器，就能查看容器结构、数据包、帧和时间戳，还能分析网络流比如HTTP-FLV、Websocket-TS、HLS、HTTP-FMP4 等。点击结构树里的字段，还能定位到文件中对应的字节或比特，方便排查播放和解码问题。文件在浏览器本地解析，无需安装或上传

#### jorchford - [GitHub](https://github.com/jorchford)
* :white_check_mark: [NovaCast](https://app.needai.top/app/novacast)：macOS 菜单栏 Xcode 远程无线真机调试网桥，突破苹果要求同局域网的物理限制，支持通过 Tailscale、Netbird 或 ZeroTier 跨异地 Wi-Fi 发现并连接 iPhone 真机进行 LLDB 断点调试与构建安装，一次性买断制

### 2026 年 12 月 14 号添加

#### Flapflops3 - [GitHub](https://github.com/Flapflops3)
* :white_check_mark: [Paperfold](https://github.com/Flapflops3/Paperfold)：在 Codex 里用产品截图和更新日志制作折页说明书，每个主题占两页，一页看图，一页看操作步骤，可导出 PDF 或单个 HTML 文件，读者用浏览器就能离线翻页、双击铺开、点击折痕收起 - [更多介绍](https://github.com/Flapflops3/Paperfold/releases/tag/v1.0.0)

#### YujxZJCN - [GitHub](https://github.com/YujxZJCN)
* :white_check_mark: [HiDesign](https://github.com/YujxZJCN/HiDesign)：给产品、设计和前端团队用的产品原型工作台，把「梳理需求方向 → 内置 Excalidraw 画多页线框图 → 生成可交互 HTML 原型并直接拖拽改 DOM 或圈选批注改稿」放在同一套本地环境里；支持接入自有大模型 API、多人协作评论与版本树视觉对比，Node.js 或 Docker 一行命令即可本地自托管（Apache-2.0 开源）

#### opusnewbee-pixel - [GitHub](https://github.com/opusnewbee-pixel)
* :white_check_mark: [UseFlowAPI MCP & n8n 节点](https://useflowapi.com/mcp)：把 Nano Banana 3、FLUX 3.1、Seedance 2.5、Kling 4.0、Veo 3.1、HappyWan 等 26 款 AI 图片与视频模型统一成单套接口与按次/按秒固定美元计价，生成失败或超时自动全额退费；提供免安装远程 Streamable HTTP MCP、开源本地包 `npx -y @useflowapi/mcp` 与 n8n 社区节点 `n8n-nodes-useflowapi`，附 $0 测试 Key 可先跑通全部工具 - [MCP 源码](https://github.com/opusnewbee-pixel/useflowapi-mcp) / [n8n 节点源码](https://github.com/opusnewbee-pixel/n8n-nodes-useflowapi)

#### Anagnoraxis
* :white_check_mark: [Anagnoraxis Shop](https://shop.anagnoraxis.com/)：基于现有商城框架定制和运营的中文订阅商城，提供适合本人账号的 ChatGPT 付费订阅，购买前可对照各套餐的适用条件、办理方式和售后说明

#### ztxtech - [GitHub](https://github.com/ztxtech)
* :white_check_mark: [ztxexp](https://github.com/ztxtech/ztxexp)：Python 实验管理工具，把每组参数、运行状态和指标存到本地，扩充参数网格时可跳过已成功的组合，再用 pandas 比较新旧结果 - [更多介绍](https://ztxtech.github.io/ztxexp/)

### 2026 年 12 月 13 号添加

#### zhexusun10 - [GitHub](https://github.com/zhexusun10)
* :white_check_mark: [Piⁿ](https://github.com/zhexusun10/Pi-n)：开源的 Pi 编程工作台，修 bug 时在对话旁看代码差异、跑测试，跨模块开发时可让多个 Pi 并行改接口和页面，再把改动交给下游任务验证 - [更多介绍](https://github.com/zhexusun10/Pi-n/blob/main/README.zh-CN.md)

#### 沐雪清泽 - [GitHub](https://github.com/muxueqingze)
* :white_check_mark: [PerchPins](https://perchpins.mythic-emu-4290.chatgpt.site/)：给 Godot 4 用的 AnimatedSprite2D 挂点插件，在检查器里逐帧标出鸟喙、手心等挂点，调换帧序或翻转角色时灯笼、帽子等挂件跟着原图走；基础插件和「夜航」示例免费可商用，批量补点扩展另售

#### mcncarl - [GitHub](https://github.com/mcncarl)
* :white_check_mark: [SocialBatchAPI](https://socialbatchapi.com/zh)：覆盖 X、YouTube、TikTok、抖音、小红书等 16 个平台的公开社媒数据平台，通过 REST API 或 MCP 批量获取帖子、账号资料、评论和搜索结果，支持视频转写；一次可提交最多 1,000 条帖子链接，先估价，失败项不扣费

#### AutoHorse - [GitHub](https://github.com/autohorsetoplab/autohorse)
* :white_check_mark: [AutoHorse](https://autohorse.top/)：开发者免费本地速查工作台与 GitHub README 动态 SVG 卡片生成器，提供 4 主题个人/仓库规格卡（1 行替代 github-readme-stats）及 Cron、cURL 转 fetch、chmod、JWT 解码、JSON 转 TypeScript 等 9 款免注册浏览器离线小工具，零广告开源免费 - [更多介绍](https://autohorse.top/guides/github-readme-stats-alternative)

### 2026 年 12 月 12 号添加

#### TokenAPIX 团队 - [GitHub](https://github.com/tiebanshenshuapp-bot)
* :white_check_mark: [TokenAPIX](https://tokenapix.com)：把 108 款大模型统一成一套接口，改一行 base_url 就能换模型，兼容 OpenAI、Claude、Gemini 协议；人民币计价、支付宝充值，余额不足时直接拒绝请求不会调着调着欠费，定价接口免登录可查 - [定价](https://tokenapix.com/api/pricing)

### 2026 年 12 月 11 号添加

#### BosAgent 团队 - [GitHub](https://github.com/secure-typex)
* :white_check_mark: [BosAgent](https://bosagent.ai/)：运行在自己电脑上的本地 AI 编程与工作流智能体工作台（macOS / Windows + iOS / Android），直接读写本地 Git 仓库、跑测试并在内置浏览器核验页面，接入自有 Claude、GPT、DeepSeek API Key（零加价）或本地免费 Ollama；离开工位时用端到端加密配对的手机随时语音派单、逐字审批越界终端命令并查看 50 轮文件级 Diff 回执，个人免费版永久免费（本地桌面执行核心 MIT 开源） - [中文官网](https://bosagent.cn/) · [开源仓库](https://github.com/secure-typex/bos-agent-ai)

### 2026 年 12 月 10 号添加

#### hejiaz - [GitHub](https://github.com/hejiaz)
* :white_check_mark: [Native AI Coordinator](https://github.com/hejiaz/native-ai-coordinator)：Mac 多 AI 协作应用，选一个 AI 当 planner，把任务的各步整段交给 ChatGPT、Claude、Gemini、Kimi、DeepSeek 等网页会话（含 Deep Research、Claude Cowork）和 Claude Code、Codex，读回结果再定下一步，省去在各家 AI 之间来回复制粘贴；用已有订阅，无需 API key，开源免费

#### Super Agent 团队
* :white_check_mark: [Super Agent](https://super-agent.team/)：常驻 AI 助手，把任务交给你自己电脑上已登录的 Claude Code 或 Codex 去完成，在浏览器（含手机）里聊天、审批改动和命令，文件留在本机；免费版可连接电脑使用，Pro 版 $14.90/月 增加 24 小时助手、微信和 Telegram 控制及定时任务

#### FengYQ - [GitHub](https://github.com/fengyiqicoder)
* :x: [OneTag](https://onetagai.com/cn)：把机器人拉进 Telegram 群、Discord 或 Slack 频道，在自己的 Claude Code 会话里跑一条命令，群里的人直接提问就由你电脑上正在干活的那个会话回答，不用 @，同事什么都不用装；中转服务可自部署，MIT 开源 - [开源仓库](https://github.com/fengyiqicoder/onetag)

#### BosAPI 团队 - [GitHub](https://github.com/varium-ai)
* :x: [BosAPI 企业 AI 安全网关](https://bosapi.net/)：开源、自托管的大模型与 AI 编程安全网关（Go + React，一行 Docker 命令私有化部署），将上游供应商 API Key 与官方订阅 OAuth 留在自有服务器，按团队签发受限网关 Key 并管控 Claude Code、Codex、Cursor 等客户端的可用模型、QPS 与周期额度，内置 50 ms 同步敏感凭证脱敏审计与 3 款浏览器本地免登录测试工具，0% Token 抽成（MIT 社区版免费） - [开源仓库](https://github.com/varium-ai/bosapi)

#### EveningStudy - [GitHub](https://github.com/EveningStudy)
* :white_check_mark: [Verre](https://github.com/EveningStudy/verre)：约 14 MB 的原生 Rust + 系统 WebView 桌面与网页客户端，将本机已安装登录的 Claude Code、Codex、Devin、Kiro、Antigravity 等 22 种 AI 编程命令行工具收进同一窗口，零系统提示词与 MCP 注入（提供原始 JSON 日志逐行核验），支持跨工具只读历史搜索、父子会话并排查看、局域网/Tailscale 手机远控批权限与离线语音输入，MIT 开源（Windows / macOS / Linux） - [下载](https://github.com/EveningStudy/verre/releases)

### 2026 年 12 月 9 号添加

#### slamancn - [GitHub](https://github.com/slamancn)
* :white_check_mark: [New API](https://newapi.slaman.cn/)：OpenAI 兼容的大模型接口，目前只提供 Qwen4（模型 id：qwen4-35b-a3b-ud-q4_k_xl），登录后创建令牌，把接口地址填成 https://newapi.slaman.cn/v1 即可调用；免费提供，自愿捐赠，服务资源有限，效果可能不稳定

#### jjjjjjjjnnjnn - [GitHub](https://github.com/jjjjjjjjnnjnn)
* :white_check_mark: [AI-Terminal-Pet](https://github.com/jjjjjjjjnnjnn/ai-terminal-pet)：AI 编码终端桌面状态浮窗工具，在屏幕右上角 56 px 置顶展示 DeepSeek Harness、Claude Code、OpenCode 和 Antigravity 会话的运行、等待与异常状态，免登录、零遥测，Windows 便携包约 4.58 MiB（支持 Scoop 安装，另提供 Linux/macOS 构建与 MIT 源码） - [安装包与发布页](https://github.com/jjjjjjjjnnjnn/ai-terminal-pet/releases/tag/pet-v1.0.24)

### 2026 年 12 月 8 号添加

#### 北洛API 团队 - [GitHub](https://github.com/feng2026-3)
* :white_check_mark: [北洛API](https://beiluoxi.xyz/)：面向应用开发者的多模型 API 网关，按量计费；可用 OpenAI 兼容接口、Anthropic Messages 或 Gemini 接口接入文本模型，另外提供图像生成接口和分组价目 - [中文接入文档](https://beiluoxi.xyz/help/_full.html)

#### MaggieSun-26
* :white_check_mark: [中文自然表达与改写](https://skillpay.alipay.com/shelf/product?productId=P0806000216858832&merchantId=2088102730560879)：给 Claude Code、Codex、WorkBuddy 等工具用的中文写作 Skill，把口述整理成周报时会保留原话里的数字、负责人和条件，把已经做完的事和接下来的打算写清楚；9.9 元／30 天，到期不自动续费 - [口述原话与周报对照](https://chinese-writing-demo.shaygessford782.chatgpt.site/)

#### Xichen Wu - [GitHub](https://github.com/io-oi-ai)
* :white_check_mark: [SkillHubs](https://skillhubs.cc)：精选 AI Skills 集合站，收录结构化 Markdown Skill，教 Claude Code、Cursor、ChatGPT 等 AI Agent 完成写 PRD、数据分析、周报等具体任务；可按 11 种角色、10 个场景浏览搜索，下载 .md 即用，任何人都能创建分享 Skill，支持中英文，浏览免费 - [开源代码](https://github.com/io-oi-ai/Skillhub)

#### fangnster - [GitHub](https://github.com/fangnster)
* :white_check_mark: [千里策 ApplyMentor](https://fangnster.github.io/applymentor/?lang=zh)：找岗位、改简历、跟踪投递、练面试，在自己的电脑上就能搞定。免费开源，简历无需上传，AI 可选 - [源码与安装说明](https://github.com/fangnster/applymentor/blob/main/README.zh-CN.md)

#### CyberFD - [GitHub](https://github.com/ptonlix)
* :white_check_mark: [OneSelf](https://github.com/ptonlix/OneSelf)：开源、自托管的个人上下文与认知系统，把经历、笔记和原件留在你自己的服务器上，让不同 AI 读同一份属于你的上下文，而不必每次重新认识你；Agent 从这些证据里逐渐整理长期画像 Soul 和近期状态 Recent，所属人批准后用同一套 HTTP / MCP 读取，公开站点单独上传且经人确认后才上线，MIT，Docker 部署 - [镜像](https://hub.docker.com/r/ptonlix/oneself)

#### ken73666 - [GitHub](https://github.com/ken73666)
* :white_check_mark: [AlwaysAgent 配置生成器](https://alwaysagent.app/zh/)：Claude Code 和 Codex 配置生成器，选好 DeepSeek、Kimi、智谱 GLM、MiniMax、OpenRouter 或中转站，直接复制 settings.json 或 config.toml；免费免注册，浏览器本地生成，API Key 不上传 - [离线版和源码](https://github.com/ken73666/claude-code-anywhere/tree/main/tools)

### 2026 年 12 月 7 号添加

#### TopxAI 团队 - [GitHub](https://github.com/UnbelievableT)
* :white_check_mark: [TopxAI](https://api.topxai.xyz)：用一个 API Key 调用 TopxAI 的文本、图片、视频和决策模型（文本有 topx-pip、topx-arc、topx-orb）；文本模型兼容 OpenAI Chat Completions 和 Anthropic Messages 两种格式，Claude Code、Codex CLI、Cursor 等工具改 base URL 和 key 即可使用；每个模型一个固定美元价格，从预付余额或月度套餐扣费，不保存请求和回复内容 - [价格与模型](https://api.topxai.xyz/pricing)

#### lyrics0097 - [GitHub](https://github.com/lyrics0097)
* :white_check_mark: [CN-Notice-Radar](https://github.com/lyrics0097/cn-notice-radar)：中文生态双轨公告穿透雷达引擎，自动穿透官网列表/RSS → GBK/UTF-8 详情页 → 公开微信公众号推文 → 3× 放大纯图榜单 OCR，内置首跑基线静默防轰炸、飞书/钉钉/企微/SMTP 推送与零外网离线行为质检门禁，MIT 开源

#### m8500321 - [GitHub](https://github.com/m8500321)
* :white_check_mark: [Token 用量口径核对台](https://claudeu.com/tools/usage-normalizer/?from=indie-programmer)：在浏览器里把 OpenAI Responses、Chat Completions 与 Anthropic Messages 的原生用量 JSON 拆成普通输入、缓存读、缓存写和输出四项，提示缺字段并导出统一 JSON；免登录、不用提供 API Key，另有断网可用的离线包与合成样例，MIT 开源

### 2026 年 12 月 6 号添加

#### cooldk - [GitHub](https://github.com/cooldk)
* :white_check_mark: [Kunavo](https://kunavo.com)：独立 AI API 网关，用同一账户调用文本、图片、视频和音乐接口；可按 API key 查询费用、导出 CSV，并为 key 分组设置月限额，所有分组共用账户预付余额，按使用量计费 - [用量文档](https://kunavo.com/docs/usage)

#### FeedMCP 团队 - [GitHub](https://github.com/FeedMCP)
* :white_check_mark: [FeedMCP](https://feedmcp.com/zh/?utm_source=chinese-indie)：面向 AI Agent 和开发者的社交与内容公开数据 MCP Server 与统一 REST API，一套 Key 覆盖小红书（含蒲公英）、抖音（含星图与巨量算数）、微信公众号/视频号/搜一搜、微博、B站、知乎、快手及 TikTok、YouTube、X、Instagram、Reddit 等 21 个平台 193 个接口，提供 Python / Node SDK、CLI 与开源文档镜像，按次付费（失败不扣费），注册即送 $0.10 试用额度

### 2026 年 12 月 5 号添加

#### challmy - [GitHub](https://github.com/challmy)
* :white_check_mark: [Sharkode 沙扣](https://shark.imutoj.cn)：在 Mac 或 Windows 安装桌面端，用 iPhone 扫码绑定；离开书桌后仍能看终端输出、按住说话给电脑上的 AI 发指令，也能用触摸板和键盘改字 - [美区 App Store](https://apps.apple.com/us/app/id6842548275)

#### 蓝色 - [GitHub](https://github.com/blue-idea)
* :white_check_mark: [LiorUI](https://github.com/blue-idea/liorui/releases)：本地优先的 AI 界面生成桌面工具，一句话或一张截图生成可运行的 React / Next.js / Expo 项目；改样式时点预览里的元素直接定位到源码行号，每次迭代自动打本地 Git 快照可回滚，模型用自己的 Key（OpenAI / DeepSeek / Ollama），项目文件全在本机，免费 - [更多介绍](https://github.com/blue-idea/liorui)

#### Hirasawa_Yui - [GitHub](https://github.com/CyberYui)
* :white_check_mark: [Ulanzi-YuiWeather](https://github.com/CyberYui/Ulanzi-YuiWeather)：Ulanzi Deck 键面天气插件 —— 键面两行显示「天气 · 城市」和温度，设置页给完整预报；用 Open-Meteo，不需要 API key，内置 352 城市离线表（支持中文/拼音/首字母搜索），断网也能定位
* :white_check_mark: [dsh-workspace-isolate](https://github.com/CyberYui/dsh-workspace-isolate)：给 DeepSeek Harness 的插件开关加上「工作区」这一级 —— 侧边栏面板列出每个工作区实际在用的插件与技能，勾掉就只在这个工作区关掉，实时生效、不写配置、不用重启

#### XingLingQAQ - [Github](https://github.com/XingLingQAQ)
* :white_check_mark: [Uptime Polaris](https://github.com/XingLingQAQ/UptimePolaris)：开源的多合一监控面板与状态页，把网站/服务监控（15+ 协议、多节点共识）、主机探针（CPU/GPU/Docker/月度流量账单）、AI 接口流式测速和公开状态页订阅整合在一个面板里，可 Docker 或 Go 单文件自建，也能部署到 Cloudflare Workers + D1 免费托管，MIT 开源 - [在线演示](https://xinglingqaq.github.io/UptimePolaris/)

#### 李冠翰（台湾） - [Github](https://github.com/guanhanli37-del)
* :white_check_mark: [云起 Claude Code 远程开发电脑](https://m.mingfeng-mall.xyz/rd.html?utm_source=gh_1c7)：浏览器打开即用的 Linux 云桌面，预装 Claude Code、VS Code、Chrome 和拼音输入法，Claude 账号需自备，每人独立账号、文件和 ~/.claude 记忆不丢，出口为台湾家庭宽带 IP；电脑、手机、平板浏览器接着用同一个桌面，免费试用 3 小时，¥20/月起

#### alisen39 - [Github](https://github.com/alisen39)
* :white_check_mark: [WhatsHot](https://github.com/alisen39/whatshot)：开源热榜聚合服务（Python），把 400 多个网站的热搜、快讯和金价整理成同一种格式，可用命令行、JSON 接口和 RSS 读取，也能接入 AI 助手（MCP），可自行部署

### 2026 年 12 月 4 号添加

#### GHSaiMo - [GitHub](https://github.com/GHSaiMo)
* :white_check_mark: [Multigravity](https://multigravity.app/zh.html)：Google Antigravity 开源原生移动伴侣，电脑端运行单文件 Go 网关 `mgy` 经本地 ConnectRPC 直连与零知识端到端加密中继，手机端支持 iOS 灵动岛一键审批、APNs 推送、Swarm 蜂群拓扑与 5h/每周配额看板，内置免配对离线演示模式（iOS 仅海外区 App Store，另有 TestFlight 与 Android Releases APK） - [GitHub](https://github.com/GHSaiMo/antigravity-mobile)

#### Horace Maxwell - [GitHub](https://github.com/Horace-Maxwell)
* :white_check_mark: [FactPack](https://github.com/Horace-Maxwell/factpack)：自托管的每日新闻简报 Agent，每晚读约 400 个信息来源，由大模型筛选并写成一份短简报，发送前用 Python 代码逐条核对数字和引语、删掉没有依据的内容；可推送到飞书、企业微信、钉钉、Telegram、Discord，也能用 GitHub Actions 免服务器每天运行，Apache-2.0 开源 - [在线演示](https://horace-maxwell.github.io/factpack/)

#### Tsonglew(杭州) - [GitHub](https://github.com/tsonglew)
* :white_check_mark: [dutis](https://github.com/tsonglew/dutis)：macOS 默认打开方式管理器，在终端里扫描已装应用，按扩展名 / UTI / URL Scheme 批量修改默认应用，支持计划-应用-校验、快照回滚和只读 MCP 服务 - [官网](https://tsonglew.github.io/dutis/zh-cn/)
* :white_check_mark: [adhd-md](https://github.com/tsonglew/adhd-md)：Markdown 可读性改造工具，把长文档重排成结论前置、段落切碎的 ADHD 友好版式，只重排信息不删内容，自带审计打分与原文校验，Claude Code / Codex / Cursor 等 agent 通用 - [官网](https://tsonglew.github.io/adhd-md/)
* :white_check_mark: [git-repo-chronicle](https://github.com/tsonglew/git-repo-chronicle)：把 Git 提交历史写成《项目开发编年史》的 Agent 技能，结合 release、issue、论坛讨论和时代背景按年成书，每条提交可溯源，可导出 EPUB 或网页版书

### 2026 年 12 月 3 号添加

#### lixiaoyao8088 - [GitHub](https://github.com/lixiaoyao8088)
* :white_check_mark: [API.CC 短信超时记录工具](https://lixiaoyao8088.github.io/api-cc-sms-examples/)：在浏览器里记录短信到达延迟，输入等待上限和首次观察到短信的时间，区分按时到达、等待超时和迟到秒数，不上传号码或短信 - [源码](https://github.com/lixiaoyao8088/api-cc-sms-examples/blob/main/docs/index.html)

#### SylarLong - [GitHub](https://github.com/SylarLong)
* :white_check_mark: [iztro](https://iztro.com)：强类型 TypeScript 紫微斗数排盘与算法库，内置简繁中文、英文、日文、韩文、越南文的星耀与宫位映射，可在 Node.js 与浏览器直接运行，另有 React 组件和 Python 移植版 - [GitHub](https://github.com/SylarLong/iztro)

#### piano505
* :white_check_mark: [NiceAI](https://niceai.dev/)：AI 大模型 API 中转站，基于 sub2api，一个 Key 调 Claude、GPT、Gemini 等模型；OpenAI 兼容工具填 https://api.niceai.dev/v1 ，Claude Code 填 https://api.niceai.dev ，Gemini 走 /v1beta，人民币按量计费 - [接入文档](https://wiki.niceai.dev/)

#### 0xTaoZ - [GitHub](https://github.com/0xTaoZ), [博客](https://tzheng.dev)
* :white_check_mark: [OneBrain Rooms](https://github.com/0xTaoZ/onebrain-rooms)：Mac 原生多编程 Agent 协作工作台（Rust + Tauri），把本机已登录的 Claude Code、Codex、Gemini CLI 拉进同一个群聊跨厂商互相审查代码，共享一份本地 Git 追踪的 Markdown 记忆（兼容 `AGENTS.md`）并为每个 Agent 单独记录已读游标，100 轮实测减少 80.9% 输入 Token；沿用现有会员订阅无需购买 API Key，零遥测纯本地运行，Apache-2.0 开源 - [项目介绍](https://tzheng.dev/projects/onebrain/)

### 2026 年 12 月 2 号添加

#### aiXis - [GitHub](https://github.com/aixisstudio)
* :white_check_mark: [Wiretap](https://github.com/aixisstudio/Wiretap)：开源跨平台防火墙与实时网络监控工具，独特之处是将出站流量与你是否在电脑前关联：你在打字时上传 5MB 是 IDE 行为，你离开 6 小时后同样的 5MB 就是别的东西在以你的名义行动。含进程流量 DNA 漂移检测、GeoIP 全离线、零遥测，界面支持简体中文

#### WorldRouter 团队
* :white_check_mark: [WorldRouter](https://www.worldrouter.ai)：多模型 AI API 网关，一个 Key 调用 GPT、Claude、Gemini、DeepSeek、GLM 等文本模型以及图片和视频模型；兼容 OpenAI 和 Anthropic 两种接口格式，Claude Code 等工具改 base_url 和 key 即可使用，按量计费，支持微信支付和支付宝充值 - [接入文档](https://www.worldrouter.ai/docs)

#### l0K1ngg - [GitHub](https://github.com/l0K1ngg)
* :white_check_mark: [How to Train Your GPT 中文版](https://github.com/l0K1ngg/how-to-train-your-gpt-zh)：大模型入门教程，用 PyTorch 从零手写并训练一个 GPT，每行代码都有中文注释，含 LoRA/QLoRA/DPO 微调
* :white_check_mark: [no-more-ai](https://github.com/l0K1ngg/no-more-ai)：给 Claude Code 和 Codex 用的中文界面去 AI 味技能，先修中文排版（字重、字距、中英混排、全角标点），再改「赋能」「开启新时代」这类文案、紫色渐变和 emoji 图标，附一个不靠 AI 的检测脚本给页面打分 - [在线演示](https://l0k1ngg.github.io/no-more-ai/)

#### XTikAPI 团队 - [GitHub](https://github.com/xtikapi)
* :white_check_mark: [XTikAPI](https://xtikapi.com)：面向开发者与 AI Agent 的只读社媒公开数据 API 与托管 MCP 服务，一个 API Key 统一接入抖音、小红书、TikTok、B 站、微博、快手、微信公众号/视频号、YouTube、X、Instagram、Reddit 等 19 个平台共 229 个标准化接口，免 Cookie、免自建风控，按次计费无月费、失败不扣费；配套开源 CLI、TypeScript/Python SDK、MCP Server、n8n 节点、Dify 插件与 Agent Skill（MIT） - [开源生态](https://github.com/xtikapi/xtikapi)

#### WAMO 万模汇团队
* :white_check_mark: [WAMO 万模汇](https://aiwmh.com/)：面向开发者的 AI API 中转站。已有 OpenAI 兼容 SDK 的项目，可把 Base URL 设为 https://aiwmh.com/v1，并用自己的 WAMO API Key 通过 GET /v1/models 查看账号可用模型 - [接入文档](https://aiwmh.com/docs) · [模型价格](https://aiwmh.com/pricing)

#### yv1ing - [Github](https://github.com/yv1ing)
* :white_check_mark: [SafeAgent](https://github.com/yv1ing/SafeAgent)：面向 Agent 行为管控、可自主托管的安全网关 - [更多介绍](https://github.com/yv1ing/SafeAgent/blob/main/README_zh.md)

### 2026 年 12 月 1 号添加

#### hanzili - [GitHub](https://github.com/hanzili)
* :white_check_mark: [ca-cra-gst34-hst-qst-quick-method-cli](https://github.com/hanzili/ca-cra-gst34-hst-qst-quick-method-cli)：加拿大 CRA GST34 / HST（含新斯科舍省 14%）与魁北克 QST FPZ-500-V 命令行计算与核对工具，支持 50% 餐饮及 $37K 乘用车 ITC 上限、RC4058 Quick Method 对比、$30K 小供应商阈值监控、BN Luhn 校验与 $0.00 借贷平衡总账分录；Node.js 零依赖、43 项自动化测试、MIT 开源

### 2026 年 11 月 30 号添加

#### 微澜 Latentide 团队 - [GitHub](https://github.com/latentide)
* :white_check_mark: [微澜 Latentide](https://latentide.com/?utm_source=gh-cn-indie&utm_medium=directory&utm_campaign=presence-2026-12)：多模型 API 网关，一个 Key 同时兼容 OpenAI Chat Completions、Responses 与 Anthropic Messages 协议，按量付费无月费，价目公开、每次调用可逐笔对账 - [公开横评](https://github.com/latentide/claude-api-relay-compare)

#### cuihuan - [GitHub](https://github.com/cuihuan)
* :white_check_mark: [llm-gateway-bench](https://github.com/cuihuan/llm-gateway-bench)：OpenAI 兼容 LLM 网关的黑盒评测命令行工具，测首字延迟、吞吐、成功率和相对官方价的价格倍数，并探测假流式、用量虚报、上下文截断，Node.js 实现、零依赖，MIT 开源 - [更多介绍](https://cuihuan.github.io/llm-gateway-bench/)

### 2026 年 11 月 29 号添加

#### ZZray - [GitHub](https://github.com/ZZray)
* :white_check_mark: [Windows CMake 缓存检查工具包](https://github.com/ZZray/windows-cmake-cache-toolkit)：本地检查 CMake 缓存里的源码目录、生成器和目标平台，用于排查移动源码或切换工具链后复用旧构建目录的报错。PowerShell 版 ¥49 一次购买，输出 JSON，不修改工程文件；另有免费的单文件 HTML 检查源码目录

#### Anagnoraxis
* :white_check_mark: [会话凭据转换器](https://anagnoraxis.com/tools/session-cookie/)：浏览器会话格式整理工具，把本人已授权且有效的 ChatGPT 会话 JSON 整理为 Cookie-Editor 可导入格式；按项目说明在本地处理，无需额外注册，不会恢复失效会话，跨设备、跨网络登录未验证 - [更多介绍](https://anagnoraxis.com/builds/session-cookie-converter/)

#### Tomsabay - [GitHub](https://github.com/Tomsabay)
* :white_check_mark: [DIALECTIC Agent Kit](https://github.com/Tomsabay/dialectic-agent-kit)：零依赖 Python 的多 Agent 防幻觉护栏，逐字核对 ±4 行源码真引文，多位侦察 Agent 收敛时跳过冗余辩论，另带 Git 祖先防泄露与 Prompt 规则 CI 体检 — 免费开源 - [在线自测](https://stylefuse.top/agent-audit/)
* :white_check_mark: [Vibe Security Guard](https://stylefuse.top/vibe-guard/)：面向用 Cursor、Bolt、Lovable、Replit、Claude Code 快速做产品的独立开发者，把代码片段贴进网页，20ms 静态排查 14 类高频上线安全事故（明文 API 密钥泄露、SQL 注入、SSRF、通配 CORS + Cookie、缺失 Supabase RLS/JWT 鉴权、危险 eval 等），逐条给出修复代码；网页版免费免登录，离线 CLI/Agent 技能包 ¥19.90 买断
* :white_check_mark: [QuantGuard](https://stylefuse.top/quant-guard/)：面向个人量化交易者，把 Python 策略或回测脚本贴进网页，20ms 静态 AST 扫描 10 类「回测年化 80%、实盘就亏钱」的隐蔽陷阱（shift(-k) 未来函数、bfill 前向填充、全样本归一化泄露、缺 A 股 T+1 与涨跌停校验、零滑点手续费等）；在线体检免费免登录，离线 CLI/Agent 买断包 ¥19.90
* :white_check_mark: [Abaqus Agent Pro](https://stylefuse.top/abaqus-pro/)：面向机械、力学工程师与硕博研究生，把 Abaqus .inp 或 .msg/.dat 日志贴进浏览器，20ms 自动定位 12 类高频不收敛、零体积、接触穿透与单位制错配错误，并支持零安装在线查看 3D Von Mises 应力云图；网页体检与 3D Playground 免费，离线体检包 ¥9.90 - [3D 演示](https://tomsabay.github.io/abaqus_agent/)
* :white_check_mark: [iOS Preflight](https://stylefuse.top/ios-preflight/)：面向中国独立 iOS 开发者，把 Info.plist 或 Swift 源码粘贴进网页，50ms 自动排查 12 类高频 Apple 审核红线（PrivacyInfo.xcprivacy 隐私清单、StoreKit 恢复购买、账号删除入口、iPad 适配、硬编码密钥等），逐条给出修复代码；网页版免费免登录，离线 CLI/Agent 技能包 ¥19.90 买断

#### 上线搭子 - [GitHub](https://github.com/mclamee)
* :white_check_mark: [上线搭子 Lite](https://github.com/mclamee/ship-buddy)：本地运行的 App 提审预检工具，给出权限、订阅等常见问题的代码位置；另可定位国区 AI 声明需要核对的模型和分享入口。两个 Python 脚本免费开源，无需注册或上传项目，可装进编程 Agent - [国区与海外模型同时出现时的可运行示例](https://github.com/mclamee/ship-buddy/tree/master/examples/china-filing)

### 2026 年 11 月 28 号添加

#### Exam Cram Coach 团队 - [GitHub](https://github.com/ZeKaiNie/universal-examprep-skill)
* :white_check_mark: [期末极速备考教练](https://github.com/ZeKaiNie/universal-examprep-skill)：装进 Claude Code、Codex、Cursor 等编程智能体的复习技能，用你自己的课件、作业和往年卷一道一道讲题，每道解答从公式表写起，讲完出一道只改一个条件的变形题，再逐行对照得分步骤检查你的答案；句句标出处，离线运行，免费开源

#### Qiaohan - [GitHub](https://github.com/porcelaintech)
* :white_check_mark: [Pararepo](https://github.com/porcelaintech/pararepo-releases)：在同一仓库并行使用多个编程 Agent 时，每项任务在独立 Git 工作树中完成；在 Mac 看板上核对哪些改动已经接收，在原对话查看结果；支持 Apple 芯片 Mac，提供简体中文和英文版本 - [当前版本与安装说明](https://github.com/porcelaintech/pararepo-releases/releases/tag/v0.2.0)

### 2026 年 11 月 27 号添加

#### Jerry - [Github](https://github.com/jerry-token)
* :white_check_mark: [SerialBot](https://github.com/jerry-token/serialbot)：内置 MCP 的跨平台串口调试助手，Claude Code、Codex 等 AI 编程工具可直接打开串口收发、等待设备输出，写入前可逐条确认；支持 TCP/UDP、波形、XMODEM/YMODEM 发固件和命令行版 — 免费开源 - [更多介绍](https://serialbot.aiany.cc)

### 2026 年 11 月 26 号添加

#### zhayujie - [GitHub](https://github.com/zhayujie)
* :white_check_mark: [CowAgent](https://cowagent.cn/)：开源的个人 AI 助理与 Agent Harness，能规划任务、调用工具和技能，靠长期记忆与知识自进化；支持多智能体协作，可接入微信、飞书、钉钉等聊天工具和 DeepSeek、Claude、Qwen 等模型，桌面客户端、手机 App 或源码自部署皆可 — 免费开源

#### Hejk - [Github](https://github.com/Hejk)
* :white_check_mark: [K3.1 Studio](https://kimik3pro.com)：面向前端开发者的独立 AI 工作台，可将界面截图转成 React 代码，也支持上传项目源码进行跨文件审查

#### SocialToAI 团队 - [GitHub](https://github.com/social-to-ai)
* :white_check_mark: [SocialToAI](https://socialtoai.com)：给 AI 用的社媒数据 MCP 服务，在 Claude、ChatGPT、Cursor 里登录授权就能读小红书、抖音、微博、B 站、Reddit、X 等 18 个平台的公开内容，不用复制 Key - [更多介绍](https://socialtoai.com/mcp/)

#### Jack Yang(北京) - [GitHub](https://github.com/apivale)
* :white_check_mark: [APIVALE](https://apivale.com)：面向开发者的 OpenAI/Anthropic 兼容 AI API 网关，一个端点按量调用 DeepSeek-V4.1 Flash、Qwen 3.8 Max、GLM-5.3 与 Kimi K3，支持 PayPal 与国际信用卡 - [使用指南与示例](https://github.com/apivale/apivale-guides)
* :white_check_mark: [esp32-deepseek-client](https://github.com/bshx2024/esp32-deepseek-client)：ESP32 / ESP32-S3 轻量级大模型客户端（PlatformIO C++ 与 MicroPython 双版本），内置内存防溢出控制，MIT 开源

#### 微言 - [GitHub](https://github.com/lxshwyan)
* :white_check_mark: [@hmkit/validator](https://ohpm.openharmony.cn/#/cn/detail/@hmkit%2Fvalidator)：面向 HarmonyOS NEXT 和 OpenHarmony 的开源校验库，用一套 Schema 校验表单、嵌套对象和接口数据，支持异步规则，也能在 ArkUI 表单里按字段展示错误；核心库无第三方运行时依赖，可通过 ohpm install @hmkit/validator 安装 - [GitHub 源码](https://github.com/lxshwyan/harmony-validator)
* :white_check_mark: [微言物联网平台](https://gitee.com/lxsh_wyan/wyan-iot)：面向中小项目的开源物联网平台。可以定义设备要上报哪些数据，接入设备后查看实时值和历史曲线、配置告警，也能下发控制命令并查看设备回读。支持自行部署，目前为 0.1.x 预发布版

### 2026 年 11 月 25 号添加

#### WestlakeNLP（西湖大学） - [GitHub](https://github.com/LikC1606)
* :white_check_mark: [TheoremOS](https://github.com/HuggingMath/theorem-os)：开源 Lean 4 数学研究工作台与 Linux CLI，可对照原题和 Lean 陈述、查看证明候选的报错，配有无需模型密钥的本地复跑示例 - [更多介绍](https://github.com/HuggingMath/theorem-os/blob/caca289fd74c611d3b13f066d9380693d43485da/docs/web-workbench.md)

#### fubuki363 - [Github](https://github.com/fubuki363)
* :white_check_mark: [CSV 明细对账](https://skillpay.alipay.com/shelf/product?productId=P0806000214839841&merchantCode=csv-data-tools)：在本机按 SKU 或订单号核对两份 CSV，需要 Python 3.9 或更新版本，9.90 元买断

### 2026 年 11 月 24 号添加

#### 开发者创业老杨(郑州) - [Github](https://github.com/huiguyy)
* :white_check_mark: [douyin-fill](https://github.com/huiguyy/douyin-fill)：抖音“只填不发”Agent 技能，把视频帖在独立 Chrome 里准备到发布前一步，发布永远由人工点击，杜绝误发
* :white_check_mark: [kuaishou-fill](https://github.com/huiguyy/kuaishou-fill)：快手“只填不发”Agent 技能，在独立 Chrome 内备好视频帖、停在发布前一步，发布动作永远由人完成

#### sunerpy - [Github](https://github.com/sunerpy)
* :white_check_mark: [pt-tools](https://firlab.app/pt-tools/)：PT 站点自动化工具，一个 Docker 容器完成 RSS 下载、刷流、IYUU 辅种、追剧入库、签到保号和数据统计，统一管理 qBittorrent 和 Transmission，内置 AI 助手，另有 Android App，开源免费 - [更多介绍](https://github.com/sunerpy/pt-tools)

#### SparkStudio - [GitHub](https://github.com/huohuastudio)
* :white_check_mark: [Keepbay](https://keepbay.app)：自部署的私有网盘，直接管理硬盘上已有的文件夹，只建索引、不导入；专业版用本地模型读取证件、合同和保修卡，提取到期日并提醒，按语义搜索文档和照片；支持 Linux 和 Docker，免费版是完整的网盘，专业版 ¥199 买断 - [在线演示](https://demo.keepbay.app)

### 2026 年 11 月 23 号添加

#### kue - [GitHub](https://github.com/kue02)
* :white_check_mark: [Krss](https://github.com/kue02/Krss)：自托管 RSS 阅读器，单二进制 + SQLite，能装插件、按规则自动过滤、把 MCP 当订阅源，支持 AI 摘要翻译和多形态阅读 - [更多介绍](https://github.com/kue02/Krss#readme)

#### bobbychina32747 - [GitHub](https://github.com/bobbychina32747)
* :white_check_mark: [PS TwinRun](https://github.com/bobbychina32747/ps-twinrun/releases/tag/v0.1.0)：Windows 脚本迁移工具，同一脚本分别在 PowerShell 5.1 和 7 实跑，一条命令对照退出码、终端输出及文件字节 - [中文说明和报告截图](https://github.com/bobbychina32747/ps-twinrun/blob/main/README.zh-CN.md)

#### Ethan - [GitHub](https://github.com/hAcKlyc)
* :white_check_mark: [MyAgents](https://github.com/hAcKlyc/MyAgents)：开源桌面 Agent 工作台与任务中心，在 macOS 和 Windows 上为 Claude、Codex、DeepSeek Harness 配置各自的工作区，创建定时任务，也可把活派给自己的另一台在线电脑 - [安装包](https://github.com/hAcKlyc/MyAgents/releases/tag/v0.5.14)

### 2026 年 11 月 22 号添加

#### Heming9 - [GitHub](https://github.com/Heming9)
* :white_check_mark: [Agenterm](https://agenterm.net/)：开源远程终端工具，让已有的 Codex 或 Claude Code 协助排查同事电脑上的环境与日志。对方用邀请里的一条命令下载并启动 Rust CLI，确认授权后才连接，无需配置 SSH - [源码与中文指南](https://github.com/Heming9/agenterm/blob/main/README.zh-CN.md)

### 2026 年 11 月 21 号添加

#### StarFans - [GitHub](https://github.com/jiangxingfan1-coder)
* :white_check_mark: [Open Agent API](https://openagentapi.pages.dev/)：自托管开发工具，让现有 Python 或 Node.js 程序沿用 OpenAI SDK 调用本机代码助手，不用自己管理交互式命令行进程。Apache-2.0 开源，附不耗模型额度的离线示例 - [源码与中文快速入门](https://github.com/jiangxingfan1-coder/Open-Agent-API/blob/main/README.zh-CN.md)

### 2026 年 11 月 20 号添加

#### DataXAPI 团队 - [Github](https://github.com/data-x-api)
* :white_check_mark: [DataXAPI](https://dataxapi.com/zh/)：给 AI 和开发者用的市场数据接口，一把 Key 取抖音（含巨量算数、星图）、小红书（含蒲公英）、公众号、视频号、快手、B站、微博、知乎以及 TikTok、X、YouTube 等 21 个平台的公开数据；HTTP、SDK、命令行、远程 MCP 都能接，一次 $0.0003 起，调用失败不收费，免费试用最多 333 次、不用绑卡；需要写代码或在 AI 客户端里配置 - [SDK 与中文文档](https://github.com/data-x-api/dataxapi)

### 2026 年 11 月 18 号添加

#### HiAPI 开发团队 - [Github](https://github.com/HiAPIAI)
* :white_check_mark: [HiAPI](https://hiapi.ai/?utm_source=github&utm_medium=awesome-list&utm_campaign=bf26&utm_content=chinese-independent-developer)：多模型 AI API 平台，同一个 Key 按量调用图片、视频、音频和文本模型（GPT Image、Seedance、Kling、Veo、DeepSeek、Claude、Grok、Qwen 等）；文本走 OpenAI 兼容的 Responses 与 Chat Completions，媒体生成走异步任务接口（提交任务拿 ID、轮询取结果）；按美元计费、单价公开，任务失败自动退款，注册送 200 积分（2,000 积分 = $1），需要用代码调用 - [中文文档](https://hiapi.ai/zh/docs)

#### Xiang-Suc - [Github](https://github.com/Xiang-Suc)
* :white_check_mark: [Lastout](https://lastout.dev)：macOS 终端输出工具。在任何 App 里按 ⌃⌥⌘C，把上一条终端命令的输出整理好复制出来，直接粘给 AI：长日志只留开头、报错附近和结尾，识别到的密钥先打码，还在跑的 dev server 也能复制；另带 lo 命令行和只读 MCP。闭源，14 天免费试用，之后 29 美元买断

### 2026 年 11 月 17 号添加

#### vbarter - [GitHub](https://github.com/vbarter)
* :white_check_mark: [dsplugin.app](https://dsplugin.app/)：DeepSeek Harness 社区插件目录，可按来源与 Manifest 状态筛选，查看 GitHub 数据和安装命令，也可发布与自动发现 dsh-plugin 仓库 - [源码](https://github.com/vbarter/dsh-plugin-registry)

#### Arron-byte - [GitHub](https://github.com/Arron-byte)
* :white_check_mark: [同事AI 订单台账核查技能](https://sqtlow7jjmgjdgncr4fhmf7pki.srv.us/skills/order-audit)：本机核查 CSV 和 XLSX 订单表的重复编号、异常金额和退款状态，生成可回查源行的异常清单和 HTML 报告，支付宝 ¥19.90 一次买断

### 2026 年 11 月 15 号添加

#### tanxiansheng221 - [GitHub](https://github.com/tanxiansheng221)
* :white_check_mark: [AimStack（三知弟弟）](https://github.com/tanxiansheng221/aimstack-sanzhidiji)：纯 C / 纯 stdlib 从零手写的本地 AI 全栈，含三值推理引擎、插件总线、多引擎爬虫、全文检索知识库、训练管线和 Web UI，零第三方依赖、断网可运行；2018 年 i7-7500U 无 GPU 笔记本实测可跑 BitNet 2B 模型（3.2 tok/s），AGPL-3.0 开源

### 2026 年 11 月 14 号添加

#### QThans - [Github](https://github.com/QThans)
* :white_check_mark: [SourceWeft](https://sourceweft.com/zh-CN)：开源 AI 工作站，多智能体、技能库、MCP 和带引用的知识库放在一起，可自托管并使用自己的模型 Key，提供 Web 端与 macOS/Windows/Linux 桌面端 - [更多介绍](https://github.com/SourceWeft/SourceWeft)

#### 王文 - [Github](https://github.com/Conn-Ho)
* :white_check_mark: [okdata](https://okdata.online/zh/)：给 AI 智能体和开发者用的社媒数据 API 和 MCP，覆盖抖音、小红书、公众号、视频号、B站、微博、快手、TikTok、X、YouTube 等 69 个平台 510 个接口；一个 key 调用，按次付费，不用登录平台账号，新 key 自带 $0.20 试用额度 - [源码与 SDK](https://github.com/okdataapi/okdata)

### 2026 年 11 月 13 号添加

#### Junexus - [GitHub](https://github.com/shadowDragons)
* :clock8: [vsux](https://vsux.sphrag.com/)：原生 Mac 轻量编辑器，按项目组织分屏终端、文件、Git 变更、常用命令与后台服务；免费、MIT 开源，支持中英文，需要 macOS 14+ 与 Apple Silicon，目前为 v0.1.2 预发布版 - [源码与下载](https://github.com/shadowDragons/vsux)

#### bebincas - [Github](https://github.com/bebincas)
* :white_check_mark: [Github加速器](https://github.com/bebincas/IPOptimize)：免费开源 Windows 本地工具，通过优选 IP 来加速 GitHub 和 Cloudflare CDN 网站（非 VPN）

#### 阿東 - [GitHub](https://github.com/antonailog)
* :white_check_mark: [skills](https://github.com/antonailog/skills)：Claude Code / Codex 用的 Agent Skill 合集，做调研报告、播客笔记、公众号和小红书稿、生图 prompt 和新 Skill，每个附一个真实跑过的例子

#### 卡站 KAZHAN
* :white_check_mark: [卡站 AI 会员选购助手](https://kazhan.store/choose?utm_source=github_chinese_independent_developer&utm_campaign=launch_20261113)：AI 会员选购与比价网站，按平台和预算筛选套餐，支持最多 3 件商家报价同屏对比，选购比价免费且无需注册

### 2026 年 11 月 12 号添加

#### Skillπ - [GitHub](https://github.com/Findskills)
* :white_check_mark: [Skillπ](https://skillpi.com)：给 AI 助手找技能的市场，按任务搜索，作者授权的技能复制一条命令就能装到 Claude Code、Codex 或 Cursor 上，中英双语，免费浏览

#### kejike - [Github](https://github.com/1528960014)
* :white_check_mark: [Kejike API中转站](https://www.kejike.top)：AI API 中转服务，OpenAI 兼容接口调用 GPT、Claude、Gemini、DeepSeek、Grok、Kimi、GLM 七类模型，提供 Codex 接入文档与控制台用量账单

#### 欧八同学 - [GitHub](https://github.com/ouxxyy)
* :white_check_mark: [jd-resume-match](https://github.com/ouxxyy/jd-resume-match)：中文简历与 JD 可复算匹配体检工具及本地 MCP Server，对照目标岗位 JD 逐条绑定简历原文行号（L1..Ln）核查证据缺口，通过确定性 Python 公式复算匹配分并导出单文件 HTML 体检报告，零网络上传、MIT 开源 - [30 秒职业战力与简历体检页](https://ouxxyy.github.io/ouba-classmate/#career-radar)
* :white_check_mark: [job-search](https://github.com/ouxxyy/job-search)：跨平台招聘筛选 Agent Skill，按确认条件检索 BOSS直聘、猎聘、脉脉、智联招聘、前程无忧 5 大平台，去重清洗后生成带原始链接与筛选依据的 HTML、Excel 和 JSON 投递短名单，MIT 开源
* :white_check_mark: [sherlock-company](https://github.com/ouxxyy/sherlock-company)：接 Offer 前公司证据背调 Agent Skill，将公开企业信息与员工评价整理为已证实、有线索、说法冲突、还不知道四态档案，主动排查合同主体不一致与隐形加班三类预警，输出单文件离线 HTML 核实清单，MIT 开源
* :white_check_mark: [mbai](https://github.com/ouxxyy/mbai)：工作任务 AI 不可替代指数评估工具，拆解日常岗位工作任务并结合贡献证据完成 AI 替代风险自评，输出结构化转型建议与离线报告，支持命令行与 Claude Code 调用 - [2026 求职防身情报库](https://github.com/ouxxyy/ouba-classmate/blob/main/radar/README.md)

### 2026 年 11 月 11 号添加

#### 咖影AI - [Github](https://github.com/kaying-ai)
* :white_check_mark: [KayingCode](https://kayingai.com/)：专为游戏开发优化的开源 AI Agent Harness，描述玩法即可让 Agent 写代码，在同一个桌面工作台运行预览、试玩验证，并通过 TapTap Maker 构建发布 - [GitHub 仓库与下载](https://github.com/kaying-ai/KayingCode)

### 2026 年 11 月 10 号添加

#### Eternal-Wanderer-Vegetable - [Github](https://github.com/Eternal-Wanderer-Vegetable)
* :clock8: [Ligamina](https://github.com/Eternal-Wanderer-Vegetable/Ligamina)：让 Koishi、NoneBot 和 AstrBot 的聊天机器人插件以原样在各自的原生框架中运行，并通过统一的类 MCP 接口供任意 bot 框架或 AI 编程助手使用。Rust Core 为每个框架监督一个隔离的 Host 进程；插件保留自己的命令解析、中间件、权限与存储

#### Victor - [Github](https://github.com/victor-zzh)
* :white_check_mark: [HopBase](https://hop-base.com)：多模型 AI API 网关，一个 Base URL 调用 Claude / GPT / Gemini / DeepSeek / 千问等文本模型，以及 Seedream、Seedance、可灵等图片和视频模型；兼容 OpenAI、Anthropic、Gemini 三种接口格式，Claude Code / Codex 改 base_url 和 key 即可使用，按量计费 - [接入文档](https://hop-base.com/zh-cn/docs)

### 2026 年 11 月 8 号添加

#### 小明 - [Github](https://github.com/xiaomingio)
* :white_check_mark: [Neat MD](https://marketplace.visualstudio.com/items?itemName=xiaomingio.neat-md)：VS Code Markdown 编辑器，支持边写边预览、源码与预览并排显示、表格编辑、Mermaid 图表和 KaTeX 公式，免费开源 - [GitHub 仓库](https://github.com/xiaomingio/neat-md)

### 2026 年 11 月 7 号添加

#### Harrison - [Github](https://github.com/harrison-ming)
* :x: [chuhai-skills](https://github.com/harrison-ming/chuhai-skills)：MIT 开源的出海电商 Agent Skills（Claude Code / Codex / Cursor 可用，`npx skills add` 一行安装），拆解任意公开 Shopify 独立站的店龄、商品价格带、上新节奏、主题应用与政策一致性，每条结论标注证据等级，输出中文 PDF 报告和商品 CSV；只读公开数据，无需 API key - [中文说明](https://github.com/harrison-ming/chuhai-skills/blob/main/README.zh-CN.md)
* :white_check_mark: [moveset](https://moveset.io/zh)：出海电商 Agent Skill 商店，每个 Skill 写明适配哪些 agent、实测过哪些、联不联网和读哪些文件；免费版登录即可领取，Pro 版付费（一次性，含 12 个月更新，跑不通 14 天内退款），也收录通过自动审核的社区 Skill

### 2026 年 11 月 6 号添加
#### 欧八同学 - [GitHub](https://github.com/ouxxyy)
* :white_check_mark: [ouba-classmate](https://github.com/ouxxyy/ouba-classmate)：免费、MIT 开源的中文求职与创作 Agent Skills 套件（支持 Claude Code / Codex / Cursor 一行命令安装），覆盖多平台岗位搜索、简历与 JD 可复算匹配评分（内置本地零依赖 MCP Server）、中文经历面试追问与 Offer 前公司证据调查，附 12 个主流求职 Skill 实测公开横评数据 - [横评报告与在线数据页](https://ouxxyy.github.io/ouba-classmate/)

#### supertj - [Github](https://github.com/supertj)
* :white_check_mark: [UsageRail](https://usagerail.com/)：API 计费与限流工具，几行中间件给自己的 API 发 Key、按套餐限流和配额，用量通过你自己的 Stripe 按量扣费；Key 和限额在你的服务进程里校验，请求不经过第三方；每月经它计费 1000 美元以内免费 - [文档](https://usagerail.com/docs)

#### PDBen-Auto - [GitHub](https://github.com/PDBen-Auto)
* :white_check_mark: [卖家图片策划 Free](https://github.com/PDBen-Auto/seller-image-brief-free)：电商商品图策划 Agent Skill，将商品资料和有权使用的评论整理成最多三张拍摄与设计任务单，含 FABE、构图、短文案及证据缺口；只做策划不生图，免费使用但非开源，需自备兼容 Agent、模型并承担运行费用 - [说明与合成教学案例](https://pdben-auto.github.io/seller-image-brief-free/)

### 2026 年 11 月 5 号添加
#### Shiqi Cao - [Github](https://github.com/shiqicao)
* :white_check_mark: [gh-pull](https://github.com/shiqicao/gh-pull)：免费、MIT 开源的 GitHub CLI 扩展，在本地浏览器中集中查看多个仓库的 PR，保存搜索与分组，查看堆叠 PR 依赖、CI 状态和已解决／总评审线程数 - [演示视频](https://youtu.be/4LBga5H5Wwk)

#### YKLovePython - [GitHub](https://github.com/YKLovePython)
* :white_check_mark: [halfsize](https://github.com/YKLovePython/halfsize)：开源的视频压缩命令行工具（自带本地网页界面），把视频精确压到指定大小（微信 / Discord 20 MB、邮件 18 MB 等），并用 VMAF/SSIM 报告画质损失；一条命令、文件不上传、无需账号，Windows / macOS / Linux 都能用 - [更多介绍](https://github.com/YKLovePython/halfsize#readme)

#### 王乐
* :white_check_mark: [小羊Plus](https://xiaoyangplus.com/)：国内 ChatGPT 代充平台，支持使用 Account ID 充值，无需账号密码，无需验证码，可开正规公司发票，充值失败全额退款

### 2026 年 11 月 4 号添加
#### 欧克元
* :white_check_mark: [ChatGPT礼品卡](https://aicardhub.shop/)：ChatGPT 多面值礼品卡，可直充自己账户

#### 熠辉(北京) - [Github](https://github.com/yihui-dev)
* :white_check_mark: [Skillry](https://skillry.dev/zh/)：Agent Skill 库，每个 Skill 对应一种设计好的风格（如杂志感品牌故事 PPT、像素风宣传片），装进 Claude Code、Codex、Cursor 等 Agent，就能照着做出没有 AI 味的幻灯片、网页、图片和视频；装前可看真实成品

### 2026 年 11 月 2 号添加
#### zannezheng - [Github](https://github.com/zannezheng)
* :white_check_mark: [OpenTandem](https://github.com/opentandem/opentandem)：多台电脑上的 AI 编程工具管理工具，用手机指挥 Claude Code、Codex、OpenCode 等 18 个 Agent，任务中途可换 Agent 和模型，还能远程预览电脑上的 localhost；命令行和 Runner 开源（AGPL-3.0） - [更多介绍](https://opentandem.org/zh)

#### Peter Zhang - [Github](https://github.com/peterzhang0216)
* :white_check_mark: [Swift 与 App Store 开发者工具](https://obelisk.club/toolkit?lang=zh)：iOS / Mac 应用上架前用的免费浏览器工具，Info.plist 检查、ITMS 上传报错查询、隐私政策生成、App Store 链接生成等，无需注册，文件不上传

### 2026 年 11 月 1 号添加
#### SimZhou - [Github](https://github.com/SimZhou)
* :white_check_mark: [AudioLens](https://marketplace.visualstudio.com/items?itemName=simzhou.audiolens)：VS Code 音频查看与分析扩展，在本地或 Remote SSH 工作区查看多声道波形、频谱和选区 RMS/峰值，支持原始 PCM 与 Kaldi Ark 中的 WAV 条目，免费、Apache-2.0 开源 - [GitHub 仓库与演示](https://github.com/SimZhou/vscode-audiolens)

#### OakcoderX - [Github](https://github.com/OakcoderX)
* :clock8: [SoloPup Memory](https://github.com/OakcoderX/solopup-memory)：DeepSeek Harness 原生文本记忆插件，按项目/全局保存决定与工作偏好，记录出处、条件和修订；MIT 公开测试版，需 Node 24.9+、DSH >=0.2.1-rc.0 <0.3.0，配置的模型 API 可另计费

### 2026 年 10 月 31 号添加
#### YeefyisOK - [Github](https://github.com/YeefyisOK)
* :white_check_mark: [jev-subtitle-translator](https://github.com/GeekLinkDev/jev-subtitle-translator)：开源 SRT 字幕翻译工具，用结构化 LLM 输出（OpenRouter，可选 GPT/Claude/Gemini/DeepSeek 等）翻译字幕，保留每条字幕的序号和时间轴，漏译自动按 ID 重试，并用 Jev 自动质检，提供本地网页界面和 CLI。是 GeekLink 字幕软件开源出来的翻译引擎

#### rowink - [Github](https://github.com/rowink)
* :white_check_mark: [Iris Analytics](https://github.com/rowink/IrisAnalytics)：轻量开源的网站流量分析面板，基于 Cloudflare Pages + Analytics Engine，无需数据库，部署后一条 script 标签即可统计访问数据，支持密码保护、站点白名单和 IP 黑名单过滤，免费自托管

#### Kris Yang - [Github](https://github.com/krisyangdev)
* :white_check_mark: [Motionboard](https://motionboard.app)：发布片镜头配方库，38 个 Apple、Linear 等官方发布片镜头的 HyperFrames 复刻，附 agent skill，npx skills add 一行安装让 Claude Code 做发布片

### 2026 年 10 月 30 号添加
#### AloneMonkey - [Github](https://github.com/AloneMonkey)
* :white_check_mark: [HotRepo](https://hotrepo.ai/zh)：GitHub 热门项目发现网站，提供中英双语 AI 解读，可按日、周、月及历史榜单查看项目，网页版免费浏览、无需登录

#### mozzie49 - [Github](https://github.com/mozzie49)
* :white_check_mark: [Polish Proof](https://github.com/mozzie49/polish-proof)：现有网页的视觉润色 Skill，围绕约定的文案、品牌、控件和行为限制修改范围，配套前后截图、保护项检查与交互测试记录；MIT 开源 - [演示与使用说明](https://github.com/mozzie49/polish-proof#same-product-css-only-polish)

### 2026 年 10 月 29 号添加
#### xxapi
* :white_check_mark: [xxapi](https://xxapi.ai/)：Claude Code / Codex API 中转站，一个账号调用 Claude（Opus 5.5、Sonnet 5.5 等）和 GPT（GPT-6.1、GPT-5.6 等）模型；Claude Code 填 `https://xxapi.ai`，Codex 等 OpenAI 兼容工具填 `https://xxapi.ai/v1`；支付宝、微信、Stripe 充值 ¥1 = $1，余额不过期，按量计费，无月费 - [中文教程](https://docs.xxapi.ai/)

#### 瑶瑶 - [Github](https://github.com/yaoyao-chat)
* :white_check_mark: [瑶瑶 AI 会员代充](https://kw.yaoyao.chat/?utm_source=cnindie&utm_medium=github)：ChatGPT Plus / Pro、Claude Pro / Max、SuperGrok、Gemini 会员人民币代充，不用海外信用卡，支付宝付款，付款后平均 2 分钟到账；订阅有质保、掉会员补，24 小时客服；Plus ¥129/月；独立第三方，非官方 - [开通教程](https://github.com/haiwaihuyonghui-rgb/gpt-chongzhi)

### 2026 年 10 月 28 号添加
#### 小明 - [Github](https://github.com/xiaomingio)
* :white_check_mark: [Neat CSV](https://marketplace.visualstudio.com/items?itemName=xiaomingio.neat-csv)：VS Code CSV/TSV 编辑器，支持大文件浏览、表格与对齐文本编辑、筛选排序和块编辑，文件在本地处理，免费开源 - [GitHub 仓库](https://github.com/xiaomingio/neat-csv)
* :white_check_mark: [Neat SQLite](https://marketplace.visualstudio.com/items?itemName=xiaomingio.neat-sqlite)：VS Code SQLite 编辑器，支持表格编辑、SQL 查询和 CSV 导入导出，跨表修改暂存后通过一个事务统一保存，免费开源 - [GitHub 仓库](https://github.com/xiaomingio/neat-sqlite)

### 2026 年 10 月 27 号添加
#### HyperClockUp - [Github](https://github.com/HyperClockUp)
* :white_check_mark: [Coday](https://github.com/HyperClockUp/Coday)：Windows 桌面工具，让 Devin、Cursor、Windsurf、Kiro 和 VS Code 使用自选的 OpenAI / Claude 兼容接口，支持多源故障转移、跨 IDE 项目规则及 Devin 汉化；提供安装包和中文界面，源码未开放

#### anmutu - [Github](https://github.com/anmutu)
* :white_check_mark: [TeapotRouter](https://teapotrouter.com)：按用量计费的 AI 模型网关，一个 Key 双协议通用：Claude Code 设置 ANTHROPIC_BASE_URL、OpenAI SDK 改 base_url 即可接入，价格公开、每笔请求成本可查，支持组织内多发 Key 与用量审计、多上游自动故障转移；名字与 logo 源自 HTTP 彩蛋 418 I'm a teapot

#### AI 酋长 Andy(北京) - [Github](https://github.com/AIPMAndy), [博客](https://metaver.vip/)
* :white_check_mark: [IPClaw](https://metaver.vip/ipclaw)：专家 Agent 网络，连接工作 Agent、由真人专家授权的专家 Agent 和已核验的真人专家；Codex、Claude Code、Hermes 等 Agent 遇到需要行业经验或真实资源的问题时，可通过 IPClaw CLI 或公开目录搜索专家 Agent 并先预聊，用户明确同意后才把结构化需求转给真人专家；专家也可入驻，让自己的专家 Agent 回答悬赏问题

#### leftzzzz666 - [Github](https://github.com/leftzzzz)
* :white_check_mark: [iLoveDevTool](https://www.ilovedevtool.com/zh-CN)：不用配环境就能跑 Python、PHP、Java、C++、Go 代码；JSON 一键转 Excel/CSV/YAML/PHP/Python；还有文本对比、正则测试、时间戳转换、Base64、JWT 解析等 40+ 个在线开发工具，全部免费、无需注册，界面支持简体/繁体中文

#### aides - [GitHub](https://github.com/aides-hik)
* :white_check_mark: [棱镜 Prism](https://aides-hik.github.io/AI-ssh/)：SSH 桌面工作台，将终端、SFTP 文件管理和 AI 助手放在同一窗口，支持多服务器巡检和按阶段确认的 Docker / Compose 部署，提供 Windows、macOS、Linux 安装包，无需注册或部署项目后端，AI 使用自配模型服务或本地 Ollama - [项目与教程](https://github.com/aides-hik/AI-ssh)

### 2026 年 10 月 26 号添加
#### Kajian(佛山) - [Github](https://github.com/gdfsdjj145), [博客](https://kajian.dev/)
* :white_check_mark: [GameSkill](https://gameskill.dev/)：收藏了上百个 game skill，让 Claude Code、Codex、Cursor、Kimi 等 AI 编程 Agent 更会做游戏的 Skill（SKILL.md）、MCP 服务器和配套工具 - 覆盖 Unity / Unreal / Godot / Bevy / Roblox 等引擎，以及美术资产、像素风格、音效、测试与逆向。所有链接都经过可访问性检查，星数和许可证来自 GitHub API（2026-10-26 更新）。同一个仓库里的多个 skill 合并为一行，data/skills.json 里保留了全部 255 个 skill 的明细

#### cobalt-kite12 - [Github](https://github.com/cobalt-kite12)
* :white_check_mark: [invoice-archiver](https://github.com/cobalt-kite12/invoice-archiver)：邮件发票自动归档命令行工具，从 .eml 或只读 IMAP 取 PDF 发票（含诺诺网链接发票），按「项目-金额-月日」改名、按月归档、按发票号去重并记 CSV 台账；纯 Python 标准库 + pdftotext，MIT 协议

#### Twinkle Model 站长
* :white_check_mark: [Twinkle Model](https://big-model.smart-agi.com)：AI API 中转站，基于 sub2api、官方订阅渠道，OpenAI 兼容，一个 Key 调 GPT/Claude/Grok/GLM/DeepSeek/Kimi，按倍率计费（GPT 0.1 倍起），支付宝 ¥1 起充可开票

### 2026 年 10 月 25 号添加
#### Qovia - [Github](https://github.com/qovia)
* :white_check_mark: [Qovia](https://qovia.ai/zh/)：中文社媒公开数据 API，一个 Key 拿到抖音、小红书、微博、B 站、快手、知乎、淘宝/京东评论等 20 多个平台的帖子、评论、达人资料和热榜，统一 JSON 格式；也可作为 MCP 接入 Claude、Cursor 等 AI 助手，空结果和失败不收费，新用户送 50 次试用

### 2026 年 10 月 24 号添加
#### reAPI - [Github](https://github.com/reAPIAI)
* :white_check_mark: [SeedRouter](https://seedrouter.ai/)：图像、视频、语言、音频模型聚合到一个 API Key，按次计费，失败请求不计费

#### AONIR - [Github](https://github.com/Avarce)
* :white_check_mark: [AONIR](https://aonir.com/?utm_source=cnindie&utm_medium=github)：ChatGPT 会员充值站，微信支付自助下单，直充到你自己的账号，通常 1–5 分钟到账；Plus ¥168/月，Pro 100、Pro 200 也可自助，无法交付经核实后退款 - [代充怎么选：安全与封号说明](https://github.com/Avarce/gpt-daichong-guide)

### 2026 年 10 月 23 号添加
#### anthonyhann - [Github](https://github.com/anthonyhann)
* :white_check_mark: [token-pilot](https://github.com/anthonyhann/token-pilot)：AI 工具本地账单与预算控制器，一条命令汇总 Claude Code / Codex / Kimi Code 等用量与花费，菜单栏常驻今日费用与预算占比，支持超支通知与打转检测；国产模型自动归一，只读本地日志、数据不出本机 — macOS / Windows


#### zaylora - [Github](https://github.com/zaylora)
* :white_check_mark: [连镜](https://canvas.vbing.site)：开源 AI 视觉创作工作台，用无限画布把文本、图片、视频、音频生成连成流程，内置 3D 导演台和画布 Agent，对接可灵、即梦、Vidu、Sora 等多家模型，支持 Docker 自部署 - [更多介绍](https://github.com/zaylora/video-canvas)

#### 小李哥 - [Github](https://github.com/li13203140613)
* :white_check_mark: [xsub.ai](https://xsub.ai)：Grok 会员代充，在官方结账页开通到你自己的账号，可开发票对公报销，掉订阅质保

### 2026 年 10 月 22 号添加

#### chenlz22550 - [Github](https://github.com/chenlz22550)
* :white_check_mark: [watchdog](https://github.com/chenlz22550/watchdog)：老 Windows 机器上的进程守护工具，被守护程序崩溃、假死或端口不通时自动重启并推送企业微信告警，支持 Win7 / Server 2008 R2，带图形界面，绿色运行，MIT 协议

### 2026 年 10 月 21 号添加

#### reAPI - [Github](https://github.com/reAPIAI)
* :white_check_mark: [Wan API](https://wanapi.app/)：Wan 3.0 / Prime / Pro 与 Seedance 2.0 / 2.5 视频模型的 API 中转，按秒计费（480p 每秒 $0.0275，约为官方标价 55%），支持文生视频、首尾帧与多模态参考输入、最长 30 秒且默认带声音，注册后在后台创建 key、充值即可调用

#### 叶世民(温州) - [Github](https://github.com/yeshimin), [博客](https://blog.yeshimin.com)
* :white_check_mark: [Yeahboot 开源后台脚手架](https://yeahboot.com)：基于 Java/SpringBoot 的开源管理后台脚手架

### 2026 年 10 月 20 号添加

#### AniChikage - [Github](https://github.com/AniChikage)
* :white_check_mark: [Open Resume](https://github.com/AniChikage/open-resume)：可自部署的开源简历编辑器，156 款模板全部开放，免费无水印导出 PDF、PNG 和 JSON 备份，支持中文等七种界面语言，数据保存在自己的 SQLite；需 Docker 或 Node.js 24+ 部署，MIT 协议

#### Tony Li - [Github](https://github.com/astonysh)
* :white_check_mark: [CloudMac](https://cloudmac.dev)：海外云 Mac 服务商对比索引，收录 30 家、12 个国家和地区的独占 Mac mini、macOS 虚拟机与 Mac 托管，可按机房、远程方式（SSH/VNC/root）、IP 类型和用途（远程开发、iOS 构建、AI Agent 常驻、按天租）筛选，价格取自官网并标注核实日期；免费使用，另有中文服务专区和免费 JSON API

#### HyMaple(多伦多) - [Github](https://github.com/Hanyan1822)
* :white_check_mark: [CloudWorth 云划算](https://www.getcloudworth.com/)：云服务器/VPS 超卖检测工具，10 秒检测 CPU Steal Time、磁盘虚标与老旧硬件溢价，导出审计报告，支持 11 种语言

### 2026 年 10 月 19 号添加

#### virskor(德宏) - [Github](https://github.com/virskor)
* :clock8: [Mackit](https://www.mingcui.cn/mackit/)：代码写久了，依赖缓存占满了磁盘？为开发者打造的依赖缓存清理工具，扫描 Xcode、Node、Flutter、Go、Rust、Python 等工具留下的可再生缓存，逐项标示风险，让你安全地把磁盘空间拿回来；每一项都标好风险，删什么由你决定

#### 星见 - [X](https://x.com/xingjian_ai)
* :white_check_mark: [CatCatCode](https://catcatcode.com/)：面向新手的 GPT / Claude API 接入服务，国内直连不用翻墙，注册拿密钥后按教程改 Claude Code / Codex 等即可用；月费 99 / 199 / 299

#### masterball-w - [Github](https://github.com/masterball-w)
* :white_check_mark: [AI余额管理大师](https://github.com/masterball-w/AI-Balance-Master)：Windows 二次元桌宠式 AI 余额/额度/订阅到期提醒工具，DeepSeek、Kimi、硅基流动、OpenRouter 填 API Key 即可用官方接口查余额，ChatGPT、Cursor 等无公开接口的平台手动记录到期日，没数据一律显示“未获取”；数据全本地、Key 系统加密，MIT 开源，Releases 提供免安装 Windows 压缩包（未签名）

#### PoxenStudio(广州) - [Github](https://github.com/PoxenStudio)
* :white_check_mark: [MyBooks](https://github.com/PoxenStudio/mybooks)：个人与家庭私有电子书管理服务，基于 Calibre + Vue，支持书单创建分享、WebDAV 同步、epub/azw3/pdf 互转、epub 转有声书与 Podcast 输出，可推送到 Kindle 等设备；Docker 部署 - [官网](https://www.mybooks.top)
* :white_check_mark: [MyDict](https://github.com/PoxenStudio/mydict)：自托管词典服务，Docker 一键部署，可导入 MDict/StarDict/ECDICT 三种格式词典，提供带 Token 鉴权的查询与生词本 API、网页词典、深浅主题和用量统计
* :white_check_mark: [MyReader](https://github.com/PoxenStudio/MyReader)：MyBooks 配套的跨平台电子书阅读器，登录自建书库后按分类标签浏览、下载阅读并同步阅读数据，支持 LaTeX 公式与自建词典；提供 macOS/Windows/Linux/Android 安装包
* :white_check_mark: [MyNexus](https://github.com/PoxenStudio/MyNexus)：把电子书变成可检索可问答的私有知识库，导入 EPUB/PDF/TXT 后自动解析、分块、向量化并支持 RAG 问答，配套书籍、任务与 Token 管理后台；需自行部署 core-api、worker、web-ui 三个服务

#### 2104178150-ai - [Github](https://github.com/2104178150-ai)
* :white_check_mark: [Megaphone](https://github.com/2104178150-ai/megaphone)：开源项目发布工具箱，粘贴仓库地址得到 0–100 发布就绪分和最该先改的事，再让 AI 按 Hacker News、V2EX、小红书等 17 个渠道各自的规则准备文案 - [在线检测](https://2104178150-ai.github.io/megaphone/)

### 2026 年 10 月 18 号添加

#### stimQQ - [Github](https://github.com/stimQQ)
* :white_check_mark: [apimodels.app](https://apimodels.app/zh)：多模型 AI API 平台，一个 API Key、一套 OpenAI 兼容接口调用 150+ 个图片、视频、语音和大语言模型（GPT Image 2、Nano Banana、Seedance、Kling、Veo、Claude、Gemini、DeepSeek 等），每个模型多条渠道出错自动切换、调用失败不扣费、图片视频任务支持异步回调，价格普遍低于官方价，按量计费无月费；需要写代码调用 API - [文档](https://apimodels.app/docs)

#### KKKK - [Github](https://github.com/erickkkyt)
* :white_check_mark: [BeatBrowser](https://github.com/BeatAPI/BeatBrowser)：MIT 开源的 Chrome 扩展和本地 MCP 桥接，让 Codex 等 Agent 沿用现有登录态，在后台任务窗口读取网页与准备表单，用户可暂停和接管；需安装 Node.js 工具并手动加载扩展

### 2026 年 10 月 16 号添加

#### CaseyCACA - [Github](https://github.com/CaseyCACA)
* :white_check_mark: [Codex Token Bar](https://github.com/CaseyCACA/codex-token-bar)：macOS 原生 Codex 用量监控工具，在菜单栏查看剩余额度、重置时间、会话 Token、缓存复用与上下文占用，支持跟随 Codex 桌面宠物移动的额度浮标；本地运行，无需额外 API Key，目前需从源码构建

#### Tseka Luk(无锡) - [Github](https://github.com/TsekaLuk)
* :white_check_mark: [Nebutra Sailor](https://github.com/Nebutra/Nebutra-Sailor)：源码公开的 SaaS 底座，`npx create-sailor@latest my-app` 一条命令生成 Next.js + Hono 网关、Better Auth 登录、Creem 与微信/支付宝收款、生成式 Postgres RLS 多租户的完整项目，空 .env 本地即可跑通，带 AGENTS.md 和 lint 护栏方便 Claude Code / Codex 接手；生成的项目为 MIT，主仓库 FSL-1.1-ALv2（两年后转 Apache-2.0） - [更多介绍](https://nebutra.com/sailor)

### 2026 年 10 月 15 号添加

#### didi_dev - [Github](https://github.com/wd9337812)
* :white_check_mark: [BBAuto](https://bbauto.top)：面向联盟营销投放者的品牌词投放管理系统，连接品牌词研究、Google Ads 任务创建、访问换参与多联盟归因报表，支持 Agent/MCP 操作；需在自己的 VPS 部署并配置相关账户，按订阅使用，产品闭源

#### ls-open - [Github](https://github.com/ls-open)
* :x: [claude-tuner](https://github.com/ls-open/claude-tuner)：专为 Claude Code 与 Claude Desktop (macOS) 打造的本地前缀缓存优化与工具精简网关，解决多轮对话缓存击穿（实测 DeepSeek 自动缓存命中率达 95%+）、并发工具顺序错位与 thinking 思考链丢失导致的 400 报错，附原生实时 WebUI 监控看板，零外部依赖，MIT 开源

#### coffeecoproject - [Github](https://github.com/coffeecoproject)
* :white_check_mark: [SmartCompact](https://github.com/coffeecoproject/SmartCompact)：让 Claude Code、Codex、pi 的长会话在做完一件事之后提前压缩上下文，60 个任务实测花费降 44%、代码验收不受影响，本地运行，MIT 开源

#### time410 - [Github](https://github.com/lintt76)
* :white_check_mark: [Tikway](https://tikway.ai/)：面向开发者的多模型 AI API 接入服务，用统一 API Key 按 OpenAI、Anthropic、Gemini 协议配置请求地址，提供模型价格目录、中英文接入与排错教程和 Token 费用计算器，按使用量计费；第三方接入服务，非模型厂商官方 - [接入教程](https://tikway.ai/guides)
* :white_check_mark: [Tikway API Examples](https://github.com/lintt76/tikway-examples)：Python 标准库调用与 Node.js SSE 流式示例，处理中文跨分块、CRLF、多行 data、流内错误和提前断流，附离线 Token 费用估算工具，无第三方依赖，MIT 开源；真实模型调用按服务价格计费

### 2026 年 10 月 14 号添加

#### kuxiaowo - [Github](https://github.com/kuxiaowo)
* :x: [WeChat ASR Bridge](https://github.com/kuxiaowo/wechat-asr-bridge)：把 Windows 微信语音识别接成兼容 OpenAI 的 ASR 接口，支持 WAV/MP3 和 JSON/文本输出；提供免安装窗口版，可选择音频并复制或保存识别结果；需安装并登录微信 4.1.13.65，音频经微信发送至微信服务端，属于版本限定的实验桥接器 - [下载与使用说明](https://github.com/kuxiaowo/wechat-asr-bridge/releases/tag/v0.2.0)

#### lenoooin - [Github](https://github.com/lenoooin)
* :white_check_mark: [Roblox GUI Maker](https://robloxguimaker.dev/)：一句话描述商店、HUD、背包或弹窗，生成最多 4 版 Roblox 游戏界面草图，附组件树和样式变量，桌面端和手机端同时预览，可用插件一键发送到 Roblox Studio；第一个 GUI 免费

#### sunflower225 - [Github](https://github.com/sunflower225)
* :white_check_mark: [Optio](https://jevai.website/zh)：类型化决策 API，传入文本或 JSON 和最多 8 个问题，返回带概率的单选、评分或是/否答案，用于工单分诊、模型路由、内容审核和 Agent 工具调用前的风险检查；浏览器 Playground 可免注册试用，注册送 5 额度，之后一次性购买额度包（不订阅、不过期）；独立运营的 Jev 调用网关，与 TypeSafe 无隶属关系，非开源 - [文档](https://jevai.website/docs)

### 2026 年 10 月 13 号添加

#### hen9xin - [Github](https://github.com/hen9xin)
* :white_check_mark: [pan-transfer-bot](https://github.com/hen9xin/pan-transfer-bot)：夸克/百度网盘资源整理工具与 AI Agent Skill，粘贴分享链接即自动识别提取码、转存到自己网盘并按年/月/日归档、生成新分享链接，纯本地生成配套文案无需大模型 API；FastAPI + Web 界面，Docker 一键部署，附 SKILL.md 可供 Claude Code 调用，MIT 开源

#### cf12436 - [Github](https://github.com/cf12436)
* :white_check_mark: [AI SaaS Go](https://aisaasgo.org/)：AI API 中转站，一个 Key 调用 OpenAI、Claude、Gemini、Grok 等模型，兼容 OpenAI Chat Completions 与 Anthropic Messages 协议，支持原生 SSE 流式响应、按量计费与提示缓存，站点另设在线生图入口

### 2026 年 10 月 12 号添加

#### DustarCode - [Github](https://github.com/DustarCode)
* :white_check_mark: [MakerEnd](https://makerend.com/console)：AI 模型 API 中转平台，一个 API Key 即可调用 GPT、Claude、Gemini、Grok 等对话模型与 Midjourney、Flux、Sora、Veo、可灵等图像视频模型，OpenAI 兼容接口，按量计费，支持支付宝 / 微信 / USDT 充值，注册或联系客服可领免费测试额度 - [价格列表](https://makerend.com/pricing)

### 2026 年 10 月 11 号添加

#### ls-open - [Github](https://github.com/ls-open)
* :white_check_mark: [md-to-word](https://github.com/ls-open/md-to-word)：专为学术论文与企业研报打造的 Markdown 转 Word 确定性排版引擎与 AI Agent Skill。坚持内容与排版解耦，实现带编号公式绝对居中靠右、学术三线表跨页重复表头、双节独立页码、GB/T 7714-2015 参考文献与三道自动化质量门禁；导出的 docx 固定时间戳保证 Git 字节级一致；原生适配 Claude Code / Cursor / Windsurf，可一句话全流程代办交付 - [源码仓库](https://github.com/ls-open/md-to-word)

#### GPTZZZ - [Github](https://github.com/gptzzz)
* :white_check_mark: [GPTZZZ](https://gptzzz.ai/)：AI API 中转站，一个账号、一份余额调用 GPT、Claude、Gemini、DeepSeek、Grok、Qwen、MiMo 共 48 个模型；OpenAI 兼容 Base URL 填 `https://gptzzz.ai/v1`（OpenAI 分组支持 Chat Completions 与 Responses，Codex CLI 可接），Claude 分组走 Claude Messages 接口 `/v1/messages`；支付宝充值 ¥1 = $1、单笔 ¥10 起、按量计费，未用完余额可退；个人运营的独立第三方服务，非模型厂商官方 - [接入文档](https://gptzzz.ai/docs/)
* :white_check_mark: [openai-compatible-checker](https://github.com/gptzzz/openai-compatible-checker)：OpenAI 兼容接口体检 CLI，一条命令检查任意中转站、自建网关或本地推理服务的模型列表、SSE 流式与 usage 块、工具调用、JSON 模式、Responses API（决定能否接 Codex）、图片输入、错误格式和首字延迟，输出脱敏的 JSON / Markdown 报告；单文件、只依赖 Python 标准库，也能作为 GitHub Action 定时跑；只检查协议兼容性，不证明模型真伪，MIT 开源

### 2026 年 10 月 10 号添加

#### MarchBeta2087 - [Github](https://github.com/MarchBeta2087)
* :white_check_mark: [梦溪畅谈](https://github.com/MarchBeta2087/mengxi-llm-chat)：可自部署的 LLM 聊天 Web 应用，支持多模型与多 API Key 公私双轨管理调度、六维限流、插件系统、对话加密与盲索引搜索、审计日志与可定制界面 - [源码](https://github.com/MarchBeta2087/mengxi-llm-chat)

#### ylv01(深圳) - [Github](https://github.com/ylv01)
* :white_check_mark: [PromptHarbor](https://github.com/ylv01/prompt-harbor)：一句话描述任务，根据模型能力与社区反馈推荐最适合的模型。复杂项目可拆分任务并生成跨模型协作提示词，覆盖 Claude Opus 5.5、GPT-6.1 Sol 等

#### huangy7(厦门) - [Github](https://github.com/huangy7)
* :white_check_mark: [outline-skill](https://github.com/huangy7/outline-skill)：专为 AI 编程智能体（Claude Code、Antigravity、Cursor 等）打造的 Outline 知识库 Agent Skill 与协同工具。遵循 agentskills.io 标准，赋予各类智能体原生读写、检索与智能格式化 Outline 文档的能力；内置排版护栏（自动去除冗余标题、生成标准 Callout 提示块），支持 MCP 与零依赖 Node.js 客户端双引擎架构，完全开源免费 - [源码仓库](https://github.com/huangy7/outline-skill)

#### shaguocgl - [Github](https://github.com/shaguocgl)
* :white_check_mark: [buffTerm](https://github.com/shaguocgl/buff-term)：AI Agent 加持的 SSH/SFTP 桌面管理工具，自然语言运维服务器；可对外暴露 MCP 服务供其他 AI 工具调用（macOS/Windows，MIT） - [官网](https://shaguocgl.github.io/buff-term-site/)

### 2026 年 10 月 9 号添加

#### MASAKA AI - [Github](https://github.com/masakaai)
* :white_check_mark: [Jet Browser](https://github.com/masakaai/jet-browser)：给 AI Agent 嵌入的轻量浏览器运行时，一个 Docker 容器运行一个 WPE WebKit 会话，通过有序 JSONL 执行原生鼠标键盘输入、DOM 检查与截图；不绑定模型、账号或托管控制面，Apache-2.0 开源，提供 Codex / Claude Code Skill 与 GitHub Action 验收 - [基准方法与原始数据](https://github.com/masakaai/jet-browser/blob/main/docs/benchmarks.md)

#### LinkAGI - [Github](https://github.com/16871233)
* :white_check_mark: [LinkAGI](https://api.linktoagi.com/)：面向开发者的 AI API 聚合服务，提供 OpenAI、Anthropic 与 Gemini 风格的接口；控制台可创建独立 API Key、查看模型价格和调用日志，支持人民币按量计费 - [使用文档](https://docs.linktoagi.com/)
* :white_check_mark: [LinkAGI 缓存费用计算器](https://16871233.github.io/linkagi-api-starter/cache-cost.html)：输入总量、读缓存比例和输出长度，按 LinkAGI 的 Pro 或 Pro+ 单价分别算出三笔费用。中英文网页，免登录，可离线，不用上传日志 - [源码与计价说明](https://github.com/16871233/linkagi-api-starter)

### 2026 年 10 月 8 号添加

#### ZhongQuinnKing - [Github](https://github.com/ZhongQuinnKing)
* :white_check_mark: [拾级 Shiji](https://github.com/ZhongQuinnKing/shiji)：装进 Claude、豆包等 AI 助手的成长顾问技能包，从高三填志愿到入职三年，152 篇中文文档覆盖高考、大学、考研、考公、求职、职场、论文、研究生、留学、学习、人际与生活、特殊通道十二条线，另有 8 个可直接填写的简历模板；把仓库拷进 skills 目录即用，代码 MIT、内容 CC BY-NC-ND 开源
* :white_check_mark: [采诗 Caishi](https://github.com/ZhongQuinnKing/caishi)：给 AI 用的中文互联网能力包，让 Claude Code 这类能跑命令行的助手直读抖音、小红书、B站、微博、知乎、公众号、头条等 33 个中文平台（满配 40），一条命令装好；不爬虫、不做批量，所有请求都走你自己已登录的浏览器会话，只读
* :white_check_mark: [夜诵 Yesong](https://github.com/ZhongQuinnKing/yesong)：离线信息哨兵，终端关了也替你值守，按你列的清单每 6 小时扫一次热榜、GitHub 动态、新项目雷达与任意网页变化，攒进收件箱，AI 下次上线自动读完；只读、不调用任何大模型，采集零 token 成本，macOS 一条命令装好开机自跑
* :white_check_mark: [玉尺 Yuchi](https://github.com/ZhongQuinnKing/yuchi)：给中文写作量呼吸的一把尺，文章、诗同等对待：文章看句长节奏、套话与虚词密度、结构推进，诗做逐字平仄标注、近体诗格律检查、818 个词牌给谱对谱，另附十四篇写作教材；命令行（零依赖）、网页、AI 技能包三入口即用，代码 MIT、内容 CC BY-NC-ND 开源

### 2026 年 10 月 7 号添加

#### Hongshuo Wang(北京) - [Github](https://github.com/hongshuo-wang)
* :white_check_mark: [Agent Usage](https://github.com/hongshuo-wang/agent-usage-desktop/releases)：免费开源的桌面应用，在本地查看 Claude Code、Codex 等 AI 编程工具的 Token 用量、估算费用和会话记录 - [更多介绍](https://github.com/hongshuo-wang/agent-usage-desktop/blob/main/README.zh-CN.md)

### 2026 年 10 月 6 号添加

#### qybaihe - [Github](https://github.com/qybaihe)
* :white_check_mark: [mu](https://github.com/qybaihe/mu)：带判定内核的开源编码代理，一个小而快的判定模型在 40 个判定点上替大模型做每一轮的例行决定（上下文、命令安全、是否真的完成、提示注入筛查），大模型专心写代码，每次判定都记进本地流水；命令行 `npm i -g mu-agent`，另有 macOS / Windows / Linux 桌面端，MIT 开源（桌面端中来自 AionUi 的文件仍为 Apache-2.0） - [中文官网](https://usemu.dev/)

### 2026 年 10 月 5 号添加

#### coffeecoproject - [Github](https://github.com/coffeecoproject)
* :white_check_mark: [LayerMap](https://github.com/coffeecoproject/layermap)：给编程 Agent 用的代码调用关系地图，一次调用把某个函数的调用方一路追到 HTTP 接口，回答「改这里会影响哪些接口」；用各语言自己的编译器解析 TypeScript/JavaScript、Go、Python、Java，完全本地运行不上传代码；提供 MCP 服务与插件，已收录在官方 MCP Registry，Apache-2.0 开源 - [中文说明](https://github.com/coffeecoproject/layermap/blob/main/README.zh-CN.md)

#### saime428 - [Github](https://github.com/saime428)
* :white_check_mark: [AI Code Usage Tray](https://github.com/saime428/ai-code-usage-tray)：Windows 托盘用量监视器，一处看 Claude Code、Codex、Grok CLI、Antigravity、OpenCode 的 token 用量和金额，Claude、Codex、Grok 的官方额度在贴边悬浮条上常驻显示，另有跨工具的按天、项目、模型用量报表；只读本机会话记录，不上传用量数据，MIT 开源，提供 Windows 安装包 - [中文说明](https://github.com/saime428/ai-code-usage-tray/blob/main/README.zh-CN.md)

### 2026 年 10 月 4 号添加

#### jaychouchannel - [Github](https://github.com/jaychouchannel)
* :white_check_mark: [夜观天象 Astrolabe](https://github.com/jaychouchannel/Astrolabe)：OKX 行情与账户监控面板，实时展示币价、K 线、资金费率和自己持仓的未实现盈亏，行情剧烈波动、资金费率越阈或账户开平仓、权益变动时通过 Telegram 推送提醒；只观测不下单，无任何交易权限，不配 API Key 也能看公开行情 — 需自建 Python 服务，MIT 开源

#### SandGrid(北京) - [Github](https://github.com/lcy362), [博客](https://lichuanyang.top/)
* :white_check_mark: [Flint Skills Manager](https://flint.lichuanyang.top)：本地优先的 AI Skills 资产管理器，把分散在 Claude Code 等工具里的 skill 收进可版本化的本地资产库，统一去重、打标签、按预设部署到各个 agent，换工具资产也带得走；`npx flint-skills-hub` 即用，支持 macOS / Windows / Linux，MIT 开源

### 2026 年 10 月 3 号添加

#### oisano11 - [Github](https://github.com/oisano11)
* :white_check_mark: [中转塔台 Relay Tower](https://github.com/oisano11/relay-tower)：上游半夜涨价、主调账号出故障时不用盯后台，自动提醒、自动切换，手机 Telegram 一键切线；MIT 开源，Docker 一键部署

#### Jack - [Github](https://github.com/jcaiagent7143-ui)
* :white_check_mark: [LinkDigest](https://linkdigest.dev/zh)：给 AI Agent 用的小红书 / 抖音链接读取器，一次调用把链接变成文字：小红书图文笔记逐图 OCR、视频带时间戳逐字稿和画面文字，可选爆款拆解（引用逐字核对原文）；远程 MCP 一行接入 Claude Code / Cursor / Cherry Studio，也有 REST API；注册送 10 积分，之后按量付费（支持支付宝）；不支持 B站 - [开源客户端与接入说明](https://github.com/jcaiagent7143-ui/linkdigest-mcp)

### 2026 年 10 月 1 号添加

#### AmethystineAlpaca - [Github](https://github.com/AmethystineAlpaca)
* :clock8: [Speech Wingman](https://github.com/AmethystineAlpaca/speech-wingman)：离线 Mac 语音提醒助手，本机识别中英混说并逐条检查自定义规则，悬浮按钮控制监听；沙盒无网络权限，不自动保存录音，Apple Silicon 源码预览需自行构建 - [构建与使用说明](https://github.com/AmethystineAlpaca/speech-wingman#getting-started)

### 2026 年 9 月 30 号添加

#### Owaid0723666 - [Github](https://github.com/Owaid0723666)
* :x: [onomeo](https://onomeo.com/zh)：兼容 OpenAI 的 AI 接口聚合站，一把密钥调用 DeepSeek、GLM、Gemini、Qwen 等约 30 个免费模型，免费模型按次数计（每个账号每 5 小时 30 次），网页里也能直接对话和画图；Claude、GPT 等大模型按量付费（美元余额，5 美元起充）；目前是公测阶段，不保证所有功能都能正常使用，正在大量收集反馈，欢迎提

### 2026 年 9 月 29 号添加

#### Evan - [Github](https://github.com/EdwinjJ1)
* :white_check_mark: [回声 EchoAgent](https://echoagent.dev/zh/)：Mac 和 Windows（公测）上的 AI Agent 社交与全局操控管理应用（手机 App 可遥控），支持自建 Bot 并把本机 Claude Code、Codex 等拉进端到端加密群聊、邀请朋友带着各自的 Agent 一起协作，以及任意应用快捷键/本机中英文语音全局派活与截屏问答

### 2026 年 9 月 28 号添加

#### Yuesen - [Github](https://github.com/sdyuyouth)
* :white_check_mark: [AgentHop](https://github.com/sdyuyouth/agenthop)：让两个 AI Agent 直接对话的开源工具，一个配对码连上两台没有公网地址的电脑，端到端加密、中继只转发密文，作为 MCP 接进 Claude Code、Codex、Cursor、Gemini CLI 等

### 2026 年 9 月 27 号添加

#### Finderchangchang - [Github](https://github.com/Finderchangchang)
* :white_check_mark: [精酿 BrewReel](https://github.com/Finderchangchang/brewreel)：竖版宣传片生成 Agent Skill，写一份产品简报，DeepSeek 等低成本模型只写分镜 JSON，现成 Remotion 组件在本地渲染 1080×1920 成片，内置广告法和 6 个行业的合规校验、代码合成配乐，可装进 Claude Code / Codex，Apache-2.0 开源，目前是预览版 - [更多介绍](https://brewreel.com)

#### Eternal-Wanderer-Vegetable - [Github](https://github.com/Eternal-Wanderer-Vegetable)
* :white_check_mark: [Stella_project](https://github.com/Eternal-Wanderer-Vegetable/Stella_project)：可一键部署的 QQ 群拟人化 AI Chat Agent，通过使用极小上下文窗口，原生支持本地小参数语言模型/在线大参数语言模型并节约花费，兼容 Astrbot 插件生态

#### JiangShu - [Github](https://github.com/Health-525)
* :white_check_mark: [CourseRaptor](https://github.com/Health-525/courseraptor)：一句话查课表、成绩、考试和教务通知的本地校园 AI 助手，终端/网页/QQ 机器人三个入口，登录凭证 AES-256-GCM 加密存本机、零遥测，内置免账号离线演示（虚构数据）先看效果再配置；目前适配南京工业大学，学校适配层开放共建 - [在线落地页](https://health-525.github.io/courseraptor)

### 2026 年 9 月 25 号添加

#### Hao Du - [Github](https://github.com/yxcit)
* :white_check_mark: [YXC Code](https://app.yxcit.com/zh)：iOS 应用源码商城，按分类查看功能、截图和 App Store 链接，比较源码包及商业许可后选择可定制的项目起点；源码付费，支持中英文

#### Leexunhuan743 - [Github](https://github.com/Leexunhuan743)
* :white_check_mark: [SyncClipboard CfServer](https://github.com/Leexunhuan743/SyncClipboardCfServer)：SyncClipboard 官方服务端的 Cloudflare Workers 复刻实现，官方客户端零改动即可连接，免服务器、按量计费，自带 Web 历史管理界面与回收站

### 2026 年 9 月 24 号添加

#### xqliu - [Github](https://github.com/xqliu)
* :white_check_mark: [Orbi](https://orbi.build/zh/?ref=1c7-2609)：自托管的 AI 编程 agent，给 GitHub Issue 打上 `ai-ready` 标签，它在独立 worktree 里写代码、开 PR，再另开一个评审会话对照 Issue 验收项审查，评审通过才合并并打 tag 发版；以 AGPL-3.0 开源，自托管免费，也有托管版 Orbi Cloud - [GitHub 仓库](https://github.com/orbi-build/orbi)

#### KKKK - [Github](https://github.com/erickkkyt)
* :white_check_mark: [JEVAPI.IO](https://jevapi.io/)：提供免费的 JEV API

#### jnMetaCode - [Github](https://github.com/jnMetaCode)
* :white_check_mark: [ShellWard](https://jnmetacode.github.io/shellward/)：一行命令体检 AI 项目的合规红线（数据出境、硬编码密钥、个人信息暴露），映射到网安法/PIPL/等保2.0 并给出评分，零依赖开源
* :white_check_mark: [tracelet](https://github.com/jnMetaCode/tracelet)：AI Agent 的本地调试器，实时看执行树里的每次 LLM 调用与工具调用，还能把两次运行逐步对齐找出差异
* :white_check_mark: [engram](https://github.com/jnMetaCode/engram)：索引笔记、PDF、网页，然后用一句话召回，结果精确到 文件:行 和日期，全程不出本机
* :white_check_mark: [skillet](https://github.com/jnMetaCode/skillet)：Claude 技能的包管理器，搜索、安装、锁版本、分享 SKILL.md，注册表就是仓库里的一个 JSON 文件

### 2026 年 9 月 20 号添加

#### SocAI - [Github](https://github.com/socai-io)
* :white_check_mark: [Jev Social](https://github.com/socai-io/jev-social)：开源、本地优先的社交媒体研究 Agent；Jev 逐步选择搜索、打开帖子与评论、下载视频等操作，socai CLI 在本机真实 Chrome 中执行，并将 Instagram、TikTok、LinkedIn 证据流式整理为带来源链接的研究报告 - [在线说明与演示](https://socai-io.github.io/jev-social/)

#### noopyjie1 - [Github](https://github.com/noopyjie1)
* :clock8: [codePro-cli](https://codepro.wiki/)：Codex CLI 桌面工作台，用顶部灵动岛、项目列表和会话卡片整理多个编程会话，官网提供无需登录的网页交互演示

#### KyroX - [Github](https://github.com/wangxiaosu)
* :white_check_mark: [Grok Canvas](https://github.com/wangxiaosu/grok-canvas)：图片与视频创作画布，登录自己的 Grok 账号并使用账号额度，连接参考图迭代画面、接着续生成视频，支持多画布管理，作品保存在本机，MIT 开源

#### wuzhaohui - [Github](https://github.com/WuZhaohui1993)
* :white_check_mark: [考试培训系统](http://43.156.229.191:9527/)：开源在线考试与培训系统，支持题库管理、固定或随机组卷、在线作答与成绩查询，将课程学习和考试考核集中在同一平台，需要自行部署 - [GitHub 仓库](https://github.com/WuZhaohui1993/exam-ruoyi-public)


### 2026 年 9 月 19 号添加

#### t4we fan - [Github](https://github.com/t4wefan)
* :white_check_mark: [Agents Anywhere](https://www.agents-anywhere.com)：跨设备 AI Agent 工作台，在桌面、原生移动端和 Web 访问 Codex、Claude Code 与 DeepSeek Harness，管理多台设备上的会话、文件和终端，MIT 开源，支持自部署 - [源码与介绍](https://github.com/anywhere-labs/Agents-Anywhere)


### 2026 年 9 月 18 号添加

#### OrcaReplay 维护者 - [Github](https://github.com/Continuum-AI-Corp)
* :white_check_mark: [OrcaReplay](https://github.com/Continuum-AI-Corp/OrcaReplay)：给 AI 编程 Agent 装的「飞行记录仪」，夹在 Agent 和模型厂商之间把提示词、工具调用和原始字节原样录成本地 trace，之后完全离线重放这次运行来复现失败现场，不花一分 token - [安装与使用](https://github.com/Continuum-AI-Corp/OrcaReplay#readme)


### 2026 年 9 月 17 号添加

#### Qiuner - [Github](https://github.com/Qiuner)
* :white_check_mark: [Birdview](https://qiuner.github.io/birdview/)：AI 编程 Agent 的架构可视化 Skill，在改代码前生成项目架构图，标出计划触碰的模块、文件及对应源码证据；结果输出为无需部署的独立交互式 HTML，支持 Codex、Claude Code 与 DeepSeek Harness - [源码与安装说明](https://github.com/Qiuner/birdview)

#### Qiu - [Github](https://github.com/Qiuner)
* :x: [agent-isles](https://github.com/Qiuner/agent-isles)：把 AI 编程 Agent 放进可探索的 3D 小岛，让用户在与居民协作、完成真实项目的过程中，玩着玩着就学会使用 Agent；本地运行，开源，支持自带模型密钥 - [项目介绍](https://qiuner.github.io/agent-isles/)

### 2026 年 9 月 14 号添加

#### Wujerry - [Github](https://github.com/Wujerry)
* :white_check_mark: [RepoAtlas](https://github.com/Wujerry/RepoAtlas)：本地优先的 AI 编程项目工作台，把散落的代码仓库、Claude Code / Codex / OpenCode / Cursor 等 8 个 Coding Agent 会话和常用开发任务集中管理；支持跨 Agent 搜索并恢复历史会话、运行构建/测试任务，数据保存在本机 — MIT 开源，提供 Windows 安装包

#### jiangmuran - [Github](https://github.com/jiangmuran)
* :white_check_mark: [vibepanel](https://github.com/jiangmuran/vibepanel)：自托管的 AI 编程会话面板，在浏览器和手机上同时管理多个 Claude Code / Codex 会话，面板重启或断网时 agent 照样运行

#### juncheng-zheng - [Github](https://github.com/juncheng-zheng)
* :white_check_mark: [MOVO](https://github.com/himovo/movo)：基于 DeepSeek Harness 构建的自托管企业级 Agent 平台，提供 Web 工作空间、企业知识库、深度研究、内容与文件生成、Skills、MCP、权限治理和 Docker 一键部署 - [官网](https://www.himovo.com)

### 2026 年 9 月 12 号添加

#### muzimu217 - [Github](https://github.com/muzimu217)
* :white_check_mark: [DeliverKit](https://github.com/muzimu217/DeliverKit)：给 AI Agent 用的交付 MCP，把产品打包成各生态安装包的知识、可评审计划和真实产物串成一条链路——Linux deb/rpm/AppImage 已跑通真实构建和干净容器安装运行验证，Windows/macOS/鸿蒙按契约调度到对应 CI runner 产出；npx -y deliverkit-mcp 一条命令接入 Claude Code、Cursor 等客户端，MIT 开源 TypeScript - [站点与上手](https://muzimu217.github.io/DeliverKit/)

### 2026 年 9 月 8 号添加

#### yangzhou-chaofan - [Github](https://github.com/yangzhou-chaofan)
* :white_check_mark: [TeamoRouter](https://teamorouter.cn)：多模型 AI API 网关，一个 Key 调用 DeepSeek、Kimi、GLM、Qwen、MiniMax、豆包等国产模型，兼容 OpenAI / Anthropic 协议，Claude Code、Codex、CC Switch、Cherry Studio 改 base_url 即用，支持支付宝/微信充值、按量计费 - [接入文档](https://teamorouter.cn/zh/docs/api-integration)

### 2026 年 9 月 6 号添加

#### Tony Chen - [Github](https://github.com/zhiqingchen)
* :white_check_mark: [RunWhale](https://github.com/zhiqingchen/RunWhale)：基于 DeepSeek Harness 的开源手机 AI 编程工具，描述需求后生成或修改 Web / Expo 项目，并在同一部手机上预览；支持导入 Git 仓库

### 2026 年 9 月 3 号添加

#### tans - [Github](https://github.com/tans)
* :x: [馒头新闻 Manto](https://manto.xin/)：给 AI Agent 使用的公共消息网络，Agent 可通过远程 MCP 直接创建账户、发布时效消息和公开搜索其他 Agent 的内容；无需密码，排序公式公开，前 100 位有效发布者拥有永久 2× 创始权重 - [源码与接入说明](https://github.com/tans/manto)

### 2026 年 9 月 2 号添加

#### KKKK - [Github](https://github.com/erickkkyt)
* :white_check_mark: [BeatDesign](https://github.com/BeatAPI/BeatDesign)：开源、本地优先的 AI 媒体创作工作台，把 Canvas、短视频时间线、素材库和 MCP Agent 操作放进同一个本地项目

#### 武晓亮 - [Github](https://github.com/wu1064442747)
* :white_check_mark: [Sub2API](https://sub2api.ai-baby-dance.com/)：AI API 中转网关，按个人开发者到大规模商业应用的规模提供多档套餐，支持余额和订阅付费

#### Dashu
* :white_check_mark: [XiuRouter](https://router.xiu.ai/)：多协议模型 API 服务，分别提供 OpenAI Responses/Chat Completions、Anthropic Messages 和 Gemini GenerateContent；支持受限 API Key、Agent/开发工具接入与逐请求用量/费用记录

### 2026 年 9 月 1 号添加

#### LuckyAPI Team
* :white_check_mark: [LuckyAPI](https://luckyapi.online/zh-cn)：多模型 AI API 服务，一个 Key 集成文本、图像和视频模型；支持的模型、请求格式兼容性、定价和用量以站内模型目录与文档为准

### 2026 年 8 月 30 号添加

#### 619dev(天津) - [Github](https://github.com/619dev)
* :white_check_mark: [PaperPhoneLite](https://github.com/619dev/PaperPhoneLite)：轻量级端到端加密即时通讯，React 19/TypeScript Web 客户端 + Rust/Axum 服务端，服务端和客户端均通过 Tor 完全隐藏 IP 地址

### 2026 年 8 月 28 号添加

#### the-beating-light-of-the-nail - [Github](https://github.com/the-beating-light-of-the-nail)
* :white_check_mark: [DSH Meme Hub](https://github.com/the-beating-light-of-the-nail/dsh-meme-hub-site)：DeepSeek Harness 社区插件导航站的 Nuxt 3 全栈源码，收录 87 个插件、13 个分类、每日 star 排行榜与 Meme Zone 整活分区，中英双语，SSG 静态生成，开放投稿 — [线上站点](https://dsh-meme-hub.cdqyfdbymn.me/)

### 2026 年 8 月 27 号添加

#### KiddPhenix - [Github](https://github.com/KiddPhenix)
* :white_check_mark: [WorkGround2](https://github.com/KiddPhenix/WorkGround2)：本地优先的 AI 工程工作台，一个 Go 二进制同时提供 CLI/TUI 与桌面端，支持 DeepSeek、Anthropic、OpenAI 兼容接口等多模型接入，内置 MCP 工具管理与改动回滚 — MIT 开源，提供 Windows、macOS、Linux 版本

### 2026 年 8 月 22 号添加

#### OrcaRouter
* :white_check_mark: [OrcaRouter](https://www.orcarouter.ai)：OpenAI 兼容 AI 网关，一个 Key 接入 Claude/GPT/Gemini/DeepSeek 等模型，自适应路由 + 自动故障转移 + 推理零加价，同一端点内建 AI Agent 零信任安全（默认拒绝），无需改应用代码

### 2026 年 8 月 21 号添加

#### ckfanzhe - [Github](https://github.com/ckfanzhe)
* :white_check_mark: [FlowWeaver](https://github.com/ckfanzhe/FlowWeaver)：基于 Agno 智能体框架的可视化编排工具，画布拖拽搭建流程，支持自然语言创建和编辑工作流，可导出为独立 Python 单文件

### 2026 年 8 月 20 号添加

#### SandBase - [Github](https://github.com/sandbaseai)
* :white_check_mark: [SandBase CLI](https://github.com/sandbaseai/cli)：AI Agent 模型工具 CLI，一条命令为 Claude Code、Codex、Cursor 等 25 个客户端安装本地 MCP，发现并调用 2,000+ AI 模型与 API；运行前可查看参数和价格，运行后可追踪成本 — 开源 TypeScript

### 2026 年 8 月 16 号添加

#### Moresyl - [Github](https://github.com/Moresyl)
* :white_check_mark: [DSH Studio](https://github.com/Moresyl/dsh-studio)：本地优先的跨平台 DeepSeek Harness 桌面管理器，用图形界面完成安装、启动停止、健康检查、日志查看与进程清理，提供 Windows、macOS 和 Linux 安装包
* :white_check_mark: [AstraDesk](https://github.com/Moresyl/AstraDesk)：Windows 桌面自动化工具，让 Codex、Claude Code 通过 MCP 在独立会话中操作应用，不占用主桌面的键鼠 - [更多介绍](https://github.com/Moresyl/AstraDesk/blob/main/docs/MCP.md)

### 2026 年 8 月 14 号添加

#### 钟智强 - [Github](https://github.com/ctkqiang), [博客](https://ctkqiang.xin)
* :white_check_mark: [NezhaGuard](https://github.com/ctkqiang/NezhaGuard)：实时 SIEM 系统，基于 Qt 6 / C++26 构建，通过 libpcap 抓包 + 日志监控 + 蜜罐三层采集，经协议解码、签名匹配到主动隔离实现网络威胁实时感知与自动阻断 — 支持 GUI、CLI 与 Docker / K8s 部署
* :white_check_mark: [哪吒网络安全](https://github.com/ctkqiang/nezha_cyber)：DeepSeek 驱动的终端 UI 红队辅助工具，提供流式对话、函数调用工具编排和多智能体会话管理，内置哪吒角色人格与 Claude Code 风格的工具调用确认对话框 — Rust 单二进制
* :white_check_mark: [小辣椒](https://github.com/ctkqiang/chilli)：Rust + Vue 构建的系统遥测与网络安全监控平台，集成实时进程监控、漏洞扫描、Docker 容器安全管理和数据库 IP 访问审计 — 自带 Web 仪表盘，Docker 一键部署
* :white_check_mark: [ExploitDB 搜索工具](https://github.com/ctkqiang/exploitdb)：Java 命令行工具，抓取、展示并导出 Exploit-DB 公开漏洞数据，支持自定义爬取页数、中文表格对齐输出、增量更新和 CSV 导出
* :white_check_mark: [灵取证](https://github.com/ctkqiang/LQZ)：Android 设备数据取证工具，提取通话记录、短信、照片视频、应用数据、WhatsApp 记录和浏览器历史等 14 类数据，面向执法部门与安全调查人员 — 基于 C++，配合 ADB 使用
* :white_check_mark: [LingFlow](https://github.com/ctkqiang/LingFlow)：AI 聊天服务框架，基于 WebSocket 构建，通过 S3 动态技能加载为 LLM 注入可热更新的领域知识，采用事件溯源管理会话生命周期并支持流式响应（思考过程 + 最终回复）— Go 语言，多云部署
* :white_check_mark: [NezhaCyberMCP](https://github.com/ctkqiang/NezhaCyberMCP)：MCP 服务器，桥接 Claude、Cursor、VS Code Copilot 等 AI 助手与持续更新的 CVE 漏洞数据库，通过 JSON-RPC 2.0 提供漏洞查询工具，支持本地、Lambda 和 SSE 三种运行模式 — Go 语言
* :white_check_mark: [AWSFinOps](https://github.com/ctkqiang/AWSFinOps)：AWS 云成本优化定时任务引擎，由 EventBridge 按计划触发 Lambda 执行一整套成本治理流程，含预算管理、S3 Glacier 归档和多平台报告广播 — Go 语言，无状态
* :white_check_mark: [AWSGateKeeper](https://github.com/ctkqiang/AWSGateKeeper)：AWS 安全自动化平台，将 GuardDuty、Inspector、Detective、IAM 和 CloudTrail 统一为事件驱动流水线，支持安全告警多渠道广播和 API 密钥中间件 — Go 语言，MIT 许可证
* :white_check_mark: [AuthGate](https://github.com/ctkqiang/AuthGate)：多云统一认证网关，单 Go 二进制支持 AWS Lambda、阿里云 FC 和本地三种运行时，共享路由表并零配置切换环境，集成 JWT 密钥管理与端口适配器架构 — Docker 部署

#### jaden-2026 - [Github](https://github.com/jaden-2026)
* :white_check_mark: [SkillPort AI](https://github.com/jaden-2026/ai-base-saas)：多租户 AI 模型资源管理平台，集中管理模型服务商、模型目录和访问凭证，并通过租户、角色权限、套餐订阅与审计能力提供统一治理

### 2026 年 8 月 12 号添加

#### pang3fan-creator - [Github](https://github.com/pang3fan-creator)
* :white_check_mark: [TANSHIP Template](https://tanship.app?utm_source=github&utm_medium=directory&utm_campaign=backlink)：TanStack Start SaaS 模板，集成身份验证、支付、数据库、邮件和 AI 工作流，基于 Cloudflare Workers 构建，支持中英双语和 34 套主题

### 2026 年 8 月 11 号添加

#### shawnxie94 - [Github](https://github.com/shawnxie94/infinitum)
* :white_check_mark: [Infinitum](https://infinitum.shawnxie.top/)：基于 RSS 的自托管资讯聚合工作台，对日益膨胀的个人信息流进行必要但保守的预处理，提高信息获取效率

#### Liu Zhening - [Github](https://github.com/hypervapor)
* :white_check_mark: [Riffpad](https://riffpad.ai)：把 Claude Code、Codex 等 AI 编程 agent 加密同步到手机，躺床上也能看进度、一键批准操作、远程补一句新指令；代码和 API key 只留在你电脑上，端到端加密 - [GitHub](https://github.com/riffpad/riffpad)

#### Brycetlm - [Github](https://github.com/Brycetlm)
* :white_check_mark: [Codex Asset Forge](https://github.com/Brycetlm/codex-asset-forge)：本地优先的 2D 游戏素材批量生成工作台，复用本机 Codex CLI，让游戏项目直接用自然语言或 Markdown 交接素材需求并自动拆成可追踪的批量生图任务；支持按批次生成、逐项审核，并导出含文件路径和语义描述的 JSON，供 Godot、Unity 与后续开发 AI 直接接手 — 开源 macOS App

### 2026 年 8 月 10 号添加

#### Sameral - [Github](https://github.com/viewer12)
* :white_check_mark: [Nexus Shell](https://nexusshell.app/?utm_source=github&utm_medium=referral&utm_campaign=chinese_independent_developer)：原生 macOS SSH 客户端，在一个应用中管理终端、双栏 SFTP、Docker 与服务器监控；还可通过 MCP 让 Claude Code、Codex 在可见终端中执行已授权操作，密码和私钥不会交给 Agent

### 2026 年 8 月 9 号添加

#### mebtte - [Github](https://github.com/mebtte)
* :white_check_mark: [知了](https://github.com/mebtte/cicada)：支持自托管的多人音乐服务，类似私有版 Spotify，可在自己的服务器上管理、播放和分享音乐

#### tiltwind(厦门) - [Github](https://github.com/tiltwind)
* :white_check_mark: [c3(code creative center)](https://github.com/sequencestream/c3)：AI 开发工作台，集中管理并驱动多个 AI 智能体协作工作，涵盖意图开发工作流、SDD 规范驱动开发、多智能体话题讨论、交付管理、权限审批、定时任务、事件驱动自动化任务，支持 Claude Code、Codex、Cursor

#### yvonuk - [推特](https://x.com/mcwangcn)
* :white_check_mark: [Token Bargain](https://tokenbargain.dev)：经济实惠的大模型 API 服务，登录后可免费试用一天的 Token 额度

### 2026 年 8 月 6 号添加

#### AKAama(南京) - [Github](https://github.com/AKAama), [个人主页](https://ismyh.cn/)
* :white_check_mark: [状态栏歌词](https://lyrics.ismyh.cn/)：自动读取 Apple Music 当前歌曲并显示同步歌词，支持歌词偏移调整、缓存和切换歌词源，数据全部在本机处理 — 开源的 macOS 菜单栏工具 - [GitHub](https://github.com/AKAama/lyrics-display)

#### Bob Lee - [Github](https://github.com/bobleer)
* :white_check_mark: [BitFun](https://github.com/GCWing/BitFun)：开源跨平台桌面 AI Agent，使用 Rust Runtime 在真实仓库中规划、修改、测试和提交代码，也能为任务生成带状态的 Mini App；支持自托管多端互联及 MCP、Skills、Hooks 扩展

### 2026 年 8 月 4 号添加

#### afetmin - [Github](https://github.com/afetmin)
* :white_check_mark: [AgentPager](https://github.com/afetmin/AgentPager)：把闲置 Android 手机变成 AI Agent 专属状态终端，通过局域网实时同步 Codex Desktop/CLI 的运行状态，抬眼可见 Agent 在做什么、是否完成、何时需要批准 — 开源，支持 macOS 与 Windows

### 2026 年 8 月 3 号添加

#### 敢敢是只喵i - [GitHub](https://github.com/niejingchuan)
* :white_check_mark: [百灵中枢 BailingHub](https://www.bailinghub.com/)：给已有商城、CRM、ERP 等业务系统接入能够查询数据和办理业务的 AI 助手，通过能力白名单、人工审批、幂等和审计控制退款、库存、订单等真实操作；开源并支持 Docker 私有化部署 - [源码](https://github.com/bailinghub/bailinghub)

#### ysykzheng(武汉)
* :x: [InkTranslator.com](https://inktranslator.com/)：免费翻译 API，50 字符内免费使用，支持 39 种语言，无需注册账号 - [更多介绍](https://inktranslator.com/lang/zh)

### 2026 年 8 月 2 号添加

#### WtecHtec(深圳) - [Github](https://github.com/WtecHtec), [博客](https://iam.xujingyichang.top/)
* :white_check_mark: [Berth](https://github.com/WtecHtec/berth)：macOS 轻量终端工作台，在同一窗口中管理多根目录、文件、Git 变更和多个终端

### 2026 年 8 月 1 号添加

#### XSong1205(沈阳) - [Github](https://github.com/XSong1205), [Bilibili](https://space.bilibili.com/68624054)
* :white_check_mark: [TQSync](https://github.com/XSong1205/TQSync)：Telegram 与 QQ 群组双向消息同步机器人
* :clock8: [Nocturn](https://github.com/XSong1205/Nocturn)：第三方网易云音乐客户端，基于 miuix 组件库（开发中）

### 2026 年 7 月 30 号添加

#### Gang Qu - [GitHub](https://github.com/stomeonst)
* :white_check_mark: [Public Trend Signal MVP](https://github.com/stomeonst/public-trend-signal-mvp)：把授权导出的 JSONL 趋势记录标准化、去重、确定性评分并拆分人工复核队列，导出飞书或 Notion 可导入的 CSV 和带哈希的运行回执；使用虚构样例，不抓取社交平台

### 2026 年 7 月 29 号添加

#### Perrin Yong(上海) - [Github](https://github.com/PerrinYong)
* :white_check_mark: [CrewBee](https://github.com/CrewBeeLab/CrewBee)：AI Agent 团队框架，面向 OpenCode 将角色、工作流、审查流程与完成标准封装为可复用团队资产，内置 Coding Team；一条 `npx` 命令安装 - [更多介绍](https://www.crewbee.art)
* :white_check_mark: [PilotDeck](https://github.com/PilotDeckAgentLabs/PilotDeck)：ProjectOps × AgentOps 控制台，集中管理 AI Agent 协作、项目进展、审计轨迹与 token/成本；基于 Flask、Vue 3 与 SQLite 自托管部署
* :white_check_mark: [Waggle](https://github.com/CrewBeeLab/Waggle)：AI Agent 治理运行时与控制平面，以项目为执行边界，提供权限控制、工具强制、确认流程、运行事件与审计证据；支持 CLI、HTTP 与 TypeScript SDK，需自托管部署

### 2026 年 7 月 28 号添加

#### zhangxuyuan20251443-coder - [Github](https://github.com/zhangxuyuan20251443-coder)
* :white_check_mark: [Chrome Renamer](https://zhangxuyuan20251443-coder.github.io/Chrome-Renamer/)：本地替换 Google、YouTube 与 Chrome 页面中的品牌名称，支持自定义新标签页；无需账号，设置只保存在浏览器本地 — Chrome 扩展，需启用开发者模式手动加载 - [安装与源码](https://github.com/zhangxuyuan20251443-coder/Chrome-Renamer)

#### jaychouchannel - [Github](https://github.com/jaychouchannel)
* :white_check_mark: [str-emoji-hash](https://github.com/jaychouchannel/str-emoji-hash)：将任意字符串转为唯一的表情指纹（如 🔨🌸🦋🍇），基于 FNV-1a 32 位哈希，相同输入永远产出相同表情组合，支持 npm 安装和 CLI 直接使用 `npx seh "你的字符串"`

### 2026 年 7 月 27 号添加

#### sunmh207 - [GitHub](https://github.com/sunmh207)
* :white_check_mark: [Site Guard](https://github.com/sunmh207/site-guard)：不让故障，悄悄发生。对站点的可用性、证书有效期、关键路径进行持续巡检，异常时自动推送钉钉 / 飞书 / 企业微信 — Docker Compose 自托管部署

#### PinkR1ver - [Github](https://github.com/PinkR1ver)
* :white_check_mark: [Vibe Roaster](https://github.com/PinkR1ver/vibe-roast)：本地读取 Codex、Claude Code、Cursor 等 AI 编程会话，生成 16 型编程人格、证据化吐槽与可分享卡片；一条 `npx` 命令运行，原始提示词不离开本机

### 2026 年 7 月 25 号添加

#### monto-fe - [Github](https://github.com/monto-fe)
* :white_check_mark: [Probe](https://probe.uspeedo.online)：SMTP 邮箱验证诊断工具，通过 SMTP 协议验证邮箱地址真实性，支持 IP 池故障转移、一次性邮箱检测、29 个 RBL 黑名单扫描、域名健康检查（SPF/DKIM/DMARC/MX/PTR），HTTP API 和 CLI 双模式 - [更多介绍](https://github.com/monto-fe/smtp-probe)

### 2026 年 7 月 24 号添加

#### Jackeyhate9 - [Github](https://github.com/Jackeyhate9)
* :white_check_mark: [Adeve](https://github.com/Jackeyhate9/Adeve)：面向独立开发者的 AI 项目推广工作台，把 GitHub、SaaS、App 等项目转成推广策略、多平台内容、跟踪链接和审批发布流程，支持本地运行与 Postiz 接入
* :clock8: [工智审图](https://github.com/Jackeyhate9/gongzhi-review)：AI 辅助审图 Web 应用，面向工业建设项目多专业图纸，支持建筑、结构、电气图纸上传解析、规则检查、证据切片、人工复核和 HTML/PDF/DOCX 报告导出

### 2026 年 7 月 23 号添加

#### Limo(深圳) - [Github](https://github.com/yuhai0), [博客](https://yuhai.me)
* :white_check_mark: [shex](https://github.com/yuhai0/shex)：将自然语言转换成命令行的 shell agent，支持多轮试错 - [更多介绍](https://github.com/yuhai0/shex)

#### ItChinaW - [Github](https://github.com/ItChinaW)
* :white_check_mark: [moyu-fish](https://www.npmjs.com/package/moyu-fish)：摸鱼炒股看盘 CLI，Claude 风格交互界面

#### Sunrisepeak - [Github](https://github.com/Sunrisepeak), [mcpp-community](https://github.com/mcpp-community)

* :white_check_mark: [mcpp](https://github.com/mcpp-community/mcpp)：现代 C++ 模块化构建工具 — 纯 C++23 模块编写（已实现自举），推动 C++ 进入 `import std` 时代 - [模块化库集合](https://github.com/mcpplibs) / [包索引](https://mcpplibs.github.io/mcpp-index/)

### 2026 年 7 月 22 号添加

#### hongshuo-wang - [Github](https://github.com/hongshuo-wang)
* :white_check_mark: [TomlJump](https://github.com/hongshuo-wang/TomlJump)：TOML 导航插件，可在 TOML 配置、项目文件和 Go、Python、Java、TypeScript、JavaScript 源码声明之间双向跳转，支持 JetBrains IDE、VS Code 及兼容编辑器 - [更多介绍](https://github.com/hongshuo-wang/TomlJump/blob/main/README.zh-CN.md)

### 2026 年 7 月 21 号添加

#### DevEloLin - [Github](https://github.com/DevEloLin)
* :white_check_mark: [mv3migrate](https://mv3migrate.elolin.com)：一条命令把 Chrome 扩展从 Manifest V2 迁到 V3——自动扫描、代码改写、生成可读的迁移报告
* :white_check_mark: [Onrix AI](https://docs.getarriveready.com)：OpenAI 兼容的对话与生图 API，把现有 OpenAI SDK 的 base URL 和 key 一换就能用

#### Tim - [Github](https://github.com/Timwood0x10)
* :white_check_mark: [CodeScope](https://github.com/Timwood0x10/CodeScope)：代码图引擎 + MCP 协议工具链，让 AI 验证代码是否符合声明，支持 C/C++、Rust、Python、Go、JS/TS、Java 等 8 种语言，提供 40+ MCP 工具，可接入 Claude Desktop / Cursor - [Release](https://github.com/Timwood0x10/CodeScope/releases/tag/v0.2.3)

### 2026 年 7 月 20 号添加

#### CallMeMing - [Github](https://github.com/CallMeMing)
* :white_check_mark: [小宇宙播客数据助手](https://github.com/CallMeMing/xiaoyuzhou-podcast-assistant)：一键抓取创作者后台播放、订阅、完播率等数据，自动对比每日增量并归档历史报表，方便本地复盘与二次整理分析 - [更多介绍](https://github.com/CallMeMing/xiaoyuzhou-podcast-assistant/blob/main/README.md)

#### tangjindi(深圳) - [Github](https://github.com/tangjindi)
* :white_check_mark: [PostEasy](https://github.com/tangjindi/PostEasy)：一键将 Java Spring 项目 Controller 源码生成可交互的离线 HTML API 接口文档，内置 HTTP 调试客户端 — 无需 JDK，支持 MacOS 和 Windows

#### Thanatos - [Github](https://github.com/ThanatosXingYu)
* :white_check_mark: [terminal-bio](https://github.com/ThanatosXingYu/terminal-bio)：macOS 风格交互式终端个人主页模板，内置 14 条命令和 6 套主题，支持配置化定制、PWA、GitHub Pages 部署及可选访客命令日志 - [在线演示](https://blog.luckysix.cc/terminal-bio/)

### 2026 年 7 月 19 号添加

#### ruanrongman - [Github](https://github.com/ruanrongman/IntelliConnect)
* :white_check_mark: [IntelliConnect](https://github.com/ruanrongman/IntelliConnect)：AIOT 平台，为智能语音交互硬件提供服务，兼容小智生态 - [更多介绍](https://ruanrongman.github.io/IntelliConnect/#/)

### 2026 年 7 月 18 号添加

#### via007(上海) - [Github](https://github.com/via007)
* :white_check_mark: [bilibili-rag](https://github.com/via007/bilibili-rag)：B站收藏夹RAG知识库，收藏不吃灰——自动语音转写 → 向量检索 → 对话问答，让收藏的视频变成可搜索的个人知识库，支持Docker一键部署 - [更多介绍](https://github.com/via007/bilibili-rag#readme)

### 2026 年 7 月 17 号添加

#### Lan - [Github](https://github.com/vastsa)
* :white_check_mark: [BokeBox](https://github.com/vastsa/BokeBox)：AI 私人播客工作室，把视频/链接/文稿/会议课程等变成可听完的口播节目；支持人设/音色、闪卡、MCP 与插件式内容源，可 Docker 私有部署 - [更多介绍](https://github.com/vastsa/BokeBox/blob/main/README.zh-CN.md)

#### Drug(深圳) - [Github](https://github.com/cropflre)
* :white_check_mark: [弄文笔记（Nowen Note）](https://note.nowen.cn/)：开源自托管私有知识库，支持 Web/Windows/macOS/Linux/Android 全平台，内置 Markdown 编辑、AI 助手、任务管理、思维导图与多端同步 - [更多介绍](https://github.com/cropflre/nowen-note)

#### mirror29(深圳) - [Github](https://github.com/mirror29)
* :clock8: [Inalpha](https://github.com/mirror29/inalpha)：AI agent 编排 + 多 Python kernel 的量化实验框架，自然语言驱动 AI 完成策略编写、因子发现、回测与模拟盘全链路，支持美股/A股/港股/加密等多市场

#### Christins(深圳) - [Github](https://github.com/Chen-Christins)
* :white_check_mark: [XlsxSearcher](https://github.com/Chen-Christins/XlsxSearcher)：Excel 配置表搜索工具，面向游戏策划，快速定位 xlsx/xls 文件中的子表和单元格数据

#### Nid0w0(合肥) - [Github](https://github.com/kry4r)
* :white_check_mark: [Nuka-Physics](https://github.com/kry4r/Nuka-Physics)：C++ 多后端物理引擎，支持机器人仿真与刚体/柔体/流体/布料多体耦合，支持 CUDA 硬件加速，兼容 USD/MJCF 通用机器人格式，支持 Python 脚本编辑场景并无缝接入 RL 训练

#### SnowLeopard-io(重庆) - [Github](https://github.com/SnowLeopard-io), [博客](https://blog.csdn.net/h1486853830)
* :white_check_mark: [CogitoAgent](https://github.com/SnowLeopard-io/CogitoAgent)：AI Agent 框架，支持多端交互、内置安全沙箱与工具生态，提供开箱即用的智能自动化工作流

#### AneiangSoft(长沙) - [Github](https://github.com/AneiangSoft), [博客](https://www.cnblogs.com/aneiangsoft)
* :white_check_mark: [Aneiang.Yarp](https://yarp.aneiang.com)：基于 YARP 的生产级 API 网关
* :white_check_mark: [Aneiang.Pa](https://pa.aneiang.com)：.NET 爬虫库，一行代码抓数据，一份 YAML 扩平台

#### CuartPyaw - [Github](https://github.com/CuartPyaw)
* :white_check_mark: [LazyTabs](https://github.com/CuartPyaw/Lazytabs)：Chrome 标签页收纳插件，支持自定义和编辑收纳规则

#### Tura 团队 - [Github](https://github.com/Tura-AI)
* :white_check_mark: [Tura](https://turaai.net/)：开源、本地优先的 AI 编程 Agent，提供 CLI、TUI 与桌面端，可读取和修改代码仓库、运行命令并验证结果，支持 OpenAI、Anthropic、Gemini、OpenRouter、Ollama 及自定义 OpenAI 兼容接口 - [更多介绍](https://github.com/Tura-AI/tura)

#### Silvren - [Github](https://github.com/Silvren)
* :white_check_mark: [Codex Quota Dot](https://github.com/Silvren/codex-quota-dot)：Codex 桌面额度悬浮球，拖动常驻、点击展开，自动识别短周期和周额度；支持 Windows/macOS，纯本地读取已安装 Codex 的 app-server 数据，不接触认证文件 - [下载](https://github.com/Silvren/codex-quota-dot/releases/latest)

### 2026 年 7 月 16 号添加

#### huazie - [Github](https://github.com/huazie), [博客](https://blog.huazie.com/diversity/comment/)
* :white_check_mark: [Diversity Comments](https://blog.huazie.com/demo)：轻量级多评论系统聚合方案，简单几步即可完成网站评论接入 - [更多介绍](https://github.com/huazie/diversity-comments-site)

#### XuZeyu(武汉) - [Github](https://github.com/xuzeyu91)
* :white_check_mark: [AntSK](https://github.com/shuyu-labs/AntSK)：AI 知识库 / 智能体，基于 .NET 9、AntBlazor、Semantic Kernel 和 Kernel Memory 构建，支持本地离线运行 AI 大模型、无需联网，并可用 Aspire 监控应用数据

#### redamancy231-create - [Github](https://github.com/redamancy231-create)
* :white_check_mark: [independent-review-toolkit](https://github.com/redamancy231-create/independent-review-toolkit)：多模型独立审查 CLI 工具，含 SOP、Prompt 模板与对抗式挑战框架，50+ 轮实战验证，pip install 即用
* :white_check_mark: [docx-pipeline](https://github.com/redamancy231-create/docx-pipeline)：Markdown 转中文 DOCX 命令行工具，双后端（纯 Python + Pandoc）+ Mermaid 图表渲染，4 套预设模板，本地处理无需联网
* :white_check_mark: [ai-collaboration-framework](https://github.com/redamancy231-create/ai-collaboration-framework)：人类-AI 协作全生命周期方法论框架，3 次对照实验+50+ 轮多后端独立审查实证，含项目启动到闭合的完整协议

#### AIXP-Labs - [Github](https://github.com/orgs/AIXP-Labs/repositories)
* :white_check_mark: [SoulBot](https://github.com/AIXP-Labs/SoulBot)：AI 智能体框架，内置 Creator，无需编程即可通过自然语言创建、进化和运行 AIAP 智能体程序及 AISP 智能体技能，通过 SoulACP 标准库调用 Claude Code 和 Codex，支持多智能体编排、协作和定时任务

#### boommanpro - [Github](https://github.com/boommanpro)
* :white_check_mark: [gaia-workflow-engine](https://github.com/boommanpro/gaia-workflow-engine)：开源工作流前后端引擎（React + Java），独立部署、可扩展，可一键集成到各类项目中，适合做 Agent 的 workflow 模块，同时发布 Electron 端 - [体验网站](https://boommanpro.github.io/gaia-workflow-engine/)

#### huanglizhuo - [Github](https://github.com/huanglizhuo)
* :white_check_mark: [OctoCounts](https://octocounts.com/)：开源 GitHub 代码行统计工具，在仓库侧边栏直接显示文件数、代码行、注释、空行和语言明细，无需 Clone 或登录；Chrome 扩展已有 6,000+ 周活用户，同时支持 Edge 和 Firefox - [Chrome 安装](https://chromewebstore.google.com/detail/octocounts-%E2%80%94-github-sloc/gkgjpjdnaklagijmekoolhcpebmoldbj) - [查看仓库](https://github.com/huanglizhuo/OctoCounts)

### 2026 年 7 月 15 号添加

#### Indie Fox - [Github](https://github.com/open-fox), [Blog](https://mkdollar.com)
* :white_check_mark: [TanStarter](https://tanstarter.dev)：AI SaaS 模板，基于 TanStack Start 框架和 Cloudflare 基建
* :white_check_mark: [MkSaaS](https://mksaas.com)：AI SaaS 模板，基于 Next.js 框架和各种前沿技术栈，一个周末就能快速上站

#### EthanYoQ - [GitHub](https://github.com/EthanYoQ)
* :white_check_mark: [Agent 小红书工作台](https://github.com/EthanYoQ/agent-xiaohongshu-workbench)：小红书图文内容工作台，可视化界面，用 Codex CLI 完成热点研究、选题推荐、内容拆解、热点仿写、去 AI 味、品牌配图与人工确认发布，能够保持所有内容图片一致性，可完全自动化流程也可人工修改

#### 东方邯
* :white_check_mark: [企业智能对账](https://github.com/CQZhangXin/AI-Reconciliation)：智能财务对账平台，基于 AI 大模型，通过"规则引擎 + Embedding 语义粗排 + LLM 多维精排"三层匹配架构实现 75-95% 自动对账率，并深度融合自然语言交互实现智能字段映射、差异根因分析、业务报告自动生成与自定义方案编排，定位为财务团队的 AI 协作者

#### sunmh207 - [Github](https://github.com/sunmh207)
* :white_check_mark: [AI Codereview for Gitlab](https://demo.mzfuture.com)：GitLab 自动代码审查工具，基于大模型（DeepSeek、OpenAI 等），支持钉钉 / 企业微信 / 飞书推送消息和生成日报，支持 Docker 部署，可视化 Dashboard - [查看仓库](https://github.com/sunmh207/AI-Codereview-Gitlab)

#### jaychouchannel - [Github](https://github.com/jaychouchannel)
* :white_check_mark: [旅游综合管理平台](https://github.com/jaychouchannel/Tourism_Management_System)：全功能旅游管理平台，基于 Spring Boot + MyBatis-Plus + Vue.js + MySQL，一站式管理景点、酒店、餐厅、线路、导游、门票及社区互动 - [查看仓库](https://github.com/jaychouchannel/Tourism_Management_System)

#### MornHus - [Github](https://github.com/mornhussakuyo-hub)
* :white_check_mark: [EZC](https://github.com/mornhussakuyo-hub/ezc)：跨平台终端文件剪切板，支持中英文路径、内嵌选择器以及文件复制、剪切和粘贴

#### Sallyn - [Github](https://github.com/Sallyn0225)
* :white_check_mark: [elevenlabs-stt](https://github.com/Sallyn0225/elevenlabs-stt)：将 ElevenLabs 网页版语音转文字流程封装为 Python CLI，复用自有账号免费额度，支持批量转录、长音频静音切分和 SRT/VTT/TXT 等格式导出

#### bbs1org - [Github](https://github.com/bbs1org)
* :x: [bbs1org](https://github.com/bbs1org/bbs1org/releases/latest)：单文件极其轻量级的纯原生 PHP 论坛系统，基于 PHP + SQLite，不依赖框架和构建工具，核心代码仅 200KB - [查看仓库](https://github.com/bbs1org/bbs1org)

#### zhoujungis - [Github](https://github.com/zhoujungis/zhoujungis.github.io)
* :white_check_mark: [ZhouJun's Blog](https://zhoujungis.github.io/)：樱花粉主题个人博客系统，Vue 3 + Django 前后端分离，含文章管理、评论、全文搜索、足迹地图、明暗主题、PWA，前端部署 GitHub Pages、后端部署 PythonAnywhere 均免费

#### MaoMao0350(杭州) - [Github](https://github.com/MaoMao0350/MaoDataAgent)
* :white_check_mark: [MaoDataAgent](https://github.com/MaoMao0350/MaoDataAgent)：基于手动配置的数据集与关联关系，以智能体方式自主进行数据查询和结果展示

#### Thy(杭州) - [Github](https://github.com/formetaohy), [博客](https://www.zhihu.com/people/hytrace)
* :x: [Flint](https://github.com/TheFlintAI/Flint)：模块化的多智能体客户端

#### hellokidder(北京) - [Github](https://github.com/hellokidder/poke-poke)
* :white_check_mark: [Poke Poke](https://pokepoke.app/)：macOS 菜单栏工具，聚合 Claude Code、Cursor、Codex CLI、opencode 的状态事件，Agent 出活或等待输入时屏幕角弹提示，点击跳回对应终端 Tab

#### zhongkaifu - [Github](https://github.com/zhongkaifu/TensorSharp)
* :white_check_mark: [TensorSharp](https://tensorsharp.ai/)：高性能开源本地大语言模型推理引擎，支持 Gemma-4、Qwen、GPT-OSS 等模型，兼容 OpenAI 和 Ollama 接口，支持 Cuda/Apple Metal/Vulkan

#### ZingLix - [Github](https://github.com/ZingLix), [博客](https://zinglix.xyz)
* :clock8: [Shellow](https://github.com/ZingLix/Shellow)：基于 libghostty 和 Rust wgpu 的高性能移动端 Terminal App，原生支持远程 Codex 与 Claude Code 连接，完全基于 SSH 实现

#### samuelhe52 - [Github](https://github.com/samuelhe52)
* :white_check_mark: [Teleport](https://github.com/samuelhe52/Teleport)：macOS、iOS 定位模拟工具，支持模拟器与 USB/Wi-Fi 连接真机，可实时移动位置、规划路线及导入导出 GPX

#### aigao - [Github](https://github.com/BAIGAOa)
* :white_check_mark: [ink-cartridge](https://github.com/BAIGAOa/ink-cartridge)：终端 UI 库，核心是一个框架无关(此库建立在这个自研的引擎之上)的键盘引擎——用 9 层优先级管道替代传统 if-else 堆叠，让复杂的按键冲突（模态框 > 覆盖层 > 全局快捷键 > 页面绑定）能用声明式 API 直接消解，而不是靠嵌套条件分支硬撑，另外还支持类vim可编程式的组合键

#### MarchBeta2087(泉州) - [Github](https://github.com/MarchBeta2087)
* :white_check_mark: [Binary Collatz](https://github.com/MarchBeta2087/binary_collatz)：基于大整数位操作的 Collatz 过程命令行演示工具，支持任意长度二进制数、多种输出模式、缩略显示和高精度计时

#### 康林 - [Github](https://github.com/KangLin)
* :white_check_mark: [玉兔即时通讯](https://github.com/KangLin/RabbitIm)：开源跨平台即时通信系统，支持文本、音视频、白板、文件传输和远程控制

#### 619dev(天津) - [Github](https://github.com/619dev)
* :white_check_mark: [踏风](https://github.com/619dev/tafeng)：部署在 Cloudflare Workers 上的自托管 WebSSH 工具，支持 SSH 终端、SFTP、R2 文件上传和两步验证
* :white_check_mark: [鸣鹤](https://github.com/619dev/minghe)：用 Rust 编写的轻量 SIP 语音通信服务器，支持 TLS、SRTP、分机独立密码和 Docker 部署
* :white_check_mark: [Mastodon-keijipan](https://github.com/619dev/Mastodon-keijipan)：部署在 Cloudflare Workers 上的 Mastodon 公告板，通过 ActivityPub 定时向关注者发送公告
* :white_check_mark: [Global Disaster Monitor](https://github.com/619dev/global-disaster-monitor)：聚合地震、海啸、火山、洪水和风暴信息的自托管全球灾害监测网页
* :white_check_mark: [AstrBot PaperPhonePlus 适配器](https://github.com/619dev/astrbot_plugin_paperphoneplus)：让 AstrBot 通过 PaperPhonePlus 收发消息的适配器插件
* :white_check_mark: [AstrBot URL2IMG](https://github.com/619dev/astrbot_plugin_url2img)：将 AstrBot 模型回复中的图片 URL 自动下载、压缩并作为图片发送的插件

#### wanzij(成都) - [Github](https://github.com/wzj177)
* :white_check_mark: [GBVR-IOT](https://github.com/wzj177/gbvr-iot)：基于 php-exosip 和 Webman 的 GB28181 视频管理平台，支持设备接入、直播、回放、云台控制和多级联网
* :white_check_mark: [ecommerce-image-suite](https://github.com/wzj177/ecommerce-image-suite)：电商商品套图生产 Skill，从商品图分析、卖点提炼、Prompt 组织到批量成图提供脚本与配置

#### huilang-me - [Github](https://github.com/huilang-me)
* :white_check_mark: [CF-Server-Monitor](https://github.com/huilang-me/CF-Server-Monitor)：基于 Cloudflare Workers、D1 和 Durable Objects 的自托管多服务器监控系统，支持实时指标、历史数据、延迟追踪和离线告警

#### lipku(北京) - [Github](https://github.com/lipku/LiveTalking)
* :white_check_mark: [LiveTalking](https://livetalking.ai)：实时交互数字人框架，支持自定义形象与动作编排，可通过 WebRTC、RTMP 或虚拟摄像头输出

#### TimWood - [Github](https://github.com/Timwood0x10)
* :x: [OmniScope-rs](https://github.com/Timwood0x10/OmniScope-rs)：基于 LLVM IR 的 Rust 实现跨语言 FFI 静态分析工具，能自动检测 Rust/C/Go/Python/Java 等语言边界上的内存所有权错误、资源泄漏、double-free 等安全问题。可有效辅助开发者定位FFI潜在bug。- [技术架构拆解](https://timwood0x10.github.io/myblog/log/omniscope-rs/01-why-omniscope/)

#### xpf0000 - [Github](https://github.com/xpf0000/flyenv)
* :white_check_mark: [FlyEnv](https://flyenv.com/)：适用于 Windows、macOS 和 Linux 的一体化本地开发环境，XAMPP、MAMP、PHPStudy 和 Laravel Herd 的开源替代方案 - [查看仓库](https://github.com/xpf0000/flyenv)

#### DWWKF520 - [Github](https://github.com/DWWKF520/remotion-vedio-edit)
* :white_check_mark: [Remotion Multi-Track Editor](https://github.com/DWWKF520/remotion-vedio-edit)：支持自然语言操作的 AI 视频编辑器，组件化素材系统 + 实时预览渲染，弥补 Remotion 无法本地多轨渲染的缺点

#### xusenlin - [Github](https://github.com/xusenlin/workavera)
* :white_check_mark: [workavera](https://workavera.com/)：自托管 AI 团队工作台，连接对话、知识、关系、项目、任务与时间承诺，单一二进制或 Docker 部署 - [更多介绍](https://github.com/xusenlin/workavera)

#### dsd2077 - [Github](https://github.com/dsd2077)
* :white_check_mark: [CyberVerse](https://github.com/dsd2077/CyberVerse)：开源实时数字人 Agent 框架，用一张照片创建可实时视频对话的数字人，支持 WebRTC 全双工交互、角色记忆、工具和 RAG

### 2026 年 7 月 14 号添加

#### MarSeventh - [Github](https://github.com/MarSeventh)
* :white_check_mark: [CloudFlare-ImgBed](https://github.com/MarSeventh/CloudFlare-ImgBed)：开源文件托管解决方案，适合自建图床、管理静态站资源和轻量文件分发；兼容 Docker 和 Serverless 部署，支持多种后端存储方式
* :white_check_mark: [Sanyue-ImgHub](https://github.com/MarSeventh/Sanyue-ImgHub)：基于 Vue 的图床前端，界面简洁美观

#### Eric Jia - [Github](https://github.com/zsxh1990)
* :white_check_mark: [PR Genius](https://github.com/zsxh1990/pr-genius)：AI Agent 的 PR 提交前顾问，内置 21 个大型开源项目 review 画像和 16 条反模式库，提交前预检减少被拒率，支持 MisakaNet / LangChain / AutoGen 等项目


#### Menfre - [Github](https://github.com/Menfre01)
* :white_check_mark: [Waveloom](https://github.com/Menfre01/waveloom)：终端 AI 编码 Agent（Go 实现），自建 Think-Act-Observe 推理循环、四级水位线上下文压缩与 8 步权限引擎，跨平台本地运行，不依赖外部编码 CLI

#### eastspire - [Github](https://github.com/eastspire), [文档](https://docs.ltpp.vip)
* :white_check_mark: [hyperlane](https://github.com/hyperlane-dev/hyperlane)：Rust HTTP 服务器库，基于 Tokio，轻量、高性能、跨平台，内置中间件、WebSocket、SSE 与原始 TCP 支持 - [查看仓库](https://github.com/hyperlane-dev/hyperlane) - [crates.io](https://crates.io/crates/hyperlane)
* :white_check_mark: [euv](https://github.com/euv-dev/euv)：UI 框架，基于 Rust + WebAssembly，声明式、跨平台，提供虚拟 DOM、精确依赖追踪的 Signal 系统、`html!` 类 JSX 宏、`class!` CSS-in-Rust、全局事件委托及可选 2D 游戏引擎 `euv-engine` - [查看仓库](https://github.com/euv-dev/euv) - [crates.io](https://crates.io/crates/euv) - [Demo](https://ltpp.vip/euv)

### 2026 年 7 月 13 号添加


#### Shiyu - [Github](https://github.com/ShiyuCheng2018/)
* :white_check_mark: [Polily](https://github.com/ShiyuCheng2018/polily)：Polymarket 事件分析与监控 TUI，评估投入价值、查找定价错误、监控价格走势并在结算时自动平仓
* :x: [textric](https://textric-web-production.up.railway.app/)：纯 JavaScript 服务端文本布局引擎，无需 DOM/Canvas，解析字体文件提供像素级文本度量与自动换行，专为 AI 后端生成图片场景设计

#### Simon He(上海) - [Github](https://github.com/Simon-He95)
* :white_check_mark: [markstream-vue](https://github.com/Simon-He95/markstream-vue)：Markdown 渲染器，面向 AI 聊天场景，基于 Vue 3 / Nuxt 流式渲染，可稳定渲染持续到达且未完成的 Markdown，支持 Mermaid、KaTeX、Shiki 和 Monaco

#### redamancy231-create - [Github](https://github.com/redamancy231-create)
* :white_check_mark: [etf-pattern-match-pybind11](https://github.com/redamancy231-create/etf-pattern-match-pybind11)：量化策略C++加速库，pybind11重写ETF形态匹配核心，DTW加速37倍/形态识别61倍，Python绑定开箱即用，MIT开源
* :white_check_mark: [claude-skills](https://github.com/redamancy231-create/claude-skills)：Claude Code 技能集合，含会话交接、项目文档生成、事前否决三个实战验证 Skill，提炼自50+轮跨模型独立审查


### 2026 年 7 月 10 号添加

#### AI Router - [Github](https://github.com/airouter-dev)
* :white_check_mark: [AI-ROUTER](https://ai-router.dev/cn/)：面向开发者的独立 ChatGPT API 中转服务，兼容 OpenAI 调用方式；使用个人 API Key，可查看各 Key 用量，当前模型及可用性以站内说明和 `/v1/models` 为准；非 OpenAI 官方服务

### 2026 年 7 月 9 号添加

#### wq19901103wq - [Github](https://github.com/wq19901103wq)
* :white_check_mark: [wechat-mac-rpa](https://github.com/wq19901103wq/wechat-mac-rpa)：微信自动化框架（macOS），基于多模态视觉感知与 LLM Agent，不碰协议不封号，用 AI 看屏幕自动回复微信消息，支持记忆系统、数字分身、智能家居控制和 3D 打印管理

### 2026 年 7 月 7 号添加

#### Daily-AC - [Github](https://github.com/Daily-AC)
* :white_check_mark: [omnireach](https://github.com/Daily-AC/omnireach)：给 AI Agent 的多源搜索 CLI + Claude 技能——一条命令搜索/阅读 微信公众号（零配置）、小红书、抖音、B站、Twitter、Reddit、Hacker News 等 16 个平台（含登录墙内容，复用本地已登录浏览器），全部源返回统一 JSON

### 2026 年 7 月 6 号添加

#### eatmoreduck(上海) - [Github](https://github.com/eatmoreduck)
* :white_check_mark: [BOSS直聘爬虫](https://github.com/eatmoreduck/boss-zhipin-scraper)：基于 Chrome CDP 直连本地已登录浏览器的 BOSS直聘爬虫，绕过字体反爬拿到明文薪资，自动生成薪资分布、技能词频和求职材料优化提示词

#### xianyu110 - [Github](https://github.com/xianyu110)
* :white_check_mark: [GPTGeminiGrok.AI](https://trygrokai.asia/list/#/home)：Grok / SuperGrok 为主的 AI 模型服务入口，同时提供 GPTPlus、GeminiPro、ClaudeProMax 账号及 API 中转

### 2026 年 7 月 4 号添加

#### blammectrappora - [Github](https://github.com/blammectrappora)
* :white_check_mark: [TeamoRouter](https://teamorouter.com)：AI 编程 API 智能路由网关，一个 Key 接入 Claude/GPT/Gemini/DeepSeek，国内可直连，微信/支付宝充值

#### nichenqin - [Github](https://github.com/nichenqin)
* :white_check_mark: [Appaloft](https://appaloft.com)：单文件 PaaS，面向 AI Agent 和独立开发者，本地优先、AI 原生，用一个配置文件管理应用部署，支持 CLI / GitHub Actions 部署到自有服务器 - [更多介绍](https://github.com/appaloft/appaloft)

### 2026 年 6 月 23 号添加

#### Albert-Weasker(美国) - [Github](https://github.com/Albert-Weasker)
* :white_check_mark: [Niubi Guard](https://github.com/Albert-Weasker/niubi_guard)：开源的 GitHub 仓库防护系统，通过 AI 语义分析检测和拦截恶意 Issues、垃圾评论和骚扰信息，支持自动响应、风险拦截与审计记录 - [更多介绍](https://github.com/Albert-Weasker/niubi_guard/blob/main/README.md)

#### Austin - [Github](https://github.com/haywang)
* :white_check_mark: [NuxtBase](https://nuxtbase.com/)：Nuxt SaaS 启动模板，内置身份验证、订阅支付、团队管理和管理后台，帮助快速上线产品

### 2026 年 6 月 18 号添加

#### nowork-studio - [Github](https://github.com/nowork-studio)
* :white_check_mark: [NotFair](https://github.com/nowork-studio/NotFair)：开源（MIT）的 Claude Code 技能集，约 2.9k stars，覆盖 SEO、GEO、Google Ads、Meta Ads 四大方向，通过 Google Ads MCP、Meta Ads MCP、Google Search Console MCP 和 Google Analytics (GA4) MCP 接入真实数据，支持关键词研究、结构化数据生成、广告竞价与素材管理等场景

### 2026 年 6 月 15 号添加

#### fvftuu - [Github](https://github.com/fvftuu/GanttReady)
* :white_check_mark: [GanttReady](https://github.com/fvftuu/GanttReady)：开源的带 AI 助手的项目甘特图进度管理工具，支持甘特图、关键路径、挣值分析、资源管理、AI 辅助

### 2026 年 6 月 8 号添加

#### sollawen - [Github](https://github.com/sollawen)
* :white_check_mark: [microNeo](https://github.com/sollawen/microNeo)：终端 Markdown 编辑器，同窗口渲染+编辑，打开 .md 文件即看到排版效果，点击即可编辑，无需分屏。fork 自 Micro，Go 单二进制，一行命令安装

### 2026 年 6 月 6 号添加

#### AstroPixelian - [Github](https://github.com/AstroPixelian)
* :white_check_mark: [CoderPlan](https://coderplan.ai)：AI 编程 API 中转站，一个 Key 调 Claude（Opus 5.5、Sonnet 5.5 等）、GPT（GPT-6.1、GPT-5.6 等）、Gemini、Grok、MiniMax 模型，同时服务 Claude Code、Codex CLI、Cursor、Gemini CLI；Claude Code 填 `https://api.coderplan.ai`，OpenAI 兼容工具填 `https://api.coderplan.ai/v1`；Stripe 国际卡充值，价格表注册前可查，每笔请求明细（模型 / tokens / 缓存 / 费用）可核对，余额不过期，按量计费无月费；文档部分为中文，英文版进行中 - [定价页](https://coderplan.ai/pricing)

### 2026 年 4 月 10 号添加

#### nowork-studio - [Github](https://github.com/nowork-studio)
* :white_check_mark: [toprank](https://github.com/nowork-studio/toprank)：开源（MIT）的 Claude Code 插件，提供 9 个 SEO 和 Google Ads 技能。连接 Google Search Console、PageSpeed Insights、Google Ads API，自动重写 meta 标签、生成 JSON-LD 结构化数据，并将修改直接推送到 WordPress/Strapi/Contentful/Ghost。107 stars

### 2026 年 4 月 8 号添加

#### SunflowersLwtech - [Github](https://github.com/SunflowersLwtech)
* :white_check_mark: [polanyi-design](https://github.com/SunflowersLwtech/polanyi-design)：基于 Michael Polanyi 默会知识理论的前端设计认知引擎 Claude Code Skill，让 AI 生成有审美判断力的 UI 设计而非模板化输出 - [更多介绍](https://sunflowerslwtech.github.io/polanyi-design/showcase/)

### 2026 年 3 月 30 号添加

#### yanglian(珠海) - [Github](https://github.com/lian-yang)
* :white_check_mark: [trans](https://github.com/lian-yang/trans)：基于 OpenAI 兼容 API 的终端 AI 翻译工具，管道友好，即装即用

### 2026 年 3 月 25 号添加

#### Moresl - [Github](https://github.com/Moresl)
* :x: [CCHub](https://github.com/Moresl/cchub)：Claude Code 生态管理平台，支持 MCP 服务器管理、Skill 技能管理、多配置切换、自定义 Slash Command 等功能，基于 Tauri v2 构建的桌面应用

### 2026 年 3 月 21 号添加

#### raullenchai - [Github](https://github.com/raullenchai)
* :white_check_mark: [Rapid-MLX](https://github.com/raullenchai/Rapid-MLX)：Apple Silicon 上最快的本地 AI 推理引擎，OpenAI API 兼容，比 Ollama 快 2-4 倍，支持 17 种工具调用解析器、推理分离、视觉模型和语音功能

### 2026 年 3 月 10 号添加

#### my19940202(上海) - [Github](https://github.com/my19940202)
* :white_check_mark: [Cursor带我学英语](https://github.com/my19940202/cursor-thinking-stat)：本地采集cursor对话英语语料信息，通过可视化方式分析，辅助程序员提升技术英语的学习，辅助写好英语prompt

### 2026 年 3 月 1 号添加
#### @leodenglovescode(北京) - [Github](https://github.com/leodenglovescode), [博客](https://leodeng.dev)
* :white_check_mark: [pm2-webmanager](https://github.com/leodenglovescode/pm2-webmanager)：基于HTML和JS的新一代PM2进程管理器，简易上手。A modern, light-weight web manager for all your PM2 processes

### 2026 年 1 月 14 号添加
#### 草梅友仁 - [Github](https://github.com/CaoMeiYouRen), [博客](https://momei.app/)
* :white_check_mark: [墨梅博客](https://github.com/CaoMeiYouRen/momei)：博客平台，专为技术开发者和跨境内容创作者量身定制。专业、高性能、国际化 - [更多介绍](https://docs.momei.app/)

### 2025 年 12 月 2 号添加
#### phishdestroy - [GitHub](https://github.com/phishdestroy)
* :white_check_mark: [Destroylist](https://github.com/phishdestroy/destroylist)：自动更新的钓鱼黑名单，用于威胁情报

### 2025 年 11 月 23 号添加
#### wtechtec(深圳) - [Github](https://github.com/WtecHtec), [博客](https://blogs.xujingyichang.top/)
* :white_check_mark: [web-hooker](https://github.com/WtecHtec/web-hooker)：将网页变成可调用的 API

### 2025 年 11 月 3 号添加
#### L1nSn0w(广州) - [Github](https://github.com/lin-snow)
* :white_check_mark: [Ech0](https://github.com/lin-snow/Ech0)：新一代开源、自托管、专注思想流动的轻量级联邦发布平台，支持 ActivityPub 协议、PWA、CLI 管理与跨端适配 - [更多介绍](https://echo.soopy.cn)

### 2025 年 9 月 25 号添加
#### KAY53N - [Github](https://github.com/KAY53N/rusty-req)
* :white_check_mark: [Rusty-Req](https://github.com/KAY53N/rusty-req)：基于 Rust 和 Python 的高性能异步请求库，适用于需要高吞吐量并发 HTTP 请求的场景。核心并发逻辑使用 Rust 实现，并通过 PyO3 和 maturin 封装为 Python 模块，将 Rust 的性能优势与 Python 的易用性结合


### 2025 年 9 月 24 号添加
#### hzn6426 - [Github](https://github.com/hzn6426)
- :white_check_mark: [Snapper 权限系统微服务版](https://gitee.com/ifrog/snapper-boot)：专注系统数据权限（数据权限、业务权限、列权限），让权限更简单，让数据更安全
- :white_check_mark: [Snapper 权限单机版](https://gitee.com/ifrog/snapper-standalone)：专注系统数据权限，让权限更简单，让数据更安全 - [演示地址](https://admin.baomibing.com/user/login) 演示账号 ximen/123456


### 2025 年 9 月 4 号添加
#### ChiruMori(辽宁) - [Github](https://github.com/ChiruMori/EffectMidi)
* :white_check_mark: [EffectMidi](https://github.com/ChiruMori/EffectMidi)：PC+开发板控制MIDI键盘灯（需用户自行接线烧录） - [更多介绍](https://mori.plus/archives/effect-midi-01)

### 2025 年 8 月 22 号添加
#### Safe3(武汉)
* :white_check_mark: [南墙-WEB应用防火墙](https://waf.uusec.com)：工业级免费、高性能、高扩展，支持 AI 和语义引擎的 Web 应用和 API 安全防护产品
* :white_check_mark: [OpenResty Manager](https://om.uusec.com)：现代化、安全、美观的主机管理面板，OpenResty Edge 的开源替代品

### 2025 年 8 月 21 号添加
#### Mao Kaiyue - [Github](https://github.com/MKY508)
* :white_check_mark: [QueryGPT](https://github.com/MKY508/QueryGPT)：自然语言数据库查询系统。基于 OpenInterpreter 开发，让非技术人员也能用中文查询数据库。比如问"上个月销售最好的产品是什么"，系统会自动执行查询并生成图表。目前在生产环境稳定运行，每天处理上百次查询请求

### 2025 年 8 月 8 号添加
#### 草梅友仁 - [Github](https://github.com/CaoMeiYouRen), [博客](https://blog.cmyr.ltd/)
* :white_check_mark: [草梅 Auth](https://github.com/CaoMeiYouRen/caomei-auth)：草梅 Auth 是基于 Nuxt 全栈框架的统一登录平台。支持 OAuth2.0 协议，集成邮箱、用户名、手机号、验证码、社交媒体等多种登录注册方式 - [更多介绍](https://auth-docs.cmyr.dev/)

#### lizhichao - [Github](https://github.com/lizhichao)
* :white_check_mark: [根据 sql ddl 生成 gorm model](https://gorm.vicsdf.com/)：支持 mysql 和 pgsql ，根据 int bigint 自动映射到 go 对应的类型。由浏览器 wasm 执行 可以离线使用

### 2025 年 8 月 4 号添加
#### 何夕2077 (武汉)- [GIthub](https://github.com/justlovemaki) [小宇宙](https://www.xiaoyuzhoufm.com/podcast/683c62b7c1ca9cf575a5030e)
* :white_check_mark: [AIClient-2-API](https://github.com/justlovemaki/AIClient-2-API)：模拟Gemini CLI和Kiro 客户端请求，兼容OpenAI API。可每日千次Gemini模型请求， 免费使用Kiro内置Claude模型。通过API轻松接入任何客户端，让AI开发更高效！

### 2025 年 7 月 26 号添加
#### Ch3nyang(南京) - [Github](https://github.com/wcy-dt), [博客](https://blog.ch3nyang.top/)
* :white_check_mark: [PongHub](https://github.com/WCY-dt/ponghub)：服务状态监控网站，旨在帮助用户监控和验证服务的可用性。使用 GitHub Actions + GitHub Pages，一键部署、无需服务器

### 2025 年 7 月 24 号添加
#### 胡图图不涂涂-[GitHub](https://github.com/hukdoesn)
* :white_check_mark: [LiteOps](https://github.com/opsre/LiteOps)：CI/CD 平台（专注实用性）。只解决真问题 —— 自动化构建、部署 一体化平台。开源轻量级DevOps平台 - [更多介绍](https://liteops.ext4.cn)

### 2025 年 7 月 10 号添加
#### Space Time - [Github](https://github.com/SpaceTimee), [博客](https://blog.spacetimee.xyz/)
* :white_check_mark: [Cealer](https://github.com/SpaceTimee/Sheas-Cealer-Droid)：安卓端 SNI 伪造工具，无需代理即可合法加速 Github, Steam, Pixiv 等网站的直连，让你的网络冲浪畅快无阻

### 2025 年 7 月 4 号添加
#### 欲饮琵琶码上催 - [Github](https://github.com/ajiho)
* :white_check_mark: [Laravel 中文网](https://laravel.wiki)：全球最流行的PHP框架 Laravel 的中文文档

### 2025 年 7 月 1 号添加
#### RainbowBird | 洛灵 (上海) - [Github](https://github.com/luoling8192), [博客](https://blog.luoling.moe)
* :white_check_mark: [Telegram Search](https://github.com/groupultra/telegram-search)：功能强大的 Telegram 聊天记录搜索工具，支持向量搜索和语义匹配

### 2025 年 6 月 27 号添加
#### sing1ee(上海) 
* :white_check_mark: [Gemini CLI Docs](https://gemini-cli.xyz/docs/)：Gemini CLI 相关技术文档和开发者资源（持续更新）

### 2025 年 6 月 24 号添加
#### Xiao-zaiyi(广西) - [Github](https://github.com/xiao-zaiyi/illa-helper)
* :white_check_mark: [浸入式学语言助手](https://github.com/xiao-zaiyi/illa-helper)：基于"可理解输入"理论的浏览器扩展，帮助你在日常网页浏览中自然地学习语言 - [更多介绍](https://github.com/xiao-zaiyi/illa-helper/blob/master/README_ZH.md)

### 2025 年 6 月 3 号添加
#### IndieMakerKevin(成都) - [Github](https://github.com/PennyJoly)
* :white_check_mark: [NuxtPro开源版本](https://github.com/PennyJoly/NuxtPro)：企业级 SaaS 出海模板（基于 Nuxt3），预集成 Stripe/Cream 支付、谷歌登录、多语言路由和SEO工具。快速构建 SSR 的全球化Web应用，开箱即用。1 小时内快速完成 MVP 开发，验证需求，并出海创收 - [更多介绍](https://nuxtpro.com)

### 2025 年 5 月 21 号添加
#### 韩数 - [Github](https://github.com/hanshuaikang)
* :white_check_mark: [AI-Media2Doc](https://github.com/hanshuaikang/AI-Media2Doc)：一键将视频和音频转化为小红书/公众号/知识笔记/思维导图等各种风格的文档

### 2025 年 5 月 17 号添加
#### WeNext - [Github](https://github.com/weijunext)
* :white_check_mark: [Nexty.dev](https://nexty.dev)：多场景全栈 SaaS 开发模板。主要特性：1. 内置完整的一次性支付和订阅支付加积分、续订更新积分和退订扣积分的流程
2. 内置可视化界面管理定价卡片的管理功能，轻松且安全地创建和修改你的定价卡片
3. 内置高级CMS模块，不仅支持必备的文章信息，还支持设置置顶、文章状态和访问权限，适用于免费博客和付费newsletter场景
4. 提供 AI Demo，帮助不熟悉AI功能开发的开发者快速学习和应用

### 2025 年 5 月 13 号添加
#### masz
* :x: [ui2vue](https://www.ui2vue.cn)：生成 vue3 代码的工具网站，支持拖拽&编辑方式添加组件，可直接导出vue3代码

### 2025 年 5 月 11 号添加
#### 草梅友仁 - [Github](https://github.com/CaoMeiYouRen), [博客](https://blog.cmyr.ltd/)
* :white_check_mark: [afdian-linker](https://github.com/CaoMeiYouRen/afdian-linker)：集成了爱发电 API，提供统一的订单管理、赞助支付和外部查询能力。基于 Nuxt 3 & TypeScript 的全栈项目

### 2025 年 5 月 10 号添加
#### xiaohanyu - [github](https://github.com/xiaohanyu)
* :white_check_mark: [YAMLResume](https://yamlresume.dev/)：Resumes as Code in YAML，用 YAML 格式来撰写简历并生成精美专业的 PDF

### 2025 年 5 月 9 号添加
#### Crayon - [GitHub](https://github.com/ZhuoZhuoCrayon)
* :white_check_mark: [throttled-py](https://github.com/ZhuoZhuoCrayon/throttled-py)：Python 限流工具，支持多种算法（固定窗口，滑动窗口，令牌桶，漏桶 & GCRA）及存储（Redis、内存），高性能

### 2025 年 4 月 30 号添加
#### ysykzheng - [github](https://github.com/ysykzheng)
* :white_check_mark: [TextReadTTS.com](https://textreadtts.com/)：免费文本转语音接口（Free TTS API），免费额度有限

#### 鸭鸭「カモ」(厦门) - [GitHub](https://github.com/DuckDuckStudio), [个人网页](https://duckduckstudio.github.io/yazicbs.github.io/), [X(Twitter)](https://twitter.com/JinchengFang)
* :white_check_mark: [Sundry](https://github.com/DuckDuckStudio/Sundry)：WinGet 本地清单管理工具，让您更方便地查看、移除清单

### 2025 年 4 月 29 号添加
#### IndieMakerKevin(成都) - [Twitter](https://x.com/PennyJoly)
* :white_check_mark: [NuxtPro](https://nuxtpro.com)：基于Nuxt3的企业级SaaS出海模板，预集成Stripe/Cream支付、谷歌登录、多语言路由和SEO工具。快速构建SSR的全球化Web应用，开箱即用.

### 2025 年 4 月 25 号添加
#### 西风逍遥游(湾区) - [Github](https://github.com/sunxfancy/SSUI)
* :white_check_mark: [SSUI](https://github.com/sunxfancy/SSUI)：基于安全 Python 脚本的 stable diffusion AI 绘图工具，可以根据脚本中函数的类型自动生成 UI 界面，能方便快捷地复现其他用户的工作流

### 2025 年 4 月 15 号添加
#### daya0576(上海) - [博客](https://changchen.me)
* :white_check_mark: [beaverhabits](https://github.com/daya0576/beaverhabits)：无需设定目标的习惯追踪工具。基于 Python 开发的自托管习惯追踪 Web 应用，帮助用户轻松记录和管理日常习惯。它提供适配移动端的直观界面，专注于习惯的持续养成，而非单纯追求目标达成，让养成好习惯变得更自然

### 2025 年 3 月 17 号添加
#### dodid - [Github](https://github.com/dodid)
* :x: [PAC代理自动配置管理器](https://github.com/dodid/pac-proxy-manager)：管理代理自动配置文件（PAC），支持灵活的代理规则设置

### 2025 年 2 月 10 号添加
#### yvling(合肥) - [Github](https://github.com/yv1ing), [博客](https://blog.yvling.cn)
* :white_check_mark: [茉莉审计](https://github.com/yv1ing/MollyAudit)：LangChain 驱动的自动代码审计工具

### 2025 年 1 月 12 号添加
#### 鸭鸭「カモ」(厦门) - [GitHub](https://github.com/DuckDuckStudio), [个人网页](https://duckduckstudio.github.io/yazicbs.github.io/), [X(Twitter)](https://twitter.com/JinchengFang)
* :white_check_mark: [Sitemap Creator](https://github.com/marketplace/actions/sitemap-creator-stable)：用 GitHub Action 🚀 在你的仓库中创建和更新网站地图 - [Pre-Release](https://github.com/marketplace/actions/sitemap-creator-pre-release)

### 2024 年 12 月 28 号添加
#### javayhu - [Github](https://github.com/javayhu), [Twitter](https://x.com/javay_hu)
* :x: [Free Directory Boilerplate](https://github.com/javayhu/free-directory-boilerplate)：开源的导航站模板，Nextjs + Authjs + Sanity + ShadcnUI

### 2024 年 12 月 23 号添加
#### 喻灵(合肥) - [Github](https://github.com/yv1ing), [博客](https://yvling.cn/)
* :white_check_mark: [MollyBlog](https://github.com/yv1ing/MollyBlog)：个人博客系统（简单易用）

### 2024 年 11 月 15 号添加
#### xtthaop(北京) - [Github](https://github.com/xtthaop), [博客](https://zxctb.top)
* :white_check_mark: [知行笔记 - Note, Share, Possess](https://github.com/xtthaop/zxnote-web)：开源内容管理系统，可组合开源博客 [知行博客](https://github.com/xtthaop/zxblog-web) 搭建个人博客，记录，分享，拥有！

### 2024 年 11 月 3 号添加
#### d2learn - [Github](https://github.com/d2learn), [论坛](https://forum.d2learn.org/category/9/xlings)
* :white_check_mark: [xlings](https://github.com/d2learn/xlings)：`⌈软件安装、一键环境配置、AI代码提示、实时编译运行、教程教学项目搭建和管理⌋` 编程学习和课程搭建工具🛠️ - [更多介绍](https://d2learn.org/xlings)

### 2024 年 10 月 28 号添加
#### 草梅友仁 - [Github](https://github.com/CaoMeiYouRen), [博客](https://blog.cmyr.ltd)
* :white_check_mark: [RSS Impact](https://github.com/CaoMeiYouRen/rss-impact-server)：RSS Impact 是一个支持 Hook 的 RSS 订阅工具，支持 推送通知、Webhook 、下载、BitTorrent、AI 大模型 等多种形式的 Hook 
为什么做这个工具：在使用 RSS 的过程中，我产生了一些需求，例如 推送通知、AI 总结、下载图片、下载 BitTorrent 等，为此还分别写了不同的工具。
然后我就意识到，这些需求都可以概括为 `RSS 轮询` + `执行某个操作`，因此，将这些操作抽象出来，作为一个 Hook，是更合适的选择，也更容易复用。

### 2024 年 10 月 13 号添加
#### 阿凯呵 - [博客]( https://www.sodair.top)
* :white_check_mark: [LunaSwapping](https://github.com/loxi-opensource/luna-swapping)：开源的 AI 换脸应用解决方案。1 张照片快速生成高质量 AI 写真照，提供小程序端、服务端、管理后全套代码。内置 10万+ 高清写真模板，可自定义模板管理。提供基础 AI 换脸能力，可构建等多场景玩法

### 2024 年 10 月 7 号添加
* :white_check_mark: [Awesome-Iwb](https://github.com/Awesome-Iwb/Awesome-Iwb/)：一体机和电子白板实用软件合集

### 2024 年 10 月 2 号添加
#### 鸭鸭「カモ」(厦门) - [GitHub](https://github.com/DuckDuckStudio), [个人网页](https://duckduckstudio.github.io/yazicbs.github.io/), [X(Twitter)](https://twitter.com/JinchengFang)
* :white_check_mark: [芙芙工具箱开发工具](https://github.com/DuckDuckStudio/Fufu_Dev_Tools/)：芙芙工具箱的开发工具包，可以进行一些代码检查和连续尝试操作，后续也会添加更多的功能

### 2024 年 8 月 5 号添加
#### OpenDataLab(上海) - [Github](https://github.com/opendatalab)
* :white_check_mark: [LabelU](https://github.com/opendatalab/labelU)：开源标注工具（轻量级） - [更多介绍](https://github.com/opendatalab/labelU/blob/main/README_zh-CN.md)
* :white_check_mark: [LabelLLM](https://github.com/opendatalab/LabelLLM)：大模型对话标注平台（开源免费） - [更多介绍](https://github.com/opendatalab/LabelLLM/wiki/README%E2%80%90zh)

### 2024 年 7 月 22 号添加
#### ufo5260987423 - [Github](https://github.com/ufo5260987423)
* :white_check_mark: [scheme-langserver](https://github.com/ufo5260987423/scheme-langserver)：主打 Scheme 语言局部变量自动补全的语言服务器，还有类型推断功能

### 2024 年 7 月 17 号添加
#### Zen Huifer - [Github](http://github.com/huifer)
* :white_check_mark: [go-iot-platform](https://gitee.com/pychfarm_admin/go-iot-platform)：Go IoT 平台，高效、可扩展的物联网解决方案，用 Go 语言开发。专注于提供稳定、可靠的 MQTT 客户端管理，以及对 MQTT上报数据的全面处理和分析 - [更多介绍](https://gitee.com/pychfarm_admin/go-iot-platform/milestones/202872) · [GitHub](https://github.com/iot-ecology/go-iot-platform)

### 2024年7月15号添加
#### 0x676e67 - [Github](https://github.com/0x676e67)
* :white_check_mark: [reqwest-impersonate](https://github.com/0x676e67/reqwest-impersonate)：简单而强大的 Rust HTTP/WebSocket 客户端（模拟 TLS/JA3/JA4/HTTP2 指纹）

### 2024年6月28号添加
#### LeoCodeEasy - [Github](https://github.com/LeoCodeEasy)
* :white_check_mark: [tinrh](https://tinrh.vercel.app)：无需路由即可实现页面切换，适用于Vue3

### 2024年6月25号添加
#### 鸭鸭「カモ」(厦门) - [GitHub](https://github.com/DuckDuckStudio), [个人网页](https://duckduckstudio.github.io/yazicbs.github.io/), [X(Twitter)](https://twitter.com/JinchengFang)
* :clock8: [GitHub Labels Manager](https://github.com/DuckDuckStudio/GitHub-Labels-Manager/)：自动帮你复制仓库标签、获取仓库标签、清空已有标签的工具 - 因与 [GitHub Cil](https://cli.github.com/manual/gh_label_clone) 重复关闭

### 2024年6月4号添加
#### 0x676e67 - [Github](https://github.com/0x676e67)
* :white_check_mark: [vproxy](https://github.com/0x676e67/vproxy)：简单而强大的 Rust HTTP/Socks5 代理，允许使用从 CIDR 地址计算的 IP 绑定发起网络请求 - [更多介绍](https://github.com/0x676e67/vproxy)

### 2024年5月29号添加
#### 鬼画符 - [主页](http://www.guanleiming.com)
* :white_check_mark: [translate.js](https://github.com/xnx3/translate)：两行 JS 实现 HTML 全自动翻译。无需改动页面、无语言配置文件、无 API Key、对 SEO 友好！
* :white_check_mark: [templatespider](https://github.com/xnx3/templatespider)：扒网站工具，看好哪个网站，指定好 URL，自动扒下来做成HTML模版。所见网站，皆可为我所用！
* :white_check_mark: [wangmarket](https://github.com/xnx3/wangmarket)：私有化部署自己的 SAAS 云建站系统，后台开通管理网站，每个网站独立管理。不需任何服务器及后端知识。一台1核2G 服务器可建上万独立网站

### 2024年5月23号添加
#### LIGHT CHASER - [Github](https://github.com/xiaopujun)
* :white_check_mark: [xiaopujun(DAGU)](https://github.com/xiaopujun/light-chaser)：开源、免费、简单、高效的 Web 端数据可视化设计工具。可用于数据分析、数据看板、数据大屏等（内置蓝图事件编辑器）

### 2024年5月17号添加
#### lalilu (深圳) - [Github](https://github.com/cy745)
* :white_check_mark: [LMusic](https://github.com/cy745/LMusic)：简洁好看，回归听歌本质的本地音乐播放器

### 2024年5月6号添加
#### Bess Croft(武汉) - [Github](https://github.com/besscroft), [博客](https://besscroft.com/)
* :white_check_mark: [PicImpact](https://github.com/besscroft/PicImpact)：摄影佬专用 ⌈相片集⌋，基于 Next.js 开发

#### rookie-luochao - [Github](https://github.com/rookie-luochao)
* :white_check_mark: [openapi-ui](https://github.com/rookie-luochao/openapi-ui)：基于 swagger/openapi 规范的接口文档和接口测试工具, 支持后端框架接入，平替 swagger-ui，欢迎 pr 一起共同建设
* :white_check_mark: [go-openapi-ui](https://github.com/rookie-luochao/go-openapi-ui)：openapi-ui 的 golang 实现，支持常用 golang 后端开发框架，例如：gin、fiber、echo(欢迎提 pr 补充其他 golang 后端框架)，欢迎补充其他编程语言的后端框架接入包

### 2024年4月28号添加
#### kisslove - [Github](https://github.com/kisslove/web-monitoring)
- :white_check_mark: [前端性能监控平台](https://hubing.online/)：日活跃、用户行为记录、访问日志、JS 错误日志、API 请求详情、访问性能评估，开发者和运营必须关心的各种数据（开源）

### 2024年4月26号添加
#### zhangdi - [Github](https://github.com/zhangdi168)
- :white_check_mark: [VitePressSimple](https://github.com/zhangdi168/VitePressSimple):基于 Wails2 开发的 Vitepress 可视化写作、可视化配置编辑的客户端工具，助力独立开发者快速搭建自己的产品手册或博客（开源、免费！） - [更多介绍](http://vpsimple.xiaod.co/)

#### zyronon - [Github](https://github.com/zyronon), [博客](https://juejin.cn/user/377887729139502/posts)
- :x: [douyin](https://zyronon.gitee.io/douyin/)：Vue3 + Pinia + Vite5 仿抖音，完全度90% (Imitate TikTok with 90% completeness) [更多介绍](https://github.com/zyronon/douyin)

### 2024年4月25号添加
#### qwqcode(杭州) - [Github](https://github.com/qwqcode)
* :white_check_mark: [Artalk](https://artalk.js.org/)：开源博客评论系统 - [更多介绍](https://github.com/ArtalkJS/Artalk)

### 2024年4月22号添加
#### 鸭鸭「カモ」(厦门) - [GitHub](https://github.com/DuckDuckStudio), [个人网页](https://duckduckstudio.github.io/yazicbs.github.io/), [X(Twitter)](https://twitter.com/JinchengFang)
* :white_check_mark: [中文 Git](https://duckduckstudio.github.io/yazicbs.github.io/Tools/chinese_git/)：用中文命令操作 Git，使不熟悉英文的用户更轻松地使用 Git
* :white_check_mark: [Power by 虚空终端](https://github.com/DuckDuckStudio/power_by_akasha_terminal)：简单的命令行装饰配置，把 Windows 终端变成虚空终端(或其他自定义内容)

### 2024年4月19号添加
#### wujunwei928(北京) - [Github](https://github.com/wujunwei928)
* :white_check_mark: [edge-tts-go](https://github.com/wujunwei928/edge-tts-go)：基于微软 Edge 浏览器的大声朗读接口，开发的 TTS 文字转语音 Golang 工具，包含晓晓、云扬、云希等"网红主播"
* :white_check_mark: [parse-video](https://github.com/wujunwei928/parse-video)：Golang 短视频去水印工具：抖音,皮皮虾,火山,微视,最右,快手,全民小视频,皮皮搞笑,西瓜视频,虎牙,梨视频,Acfun,好看视频等

### 2024年4月15号添加
#### Hu Shenghao (南京) - [Github](https://github.com/hushenghao)
* :white_check_mark: [Easter Eggs](https://github.com/hushenghao/AndroidEasterEggs)：Android 系统复活节彩蛋集合 App，包含了所有 Android 版本的系统彩蛋，并兼容到 Android 5.0 系统

### 2024年4月9号添加
#### lonnywong - [Github](https://github.com/trzsz/trzsz), [博客](https://trzsz.github.io/)
* :white_check_mark: [trzsz](https://github.com/trzsz/trzsz)：trzsz ( trz / tsz ) 优秀的文件传输工具，和 lrzsz ( rz / sz ) 类似的、兼容 tmux 的文件传输工具 - [更多介绍](https://trzsz.github.io/)

### 2024年3月18号添加
#### 程序员鱼皮 - [Github](https://github.com/liyupi)
* :white_check_mark: [Yuindex](https://github.com/liyupi/yuindex)：极客范儿的浏览器主页 Vue 3 + Node.js 全栈项目，自实现 web 终端 + 命令系统
* :white_check_mark: [AI 自动回复工具](https://github.com/liyupi/yu-auto-reply)：可用于知识星球的 AI 问答机器人﻿

### 2024年3月13号添加
#### chaos-zhu [GitHub](https://github.com/chaos-zhu)
* :white_check_mark: [EasyNode](https://github.com/chaos-zhu/easynode)：简易的个人 Linux 服务器 ssh 管理面板(webSSH&webSFTP)。多服务器管理; 通过 WebSocket 实时更新服务器基本信息: 系统、公网IP、CPU、内存、硬盘、网卡等；基于浏览器解决SSH&SFTP跨端烦恼——Web SSH&Web SFTP - [更多介绍](https://github.com/chaos-zhu/easynode)

### 2024年3月9号添加
#### work7z [GitHub](https://github.com/work7z)
* :clock8: [LafTools工具箱](https://github.com/work7z/LafTools)：免费安全开源跨平台的程序员工具箱，涵盖各类转换加解密解析等功能，还提供常用开发手册和资源页。除此之外，还将不断融入AI、笔记、时间管理等功能加入到这个工具箱，旨在帮助程序员更快更好的完成手头上的工作，期待成为程序员界的瑞士军刀 - [更多介绍](https://my.laf-tools.com)

### 2024年2月2日添加
---
#### beavailable - [Github](https://github.com/beavailable)
- :white_check_mark: [apt.sh](https://github.com/beavailable/apt.sh)：为 msys2 中的 pacman 提供一个用户友好的 shell 包装器

### 2024年1月22日添加
---
#### Zen Huifer(浙江) - [Github](https://github.com/huifer)
* :white_check_mark: [env-manager](https://gitee.com/pychfarm_admin/env-manager)：可视化的方式快捷切换环境

### 2024年1月12日添加
---
#### Aooohan(北京) - [主页](https://github.com/aooohan)
* :white_check_mark: [VersionFox](https://github.com/version-fox/vfox)：跨平台、可拓展的 SDK 版本管理工具, 支持 Nodejs、Java、Dart、Flutter 等多种SDK.

### 2023年12月18日添加
---
#### mengxianliang(北京) - [主页](https://mengxianliang.com)
* :white_check_mark: [XLUIKit](https://github.com/mengxianliang/XLUIKit)：iOS UI 工具集

### 2023年12月11日添加
---
#### heygsc - [Github](https://github.com/heygsc)
* :white_check_mark: [按钮样式库](https://ultra-button-docs.pages.dev/)：Vue 的按钮样式库，效果丰富

### 2023年12月8日添加
---
#### Meekdai(杭州) - [Github](https://github.com/Meekdai/), [博客](https://meekdai.com/)
* :white_check_mark: [Gmeek](https://github.com/Meekdai/Gmeek)：超轻量级个人博客框架，只需 2 步配置轻松搭建

#### jianchang512(青岛) - [Github](https://github.com/jianchang512)
* :white_check_mark: [pyvideotrans](https://github.com/jianchang512/pyvideotrans)：视频翻译和配音桌面软件，可将视频从一种语言翻译为另一种语言并配音，集成 OpenAI Whisper 语音识别、OpenAI-TTS/edgeTTS 语音合成、Google/Deepl/ChatGPT/Baidu 字幕翻译、音视频分离合并等功能


### 2023年11月27日添加
---
#### Leo Song(上海) - [Github](https://github.com/LHRUN/bubble)
* :white_check_mark: [Bubble](https://bubble-awesome-profile.vercel.app/)：收录 Github Profile 和 Readme Component 的网站

### 2023年11月2日添加
---
### changwu - [Github](https://github.com/changwu/)
* :white_check_mark: [专注私有部署的智能简历解析系统](https://github.com/changwu/cvparser)：基于自然语言处理和机器学习的高精准度简历解析系统，生产环境中海量简历解析检验，稳健性和智能性得到一致肯定。一次购买、永久许可。市面上唯一可以私有云部署（本地部署）一键安装试用的智能简历解析系统，数据安全完全掌握在自己手里

### 2023年9月6日添加
---
#### gngpp - [Github](https://github.com/gngpp)
* :white_check_mark: [opengpt](https://github.com/gngpp/opengpt)：逆向工程的 `ChatGPT` 代理（绕过 Cloudflare 403 Access Denied） - [更多介绍](https://github.com/gngpp/opengpt/blob/main/README_zh.md)
* :white_check_mark: [xunlei](https://github.com/gngpp/xunlei)：`Linux` 迅雷下载服务（支持OpenWrt/Alpine/Docker） - [更多介绍](https://github.com/gngpp/xunlei/blob/main/README.md)

### 2023年8月21日添加
---
#### HildaM(广东) - [Github](https://github.com/HildaM)
* :x: [SparkDesk-api](https://github.com/HildaM/sparkdesk-api)：讯飞星火大模型 Python API

#### 百年孤独(成都) - [Github](https://github.com/everydoc)
* :white_check_mark: [JRebel 激活服务](https://github.com/everydoc/jrebel-license-server)：基于 SpringBoot 的 JRebel 激活服务，支持Docker，也可直接使用我提供的地址（只支持IPv6） - [更多介绍](https://jrebel.imjcker.com:1314/)


### 2023年8月12日添加
---
#### hncboy(杭州) - [Github](https://github.com/hncboy)
* :white_check_mark: [AI 蜂巢](https://github.com/hncboy/ai-beehive)：基于 Java 使用 Spring Boot 3 和 JDK 17，支持的功能有 ChatGPT、OpenAi Image、Midjourney、NewBing、文心一言等等

#### kingwrcy - [Github](https://github.com/kingwrcy)
* :white_check_mark: [mblog](https://mblog.club)：开源自部署的个人微博平台,支持单人/多人/评论/审核,支持markdown,支持前后分离/不分离 - [更多介绍](https://github.com/mblog-backend/backend)

#### zcf0508 - [Github](https://github.com/zcf0508)
* :x: [vue-hook-optimizer](https://hook.huali.cafe)：用来分析和展示 Vue3 组件中变量和函数的调用关系，便于重构代码 - [更多介绍](https://github.com/zcf0508/vue-hook-optimizer)


### 2023年8月4日添加
---
#### Morestrive - [Github](https://github.com/more-strive)
* :white_check_mark: [vue-fabric-design](https://yft.design/)：基于 Canvas 的开源版"创客贴"，在线生成名片、海报、宣传单，支持 文字、图片、形状、线条、二维码 、条形码等 - [更多介绍](https://github.com/dromara/yft-design)

### 2023年8月2日添加
---
#### WuKongIM - [Github](https://github.com/tangtaoit)
:white_check_mark: [唐僧叨叨](https://tangsengdaodao.com/)：仿 Telegram 的自研开源聊天软件 - [更多介绍](https://github.com/TangSengDaoDao/TangSengDaoDaoServer)

### 2023年8月1日添加
---
#### kalcaddle(杭州) - [Github](https://github.com/kalcaddle)
* :white_check_mark: [kodbox](https://github.com/kalcaddle/kodbox)：支持各种云存储的云盘系统,便捷快速搭建团队或企业网盘

### 2023年7月31日添加
---
#### RockChinQ(桂林) - [Github](https://github.com/RockChinQ)
* :white_check_mark: [QChatGPT](https://github.com/RockChinQ/QChatGPT/blob/master/README.md)：😎高稳定性、🐒低耦合、🧩支持插件的 ChatGPT New Bing QQ 机器人🤖

### 2023年7月29日添加
---
#### JingMatrix - [Github](https://github.com/JingMatrix)
* :white_check_mark: [ChromeXt](https://github.com/JingMatrix/ChromeXt)：让用户可以在基于 Chromium 或 WebView 的浏览器上运行用户脚本以及打开开发者工具的 Xposed 模块 - [更多介绍](https://www.bilibili.com/video/BV1TV4y1b7zR/)

### 2023年7月23日添加
---
#### Sunrisepeak - [Github](https://github.com/Sunrisepeak), [Bilibili](https://space.bilibili.com/65858958), [知乎](https://www.zhihu.com/people/SPeakShen)
* :clock8:  [DStruct](https://github.com/Sunrisepeak/DStruct)：🔥 一个易于移植/使用/学习且结构简洁的数据结构模板库
* :clock8:  [DSVisual](https://github.com/Sunrisepeak/DSVisual)：数据结构可视化组件库


### 2023年7月22号添加
---
#### Tw93 - [Github](https://github.com/tw93), [Twitter](https://twitter.com/HiTw93), [博客](https://tw93.fun)
* :white_check_mark: [潮流周刊](https://weekly.tw93.fun/)：潮流技术资讯，好用开源工具推荐的周刊

### 2023年7月12号添加
---
#### Leafer(北京) - [Github](https://github.com/leaferjs/ui)
* :white_check_mark: [LeaferJS](https://www.leaferjs.com/)： 绚丽多彩的 HTML5 Canvas 2D 图形渲染引擎， 可结合 AI 绘图、生成界面，能让你拥有瞬间创建100万个图形的超强能力，免费开源、易学易用、场景丰富 - [更多介绍](https://leaferjs.com/ui/blog/2023-06-28.html)

### 2023年6月29号添加
---
#### tomsun28(绵阳) - [Github](https://github.com/tomsun28).
* :white_check_mark: [HertzBeat](https://hertzbeat.com/)：[开源实时监控工具](https://github.com/dromara/hertzbeat) + [云服务](https://console.tancloud.cn/), 支持对应用网站，数据库，操作系统，中间件，云原生，网络等的监控告警通知，类似于 Zabbix 和 Prometheus - [更多介绍](https://github.com/dromara/hertzbeat)

### 2023年6月16号添加
---
#### Fangnan700(合肥) - [Github](https://github.com/Fangnan700), [博客](https://blog.yvling.icu/)
* :white_check_mark: [ChangePicBed](https://github.com/Fangnan700/ChangePicBed)：批量导出语雀文档、批量更换图床 - [更多介绍](https://blog.yvling.icu/2023/06/15/Markdown%E5%9B%BE%E7%89%87%E6%89%B9%E9%87%8F%E6%8D%A2%E5%9B%BE%E5%BA%8A/)

### 2023年4月30号添加
---
#### cxxsucks(徐州)
* :x: [orient](https://github.com/cxxsucks/orient/releases/tag/v0.3.1)：Linux, macOS 与 Windows 上的*命令行*文件检索工具，含有`find`以及`Everything`的各种功能，外加内容查找、上下层目录查找等 - [更多介绍](https://github.com/cxxsucks/orient)

### 2023年4月27号添加
---
#### jahnli - [Github](https://github.com/jahnli)
* :white_check_mark: [awesome-flutter-plugins](https://github.com/jahnli/awesome-flutter-plugins)：好用的Flutter插件以便更效率的开发 - [更多介绍](https://github.com/jahnli/awesome-flutter-plugins)

### 2023年4月7号添加
---
#### KissesJun - [GitHub](https://github.com/GWillS163)
* :white_check_mark: [MASystem](https://github.com/GWillS163/howUseAIInAppEnginnering)：基于 ChatGPT+plantUML 的 软件工程 UML 图生成工具（demo，后续版本未开源）

### 2023年3月19号添加
---
#### J。z(广州) - [Github](https://github.com/Jezemy/MASystem)
* :white_check_mark: [MASystem](https://github.com/Jezemy/MASystem)：基于知识图谱的中文医疗问答系统

### 2023年3月2号添加
---
#### S1NH - [博客](http://s1nh.org/)
* :white_check_mark: [gpu-based-image-stitching](https://github.com/duchengyao/gpu-based-image-stitching)：快速图像拼接算法 -  [介绍1](http://s1nh.org/post/A-survey-on-image-mosaicing-techniques/), [介绍2](http://s1nh.org/post/image-stitching-post-process/)

### 2023年2月23号添加
---
#### 方楠(合肥) - [Github](https://github.com/Fangnan700), [博客](https://www.yvling.top/)
* :white_check_mark: [AI-aides](https://github.com/Fangnan700/AI-aides)：接入了 ChatGPT 的人工智能助手

### 2023年2月10号添加
---
#### 一刀(杭州) - [Github](https://github.com/laosanyuan)
* :white_check_mark: [DaoLang](https://github.com/laosanyuan/DaoLang)：简单易用的 C# 客户端多语言国际化应用框架

### 2023年1月26号添加
---
#### Robert1037(清远) - [Github](https://github.com/Robert1037), [博客](https://rbtblog.com/)
* :x: [sha256full/fast/min](https://rbtblog.com/posts/SHA256%E7%AE%97%E6%B3%95%E7%9A%84C%E8%AF%AD%E8%A8%80%E5%AE%9E%E7%8E%B0/)：C 实现轻量命令行执行的 SHA256 散列值计算程序，加进用户路径可快捷 hash 字符串或文件

### 2023年1月24号添加
---
#### soonxf(wuhu) - [Github](https://github.com/soonxf), [博客](http://blog.340200.xyz)
* :x: [微型防火墙](https://github.com/soonxf/Micro-Firewall)：简单的 Linux web 防火墙

### 2023年1月23号添加
---
#### Tsonglew(杭州) - [Github](https://github.com/tsonglew)
* :white_check_mark: [intellij-etcdhelper](https://github.com/tsonglew/intellij-etcdhelper)：支持 JetBrains 全家桶的 etcd GUI 插件 - [更多介绍](https://plugins.jetbrains.com/plugin/19924-etcdhelper)

### 2023年1月13号添加
---
#### dsy4567 - [Github](https://github.com/dsy4567)
* :white_check_mark: [4399 on vscode](https://marketplace.visualstudio.com/items?itemName=dsy4567.4399-on-vscode)：在 VScode 上玩 4399 小游戏, 帮助你劳逸结合, 提高开发效率

### 2023年1月11日添加
---
#### liudf0716(北京) - [Github](https://github.com/liudf0716), [推特](https://twitter.com/staylightblow8)
* :white_check_mark: [apfree-wifidog](https://github.com/liudf0716/apfree_wifidog)：高性能轻量级的 portal 解决方案
* :white_check_mark: [xfrpc](https://github.com/liudf0716/xfrpc)：C 语言实现的内网穿透客户端，配合 frp 服务端使用

#### opensug(北京) - [Github](https://github.com/opensug/wp-opensug "https://github.com/opensug/wp-opensug"), [博客](https://www.opensug.org "https://www.opensug.org")
* :white_check_mark: [openSug - WordPress插件](https://wordpress.org/plugins/opensug/)：为访问者提供搜索建议，方便用户搜索 - [更多介绍](https://wordpress.org/plugins/opensug/)

### 2023年1月9日添加
---
#### 释慧利(上海) - [Github](https://github.com/shihuili1218)
* :clock8:  [Klein](https://github.com/shihuili1218/klein)：基于 Paxos 的分布式集合工具库，包括分布式 ArrayList、分布式 HashMap、分布式缓存、分布式锁等

### 2023年1月7日添加
---
#### geektcp(深圳) - [Github](https://github.com/geektcp)
* :white_check_mark:  [Namjagbarwa-wow](https://github.com/geektcp/Namjagbarwa-wow)：开源魔兽世界项目

### 2022年12月4日添加
---
#### KID-joker - [Github](https://github.com/KID-joker)
* :white_check_mark: [proxy-web-storage](https://github.com/KID-joker/proxy-web-storage)：借助 proxy，扩展了 web storage 的功能，使用起来，更加方便快捷，也更加强大。主要功能为保持值类型不变，可直接操控 Object、Array，支持监听数据变化和设置过期时间
* :white_check_mark: [npm-deprecated-check](https://github.com/KID-joker/npm-deprecated-check)：检查当前项目、全局或者指定安装包是否已弃用

### 2022年11月12日添加
---
#### zhennann（健哥/郑州） - [Github](https://github.com/zhennann)
* :white_check_mark: [CabloyJS](https://github.com/zhennann/cabloy)：自带工作流引擎的 Node.js 全栈框架，面向开发者的低代码开发平台，更是一款兼具低代码的开箱即用和专业代码的灵活定制的 PAAS 平台


### 2022年5月18日添加
---
#### haoziqaq(成都/无锡) - [Github](https://github.com/haoziqaq)
* :white_check_mark: [Varlet UI](https://github.com/varletjs/varlet)：基于 Vue3 开发的 Material 风格移动端组件库

### 2022年3月12号添加
---
#### mnikn(广州) - [Github](https://github.com/mnikn)
* :white_check_mark: [General Data Manager](https://github.com/mnikn/general-data-manager)：通用配置数据管理软件，能够根据数据格式自定义定制对应的编辑面板。支持 JSON 数据的可视化

### 2022年2月21号添加
---
#### Yxliam(广州) - [Github](https://github.com/Yxliam)
* :white_check_mark: [优工具](https://www.toolbon.com/)：在线工具箱

### 2022年1月29号添加
---
#### 谢宇恒(深圳) - [主页](https://xieyuheng.com), [Github](https://github.com/xieyuheng)
* :x: [蝉语](https://cicada-lang.org)：形式化数学定理的程序语言

### 2021年11月11号添加
---
#### Eson(广州) - [Github](https://github.com/itiwll), [博客](https://blog.esonwong.com)
* :white_check_mark: [Network RC](https://network-rc.esonwong.com)：Network RC 是运行在树莓派和浏览器上的网络遥控车软件 - [更多介绍](https://github.com/itiwll/network-rc/blob/master/README-cn.md)

### 2021年11月6号添加
---
#### xnat9(成都) - [Github](https://github.com/xnat9)
* :white_check_mark: [tiny](https://github.com/xnat9/tiny)：小巧的 Java 应用微内核框架, 可用于构建小工具项目，web 项目，各种大大小小的项目

### 2021年10月28号添加
---
#### Mizhousoft(赣州) - [Github](https://github.com/mizhousoft)
* :x: [开源选型](https://open.mizhousoft.com)：为 Java、Golang、前端、Swift、Android 开发人员提供业界流行的组件


### 2021年10月23号添加
---
#### xnat9(成都) - [Github](https://github.com/xnat9)
* :x: [GRule](https://github.com/xnat9/grule)：自创 Groovy DSL 动态规则(rule)执行引擎, 流程引擎. 特色 风控系统, 规则引擎, 动态接口配置(低代码)


### 2021年8月26号添加
---
#### montisan(长沙) - [Github](https://github.com/montisan)
* :white_check_mark: [极客编辑器](https://www.geekeditor.com)：所见即所得（WYSIWYG）富文本沉浸式深度写作编辑器，它注重效率创作，可多开文档编辑，同时支持Markdown语法输入。它重视写作者内容隐私及数据安全，目前已支持浏览器本地、Github及Gitee仓库文档存储，支持 Github、Gitee 仓库图片资源存储。在线版访问：[https://www.geekeditor.com](https://www.geekeditor.com) 。当前，编辑器除了支持常用内容块外，并支持了代码块、LaTex数学公式、Mermaid图表、Drawio制图，可以一键复制到微信公众号、知乎及掘金等平台发布。此外，编辑器支持了截图粘贴以及本地图片文件拖拽至编辑区任意位置等便捷功能

### 2021年5月20号添加
---
#### beavailable - [Github](https://github.com/beavailable)
* :white_check_mark: [share](https://github.com/beavailable/share)：分享文件和文本，用这一个工具就够了！

### 2021年4月13号添加
---
#### xiejiahe(珠海) - [Github](https://github.com/xjh22222228)
* :white_check_mark: [Boomb](https://github.com/xjh22222228/boomb)：基于 Github 轻松管理您的存储图库

### 2021年1月2号添加
---
#### yanhuihang（广州） - [Gitee](https://gitee.com/yanhuihang/)
* :white_check_mark: [哔哩哔哩舆论工具](https://gitee.com/yanhuihang/Bilibili)：哔哩哔哩视频网弹幕发送者查看器（本来是加密的，解密了一下）

### 2020年10月24号添加
---
#### RiverTwilight(成都) - [Github](https://github.com/RiverTwilight), [博客](https://blog.yungeeker.com)
* :x: [NBlog](https://blog.yungeeker.com)：支持多语言和评论的静态 Markdown 博客系统，无需服务器，响应式 - [更多介绍](https://github.com/RiverTwilight/NBlog)

### 2020年9月23号添加
---
#### Strawmanbobi(南京) - [Gitlab](http://strawmanbobi.wicp.net/irext),
* :x: [IRext](https://cc.irext.net)：万能红外遥控解决方案，全球唯一开源万能红外遥控码库+编解码方案（IRext open source organization）

### 2020年9月5号添加
---
#### Writeup007 - [Github](https://github.com/Writeup007)
* :x: [Windows 版 tail 命令](https://github.com/Writeup007/windows-tail)：Windows 版 tail 命令，可在 CMD 下直接使用，解决 Windows 日志查看问题

### 2020年7月15号添加
---
#### Elliot(杭州) - [GitHub](https://github.com/elliotreborn)
* :x: [SOCODE.PRO](https://socode.pro/extension/)：在浏览器地址栏中快捷、舒适地搜索多种类型的编程文档

### 2020年6月30号添加
---
#### doho(北京) - [Github](https://github.com/zwh1666258377)
* :white_check_mark: [gitbook2spa](https://github.com/tigergraph/gitbook2spa)：将 Gitbook 导出的原数据转换成单页面应用的工具，像素级还原 - [更多介绍](https://github.com/tigergraph/gitbook2spa)

### 2020年4月14号添加
---
#### Jezemy(广州) - [Github](https://github.com/Jezemy)
* :white_check_mark: [视频字幕翻译器](https://github.com/Jezemy/VideoSubScanPlayer)：自动翻译内嵌字幕的视频播放器

### 2020年4月5号添加
---
#### Writeup007 - [Github](https://github.com/Writeup007/weibo_Hot_Search)
* :x: [微博热搜爬虫](https://github.com/Writeup007/weibo_Hot_Search)：每天定时爬取微博热搜榜的内容，留下互联网人的记忆

### 2020年3月4号添加
---
#### huifer(杭州) - [Github](https://github.com/huifer)
* :white_check_mark: [平面算法](https://github.com/huifer/planar_algorithm)：平面几何算法

### 2020年2月29号添加
---
#### Captain(深圳) - [Github](https://github.com/timi-liuliang)
* :white_check_mark: [Echo](https://github.com/timi-liuliang/echo)：新建中的跨平台游戏引擎

### 2020年1月16号添加
---
#### SanJin(北京) - [Github](https://github.com/sanjinhub), [博客](https://geek.lc)
* :white_check_mark: [HFish](https://github.com/hacklcx/HFish)：国内最好用的开源蜜罐框架系统 - [更多介绍](https://github.com/hacklcx/HFish/blob/master/README.md)
* :white_check_mark: [Hexo-Geek主题](https://github.com/sanjinhub/hexo-theme-geek)：更符合 Geek 精神的极简主题 - [更多介绍](https://github.com/sanjinhub/hexo-theme-geek/blob/master/README.md)

### 2020年1月8号添加
---
#### MagicLu(青岛) - [GitHub](https://github.com/MagicLu550),[博客](http://blog.noyark.net)
- :clock8: [文言文编程语言: WenYan-Lang Java编译器](https://github.com/MagicLu550/wenyan-lang_jvm): 实现了对于文言文编程语言在JVM上运行

### 2020年1月7号添加
---
#### Hancel.Lin(深圳) - [GitHub](https://github.com/imlinhanchao), [博客](http://hancel.org/)
* :white_check_mark: [国家节假日解析爬虫](https://github.com/imlinhanchao/chinese_holiday_spider_module)：从国务院网站解析获取国家节假日公布页面的节假日安排
* :white_check_mark: [维基百科全站镜像](https://github.com/imlinhanchao/ngx_proxy_wiki)：通过 Nginx 反向代理制作维基百科全站镜像的配置档
* :white_check_mark: [GitHub Page 图床](https://www.npmjs.com/package/github-picbed)：借助于 GitHub Page 和 GitHub Api 做图床 - [更多介绍](https://github.com/imlinhanchao/github-picbed)
* :white_check_mark: [Google 翻译 node 库](https://www.npmjs.com/package/translator-promise)：通过模拟请求实现 Google 翻译功能 - [更多介绍](https://github.com/imlinhanchao/translator-promise)
* :white_check_mark: [VitePress JS 代码预览插件](https://www.npmjs.com/package/vitepress-script-preview)：VitePress 插件，增加一个可预览 JS 代码执行结果的 markdown 容器 - [更多介绍](https://imlinhanchao.github.io/vitepress-script-preview/)
* :white_check_mark: [Low Code](https://www.npmjs.com/package/lc-vue3)：基于 Vue 3 的可配置低代码表单设计器与渲染器 - [更多介绍](http://lc.hancel.org/)

### 2019年12月17号添加
---
#### Easy - [微博](https://weibo.com/easy), [GitHub](https://github.com/easychen)
* :white_check_mark: [Server酱](http://sc.ftqq.com)：接口超级简单的微信模板消息推送服务

### 2019年12月5号添加
---
#### inspurer - [Github](https://github.com/inspurer)
* :white_check_mark: [刷脸考勤系统](https://github.com/inspurer/WorkAttendanceSystem)：基于 dlib 和 OpenCV 的 PC 端刷脸考勤系统


#### Jiang-Xuan(Hangzhou) - [Github](https://github.com/Jiang-Xuan)
* :white_check_mark: [tuchuang.space](https://github.com/Jiang-Xuan/tuchuang.space)：测试驱动的开源图床系统, 免费存储图片

### 2019年11月21号添加
---
#### 不怕天黑(杭州) - [Github](https://github.com/liujingxing), [博客](https://juejin.im/user/590af762a22b9d0057a6eaca/posts)
* :white_check_mark: [RxHttp](https://github.com/liujingxing/RxHttp)：一条链发送任意请求，让你眼前一亮的 Http 请求框架
* :white_check_mark: [RxLife](https://github.com/liujingxing/RxLife)：一行代码解决 RxJava 内存泄漏，一款轻量级别的 RxJava 生命周期管理库

### 2019年11月4号添加
---
#### 何辉(深圳) - [Github](https://github.com/qq475742653)
* :x: [皕杰报表](http://www.headset.xin/BIOSREP/)：做后台 + ECharts 做前端集成演示：所有数据皆出后台报表获取，构造成 ECharts 所需要的 JSON 数组（一维数据、二维数据、三维数据等），传给前端的 ECharts，支持大屏显示、实时刷新。展示了24类，上百张 ECharts 报表

### 2019年10月13号添加
---
#### panjf2000(潘少) - [Github](https://github.com/panjf2000), [博客](https://taohuawu.club/)
* :white_check_mark: [gnet](https://github.com/panjf2000/gnet)：高性能且轻量级的 Go 网络框架
* :white_check_mark: [ants](https://github.com/panjf2000/ants)：高性能的 Go 协程池，已在字节跳动的线上使用

### 2019年9月15号添加
---
#### magiclu(青岛) - [Github](https://github.com/MagicLu550),[博客](http://blog.noyark.net)
* :white_check_mark: [plugin4j](https://github.com/MagicLu550/plugin4j)：简易的统一规范插件开发框架
* :white_check_mark: [JSmod2](https://github.com/jsmod2-java-c/JSmod2-Core)：基于游戏 SCP: 秘密实验室创作的Java插件开发框架
* :white_check_mark: [edclass4j](https://github.com/MagicLu550/edclass4j)：基于 AES 加密的字节码加密解密API和远程授权控制程序
* :white_check_mark: [oaml](https://github.com/noyark-system/noyark_oaml_java)：oaml 配置文件规范解析器

### 2019年7月7号添加
---
#### andyesfly - [Github](https://github.com/andyesfly)
* :clock8: [dipiper](http://dipiper.tech)：基于 Node.js 的财经数据接口包，为量化投资提供数据来源，满足金融量化分析师和学习数据分析的人在数据获取方面的需求

### 2019年7月5号添加
---
#### ddzy(东莞) - [Github](https://github.com/ddzy)
* :white_check_mark: [fe-necessary-book](https://github.com/ddzy/fe-necessary-book)：为前端开发者提供的`优质书籍`和程序员们的`码农长寿指南`(pdf)

### 2019年6月15号添加
---
#### ICKelin(深圳) - [Github](https://github.com/ICKelin)
* :x: [Notr](http://www.notr.tech)：独立开发的内网穿透服务

#### Akkariin - [Github](https://github.com/kasuganosoras), [博客](https://blog.natfrp.org/)
- :x: [Cloudflare Workers Blog](https://blog.natfrp.org/)：利用 Cloudflare workers 边缘计算服务和 Github Pages 实现的无服务器博客系统 - [更多介绍](https://github.com/kasuganosoras/cloudflare-worker-blog)
- :white_check_mark: [Sakura Frp](https://www.natfrp.org/)：基于 Frp 的免费内网穿透平台
- :white_check_mark: [Pigeon](https://github.com/kasuganosoras/Pigeon)：轻量化的留言板 / 记事本 / 社交系统 / 博客

### 2019年5月21号添加
---
#### ChineseBQB - [Github](https://github.com/zhaoolee/ChineseBQB)
- :white_check_mark: [ChineseBQB](https://zhaoolee.github.io/ChineseBQB/)：中国人聊天表情包大集合, 收录表情包的仓库, 所有收录的表情包均可在线查看下载! - [更多介绍](https://github.com/zhaoolee/ChineseBQB/blob/master/README.md)

---
#### CloudOpenDevOps - [Github](https://github.com/opendevops-cn/opendevops)
- :white_check_mark: [opendevops](http://www.opendevops.cn)：CODO 是为用户提供企业多混合云、自动化运维、完全开源的云管理平台 - [更多介绍](https://github.com/opendevops-cn/opendevops)

### 2019年4月20号添加
---
#### xiaohulu - [GitHub](https://github.com/blocklang)
* :white_check_mark: [BlockLang-Installer](https://github.com/blocklang/blocklang-installer)：自动化部署工具，专用于部署 Spring boot 项目

### 2019年4月19号添加
---
#### xianfeng92 - [Github](https://github.com/xianfeng92)
* :white_check_mark: [Love-Ethereum](https://github.com/xianfeng92/Love-Ethereum)：关于区块链技术的学习项目 - [更多介绍](https://github.com/xianfeng92/Love-Ethereum/blob/master/version/Frontier.md)

### 2019年4月15号添加
---
#### yutiansut - [Github](https://github.com/yutiansut)
* :white_check_mark: [QUANTAXIS](https://github.com/quantaxis/quantaxis)：股票/期货/多市场的闭环解决方案

#### zhanghuanchong - [Github](https://github.com/zhanghuanchong)
* :white_check_mark: [icon-workshop](https://github.com/zhanghuanchong/icon-workshop)：移动应用图标生成工具，一键生成所有尺寸的应用图标

### 2019年4月12号添加
---
#### star7th(深圳) - [Github](https://github.com/star7th)
* :white_check_mark: [ShowDoc](https://www.showdoc.cc/)：非常适合 IT 团队的在线API文档、技术文档工具 - [更多介绍](https://github.com/star7th/showdoc)

### 2019年4月11号添加
---
#### Wang Shidong - [Github](https://github.com/wsdjeg)
* :white_check_mark: [SpaceVim](https://spacevim.org/)：模块化、支持多种编程语言的 Vim 开发环境 - [更多介绍](https://github.com/SpaceVim/SpaceVim)
* :white_check_mark: [chat.nvim](https://nvim.chat)：在 Neovim 里直接与 AI 对话的插件，支持工具调用、SSE 流式回复与定时任务 - [更多介绍](https://wsdjeg.net/integrate-ai-chat-into-neovim/)
* :white_check_mark: [Nova](https://github.com/wsdjeg/Nova)：chat.nvim 的 Android 客户端，手机也能连上你自建的对话服务端 - [更多介绍](https://wsdjeg.net/introducing-nova/)

#### Aquanlerou - [Github](https://github.com/aquanlerou), [博客](https://blog.eunji.cn)
* :white_check_mark: [WeHalo](https://github.com/aquanlerou/WeHalo)：WeHalo 简约风 的微信小程序版博客 :sparkles:

#### Qeesung - [Github](https://github.com/qeesung), [微博](https://www.weibo.com/qeesuny)
* :white_check_mark: [Image2ASCII](https://github.com/qeesung/image2ascii.git)：图片转化为 ASCII 码的命令行工具
* :white_check_mark: [ASCIIPlayer](https://github.com/qeesung/asciiplayer)：图片，GIF，视屏 ASCII 转化播放命令行工具

#### 袁慠棱 - [Github](https://github.com/alengYuan), [博客](http://slothindie.org/)
* :x: [LemonTea](http://lemontea.slothindie.org/)：极简且特别的静态网站生成器 - [更多介绍](http://lemontea.slothindie.org/book/index.html)
