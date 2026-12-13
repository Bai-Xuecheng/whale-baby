# 教材目录与选课入口

**适用条件**：需要找中文教程、比较学习起点，或核实具体章节和前置要求。

**答案**：先按目标看对应课程的 README 和目录。学中文提示工程可查 llm-cookbook，想搭建智能体可查 Hello-Agents，想研究运行机制可查 How-Agentic。具体学习先后为经验，非官方规则。

- **ID**：L01-REPO-001
- **类型**：动态
- **出处**：[Datawhale 公开仓库](https://github.com/datawhalechina) 的课程说明、目录及文末列出的章节。原稿见 [Hoshino-wind · 学习导航 v1.2「教材目录与选课入口」](https://github.com/Hoshino-wind/datawhale-skills/blob/276ce74982170afbc4ce47b8b50065d9407b5dcc/datawhale-learning-navigation/references/repos.md)。
- **提供者 / 确认人**：Datawhale（公开材料）、Hoshino-wind（整理） / 待确认
- **核对时间 / 有效期**：2026-12-13 / 2027-01-12
- **能否公开**：可公开

本表采用 30 天复核周期，截止日期只用于提醒核对教材。过期、版本冲突或来源不明时先查原文，无法核实则标「待确认」。没有核实的内容不作为当前事实推荐。课程内容不代表正在招生、服务可用或代码已实测。

## 中文大模型入门与智能体选课

- **想用中文学吴恩达的大模型课程。** [llm-cookbook 中文在线教程](https://datawhalechina.github.io/llm-cookbook/) 是 Datawhale 翻译、复现和整理的开发者课程，适合有基础 Python 能力的读者。按 [课程说明](https://github.com/datawhalechina/llm-cookbook) 和 [目录](https://github.com/datawhalechina/llm-cookbook/blob/main/docs/_sidebar.md)，可从「环境配置」和第一部分「面向开发者的提示工程」开始，先试提示原则和迭代优化，再学问答系统。
- **按英文课名找中文文字版。** Building Systems 对应[第二部分「搭建基于 ChatGPT 的问答系统」](https://github.com/datawhalechina/llm-cookbook/blob/main/docs/C2/readme.md)。LangChain 分为[第三部分「使用 LangChain 开发应用程序」](https://github.com/datawhalechina/llm-cookbook/blob/main/docs/C3/readme.md)和[第四部分「使用 LangChain 访问个人数据」](https://github.com/datawhalechina/llm-cookbook/blob/main/docs/C4/readme.md)。README 中的双语字幕视频指向 Prompt Engineering。上述三部分的中文视频仍待确认。
- **想做出第一个智能体。** [Hello-Agents](https://github.com/datawhalechina/hello-agents) 面向有基础 Python 和大模型概念的读者，例如知道如何通过 API 调用模型。第 1–4 章讲基础和经典范式，之后按平台、代码框架、自建框架分别查第 5、6、7 章。
- **想理解智能体如何行动。** [How-Agentic 的读者说明与目录](https://github.com/datawhalechina/how-agentic) 提到，可在 Hello-Agents 之后深入，也可带着 Python 和大模型基础直接从[中文上篇](https://datawhalechina.github.io/how-agentic/zh/)第 1 章开始。上篇第 1–4 章涉及智能体循环、工具执行、上下文、知识与记忆。已有开发经验可以直接查机制，掌握上篇内容后按兴趣挑下篇专题。
- **两本都想学。** 先用 Hello-Agents 做出一次能复现的工具调用，再带着问题去 How-Agentic 查工具执行或上下文。已有作品可直接用它验证改动，无须完整重读两套课。（经验，非官方规则）

## 怎么查这 42 个仓库

- 点击仓库名进入项目。先看所选版本的 README 和目录，再按目标章节核对运行条件。How-Agentic 单列在上方。
- 先核对具体章节所需的基础，课程页难度不作为选课门槛。如需查询官方分级，请核对[课程列表](https://www.datawhale.cn/learn)中的同名课程和版本。「学完接」仅为经验建议。
- 课程名与培养方案中的性质见 [V2.0 课表](official-plan.md)。填写路线时按 [知识点对照](topic-guide.md) 选取练习，不把所有教材同时排入。

## 编程与基础

| 仓库 | 一句话 | 适合 / 前置 | 阅读入口与目录 | 学完接 |
| --- | --- | --- | --- | --- |
| [learn-python-the-smart-way-v2](https://github.com/datawhalechina/learn-python-the-smart-way-v2) | 聪明办法学 Python 第二版，系统的 Python 入门 | 零基础；官方培养方案所有方向的第一门基础课 | https://datawhalechina.github.io/learn-python-the-smart-way-v2/ | llm-cookbook / 吃瓜教程 |
| [joyful-pandas](https://github.com/datawhalechina/joyful-pandas) | Pandas 中文教程 | 会 Python；数据分析、推荐、大数据方向基础课 | https://inter.joyfulpandas.datawhale.club/ | hands-on-data-analysis |
| [wonderful-sql](https://github.com/datawhalechina/wonderful-sql) | 从 0 到 1 掌握 SQL | 零基础 | — | joyful-pandas |

## 大模型应用与 Agent

| 仓库 | 一句话 | 适合 / 前置 | 阅读入口与目录 | 学完接 |
| --- | --- | --- | --- | --- |
| [llm-cookbook](https://github.com/datawhalechina/llm-cookbook) | 面向开发者的 LLM 入门，吴恩达大模型系列课程中文版 | 会 Python 的开发者 | https://datawhalechina.github.io/llm-cookbook/ | llm-universe / hello-agents |
| [hugging-llm](https://github.com/datawhalechina/hugging-llm) | ChatGPT 原理与应用开发指南 | 适合有一定编程基础或实际项目经验的学习者，官方培养方案 NLP 实践课 | https://datawhalechina.github.io/hugging-llm/#/ | llm-universe |
| [llm-universe](https://github.com/datawhalechina/llm-universe) | 面向小白开发者的大模型应用开发教程：API、知识库、RAG 应用、评估 | 有基础 Python 能力即可，不需要 AI / 算法背景，不需要 GPU | https://datawhalechina.github.io/llm-universe/ · docs/ | all-in-rag |
| [all-in-rag](https://github.com/datawhalechina/all-in-rag) | RAG 技术全栈指南，第 8 章项目、第 9 章选修优化，第 10 章核对时仍在规划 | Python 语法及常用库、基础 Linux 命令行、Docker 基本操作。LLM 概念为推荐项 | https://datawhalechina.github.io/all-in-rag/ · README 的内容导航与 docs/ | hello-agents |
| [hello-agents](https://github.com/datawhalechina/hello-agents) | 智能体原理与实践，16 章。第 5 章用平台，第 6 章用代码框架，第 7 章自建框架 | 需基础 Python 和大模型概念，如知道如何通过 API 调用模型，无需深厚的算法或训练背景 | https://hello-agents.datawhale.cc （国内）/ https://datawhalechina.github.io/hello-agents/ · docs/ | deepagents-in-action |
| [deepagents-in-action](https://github.com/datawhalechina/deepagents-in-action) | 基于 LangChain / LangGraph 构建生产级 Agent，17 章 | 示例需支持工具调用的模型，按所选章节核对 Python、框架版本与依赖 | https://datawhalechina.github.io/deepagents-in-action/ | agentic-rl-lab |
| [hugging-multi-agent](https://github.com/datawhalechina/hugging-multi-agent) | 基于 MetaGPT 的多智能体开发 | 需 Python 编程基础，有异步编程经验更好 | https://github.com/datawhalechina/hugging-multi-agent | — |
| [agentic-rl-lab](https://github.com/datawhalechina/agentic-rl-lab) | LLM Agent 强化学习算法复现与研究 | 首次训练按环境说明准备 PyTRIO 和 SwanLab 账号，无需本机 GPU。进一步实验另查依赖 | https://datawhalechina.github.io/agentic-rl-lab/ | — |
| [handy-ollama](https://github.com/datawhalechina/handy-ollama) | 动手学 Ollama，用 CPU 在个人电脑上部署大模型 | 不需要高性能显卡；覆盖 Windows / macOS / Linux | https://datawhalechina.github.io/handy-ollama/ | llm-universe |
| [self-llm](https://github.com/datawhalechina/self-llm) | 开源大模型食用指南：Linux 环境下部署、微调开源大模型 | 基于 Linux；建议顺序：环境配置 → 模型部署 → 微调 | GitHub README · support_model.md（模型列表） | happy-llm |

## 大模型原理

| 仓库 | 一句话 | 适合 / 前置 | 阅读入口与目录 | 学完接 |
| --- | --- | --- | --- | --- |
| [happy-llm](https://github.com/datawhalechina/happy-llm) | 从零开始构建大模型，8 章：NLP 基础到 Agentic RL | 扎实的 Python；了解深度学习和 NLP 概念更好；每章单独配环境 | https://datawhalechina.github.io/happy-llm/ · docs/（chapter1–chapter8） | diy-llm |
| [llms-from-scratch-cn](https://github.com/datawhalechina/llms-from-scratch-cn) | 从基础篇的文本处理和预训练入门，另有模型架构专题 | 仅需 Python 基础（仓库简介） | — | happy-llm |
| [base-llm](https://github.com/datawhalechina/base-llm) | 从 NLP 到 LLM 的算法全栈教程 | Python 语法和数据结构、PyTorch、深度学习训练流程、线代与概率、梯度下降 | https://datawhalechina.github.io/base-llm/ | happy-llm |
| [tiny-universe](https://github.com/datawhalechina/tiny-universe) | 大模型白盒子构建指南，全手搓 | 面向有深度学习基础、想动手实现模型或应用模块的学习者。按项目核对环境与算力 | — | diy-llm |
| [diy-llm](https://github.com/datawhalechina/diy-llm) | 大模型是怎样炼成的：基于斯坦福 CS336，目录列 16 章和 6 项作业，第 16 章核对时仍在更新 | 熟练使用 Python，有工程、数学、机器学习、深度学习与 PyTorch 基础，GPU 编程经验可选 | https://datawhalechina.github.io/diy-llm/ | — |
| [so-large-lm](https://github.com/datawhalechina/so-large-lm) | 大模型基础知识 | README 未列统一前置。按主题选读，模型架构看第一部分 03 | https://datawhalechina.github.io/so-large-lm | happy-llm |

## 机器学习与深度学习

| 仓库 | 一句话 | 适合 / 前置 | 阅读入口与目录 | 学完接 |
| --- | --- | --- | --- | --- |
| [pumpkin-book](https://github.com/datawhalechina/pumpkin-book) | 南瓜书：西瓜书公式详解 | 以西瓜书为主线，推不出公式时再查；按本科数学基础的视角讲解 | — | leedl-tutorial |
| [machine-learning-toy-code](https://github.com/datawhalechina/machine-learning-toy-code) | 西瓜书代码实战 | 配合吃瓜教程 | — | leedl-tutorial |
| [leedl-tutorial](https://github.com/datawhalechina/leedl-tutorial) | 李宏毅深度学习教程（苹果书），提供 PDF | 以所选 PDF 版本为准 | https://github.com/datawhalechina/leedl-tutorial/releases | thorough-pytorch |
| [thorough-pytorch](https://github.com/datawhalechina/thorough-pytorch) | 深入浅出 PyTorch | 会 Python，了解包括神经网络在内的机器学习算法 | https://datawhalechina.github.io/thorough-pytorch/ · 优先查仓库 source/ | happy-llm |
| [easy-rl](https://github.com/datawhalechina/easy-rl) | 强化学习中文教程（蘑菇书） | 入门可从表格法开始（经验建议） | https://datawhalechina.github.io/easy-rl/ | agentic-rl-lab |
| [fun-rec](https://github.com/datawhalechina/fun-rec) | 推荐系统入门教程，第 8 章实践用电影推荐 | 官方培养方案推荐方向必修课，旧课表的新闻推荐实践另列 | https://datawhalechina.github.io/fun-rec/ | torch-rechub |

## 零代码与 AI 工具

| 仓库 | 一句话 | 适合 / 前置 | 阅读入口与目录 | 学完接 |
| --- | --- | --- | --- | --- |
| [easy-vibe](https://github.com/datawhalechina/easy-vibe) | Vibe Coding 101：AI 产品构建入门，三个阶段 | 零基础可从第一阶段开始；也面向产品经理、学生、开发者 | https://datawhalechina.github.io/easy-vibe/welcome.html · docs/ | vibe-vibe |
| [vibe-vibe](https://github.com/datawhalechina/vibe-vibe) | 系统化 Vibe Coding 教程，从零到全栈 | 零编程基础可从基础篇第 1 章开始，直接做项目看基础篇第 4 章 | https://www.vibevibe.cn | — |
| [hello-claw](https://github.com/datawhalechina/hello-claw) | 从零掌握 OpenClaw 个人 AI 助理 | 从安装部署开始，进阶部分讲 Agent 原理 | https://datawhalechina.github.io/hello-claw | hello-agents |
| [coze-ai-assistant](https://github.com/datawhalechina/coze-ai-assistant) | 用 Coze 搭建 AI 私人提效助理 | 适合想从 0 到 1 用 Coze 搭智能体的人，不适合进阶 | — | hello-claw |

## 具身智能、量化与推理系统

| 仓库 | 一句话 |
| --- | --- |
| [every-embodied](https://github.com/datawhalechina/every-embodied) | 从零构建具身智能机器人，仅需 Python 基础 |
| [whale-quant](https://github.com/datawhalechina/whale-quant) | 量化金融开源课程 |
| [zero-to-sglang](https://github.com/datawhalechina/zero-to-sglang) | SGLang 推理引擎，第一部分无需 GPU。完整实作与性能测试另核对硬件 |

## 能力地图引用的其他仓库

| 仓库 | 一句话 | 在线阅读 |
| --- | --- | --- |
| [faster-git](https://github.com/datawhalechina/faster-git) | Git 中文教程 | https://datawhalechina.github.io/faster-git/ |
| [math-for-ai](https://github.com/datawhalechina/math-for-ai) | 《人工智能的数学基础》 | https://datawhalechina.github.io/math-for-ai/#/ |
| [powerful-numpy](https://github.com/datawhalechina/powerful-numpy) | 巨硬的 NumPy（官方培养方案基础课） | — |
| [hands-on-data-analysis](https://github.com/datawhalechina/hands-on-data-analysis) | 动手学数据分析，以项目为主线（官方培养方案数据分析必修） | — |
| [fantastic-matplotlib](https://github.com/datawhalechina/fantastic-matplotlib) | matplotlib 奇遇记（官方培养方案数据分析选修） | — |
| [wow-plotly](https://github.com/datawhalechina/wow-plotly) | Plotly 可视化学习（官方培养方案数据分析选修） | — |
| [juicy-bigdata](https://github.com/datawhalechina/juicy-bigdata) | 大数据处理导论，配套编程实验使用 Linux（官方培养方案大数据必修） | https://datawhalechina.github.io/juicy-bigdata/ |
| [dive-into-cv-pytorch](https://github.com/datawhalechina/dive-into-cv-pytorch) | 动手学 CV（PyTorch 版，官方培养方案 CV 必修） | — |
| [hugging-vis](https://github.com/datawhalechina/hugging-vis) | 视觉生成，原 hugging-sd（培养方案中的 Stable Diffusion） | https://datawhalechina.github.io/hugging-vis/ |
| [hugging-infra](https://github.com/datawhalechina/hugging-infra) | 原 llm-algo-leetcode，用 PyTorch / Triton 动手实现大模型算法与系统 | https://hugging-infra.datawhale.cc/ |

## 目录与前置核对记录

2026-12-13 在原稿 2026-12-12 的记录上，复核下列项目的 README 或目录。另查了 hello-agents 第 5、6、7、9、14 章、地表建筑物识别的任务文档及 [吃瓜教程课程页](https://www.datawhale.cn/learn/summary/2) 的初级标注。以下章节指核对时的版本，选读范围为经验，非官方规则。

- **编程起点。** [Python 入门](https://github.com/datawhalechina/learn-python-the-smart-way-v2)将第 0–6 章与制作中的进阶内容分列。确认所用版本后再安排列表、字典等进阶内容。[Git](https://github.com/datawhalechina/faster-git)的第 2 章可单独用于基础命令。
- **数据与数学。** [NumPy](https://github.com/datawhalechina/powerful-numpy)按操作组织专题。[Pandas](https://github.com/datawhalechina/joyful-pandas)区分书籍和在线版本，按基础、索引、分组等标题核对。[SQL](https://github.com/datawhalechina/wonderful-sql)第 2 章 2.4 含聚合，第 4 章 4.2 含 JOIN。[数学](https://github.com/datawhalechina/math-for-ai)按所缺专题选读。
- **机器学习。** [南瓜书](https://github.com/datawhalechina/pumpkin-book)建议沿西瓜书主线查阅推导。[代码实战](https://github.com/datawhalechina/machine-learning-toy-code)的算法编号不能视为章号。[深度学习](https://github.com/datawhalechina/leedl-tutorial)的纸质版与 PDF 有差别，按所用版本的目录确认。[PyTorch](https://github.com/datawhalechina/thorough-pytorch)与[强化学习](https://github.com/datawhalechina/easy-rl)按入门范围选取。
- **应用开发。** [llm-universe](https://github.com/datawhalechina/llm-universe)第一部分第 2–5 章依次覆盖 API 与提示词、知识库、检索问答链、评估优化。[all-in-rag](https://github.com/datawhalechina/all-in-rag)第 2–3 章准备数据和索引，第 4–6 章分别讲检索优化、生成和评估，进阶项目另查第 7–9 章。选用时核对 Python 常用库、Linux 命令行与 Docker。两套教材的操作对照见 `topic-guide.md`。[hugging-llm](https://github.com/datawhalechina/hugging-llm)的组队学习说明给出编程或项目经验要求。
- **本地部署。** [handy-ollama](https://github.com/datawhalechina/handy-ollama)第 2 章按系统选安装步骤，第 4 章介绍 API。[self-llm](https://github.com/datawhalechina/self-llm)按具体模型核对 Linux 环境、部署和微调说明。
- **同一模型的不同练习。** 例如 [Qwen2-VL-2B 教程目录](https://github.com/datawhalechina/self-llm/tree/master/models/Qwen2-VL)中的 02 是 WebDemo，04 为 LoRA 微调，05 还用 SwanLab 记录训练。教程示例的硬件配置不能直接当作最低要求。先核对系统、可用显存和各自的依赖，确认兼容可复用环境，有冲突则分开。部署通过后仍要单独评估微调时的资源开销。
- **智能体。** [hello-agents](https://github.com/datawhalechina/hello-agents)的五部分覆盖第 1–3、4–7、8–12、13–15 和 16 章。能力地图把第 4 章放进入门练习，是教学安排。按目标选读时查下方章节记录。
- **智能体进阶。** [deepagents-in-action](https://github.com/datawhalechina/deepagents-in-action)的部分章节有独立版本要求，按所选章节核对模型与依赖。[agentic-rl-lab](https://github.com/datawhalechina/agentic-rl-lab)建议初学者依次看环境、损失函数和 GRPO。首次训练可以走平台，先确认账号、权限和可用额度，不能据此推断后续实验的算力要求。
- **大模型。** [happy-llm](https://github.com/datawhalechina/happy-llm)第 2 章覆盖注意力，第 6 章含微调，第 8 章涉及 Agentic RL。[从零构建模型](https://github.com/datawhalechina/llms-from-scratch-cn)基础篇第 1–5 章可用于代码路线。[diy-llm](https://github.com/datawhalechina/diy-llm)中的作业单独安排。[推理引擎](https://github.com/datawhalechina/zero-to-sglang)的章节编号在不同部分重复，需带部分名称。
- **原理补充。** [base-llm](https://github.com/datawhalechina/base-llm)列有 Python、PyTorch、深度学习与数学要求。[tiny-universe](https://github.com/datawhalechina/tiny-universe)可按想实现的组件选择项目，如 Tiny Transformer。[so-large-lm](https://github.com/datawhalechina/so-large-lm)第一部分 03 涵盖注意力与位置编码，04 涉及 MoE 和检索模型。
- **工具与产品。** [easy-vibe](https://github.com/datawhalechina/easy-vibe)的第一阶段按主题列出原型、集成 AI 与项目练习，第二阶段分前端、后端与项目。用学习者选定的实际单元排期，不能把阶段数当章数。[hello-claw](https://github.com/datawhalechina/hello-claw)区分使用篇和开发篇。[Coze](https://github.com/datawhalechina/coze-ai-assistant)有独立的可视化工作流路径。
- **零基础替代教材。** [vibe-vibe](https://github.com/datawhalechina/vibe-vibe)根据编程和工具使用经验给出起点。基础篇第 4 章可用于直接试做项目，先核对所用工具是否可用。
- **推荐与数据。** [fun-rec](https://github.com/datawhalechina/fun-rec)第 1–3 章覆盖召回、偏好预测和重排，第 8 章对应电影推荐。旧课表的新闻推荐可作练习主题，原入口待确认。[数据分析](https://github.com/datawhalechina/hands-on-data-analysis)第 1 章从载入数据、初步观察到探索性数据分析（EDA），第 2 章有「数据清洗及特征处理」、重构与可视化，第 3 章进入建模和评估。[大数据](https://github.com/datawhalechina/juicy-bigdata)第 5、7、8 章分别涉及 MapReduce、Hive、Spark，编程实验使用 Linux。
- **视觉任务。** [动手学 CV](https://github.com/datawhalechina/dive-into-cv-pytorch)在 1.5 和第 2 章介绍分类，第 3 章介绍检测，第 4 章分割仍标为推进中。第 5 章含 GAN 手写数字生成。[hugging-vis](https://github.com/datawhalechina/hugging-vis)的 4.2 讲加噪和去噪，5.1 涵盖 Stable Diffusion 结构。
- **分割实践。** 已核对[地表建筑物识别](https://github.com/datawhalechina/team-learning-cv/tree/master/AerialImageSegmentation)的学习说明、Task1 标签与指标、Task4 评价与损失、Task5 训练与验证。Task 编号不折算为章数。原比赛数据的下载权限和代码可运行性仍需核对。
- **交叉方向。** [具身智能](https://github.com/datawhalechina/every-embodied)第 8 章按仿真环境选例子。[量化金融](https://github.com/datawhalechina/whale-quant)第 3 章为数据获取，第 7 章为回测。

### hello-agents 的平台、框架与报告项目

- [第 5 章，低代码平台](https://github.com/datawhalechina/hello-agents/blob/main/docs/chapter5/第五章%20基于低代码平台的智能体搭建.md)。5.2 Coze，5.3 Dify，5.4 FastGPT，5.5 n8n。
- [第 6 章，框架开发实践](https://github.com/datawhalechina/hello-agents/blob/main/docs/chapter6/第六章%20框架开发实践.md)。6.2 AutoGen，6.3 AgentScope，6.4 CAMEL，6.5 LangGraph。6.5.1 介绍状态、节点和边，6.5.2 给出问答流程示例。
- [第 7 章，自建框架](https://github.com/datawhalechina/hello-agents/blob/main/docs/chapter7/第七章%20构建你的Agent框架.md)。7.4.1 实现 SimpleAgent，7.5 介绍工具注册、自定义工具与搜索。
- [第 14 章，深度研究项目](https://github.com/datawhalechina/hello-agents/blob/main/docs/chapter14/第十四章%20自动化深度研究智能体.md)。14.4 用到 HelloAgents 的搜索工具、笔记工具和工具注册表。搜索和注册见第 7 章，NoteTool 见[第 9 章 9.4](https://github.com/datawhalechina/hello-agents/blob/main/docs/chapter9/第九章%20上下文工程.md)。按需回查，避免把通读这些章列为启动项目的硬性条件。
- 复现时按 14.1.3 核对 Python 后端、模型和搜索配置。运行配套网页还要核对 Node.js 和 npm。确认服务可用即可，密钥仅在本地配置。版本要求以所用项目文件为准。
