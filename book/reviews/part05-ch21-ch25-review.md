# 第五篇（第 21～25 章）Markdown 技术文档评审报告

- 评审日期：2026-12-10
- 仓库：`kongbowoo/cybersec-agent`
- 范围：`book/part05-frameworks/ch21.md` 至 `ch25.md`，以及对应 `book/examples/ch21` 至 `ch25` 的 Python 源码和测试。
- 读者：Python 基础一般、正在学习 AI Agent 开发的开发者。
- 原稿处理：只新增本报告，不修改五章原文、实验代码或测试文件。
- 验证口径：本轮完成源码静态审阅及官方文档交叉核对；未安装第三方依赖，未执行框架集成测试。因此不把静态判断写成“已运行通过”。

## 一、总体结论

**评审结论：需要修改后再作为完整学习章节发布。**

问题明细合计 23 项：P1 6 项、P2 12 项、P3 5 项。

五章的章节文件、示例代码和测试文件均存在，基础离线逻辑较短，适合作为初学者的起点。但当前版本更接近“框架 API 速览 + 极简片段”，还不足以支撑章节标题所暗示的完整教学深度。

主要问题：

1. 五章都重复相同的“学习目标”“工程集成”“练习与答案”模板，缺少与章节主题相匹配的循序渐进讲解。
2. 第 21 章工具函数缺少 docstring，工具对模型的说明质量不足；Agent 示例也没有讲解 Runner 返回对象、模型配置和失败路径。
3. 第 22 章只演示两个 Runnable 的管道组合，缺少 Runnable 输入输出契约、异常处理、batch/异步调用和链与 Agent 的边界讲解。
4. 第 23 章代码只有一个条件分支和两个终止节点，没有演示状态更新以外的复杂状态流、持久化、checkpoint、恢复或人工中断；图解第二张还画出了代码中不存在的循环。
5. 第 24 章是本篇最接近端到端的示例，但缺少 MCP 的协议能力全貌、错误处理、工具调用结果检查、Server 生命周期与安全威胁说明。客户端启动方式也需要更明确。
6. 第 25 章没有真正构建多智能体协作：CrewAI 仅创建一个 Agent 和一个 Task，AutoGen 也只创建一个 AssistantAgent；图解却表现为两个框架汇聚到证据报告，容易让读者误以为已实现协作系统。
7. 测试只覆盖纯函数的少量正常与异常输入，没有覆盖框架装配、模型调用、MCP 握手与工具调用、配置缺失、资源关闭等集成路径。

## 二、问题严重程度

- **P0：** 阻断发布或可能造成严重安全后果的问题。本轮未发现能够仅凭静态审阅确认的 P0。
- **P1：** 关键技术内容不完整、图文不一致、示例容易导致错误理解或重要输入边界未覆盖。
- **P2：** 教学组织、术语、代码健壮性、测试深度及可读性问题。
- **P3：** 标点、格式、重复模板和表达细节。

---

## 三、P1：重要问题

### P1-01：第 21 章 Function Tool 缺少面向模型的工具说明

- 文件：`book/part05-frameworks/ch21.md`
- 小节：第 4 节「完整代码」；对应 `book/examples/ch21/ch21.py`
- 原文依据：

```python
def telemetry(target: str) -> dict:
    if target != "192.0.2.1":
        raise PermissionError("target denied")
    return {"pps":1200,"source":"simulated"}

tool = function_tool(telemetry)
```

- 问题分析：
  - 函数没有 docstring，模型可见的工具描述缺失或过于贫乏。
  - 代码没有说明工具参数的语义、数据来源、返回字段及错误含义。
  - 对刚接触 Function Calling 的读者，没有展示“Python 函数如何变成工具 schema”这一关键机制。
- 修改建议：
  - 给函数添加完整 docstring，说明 target 的含义、允许范围、返回字段和异常。
  - 增加工具 schema 的展示或检查步骤，让读者能看到名称、描述、参数类型。
  - 解释模型只是提出调用，Runner 才执行工具；工具内部仍需验证授权。
- 验证状态：**官方文档已核对；代码未安装 SDK 运行。** Agents SDK 文档说明工具名称可来自函数名、描述可来自 docstring，参数 schema 根据签名生成。参考：[Function Tools](https://openai.github.io/openai-agents-python/tools/)。 

### P1-02：第 23 章图解与实际 LangGraph 代码不一致

- 文件：`book/part05-frameworks/ch23.md`
- 小节：第 3 节「技术图解」
- 原文依据：第二张 Mermaid 图包含：

```mermaid
flowchart LR
 A[任务输入] --> B[应用控制层]
 B --> C[框架适配器]
 C --> D[工具或模型]
 D --> E[结果校验]
 E --> B
```

而第 4 节代码只有 START 条件路由、Review/Record 两个节点及 END，没有工具调用、结果校验节点，也没有返回应用控制层的循环边。
- 问题分析：读者会把架构建议图误认为本章代码的真实执行流程。
- 修改建议：
  - 将该图明确标注为「扩展架构示意，非本例实现」；或者改为与当前 StateGraph 完全一致的图。
  - 在图下逐一标注 START、条件边、节点更新、END 与代码行/函数的对应关系。
- 验证状态：**静态对照已确认不一致。**

### P1-03：第 25 章标题和图解暗示多智能体协作，但代码没有实现协作

- 文件：`book/part05-frameworks/ch25.md`
- 小节：第 2～4 节
- 原文依据：

```python
analyst = Agent(...)
task = Task(..., agent=analyst)
return Crew(agents=[analyst], tasks=[task]).kickoff()
```

以及：

```python
agent = AssistantAgent("analyst", model_client=client)
return await agent.run(task="...")
```

- 问题分析：
  - CrewAI 只有一个 Agent，无法体现角色分工、任务委派或协作。
  - AutoGen 只有一个 AssistantAgent，没有 Team、GroupChat 或消息协作。
  - 图解将 CrewAI 和 AutoGen 两条路径汇聚到“证据报告”，容易使初学者误解为两个框架都完成了多 Agent 协作。
  - 本章名为“框架对比”，但没有相同任务下的协作拓扑、消息流、任务结果及对比实验。
- 修改建议：
  - 至少为 CrewAI 实现两个角色，例如 Traffic Analyst 与 Threat Intel Analyst，并由 Manager/任务依赖协调结果。
  - 为 AutoGen 实现两个 AssistantAgent，并使用明确的 Team（如 RoundRobinGroupChat）和终止条件。
  - 统一输入数据、任务目标、输出 schema 和验收标准。
  - 如果暂时不实现多 Agent，应将标题和图解改为“CrewAI 与 AutoGen 单 Agent 入门”，避免夸大示例能力。
- 验证状态：**静态检查已确认；框架运行未验证。** AutoGen 官方 AgentChat 教程区分单个 AssistantAgent 与 Team 协作，参考：[AutoGen Agents](https://microsoft.github.io/autogen/stable/user-guide/agentchat-user-guide/tutorial/agents.html)。

### P1-04：第 24 章没有展示 MCP 工具调用结果的错误处理

- 文件：`book/part05-frameworks/ch24.md`
- 小节：第 4 节「完整代码」
- 原文依据：

```python
print(await session.list_tools())
print(await session.call_tool("read_telemetry", {"target":"192.0.2.1"}))
```

- 问题分析：
  - 直接打印结果，没有检查工具是否返回错误、结构化内容是否存在、是否为空。
  - 没有处理连接失败、Server 退出、协议初始化失败和工具不存在等常见异常。
  - 初学者可能误以为 call_tool 返回值就是业务数据本身。
- 修改建议：
  - 将工具发现结果解析为 tools 列表，确认目标工具存在。
  - 对 CallToolResult 检查 isError、content 和 structuredContent（按所用 SDK 版本的返回结构）。
  - 展示异常捕获和连接关闭路径。
  - 补充 MCP Server 的 stderr 日志与 stdout 协议数据隔离说明。
- 验证状态：**静态检查；官方 SDK 示例已核对；未运行本地 MCP 子进程。** 参考：[MCP Python SDK stdio transport](https://github.com/modelcontextprotocol/python-sdk/blob/main/docs/client/transports.md)。

### P1-05：第 25 章框架配置说明不足，无法按文档直接完成真实调用

- 文件：`book/part05-frameworks/ch25.md`
- 小节：第 5 节「环境与运行」
- 原文依据：

```bash
pip install crewai  # 或 pip install autogen-agentchat 'autogen-ext[openai]'
```

代码读取 `CREW_MODEL` 和 `OPENAI_MODEL`，但没有提供环境变量设置示例、API Key 要求、模型标识格式或最小版本约束。
- 问题分析：
  - 两个框架的安装依赖、模型客户端和环境配置不同。
  - 单一安装命令中的“或”不适合复制执行，也没有说明应分别使用独立虚拟环境。
  - 真实模型调用可能计费，但缺少超时、调用失败和费用控制提示。
- 修改建议：
  - 将 CrewAI 和 AutoGen 安装步骤拆成两个独立小节。
  - 给出 Windows、Linux/macOS 环境变量配置示例。
  - 明确模型服务商、模型名称和 API Key 的对应关系；不把密钥写入源码。
  - 提供 requirements 或锁定依赖版本的方案。
- 验证状态：**静态检查；依赖未安装，真实模型调用未验证。**

### P1-06：第 23 章 TypedDict 被使用，但缺少运行时校验说明和示例

- 文件：`book/part05-frameworks/ch23.md`
- 小节：第 2、4 节
- 原文依据：

```python
class State(TypedDict):
    pps: int
    status: str

def route(state: State) -> str:
    if state["pps"] < 0:
        raise ValueError("invalid PPS")
```

- 问题分析：
  - `TypedDict` 主要提供静态类型描述，不会自动在运行时验证传入字典。
  - 当前代码没有检查 pps 是否为整数；例如 bool 是 int 的子类，True 会被当成 1。
  - 缺少键时会抛出 KeyError，错误信息不够面向初学者。
- 修改建议：
  - 显式检查 `type(pps) is int`、非负范围和必要字段。
  - 对比 TypedDict 与 Pydantic 模型的用途：前者偏静态类型提示，后者可用于运行时数据校验。
  - 增加缺字段、错误类型、bool、负值测试。
- 验证状态：**静态检查已确认缺少边界校验；未运行 LangGraph 集成。**

---

## 四、P2：中等严重度问题

### P2-01：五章学习目标完全相同，缺乏章节针对性

- 文件：ch21.md～ch25.md
- 小节：第 1 节「学习目标」
- 原文依据：

`理解框架抽象、执行边界与独立测试方式，掌握最小接入示例。`

- 问题分析：五章使用完全相同的目标，读者无法预知本章要掌握的独特知识。
- 修改建议：
  - ch21：掌握 Agent、Runner、Function Tool、运行结果。
  - ch22：掌握 Runnable、LCEL、invoke/batch 和链式组合。
  - ch23：掌握 State、Node、Edge、条件路由和 checkpoint。
  - ch24：掌握 Host/Client/Server、初始化、工具发现、调用及传输。
  - ch25：掌握角色分工、任务委派、消息协作和终止条件。
- 验证状态：**静态检查已确认。**

### P2-02：五章“练习与答案”内容完全重复

- 文件：ch21.md～ch25.md
- 小节：第 7 节「练习与答案」
- 原文依据：

`基础：框架是否自动保证工具授权？答：不能，授权需独立实施。`

`进阶：如何离线测试？答：直接测试纯函数并注入模拟工具，框架集成另设测试。`

`综合：如何选择框架？答：比较任务状态、工具接口、持久化、可观测性及部署依赖，使用相同数据和验收标准进行验证。`

- 问题分析：练习没有检查各章核心知识，答案也没有提供具体操作或代码。
- 修改建议：每章设计至少 3 道专属练习，包含：
  - 基础概念题；
  - 代码修改题；
  - 网络安全场景综合题。
  每道题提供可验证的答案或验收标准。
- 验证状态：**静态检查已确认。**

### P2-03：第 22 章缺少 Runnable 核心机制讲解

- 文件：`book/part05-frameworks/ch22.md`
- 小节：第 2～4 节
- 原文依据：

`Runnable 提供统一的 invoke、batch 等组合接口。LCEL 使用管道组合组件。`

- 问题分析：没有解释 Runnable 的输入输出、管道操作符、组件组合和异常传播；也没有演示 batch 或异步调用。
- 修改建议：增加输入输出类型示意、逐步执行结果、invoke/batch 对比及一个异常处理实验。
- 验证状态：**静态检查已确认内容缺失。**

### P2-04：第 23 章没有演示 StateGraph 的状态更新机制

- 文件：`book/part05-frameworks/ch23.md`
- 小节：第 2～4 节
- 原文依据：

`graph.add_node("review",lambda s: {"status":"review"})`

- 问题分析：只更新 status 字段，未展示节点如何读取旧状态、更新多个字段、保留已有状态或使用 reducer。
- 修改建议：增加 evidence、decision、errors 等状态字段，展示节点返回部分状态更新的过程，并解释 reducer 的作用。
- 验证状态：**静态检查已确认示例深度不足。**

### P2-05：第 24 章 MCP 核心概念覆盖不完整

- 文件：`book/part05-frameworks/ch24.md`
- 小节：第 2～5 节
- 原文依据：

`通过协议发现工具、资源和提示模板。`

- 问题分析：只实际演示 tools/list 和 tools/call，没有区分 Tools、Resources、Prompts 的用途，也没有解释 JSON-RPC、能力协商、协议版本和传输方式。
- 修改建议：
  - 增加 MCP Host、Client、Server 关系。
  - 说明 Tools 是可执行能力，Resources 是可读取上下文，Prompts 是可复用提示模板。
  - 解释 initialize、能力协商、initialized 通知和工具调用。
  - 比较 stdio 与 Streamable HTTP 的部署场景。
- 验证状态：**静态检查已确认内容缺失；MCP 官方示例已交叉核对。**

### P2-06：第 21 章 Runner 的运行过程讲解不足

- 文件：`book/part05-frameworks/ch21.md`
- 小节：第 2、4 节
- 原文依据：

`Runner 管理模型调用及工具反馈。`

- 问题分析：没有解释一次 Runner 执行中模型响应、工具调用、工具结果回传和最终结果的关系，也没有解释 max_turns 的边界。
- 修改建议：增加逐步时序图、RunResult 结构说明、max_turns 达到上限时的处理，以及同步和异步 Runner 的区别。
- 验证状态：**静态检查已确认教学内容不足。**

### P2-07：第 25 章 AutoGen 结果没有提取最终消息

- 文件：`book/examples/ch25/ch25.py`
- 小节：`autogen_demo()`
- 原文依据：

`return await agent.run(task="Summarize simulated PPS 1200; do not claim an attack.")`

- 问题分析：返回的是 TaskResult，而非直接的最终文本。章节没有告诉读者如何查看 messages、最后一条消息的 content 和模型使用情况。
- 修改建议：展示 TaskResult 的 messages、最后一条消息和使用统计；同时说明 run 会更新 Agent 内部状态。
- 验证状态：**官方文档已核对，代码未执行。** 参考：[AutoGen AgentChat Agents](https://microsoft.github.io/autogen/stable/user-guide/agentchat-user-guide/tutorial/agents.html)。

### P2-08：测试覆盖范围与章节声称的学习目标不匹配

- 文件：`book/examples/ch21`～`ch25`
- 小节：各章测试文件
- 原文依据：
  - ch21：2 个纯函数测试；
  - ch22：3 个纯函数测试；
  - ch23：3 个路由函数测试；
  - ch24：2 个工具函数测试；
  - ch25：2 个证据合并测试。
- 问题分析：没有测试框架装配、模型调用、MCP 客户端、节点执行、Agent 协作或资源清理。
- 修改建议：
  - 将测试分为单元测试、框架集成测试和端到端测试。
  - 对模型调用使用 mock/fake，不依赖真实 API Key。
  - MCP 使用进程内或 stdio 集成测试。
  - 对 Agent 工具执行和状态更新设置可观测断言。
- 验证状态：**测试文件静态检查完成；12 项测试未执行。**

### P2-09：第 21 章没有展示 Agent 的失败和异常路径

- 文件：`book/part05-frameworks/ch21.md`
- 小节：第 4～6 节
- 原文依据：`live()` 直接调用 `Runner.run_sync(...)`，未处理配置缺失、API 异常、工具失败或运行达到上限的情况。
- 修改建议：增加环境变量预检查、异常分类、超时和运行结果状态检查。不要把所有异常简单吞掉。
- 验证状态：**静态检查；未进行 API 调用。**

### P2-10：代码缺少统一的输入输出类型契约

- 文件：ch21.md～ch25.md
- 小节：第 4 节「完整代码」
- 原文依据：多个函数使用宽泛的 `dict` 类型，如 `telemetry() -> dict`、`normalize(data: dict) -> dict`、`combine(...)->dict`。
- 问题分析：对 Python 基础一般的读者，不容易理解返回对象究竟包含哪些字段，也不利于静态检查。
- 修改建议：使用 TypedDict 或 dataclass 定义 Telemetry、Evidence、AnalysisResult 等数据结构，并解释何时选择哪一种。
- 验证状态：**静态检查已确认。**

### P2-11：章节代码没有提供依赖版本锁定方案

- 文件：ch21.md～ch25.md
- 小节：第 5 节「环境与运行」
- 原文依据：只使用未指定版本的 pip install 命令。
- 问题分析：Agent 框架迭代较快，API 变更可能使读者无法复现。
- 修改建议：增加独立 requirements 文件或 pyproject.toml，给出经过验证的版本组合及 Python 版本要求；不同框架依赖冲突时采用独立虚拟环境。
- 验证状态：**静态检查已确认。**

### P2-12：Windows 虚拟环境激活命令需要修正

- 文件：ch21.md～ch25.md
- 小节：第 5 节「环境与运行」
- 原文依据：

```bash
# Windows: .venv\\Scripts\\activate
```

- 问题分析：没有区分 Windows CMD 和 PowerShell，且仓库代码块中反斜杠显示形式需要统一。
- 修改建议：

```powershell
# PowerShell
.\.venv\Scripts\Activate.ps1
```

```cmd
:: CMD
.venv\Scripts\activate.bat
```

- 验证状态：**静态检查；未在 Windows 环境执行。**

---

## 五、P3：表达与文档规范问题

### P3-01：模板化表达过多

- 文件：ch21.md～ch25.md
- 小节：第 1、6、7 节
- 原文依据：重复使用“保留现有 CyberSec Agent 应用，先验证独立适配器”“框架不能替代权限、证据校验、预算与审计”等相同段落。
- 修改建议：保留必要的安全原则，但把工程集成部分改成每章具体操作。例如第 24 章讲 MCP Server 如何接入，第 23 章讲 checkpoint 如何持久化。
- 验证状态：**静态检查已确认。**

### P3-02：术语中英文混用但没有统一术语表

- 文件：ch21.md～ch25.md
- 小节：全篇
- 原文依据：Runner、Runnable、StateGraph、Host、Client、Server、Task、Crew、Team 等术语直接混用。
- 修改建议：首次出现采用“中文名称（English Term）”，后续保留英文 API 名称。建议全篇统一：
  - Agent：智能体
  - Runner：运行器
  - Tool：工具
  - Runnable：可运行组件
  - State：状态
  - Node：节点
  - Edge：边
  - Checkpoint：检查点
  - Human-in-the-Loop：人在回路
- 验证状态：**静态检查已确认。**

### P3-03：句子过短，缺少教学衔接

- 文件：ch21.md～ch25.md
- 小节：第 2 节「原理」
- 原文依据：各章原理基本只有一至两句话。
- 修改建议：每章增加“概念解释—执行过程—代码对应—常见误区”四层结构。对 Python 基础一般的读者，避免直接从概念跳到完整代码。
- 验证状态：**静态检查已确认。**

### P3-04：标点和代码风格不统一

- 文件：ch21.md～ch25.md
- 小节：全篇
- 原文依据：
  - 中文正文中混用英文逗号、括号和句点；
  - 多个 Python 函数使用紧凑写法，如 `{"pps":1200,"source":"simulated"}`；
  - 环境运行说明中有中英文句子直接拼接。
- 修改建议：
  - 中文说明使用中文标点；
  - Python 代码遵循 PEP 8 的空格和换行习惯；
  - 命令、环境变量和 API 名称使用代码格式；
  - 将运行注意事项独立成段。
- 验证状态：**静态检查已确认。**

### P3-05：延伸阅读与章节内容关联度不足

- 文件：ch21.md～ch25.md
- 小节：第 8 节「延伸阅读」
- 原文依据：五章使用完全相同的链接集合。
- 修改建议：每章优先链接对应框架的 Quickstart、核心概念和 API Reference，而不是统一列出全部框架。
- 验证状态：**静态检查已确认。**

---

## 六、代码运行与测试评估

| 章节 | 离线逻辑 | 第三方框架入口 | 主要待验证项 |
|---|---|---|---|
| 21 | 简单、可独立测试 | Agents SDK | function_tool 描述、Runner 执行 |
| 22 | 简单、可独立测试 | LangChain Core | Runnable 组合和依赖版本 |
| 23 | 路由函数可独立测试 | LangGraph | StateGraph 编译、条件边执行 |
| 24 | 工具函数可独立测试 | MCP Python SDK | Server 启动、握手、工具发现和调用 |
| 25 | 证据合并函数可独立测试 | CrewAI / AutoGen | 模型配置、真实 Agent 运行、多 Agent 协作 |

### 当前测试数量

| 章节 | 测试数量 | 测试范围 |
|---|---:|---|
| 21 | 2 | 遥测工具白名单 |
| 22 | 3 | 数据规范化与分类 |
| 23 | 3 | 条件路由 |
| 24 | 2 | MCP 工具函数 |
| 25 | 2 | 证据合并 |
| 合计 | 12 | 以纯函数单元测试为主 |

**重要：** 以上是测试文件中的用例数量，不代表已经运行通过。本轮没有安装第三方依赖，也没有执行测试命令。所有框架集成代码均应标记为“待运行验证”。

建议后续在每个示例目录执行：

```bash
python -m unittest -v
```

再分别创建框架集成测试环境。不要把离线单元测试通过等同于真实模型或 MCP 集成成功。

## 七、图解一致性检查

| 章节 | 图解 | 评审结论 |
|---|---|---|
| 21 | Runner、模型、工具流程 | 第一张为简化概念图；第二张是通用架构图，应标注为扩展示意 |
| 22 | Runnable 管道 | 第一张与代码基本一致；第二张为通用架构图，不是本例执行图 |
| 23 | 条件路由 | 第一张与代码基本一致；第二张包含不存在的循环，需修改或明确标注 |
| 24 | MCP 时序 | 第一张只展示部分流程，缺少初始化后的 initialized 通知；第二张为通用架构图 |
| 25 | CrewAI 与 AutoGen | 图解没有表达实际 Agent 数量，容易夸大当前实现的多智能体能力 |

建议每章至少保留两幅图：
1. 框架整体架构图；
2. 与本章代码逐步对应的执行时序图或状态图。

图中每个节点应能在代码中找到对应实现。若是概念扩展图，必须显式标注“扩展架构示意，非本例实现”。

## 八、建议整改顺序

1. **先修 P1：** 第 25 章多智能体示例与图解；第 23 章图文不一致；第 21 章工具描述；第 24 章 MCP 调用结果处理；第 23 章状态输入校验。
2. **再修 P2：** 五章专属学习目标、原理讲解、练习答案、框架执行过程、异常处理和测试体系。
3. **最后修 P3：** 术语、标点、代码风格、模板化表达和延伸阅读。

建议不要仅做文字润色。第五篇需要从“框架介绍”升级为真正的“框架实战教程”。

## 九、评审验收标准

完成整改后，建议满足以下验收条件：

- [ ] 每章学习目标与章节主题对应。
- [ ] 每章至少有一个可运行的框架示例。
- [ ] 离线单元测试全部通过。
- [ ] 第三方框架依赖有明确版本。
- [ ] 第 21 章完成真实 Runner 与 Tool 调用验证。
- [ ] 第 22 章完成 Runnable 执行验证。
- [ ] 第 23 章完成 StateGraph 编译及条件路由验证。
- [ ] 第 24 章完成 MCP Client/Server 握手和工具调用验证。
- [ ] 第 25 章分别完成 CrewAI 和 AutoGen 的真实运行，并演示多 Agent 协作。
- [ ] 图解与代码执行路径一致。
- [ ] 每章练习均有对应答案和验收方式。
- [ ] 原始 Markdown 保留，修订通过独立提交或新版本文件完成。

---

## 十、评审参考资料

以下官方资料用于核对框架 API 和概念：

1. [OpenAI Agents SDK — Function Tools](https://openai.github.io/openai-agents-python/tools/)
2. [OpenAI Agents SDK — Agents](https://openai.github.io/openai-agents-python/agents/)
3. [MCP Python SDK — stdio Transport](https://github.com/modelcontextprotocol/python-sdk/blob/main/docs/client/transports.md)
4. [MCP Python SDK — Client Example](https://github.com/modelcontextprotocol/python-sdk/blob/main/examples/snippets/clients/stdio_client.py)
5. [AutoGen — AgentChat Agents](https://microsoft.github.io/autogen/stable/user-guide/agentchat-user-guide/tutorial/agents.html)

本报告不构成第三方框架版本兼容性或运行成功的证明。框架 API 会演进，最终应以锁定版本的官方文档和实际测试结果为准。


---

## 十一、补充核查（对照实验源码后的追加发现）

以下问题是在逐份读取五个实验源码和测试文件后补充的；不覆盖前文结论。

### P1-07：第 25 章空证据仍返回 review，风险状态语义不成立

- **文件与小节：** `book/examples/ch25/ch25.py`，`combine()`；`book/examples/ch25/test_ch25.py`，`test_2`。
- **原文依据：**
  ```python
  def combine(traffic: dict, intel: dict) -> dict:
      return {"evidence":[traffic,intel],"status":"review"}
  ```
  测试明确断言 `combine({}, {})['status'] == 'review'`。
- **问题分析：** 该函数没有做分析，只是拼接输入，却将任何输入（包括空字典）都标记为 review。对网络安全学习者而言，这会混淆“已进入人工复核队列”和“证据已支持风险判断”两个语义。
- **修改建议：** 默认状态改为 `unassessed`；验证两个输入的数据结构；由独立规则/分析步骤决定是否进入 review。增加空输入、缺失字段、类型错误和无效证据测试。
- **验证状态：** 已静态确认；未执行测试。

### P1-08：第 22 章第二幅通用流程图暗示循环，与本章 LCEL 线性链不一致

- **文件与小节：** `book/part05-frameworks/ch22.md`，第 3 节第二幅 Mermaid 图。
- **原文依据：** 第二幅图从“结果校验”返回“应用控制层”；实际 `build()` 是 `RunnableLambda(normalize) | RunnableLambda(classify)` 的线性组合，没有循环边或模型/工具执行。
- **问题分析：** 通用架构图容易被理解为本章链式执行的实际流程。
- **修改建议：** 改为与 LCEL 代码一致的线性图，或将其明确标注为后续 Agent 应用的扩展架构，而非当前示例。
- **验证状态：** 已静态对照源码确认。

### P2-13：第 22 章 classify() 依赖未声明的输入前置条件

- **文件与小节：** `book/examples/ch22/ch22.py`，`classify()`；第 4 节。
- **原文依据：**
  ```python
  def classify(data: dict) -> str:
      return "review" if data["pps"] >= 1000 else "no_threshold_hit"
  ```
- **问题分析：** 直接调用时，缺失 pps 会产生 KeyError，字符串等类型会产生 TypeError；bool 也能通过比较。现有测试只通过 normalize 后再 classify，没有覆盖 classify 的独立输入边界。
- **修改建议：** 明确函数契约并在函数内部校验，或将输入类型收窄为已校验的数据类型；补充缺字段、bool、字符串和负数测试。
- **验证状态：** 已静态确认；未执行测试。

### P2-14：第 21～25 章通用第二幅图应明确区分“本章实现”和“扩展架构”

- **文件与小节：** 第 21～25 章，第 3 节第二幅 Mermaid 图。
- **原文依据：** 五章都出现“应用控制层 → 框架适配器 → 工具或模型 → 结果校验 → 应用控制层”的同一循环图。
- **问题分析：** 各章代码分别是 Runner 示例、LCEL 线性链、LangGraph 条件分支、MCP Client/Server 和单 Agent 入口，均不等于这张统一循环图。图本身可以作为总体架构，但目前没有清楚标注其抽象层级。
- **修改建议：** 若保留，统一加注“扩展架构示意，不代表本章代码执行路径”；并在每章另给一幅逐行对应代码的执行图。
- **验证状态：** 已静态确认。

### P2-15：第 21～25 章测试数量为 12 项，但只覆盖离线逻辑

- **文件与小节：** `book/examples/ch21/test_ch21.py` 至 `ch25/test_ch25.py`。
- **原文依据：** 五章测试分别为 2、3、3、2、2 项，导入的都是纯函数，没有导入或调用对应第三方框架入口。
- **问题分析：** 测试数量本身不能说明框架代码已验证。章节若只写“预期 N 项通过”可以接受，但目录/进度若把它们表述为框架集成测试则不准确。
- **修改建议：** 统一将其标注为“离线单元测试”；另设可选集成测试目录和 CI job，分别验证 SDK 安装、框架编译、MCP 子进程和真实/模拟模型适配器。
- **验证状态：** 已静态确认测试导入范围；未运行测试。

## 十二、最终状态说明

本次审阅覆盖了五章正文和对应 10 个实验/测试文件。静态审阅能够确认代码结构、输入边界、文档与图解之间的明显差异，但不能证明第三方 API 在当前版本下可运行。所有第三方框架调用、MCP stdio 往返和真实模型执行仍应标记为**待运行验证**。

原稿文件保持不变；本报告为独立评审记录。
