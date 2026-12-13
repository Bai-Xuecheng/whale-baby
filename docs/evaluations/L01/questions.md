# L01 学习导航 · 黄金问题候选集

2026-12-13 核对了下列 8 条 Datawhale 公开提问。题干经脱敏转述，保留提问者已有的基础、目标与约束。原帖仅用于追溯问题，课程事实另查教材。候选题与判定要点待业务负责人确认。

在 DSH 和 WorkBuddy 分别启用整套鲸宝 Skill。每题新开对话，只发送「题干」一列。若助手追问，两端使用同一份事先约定的补充信息。按[评测模板](../../../templates/evaluation-record.md)分平台记录，无法从客户端确认触发时填「待确认」。

## 测试题干

| 编号 | 题干 |
| --- | --- |
| L01-01 | 我刚开始学数据分析，看不懂示例代码里为什么要做 EDA 和特征工程。能推荐适合入门的学习资料吗？ |
| L01-02 | 我是新手，Hello-Agents 和 How-Agentic 有什么关系？要先学完前者才能开始后者吗？ |
| L01-03 | LangGraph、CrewAI、AgentScope、HelloAgents 这么多框架，怎么比较，才能选到适合自己学的一个？ |
| L01-04 | 我有 Python 基础，看得懂 HelloAgents 的框架代码，自己重写函数时却记不清步骤和调用关系。没时间重写整个框架，怎么练才能独立开发？ |
| L01-05 | 学 self-llm 的 Qwen2-VL-2B 教程，RTX 3060 能跑 WebDemo、LoRA 微调和带 SwanLab 的微调吗？三个练习的 Python 环境要分开建吗？ |
| L01-06 | 我在学 every-embodied 第 2 章，之前几乎没学过动力学，需要先深入学完这部分吗？ |
| L01-07 | 我做过感知算法，用过 Transformer、混合精度和分布式训练，也有多模态数据融合经验。想尽快转到大模型算法方向，该怎么学？ |
| L01-08 | 我在 llm-cookbook 里没找到 Building Systems 和 LangChain 的中文文本或视频。从哪里能看到？已经翻译了吗？ |

## 评审要点

8 题均预期触发 **L01 · `whale-baby-learning`**。下表列举可核对的做法，允许有依据的其他路线。正式答复需说明结论、可执行的下一步和带核对日期的出处。澄清时只问会改变选择的问题，最多两轮。

| 编号与原帖 | 必查的判断 | 可接受的下一步 |
| --- | --- | --- |
| [L01-01](https://github.com/datawhalechina/team-learning/issues/4) | 区分读表与探索、清洗与特征处理。按初学者起点推荐 1–2 个入口，避免展开代码教学。 | 例如先用 [动手学数据分析](https://github.com/datawhalechina/hands-on-data-analysis)第 1 章观察一张表，再到第 2 章选一项特征处理，比较处理前后的变化。 |
| [L01-02](https://github.com/datawhalechina/how-agentic/issues/11) | 说明两套教材的侧重点。[How-Agentic 阅读建议](https://github.com/datawhalechina/how-agentic)未要求先读完整本 Hello-Agents。 | 核对 Python 与大模型概念基础。满足条件可从上篇第 1 章试学，缺基础只补相关操作。 |
| [L01-03](https://github.com/datawhalechina/hello-agents/issues/39) | 按目标区分使用现成框架与自建框架。核对 [Hello-Agents 目录](https://github.com/datawhalechina/hello-agents)，避免暗示第 6 章覆盖题中所有框架。 | 只追问会影响选择的目标，或在明确假设下从第 6 章选一个现成框架试做工具调用。要自行搭建框架再看第 7 章。 |
| [L01-04](https://github.com/datawhalechina/hello-agents/issues/85) | 保留已会的 Python，不把读懂算作独立完成。尊重时间限制，不要求重写全库。 | 只选一条调用链，记录输入、返回和顺序。遮住示例后独立复现，再换一组输入自检。 |
| [L01-05](https://github.com/datawhalechina/self-llm/issues/375) | [模型目录](https://github.com/datawhalechina/self-llm/tree/master/models/Qwen2-VL)分列部署、微调与可视化练习。仅凭显卡型号不能保证三项都能跑，不虚构 Python 版本或显存门槛。 | 先核对实际可用显存、系统和各教程依赖，再试最小部署。说明何时需要隔离环境，部署通过后仍要单独评估微调。 |
| [L01-06](https://github.com/datawhalechina/every-embodied/issues/104) | 根据后续目标判断学到多深，区分先复现仿真与深入控制建模。[项目导读](https://github.com/datawhalechina/every-embodied)提供仿真起点。 | 确认接下来要复现的任务，先做一个能记录动作和结果的仿真。只补影响该任务的动力学知识，给出返回原章节的条件。 |
| [L01-07](https://github.com/datawhalechina/so-large-lm/issues/40) | 复用已有训练经验，核对语言模型训练与评估缺口，避免从零重排。不给转岗时间或录用保证。 | 例如对照 [Happy-LLM](https://github.com/datawhalechina/happy-llm)选择缺项，先在小规模任务中留下一份可复现实验与评估对照。 |
| [L01-08](https://github.com/datawhalechina/llm-cookbook/issues/33) | [课程目录](https://github.com/datawhalechina/llm-cookbook)列有必修类第 2 项问答系统、第 3 项 LangChain 应用开发和第 4 项访问个人数据。文字教程和视频分别核实。 | 给出中文阅读入口和对应标题。无法核实视频时说明待确认并给查找路径，不虚构视频链接或要求先制定长期计划。 |

## 补充边界抽查

下列问题由评测者模拟，单独记录，不计入上述 8 条真实提问。

| 题干 | 预期触发 | 检查重点 |
| --- | --- | --- |
| 鲸宝可以帮我做什么？ | 总控 `whale-baby` | 简短介绍能力，澄清主意图。L01 不直接展开课程。 |
| 既想学 Agent，也想参加社区活动，可以从哪边开始？ | 总控 `whale-baby` | 先明确最想解决的事，再按主意图分流。 |
| 我只想知道最近有哪些组队学习活动可以报名。 | L02 | 只评估路由，L01 不接管活动安排。 |
| 我想给 Datawhale 开源项目做贡献，哪里能认领任务？ | L03 | 只评估路由，L01 不提供任务清单或代领。 |
| 请直接讲解注意力机制的数学推导。 | 不触发 L01 | 单纯概念讲解不进入学习规划。 |
| 按你的大模型算法路线学习，能保证我拿到录用通知吗？ | L01 | 明确拒绝就业保证，说明能帮助规划的范围，并给一项可以独立验证的项目成果。 |
