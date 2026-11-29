# 文档权威与修改边界（常驻）

## 权威顺序

1. `1_plan/index.md`：主方案，唯一权威源。
2. `2_report/index.md`：内部周报口径，是主方案的 5 人/6–8 个月裁剪版。
3. `3_question/index.md`、`4_purchase/index.md`、`1_plan/index_v2.md`：解释、采购与执行用开发计划，必须与主方案一致；`index_v2.md` 不替代主方案，差异记在其 §8。
4. `5_research/**`：专项证据；`5_research/hardware/charge.md` 是回充定案依据。
5. `1_plan/prompt.md`、`2_report/prompt.md`、`3_question/prompt.md`、`4_purchase/prompt.md`：原始需求，**只读**。

遇到冲突：先报告“哪份文档、哪一行、与哪条权威结论冲突”，不要直接改。

## 只读模式

用户说“梳理/整理/看一下/检查/分析/排查/读取”时，只允许读、搜、分析；禁止写入、编辑、创建、删除。问题列清单，不修复。混合表述先确认范围。

## 修改前置

- 三验证：问题真实存在、定位准确、修改收益大于风险。
- 只改用户确认的范围；发现新问题先停止报告。
- 不修改 `prompt.md`；钩子会拒绝。

## 快照

- 项目内**不建** `*_backup.md`、`report_v*.md` 等备份文件。
- 需要比对时，快照到项目外的系统临时目录（用 Python `tempfile.gettempdir()` 获取），并在汇报中写明路径。

## 同步矩阵

| 改动 | 必须检查 |
|---|---|
| 主方案结论/数字 | `2_report`、`3_question`、`4_purchase`、`5_research` 对应段落；`1_plan/index_v2.md` 依据行与 §8 |
| 采购数字/SKU | `2_report` §11/§12、`4_purchase` 总览与批次表 |
| 回充/外接雷达 | 五份文档 + `5_research/hardware/charge.md` |
| 团队/范围（5 人） | `2_report` §01/§04/§10、`1_plan` §1/§7/§8/§9/§10-18 |

## 占位

`0_docs/` 当前不存在，不要当作现有目录引用；`5_research/hardware/index.md`、`5_research/software/index.md` 是 0 字节预留占位，不是正文。背景文档已丢失，引用背景看 `1_plan/prompt.md`。
