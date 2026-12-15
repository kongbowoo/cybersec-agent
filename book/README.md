# AI Agent 开发实战：从 Python 基础到网络安全智能体

中文 Markdown 实战教材，Python 3.11+，Mermaid 技术插图。第 1–50 章初稿已发布；V2.0 正在逐章升级，第 1～50 章教材初稿已齐备。第 36～50 章 V2.3 工程深化和毕业实验已提交独立分支 docs/v2.3-complete-50；55 项 Python 3.11 自动化测试及两个离线 Demo 已通过，未合并 main。默认使用模拟数据，不执行真实防护策略变更。

## 第 1 篇 认识 AI Agent

- [第 1 章 AI Agent 的概念与发展](part01-agent-basics/ch01.md) — V2.0（8 项本地测试通过）
- [第 2 章 大语言模型、聊天机器人与 Agent](part01-agent-basics/ch02.md) — V2.0（测试待运行）
- [第 3 章 感知、推理、规划与行动](part01-agent-basics/ch03.md) — V2.0（测试待运行）
- [第 4 章 Agent 的核心架构](part01-agent-basics/ch04.md) — V2.0（测试待运行）
- [第 5 章 第一个 AI Agent 程序](part01-agent-basics/ch05.md) — V2.0（测试待运行）

## 第 2 篇 Python 开发基础

- [第 6 章 Python 核心语法与数据结构](part02-python/ch06.md) — V2.0（测试待运行）
- [第 7 章 面向对象编程与类型注解](part02-python/ch07.md) — V2.0（测试待运行）
- [第 8 章 装饰器、迭代器与生成器](part02-python/ch08.md) — V2.0（测试待运行）
- [第 9 章 异步编程与并发执行](part02-python/ch09.md) — V2.0（测试待运行）
- [第 10 章 HTTP、JSON、Git 与工程管理](part02-python/ch10.md) — V2.0（测试待运行）

## 第 3 篇 大语言模型应用开发

- [第 11 章 大语言模型工作原理](part03-llm/ch11.md) — V2.0（测试待运行）
- [第 12 章 Token、上下文窗口与成本](part03-llm/ch12.md) — V2.0（测试待运行）
- [第 13 章 Prompt 与上下文工程](part03-llm/ch13.md) — V2.0（测试待运行）
- [第 14 章 OpenAI API 与结构化输出](part03-llm/ch14.md) — V2.0（测试待运行）
- [第 15 章 Function Calling 与工具调用](part03-llm/ch15.md) — V2.0（测试待运行）

## 第 4 篇 从零构建 AI Agent

- [第 16 章 Agent Loop 推理循环](part04-agent-core/ch16.md) — V2.0（测试待运行）
- [第 17 章 ReAct 推理与行动模式](part04-agent-core/ch17.md) — V2.0（测试待运行）
- [第 18 章 任务规划与任务分解](part04-agent-core/ch18.md) — V2.0（测试待运行）
- [第 19 章 工具注册、选择与执行](part04-agent-core/ch19.md) — V2.0（测试待运行）
- [第 20 章 状态管理与人机协同](part04-agent-core/ch20.md) — V2.0（测试待运行）
- **第 16～20 章综合实验：** [Agent Core Integrated Lab](examples/agent_core_lab/README.md)，模拟只读 DDoS 遥测研判，串联 Agent Loop、ReAct、DAG 规划、工具授权与版本审批。

## 第 5 篇 Agent 框架与 MCP

- [第 21 章 OpenAI Agents SDK](part05-frameworks/ch21.md) — V2.0（测试待运行）
- [第 22 章 LangChain 应用开发](part05-frameworks/ch22.md) — V2.0（测试待运行）
- [第 23 章 LangGraph 工作流编排](part05-frameworks/ch23.md) — V2.0（测试待运行）
- [第 24 章 MCP 协议原理与实现](part05-frameworks/ch24.md) — V2.0（测试待运行）
- [第 25 章 CrewAI 与 AutoGen 框架对比](part05-frameworks/ch25.md) — V2.0（测试待运行）

## 第 6 篇 RAG 与记忆系统

- [第 26 章 Embedding 与向量表示](part06-rag-memory/ch26.md)
- [第 27 章 向量数据库与语义检索](part06-rag-memory/ch27.md)
- [第 28 章 RAG 系统设计与实现](part06-rag-memory/ch28.md)
- [第 29 章 高级检索与知识引用](part06-rag-memory/ch29.md)
- [第 30 章 短期记忆与长期记忆](part06-rag-memory/ch30.md)
- **第 26～30 章综合实验：** [CyberSec Knowledge Agent Lab](examples/knowledge_agent_lab/README.md)，串联 Embedding、向量检索、证据组织、RRF 混合检索和租户隔离记忆。

## 第 7 篇 多智能体系统

- [第 31 章 多智能体系统架构](part07-multi-agent/ch31.md) — V2.2

- [第 32 章 Supervisor 与 Worker 模式](part07-multi-agent/ch32.md) — V2.2

- [第 33 章 Agent 通信与任务委派](part07-multi-agent/ch33.md) — V2.2

- [第 34 章 并行执行与共享状态](part07-multi-agent/ch34.md) — V2.2

- [第 35 章 多智能体研究助手实战](part07-multi-agent/ch35.md) — V2.2
- **第 31～35 章综合实验：** [Multi-Agent CyberSec Research Lab](examples/multi_agent_lab/README.md)，实现流量、情报、知识 Worker 协作、Supervisor、消息幂等、有界并发与证据研判。

## 第 8 篇 高级 Agent 工程

- [第 36 章 Agent Harness 与执行环境](part08-engineering/ch36.md) — V2.3

- [第 37 章 持久化执行与故障恢复](part08-engineering/ch37.md) — V2.3

- [第 38 章 提示词注入与工具安全](part08-engineering/ch38.md) — V2.3

- [第 39 章 Agent 评估与自动化测试](part08-engineering/ch39.md) — V2.3

- [第 40 章 可观测性与资源预算管理](part08-engineering/ch40.md) — V2.3
- **第 36～40 章补充实验：** [CyberSec Agent Graduation Lab](examples/production_lab/README.md)，覆盖 Harness 授权、租户隔离、工具预算和审计。

## 第 9 篇 网络安全 Agent 实战

- [第 41 章 网络安全 Agent 总体架构](part09-cybersecurity/ch41.md) — V2.3

- [第 42 章 PCAP 流量分析 Agent](part09-cybersecurity/ch42.md) — V2.3

- [第 43 章 DNS 随机子域名检测 Agent](part09-cybersecurity/ch43.md) — V2.3

- [第 44 章 DDoS 攻击分析与辅助防护 Agent](part09-cybersecurity/ch44.md) — V2.3

- [第 45 章 威胁情报与多智能体协同分析](part09-cybersecurity/ch45.md) — V2.3
- **第 41～45 章综合方向：** PCAP、DNS RSL、DDoS 和威胁情报的证据驱动分析。

## 第 10 篇 生产部署与持续优化

- [第 46 章 FastAPI 服务开发](part10-production/ch46.md) — V2.3

- [第 47 章 Agent Web 管理界面](part10-production/ch47.md) — V2.3

- [第 48 章 Docker 容器化部署](part10-production/ch48.md) — V2.3

- [第 49 章 GitHub Actions 与 CI/CD](part10-production/ch49.md) — V2.3

- [第 50 章 性能、成本优化与项目验收](part10-production/ch50.md) — V2.3
- **第 36～50 章综合实验：** [CyberSec Agent Graduation Lab](examples/production_lab/README.md)，包含工具授权网关、DNS RSL 特征、DDoS 指标、PCAP 摘要、证据指纹与端到端模拟。


## V2.1 评审整改进度

- 第 1～5 章：已完成首轮静态评审与部分整改；详见 [评审记录](reviews/part01-ch01-ch05-review.md)。测试待运行。
- 第 6～10 章：已完成首轮静态评审与部分整改；详见 [评审记录](reviews/part02-ch06-ch10-review.md)。测试待运行。
- 第 11～15 章：已完成首轮静态评审与部分整改；详见 [评审记录](reviews/part03-ch11-ch15-review.md)。测试待运行。
- 第 16～20 章：已完成首轮静态评审与部分整改；详见 [评审记录](reviews/part04-ch16-ch20-review.md)。40 项章节测试及 3 项综合测试待运行。
- 第 21～25 章：首轮整改已提交，[评审报告](reviews/part05-ch21-ch25-v2.1-review.md)，19 项测试待运行。
- 第 26～30 章：首轮整改已提交，[评审报告](reviews/part06-ch26-ch30-v2.1-review.md)，32 项测试已由 [GitHub Actions](https://github.com/kongbowoo/cybersec-agent/actions/runs/49225336945) 全部通过。
- 第 31～35 章：V2.2 多智能体系统首轮修订，[评审报告](reviews/part07-ch31-ch35-v2.2-review.md)，34 项测试及端到端演示全部通过。
- V2.1 变更位于独立分支 `docs/v2.1-review`，未覆盖 main 原稿。

## V2.0 修订进度

- 第 1–25 章：已修订，独立实验与测试位于 `book/examples/`。
- 第 2–25 章的 V2.0 测试统计仅供历史参考；V2.1 已逐批扩充测试，准确用例数和运行状态以各批评审报告为准。
- 第 14、21–25 章的真实 API 或框架示例尚未验证兼容性。
- 第 26–50 章：初稿，待深度修订。


## V2.2 多智能体系统修订进度

- 第 31～35 章：完成首轮教程、技术图解、离线实验、34 项单元/集成测试及 CI 工作流；[34 项测试和端到端演示全部通过](https://github.com/kongbowoo/cybersec-agent/actions/runs/49227417631)。详见 [评审报告](reviews/part07-ch31-ch35-v2.2-review.md)。
- 变更位于独立分支 `docs/v2.2-multi-agent`，未覆盖 main；不自动合并。
- 示例使用模拟遥测与教学情报，不调用真实 LLM、不执行网络扫描或防护策略变更。


## V2.3 第 36～50 章工程深化

- 第 36～40 章：Harness、持久化恢复、提示词注入与工具安全、Agent 评估、可观测性与资源预算。
- 第 41～45 章：网络安全 Agent 总体架构、PCAP、DNS RSL、DDoS 辅助防护、威胁情报协同。
- 第 46～50 章：FastAPI、Web 管理界面、Docker、CI/CD、性能成本与毕业项目验收。
- 综合代码：[production_lab](examples/production_lab/README.md)；CI：[ch36-50-tests.yml](../.github/workflows/ch36-50-tests.yml)，[55 项测试全部通过](https://github.com/kongbowoo/cybersec-agent/actions/runs/49246785963)；评审：[V2.3 评审报告](reviews/part08-10-ch36-ch50-v2.3-review.md)。
- 开发分支：`docs/v2.3-complete-50`。此分支包含第 36～50 章补充修订和实验，不自动覆盖 main。
- 本轮实验为离线合成数据；真实 LLM、真实情报源、生产部署和防护控制仍需在授权环境独立集成与验收。


## 全书 SVG 矢量插图

- 50 章均已加入 SVG 技术图解引用；当前资源目录包含 144 幅独立 SVG。
- 设计规范：[SVG DESIGN GUIDE](assets/DESIGN-GUIDE.md)。
- 自动化校验与 PNG 渲染：[validate_figures.py](scripts/validate_figures.py)。
- CI 工作流：[SVG Figure XML and Render Validation](../.github/workflows/svg-figure-validation.yml)。
- CI 对每幅 SVG 执行 XML 解析、危险/外部资源元素检查、CairoSVG PNG 光栅渲染；同时检查 50 章 Markdown 的 SVG 引用路径，并确保不残留 Mermaid 代码块。[最终运行 49459407840 全部通过：50 章、144 SVG、144 PNG](https://github.com/kongbowoo/cybersec-agent/actions/runs/49484137444)。
- 渲染预览以 GitHub Actions Artifact（`svg-render-previews`，ID `16853515531`）形式提供。已抽查第 1 章与第 36 章 PNG；CJK 字体和画布裁切问题已修正。早期自动布局图仍需逐图审校连线拓扑，自动化渲染通过不替代出版级人工终审。


## SVG 插图索引与质量验收

- 全书 50 章均提供 SVG 主图，并新增每章补充技术图解；第 36～50 章还保留了架构、时序或安全边界专项图。
- 设计规范：[SVG DESIGN GUIDE](assets/DESIGN-GUIDE.md)。
- 自动校验器：[validate_figures.py](scripts/validate_figures.py)。
- 校验内容：SVG XML 解析、根元素与 viewBox、title、重复 ID、外部资源限制、Markdown 引用完整性，以及 CairoSVG PNG 实际光栅化。
- GitHub Actions：[SVG Figure XML and Render Validation](../.github/workflows/svg-figure-validation.yml)。2026-12-15 已通过：50 章、145 个 SVG 引用、144 个独立 SVG 文件全部完成 XML 检查和 CairoSVG 光栅化，错误为 0。详见 [验收报告](reviews/svg-figure-validation-2026-12-15.md)；[下载 144 张 PNG 预览与 HTML 图库 Artifact](https://github.com/kongbowoo/cybersec-agent/actions/runs/49482279474/artifacts/16851163947)。
- 说明：自动渲染证明 SVG 可被渲染器解析，不代表每一幅图的技术语义和排版已经完成出版级人工验收。
