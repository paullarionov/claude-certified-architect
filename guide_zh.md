# Claude 认证架构师 — 基础认证

## 学习指南（基于官方考试指南）

<!-- claude-guides-cta -->
> **在线练习：** 在 [claude-guides.com](https://claude-guides.com/zh/?utm_source=github&utm_medium=study_guide&utm_campaign=guide_zh) 免费练习全部五门 Claude 认证考试的题目和限时模拟考试

---

## 简介

**Claude 认证架构师 — 基础**认证证明专家能够在实施基于 Claude 的实际解决方案时做出合理的权衡决策。考试评估 Claude Code、Claude Agent SDK、Claude API 和模型上下文协议（MCP）的基础知识——这些是使用 Claude 构建生产应用的核心技术。

考题基于真实的行业场景：构建客户支持代理系统、设计多代理研究管道、将 Claude Code 集成到 CI/CD、创建开发者生产力工具，以及从非结构化文档中提取结构化数据。

---

## 目标候选人

理想候选人是**解决方案架构师**，负责设计和交付基于 Claude 的生产应用。您应具备至少 6 个月的实践经验，涵盖：

- **Claude Agent SDK** — 多代理编排、委派子代理、工具集成、生命周期钩子
- **Claude Code** — CLAUDE.md、MCP 服务器、Agent 技能、规划模式
- **模型上下文协议（MCP）** — 用于后端集成的工具和资源
- **提示工程** — JSON 模式、少样本示例、数据提取模板
- **上下文窗口** — 处理长文档、多代理上下文传递
- **CI/CD 管道** — 自动代码审查、测试生成
- **升级与可靠性** — 错误处理、人在回路

---

## 考试格式

| 参数 | 值 |
|---|---|
| 题型 | 单选题（4 选 1） |
| 评分 | 100–1000 分制，及格分数 **720 分** |
| 猜测惩罚 | 无（请回答每道题！） |
| 场景 | 从 6 个可能场景中随机抽取 4 个 |

---

## 考试内容：5 个领域

| 领域 | 权重 |
|---|---|
| 1. 代理架构与编排 | **27%** |
| 2. 工具设计与 MCP 集成 | **18%** |
| 3. Claude Code 配置与工作流 | **20%** |
| 4. 提示工程与结构化输出 | **20%** |
| 5. 上下文管理与可靠性 | **15%** |

---

## 考试场景

### 场景 1：客户支持代理
使用 Claude Agent SDK 构建一个处理退货、账单纠纷和账户问题的代理。该代理使用 MCP 工具（`get_customer`、`lookup_order`、`process_refund`、`escalate_to_human`）。目标是 80% 以上的首次联系解决率和适当的升级处理。

### 场景 2：使用 Claude Code 生成代码
使用 Claude Code 加速开发：代码生成、重构、调试、文档编写。需要将其与自定义斜杠命令和 CLAUDE.md 配置集成，并了解何时使用规划模式。

### 场景 3：多代理研究系统
协调代理将任务委派给专业子代理：网络研究、文档分析、综合和报告生成。系统必须生成带有引用的完整报告。

### 场景 4：开发者生产力工具
代理帮助工程师探索陌生代码库、生成样板代码并自动化日常任务。使用内置工具（Read、Write、Bash、Grep、Glob）和 MCP 服务器。

### 场景 5：用于持续集成的 Claude Code
将 Claude Code 集成到 CI/CD 管道中，用于自动代码审查、测试生成和拉取请求反馈。提示必须设计为最小化误报。

### 场景 6：结构化数据提取
系统从非结构化文档中提取信息，用 JSON 模式验证输出，并保持高精度。必须正确处理边缘情况。

---

# 官方文档

| 资源 | URL |
|---|---|
| **Claude API — Messages** | https://platform.claude.com/docs/en/api/messages |
| **Claude API — Tool Use** | https://platform.claude.com/docs/en/agents-and-tools/tool-use/overview |
| **Claude API — Message Batches** | https://platform.claude.com/docs/en/build-with-claude/batch-processing |
| **Claude Agent SDK — 概述** | https://code.claude.com/docs/en/agent-sdk/overview |
| **Claude Agent SDK — Hooks** | https://code.claude.com/docs/en/agent-sdk/hooks |
| **Claude Agent SDK — Subagents** | https://code.claude.com/docs/en/agent-sdk/subagents |
| **Claude Agent SDK — Sessions** | https://code.claude.com/docs/en/agent-sdk/sessions |
| **模型上下文协议（MCP）** | https://modelcontextprotocol.io/ |
| **MCP — Tools** | https://modelcontextprotocol.io/specification/2026-07-28/server/tools |
| **MCP — Resources** | https://modelcontextprotocol.io/specification/2026-07-28/server/resources |
| **MCP — Servers** | https://modelcontextprotocol.io/docs/learn/server-concepts |
| **Claude Code — 文档** | https://code.claude.com/docs/en/overview |
| **Claude Code — CLAUDE.md 与内存** | https://code.claude.com/docs/en/memory |
| **Claude Code — 技能（含斜杠命令）** | https://code.claude.com/docs/en/skills |
| **Claude Code — Hooks** | https://code.claude.com/docs/en/hooks |
| **Claude Code — 子代理** | https://code.claude.com/docs/en/sub-agents |
| **Claude Code — MCP 集成** | https://code.claude.com/docs/en/mcp |
| **Claude Code — GitHub Actions CI/CD** | https://code.claude.com/docs/en/github-actions |
| **Claude Code — GitLab CI/CD** | https://code.claude.com/docs/en/gitlab-ci-cd |
| **Claude Code — 无头模式（非交互式）** | https://code.claude.com/docs/en/headless |
| **提示工程指南** | https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/overview |
| **扩展思维** | https://platform.claude.com/docs/en/build-with-claude/extended-thinking |
| **Anthropic Cookbook（代码示例）** | https://github.com/anthropics/anthropic-cookbook |

---

# 第一部分：理论基础

本部分涵盖成功通过考试所需的全部理论知识。内容按技术和概念组织，而非按考试领域划分——这有助于您对每个主题建立更深入的理解。

---

# 第 1 章：Claude API — 模型交互基础

> 文档：[Messages API](https://platform.claude.com/docs/en/api/messages) | [提示工程](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/overview)

## 1.1 API 请求结构

Claude API 遵循请求-响应模型。对 Claude Messages API 的每个请求包含：

```json
{
  "model": "claude-sonnet-4-6",
  "max_tokens": 1024,
  "system": "你是一个有帮助的助手。",
  "messages": [
    {"role": "user", "content": "你好！"},
    {"role": "assistant", "content": "你好！"},
    {"role": "user", "content": "你好吗？"}
  ],
  "tools": [...],
  "tool_choice": {"type": "auto"}
}
```

**关键字段：**
- `model` — 模型选择（`claude-opus-5-6`、`claude-sonnet-5-6`、`claude-haiku-5-5`）
- `max_tokens` — 响应中的最大令牌数
- `system` — 系统提示（定义模型行为）
- `messages` — 对话历史（**必须发送完整历史**以保持连贯性）
- `tools` — 可用工具的定义
- `tool_choice` — 工具选择策略

## 1.2 消息角色

`messages` 数组使用两种对话角色，外加一种指令性角色：
- `user` — 用户消息，包括工具结果（以 `user` 角色消息中的 `tool_result` 内容块形式发送，而不是作为单独的 `tool` 角色）
- `assistant` — 模型响应（发送历史时包含），包括工具使用请求（`tool_use` 内容块）
- `system` — 可以通过顶层的 `system` 字段设置（从第一轮开始生效），也可以在 `messages` 中以 `{"role": "system", ...}` 内联方式添加（从该点开始生效，受特定放置规则约束 — 见下文）

工具结果不是以 `"tool"` 角色的消息发送的。它们是以 `user` 角色的消息发送的，其内容包含一个 `tool_result` 内容块：

```json
{
  "role": "user",
  "content": [
    {
      "type": "tool_result",
      "tool_use_id": "toolu_01...",
      "content": "..."
    }
  ]
}
```

`system` 也可以直接作为角色出现在 `messages` 数组中，而不仅仅通过顶层的 `system` 参数。这是为了在不使顶层 `system` 字段的缓存前缀失效的情况下，在对话中途添加指令。它有特定的放置规则：
- 必须紧跟在一个 `user` 轮次（包括含有 `tool_result` 块的轮次）之后，或紧跟在以服务器端工具使用结尾的 `assistant` 轮次之后。
- 必须位于某个 `assistant` 轮次之前，或作为数组的最后一个元素。
- 不能位于 `tool_use` 块与其对应的 `tool_result` 之间 — 这样做会返回 400 错误。
- 较晚出现的 `system` 消息（包括对话中途插入的）对于后续轮次，优先于较早的消息以及顶层的 `system` 字段。

**至关重要：** 每次 API 请求都必须发送**完整的对话历史**。模型不会在请求之间保持状态——每次调用都是独立的。

## 1.3 响应中的 `stop_reason` 字段

Claude API 响应包含 `stop_reason`，表示模型停止生成的原因：

| 值 | 描述 | 操作 |
|---|---|---|
| `"end_turn"` | 模型完成了响应 | 向用户显示结果 |
| `"tool_use"` | 模型想要调用工具 | 执行工具并返回结果 |
| `"max_tokens"` | 达到令牌限制 | 响应被截断；可能需要增加限制 |
| `"stop_sequence"` | 遇到停止序列 | 根据应用程序逻辑处理 |
| `"pause_turn"` | 长时间运行的服务器工具暂停了本轮 | 将响应原样发回，让 Claude 继续 |
| `"refusal"` | 安全分类器拒绝了请求 | 不要用相同输入重试；查看 `stop_details` |
| `"model_context_window_exceeded"` | 上下文窗口已满 | 精简或摘要上下文，然后继续 |

对于代理系统，`"tool_use"` 和 `"end_turn"` 最为重要——它们控制代理循环。

## 1.4 系统提示

系统提示是定义上下文和行为规则的特殊指令。它：
- 不是 `messages` 数组的一部分；通过 `system` 字段单独传递
- 优先于用户消息
- 一次加载，在整个对话中有效
- 用于定义角色、约束和输出格式

**考试重点：** 系统提示的措辞可能创建意外的工具关联。例如，"始终验证客户"之类的指令可能导致模型过度使用 `get_customer`，即使在不必要的时候。

## 1.5 上下文窗口

上下文窗口是模型一次可以处理的文本总量（以令牌为单位）。它包括：
- 系统提示
- 完整的消息历史
- 工具定义
- 工具结果

**主要上下文窗口问题：**

1. **中间丢失效应：** 模型可靠地处理长输入开头和结尾的信息，但可能遗漏中间的细节。缓解方法：将关键信息放在开头或结尾附近。

2. **工具结果积累：** 每次工具调用都会将输出添加到上下文中。如果工具返回 40 多个字段但只需要 5 个，大部分上下文就被浪费了。

3. **渐进式摘要：** 压缩历史时，数值、百分比和日期往往丢失，变成模糊的表达（"大约"、"差不多"、"几个"）。

---

# 第 2 章：工具与 `tool_use`

> 文档：[Tool Use](https://platform.claude.com/docs/en/agents-and-tools/tool-use/overview)

## 2.1 什么是 `tool_use`

`tool_use` 是允许 Claude 调用外部函数的机制。模型不直接运行代码——它生成结构化的工具调用请求；您的代码执行它并返回结果。

## 2.2 工具定义

每个工具使用 JSON 模式定义：

```json
{
  "name": "get_customer",
  "description": "通过邮箱或 ID 查找客户。返回客户档案，包括姓名、邮箱、订单历史和账户状态。使用此工具之前请先于 lookup_order 前验证客户身份。接受邮箱（格式：user@domain.com）或数字 customer_id。",
  "input_schema": {
    "type": "object",
    "properties": {
      "email": {"type": "string", "description": "客户邮箱"},
      "customer_id": {"type": "integer", "description": "数字客户 ID"}
    },
    "required": []
  }
}
```

**工具描述的关键要素：**

1. **描述是主要选择机制。** LLM 根据工具描述选择工具。最简描述（"获取客户信息"）在工具重叠时会导致错误。

2. **描述中应包含：**
   - 工具的功能和返回内容
   - 输入格式和示例值
   - 边缘情况和约束
   - 何时使用此工具而非类似替代品

3. **避免** 跨工具使用相同或重叠的描述。如果 `analyze_content` 和 `analyze_document` 描述几乎相同，模型会混淆它们。

4. **内置工具与 MCP 工具：** 代理可能更偏好内置工具（Read、Grep）而非功能类似的 MCP 工具。为防止这种情况，需强化 MCP 工具描述——突出内置工具无法提供的具体优势、独特数据或上下文。

## 2.3 `tool_choice` 参数

`tool_choice` 控制模型如何选择工具：

| 值 | 行为 | 使用时机 |
|---|---|---|
| `{"type": "auto"}` | 模型决定是否调用工具或用文本回答 | 大多数情况的默认值 |
| `{"type": "any"}` | 模型**必须**调用某个工具 | 需要保证结构化输出时 |
| `{"type": "tool", "name": "extract_metadata"}` | 模型**必须**调用特定工具 | 需要强制第一步/执行顺序时 |

**重要场景：**
- `tool_choice: "any"` + 多个提取工具 → 模型选择最佳工具，但仍能获得结构化输出
- 强制选择 → 需要保证特定首个操作（例如，在丰富之前执行 `extract_metadata`）
- `{"type": "none"}` → 工具仍保持定义，但模型以文本回答

> **注意（最新文档）：** 考试考查的是上述 `auto`、`any` 和强制选择。在最新模型（Claude Opus 5.6/5.5、Sonnet 5.6/5.5、Fable 5.2/5.1）上，API 会以 400 错误拒绝 `any` 和强制 `tool`；在这些模型上，要保证结构化输出，应使用 `strict: true` 工具或 `output_config.format`。

## 2.4 结构化输出的 JSON 模式

使用带 JSON 模式的 `tool_use` 是从 Claude 获取结构化输出的**最可靠**方式。在工具上设置 `strict: true`（或通过 `output_config.format` 使用 JSON 输出）时，它：
- 保证语法上有效的 JSON（无缺失括号，无尾随逗号）
- 强制执行所需结构（必填字段存在）
- **不**保证语义正确性（值仍可能是错误的）

**模式设计 — 关键原则：**

```json
{
  "type": "object",
  "properties": {
    "category": {
      "type": "string",
      "enum": ["bug", "feature", "docs", "unclear", "other"]
    },
    "category_detail": {
      "type": ["string", "null"],
      "description": "category = 'other' 或 'unclear' 时的详情"
    },
    "severity": {
      "type": "string",
      "enum": ["critical", "high", "medium", "low"]
    },
    "confidence": {
      "type": "number",
      "description": "0 to 1"
    },
    "optional_field": {
      "type": ["string", "null"],
      "description": "如果在源中未找到信息则为 Null"
    }
  },
  "additionalProperties": false,
  "required": ["category", "severity"]
}
```

**模式设计规则：**
1. **必填与可选：** 仅当信息始终可用时才将字段标记为必填。必填字段会促使模型在数据缺失时捏造值。
2. **可空字段：** 对可能缺失的信息使用 `"type": ["string", "null"]`。模型可以返回 `null` 而非产生幻觉。
3. **含 `"other"` 的枚举：** 添加 `"other"` + 详情字符串，避免丢失预定义类别之外的数据。
4. **枚举 `"unclear"`：** 用于模型无法自信选择类别的情况——诚实的 `"unclear"` 优于错误的类别。

## 2.5 语法错误与语义错误

| 错误类型 | 示例 | 缓解措施 |
|---|---|---|
| **语法** | 无效 JSON，字段类型错误 | 使用 JSON 模式的 `tool_use`（可消除） |
| **语义** | 合计不符，值在错误字段中，幻觉 | 验证检查，带反馈的重试，自我纠正 |

---

# 第 3 章：Claude Agent SDK — 构建代理系统

> 文档：[Agent SDK](https://code.claude.com/docs/en/agent-sdk/overview) | [Hooks](https://code.claude.com/docs/en/agent-sdk/hooks) | [Subagents](https://code.claude.com/docs/en/agent-sdk/subagents) | [Sessions](https://code.claude.com/docs/en/agent-sdk/sessions)

## 3.1 什么是代理循环

代理循环是自主任务执行的核心模式。模型不只是回答——它执行一系列操作：

```
1. 向 Claude 发送带工具的请求
2. 接收响应
3. 检查 stop_reason：
   - "tool_use" -> 执行工具，将结果追加到历史，返回步骤 1
   - "end_turn" -> 任务完成，向用户显示结果
4. 重复直到完成
```

**这是模型驱动的方法：** Claude 根据上下文和先前的工具结果决定下一个要调用的工具。这与动作顺序固定的硬编码决策树不同。

**反模式（避免）：**
- 解析助手文本以检测完成（"任务已完成"）
- 使用任意迭代限制（例如 `max_iterations=5`）作为主要停止条件
- 检查助手是否产生文本内容作为完成信号

**正确方法：** 唯一可靠的完成信号是 `stop_reason == "end_turn"`。

## 3.2 `AgentDefinition` 配置

`AgentDefinition` 是 Claude Agent SDK 中的代理配置对象：

```python
customer_support_agent = AgentDefinition(
    description="处理客户的退货和订单问题",
    prompt="你是一个客户支持代理...",
    tools=["mcp__support__get_customer", "mcp__support__lookup_order",
           "mcp__support__process_refund", "mcp__support__escalate_to_human"],
)
options = ClaudeAgentOptions(agents={"customer_support": customer_support_agent})
```

**关键参数：**
- `description` — 代理的标识和描述
- `prompt` — 带指令的系统提示
- `tools` — 允许的工具列表（最小权限原则）

## 3.3 轮辐式：协调代理与子代理

多代理架构通常构建为轮辐式拓扑：

```
         协调代理
        /     |      \
   子代理1  子代理2  子代理3
   （搜索）  （分析）  （综合）
```

**协调代理负责：**
- 将任务分解为子任务
- 决定需要哪些子代理（动态选择）
- 将工作委派给子代理
- 聚合和验证结果
- 处理错误和重试
- 向用户传达结果

**关键原则：子代理有隔离的上下文。**
- 子代理**不会**自动继承协调代理的对话历史
- 所有必需的上下文必须在子代理提示中**显式传递**
- 子代理不在调用之间共享内存
- 所有通信通过协调代理流动（用于可观察性和错误控制）

## 3.4 用于生成子代理的 `Task` 工具

子代理通过 `Task` 工具生成：

> **注意（最新文档）：** Claude Code v2.1.63 已将该工具更名为 `Agent`，Agent SDK 也使用 `Agent`。考试指南仍称其为 `Task`，因此考试中会看到这个名称。

```python
# 协调代理的 allowedTools 必须包含 "Agent" ("Task" in the exam guide and before Claude Code v2.1.63)
options = ClaudeAgentOptions(
    allowed_tools=["Agent", "mcp__support__get_customer"],
    agents={"customer_support": customer_support_agent},
)
```

**显式上下文传递是强制性的：**

```
# 不好：子代理没有上下文
Task: "分析文档"

# 好：提示中包含完整上下文
Task: "分析以下文档。
文档：[完整文档文本]
先前搜索结果：[网络搜索结果]
输出格式要求：[模式]"
```

**并行生成：** 协调代理可以在一个响应中调用多个 `Task`——子代理并行运行：

```
# 一个协调代理响应包含：
Task 1: "搜索关于 X 的文章"
Task 2: "分析文档 Y"
Task 3: "搜索关于 Z 的文章"
# 三个同时运行
```

## 3.5 Agent SDK 中的钩子

钩子允许在代理生命周期的特定点进行拦截和转换。

**PostToolUse** 在工具结果提供给模型之前拦截它：

```python
# 示例：规范化来自不同 MCP 工具的日期格式
async def normalize_dates(input_data, tool_use_id, context):
    # 将 Unix 时间戳转换为 ISO 8601
    # 将 "Mar 5, 2025" 转换为 "2025-03-05"
    normalized = normalize(input_data["tool_response"])
    return {"hookSpecificOutput": {"hookEventName": "PostToolUse",
                                   "updatedToolOutput": normalized}}

options = ClaudeAgentOptions(hooks={"PostToolUse": [
    HookMatcher(matcher="^mcp__", hooks=[normalize_dates])]})
```

**出站调用拦截钩子**阻止违反策略的操作：

```python
# 示例：阻止超过 500 美元的退款
async def enforce_refund_limit(input_data, tool_use_id, context):
    if input_data["tool_input"].get("amount", 0) > 500:
        return {"hookSpecificOutput": {
            "hookEventName": "PreToolUse",
            "permissionDecision": "deny",
            "permissionDecisionReason": "Refunds above $500 go to escalate_to_human",
        }}
    return {}

options = ClaudeAgentOptions(hooks={"PreToolUse": [
    HookMatcher(matcher="mcp__support__process_refund", hooks=[enforce_refund_limit])]})
```

**关键区别：钩子与提示指令**

| 属性 | 钩子 | 提示指令 |
|---|---|---|
| 保证 | **确定性**（100%） | **概率性**（>90%，非 100%） |
| 使用时机 | 关键业务规则、财务操作、合规性 | 一般偏好、建议、格式 |
| 示例 | 阻止 > $500 的退款 | "尝试先解决再升级" |

**规则：** 当失败有财务、法律或安全后果时——使用钩子，而非提示。

# 第 4 章：模型上下文协议（MCP）

> 文档：[MCP](https://modelcontextprotocol.io/) | [工具](https://modelcontextprotocol.io/specification/2026-07-28/server/tools) | [资源](https://modelcontextprotocol.io/specification/2026-07-28/server/resources) | [服务器](https://modelcontextprotocol.io/docs/learn/server-concepts)

## 4.1 什么是 MCP

模型上下文协议（MCP）是一种用于将外部系统连接到 Claude 的开放协议。MCP 定义了三种主要资源类型：

1. **工具** — 代理可以调用以执行操作的函数（CRUD 操作、API 调用、命令执行）
2. **资源** — 代理可以读取以获取上下文的数据（文档、数据库模式、内容目录）
3. **提示** — 用于常见任务的预定义提示模板

## 4.2 MCP 服务器

MCP 服务器是实现 MCP 协议并提供工具/资源的进程。当您连接到 MCP 服务器时：
- 所有工具都会自动被发现
- 来自所有已连接服务器的工具同时可用
- 工具描述决定模型将如何使用它们

## 4.3 配置 MCP 服务器

**项目配置（`.mcp.json`）** — 供团队使用：

```json
{
  "mcpServers": {
    "github": {
      "type": "http",
      "url": "https://api.githubcopilot.com/mcp/",
      "headers": {
        "Authorization": "Bearer ${GITHUB_TOKEN}"
      }
    },
    "atlassian": {
      "type": "http",
      "url": "https://mcp.atlassian.com/v2/mcp"
    }
  }
}
```

**要点：**
- `.mcp.json` 存储在项目根目录并通过版本控制进行管理
- 环境变量（`${GITHUB_TOKEN}`）用于存储密钥——令牌本身不会被提交
- Atlassian 服务器（Jira、Confluence）无需在文件中放令牌——每个人通过 `/mcp` 用 OAuth 登录
- 所有项目贡献者均可使用

**用户配置（`~/.claude.json`）** — 用于个人/实验性服务器：
- 存储在用户的主目录中
- 不通过版本控制共享
- 适合个人实验和测试

**选择服务器：**
- 对于标准集成（Jira、GitHub、Slack），优先使用现有的社区 MCP 服务器
- 仅为独特的、团队专属的工作流构建自己的服务器

## 4.4 MCP 中的 `isError` 标志

当 MCP 工具遇到错误时，它在响应中使用 `isError: true`。这向代理发出信号，表明调用失败。

**结构化错误（推荐做法）：**

```json
{
  "isError": true,
  "content": [
    {"type": "text", "text": "The service is temporarily unavailable. Timeout while calling the orders API. order_id=12345"}
  ],
  "structuredContent": {
    "errorCategory": "transient",
    "isRetryable": true,
    "message": "The service is temporarily unavailable. Timeout while calling the orders API.",
    "attempted_query": "order_id=12345",
    "partial_results": null
  }
}
```

**通用错误（反模式）：**

```json
{
  "isError": true,
  "content": [{"type": "text", "text": "Operation failed"}]
}
```

通用错误不为代理提供任何决策信息——它应该重试、更改查询还是升级？

## 4.5 MCP 资源

资源是代理可以请求以获取上下文而无需执行操作的数据：

- 内容目录（例如，所有项目任务的列表、层级导航）
- 数据库模式（了解数据结构）
- 文档（API 参考、内部指南）
- 问题/任务摘要

**资源优势：** 代理无需进行探索性工具调用即可了解存在哪些数据。资源提供了一个即时的"地图"。

---

# 第 5 章：Claude Code — 配置与工作流

> 文档：[Claude Code](https://code.claude.com/docs/en/overview) | [内存 / CLAUDE.md](https://code.claude.com/docs/en/memory) | [技能](https://code.claude.com/docs/en/skills) | [MCP](https://code.claude.com/docs/en/mcp) | [钩子](https://code.claude.com/docs/en/hooks) | [子代理](https://code.claude.com/docs/en/sub-agents) | [GitHub Actions](https://code.claude.com/docs/en/github-actions) | [无头模式](https://code.claude.com/docs/en/headless)

## 5.1 CLAUDE.md 层级结构

CLAUDE.md 是 Claude Code 的指令文件。它有三个层级：

```
1. 用户级：~/.claude/CLAUDE.md
   - 仅适用于该用户
   - 不通过版本控制共享
   - 个人偏好和工作风格

2. 项目级：.claude/CLAUDE.md 或根目录 CLAUDE.md
   - 适用于所有项目贡献者
   - 通过版本控制管理
   - 编码标准、测试标准、架构决策

3. 目录级：子目录中的 CLAUDE.md
   - 在处理该目录中的文件时适用
   - 特定于代码库该部分的约定
```

**常见错误：** 新团队成员未能收到项目指令，因为这些指令被放在了 `~/.claude/CLAUDE.md`（用户级）而非 `.claude/CLAUDE.md`（项目级）。

## 5.2 `@path` 语法（文件导入）

CLAUDE.md 可以使用 `@path` 引用外部文件，使配置模块化：

```markdown
# 项目 CLAUDE.md

编码标准详见 @./standards/coding-style.md
测试要求详见 @./standards/testing-requirements.md
项目概述详见 @README.md，依赖项详见 @package.json
```

**`@path` 规则：**
- 在文件路径前紧跟 `@`（无空格）
- 支持相对路径和绝对路径
- 相对路径相对于包含导入的文件进行解析
- 被导入的文件还可以继续导入其他文件，最多深入四层

这避免了重复，并使每个包只包含相关标准。

## 5.3 `.claude/rules/` 目录

`.claude/rules/` 是整体式 CLAUDE.md 的替代方案，用于按主题组织规则：

```
.claude/rules/
  testing.md          -- 测试约定
  api-conventions.md  -- API 约定
  deployment.md       -- 部署规则
  react-patterns.md   -- React 模式
```

**关键特性：带 `paths` 的 YAML 前置元数据用于条件加载：**

```yaml
---
paths: ["src/api/**/*"]
---

对于 API 文件，使用带有显式错误处理的 async/await。
每个端点必须返回标准响应包装器。
```

```yaml
---
paths: ["**/*.test.tsx", "**/*.test.ts"]
---

测试必须使用 describe/it 块。
使用数据工厂而非硬编码。
不要模拟数据库——使用测试数据库。
```

**工作原理：**
- 规则**仅**在 Claude 读取、写入或编辑与 `paths` 模式匹配的文件时加载
- 这节省了上下文和令牌——不相关的规则不会被加载
- Glob 模式让您可以按文件类型应用约定，而与位置无关（非常适合分散在整个代码库中的测试）

**何时使用带 `paths` 的 `.claude/rules/` 与目录级 CLAUDE.md：**
- 带 `paths` 的 `.claude/rules/` — 当约定适用于分散在多个目录中的文件时（测试、迁移）
- 目录级 CLAUDE.md — 当约定与特定目录绑定且在其他地方不需要时

## 5.4 自定义斜杠命令与技能

> **注意：** 在当前 Claude Code 版本中，自定义命令（`.claude/commands/`）与技能（`.claude/skills/`）已统一。两种格式都会创建 `/名称` 命令。考试指南引用了 `.claude/commands/` — 该格式仍受支持。

斜杠命令是通过 `/名称` 调用的可复用提示模板：

**`.claude/commands/` 格式（旧版，仍受支持）：**

```
.claude/commands/
  review.md        -- /review -- 标准代码审查
  test-gen.md      -- /test-gen -- 测试生成
```

**`.claude/skills/` 格式（当前）：**

```
.claude/skills/
  review/SKILL.md  -- /review -- 带前置元数据配置
  test-gen/SKILL.md
```

**项目命令**（`.claude/commands/` 或 `.claude/skills/`）：
- 存储在版本控制中，克隆仓库时对所有人可用
- 确保团队内工作流的一致性

**用户命令**（`~/.claude/commands/` 或 `~/.claude/skills/`）：
- 不通过版本控制共享的个人命令
- 用于个人工作流

## 5.5 技能 — `.claude/skills/`

技能是通过 SKILL.md 前置元数据配置的高级命令：

```yaml
---
context: fork
allowed-tools: ["Read", "Grep", "Glob"]
argument-hint: "要分析的目录路径"
---

分析指定目录中的代码结构。
输出关于依赖关系和架构模式的报告。
```

**前置元数据参数：**

| 参数 | 说明 |
|---|---|
| `context: fork` | 在隔离的子代理中运行技能。详细输出不会污染主会话 |
| `allowed-tools` | 限制可用的工具（安全性——例如，如果未被允许，技能无法删除文件） |
| `argument-hint` | 在不带参数调用时提示输入参数的提示语 |

> **注意（最新文档）：** 在当前的 Claude Code 中，`allowed-tools` 用于预先批准所列工具（技能运行期间不弹出权限提示），并不会移除其他工具；要禁用工具，请使用 `disallowed-tools` 或设置中的 deny 规则（5.11）。`argument-hint` 是自动补全中显示的提示，例如 `[directory]`。

**何时使用技能与 CLAUDE.md：**
- **技能** — 按需调用以完成特定任务（审查、分析、生成）
- **CLAUDE.md** — 始终加载的通用标准和约定

**个人技能（`~/.claude/skills/`）：**
- 以不同名称创建个人变体，不影响队友

## 5.6 规划模式与直接执行

**规划模式：**
- 模型仅进行调查和规划；不进行更改
- 使用 Read、Grep、Glob 探索代码库
- 生成供用户审批的实施计划
- 安全探索，无副作用

**何时使用规划模式：**
- 大规模更改（数十个文件）
- 存在多种可行方案（微服务：如何定义边界？）
- 架构决策（选择哪个框架？什么结构？）
- 不熟悉的代码库（更改前必须先理解）
- 影响 45 个以上文件的库迁移

**何时使用直接执行：**
- 有明确堆栈跟踪的单文件修复
- 添加一个验证检查
- 已充分理解、无歧义的更改

**组合方法：**
1. 使用规划模式进行调查和设计
2. 用户审批计划
3. 使用直接执行实施已审批的计划

**探索子代理** — 用于探索代码库的专用子代理：
- 将详细输出与主上下文隔离
- 仅返回摘要
- 防止多阶段任务中上下文窗口耗尽

## 5.7 `/compact` 命令

`/compact` 是用于压缩上下文的内置命令：
- 汇总先前的历史记录以释放上下文窗口
- 用于上下文被大量工具输出填满的长时间调查会话
- 风险：精确的数值、日期和具体细节可能在汇总过程中丢失

## 5.8 `/memory` 命令

`/memory` 是用于管理会话间内存的内置命令：
- 列出您在用户和项目范围内的 `CLAUDE.md`、`CLAUDE.local.md` 及其他内存文件；选择其中一个即可在编辑器中打开（尚不存在的文件会被创建）
- 还可以开启或关闭自动内存（auto memory），并打开 Claude 在其中保存的笔记
- 您在这些文件中保存的内容会在每个会话开始时自动加载
- 适用于存储项目约定、用户偏好、常用命令和当前工作上下文
- 无需在每个会话中重复说明相同指令的替代方案

## 5.9 用于 CI/CD 的 Claude Code CLI

**`-p`（或 `--print`）标志：**

```bash
claude -p "Analyze this pull request for security issues"
```

- 非交互式模式：处理提示，打印到标准输出，然后退出
- 不等待用户输入
- 在 CI/CD 管道中运行 Claude 的唯一正确方式

**用于 CI 的结构化输出：**

```bash
claude -p "Review this PR" --output-format json \
  --json-schema '{"type":"object","properties":{"findings":{"type":"array","items":{"type":"string"}}},"required":["findings"]}'
```

- `--output-format json` — 以 JSON 格式输出
- `--json-schema` — 根据模式验证输出
- 结果可被解析以自动发布内联 PR 评论
- 经过验证的 JSON 位于结果的 `structured_output` 字段中

**无人值守运行的限制与提示词：**

```bash
claude -p "Review this PR" --max-turns 5 --max-budget-usd 2 \
  --append-system-prompt "Report only security and correctness issues"
```

- `--max-turns` — 限制代理轮次的数量（仅限 print 模式）
- `--max-budget-usd` — 预估花费达到该金额时停止运行（仅限 print 模式）
- `--system-prompt` 替换整个默认系统提示词；`--append-system-prompt` 在其后追加内容并保留 Claude Code 的内置指令，在 CI 中通常更安全

**`REVIEW.md`** 存放仅用于代码审查的仓库指令：哪些问题要标记，哪些可以跳过。Code Review 从基础分支读取该文件，绝不从拉取请求自身的更改中读取，因此拉取请求无法改写自己的审查规则。通用约定仍放在 CLAUDE.md 中。

**会话上下文隔离：**
生成代码的同一 Claude 会话在审查该代码时通常效果较差（模型保留了其推理上下文，不太可能质疑自己的决策）。使用独立实例进行审查。

**防止重复评论：**
在新提交后重新审查时，将之前的审查结果包含在上下文中，并指示 Claude 仅报告新问题或未解决的问题。

## 5.10 `fork_session` 与会话管理

**`--resume <session-name>`** 恢复命名会话：

```bash
claude --resume investigation-auth-bug
```

- 继续之前保存上下文的对话
- 适用于跨多个会话的长期调查
- 风险：如果自上次会话以来文件已更改，工具结果可能已过时

**`fork_session`** 从共享上下文创建独立分支：

```
代码库调查
         |
    fork_session
    /           \
方法 A：         方法 B：
Redux           Context API
```

- 两个分支继承分支点之前的上下文
- 之后，它们独立分叉
- 适用于比较方法或测试策略
- `fork_session=True` 是 Agent SDK 的选项；在 CLI 中对应的是 `claude --resume investigation-auth-bug --fork-session`

**何时启动新会话而非恢复：**
- 工具结果已过时（文件已更改）
- 已过很长时间，上下文已降级
- 以"以下是我们发现的简短摘要：..."重新开始，比用旧工具数据恢复更可靠

## 5.11 权限规则与钩子

规则应放在哪里，取决于它必须被遵守的严格程度：

| 你需要的 | 放在哪里 | 原因 |
|---|---|---|
| 偏好（"优先使用 pnpm"、"保持函数短小"） | CLAUDE.md | 模型遵循的指导，没有任何机制强制执行 |
| 禁令（"绝不读取 `.env`"、"禁止 `git push`"） | 设置中的权限规则 | Claude Code 在工具运行前进行检查 |
| 每次都必须执行的操作（每次编辑后格式化） | 钩子 | 在每个匹配事件上运行，不受模型决定影响 |

**权限规则**位于 `.claude/settings.json`（与团队共享）、`.claude/settings.local.json`（个人使用，不提交）或 `~/.claude/settings.json`（适用于你的所有项目）：

```json
{
  "permissions": {
    "allow": ["Bash(npm run test *)"],
    "ask": ["Bash(git push *)"],
    "deny": ["Read(./.env)", "Bash(curl *)"]
  }
}
```

- 规则按 deny、ask、allow 的顺序评估，第一个匹配的规则生效
- 范围更窄的 allow 规则无法在宽泛的 deny 规则中开出例外
- 返回 "allow" 的 PreToolUse 钩子也无法绕过匹配的 deny 规则

同一设置文件中的**钩子**会在生命周期事件发生时运行命令：

```json
{
  "hooks": {
    "PostToolUse": [
      {
        "matcher": "Edit|Write",
        "hooks": [{ "type": "command", "command": "./scripts/format-changed.sh" }]
      }
    ]
  }
}
```

- 事件与 Agent SDK 钩子（3.5）相同：`PreToolUse`、`PostToolUse` 等，只是在设置中而非代码中配置
- `PreToolUse` 命令钩子可以通过以退出码 2 退出（其 stderr 会传给 Claude）或输出包含 `"permissionDecision": "deny"` 的 JSON 来阻止调用

---

# 第6章：提示工程——高级技巧

> 文档：[提示工程](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/overview) | [Anthropic Cookbook](https://github.com/anthropics/anthropic-cookbook)

## 6.1 少样本提示

少样本提示是在提示中包含2–4个输入/输出示例，以演示预期行为。

**为什么少样本比文字描述更有效：**
- "更精确"之类的模糊指令可以有多种解读方式
- 示例能明确展示预期格式和决策逻辑
- 模型将模式泛化到新情况（而不仅仅是重复示例）

**少样本示例的类型及使用时机：**

1. **针对模糊场景的示例：**

```
请求："我的订单坏了"
动作：调用 get_customer -> lookup_order -> check status。
理由："坏了"可能指商品损坏；需要订单详情。

请求："帮我找个经理"
动作：立即调用 escalate_to_human。
理由：客户明确要求人工服务。不要尝试自主解决。
```

2. **针对输出格式的示例：**

```
发现示例：
{
  "location": "src/auth/login.ts:42",
  "issue": "用户名参数中存在SQL注入",
  "severity": "critical",
  "suggested_fix": "使用参数化查询"
}
```

3. **区分可接受代码与问题代码的示例：**

```
// 可接受（不标记）：
const items = data.filter(x => x.active);

// 问题（标记）：
const items = data.filter(x => x.active == true); // 使用严格相等 ===
```

4. **从不同文档格式中提取的示例：**

```
带内联引用的文档：
"如研究所示（Smith, 2023），比率为42%。"
-> {"value": "42%", "source": "Smith, 2023", "type": "inline_citation"}

带参考书目引用的文档：
"比率为42%。[1]"
-> {"value": "42%", "source": "reference_1", "type": "bibliography"}
```

5. **非正式计量的示例：**

```
文本："大约两把米"
-> {"amount": "~100g", "original_text": "两把", "precision": "approximate"}

文本："一撮盐"
-> {"amount": "~1g", "original_text": "一撮", "precision": "approximate"}
```

少样本对于提取非正式和非标准计量单位尤其有效，因为这些单位种类繁多，纯粹基于规则的指令难以覆盖。

**提示中的格式规范化规则：**
当使用严格的JSON模式进行结构化输出时，在提示中添加规范化规则：

```
规范化：
- 日期：始终使用ISO 8601（YYYY-MM-DD）；"昨天" -> 计算绝对日期
- 货币：数字金额+货币代码；"五块钱" -> {"amount": 5, "currency": "CNY"}
- 百分比：小数形式；"一半" -> 0.5
```

这可以防止JSON语法有效但值不一致的语义错误。

## 6.2 明确标准与模糊指令

**差（模糊）：**

```
检查代码注释的准确性。
保守一点——只报告高置信度的发现。
```

**好（明确标准）：**

```
仅在以下情况下将注释标记为有问题：
1. 注释描述的行为与实际代码行为相矛盾
2. 注释引用了不存在的函数或变量
3. TODO/FIXME注释所指的bug已在代码中修复

不要标记：
- 仅在风格上过时的注释
- 措辞轻微不准确的注释
- 缺失的注释（这是单独的类别）
```

**用示例定义严重性标准：**

```
严重：用户运行时失败
  示例：处理付款时出现NullPointerException

高：安全漏洞
  示例：SQL注入、XSS、缺少授权检查

中：无即时影响的逻辑bug
  示例：排序错误、差一错误

低：代码质量
  示例：重复代码、小数据量的次优算法
```

## 6.3 提示链

提示链将复杂任务分解为一系列聚焦的步骤：

```
步骤1：分析 auth.ts（仅本地问题）
       -> 输出：auth.ts中的问题列表

步骤2：分析 database.ts（仅本地问题）
       -> 输出：database.ts中的问题列表

步骤3：集成检查（跨文件依赖）
       -> 输出：模块边界处的问题
```

**为什么重要：**
- 避免**注意力稀释**——当模型同时接收太多文件时，可能会遗漏某些文件中的bug，同时对其他文件只进行浅层评论
- 确保每个文件的分析质量一致
- 允许单独分析跨文件交互

**何时使用提示链与动态分解：**
- **提示链** — 可预测、可重复的任务（代码审查、文件迁移）
- **动态分解** — 开放式调查，子任务在执行过程中才变得清晰

## 6.4 "访谈"模式

在实施解决方案之前，Claude提出澄清问题：

```
Claude："在为API实现缓存之前，有几个问题：
1. 您偏好哪种缓存失效策略——TTL还是基于事件？
2. 当缓存不可用时，过时数据是否可以接受？
3. 缓存应该是按用户还是全局的？
4. 预期缓存的数据量是多少？"
```

**何时有用：**
- 陌生领域（金融科技、医疗、法律系统）
- 有非显而易见影响的任务（缓存策略、故障模式）
- 存在多种可行方案，最佳选择取决于上下文

## 6.5 验证与带反馈的重试

当提取的数据验证失败时：

```
步骤1：从文档中提取数据
步骤2：验证（Pydantic、JSON Schema、业务规则）
步骤3：如果有错误——带上下文重试：
  - 原始文档
  - 之前（错误的）提取结果
  - 具体错误："字段'total' = 150，但 sum(line_items) = 145。请重新检查值。"
```

**重试有效的情况：**
- 格式错误（日期格式不正确）
- 结构错误（字段放置位置错误）
- 算术不一致（模型可以重新检查）

**重试无效的情况：**
- 源文档中不存在该信息
- 所需上下文是外部的（数据在另一个未提供的文档中）

**Pydantic作为验证工具：**
Pydantic是一个用于基于模式的数据验证的Python库。对于考试，关键点是：
- **结构验证：** 在从Claude接收JSON后，在代码中检查类型、必填项、枚举约束
- **语义验证：** 自定义验证器强制执行业务逻辑（条目总和等于合计；start_date < end_date）
- **验证-重试循环：** 在Pydantic验证失败时，构建错误消息并带错误上下文重新提示Claude
- **JSON Schema生成：** Pydantic模型可以为`tool_use`生成JSON Schema，提供单一事实来源

## 6.6 自我纠正

检测内部矛盾的模式：

```json
{
  "stated_total": "$150.00",
  "calculated_total": "$145.00",
  "conflict_detected": true,
  "line_items": [
    {"name": "Widget A", "price": 75.00},
    {"name": "Widget B", "price": 70.00}
  ]
}
```

模型同时提取声明值和计算值——如果两者不同，`conflict_detected`允许您处理差异。

---

# 第7章：消息批处理API

> 文档：[消息批处理](https://platform.claude.com/docs/en/build-with-claude/batch-processing)

## 7.1 概述

消息批处理API允许您提交批量请求进行异步处理：

| 属性 | 值 |
|---|---|
| 节省 | 与同步调用相比节省**50%** |
| 处理窗口 | 最长**24小时**（无延迟SLA保证） |
| 批次大小上限 | 每批最多**100,000**个请求或**256 MB**，以先达到者为准 |
| 多轮工具调用 | **不支持**（一个请求=一个响应） |
| 关联 | `custom_id`字段用于关联请求和响应 |

超过批次大小上限的任务必须拆分到多个批次中。

## 7.2 何时使用批处理API与同步API

| 任务 | API | 原因 |
|---|---|---|
| 合并前PR检查 | **同步** | 开发者在等待；24小时不可接受 |
| 隔夜技术债务报告 | **批处理** | 早上需要结果；节省50% |
| 每周安全审计 | **批处理** | 不紧急；节省50% |
| 交互式代码审查 | **同步** | 需要立即响应 |
| 处理10,000个文档 | **批处理** | 批量处理；节省显著 |

## 7.3 使用 `custom_id`

```json
{
  "custom_id": "doc-invoice-2024-001",
  "params": {
    "model": "claude-sonnet-4-6",
    "max_tokens": 1024,
    "messages": [{"role": "user", "content": "从以下内容提取数据：..."}]
  }
}
```

`custom_id` 允许您：
- 将结果关联到原始文档
- 在失败时，仅重新提交失败的文档
- 避免重新处理成功的文档

## 7.4 处理批处理中的失败

1. 提交100个文档的批次
2. 95个成功；5个失败（超出上下文限制）
3. 通过`custom_id`识别失败项
4. 修改策略（例如，将长文档分割成块）
5. 仅重新提交5个失败的文档

## 7.5 SLA规划

如果您需要在30小时内得到结果，而批处理API最长需要24小时：
- 提交窗口：30 - 24 = **6小时**
- 批次必须在截止时间前至少24小时提交
- 对于频繁提交，分割为4小时窗口

---

# 第8章：任务分解策略

## 8.1 固定管道（提示链）

每个步骤都预先定义：

```
文档 -> 元数据提取 -> 数据提取 -> 验证 -> 富化 -> 最终输出
```

**何时使用：**
- 任务结构可预测（评审始终遵循相同模板）
- 所有步骤预先已知
- 需要稳定性和可重复性

## 8.2 动态自适应分解

子任务根据中间结果生成：

```
1. "为遗留代码库添加测试"
2. -> 首先：映射结构（Glob、Grep）
3. -> 发现：3个模块无测试，2个覆盖率不完整
4. -> 优先级：从支付模块开始（高风险）
5. -> 工作中：发现依赖外部API
6. -> 适应：在编写测试前为外部API添加mock
```

**何时使用：**
- 开放式调查任务
- 全部范围事先未知
- 每个步骤依赖前一步骤的结果

## 8.3 多轮代码审查

对于包含10个以上文件的拉取请求：

```
第1轮（逐文件）：分析 auth.ts -> 列出本地问题
第1轮（逐文件）：分析 database.ts -> 列出本地问题
第1轮（逐文件）：分析 routes.ts -> 列出本地问题
...
第2轮（集成）：分析文件间关系
  -> 跨文件问题：类型不一致、循环依赖
```

**为什么对14个文件进行单轮分析效果差：**
- 注意力稀释：对某些文件深度分析，对其他文件浅层分析
- 评论不一致：某个模式在一个文件中被标记，在另一个文件中被批准
- 遗漏bug：由于认知过载，明显错误被跳过

---

# 第9章：升级与人工参与

## 9.1 何时升级到人工

**升级触发条件（明确规则）：**

| 情况 | 动作 |
|---|---|
| 客户明确要求"帮我找个经理" | 立即升级；不要尝试解决 |
| 政策未涵盖该请求 | 升级（例如，政策未规定竞争对手价格匹配） |
| 代理无法取得进展 | 在合理次数尝试后升级 |
| 财务操作超过阈值 | 升级（最好通过钩子而非提示强制执行） |
| 搜索客户时出现多个匹配 | 请求额外标识符；不要猜测 |

**不可靠的触发条件：**

| 不可靠方法 | 失败原因 |
|---|---|
| 情感分析 | 客户情绪与案例复杂度不相关 |
| 模型自评置信度（1–10） | 模型可能自信地犯错；校准效果差 |
| 自动分类器 | 过度工程化；可能需要您没有的训练数据 |

## 9.2 升级模式

**立即升级：**

```
客户："我想和经理谈"
代理：[立即调用 escalate_to_human]
不应该："我可以帮您解决问题，让我..."
```

**尝试解决后升级：**

```
客户："我的冰箱购买两天后坏了"
代理：[检查订单，提供保修更换]
如果客户不满意 -> 升级
```

**细致的升级（承认 → 解决 → 重申时升级）：**

```
客户："太过分了，我对质量非常不满意！"
代理：[承认不满] "我理解您的不满。"
       [提供解决方案] "我可以提供更换或退款。"
客户："不，我要和人说话！"
代理：[客户再次坚持 -> 立即升级]
```

关键原则：先承认情绪，然后提出具体解决方案，只有当客户再次表达想要人工服务时才升级。不要在第一次表达不满时就升级（这与请求经理不同）。

**因政策缺口升级：**

```
客户："竞争对手X的这件商品便宜30%——给我打折"
政策：仅涵盖本网站的价格调整
代理：[升级——政策未涵盖竞争对手价格匹配]
```

## 9.3 结构化交接协议

升级时，代理应向人工传递结构化摘要：

```json
{
  "customer_id": "CUST-12345",
  "customer_name": "张三",
  "issue_summary": "损坏商品的退款请求",
  "order_id": "ORD-67890",
  "root_cause": "商品到货时损坏；已附照片",
  "actions_taken": [
    "通过 get_customer 验证客户",
    "通过 lookup_order 确认订单",
    "提供标准更换——客户坚持要求退款"
  ],
  "refund_amount": "$89.99",
  "recommended_action": "批准全额退款",
  "escalation_reason": "客户要求与经理交谈"
}
```

人工操作员无法访问完整的对话记录——他们只看到这份摘要。因此摘要必须完整且自包含。

## 9.4 置信度校准与人工监督

对于数据提取系统：

1. **字段级置信度评分：** 模型为每个提取字段输出置信度评分
2. **校准：** 使用标记的验证集来调整阈值
3. **路由：**
   - 高置信度+稳定准确率 -> 自动处理
   - 低置信度或来源模糊 -> 人工审查

**分层随机抽样：**
- 即使对于高置信度提取，也要定期审计样本
- 整体97%的准确率可能掩盖某种文档类型40%的错误
- 按文档类型和字段分析准确率，而不仅仅是整体分析

---

# 第10章：多代理系统中的错误处理

## 10.1 错误类别

| 类别 | 示例 | 可重试 | 代理动作 |
|---|---|---|---|
| **瞬态** | 超时、503、网络故障 | 是 | 使用指数退避重试 |
| **验证** | 输入格式无效、缺少必填字段 | 否（修复输入） | 修改请求后重试 |
| **业务** | 违反政策、超过阈值 | 否 | 向用户解释；提出替代方案 |
| **权限** | 拒绝访问 | 否 | 升级 |

## 10.2 错误处理反模式

| 反模式 | 问题 | 正确方法 |
|---|---|---|
| 通用状态"搜索不可用" | 协调代理无法决定如何恢复 | 返回错误类型、查询、部分结果、替代方案 |
| 静默抑制（空结果=成功） | 协调代理认为没有匹配，但实际是失败 | 区分"无结果"与"搜索失败" |
| 单个失败时中止整个工作流 | 丢失所有部分结果 | 继续使用部分结果；注释缺口 |
| 子代理内无限重试 | 延迟和资源浪费 | 本地恢复（1–2次重试），然后传递给协调代理 |

## 10.3 结构化子代理错误

```json
{
  "status": "partial_failure",
  "failure_type": "timeout",
  "attempted_query": "AI对音乐行业的影响2024",
  "partial_results": [
    {"title": "AI音乐生成报告", "url": "...", "relevance": 0.8}
  ],
  "alternative_approaches": [
    "尝试更窄的查询：'AI音乐创作工具'",
    "使用替代数据源"
  ],
  "coverage_impact": "未覆盖：AI对音乐制作的影响"
}
```

这为协调代理提供了决策所需的信息：
- 用修改后的查询重试？
- 使用部分结果？
- 委托给不同的子代理？
- 继续而不包含此部分并注释缺口？

## 10.4 最终综合中的覆盖注释

```markdown
## 报告：AI对创意产业的影响

### 视觉艺术（完整覆盖）
[研究结果]

### 音乐（部分覆盖——搜索代理超时）
[部分结果]
⚠️ 注意：由于搜索代理超时，本节覆盖范围有限。

### 文学（完整覆盖）
[研究结果]
```

---

# 第11章：生产系统中的上下文管理

## 11.1 将关键事实提取到独立块中

与其依赖对话历史（摘要过程中会退化），不如将关键事实提取到结构化块中：

```
=== 案例事实（每次出现新事实时更新）===
客户ID：CUST-12345
订单ID：ORD-67890
订单日期：2025-01-15
订单金额：$89.99
问题：交货时商品损坏
客户要求：全额退款
状态：待经理审批
===
```

无论历史记录如何被摘要，都应在每个提示词中包含此块。

## 11.2 裁剪工具返回结果

如果 `lookup_order` 返回40+个字段，但当前任务只需要其中5个：

```python
# PostToolUse钩子：只保留相关字段
async def trim_order_fields(input_data, tool_use_id, context):
    result = json.loads(input_data["tool_response"])
    keep = ("order_id", "status", "total", "items", "return_eligible")
    trimmed = {k: result[k] for k in keep}
    return {"hookSpecificOutput": {"hookEventName": "PostToolUse",
                                   "updatedToolOutput": json.dumps(trimmed)}}

options = ClaudeAgentOptions(hooks={"PostToolUse": [
    HookMatcher(matcher="mcp__orders__lookup_order", hooks=[trim_order_fields])]})
```

这能节省上下文空间并减少噪音。

## 11.3 位置感知的输入

在编写输入时，应考虑"中间迷失"效应，将关键信息放在适当位置：

```
[关键发现——置于顶部]
发现3个严重漏洞...

[详细结果——置于中间]
=== 文件 auth.ts ===
...
=== 文件 database.ts ===
...

[行动项——置于末尾]
优先级：在合并前修复 auth.ts 中的漏洞。
```

## 11.4 草稿文件

在长时间调查中，代理可以将关键发现写入草稿文件：

```
# investigation-scratchpad.md
## 关键发现
- src/payments/processor.ts 中的 PaymentProcessor 继承自 BaseProcessor
- refund() 在3处被调用：OrderController、AdminPanel、CronJob
- 外部 PaymentGateway API 的速率限制为每分钟100次请求
- 迁移#47 添加了 refund_reason（NOT NULL）——2024-12-01
```

当上下文退化（或在新会话中），代理可以查阅草稿文件，而无需重新运行发现流程。

## 11.5 委托子代理以保护上下文

```
主代理："调查支付模块的依赖关系"
  -> 子代理（探索）：读取15个文件，追踪导入
  -> 返回："支付依赖于 AuthService、OrderModel 和外部 PaymentGateway API"

主代理：在上下文中只保留一行，而非15个文件
```

**独立上下文层：**
在多代理系统中，每个子代理在有限的上下文预算内运行——它只接收完成任务所需的信息。协调者充当独立的上下文层：汇总子代理输出、存储全局状态并分配上下文。这可以防止"上下文泄漏"——即一个代理用与其他代理无关的信息消耗掉整个窗口。

**为子代理设置受限上下文预算：**
- 发送最小化上下文：一个具体任务+必要数据
- 指示子代理返回结构化结果，而非原始数据转储
- 使用子代理 `AgentDefinition` 中的 `tools` 列表（或 `disallowedTools`）限制其工具集——工具越少意味着干扰越少，上下文成本越低

## 11.6 结构化状态持久化（用于崩溃恢复）

每个代理将其状态导出到已知位置：

```jsonc
// agent-state/web-search-agent.json
{
  "status": "completed",
  "queries_executed": ["AI music 2024", "AI music composition"],
  "results_count": 12,
  "key_findings": [...],
  "coverage": ["music composition", "music production"],
  "gaps": ["music distribution", "music licensing"]
}
```

协调者在恢复时加载清单：

```jsonc
// agent-state/manifest.json
{
  "web-search": "completed",
  "doc-analysis": "in_progress",
  "synthesis": "not_started"
}
```

---

# 第12章：保存溯源信息

## 12.1 归因丢失问题

在汇总多个来源的结果时，"声明→来源"的关联可能会丢失：

```
差：" AI音乐市场估值为32亿美元。"（无来源，无年份。）

好：
{
  "claim": "AI音乐市场估值为32亿美元。",
  "source_url": "https://example.com/report",
  "source_name": "2024全球AI音乐报告",
  "publication_date": "2024-06-15",
  "confidence": 0.9
}
```

## 12.2 处理冲突数据

当两个来源提供不同的数值时：

```json
{
  "claim": "AI生成音乐在流媒体平台的占比",
  "values": [
    {
      "value": "12%",
      "source": "Spotify 2024年度报告",
      "date": "2024-03",
      "methodology": "自动分类"
    },
    {
      "value": "8%",
      "source": "音乐行业协会调查",
      "date": "2024-07",
      "methodology": "500家厂牌调查"
    }
  ],
  "conflict_detected": true,
  "possible_explanation": "方法论和时间段不同"
}
```

不要随意选择其中一个数值。保留两者并注明归因，让协调者来做决定。

## 12.3 包含日期以便正确解读

没有日期，时间差异可能被误解为矛盾：

```
差："来源A显示10%，来源B显示15%。存在矛盾。"
好："来源A（2023）显示10%，来源B（2024）显示15%。可能是一年增长了5%。"
```

## 12.4 按内容类型渲染

不要将所有内容强制放入一种格式：
- 财务数据 -> 表格
- 新闻和分析 -> 散文
- 技术发现 -> 结构化列表
- 时间序列 -> 按时间顺序排列

---

# 第13章：Claude Code内置工具

## 13.1 工具选择参考

| 任务 | 工具 | 示例 |
|---|---|---|
| 按名称/模式查找文件 | **Glob** | `**/*.test.tsx`, `src/components/**/*.ts` |
| 在文件内搜索 | **Grep** | 函数名、错误信息、导入 |
| 完整读取文件 | **Read** | 加载文件进行分析 |
| 写入新文件 | **Write** | 从头创建文件 |
| 精确编辑现有文件 | **Edit** | 通过唯一文本匹配替换特定片段 |
| 运行Shell命令 | **Bash** | git、npm、运行测试、构建 |

## 13.2 渐进式调查策略

不要一次性读取所有文件。渐进式建立理解：

```
1. Grep：查找入口点（函数定义、导出）
2. Read：读取找到的文件
3. Grep：查找用法（导入、调用）
4. Read：读取消费者文件
5. 重复直到获得完整图景
```

## 13.3 备用方案：用Read+Write替代Edit

当Edit因文本匹配不唯一而失败时：
1. Read——加载完整文件内容
2. 以编程方式修改内容
3. Write——写入更新后的版本

---

# 第二部分：考试领域注释

---

# 领域1：代理架构与编排（27%）

## 1.1 为自主任务执行设计代理循环

### 关键知识：
- 代理循环生命周期：发送Claude请求，检查 `stop_reason`（`"tool_use"` vs `"end_turn"`），执行工具，返回结果进入下一次迭代
- 工具结果被追加到对话历史中，以便模型决定下一步行动
- 模型驱动的决策（Claude选择下一个工具）vs 硬编码决策树

### 关键技能：
- 流程控制：当 `stop_reason = "tool_use"` 时继续循环，在 `"end_turn"` 时停止
- 在迭代之间将工具结果追加到上下文中
- 需避免的反模式：解析助手文本以判断完成，将任意迭代次数限制作为主要停止机制

## 1.2 编排多代理系统（协调者-子代理）

### 关键知识：
- 中心辐射架构：协调者负责所有代理间通信、错误处理和路由
- 子代理在隔离的上下文中运行——它们不会自动继承协调者的历史记录
- 协调者职责：任务分解、委派、结果汇总、动态选择子代理
- 协调者分解过于狭窄的风险

### 关键技能：
- 在子代理之间分配研究覆盖范围以最小化重复
- 实现迭代细化循环（协调者评估综合结果并重新路由任务）
- 通过协调者路由所有通信以保证可观测性

## 1.3 配置子代理调用、上下文传递和生成

### 关键知识：
- `Task` 工具生成子代理；协调者的 `allowedTools` 必须包含 `"Task"`（在当前的 Claude Code 和 Agent SDK 中为 `"Agent"`）
- 子代理上下文必须在提示词中明确包含；子代理不继承父上下文
- `AgentDefinition` 配置：描述、系统提示词、工具约束
- 通过 `fork_session` 进行会话管理以探索替代方案

### 关键技能：
- 在子代理提示词中包含先前代理的完整输出
- 使用结构化格式在传递上下文时分离数据和元数据
- 通过在协调者的单个轮次中进行多次 `Task` 调用来生成并行子代理
- 用目标和质量标准而非逐步指令来编写协调者提示词

## 1.4 实现带有强制执行和交接模式的多步骤工作流

### 关键知识：
- **程序化强制执行**（钩子、前提条件）和**提示词指导**在工作流排序上的区别
- 当需要确定性保证时（例如，金融操作前的身份验证），仅靠提示词是不够的
- 升级时的结构化交接协议（客户ID、原因、推荐操作）

### 关键技能：
- 在先前步骤完成之前阻止下游调用的程序化前提条件（例如，在 `get_customer` 返回经过验证的ID之前阻止 `process_refund`）
- 将多方面的客户请求分解为独立项
- 升级到人工时产生结构化摘要

## 1.5 用于拦截工具调用和规范化数据的代理SDK钩子

### 关键知识：
- 钩子模式（例如 `PostToolUse`）在模型消费工具结果之前拦截它们
- 拦截出站调用的钩子以强制执行合规规则（例如，阻止超过阈值的退款）
- 钩子提供**确定性保证**，而提示词指令提供**概率性合规**

### 关键技能：
- `PostToolUse` 钩子用于规范化数据格式（Unix时间戳、ISO 8601、数字状态码）
- 拦截钩子以阻止违反策略的操作并重定向到升级
- 当业务规则需要保证合规时，选择钩子而非提示词

## 1.6 复杂工作流的任务分解策略

### 关键知识：
- **固定管道**（提示词链）vs 基于中间结果的**动态自适应分解**
- 提示词链：顺序步骤（分别分析每个文件，然后运行集成检查）
- 根据发现的内容生成子任务的自适应调查计划

### 关键技能：
- 对可预测的多方面审查使用提示词链；对开放式调查使用动态分解
- 将大型代码审查拆分为每文件分析加上独立的跨文件集成检查
- 分解开放式任务：先映射结构，再构建优先计划

## 1.7 会话状态、恢复和分叉

### 关键知识：
- `--resume <session-name>` 用于继续命名会话
- `fork_session` 从共享上下文创建独立的调查分支
- 恢复会话时告知代理文件变更的重要性
- 包含结构化摘要的新会话比恢复过时结果的会话更可靠

### 关键技能：
- 使用 `--resume` 继续命名调查会话
- 使用 `fork_session` 并行比较不同方法
- 在恢复（上下文仍为最新）和开始新会话（结果过时）之间做出选择

---

# 领域2：工具设计与MCP集成（18%）

## 2.1 设计具有清晰描述的工具接口

### 关键知识：
- 工具描述是LLM选择工具的**主要机制**；最简描述会导致选择不可靠
- 包含输入格式、示例查询、边缘情况和适用边界的重要性
- 模糊或重叠的描述会导致路由错误
- 系统提示词的措辞可能与工具产生意外关联

### 关键技能：
- 编写能清楚区分每个工具与类似替代品的描述
- 重命名工具以消除功能重叠（例如，`analyze_content` -> `extract_web_results`）
- 将通用工具拆分为具有清晰输入/输出合约的专用工具

## 2.2 为MCP工具实现结构化错误响应

### 关键知识：
- MCP工具响应中的 `isError` 标志
- **瞬时错误**（超时）、**验证错误**（错误输入）、**业务错误**（策略违规）和**访问/权限错误**之间的区别
- 通用错误（"操作失败"）阻止正确的恢复决策
- 可重试和不可重试错误之间的区别

### 关键技能：
- 返回结构化元数据，如 `errorCategory`（瞬时/验证/权限）、`isRetryable` 和人类可读的消息
- 对业务规则违规使用 `retryable: false`，并提供清晰的面向用户的解释
- 在子代理内对瞬时失败进行本地恢复；仅传播无法解决的错误
- 区分访问失败（重试决策）和有效的空结果（无匹配）

## 2.3 跨代理分配工具并配置 `tool_choice`

### 关键知识：
- 每个代理工具过多（例如18个而非4-5个）**会降低**工具选择的可靠性
- 拥有超出其专业范围工具的代理往往会误用这些工具
- 作用域工具访问：仅角色相关工具加上有限的跨角色实用工具集
- `tool_choice`：`"auto"`、`"any"` 和强制工具选择（`{"type": "tool", "name": "..."}`）

### 关键技能：
- 将每个子代理的工具集限制在其角色相关的范围内
- 用受约束的替代品替换通用工具（例如，`fetch_url` -> `load_document`）
- 使用 `tool_choice: "any"` 保证工具调用而非文本回答
- 强制特定工具以确保执行顺序

## 2.4 将MCP服务器集成到Claude Code和代理工作流中

### 关键知识：
- MCP服务器作用域：项目（`.mcp.json`）用于团队 vs 用户（`~/.claude.json`）用于实验
- `.mcp.json` 中的环境变量替换（例如，`${GITHUB_TOKEN}`）用于密钥管理
- 所有连接的MCP服务器的工具在连接时被发现，同时可用
- MCP资源作为"内容目录"（任务摘要、数据库模式）以减少探索性工具调用

### 关键技能：
- 在项目 `.mcp.json` 中使用基于环境变量的令牌配置共享MCP服务器
- 在 `~/.claude.json` 中保存个人/实验性服务器
- 对标准集成优先使用社区MCP服务器而非自定义服务器

## 2.5 选择和应用内置工具（Read、Write、Edit、Bash、Grep、Glob）

### 关键知识：
- **Grep**：在文件内容中搜索（函数名、错误消息、导入）
- **Glob**：按名称/扩展名模式查找文件
- **Read/Write**：全文件操作；**Edit**：通过唯一文本匹配进行精确修改
- 如果Edit因非唯一匹配而失败，则退回到Read + Write

### 关键技能：
- 使用Grep进行内容搜索，使用Glob按模式进行文件发现
- 渐进式建立理解：Grep入口点，然后Read追踪流程
- 通过包装模块追踪函数用法

---

# 领域3：Claude Code配置与工作流（20%）

## 3.1 配置具有层次结构、作用域和模块化组织的CLAUDE.md

### 关键知识：
- CLAUDE.md层次结构：用户（`~/.claude/CLAUDE.md`）、项目（`.claude/CLAUDE.md` 或根目录 `CLAUDE.md`）和目录级（子目录中的CLAUDE.md）
- 用户级设置仅适用于一个用户，不通过版本控制系统共享
- 引用外部文件的 `@path` 语法（例如，`@./standards/coding-style.md`）用于模块化CLAUDE.md
- 用于主题聚焦规则文件的 `.claude/rules/` 目录，而非单一的CLAUDE.md
- 设置文件中的权限规则（`permissions.allow` / `ask` / `deny`，按 deny → ask → allow 顺序评估）和 Claude Code 钩子（`PreToolUse`、`PostToolUse`）能够强制执行 CLAUDE.md 只能提出请求的内容

### 关键技能：
- 诊断层次结构问题（新团队成员因指令位于用户级而非项目级而遗漏了指令）
- 使用 `@path`（例如，`@./standards/testing.md`）在每个包的CLAUDE.md中有选择地包含标准
- 将大型CLAUDE.md拆分为多个 `.claude/rules/` 文件（testing.md、api-conventions.md、deployment.md）
- 在 CLAUDE.md（偏好）、权限规则（禁令）和钩子（每次都必须执行的操作）之间做出选择

## 3.2 创建和配置自定义斜杠命令与技能

### 关键知识：
- `.claude/commands/` 中的**项目命令**（通过版本控制系统共享）vs `~/.claude/commands/` 中的**用户命令**
- `.claude/skills/` 中的技能，带有 `SKILL.md` 前置内容：`context: fork`、`allowed-tools`、`argument-hint`
- `context: fork` 在隔离的子代理上下文中运行技能，不污染主会话
- 个人技能变体可以以不同名称存储在 `~/.claude/skills/` 中

### 关键技能：
- 在 `.claude/commands/` 中存储项目斜杠命令，以便整个团队都能使用
- 使用 `context: fork` 隔离具有详细输出的技能
- 使用 `allowed-tools` 限制技能可以使用的工具
- 使用 `argument-hint` 提示开发者输入必要参数

## 3.3 使用路径特定规则进行条件约定加载

### 关键知识：
- `.claude/rules/` 文件可以包含YAML前置内容中的 `paths`，以根据glob模式激活规则
- 路径作用域规则**仅**在编辑匹配文件时加载，节省上下文和令牌
- 当约定跨越多个目录时（例如测试），基于glob的路径规则比目录级CLAUDE.md更优

### 关键技能：
- 创建带有 `paths: ["terraform/**/*"]` 的 `.claude/rules/` 文件，仅在处理匹配文件时加载
- 使用glob模式（`**/*.test.tsx`）按文件类型应用约定，不受位置限制
- 当约定跨越代码库时，优先使用路径特定规则而非目录级CLAUDE.md

## 3.4 决定何时使用规划模式vs直接执行

### 关键知识：
- **规划模式**：用于变更量大、有多种可行方案和架构决策的复杂任务
- **直接执行**：用于简单、易于理解的变更（例如，添加单个验证）
- 规划模式可在进行修改前安全探索代码库
- 探索子代理隔离详细的发现输出

### 关键技能：
- 对具有架构影响的任务使用规划模式（微服务、涉及45+文件的迁移）
- 对有清晰堆栈跟踪和单个文件的修复使用直接执行
- 使用探索子代理防止多阶段任务中的上下文窗口耗尽
- 结合两种方法：规划用于发现，执行用于实现

## 3.5 渐进式细化以持续改进

### 关键知识：
- 具体的输入/输出示例是传达期望最有效的方式
- **测试驱动迭代**：先写测试，然后根据失败进行迭代
- "访谈"模式：Claude提问以发现非显而易见的设计考量
- 何时在一条消息中提供所有问题（相互依赖）vs 顺序提供（独立）

### 关键技能：
- 提供2-3个具体的输入/输出示例来阐明转换需求
- 在实现之前构建包含预期行为、边缘情况和性能要求的测试集
- 使用访谈模式发现设计方面（缓存失效、故障模式）
- 为边缘情况提供具体测试用例和样本输入及预期输出

## 3.6 将Claude Code集成到CI/CD管道

### 关键知识：
- 用于自动化管道非交互模式的 `-p`（或 `--print`）标志
- CI中结构化输出的 `--output-format json` 和 `--json-schema`
- CLAUDE.md为CI触发的Claude Code提供项目上下文（测试标准、审查标准）
- **会话上下文隔离**：生成代码的同一会话在审查时比独立实例效果更差
- `--max-turns` 和 `--max-budget-usd` 限定无人值守运行的范围；`--system-prompt` 替换默认提示词，`--append-system-prompt` 在其后追加
- `REVIEW.md`：仅用于代码审查的仓库指令，从基础分支读取

### 关键技能：
- 在CI中使用 `-p` 运行Claude Code以避免挂起在交互式输入上
- 使用 `--output-format json` + `--json-schema` 获取结构化结果（例如，内联PR评论）
- 在新提交后重新运行时包含之前的审查结果（仅报告新问题/未修复问题）
- 在CLAUDE.md中记录测试标准和可用夹具以提高测试生成质量
- 在生成新测试时将现有测试文件包含在上下文中，以避免重复并保持风格一致
- 使用 `--max-turns` 和 `--max-budget-usd` 为 CI 运行设定上限
- 将仅用于审查的规则放入 `REVIEW.md`，通用约定保留在 CLAUDE.md 中

---

# 领域4：提示词工程与结构化输出（20%）

## 4.1 使用显式标准设计提示词以提高准确性

### 关键知识：
- 显式标准比模糊指令更有效（例如，"仅在注释与代码矛盾时标记"vs"检查注释准确性"）
- "更保守一点"这样的通用指导比具体的分类标准效果更差
- 误报对开发者信任的影响：某些类别的高误报率会破坏对准确类别的信任

### 关键技能：
- 定义审查标准：报告什么（错误、安全）vs 忽略什么（次要风格）
- 临时禁用误报率高的类别
- 为每个级别定义带有代码示例的显式严重性标准

## 4.2 使用少样本提示词提高输出一致性

### 关键知识：
- 少样本示例是产生格式一致、可操作输出的最有效方法
- 少样本可以演示处理模糊情况的方式（工具选择、测试覆盖缺口）
- 少样本帮助模型泛化到新模式，而不仅仅是重复默认行为
- 少样本可以减少提取任务中的幻觉

### 关键技能：
- 为模糊场景提供2-4个带有推理说明的针对性示例
- 包含演示输出格式的少样本示例（位置、问题、严重性、建议修复）
- 提供区分可接受代码模式与真实问题的示例
- 提供来自不同结构文档的正确提取示例

## 4.3 使用 `tool_use` 和JSON Schema强制结构化输出

### 关键知识：
- 带有JSON Schema的 `tool_use` 是保证模式合规输出并消除JSON语法错误的最可靠方式
- 使用 `tool_choice: "auto"` 模型可以返回文本；使用 `"any"` 时必须调用工具；强制选择会选择特定工具
- 严格的JSON Schema消除语法错误，但不能防止语义错误（总计不加；值在错误字段中）
- Schema设计：必填vs可选字段；带有"其他"加详情字符串的枚举以实现可扩展性

### 关键技能：
- 使用JSON Schema定义提取工具并从 `tool_use` 结果中解析数据
- 当存在多个Schema时，使用 `tool_choice: "any"` 保证结构化输出
- 强制特定工具调用：`tool_choice: {"type": "tool", "name": "extract_metadata"}`
- 当来源可能不包含信息时，将字段设为可选/可空，以避免伪造值
- 使用枚举值如 `"unclear"` 和 `"other"` 加上详细字段进行可扩展分类

## 4.4 为提取质量实现验证、重试和反馈循环

### 关键知识：
- 带错误反馈的重试：在重试提示词中包含具体的验证错误以指导修正
- 当信息根本不存在于来源中时，重试无效
- 反馈循环设计：追踪触发发现的模式（`detected_pattern`）
- 语义错误（总计不一致）vs 语法错误（由 `tool_use` 解决）

### 关键技能：
- 包含原始文档、不正确提取和具体验证错误的后续提示词
- 识别重试何时无效（所需信息只在外部文档中）
- 在发现中包含 `detected_pattern` 字段以分析误报
- 通过提取 `calculated_total` 和 `stated_total` 来设计自我纠正以检测差异

## 4.5 设计高效的批处理策略

### 关键知识：
- Message Batches API：节省50%，最长24小时处理窗口，无延迟SLA保证
- 批处理适用于非阻塞任务（隔夜报告、审计），不适用于阻塞任务（合并前检查）
- Batch API不支持单个请求中的多轮工具调用
- `custom_id` 字段在批次内关联请求/响应

### 关键技能：
- 对阻塞检查使用同步API；对隔夜/每周工作负载使用Batch API
- 根据SLA需求规划批次提交节奏（例如，对30小时保证使用4小时窗口，含24小时处理）
- 通过重新提交仅失败的文档（由 `custom_id` 标识）来处理失败
- 在大规模处理之前使用样本迭代优化提示词

## 4.6 设计多实例和多轮审查架构

### 关键知识：
- 自我审查的局限性：模型保留其推理上下文，不太可能挑战自己的决策
- 独立审查实例（没有生成上下文）更擅长发现细微问题
- 多轮审查：每文件本地分析加上跨文件集成检查，以避免注意力分散

### 关键技能：
- 使用第二个独立的Claude实例在没有生成上下文的情况下审查变更
- 将多文件审查拆分为每文件检查加上集成检查，用于跨文件数据流分析
- 使用带有自评置信度的验证检查以校准的方式路由审查

---

# 领域5：上下文管理与可靠性（15%）

## 5.1 管理对话上下文以保留关键信息

### 关键知识：
- 渐进式摘要的风险：数字值、百分比和日期在模糊摘要中被压缩
- 中间迷失效应：模型可靠地处理长输入的开头和结尾，但可能错过中间的发现
- 工具输出可能在上下文中积累，与相关性不成比例（需要5个字段时却有40+个字段）
- 在后续API请求中发送完整对话历史的重要性
- 对对话历史和检索结果使用滑动窗口：完整保留最近的轮次，对较早的内容进行摘要或丢弃
- 工具定义同样占用上下文：每个工具的名称、描述和模式都会随每次请求发送

### 关键技能：
- 将事务性事实提取到摘要历史之外的持久化"案例事实"块中
- 将详细的工具输出精简到相关字段
- 在汇总数据的开头放置关键发现，并使用明确的章节标题
- 要求子代理在结构化输出中包含元数据（日期、来源）
- 只为代理提供其任务所需的工具，以节省上下文并改善工具选择

## 5.2 设计有效的升级模式并解决歧义

### 关键知识：
- 适当的升级触发器：明确请求人工干预、策略缺口/例外、无法取得进展
- 立即升级（明确请求）vs 尝试解决（在代理范围内）
- 情感分析和模型置信度自评是案例复杂性的不可靠代理
- 多个客户匹配需要请求额外标识符，而非启发式猜测

### 关键技能：
- 在系统提示词中使用少样本示例明确升级标准
- 立即执行人工干预的明确请求，不进行额外调查
- 当策略对特定请求模糊或未明确时升级
- 当工具结果包含多个匹配时请求额外标识符

## 5.3 在多代理系统中实现错误传播策略

### 关键知识：
- 结构化错误上下文（故障类型、查询、部分结果、替代方案）使协调者能够更智能地恢复
- 区分访问失败（超时需要重试决策）和有效的空结果（无匹配）
- 通用错误状态（"搜索不可用"）对协调者隐藏了有价值的上下文
- 静默抑制或在单个失败时中止整个工作流都是反模式

### 关键技能：
- 返回结构化错误上下文：故障类型、尝试内容、部分结果、可能的替代方案
- 区分访问失败和有效的空结果
- 在子代理内对瞬时失败进行本地恢复；仅传播无法恢复的错误以及部分结果
- 在综合中注释覆盖范围：哪些内容有充分支撑vs哪里存在缺口

## 5.4 在调查大型代码库时高效管理上下文

### 关键知识：
- 长会话中的上下文退化：模型开始产生不稳定的答案，并提及"典型模式"而非具体类
- 草稿文件跨上下文边界保留关键发现
- 委托给子代理可以隔离详细的发现输出
- 结构化状态持久化支持崩溃恢复

### 关键技能：
- 为具体问题生成子代理，同时在主代理中保持高层协调
- 使用草稿文件存储关键发现并在后续引用
- 在生成下一阶段子代理之前总结关键发现
- 在长时间调查中使用 `/compact` 减少上下文使用

## 5.5 设计具有人工监督和置信度校准的工作流

### 关键知识：
- 总体指标（例如，97%总体准确率）可能掩盖特定文档类型或字段上的差性能
- 分层随机抽样测量高置信度提取中的错误率
- 使用标注验证集进行字段级置信度校准
- 在自动化之前按文档类型和字段细分验证准确性

### 关键技能：
- 实现分层随机抽样以检测新的错误模式
- 按文档类型和字段分析准确性以验证稳定性能
- 输出字段级置信度分数并使用标注数据校准审查阈值
- 将低置信度或模糊来源的提取路由到人工审查

## 5.6 在多源综合中保存溯源信息并处理不确定性

### 关键知识：
- 在摘要期间未保留"声明→来源"映射时归因会丢失
- 在聚合期间必须保留结构化映射
- 通过用归因注释冲突来处理冲突统计数据，而非任意选择一个值
- 包含发布/收集日期以避免将时间差异误读为矛盾

### 关键技能：
- 要求子代理输出"声明→来源"映射（URL、文档名称、引用）
- 将报告结构化为将稳定发现与有争议发现分开
- 保留带有注释的冲突值，并传递给协调者进行调解
- 包含发布日期以便正确解读时间顺序
- 按类型渲染内容：财务数据用表格，新闻用散文，技术发现用结构化列表

---

# 实践练习

## 练习1：带升级逻辑的多工具代理

**目标：** 设计一个带有工具集成、结构化错误处理和升级的代理循环。

**步骤：**
1. 定义3-4个带详细描述的MCP工具（包含两个类似工具以测试工具选择）
2. 实现一个检查 `stop_reason`（`"tool_use"` / `"end_turn"`）的代理循环
3. 添加结构化错误响应：`errorCategory`、`isRetryable`、描述
4. 实现一个拦截器钩子，阻止超过阈值的操作并路由到升级
5. 使用多方面请求进行测试

**领域：** 1（代理架构），2（工具和MCP），5（上下文和可靠性）

---

## 练习2：为团队开发配置Claude Code

**目标：** 配置CLAUDE.md、自定义命令、路径特定规则和MCP服务器。

**步骤：**
1. 创建带有通用标准的项目级CLAUDE.md
2. 为不同代码区域创建带YAML前置内容的 `.claude/rules/` 文件（`paths: ["src/api/**/*"]`、`paths: ["**/*.test.*"]`）
3. 在 `.claude/skills/` 下创建带有 `context: fork` 和 `allowed-tools` 的项目技能
4. 在 `.mcp.json` 中配置带有环境变量的MCP服务器 + 在 `~/.claude.json` 中配置个人覆盖
5. 在不同复杂度的任务上测试规划模式vs直接执行

**领域：** 3（Claude Code配置），2（工具和MCP）

---

## 练习3：结构化数据提取管道

**目标：** JSON Schemas、`tool_use` 用于结构化输出、验证/重试循环、批处理。

**步骤：**
1. 定义带JSON Schema的提取工具（必填/可选字段、带"其他"的枚举、可空字段）
2. 构建验证循环：出错时，用文档、错误提取和具体验证错误重试
3. 为不同结构文档添加少样本示例
4. 通过Message Batches API使用批处理：100个文档，通过 `custom_id` 处理失败
5. 路由到人工：字段级置信度分数、文档类型分析

**领域：** 4（提示词工程），5（上下文和可靠性）

---

## 练习4：设计和调试多代理研究管道

**目标：** 子代理编排、上下文传递、错误传播、带来源跟踪的综合。

**步骤：**
1. 一个协调者带2+子代理（`allowedTools` 包含 `"Agent"`，考试指南中称为 `"Task"`；上下文在提示词中明确传递）
2. 通过在单个响应中进行多次 `Task` 调用并行运行子代理
3. 要求结构化子代理输出：声明、引用、来源URL、发布日期
4. 模拟子代理超时：向协调者返回结构化错误上下文，并继续使用部分结果
5. 使用冲突数据测试：保留两个值及归因；分离已确认vs有争议的发现

**领域：** 1（代理架构），2（工具和MCP），5（上下文和可靠性）

---

# 附录：技术和概念

| 技术 | 关键方面 |
|---|---|
| **Claude Agent SDK** | AgentDefinition、代理循环、`stop_reason`、钩子（PostToolUse）、通过Task（现为Agent工具）生成子代理、`allowedTools` |
| **模型上下文协议（MCP）** | MCP服务器、工具、资源、`isError`、工具描述、`.mcp.json`、环境变量 |
| **Claude Code** | CLAUDE.md层次结构、带glob模式的 `.claude/rules/`、`.claude/commands/`、带SKILL.md的 `.claude/skills/`、规划模式、`/compact`、`--resume`、`fork_session`、权限规则、设置中的钩子、`REVIEW.md` |
| **Claude Code CLI** | 非交互模式的 `-p` / `--print`、`--output-format json`、`--json-schema`、`--max-turns`、`--max-budget-usd`、`--system-prompt`、`--append-system-prompt`、`--fork-session` |
| **Claude API** | 带JSON Schema的 `tool_use`、`tool_choice`（"auto"/"any"/强制/"none"）、`stop_reason`、`max_tokens`、系统提示词 |
| **Message Batches API** | 50%节省、最长24小时窗口、`custom_id`、不支持多轮工具调用 |
| **JSON Schema** | 必填vs可选、可空字段、枚举类型、"其他"+详情、严格模式 |
| **Pydantic** | Schema验证、语义错误、验证/重试循环 |
| **内置工具** | Read、Write、Edit、Bash、Grep、Glob——目的和选择标准 |
| **少样本提示词** | 模糊情况的针对性示例、对新模式的泛化 |
| **提示词链** | 顺序分解为聚焦检查 |
| **上下文窗口** | 令牌预算、渐进摘要、"中间迷失"、草稿文件、滑动窗口、工具定义大小 |
| **会话管理** | 恢复、`fork_session`、命名会话、上下文隔离 |
| **置信度校准** | 字段级评分、标注集校准、分层抽样 |

---

# 考试范围外的主题

以下相邻主题**不会**出现在考试中：

- 微调Claude模型或训练自定义模型
- Claude API认证、计费或账户管理
- 特定编程语言或框架中的详细实现（超出工具/Schema配置所需）
- 部署或托管MCP服务器（基础设施、网络、容器编排）
- Claude的内部架构、训练过程或模型权重
- 宪法AI、RLHF或安全训练方法
- 嵌入模型或向量数据库实现细节
- 计算机使用（浏览器自动化、桌面交互）
- 图像分析能力（视觉）
- 流式API或服务器发送事件
- 速率限制、配额或详细的API成本计算
- OAuth、API密钥轮换或认证协议细节
- 云供应商特定配置（AWS、GCP、Azure）
- 性能基准或模型比较指标
- 提示词缓存实现细节（超出了解其存在）
- 令牌计数算法或分词细节

---

# 备考建议

1. **使用Claude Agent SDK构建代理** — 实现包含工具调用、错误处理和会话管理的完整代理循环。练习子代理和明确的上下文传递。

2. **为真实项目配置Claude Code** — 使用CLAUDE.md层次结构、`.claude/rules/` 中的路径特定规则、带 `context: fork` 和 `allowed-tools` 的技能，以及MCP服务器集成。

3. **设计和测试MCP工具** — 编写区分类似工具的描述，返回带类别和重试标志的结构化错误，并针对模糊用户请求进行测试。

4. **构建数据提取管道** — 使用带JSON Schema的 `tool_use`、验证/重试循环、可选/可空字段，以及通过Message Batches API进行批处理。

5. **练习提示词工程** — 为模糊场景添加少样本示例、明确的审查标准，以及大型代码审查的多轮架构。

6. **研究上下文管理模式** — 从详细输出中提取事实、使用草稿文件，以及将发现委托给子代理以处理上下文限制。

7. **理解升级和人在环中** — 何时升级（策略缺口、用户明确请求、无法取得进展）以及基于置信度的路由工作流。

8. **在真正考试前参加模拟考试** — 它使用相同的场景和格式。

---

<!-- claude-guides-cta -->
> **在线练习：** 在 [claude-guides.com](https://claude-guides.com/zh/?utm_source=github&utm_medium=study_guide&utm_campaign=guide_zh) 免费练习全部五门 Claude 认证考试的题目和限时模拟考试
