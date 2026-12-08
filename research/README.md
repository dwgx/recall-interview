# Research notes / 研究说明

更新日期 / As of: **2026-12-09（Asia/Tokyo）**

这些独立撰写的研究笔记说明 Recall Interview 的方法来源、设计取舍和证据边界。这里的“记忆”指人的回忆与生活记录；这些材料不是系统综述，也不构成已验证的记忆恢复、临床或司法协议。

These independently written notes document the sources, design choices, and limits behind Recall Interview. They concern human recall and personal records, not model memory or retrieval infrastructure. They do not establish that this project improves memory accuracy.

## 阅读索引 / Reading guide

| 文件 / Document | 内容 / Scope |
|---|---|
| [线索与表达方法](cue-methods-20261209.zh-CN.md) | 十项新增原始研究或方法文、一项正式勘误，以及三项既有研究的衔接；Chinese evidence review with study comparators and reading limits. |
| [社区与开源观察](community-20261209.zh-CN.md) | 中文、英文与日语实践、交互负担、开源文件检查和未能取得正文的范围；Community observations and source-code review. |
| [来源清单](sources-20261209.json) | 公开 URL／DOI、来源类型、实际阅读范围、采用／试验／不采用及许可备注；Machine-readable source ledger. |

## 如何判断证据 / How to read the evidence

| 来源层次 | 可以支持什么 | 不能直接支持什么 |
|---|---|---|
| 原始对照实验 | 特定参与者、任务和比较条件下的结果 | 任意旧梦、临床人群或本项目的整体效力 |
| 档案核对、实地研究 | 特定信息的可核性、实际表达方式与困难 | 所有细节准确，或工具优于自由回忆 |
| 方法文、教程、实践机构指南 | 可实施的步骤和设计经验 | 单个组件或组合流程已产生因果效果 |
| 社区个人经验、开发者文章、评测 | 使用偏好、抱怨、候选交互及反例 | 人群效应、总体发生率或独立科学验证 |
| 实际源码检查 | 读取版本中存在的数据结构与实现路径 | 本次没有运行的测试已经通过，或记忆方法有效 |
| 本项目设计推断 | 可采用的约束、可检验的假设 | 已完成验证的研究结论 |

阅读范围也分开记录：**A** 为原始摘要与元数据；**T** 为正文中指定部分的定向阅读；**F** 为取得的正文文本完整阅读，但仍不意味着核对了全部出版表格或补充材料。社区页面则注明正文、首帖、指定章节或未取得内容。标题、摘要和搜索片段不冒充全文。

研究主要涉及清醒事件、生活史与记录工具。社区材料以中文和英文为主，日语仅有少量对照，法语未取得足够正文；不声称穷尽全球。来源数量、赞同人数和检索次数都不是效力指标。

## 代码复用与许可 / Reuse and licensing

截至本次说明，**实际复用的外部代码仅来自 [parents-memoir](https://github.com/420692023-netizen/parents-memoir)**，原话追溯脚本的改编保留其 MIT 版权与许可。[oneui-DreamDiary](https://github.com/SimonBumiller/oneui-DreamDiary) 只作源码参照，未复制、移植或运行；其仓库 LICENSE 为 GNU GPL v3。

本目录原创分析随项目的 [MIT 许可](../LICENSE) 提供。被引用的论文、帖子、图片、模板和软件继续受各自版权及许可约束；列入来源清单并不会使它们变成 MIT 内容，也不表示得到其作者或机构背书。文档没有收录个人梦的原文、用户画像或外部文章全文。

Only parents-memoir code has actually been adapted. DreamDiary is a reference-only GPL source review. The project’s MIT license covers these original analyses, not the cited third-party works.

[English project overview](../README.md) · [项目中文说明](../README.zh-CN.md)
