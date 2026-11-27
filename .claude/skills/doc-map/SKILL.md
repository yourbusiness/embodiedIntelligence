---
name: doc-map
description: 输出本仓库五份文档的当前版本、日期、章节、空占位与待核项；在调研或修改前用来定位该读哪一份、哪一节。只读。
argument-hint: ""
allowed-tools: Read, Glob, Grep, Bash
disallowed-tools:
  - Edit
  - Write
  - MultiEdit
  - NotebookEdit
---

# /doc-map

## 做什么

运行项目脚本，给出文档地图：

```bash
python .claude/hooks/doc_map.py --format markdown
```

然后向用户展示一张表：文件、角色、版本、日期、行数、待核数；并补充：

- **先读**：`1_plan/index.md` §2/§3/§5/§6/§10；采购看 `4_purchase/index.md`；回充看 `5_research/hardware/charge.md`。
- **只读**：4 个 `prompt.md`。
- **占位**：`0_docs/`、`5_research/hardware/index.md`、`5_research/software/index.md` 是预留，不是正文。
- **当前口径**：团队 5 人（研发 3 + 产品 1 + 负责人 1，不设专职测试）；人员统一称研发 A/B/C，三人均衡分工（感知集成与回充归研发 A，平台与工具链归研发 B，导航归研发 C）；验证机 EDU Plus（NX 拓展坞，不含外接雷达）；回充 = Nav2 回桩 + 二维码回充服务，自动回充为功能集成退出标准（必须档）；外挂 x86 跑 Jazzy。

## 规则

- 只读；不要编辑任何文件。
- 版本号以脚本输出为准；不要凭记忆。
- 如果脚本不可用，用 Read/Grep 直接读取文件头与 `##` 标题，说明降级原因。
- 不要一次把 1_plan/3_question 全文读进上下文；按章节定点读取。
