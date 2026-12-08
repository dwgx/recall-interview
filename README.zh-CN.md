# Recall Interview · 回忆访谈

**给零散的回忆，一个可以继续讲下去的入口。**

[English](README.md) · [互动指南](https://dwgx.github.io/recall-interview/) · [Skill](skills/recall-interview/SKILL.md) · [研究说明](research/README.md)

Recall Interview 是一个开放的访谈 Skill，用于梦境片段、生活经历、口述史和事件复盘。它让助手沿本人给出的线索继续，帮助组织难以表达的内容，并提出有用的下一问。需要写故事时，可以明确切入创作。

当前版本：**0.2.0-alpha.1**。这是基于研究设计、仍在评估的访谈工作流，不是新训练的模型，也没有声称能够完整恢复或认证个人记忆。

## 能做什么

- 承接已有上下文，不反复要求从头开始。
- 在有帮助时，按场景、时间、人物与直接知悉内容整理片段。
- 使用本人原词、可选草图、已知事件锚点或本人授权的既有记录，一次尝试一条线索。
- 分清新增回忆、表达更清楚、从记录得知、助手推测和后来创作。
- 保留“可能”“好像”、更正、不同版本及尚不明确的关系。
- 支持冷静调查员、温和倾听者、精确记录员和自定义表达风格。
- 自然切换回忆、整理、研究、创作与暂停。

未知可以保留。说得更多、感到更鲜明和更有把握，是不同的变化，不能单独证明原经历是什么。

## 如何使用

[互动指南](https://dwgx.github.io/recall-interview/)中的线索工作台使用预写的合成情境，是离线规则演示；没有接入 AI 服务，也不要求访客提交私人回忆。

实际使用时，通过宿主支持的方式安装或加载 [`skills/recall-interview/`](skills/recall-interview/)，然后告诉助手：

> 使用 recall-interview，从我已经讲过的内容继续，以冷静调查员风格帮助我。需要追问时，一次只问一个有依据的问题。

“先别问，我还没讲完”“先整理”“先研究方法”“这段当小说写”，都应当直接改变当前工作。无需反复走开场流程。

附带 [Agent 输入输出约定](skills/recall-interview/references/records-and-agent.md)，便于接入自己的宿主。当前仓库没有配置外部模型 API、后台常驻服务或自动语音转录。

## 离线脚本

Python 3.9 及以上，仅使用标准库。从仓库根目录运行：

```bash
python -X utf8 skills/recall-interview/scripts/quote_trace.py draft.md raw/ --output new-report.json
python -X utf8 skills/recall-interview/scripts/validate_session.py skills/recall-interview/assets/session.example.json
python -X utf8 -B skills/recall-interview/scripts/test_tools.py -q
```

引文工具定位原话出现在哪份素材、哪条消息和哪个位置；会话工具检查引用、更正和来源关系。它们不替代对意思的核对，也不判断事件真假。需要归一化匹配时使用 `--normalized-candidates`，结果会明确标为待核对候选。

## 研究与迭代

我们将原始研究、社区经验、源码审查和实际测试分开记录。社区好用的做法先转为可检验的假设，再考虑加入默认方法；不会因为作者、机构或模型自称有效就直接采用。

现阶段重点是：判断本人卡在哪一处，再选择合适的线索形式。空间难说清可以尝试本人草图，事件关系难说清可以用暂定时间线，人物与话语混淆可以分开记录后再连接。不会为填满分区而补出内容。

[研究说明](research/README.md)与 [`evaluations/`](evaluations/)记录证据范围、执行过的检查和未解决的问题。合成场景测试通过，不代表真实人的回忆效果已经得到证明。

欢迎提交具体的交互失败、原始论文、中文及其他语言改进、可访问性修复和小型工具。公开问题请使用合成或真正去除身份信息的材料，详见 [贡献指南](CONTRIBUTING.md)。

## 许可

项目原创代码与文档采用 MIT。原话追溯脚本实际改编自 [parents-memoir](https://github.com/420692023-netizen/parents-memoir)，保留作者 **龚建新 (Gong Jianxin)** 的完整 MIT 版权与许可；具体版本和修改范围见 [第三方声明](skills/recall-interview/references/third-party-notices.md)。

论文和其他审阅项目保留各自许可。我们没有自动将它们变成训练数据，也不代表任何执法、研究机构或模型厂商。
