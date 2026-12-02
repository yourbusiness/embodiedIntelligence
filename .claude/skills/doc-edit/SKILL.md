---
name: doc-edit
description: 文档修改流程：范围确认、项目外快照、限定修改、版本/修订记录、文档同步、改后审计。用户明确要求或同意修改后才可调用（用户本人或 Claude 均可）；梳理类请求、范围未经用户同意时不得调用。
argument-hint: "<目标文件> <修改意图>"
---

# /doc-edit

> 调用条件：用户已明确要求修改，或对复述过的范围明确表示同意。用户本人可直接运行 `/doc-edit`；Claude 只在满足该条件时调用，"梳理/分析/看一下"类请求一律不调用。`prompt.md` 一律不改；钩子会拒绝。

## 1. 定范围

先复述三件事，请用户确认：

- 目标文件与章节
- 具体变更点（数字/结论/术语/结构）
- 受影响的下游文档（见同步矩阵）

用户已在对话中对同一范围明确同意的，复述一遍即可执行，不重复追问。

范围不清或用户说“顺便再改…”，先停下确认。

## 2. 读上下游

- 目标文件的相关段落
- `plan/index.md` 中对应权威段
- 所有引用该结论的下游段落（用 Grep 搜关键词/数字）
- `research/hardware/charge.md`（若涉及回充/雷达）、`research/hardware/production.md`（若涉及现场机）

## 3. 项目外快照

项目内**不建** backup。用 Python 取系统临时目录，例如：

```bash
python3 -c "import os,tempfile,datetime; p=os.path.join(tempfile.gettempdir(),'embodied_snapshot_'+datetime.datetime.now().strftime('%Y%m%d_%H%M%S')); os.makedirs(p); print(p)"
```

把将要改的文件按相对路径复制进去，并记录快照路径。

## 4. 修改

- 只改确认范围；发现新问题先停止报告。
- 保留原有证据等级、`待核/待确认` 标记与来源口径。
- 更新显式版本/日期/修订记录：
  - `plan/index.md`：文件头版本行 + 文末版本记录
  - `plan/index_v2.md`：文件头版本行 + 文末修订记录
  - 版本号变化时同步 `AGENTS.md` / `CLAUDE.md` 的当前版本表；`check_docs` 会检查 `config-version-drift`
  - `purchase/index.md`：文件头“日期”
  - `research/**/*.md`：文件头“日期”

## 5. 同步矩阵

| 改动 | 检查 |
|---|---|
| 主方案结论/数字 | `purchase`、`research`；`plan/index_v2.md` 依据行与 §8 |
| 采购数字/SKU | `purchase` 总览与批次表、`plan/index_v2.md` §6.4 |
| 回充/雷达 | 各文档 + `charge.md` |
| 现场机 | `production.md` + 各文档的批次三段落 |
| 团队/范围（5 人） | `plan` §1/§7/§8/§9/§10-18、`plan/index_v2.md`、`purchase`、`research` |

## 6. 改后验证

```bash
python3 .claude/hooks/check_docs.py --json --quick
```

再按需跑 `/doc-audit`。只修本次引入的问题；历史问题列出来，不顺手改。

## 7. 汇报

- 改动文件与版本
- 快照路径
- 审计结果（P1/P2/P3）
- 未解决/待确认项
- 是否已同步各文档
