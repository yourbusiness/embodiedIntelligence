# Claude Code 配置使用说明

> 适用仓库：`embodiedIntelligence/`（不绑定机器绝对路径）
> 文档版本快照日期：2026-12-01；配置说明修订：2026-12-01。文档版本以 `/doc-map` 的实时输出为准；本文中的版本表只是快照。
> 一句话：这套配置把“读文档、查证据、改文档、跨文档同步”变成固定流程，减少漏改、错改和重复调研。

---

## 0. 5 分钟上手

新开一个会话（trust 已接受）后，按这个顺序用：

| 步骤 | 你输入 | 会发生什么 |
|---|---|---|
| 1 | `/doc-map` | 输出各文档的版本、日期、章节、空占位、待核项 |
| 2 | 直接问，例如“梳理一下采购口径” | 默认只读；hook 会提醒不要写入；问题列清单 |
| 3 | `/research 宇树充电桩国内报价` | 先查已定案事实，再取证/反证，输出证据表；默认不写文件 |
| 4 | `/doc-audit --quick` | 只读检查断链、版本漂移、团队口径、配置完整性；不检查术语和数字语义 |
| 5 | `/doc-edit purchase/index.md 更新批次一金额` | 用户明确要求或同意修改后调用（用户本人或 Claude 均可）；先确认范围，再项目外快照、限定修改、同步各文档、改后审计 |

**最短记法**：

```text
看状态 → /doc-map
做检查 → /doc-audit
做调研 → /research
改文档 → /doc-edit
```

---

## 1. 文件地图

```text
embodiedIntelligence/
├─ plan/                         # 主方案 index.md（唯一权威源）、开发计划 index_v2.md、原始需求 prompt.md（只读）
├─ purchase/                     # 采购清单 index.md、原始需求 prompt.md（只读）
├─ research/                     # 专项调研：hardware/、software/
├─ AGENTS.md                     # 项目宪法：文档地图、只读/修改协议、证据规则、已定案事实
├─ CLAUDE.md                     # Claude 入口：@AGENTS.md + Claude 专用约定
├─ CLAUDE_CONFIG_GUIDE.md        # 本文
├─ .gitignore                    # Python 缓存、本地设置与系统生成物
└─ .claude/
   ├─ settings.json              # 权限 + hooks 注册
   ├─ loop.md                    # /loop 的默认巡检提示词
   ├─ rules/
   │  ├─ 00-authority.md         # 常驻：权威顺序、只读、快照、同步矩阵
   │  ├─ 10-evidence.md          # 常驻：证据分级、引用、价格口径
   │  ├─ 20-terminology.md       # 常驻：术语、已定案事实、关键数字
   │  ├─ 31-purchase.md          # 仅 purchase/**：采购精简
   │  └─ 32-research.md          # 仅 research/**：调研格式
   ├─ skills/
   │  ├─ doc-map/SKILL.md        # /doc-map
   │  ├─ doc-audit/SKILL.md      # /doc-audit
   │  ├─ research/SKILL.md       # /research
   │  └─ doc-edit/SKILL.md       # /doc-edit（需用户明确要求或同意）
   ├─ agents/
   │  ├─ researcher.md           # 只读取证
   │  ├─ verifier.md             # 反证/事实核查
   │  └─ doc-auditor.md          # 跨文档一致性审计
   ├─ tests/                     # 配置、Hook 与审计工具的 unittest 回归测试
   └─ hooks/
      ├─ doc_map.py              # SessionStart：注入文档地图
      ├─ check_engine.py         # 断链、版本、术语、配置等检查逻辑
      ├─ check_docs.py           # /doc-audit 的 CLI、Git 变更收集与结果聚合
      ├─ guard_write.py          # PreToolUse：prompt.md 与危险删除拦截
      ├─ post_edit_check.py      # PostToolUse：编辑后轻量体检
      └─ readonly_reminder.py    # UserPromptSubmit：“梳理”类只读提醒
```

文件夹名不带数字前缀（2026-12-01 起）：`plan`、`purchase`、`research`；周报与问答两个文件夹已删除。

### 各文件什么时候进入上下文

| 文件 | 加载时机 | 说明 |
|---|---|---|
| `AGENTS.md` | 每次会话 | 由 `CLAUDE.md` 的 `@AGENTS.md` 导入；工具无关，Codex/Cursor 也能读 |
| `CLAUDE.md` | 每次会话 | Claude 专用入口；只放 Claude 相关约定，不重复 AGENTS 全部内容 |
| `.claude/rules/00/10/20` | 每次会话 | 常驻规则；负责权威顺序、证据、术语 |
| `.claude/rules/31/32` | 编辑对应目录时 | 路径域规则；只在改 `purchase`/`research` 时加载 |
| `.claude/skills/*/SKILL.md` | 调用技能时 | 描述常驻在技能列表；正文只在 `/xxx` 调用时加载 |
| `.claude/agents/*.md` | 派生代理时 | 描述常驻在代理列表；正文只在派生时加载 |
| `.claude/hooks/*.py` | 事件触发时 | 客户端执行，不进模型上下文 |
| `.claude/settings.json` | 每次会话 | 权限与 hook 注册；不写密钥 |

### 空占位说明

- `docs/` 当前不存在，不要当作现有目录引用；背景文档已丢失，查背景看 `plan/prompt.md` 的“背景”段。
- `research/hardware/index.md`、`research/software/index.md` 是 0 字节预留占位，不是正文。
- `research/hardware/charge.md` 是回充专项的正式调研文档，不是占位；`research/hardware/production.md` 是现场机（A2 标准版）定案依据。

---

## 2. 两种工作模式

### 2.1 梳理 / 检查：默认只读

触发词：梳理、整理、看一下、看看、检查、读取、分析、排查。

规则：

- 只允许读取、搜索、分析；禁止写入、编辑、创建、删除。
- 发现问题只列清单，不主动修复。
- `UserPromptSubmit` hook 会注入一条只读提醒；这只是提醒，不是硬拦截。
- 如果同时出现“梳理 + 修改”，先复述范围并请用户确认；确认前仍按只读。

### 2.2 明确修改：走 `/doc-edit`

触发词：改、更新、同步、落地、修复、重写。

流程：

1. 三验证：问题真实、定位准确、修改收益大于风险。
2. 项目外快照：系统临时目录下的 `embodied_snapshot_YYYYMMDD_HHMMSS/`（用 Python `tempfile.gettempdir()` 获取临时目录）；项目内**不建** backup。
3. 只改确认范围；发现新问题先停止报告。
4. 更新版本/日期/修订记录。
5. 按同步矩阵检查下游文档。
6. 跑 `/doc-audit --changed` 或 `check_docs.py --quick`。
7. 汇报改动、快照路径、审计结果、未解决项。

> `prompt.md` 是原始需求，任何情况下都不改；`guard_write.py` 会直接拒绝。

## 3. 四个技能

### 3.1 `/doc-map`：先看地图，再读文档

用途：在调研或修改前，确认当前版本、该读哪一份、哪一节。

```text
/doc-map
```

输出：

- 主文档与全部 `research/**/*.md` 专项文档的版本、日期、行数、待核数；会话摘要将专项待核数聚合为 `research` 总数。
- 两个 `prompt.md` 的只读状态。
- 空占位清单。
- “先读”建议：`plan/index.md` §2/§3/§5/§6/§10；采购看 `purchase`；回充看 `charge.md`；现场机看 `production.md`。

规则：只读；不要一次把 `plan/index.md` 全文读进上下文；按章节定点读。

### 3.2 `/doc-audit`：跨文档一致性审计

```text
/doc-audit --quick
/doc-audit --stale
/doc-audit --stale --scope plan
```

| 参数 | 作用 |
|---|---|
| `--quick` | 只查断链、版本漂移、团队口径、配置完整性；不列风格和逐条待核 |
| `--stale` | 额外列出所有 `待核/待验证/待询价/待确认/待实测/待补` 的 file:line |
| `--scope <path>` | 只看某个路径前缀，如 `plan`、`purchase/index.md` |
| `--changed` | 用 `git diff HEAD` 加未跟踪 Markdown 确定变更文档；保留跨文档版本漂移检查；与 `--scope` 互斥 |

输出级别：

- **P1**：会误导决策/采购，例如错误 SKU、错误回充路径、错误金额、断链。
- **P2**：版本漂移、术语、采购排序、配置版本漂移。
- **P3**：空占位/提示。当前两个 `research/*/index.md` 的 P3 是预期，不用修；`docs/` 当前不存在，不应产生占位项。

注意：`/doc-audit` 是只读技能，调用后本轮 `Edit/Write` 会被锁；**先改文件，再跑审计**。

### 3.3 `/research`：专项调研

```text
/research 宇树充电桩国内报价与交期
/research Go2 到货后必须实测哪些接口
```

流程：

1. 先查 `.claude/rules/20-terminology.md` 和 `plan` 相关章节；已定案就停止，不重复调研。
2. 把问题拆成 3–6 条可核验陈述，指定优先来源。
3. 用 `researcher` 取证，用 `verifier` 对关键结论做反证。
4. 输出证据表：事实 | 等级 | URL | 日期 | 原文/页码 | 置信度。
5. 输出“对各文档的影响”表。
6. **默认只读**；用户明确说“写入”后，下一轮走 `/doc-edit`。

联网降级链（既有环境实测，当前网络需复核）：

1. `curl` 可达：`docs.nav2.org`、`index.ros.org`、`gazebosim.org`、`endoflife.date`、`repo.ros2.org`、`unitree.com`、`doc-cdn.unitree.com`。
2. 宇树文档站是单页应用：先取 `https://robot-api.unitree.com/doc?space=developer&locale=zh` 的目录 JSON，再抓 `url` 字段的 CDN Markdown。
3. GitHub / 海外经销商：当前环境未提供 webReader，优先用 Playwright；如运行环境另外提供 webReader 也可使用，**一次一页**，避免 429。
4. `WebSearch` 用于发现线索；中文价格类查询很弱。
5. `WebFetch` 可能全部被拦；不要反复重试，直接换路径。
6. 抓不到写“无法访问，待补”，不要编造。

### 3.4 `/doc-edit`：唯一可写的技能

```text
/doc-edit purchase/index.md 更新批次一金额
/doc-edit plan/index.md §5 修正充电桩价格口径
```

特点：

- 调用条件（2026-11-27 更新，已去掉 `disable-model-invocation`）：**用户明确要求修改，或对复述过的范围明确同意后才能调用**；用户本人可直接运行 `/doc-edit`，Claude 只在满足该条件时调用，梳理类请求不调用。
- 先复述目标、变更点、受影响的下游文档；范围不清先停下。
- 快照到 `系统临时目录`，项目内不建 backup。
- 只改确认范围；更新版本/日期/修订记录；按同步矩阵检查各文档。
- 改后跑 `check_docs.py --quick`，只修本次引入的问题。

同步矩阵（摘自 `00-authority.md`）：

| 改动 | 必须检查 |
|---|---|
| 主方案结论/数字 | `purchase`、`research`；`plan/index_v2.md` 依据行与 §8 |
| 采购数字/SKU | `purchase` 总览与批次表、`plan/index_v2.md` §6.4 |
| 回充/外接雷达 | 各文档 + `research/hardware/charge.md` |
| 现场机 | `research/hardware/production.md` + 各文档的批次三段落 |
| 团队/范围（5 人） | `plan` §1/§7/§8/§9/§10-18、`plan/index_v2.md`、`purchase`、`research` |
| 版本号变化 | `AGENTS.md` / `CLAUDE.md` 的当前版本表 |

---

## 4. 三个只读代理

| 代理 | 用途 | 工具边界 | 输出 |
|---|---|---|---|
| `researcher` | 广搜、官方文档核验、价格/版本/许可查证 | 工具白名单排除写入；Bash 仅限 curl/查看/临时文件的提示词约束 | 证据表：事实/等级/URL/日期/原文/置信度 |
| `verifier` | 对关键结论反证 | 同上 | confirmed / refuted / unverified + 什么会改变判定 |
| `doc-auditor` | 各文档语义比对 | 工具白名单仅 `Read, Glob, Grep` | 问题表：级别/位置/问题/证据/建议同步点 |

使用方式：

- 直接自然语言：“用 researcher 查一下宇树 Go2 EDU Plus 的国内渠道价”。
- 或通过 `/research` 自动编排。
- 不要让代理写文件；写入统一回主线程走 `/doc-edit`。
- `doc-auditor` 的只读由工具白名单限制；`researcher`/`verifier` 的 Bash 边界是提示词约束，不是沙箱。

---

## 5. Hooks：四个自动护栏

| Hook | 事件 | 行为 | 是否阻塞 |
|---|---|---|---|
| `doc_map.py` | `SessionStart` | 注入 5 行文档地图：版本、先读哪节、待核数、空占位 | 否；只注入上下文 |
| `guard_write.py` | `PreToolUse`（Edit/Write/MultiEdit/Bash） | 拒绝改 `prompt.md`；拒绝把受保护文档写空；拒绝删除/移动/覆盖受保护文档；拒绝递归删根/通配符；拒绝 `for ... rm *.md` 批量删除 | 是；会给出拒绝原因 |
| `post_edit_check.py` | `PostToolUse`（Edit/Write/MultiEdit） | 编辑后检查断链、版本漂移、术语、采购排序 | 否；只注入提醒 |
| `readonly_reminder.py` | `UserPromptSubmit` | 命中“梳理/整理/看一下/检查/分析/排查”时提醒本轮只读 | 否；只提醒 |

受保护文档指 `plan/`、`purchase/`、`research/` 三个顶层文件夹里的 `.md`，以及任何位置的 `prompt.md`；`.claude/skills/research/` 这类同名子目录不在保护范围内。

被拦时怎么办：

- `prompt.md` 被拒：这是设计行为；原始需求不改，不要通过调整 Hook 绕过项目只读约束。
- 删除/覆盖文档被拒：改用受控流程；不要用 `rm`/`sed -i`/重定向绕过。
- 递归删除被拒：正常；项目文档不应被批量删除。
- 编辑后出现 `[post-edit]` 提示：先看提示内容，再决定是否修；它不阻塞。

> Hooks 是“防手滑”的护栏，不是安全边界；真正的写入判断仍在用户确认。

---

## 6. Rules：常驻与按路径加载

| 文件 | 加载时机 | 内容 |
|---|---|---|
| `00-authority.md` | 每次会话 | 文档权威顺序、只读、快照、同步矩阵 |
| `10-evidence.md` | 每次会话 | 证据分级、引用格式、价格/日期口径、不得编造 |
| `20-terminology.md` | 每次会话 | 拓展坞/外挂 x86 等术语、已定案事实、关键数字 |
| `31-purchase.md` | 编辑 `purchase/**` | 推荐项在前（方案 A）、只列最匹配方案、价格口径 |
| `32-research.md` | 编辑 `research/**` | 证据表、结论/冲突/未确认三分 |

为什么不全塞进一个 `CLAUDE.md`：

- 常驻内容越少，上下文越省。
- 采购/调研的风格只在编辑对应目录时加载，避免互相干扰。
- 常驻规则保持短小，只放“每次都必须知道”的边界。

---

## 7. Loop：会话内定时巡检

`.claude/loop.md` 已经写好默认提示词：

```text
/doc-audit --quick

只做只读检查：断链、版本漂移、团队口径、配置完整性；不检查术语和数字语义。
与上次相比没有变化时只回复“无变化”。不要修改任何文件。
```

用法：

```text
/loop 30m      # 编辑期，每 30 分钟跑一次默认巡检
/loop 1d       # 调研期，每天跑一次
```

注意：

- `/loop` 是**会话级**定时任务，7 天后过期；不是项目 cron。
- 循环里跑的是只读 `/doc-audit`，不会自动改文件。
- 真无人值守：用当前系统的任务调度执行 `claude -p "/doc-audit --stale"`。`/schedule` 不适用——那是云端任务，从 GitHub 远端重新 clone、没有本地未提交内容与项目 MCP（本仓库无 `.mcp.json`），且需 claude.ai 订阅登录。
- 结束循环：按 `/loop` 的提示停止，或直接结束当前会话。

## 8. 六个典型工作流

### 8.1 新调研一个主题

```text
/research <问题>
```

1. 技能先查“是不是已经定过”；已定案就停。
2. 未定案：researcher 取证 → verifier 反证 → 证据表。
3. 你看证据表，决定是否写入。
4. 要写：下一轮 `/doc-edit research/<topic>/index.md 新增调研`。
5. 若结论会改主方案：先改 `plan`，再按同步矩阵检查其他文档。

### 8.2 发现文档不一致

```text
/doc-audit --quick
/doc-audit --stale --scope purchase
```

1. 看 P1/P2 清单，确认是“真不一致”还是“有意的口径差异”。
2. 拿不准的标“待确认”，不要自动改。
3. 要修：`/doc-edit <文件> <具体变更>`。
4. 改完再跑一次 `--quick`，确认没有新增问题。

### 8.3 改一个采购数字（跨文档同步）

这是最容易漏改的场景。推荐顺序：

1. `/doc-edit plan/index.md §5 更新 <项目> 金额`
2. 同步 `purchase` 总览/批次表与 `plan/index_v2.md` §6.4。
3. 检查 `research` 是否有对应证据。
4. 跑 `/doc-audit --quick`。

### 8.4 改现场机（量产机）结论

现场机是 2026-12-01 已定案事项（宇树 A2 标准版为主力，B2 成套机为备选），改动前先读 `research/hardware/production.md`。

```text
/doc-edit plan/index.md §5 修正现场机口径
```

同步矩阵：`production.md` + 各文档的批次三段落；重点检查：

- 防护是否仍按软指标写（不再要求整机 IP67）。
- 充电是否仍为“A2 智能自主充电桩为主，接触式充电板加自研对接为备”。
- 算力是否仍为“板载 x86 i7 运行全部软件，外挂 x86 不上现场机”。
- 是否把备选 B2 写回了主力。

### 8.5 改回充结论

回充是 2026-11-26 已定案事项，改动前先读 `research/hardware/charge.md`。

```text
/doc-edit plan/index.md §5 修正回充口径
```

同步矩阵：各文档 + `charge.md`；重点检查：

- 验证机是否仍为 EDU Plus（NX 拓展坞、不含外接雷达）。
- 回充是否仍为“Nav2 回桩 + 二维码回充服务”。
- 是否误把宇树 SLAM 导航服务写回来。
- 是否误写“需要外接雷达”。

### 8.6 版本升级

```text
/doc-edit plan/index.md <变更>
```

1. 改 `plan` 文件头版本行 + 文末版本记录。
2. 同步 `AGENTS.md` / `CLAUDE.md` 的当前版本表；`check_docs` 会检查 `config-version-drift`。
3. 同步 `plan/index_v2.md` 的依据行与 §8 差异表。
4. 跑 `/doc-audit --quick`。

---

## 9. 排障

| 现象 | 原因 | 处理 |
|---|---|---|
| `Edit is disabled for this session` | 调用了只读技能（`/doc-map`、`/doc-audit`、`/research`） | 下一轮或新会话恢复；先改文件、再跑审计 |
| 改 `prompt.md` 被拒绝 | 原始需求只读，`guard_write` 拦截 | 不要改，也不要绕过 Hook；这是项目只读约束 |
| `/doc-audit` 报 P3 占位 | 两个空 `research/*/index.md` 是预留占位 | 预期，不用修；`docs/` 当前不存在，不应报占位 |
| WebFetch 全部失败 | 本机网络策略拦截 | 改用 curl / 宇树目录 API / Playwright；如环境提供 webReader 也可使用；抓不到就写“待补” |
| Git Bash 中文乱码 | 控制台编码问题 | 落盘到 `系统临时目录` 再用 Read；脚本显式 UTF-8 |
| 长文件写入被截断 | 单次输出上限 | Write 首段并留占位标记，再逐段 Edit 追加 |
| `check_docs --json` 管道乱码 | Git Bash 管道的 stdin 编码 | 直接看文本输出，或落盘后用 Read/Python 读 |
| `/doctor prompt-audit` 没反应 | 内建斜杠命令只在交互界面执行，`-p` 会当普通文本 | 在 Claude Code 交互界面输入 |
| `/skill-doctor` 超时 | 同上；`-p` 模式下可能挂起 | 交互界面运行；或看本文的体量统计 |
| trust 警告 | 新目录/新机器未接受 trust | 在项目目录交互式运行 `claude`，接受 trust |
| 配置版本漂移 | 升了 `plan` 但没改 `AGENTS.md`/`CLAUDE.md` | `check_docs` 会报 `config-version-drift`；按提示同步 |

> Hooks 是护栏，不是安全边界；真正的判断仍在“用户确认 + 受控流程”。

---

## 10. 当前状态（2026-12-01 快照）

| 文档 | 版本/日期 | 备注 |
|---|---|---|
| `plan/index.md` | v1.18 / 2026-12-01 | 主方案；团队 5 人、研发 A/B/C 均衡分工；三阶段口径；不做插件级 C++ 定制；现场机 A2 标准版（备选 B2 成套机） |
| `plan/index_v2.md` | v2.9 / 2026-12-01 | 开发计划（执行用），不替代主方案；依据主方案 v1.18 |
| `purchase/index.md` | 2026-12-01 | 采购清单；批次一约 9.5–11 万元；批次三现场机 A2 标准版 |
| `research/hardware/charge.md` | 2026-11-26 | 回充定案依据 |
| `research/hardware/production.md` | 2026-12-01 | 现场机定案依据；含 B2 旧定案的历史说明 |
| `docs/` | 当前不存在 | 背景文档已丢失；查背景看 `plan/prompt.md` |

**已定案，不要重新讨论**：

- 团队 5 人（研发 3 人记为研发 A、研发 B、研发 C，不区分前后端；不设专职测试）；不设专职 C++，本期不做插件级 C++ 定制。
- 三人均衡分工：研发 A 管机载集成（T+3 起接感知集成与回充流程），研发 B 管平台与工具链（CI 与回归流水线、机器人-平台接口），研发 C 管导航与巡检编排。
- 识别口径：必须档为人员入侵、数字表读数（数显表，OCR）；争取档为指示灯、指针表读数。
- 研发阶段三阶段：MVP 阶段（P0+P1）→ 功能集成（P2）→ 量产机改造（P3）。
- 验证机 Go2 EDU Plus，NX 拓展坞，不含外接雷达；充电桩随验证机采购。
- 回充 = Nav2 回桩 + 官方二维码回充服务；不采用宇树 SLAM 导航，不依赖外接雷达。
- 外挂 x86 跑 Ubuntu 24.04 + ROS 2 Jazzy 与首版推理；板载 Orin 仅预留 TensorRT 提速；不刷机。
- 四足，不做二足/人形；Go2 只用于研发/演示，不进工厂现场。
- 现场机：宇树 A2 标准版为主力，B2 成套机为备选；防护是软指标；充电主选 A2 智能自主充电桩，接触式充电板加自研对接为备；上装安装与走线由厂商或集成商完成；外挂 x86 不上现场机（2026-12-01）。

**项目级待办（不是配置问题）**：

- 分工书面确认：平台最小页面已排给研发 B，整套分工待负责人书面确认（`plan` §7、§10-18）。
- 询价与验收：P0 验证机 EDU Plus、充电桩，到货实测雷达型号、`/utlidar/robot_odom`、JetPack/TensorRT、NX 拓展坞、二维码回充成功率；T+6 起现场机 A2 标准版（板载 i7 的型号与内存、充电桩对接方式、上装安装、交期与保修边界）。

---

## 11. 一页速查

### 命令

| 命令 | 用途 | 是否可写 |
|---|---|---|
| `/doc-map` | 看文档地图、版本、待核项 | 只读 |
| `/doc-audit --quick` | 快速一致性检查 | 只读 |
| `/doc-audit --stale` | 列出所有待核项 | 只读 |
| `/research <问题>` | 专项调研、取证/反证 | 默认只读 |
| `/doc-edit <文件> <意图>` | 受控修改文档 | 可写，需用户明确要求或同意 |
| `/loop 30m` | 编辑期定时巡检 | 只读 |
| `/loop 1d` | 调研期每日巡检 | 只读 |

### 不要做

- 不要改 `prompt.md`。
- 不要在项目内建 `*_backup.md`；快照放 `系统临时目录`。
- 不要用 `rm` / `sed -i` / 重定向批量改文档。
- 不要把“待核/待询价”直接写成确定结论。
- 不要用记忆代替 `plan/index.md` 的当前版本。
- 不要让子代理写文件；写入回主线程走 `/doc-edit`。

### 关键路径

```text
读：plan/index.md §2/§3/§5/§6/§10
采购：purchase/index.md
回充：research/hardware/charge.md
现场机：research/hardware/production.md
采购风格：.claude/rules/31-purchase.md
调研格式：.claude/rules/32-research.md
```

---

*本文档是配置说明，不是项目方案；项目结论以 `plan/index.md` 为准。配置版本与文档版本变化时，优先相信 `/doc-map` 与 `check_docs.py` 的实时输出。*

