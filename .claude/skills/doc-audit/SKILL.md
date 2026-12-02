---
name: doc-audit
description: 对本仓库各文档做只读一致性审计：断链、版本漂移、术语/数字不一致、待核项、采购风格。输出带 file:line 的问题表，不改文件。
argument-hint: "[--quick|--changed|--stale] [scope]"
allowed-tools: Read, Glob, Grep, Bash, Agent
disallowed-tools:
  - Edit
  - Write
  - MultiEdit
  - NotebookEdit
---

# /doc-audit

## 模式

| 参数 | 做什么 |
|---|---|
| `--quick` | 只跑断链、版本漂移、团队口径、配置完整性；不列风格和逐条待核 |
| `--changed` | 用 `git diff HEAD` 加未跟踪文件确定变更文档；保留跨文档版本漂移检查 |
| `--stale` | 额外列出所有 `待核/待验证/待询价/待确认/待实测/待补` 的 file:line |
| `scope` | 路径前缀，如 `plan`、`purchase/index.md` |

## 步骤

1. 运行：
   ```bash
   python3 .claude/hooks/check_docs.py --json --quick
   # 或
   python3 .claude/hooks/check_docs.py --json --stale --scope plan
   ```
2. `--quick`：直接把结果整理成表，给出结论；不要改文件。
3. 其余模式：把脚本结果 + 范围 + 权威顺序交给 `doc-auditor` 代理，要求它做语义比对：
   - 版本/日期引用
   - 采购数字、SKU、批次金额
   - 回充/雷达/算力拓扑
   - 团队与范围（**5 人为准**：研发 3 + 产品 1 + 负责人 1，不设专职测试；`plan` v1.18 已同步；人员统一称研发 A/B/C，三人均衡分工——感知集成与回充归研发 A、平台与工具链归研发 B、导航归研发 C；识别必须档为人员入侵、数字表读数（数显表 OCR），争取档为指示灯、指针表读数；如正文再出现 6 人/7 人/专职测试/C++ 专职/外部顾问表述，或用前后端称谓指人、旧分工（历史修订记录与 prompt.md 除外），标待同步）
   - 研发阶段名（**MVP 阶段 → 功能集成 → 量产机改造**；"研发启动""实机打通（作为阶段名）"标待同步）
   - 现场机：宇树 A2 标准版为主力、B2 成套机为备选（2026-12-01 定案，见 `research/hardware/production.md`）；防护是软指标；外挂 x86 不上现场机。如正文再出现"P3 现场用 B2（IP67）""现场机必须整机 IP67"（历史修订记录与 2026-12-01 的历史说明除外），标待同步
   - 术语（拓展坞、外挂 x86）与旧文件名
   - 采购排序
4. 合并去重，输出：

```markdown
| 级别 | 位置 | 问题 | 证据 | 建议同步点 | 置信度 |
```

级别：P1 = 会误导决策/采购、断链；P2 = 版本、术语、风格；P3 = 占位/提示。

## 规则

- 只读；不要编辑、不要创建备份。
- 区分“真不一致”与“有意的口径差异”；拿不准标“待确认”。
- 不把 `prompt.md` 的内容当风格问题（它只读）。
- 结论要能回指 `file:line` 或章节。
- 审计完问用户“哪些要修”，不要自动修。
