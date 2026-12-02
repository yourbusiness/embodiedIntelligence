@AGENTS.md

# CLAUDE.md — Claude Code 项目入口

## 本项目的 Claude 专用约定

- 默认只读；“梳理”类请求绝不写入。修改必须用户明确确认后走 `/doc-edit`。
- 先 `/doc-map` 或读 `plan/index.md` §2/§3/§5/§6/§10；不要一次读全量 200KB。
- 当前主方案 v1.18（2026-12-01）。版本号以文件头/文末记录为准，不凭记忆。
- 现场机为宇树 A2 标准版（2026-12-01 定案，B2 成套机为备选），详见 `research/hardware/production.md`。
- 文件夹名不带数字前缀（`plan`、`purchase`、`research`、`docs`）；周报与问答两个文件夹已删除，不要再引用。
- 团队口径按 5 人（2026-11-27 定案：研发 3 + 产品 1 + 负责人 1，不设专职测试），本期不做插件级 C++ 定制；研发 3 人统一称研发 A/B/C（不区分前后端），按主线均衡分工——感知集成与回充归研发 A、平台与工具链归研发 B、导航归研发 C（2026-11-27 定案，详见 AGENTS.md §5）；识别必须档为人员入侵、数字表读数（数显表 OCR），争取档为指示灯、指针表读数；如正文再出现 6 人/7 人/专职测试/C++ 专职/外部顾问表述，或用前后端称谓指人（历史修订记录与 prompt.md 除外），报告为待同步。
- 研发阶段为三阶段：MVP 阶段（P0+P1）→ 功能集成（P2）→ 量产机改造（P3）。
- 引用用 `file:line` 或章节号；价格/交期/许可必须带日期和“以询价为准”。

## 可用配置

- Skills：`/doc-map` `/doc-audit` `/research` `/doc-edit`
- Agents：`researcher`（取证）、`verifier`（反证）、`doc-auditor`（一致性审计）——均只读
- Hooks：`prompt.md` 写入拦截、会话启动注入文档地图、编辑后体检、“梳理”类只读提醒
- Loop：`.claude/loop.md`；编辑期 `/loop 30m`，调研期 `/loop 1d`；会话级，7 天过期

## 联网与跨平台注意事项

- WebFetch 可能全部被拦；shell 连不上 GitHub。优先用 curl 访问可达站点；当前环境未提供 webReader，GitHub/海外站点优先用 Playwright，如运行环境另外提供 webReader 也可使用。一次一页，避免 429。
- 宇树文档站是单页应用：先取 `https://robot-api.unitree.com/doc?space=developer&locale=zh` 的目录 JSON，再抓 `url` 字段的 CDN Markdown。
- 项目 Hook 当前统一使用 `python3`，启动前需确认该命令可用。
- Windows Git Bash 直接打印 UTF-8 会乱码：先落盘到系统临时目录，再用 Read 查看；脚本 stdout 显式 UTF-8。
- 一次写三四千字以上会撞输出上限：Write 首段并留 `<!--CONTINUE-->`，再逐段 Edit 替换。
- 不要编造来源；抓不到就写“无法访问，待补”。

## 记忆与冲突

- 跨会话事实可写 memory，但项目结论以仓库文档为准；冲突先报告。
- 项目内不留 backup；需要比对时快照到系统临时目录（用 Python `tempfile.gettempdir()` 获取）。
