# Claude 認證架構師 — 基礎認證

## 學習指南(依據官方考試指南)

<!-- claude-guides-cta -->
> **線上練習：** 在 [claude-guides.com](https://claude-guides.com/zh-tw/?utm_source=github&utm_medium=study_guide&utm_campaign=guide_zh-tw) 免費練習全部五項 Claude 認證考試的題目與限時模擬考試

---

## 簡介

**Claude 認證架構師 — 基礎認證**確認專家在實作真實世界中以 Claude 為基礎的解決方案時,能做出妥善的權衡取捨決策。本考試評量對 Claude Code、Claude Agent SDK、Claude API 以及模型上下文協定(MCP)的基礎知識——這些是以 Claude 建構正式環境應用程式的核心技術。

考題以實際的產業情境為基礎:為客戶支援建構代理式系統、設計多代理研究管線、將 Claude Code 整合至 CI/CD、打造開發者生產力工具,以及從非結構化文件中擷取結構化資料。

---

## 目標應試者

理想的應試者是以 Claude 設計並交付正式環境應用程式的**解決方案架構師**。你應具備至少 6 個月以下領域的實作經驗:

- **Claude Agent SDK** — 多代理編排、委派給子代理、工具整合、生命週期 Hooks
- **Claude Code** — CLAUDE.md、MCP 伺服器、Agent Skills、規劃模式
- **模型上下文協定(MCP)** — 用於後端整合的工具與資源
- **提示工程** — JSON 結構描述、少樣本範例、資料擷取範本
- **上下文視窗** — 處理長文件、多代理上下文傳遞
- **CI/CD 管線** — 自動化程式碼審查、測試產生
- **升級與可靠性** — 錯誤處理、人在迴路(human-in-the-loop)

---

## 考試形式

| 參數 | 數值 |
|---|---|
| 題型 | 單選題(四選一) |
| 計分 | 100–1000 級距,及格分數 **720** |
| 猜題扣分 | 無(每一題都要作答!) |
| 情境 | 6 個可能情境中選出 4 個(隨機選取) |

---

## 考試內容:5 個涵蓋領域

| 涵蓋領域 | 權重 |
|---|---|
| 1. 代理架構與編排 | **27%** |
| 2. 工具設計與 MCP 整合 | **18%** |
| 3. Claude Code 設定與工作流程 | **20%** |
| 4. 提示工程與結構化輸出 | **20%** |
| 5. 上下文管理與可靠性 | **15%** |

---

## 考試情境

### 情境 1:客戶支援代理
你使用 Claude Agent SDK 建構一個代理,處理退貨、帳務爭議與帳戶問題。該代理使用 MCP 工具(`get_customer`、`lookup_order`、`process_refund`、`escalate_to_human`)。目標是達到 80% 以上的首次接觸解決率,並在適當時機升級。

### 情境 2:使用 Claude Code 產生程式碼
你使用 Claude Code 加速開發:程式碼產生、重構、除錯、文件撰寫。你需要將它與自訂斜線命令及 CLAUDE.md 設定整合,並了解何時使用規劃模式。

### 情境 3:多代理研究系統
一個協調者代理將任務委派給專門的子代理:網路研究、文件分析、綜整,以及報告產生。該系統必須產出附帶引用的完整報告。

### 情境 4:開發者生產力工具
該代理協助工程師探索不熟悉的程式碼庫、產生樣板程式碼,以及自動化例行任務。會使用內建工具(Read、Write、Bash、Grep、Glob)與 MCP 伺服器。

### 情境 5:用於持續整合的 Claude Code
將 Claude Code 整合至 CI/CD 管線,以進行自動化程式碼審查、測試產生與 pull request 回饋。提示必須經過設計以盡量減少誤報。

### 情境 6:結構化資料擷取
該系統從非結構化文件中擷取資訊,以 JSON 結構描述驗證輸出,並維持高準確度。它必須正確處理邊界案例。

---

# 官方文件

| 資源 | URL |
|---|---|
| **Claude API — Messages** | https://platform.claude.com/docs/en/api/messages |
| **Claude API — Tool Use** | https://platform.claude.com/docs/en/agents-and-tools/tool-use/overview |
| **Claude API — Message Batches** | https://platform.claude.com/docs/en/build-with-claude/batch-processing |
| **Claude Agent SDK — Overview** | https://code.claude.com/docs/en/agent-sdk/overview |
| **Claude Agent SDK — Hooks** | https://code.claude.com/docs/en/agent-sdk/hooks |
| **Claude Agent SDK — Subagents** | https://code.claude.com/docs/en/agent-sdk/subagents |
| **Claude Agent SDK — Sessions** | https://code.claude.com/docs/en/agent-sdk/sessions |
| **Model Context Protocol (MCP)** | https://modelcontextprotocol.io/ |
| **MCP — Tools** | https://modelcontextprotocol.io/specification/2026-07-28/server/tools |
| **MCP — Resources** | https://modelcontextprotocol.io/specification/2026-07-28/server/resources |
| **MCP — Servers** | https://modelcontextprotocol.io/docs/learn/server-concepts |
| **Claude Code — Documentation** | https://code.claude.com/docs/en/overview |
| **Claude Code — CLAUDE.md and Memory** | https://code.claude.com/docs/en/memory |
| **Claude Code — Skills (incl. slash commands)** | https://code.claude.com/docs/en/skills |
| **Claude Code — Hooks** | https://code.claude.com/docs/en/hooks |
| **Claude Code — Sub-agents** | https://code.claude.com/docs/en/sub-agents |
| **Claude Code — MCP Integration** | https://code.claude.com/docs/en/mcp |
| **Claude Code — GitHub Actions CI/CD** | https://code.claude.com/docs/en/github-actions |
| **Claude Code — GitLab CI/CD** | https://code.claude.com/docs/en/gitlab-ci-cd |
| **Claude Code — Headless (non-interactive mode)** | https://code.claude.com/docs/en/headless |
| **Prompt Engineering Guide** | https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/overview |
| **Extended Thinking** | https://platform.claude.com/docs/en/build-with-claude/extended-thinking |
| **Anthropic Cookbook (code examples)** | https://github.com/anthropics/anthropic-cookbook |

---

# 第一部分:理論基礎

本部分涵蓋你成功通過考試所需的所有理論。教材是依技術與概念來組織,而非依考試涵蓋領域編排——這有助於你對每個主題建立更深入的理解。

---

# 第 1 章:Claude API — 模型互動基礎

> 文件:[Messages API](https://platform.claude.com/docs/en/api/messages) | [Prompt Engineering](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/overview)

## 1.1 API 請求結構

Claude API 遵循請求—回應模型。每個送往 Claude Messages API 的請求都包含:

```json
{
  "model": "claude-sonnet-4-6",
  "max_tokens": 1024,
  "system": "You are a helpful assistant.",
  "messages": [
    {"role": "user", "content": "Hi!"},
    {"role": "assistant", "content": "Hello!"},
    {"role": "user", "content": "How are you?"}
  ],
  "tools": [...],
  "tool_choice": {"type": "auto"}
}
```

**主要欄位:**
- `model` — 模型選擇(`claude-opus-5-6`、`claude-sonnet-5-6`、`claude-haiku-5-5`)
- `max_tokens` — 回應中的最大 token 數
- `system` — 系統提示(定義模型行為)
- `messages` — 對話歷史(**你必須送出完整的歷史**以維持連貫性)
- `tools` — 可用工具的定義
- `tool_choice` — 工具選擇策略

## 1.2 訊息角色

`messages` 陣列使用兩種對話角色,再加上一種指示性角色:
- `user` — 使用者訊息,包括工具結果(以 `user` 角色訊息中的 `tool_result` 內容區塊形式送出,而不是獨立的 `tool` 角色)
- `assistant` — 模型回應(送出歷史時會包含),包括工具使用請求(`tool_use` 內容區塊)
- `system` — 可以透過頂層的 `system` 欄位設定(從第一輪就生效),也可以在 `messages` 中以 `{"role": "system", ...}` 內嵌方式加入(從該點起生效,須遵守特定的放置規則 — 見下文)

工具結果不是以 `"tool"` 角色的訊息送出。它們是以 `user` 角色的訊息送出,其內容包含一個 `tool_result` 內容區塊:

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

`system` 也可以直接以角色的形式出現在 `messages` 陣列中,而不僅僅是透過頂層的 `system` 參數。這是為了在不使頂層 `system` 欄位的快取前綴失效的情況下,在對話中途加入指示。它有特定的放置規則:
- 必須緊接在一個 `user` 輪次(包括含有 `tool_result` 區塊的輪次)之後,或緊接在以伺服器端工具使用結尾的 `assistant` 輪次之後。
- 必須位於某個 `assistant` 輪次之前,或作為陣列的最後一個元素。
- 不能位於 `tool_use` 區塊與其對應的 `tool_result` 之間 — 這樣做會傳回 400 錯誤。
- 較晚出現的 `system` 訊息(包括對話中途插入的)在後續輪次中,優先於較早的訊息以及頂層的 `system` 欄位。

**至關重要:**每個 API 請求你都必須送出**完整的對話歷史**。模型不會在請求之間保留狀態——每次呼叫都是獨立的。

## 1.3 回應中的 `stop_reason` 欄位

Claude API 的回應包含 `stop_reason`,用以表示模型為何停止生成:

| 值 | 說明 | 動作 |
|---|---|---|
| `"end_turn"` | 模型已完成其回應 | 將結果呈現給使用者 |
| `"tool_use"` | 模型想要呼叫工具 | 執行該工具並回傳結果 |
| `"max_tokens"` | 已達 token 上限 | 回應被截斷;你可能需要提高上限 |
| `"stop_sequence"` | 遇到停止序列 | 依你的應用程式邏輯處理 |
| `"pause_turn"` | 長時間執行的伺服器工具暫停了這一輪 | 將回應原樣送回,讓 Claude 繼續 |
| `"refusal"` | 安全分類器拒絕了請求 | 不要以相同輸入重試;檢查 `stop_details` |
| `"model_context_window_exceeded"` | 上下文視窗已滿 | 精簡或摘要上下文,然後繼續 |

對代理式系統而言,`"tool_use"` 和 `"end_turn"` 最為重要——它們控制著代理迴圈。

## 1.4 系統提示

系統提示是一種特殊指令,用以定義上下文與行為規則。它:
- 不屬於 `messages` 陣列;它會在 `system` 欄位中單獨傳遞
- 優先於使用者訊息
- 載入一次後便在整段對話中持續套用
- 用來定義角色、限制條件與輸出格式

**考試重點:**系統提示的措辭可能會造成非預期的工具關聯。例如,像「務必驗證客戶」這樣的指令,可能會導致模型過度使用 `get_customer`,即使在不必要的情況下也是如此。

## 1.5 上下文視窗

上下文視窗是指模型一次能處理的文字總量(以 token 計)。它包含:
- 系統提示
- 完整的訊息歷史
- 工具定義
- 工具結果

**上下文視窗的主要問題:**

1. **迷失在中間效應:**模型能可靠地處理長輸入開頭與結尾的資訊,但可能會漏掉中間的細節。緩解方式:將關鍵資訊放在靠近開頭或結尾處。

2. **工具結果的累積:**每次工具呼叫都會把輸出加進上下文。如果一個工具回傳 40 個以上的欄位,但只有 5 個有用,那麼大部分的上下文都被浪費了。

3. **漸進式摘要:**在壓縮歷史時,數值、百分比與日期往往會遺失並變得模糊(「大約」、「差不多」、「幾個」)。

---

# 第 2 章:工具與 `tool_use`

> 文件:[Tool Use](https://platform.claude.com/docs/en/agents-and-tools/tool-use/overview)

## 2.1 什麼是 `tool_use`

`tool_use` 是一種讓 Claude 能呼叫外部函式的機制。模型不會直接執行程式碼——它會生成一個結構化的工具呼叫請求;由你的程式碼執行它並回傳結果。

## 2.2 工具定義

每個工具都使用 JSON 結構描述來定義:

```json
{
  "name": "get_customer",
  "description": "Finds a customer by email or ID. Returns the customer profile, including name, email, order history, and account status. Use this tool BEFORE lookup_order to verify the customer's identity. Accepts an email (format: user@domain.com) or a numeric customer_id.",
  "input_schema": {
    "type": "object",
    "properties": {
      "email": {"type": "string", "description": "Customer email"},
      "customer_id": {"type": "integer", "description": "Numeric customer ID"}
    },
    "required": []
  }
}
```

**工具描述至關重要的面向:**

1. **描述是主要的選擇機制。** LLM 會根據工具的描述來選擇工具。過於精簡的描述(「Retrieves customer information」)會在工具功能重疊時導致錯誤。

2. **描述中應包含:**
   - 工具的功能與回傳內容
   - 輸入格式與範例值
   - 邊界案例與限制
   - 何時應使用此工具,而非類似的替代工具

3. **避免**在不同工具之間使用相同或重疊的描述。如果 `analyze_content` 與 `analyze_document` 的描述幾乎相同,模型會將兩者混淆。

4. **內建工具 vs MCP 工具:** 代理可能會偏好使用內建工具(Read、Grep),而非功能類似的 MCP 工具。為了避免這種情況,請強化 MCP 工具的描述——突顯內建工具無法提供的具體優勢、獨特資料或上下文。

## 2.3 `tool_choice` 參數

`tool_choice` 控制模型如何選擇工具:

| 值 | 行為 | 何時使用 |
|---|---|---|
| `{"type": "auto"}` | 模型自行決定要呼叫工具或以文字回答 | 多數情況的預設值 |
| `{"type": "any"}` | 模型**必須**呼叫某個工具 | 當你需要保證取得結構化輸出時 |
| `{"type": "tool", "name": "extract_metadata"}` | 模型**必須**呼叫特定工具 | 當你需要強制的第一步 / 執行順序時 |

**重要情境:**
- `tool_choice: "any"` + 多個擷取工具 → 模型會挑選最合適的一個,但你仍會取得結構化輸出
- 強制選擇 → 當你必須保證特定的第一個動作時(例如,在豐富化之前先執行 `extract_metadata`)
- `{"type": "none"}` → 工具仍維持定義,但模型以文字回答

> **注意(最新文件):**考試考的是上述的 `auto`、`any` 與強制選擇。在最新的模型(Claude Opus 5.6/5.5、Sonnet 5.6/5.5、Fable 5.2/5.1)上,API 會以 400 錯誤拒絕 `any` 與強制 `tool`;在這些模型上,要保證結構化輸出,請使用 `strict: true` 工具或 `output_config.format`。

## 2.4 用於結構化輸出的 JSON 結構描述

搭配 JSON 結構描述使用 `tool_use` 是從 Claude 取得結構化輸出**最可靠**的方式。在工具上設定 `strict: true`(或透過 `output_config.format` 使用 JSON 輸出)時,它能:
- 保證語法上有效的 JSON(沒有缺漏的大括號,沒有多餘的逗號)
- 強制套用所需的結構(必填欄位都存在)
- **不**保證語意正確性(值仍可能有誤)

**結構描述設計——關鍵原則:**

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
      "description": "Details if category = 'other' or 'unclear'"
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
      "description": "Null if the information was not found in the source"
    }
  },
  "additionalProperties": false,
  "required": ["category", "severity"]
}
```

**結構描述設計規則:**
1. **必填 vs 選填:** 只有在資訊永遠都會有的情況下,才將欄位標記為必填。必填欄位會在資料缺失時,促使模型捏造值。
2. **可為 null 的欄位:** 對於可能不存在的資訊,使用 `"type": ["string", "null"]`。模型可以回傳 `null`,而不會產生幻覺。
3. **含 `"other"` 的列舉:** 加入 `"other"` + 一個詳細說明字串,以避免遺失落在你預先定義類別之外的資料。
4. **列舉值 `"unclear"`:** 用於模型無法有信心挑選類別的情況——誠實的 `"unclear"` 勝過錯誤的類別。

## 2.5 語法錯誤 vs 語意錯誤

| 錯誤類型 | 範例 | 緩解方式 |
|---|---|---|
| **語法** | 無效的 JSON、錯誤的欄位型別 | 搭配 JSON 結構描述使用 `tool_use`(可消除) |
| **語意** | 總計加不起來、值放錯欄位、幻覺 | 驗證檢查、帶回饋的重試、自我修正 |

---

# 第 3 章:Claude Agent SDK — 建構代理式系統

> 文件:[Agent SDK](https://code.claude.com/docs/en/agent-sdk/overview) | [Hooks](https://code.claude.com/docs/en/agent-sdk/hooks) | [Subagents](https://code.claude.com/docs/en/agent-sdk/subagents) | [Sessions](https://code.claude.com/docs/en/agent-sdk/sessions)

## 3.1 什麼是代理迴圈

代理迴圈是自主執行任務的核心模式。模型不只是回答問題,而是執行一連串動作:

```
1. 帶著工具向 Claude 發送請求
2. 接收回應
3. 檢查 stop_reason:
   - "tool_use" -> 執行工具,將結果附加到歷史紀錄,回到步驟 1
   - "end_turn" -> 任務完成,將結果顯示給使用者
4. 重複直到完成
```

**這是一種模型驅動的做法:** Claude 會依據上下文與先前的工具結果,決定接下來要呼叫哪個工具。這與動作順序固定的硬編碼決策樹不同。

**反模式(應避免):**
- 解析助理文字以偵測是否完成(「Task completed」)
- 將任意的迭代上限(例如 `max_iterations=5`)當作主要的停止條件
- 檢查助理是否產生文字內容,以此作為完成訊號

**正確做法:**唯一可靠的完成訊號是 `stop_reason == "end_turn"`。

## 3.2 `AgentDefinition` 設定

`AgentDefinition` 是 Claude Agent SDK 中的代理設定物件:

```python
customer_support_agent = AgentDefinition(
    description="Handles customer requests for returns and order issues",
    prompt="You are a customer support agent...",
    tools=["mcp__support__get_customer", "mcp__support__lookup_order",
           "mcp__support__process_refund", "mcp__support__escalate_to_human"],
)
options = ClaudeAgentOptions(agents={"customer_support": customer_support_agent})
```

**關鍵參數:**
- `description` — 代理的識別與描述
- `prompt` — 含指令的系統提示
- `tools` — 允許使用的工具清單(最小權限原則)

## 3.3 中心輻射式:協調者與子代理

多代理架構通常建構為中心輻射式拓撲:

```
         Coordinator
        /     |      \
   Subagent1  Subagent2  Subagent3
    (search)   (analysis)   (synthesis)
```

**協調者負責:**
- 將任務分解為子任務
- 決定需要哪些子代理(動態選擇)
- 將工作委派給子代理
- 彙整並驗證結果
- 處理錯誤與重試
- 將結果傳達給使用者

**關鍵原則:子代理擁有隔離的上下文。**
- 子代理**不會**自動繼承協調者的對話歷史紀錄
- 所有必要的上下文都必須在子代理提示中**明確傳遞**
- 子代理不會在多次呼叫之間共享記憶
- 所有溝通都透過協調者流動(以利可觀測性與錯誤控制)

## 3.4 用於生成子代理的 `Task` 工具

子代理透過 `Task` 工具生成:

> **注意(最新文件):**Claude Code v2.1.63 已將此工具更名為 `Agent`,Agent SDK 也使用 `Agent`。考試指南仍稱它為 `Task`,因此考試中會看到這個名稱。

```python
# 協調者的 allowedTools 必須包含 "Agent" ("Task" in the exam guide and before Claude Code v2.1.63)
options = ClaudeAgentOptions(
    allowed_tools=["Agent", "mcp__support__get_customer"],
    agents={"customer_support": customer_support_agent},
)
```

**明確的上下文傳遞是必要的:**

```
# 不好:子代理沒有任何上下文
Task: "分析這份文件"

# 好:提示中包含完整上下文
Task: "分析以下文件。
文件:[完整文件文字]
先前的搜尋結果:[網路搜尋結果]
輸出格式要求:[schema]"
```

**平行生成:**協調者可以在單一回應中呼叫多個 `Task`——這些子代理會平行執行:

```
# 一次協調者回應包含:
Task 1: "搜尋關於 X 的文章"
Task 2: "分析文件 Y"
Task 3: "搜尋關於 Z 的文章"
# 三者同時執行
```

## 3.5 Agent SDK 中的 Hooks

Hooks 允許在代理生命週期的特定節點進行攔截與轉換。

**PostToolUse** 會在工具結果提供給模型之前攔截它:

```python
# 範例:將來自不同 MCP 工具的日期格式正規化
async def normalize_dates(input_data, tool_use_id, context):
    # 將 Unix 時間戳記轉換 -> ISO 8601
    # 將 "Mar 5, 2025" 轉換 -> "2025-03-05"
    normalized = normalize(input_data["tool_response"])
    return {"hookSpecificOutput": {"hookEventName": "PostToolUse",
                                   "updatedToolOutput": normalized}}

options = ClaudeAgentOptions(hooks={"PostToolUse": [
    HookMatcher(matcher="^mcp__", hooks=[normalize_dates])]})
```

**對外呼叫攔截 Hook** 會阻擋違反政策的動作:

```python
# 範例:阻擋超過 $500 的退款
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

**關鍵差異:Hooks 與提示指令**

| 屬性 | Hooks | 提示指令 |
|---|---|---|
| 保證 | **確定性**(100%) | **機率性**(>90%,並非 100%) |
| 何時使用 | 關鍵業務規則、財務操作、合規 | 一般偏好、建議、格式設定 |
| 範例 | 阻擋退款 > $500 | 「在升級前先嘗試解決」 |

**規則:** 當失敗會造成財務、法律或安全後果時——使用 Hooks,而非提示。

# 第 4 章:模型上下文協定(MCP)

> 文件:[MCP](https://modelcontextprotocol.io/) | [Tools](https://modelcontextprotocol.io/specification/2026-07-28/server/tools) | [Resources](https://modelcontextprotocol.io/specification/2026-07-28/server/resources) | [Servers](https://modelcontextprotocol.io/docs/learn/server-concepts)

## 4.1 什麼是 MCP

模型上下文協定(MCP)是一種用於將外部系統連接至 Claude 的開放協定。MCP 定義了三種主要的資源類型:

1. **Tools** — 代理可以呼叫以執行動作的函式(CRUD 操作、API 呼叫、命令執行)
2. **Resources** — 代理可以讀取以作為上下文的資料(文件、資料庫結構描述、內容目錄)
3. **Prompts** — 用於常見任務的預先定義提示範本

## 4.2 MCP 伺服器

MCP 伺服器是一個實作 MCP 協定並提供工具/資源的程序。當你連接至 MCP 伺服器時:
- 所有工具都會自動被探索
- 來自所有已連接伺服器的工具會一次全部可用
- 工具描述決定了模型將如何使用它們

## 4.3 設定 MCP 伺服器

**專案設定(`.mcp.json`)** — 供團隊使用:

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

**重點:**
- `.mcp.json` 儲存於專案根目錄,並由版本控制管理
- 環境變數(`${GITHUB_TOKEN}`)用於存放機密——token 本身不會被提交
- Atlassian 伺服器(Jira、Confluence)不需要在檔案中放 token——每個人透過 `/mcp` 以 OAuth 登入
- 對所有專案貢獻者皆可用

**使用者設定(`~/.claude.json`)** — 供個人/實驗性伺服器使用:
- 儲存於使用者的家目錄
- 不透過版本控制共用
- 適合個人實驗與測試

**選擇伺服器:**
- 對於標準整合(Jira、GitHub、Slack),優先採用現有的社群 MCP 伺服器
- 只有針對獨特、團隊專屬的工作流程才自行建置伺服器

## 4.4 MCP 中的 `isError` 旗標

當 MCP 工具遇到錯誤時,它會在回應中使用 `isError: true`。這會向代理發出該呼叫失敗的訊號。

**結構化錯誤(良好):**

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

**通用錯誤(反模式):**

```json
{
  "isError": true,
  "content": [{"type": "text", "text": "Operation failed"}]
}
```

通用錯誤無法為代理的決策提供任何資訊——它應該重試、變更查詢,還是升級?

## 4.5 MCP 資源

資源是代理可以請求的資料,用來取得上下文而不必採取行動:

- 內容目錄(例如所有專案任務的清單、階層式導覽)
- 資料庫結構描述(理解資料結構)
- 文件(API 參考、內部指南)
- 議題／任務摘要

**資源的優勢:** 代理不需要透過探索性的工具呼叫就能理解有哪些資料存在。資源提供了一份即時的「地圖」。

---

# 第 5 章:Claude Code — 設定與工作流程

> 文件:[Claude Code](https://code.claude.com/docs/en/overview) | [Memory / CLAUDE.md](https://code.claude.com/docs/en/memory) | [Skills](https://code.claude.com/docs/en/skills) | [MCP](https://code.claude.com/docs/en/mcp) | [Hooks](https://code.claude.com/docs/en/hooks) | [Sub-agents](https://code.claude.com/docs/en/sub-agents) | [GitHub Actions](https://code.claude.com/docs/en/github-actions) | [Headless](https://code.claude.com/docs/en/headless)

## 5.1 CLAUDE.md 階層

CLAUDE.md 是 Claude Code 的指令檔。它具有三層階層:

```
1. User-level: ~/.claude/CLAUDE.md
   - 僅套用於該使用者
   - 不透過 VCS 共享
   - 個人偏好與工作風格

2. Project-level: .claude/CLAUDE.md 或根目錄的 CLAUDE.md
   - 套用於所有專案貢獻者
   - 透過 VCS 管理
   - 程式碼規範、測試規範、架構決策

3. Directory-level: 子目錄中的 CLAUDE.md
   - 在處理該目錄中的檔案時套用
   - 該部分程式碼庫特有的慣例
```

**常見錯誤:** 新進團隊成員沒有收到專案指令,因為這些指令被放在 `~/.claude/CLAUDE.md`(user-level)而非 `.claude/CLAUDE.md`(project-level)。

## 5.2 `@path` 語法(檔案匯入)

CLAUDE.md 可以使用 `@path` 參照外部檔案,使設定模組化:

```markdown
# Project CLAUDE.md

Coding standards are described in @./standards/coding-style.md
Test requirements are in @./standards/testing-requirements.md
Project overview is in @README.md and dependencies are in @package.json
```

**`@path` 的規則:**
- 在檔案路徑前緊接著使用 `@`(沒有空格)
- 支援相對路徑與絕對路徑
- 相對路徑會相對於包含該匯入的檔案來解析
- 被匯入的檔案還可以再匯入其他檔案,最多深入四層

這可以避免重複,並讓每個套件只包含相關的規範。

## 5.3 `.claude/rules/` 目錄

`.claude/rules/` 是單一龐大 CLAUDE.md 的替代方案,用於依主題組織規則:

```
.claude/rules/
  testing.md          -- 測試慣例
  api-conventions.md  -- API 慣例
  deployment.md       -- 部署規則
  react-patterns.md   -- React 模式
```

**關鍵特性:使用 `paths` 的 YAML frontmatter 進行條件式載入:**

```yaml
---
paths: ["src/api/**/*"]
---

For API files, use async/await with explicit error handling.
Each endpoint must return a standard response wrapper.
```

```yaml
---
paths: ["**/*.test.tsx", "**/*.test.ts"]
---

Tests must use describe/it blocks.
Use data factories instead of hardcoding.
Do not mock the database—use a test database.
```

**運作方式:**
- 只有在 Claude 讀取、寫入或編輯符合 `paths` 模式的檔案時,規則才會被載入
- 這可以節省上下文與 tokens——不相關的規則不會被載入
- Glob 模式讓你能依檔案類型套用慣例,而不受位置影響(對於散落在程式碼庫各處的測試而言相當理想)

**何時使用搭配 `paths` 的 `.claude/rules/`,而非 directory-level CLAUDE.md:**
- 搭配 `paths` 的 `.claude/rules/` — 當慣例適用於散布在許多目錄中的檔案時(測試、遷移)
- Directory-level CLAUDE.md — 當慣例與特定目錄綁定,且其他地方不需要時

## 5.4 自訂斜線命令與技能

> **注意:**在目前的 Claude Code 版本中,自訂命令(`.claude/commands/`)已與技能(`.claude/skills/`)整合。兩種格式都會建立 `/name` 命令。考試指南所引用的是 `.claude/commands/`——該格式仍受支援。

斜線命令是可重複使用的提示範本,透過 `/name` 來叫用:

**`.claude/commands/` 格式(舊版,仍受支援):**

```
.claude/commands/
  review.md        -- /review -- 標準程式碼審查
  test-gen.md      -- /test-gen -- 測試產生
```

**`.claude/skills/` 格式(目前):**

```
.claude/skills/
  review/SKILL.md  -- /review -- 含 frontmatter 設定
  test-gen/SKILL.md
```

**專案命令**(`.claude/commands/` 或 `.claude/skills/`):
- 儲存在 VCS 中,且任何人在複製儲存庫時都能取用
- 確保團隊間工作流程一致

**使用者命令**(`~/.claude/commands/` 或 `~/.claude/skills/`):
- 不透過 VCS 分享的個人命令
- 用於個人的工作流程

## 5.5 技能 — `.claude/skills/`

技能是透過 SKILL.md frontmatter 設定的進階命令:

```yaml
---
context: fork
allowed-tools: ["Read", "Grep", "Glob"]
argument-hint: "要分析的目錄路徑"
---

分析指定目錄中的程式碼結構。
輸出一份關於相依性與架構模式的報告。
```

**Frontmatter 參數:**

| 參數 | 描述 |
|---|---|
| `context: fork` | 在隔離的子代理中執行技能。冗長的輸出不會汙染主工作階段 |
| `allowed-tools` | 限制有哪些工具可用(安全性——例如,若未允許,技能就無法刪除檔案) |
| `argument-hint` | 在未帶參數叫用時,提示要求提供一個引數 |

> **注意(最新文件):**在目前的 Claude Code 中,`allowed-tools` 會預先核准所列的工具(技能執行期間不會出現權限提示),並不會移除其他工具;若要封鎖工具,請使用 `disallowed-tools` 或設定中的 deny 規則(5.11)。`argument-hint` 是顯示在自動完成中的提示,例如 `[directory]`。

**何時使用技能 vs CLAUDE.md:**
- **技能** — 針對特定任務(審查、分析、產生)的按需叫用
- **CLAUDE.md** — 永遠載入的一般標準與慣例

**個人技能(`~/.claude/skills/`):**
- 以不同名稱建立個人變體,如此就不會影響團隊成員

## 5.6 規劃模式 vs 直接執行

**規劃模式:**
- 模型只進行調查與規劃;不會做出變更
- 使用 Read、Grep、Glob 探索程式碼庫
- 產生一份由使用者核准的實作計畫
- 安全探索,不產生副作用

**何時使用規劃模式:**
- 大型變更(數十個檔案)
- 多種看似可行的做法(微服務:該如何定義邊界?)
- 架構決策(用哪個框架?採用什麼結構?)
- 不熟悉的程式碼庫(變更前必須先理解)
- 影響 45 個以上檔案的函式庫遷移

**何時使用直接執行:**
- 具有明確堆疊追蹤的單檔修正
- 新增一項驗證檢查
- 充分理解、不模糊的變更

**結合做法:**
1. 以規劃模式進行調查與設計
2. 使用者核准計畫
3. 以直接執行來實作已核准的計畫

**Explore 子代理** — 用於探索程式碼庫的專用子代理:
- 將冗長的輸出與主上下文隔離
- 只回傳一份摘要
- 防止在多階段任務中耗盡上下文視窗

## 5.7 `/compact` 命令

`/compact` 是用於壓縮上下文的內建命令:
- 摘要先前的歷史記錄,以釋放上下文視窗
- 用於長時間的調查工作階段,當上下文被冗長的工具輸出填滿時
- 風險:確切的數值、日期與特定細節可能在摘要過程中遺失

## 5.8 `/memory` 命令

`/memory` 是用於管理工作階段間記憶的內建命令:
- 列出你在使用者與專案範圍中的 `CLAUDE.md`、`CLAUDE.local.md` 及其他記憶檔案;選擇其中一個即可在編輯器中開啟(尚不存在的檔案會被建立)
- 也能開啟或關閉自動記憶(auto memory),並開啟 Claude 存放在其中的筆記
- 你儲存在這些檔案中的內容,會在每個工作階段開始時自動載入
- 適合用於儲存專案慣例、使用者偏好、常用命令以及目前的工作上下文
- 取代在每個工作階段重新解釋相同指令的做法

## 5.9 用於 CI/CD 的 Claude Code CLI

**`-p`(或 `--print`)旗標:**

```bash
claude -p "Analyze this pull request for security issues"
```

- 非互動模式:處理提示、輸出到 stdout,然後結束
- 不等待使用者輸入
- 在 CI/CD 管線中執行 Claude 的唯一正確方式

**用於 CI 的結構化輸出:**

```bash
claude -p "Review this PR" --output-format json \
  --json-schema '{"type":"object","properties":{"findings":{"type":"array","items":{"type":"string"}}},"required":["findings"]}'
```

- `--output-format json` — 以 JSON 格式輸出
- `--json-schema` — 依據結構描述驗證輸出
- 結果可被解析,以自動張貼行內 PR 留言
- 通過驗證的 JSON 位於結果的 `structured_output` 欄位中

**無人值守執行的限制與提示:**

```bash
claude -p "Review this PR" --max-turns 5 --max-budget-usd 2 \
  --append-system-prompt "Report only security and correctness issues"
```

- `--max-turns` — 限制代理輪次的數量(僅限 print 模式)
- `--max-budget-usd` — 預估花費達到該金額時停止執行(僅限 print 模式)
- `--system-prompt` 會取代整個預設系統提示;`--append-system-prompt` 則附加在其後並保留 Claude Code 的內建指示,在 CI 中通常是較安全的選擇

**`REVIEW.md`** 存放僅供程式碼審查使用的儲存庫指示:哪些要標出、哪些可略過。Code Review 會從基礎分支讀取這個檔案,絕不會從拉取請求本身的變更中讀取,因此拉取請求無法改寫自己的審查規則。一般慣例仍放在 CLAUDE.md 中。

**工作階段上下文隔離:**
產生程式碼的同一個 Claude 工作階段,在審查該程式碼時往往較不有效(模型會保留其推理上下文,較不可能挑戰自己的決定)。請使用獨立的執行個體進行審查。

**避免重複留言:**
在新的提交後重新審查時,將先前的審查結果納入上下文,並指示 Claude 只回報新的或尚未解決的問題。

## 5.10 `fork_session` 與工作階段管理

**`--resume <session-name>`** 恢復一個具名工作階段:

```bash
claude --resume investigation-auth-bug
```

- 以已儲存的上下文繼續先前的對話
- 適合跨多個工作階段的長期調查
- 風險:若檔案自先前工作階段以來已變更,工具結果可能已過時

**`fork_session`** 從共享上下文建立一個獨立分支:

```
Codebase investigation
         |
    fork_session
    /           \
Approach A:      Approach B:
Redux            Context API
```

- 兩個分叉都繼承到分支點為止的上下文
- 之後,它們各自獨立分歧
- 適合用於比較不同做法或測試策略
- `fork_session=True` 是 Agent SDK 的選項;在 CLI 中對應的做法是 `claude --resume investigation-auth-bug --fork-session`

**何時應改為開始新工作階段而非恢復:**
- 工具結果已過時(檔案已變更)
- 已經過了很長時間,上下文已劣化
- 與其用舊的工具資料恢復,不如以「以下是我們發現內容的簡短摘要:……」重新開始

## 5.11 權限規則與 Hooks

規則該放在哪裡,取決於它必須被遵守的嚴格程度:

| 你需要的 | 放在哪裡 | 原因 |
|---|---|---|
| 偏好(「優先使用 pnpm」、「保持函式精簡」) | CLAUDE.md | 模型會遵循的指引,沒有任何機制強制執行 |
| 禁令(「絕不讀取 `.env`」、「禁止 `git push`」) | 設定中的權限規則 | Claude Code 會在工具執行前檢查 |
| 每次都必須執行的動作(每次編輯後格式化) | Hook | 在每個符合的事件上執行,不受模型決定影響 |

**權限規則**位於 `.claude/settings.json`(與團隊共用)、`.claude/settings.local.json`(個人用,不提交)或 `~/.claude/settings.json`(適用於你所有的專案):

```json
{
  "permissions": {
    "allow": ["Bash(npm run test *)"],
    "ask": ["Bash(git push *)"],
    "deny": ["Read(./.env)", "Bash(curl *)"]
  }
}
```

- 規則依 deny、ask、allow 的順序評估,第一個符合的規則生效
- 範圍較窄的 allow 規則無法在廣泛的 deny 規則中開出例外
- 回應 "allow" 的 PreToolUse hook 也無法繞過符合的 deny 規則

同一個設定檔中的 **Hooks** 會在生命週期事件發生時執行命令:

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

- 事件與 Agent SDK 的 Hooks(3.5)相同:`PreToolUse`、`PostToolUse` 等,只是改在設定中而非程式碼中設定
- `PreToolUse` 命令 hook 可以透過以結束碼 2 結束(其 stderr 會傳給 Claude)或輸出含有 `"permissionDecision": "deny"` 的 JSON 來阻擋呼叫

---

# 第 6 章:提示工程 — 進階技巧

> 文件:[提示工程](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/overview) | [Anthropic Cookbook](https://github.com/anthropics/anthropic-cookbook)

## 6.1 少樣本提示

少樣本提示是在提示中加入 2–4 個輸入／輸出範例,以示範預期的行為。

**為何少樣本比文字描述更有效:**
- 像「更精確一點」這樣模糊的指令可能有許多種解讀方式
- 範例能毫不含糊地展示預期的格式與決策邏輯
- 模型會將該模式類推到新的案例(它不只是重複那些範例)

**少樣本範例的類型及其使用時機:**

1. **用於模糊情境的範例:**

```
Request: "My order is broken"
Action: Call get_customer -> lookup_order -> check status.
Rationale: “broken” may mean a damaged item; you need order details.

Request: "Get me a manager"
Action: Immediately call escalate_to_human.
Rationale: The customer explicitly requests a human. Do not attempt to solve autonomously.
```

2. **用於輸出格式化的範例:**

```
Finding example:
{
  "location": "src/auth/login.ts:42",
  "issue": "SQL injection in the username parameter",
  "severity": "critical",
  "suggested_fix": "Use a parameterized query"
}
```

3. **用於區分可接受與有問題程式碼的範例:**

```
// Acceptable (do not flag):
const items = data.filter(x => x.active);

// Problem (flag):
const items = data.filter(x => x.active == true); // Use strict equality ===
```

4. **用於從不同文件格式擷取的範例:**

```
Document with inline citations:
"As shown in the study (Smith, 2023), the rate is 42%."
-> {"value": "42%", "source": "Smith, 2023", "type": "inline_citation"}

Document with bibliography references:
"The rate is 42%. [1]"
-> {"value": "42%", "source": "reference_1", "type": "bibliography"}
```

5. **用於非正式量測的範例:**

```
Text: "about two handfuls of rice"
-> {"amount": "~100g", "original_text": "two handfuls", "precision": "approximate"}

Text: "a pinch of salt"
-> {"amount": "~1g", "original_text": "a pinch", "precision": "approximate"}
```

少樣本對於擷取非正式且非標準的量測單位特別有效,這類單位過於多樣,難以單純以規則式指令處理。

**提示中的格式正規化規則:**
當使用嚴格的 JSON 結構描述進行結構化輸出時,在提示中加入正規化規則:

```
Normalization:
- Dates: always ISO 8601 (YYYY-MM-DD); "yesterday" -> compute an absolute date
- Currency: numeric amount + currency code; "five bucks" -> {"amount": 5, "currency": "USD"}
- Percentages: decimal fraction; "half" -> 0.5
```

這可防止語意錯誤,亦即 JSON 在語法上有效、但數值卻不一致的情況。

## 6.2 明確的判準 vs 模糊的指令

**不佳(模糊):**

```
檢查程式碼註解的正確性。
請保守一點——只回報高信心的發現。
```

**良好(明確判準):**

```
僅在符合下列情況時,才將某則註解標記為有問題:
1. 該註解描述的行為與實際的程式碼行為相互矛盾
2. 該註解引用了不存在的函式或變數
3. TODO/FIXME 註解所指的 bug 已在程式碼中修正完成

請勿標記:
- 僅是風格上過時的註解
- 用字稍有不精確的註解
- 缺漏的註解(那屬於另一個類別)
```

**用範例定義嚴重程度判準:**

```
CRITICAL: 使用者端的執行階段失敗
  範例: 處理付款時發生 NullPointerException

HIGH: 安全性漏洞
  範例: SQL injection、XSS、缺漏授權檢查

MEDIUM: 無立即影響的邏輯 bug
  範例: 排序錯誤、差一錯誤(off-by-one error)

LOW: 程式碼品質
  範例: 重複程式碼、對小型資料採用次佳演算法
```

## 6.3 提示鏈接

提示鏈接將一項複雜任務拆解為一連串聚焦的步驟:

```
Step 1: Analyze auth.ts (僅限本檔案內部的問題)
       -> 輸出: auth.ts 的問題清單

Step 2: Analyze database.ts (僅限本檔案內部的問題)
       -> 輸出: database.ts 的問題清單

Step 3: 整合遍歷 (跨檔案相依)
       -> 輸出: 模組邊界處的問題
```

**為何這很重要:**
- 避免**注意力稀釋**——當模型一次收到太多檔案時,可能會漏掉某些檔案中的 bug,同時對其他檔案只提供淺薄的評論
- 確保每個檔案的分析品質一致
- 允許對跨檔案的互動進行獨立分析

**何時使用提示鏈接 vs 動態分解:**
- **提示鏈接** — 可預測、可重複的任務(程式碼審查、檔案遷移)
- **動態分解** — 開放式的調查,子任務只有在執行過程中才會變得明朗

## 6.4 「訪談」模式

在實作解決方案之前,Claude 會先問釐清問題:

```
Claude: "在為這個 API 實作快取之前,先問幾個問題:
1. 你偏好哪一種快取失效策略——TTL 還是事件驅動?
2. 當快取無法使用時,陳舊資料是否可以接受?
3. 快取應該是依使用者(per-user)還是全域(global)?
4. 預期要快取的資料量有多大?"
```

**何時這很有用:**
- 不熟悉的領域(金融科技、醫療保健、法律系統)
- 帶有不明顯影響的任務(快取策略、失敗模式)
- 存在多種可行方法,而最佳選擇取決於上下文

## 6.5 驗證與帶回饋的重試

當擷取出的資料未通過驗證時:

```
Step 1: 從文件中擷取資料
Step 2: 驗證 (Pydantic、JSON Schema、業務規則)
Step 3: 若有錯誤——帶著上下文重試:
  - 原始文件
  - 先前(錯誤的)擷取結果
  - 具體的錯誤: "Field 'total' = 150, but sum(line_items) = 145. Re-check values."
```

**何時重試會有效:**
- 格式錯誤(日期格式錯誤)
- 結構錯誤(欄位放在錯誤的位置)
- 算術不一致(模型可以重新檢查)

**何時重試沒有幫助:**
- 該資訊在來源文件中根本不存在
- 所需的上下文在外部(資料位於另一份未提供的文件中)

**Pydantic 作為驗證工具:**
Pydantic 是一個用於以結構描述為基礎進行資料驗證的 Python 函式庫。對於考試而言,重點如下:
- **結構驗證:** 在從 Claude 收到 JSON 之後,於程式碼中檢查型別、必填性、enum 約束
- **語意驗證:** 自訂驗證器強制執行業務邏輯(各項目總和等於 total;start_date < end_date)
- **驗證—重試迴圈:** 當 Pydantic 驗證失敗時,建構一則錯誤訊息,並帶著錯誤上下文重新提示 Claude
- **JSON Schema 產生:** Pydantic 模型可為 `tool_use` 產生 JSON Schema,提供單一可信來源

## 6.6 自我修正

一種偵測內部矛盾的模式:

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

模型同時擷取陳述值與計算值——若兩者不同,`conflict_detected` 讓你能處理這項差異。

---

# 第 7 章:Message Batches API

> 文件:[Message Batches](https://platform.claude.com/docs/en/build-with-claude/batch-processing)

## 7.1 概觀

Message Batches API 讓你提交多批請求進行非同步處理:

| 屬性 | 值 |
|---|---|
| 節省成本 | 相較同步呼叫節省 **50%** |
| 處理時間視窗 | 最長 **24 小時**(無延遲 SLA 保證) |
| 批次大小上限 | 每批最多 **100,000** 個請求或 **256 MB**,以先達到者為準 |
| 多輪工具呼叫 | **不支援**(一個請求 = 一個回應) |
| 關聯對應 | 以 `custom_id` 欄位連結請求與回應 |

超過批次大小上限的工作必須拆分成多個批次。

## 7.2 何時使用批次 API 與同步 API

| 任務 | API | 原因 |
|---|---|---|
| 合併前 PR 檢查 | **同步** | 開發者正在等待;24 小時無法接受 |
| 隔夜技術債報告 | **批次** | 結果在早上前需要即可;節省 50% |
| 每週安全稽核 | **批次** | 不緊急;節省 50% |
| 互動式程式碼審查 | **同步** | 需要即時回應 |
| 處理 10,000 份文件 | **批次** | 大量處理;節省幅度可觀 |

## 7.3 使用 `custom_id`

```json
{
  "custom_id": "doc-invoice-2024-001",
  "params": {
    "model": "claude-sonnet-4-6",
    "max_tokens": 1024,
    "messages": [{"role": "user", "content": "從以下內容擷取資料:..."}]
  }
}
```

`custom_id` 讓你能夠:
- 將結果連結回原始文件
- 失敗時,只重新提交失敗的文件
- 避免重新處理已成功的文件

## 7.4 處理批次中的失敗

1. 提交一批 100 份文件
2. 95 份成功;5 份失敗(超出上下文限制)
3. 以 `custom_id` 找出失敗項
4. 修改策略(例如,將長文件切分成多個區塊)
5. 只重新提交 5 份失敗的文件

## 7.5 SLA 規劃

若你需要在 30 小時內取得結果,而批次 API 最長可能耗時 24 小時:
- 提交時間視窗:30 - 24 = **6 小時**
- 批次最晚必須在期限前 24 小時提交
- 若需頻繁提交,切分成 4 小時的時間視窗

---

# 第 8 章:任務分解策略

## 8.1 固定管線(提示鏈接)

每個步驟都事先定義:

```
文件 -> 中繼資料擷取 -> 資料擷取 -> 驗證 -> 加值擴充 -> 最終輸出
```

**何時使用:**
- 任務結構可預測(審查總是遵循相同範本)
- 所有步驟事先已知
- 你需要穩定性與可重現性

## 8.2 動態自適應分解

子任務會根據中間結果產生:

```
1. "Add tests for a legacy codebase"
2. -> 首先:盤點結構(Glob、Grep)
3. -> 發現:3 個模組沒有測試,2 個僅有部分覆蓋
4. -> 排定優先順序:從付款模組開始(高風險)
5. -> 進行中:發現對某個外部 API 的相依性
6. -> 調整:在撰寫測試前先為該外部 API 加入 mock
```

**何時使用:**
- 開放式的調查型任務
- 當完整範圍在一開始未知時
- 當每一步都取決於前一步的結果時

## 8.3 多遍程式碼審查

對於包含 10 個以上檔案的 pull request:

```
Pass 1(逐檔):分析 auth.ts -> 列出局部問題
Pass 1(逐檔):分析 database.ts -> 列出局部問題
Pass 1(逐檔):分析 routes.ts -> 列出局部問題
...
Pass 2(整合):分析檔案之間的關聯
  -> 跨檔問題:型別不一致、循環相依
```

**為什麼一次掃過 14 個檔案不好:**
- 注意力稀釋:對某些檔案做了深入分析,對其他檔案則流於表面
- 註解不一致:某個模式在一個檔案被標記,卻在另一個檔案被放行
- 漏掉錯誤:明顯的錯誤因認知過載而被略過

---

# 第 9 章:升級與人在迴路(Human-in-the-Loop)

## 9.1 何時升級至真人

**升級觸發條件(明確規則):**

| 情境 | 動作 |
|---|---|
| 客戶明確要求「幫我找主管」 | 立即升級;不要嘗試自行解決 |
| 政策未涵蓋該請求 | 升級(例如政策未規範時的競品比價折扣) |
| 代理無法取得進展 | 在嘗試合理次數後升級 |
| 超過門檻的金融操作 | 升級(最好透過 hook 強制執行,而非靠提示) |
| 搜尋客戶時出現多筆相符結果 | 要求提供額外的識別資訊;不要猜測 |

**哪些不是可靠的觸發條件:**

| 不可靠的方法 | 為何會失效 |
|---|---|
| 情緒分析 | 客戶情緒與案件複雜度並不相關 |
| 模型自評信心(1–10) | 模型可能自信地犯錯;校準很差 |
| 自動分類器 | 過度設計;可能需要你沒有的訓練資料 |

## 9.2 升級模式

**立即升級:**

```
Customer: "I want to speak to a manager"
Agent: [立即呼叫 escalate_to_human]
NOT: "I can help with your issue, let me..."
```

**嘗試解決後再升級:**

```
Customer: "My refrigerator broke two days after purchase"
Agent: [查看訂單,提供保固更換]
若客戶不滿意 -> 升級
```

**細緻的升級(同理 → 解決 → 客戶重申時升級):**

```
Customer: "This is outrageous, I'm very unhappy with the quality!"
Agent: [同理對方的不滿] "I understand your frustration."
       [提供解決方案] "I can offer a replacement or a refund."
Customer: "No, I want to talk to someone!"
Agent: [客戶再次堅持 -> 立即升級]
```

關鍵原則:先同理對方的情緒,接著提出具體的解決方案,只有在客戶重申想找真人時才升級。不要在客戶第一次表達不滿時就升級(那與要求找主管並不相同)。

**政策缺口的升級:**

```
Customer: "Competitor X has this item 30% cheaper—give me a discount"
Policy: 僅涵蓋自家網站上的價格調整
Agent: [升級 — 政策未涵蓋競品比價]
```

## 9.3 結構化交接協定

升級時,代理應將結構化摘要傳遞給真人:

```json
{
  "customer_id": "CUST-12345",
  "customer_name": "Ivan Petrov",
  "issue_summary": "Refund request for a damaged item",
  "order_id": "ORD-67890",
  "root_cause": "Item arrived damaged; photos attached",
  "actions_taken": [
    "Verified customer via get_customer",
    "Confirmed order via lookup_order",
    "Offered a standard replacement — customer insists on a refund"
  ],
  "refund_amount": "$89.99",
  "recommended_action": "Approve a full refund",
  "escalation_reason": "Customer requested to speak with a manager"
}
```

真人操作員無法存取完整的對話逐字記錄——他們只看得到這份摘要。因此它必須完整且自成一體。

## 9.4 信心校準與人工監督

對於資料擷取系統:

1. **欄位層級信心分數:** 模型為每個擷取出的欄位輸出一個信心分數
2. **校準:** 使用已標註的驗證集來調整門檻值
3. **路由:**
   - 高信心 + 穩定準確度 -> 自動化處理
   - 低信心或來源不明確 -> 人工審查

**分層隨機抽樣:**
- 即使是高信心的擷取結果,也要定期稽核一份樣本
- 整體 97% 的準確度可能掩蓋了某種特定文件類型 40% 的錯誤
- 依文件類型與欄位分析準確度,而不只是看整體

---

# 第 10 章:多代理系統中的錯誤處理

## 10.1 錯誤類別

| 類別 | 範例 | 可重試 | 代理動作 |
|---|---|---|---|
| **Transient** | Timeout、503、網路故障 | 是 | 以指數退避重試 |
| **Validation** | 輸入格式無效、缺少必填欄位 | 否(修正輸入) | 修改請求後重試 |
| **Business** | 政策違規、超出門檻 | 否 | 向使用者說明;提出替代方案 |
| **Permission** | 存取被拒 | 否 | 升級 |

## 10.2 錯誤處理反模式

| 反模式 | 問題 | 正確做法 |
|---|---|---|
| 通用狀態「search unavailable」 | 協調者無法判斷如何復原 | 回傳錯誤類型、查詢、部分結果、替代方案 |
| 靜默抑制(空結果 = 成功) | 協調者以為沒有符合項目,但其實是失敗 | 區分「沒有結果」與「搜尋失敗」 |
| 因單一失敗而中止整個工作流程 | 你會失去所有部分結果 | 以部分結果繼續;標註缺口 |
| 在子代理內部無限重試 | 延遲與資源浪費 | 本地復原(1–2 次重試),然後傳播給協調者 |

## 10.3 結構化的子代理錯誤

```json
{
  "status": "partial_failure",
  "failure_type": "timeout",
  "attempted_query": "AI impact on music industry 2024",
  "partial_results": [
    {"title": "AI Music Generation Report", "url": "...", "relevance": 0.8}
  ],
  "alternative_approaches": [
    "Try a narrower query: 'AI music composition tools'",
    "Use an alternative data source"
  ],
  "coverage_impact": "Not covered: AI impact on music production"
}
```

這為協調者提供了做出決策所需的資訊:
- 以修改後的查詢重試?
- 使用部分結果?
- 委派給不同的子代理?
- 不含本節繼續進行,並標註缺口?

## 10.4 最終綜整中的涵蓋範圍標註

```markdown
## Report: AI Impact on Creative Industries

### Visual Art (FULL COVERAGE)
[research results]

### Music (PARTIAL COVERAGE — search agent timeout)
[partial results]
⚠️ Note: coverage for this section is limited due to a timeout in the search agent.

### Literature (FULL COVERAGE)
[research results]
```

---

# 第 11 章:正式環境系統中的上下文管理

## 11.1 將事實擷取至獨立區塊

與其依賴對話歷史(在摘要過程中會劣化),不如將關鍵事實擷取至一個結構化區塊中:

```
=== CASE FACTS (updated whenever a new fact appears) ===
Customer ID: CUST-12345
Order ID: ORD-67890
Order Date: 2025-01-15
Order Amount: $89.99
Issue: Damaged item on delivery
Customer Request: Full refund
Status: Pending manager approval
===
```

無論歷史如何被摘要,都要在每個提示中納入這個區塊。

## 11.2 修剪工具結果

如果 `lookup_order` 回傳了 40 個以上的欄位,但目前任務只需要其中 5 個:

```python
# PostToolUse hook:只保留相關的欄位
async def trim_order_fields(input_data, tool_use_id, context):
    result = json.loads(input_data["tool_response"])
    keep = ("order_id", "status", "total", "items", "return_eligible")
    trimmed = {k: result[k] for k in keep}
    return {"hookSpecificOutput": {"hookEventName": "PostToolUse",
                                   "updatedToolOutput": json.dumps(trimmed)}}

options = ClaudeAgentOptions(hooks={"PostToolUse": [
    HookMatcher(matcher="mcp__orders__lookup_order", hooks=[trim_order_fields])]})
```

這能節省上下文並減少雜訊。

## 11.3 位置感知輸入

放置關鍵資訊時,要將迷失在中間效應納入考量:

```
[KEY FINDINGS — at the top]
Found 3 critical vulnerabilities...

[DETAILED RESULTS — middle]
=== File auth.ts ===
...
=== File database.ts ===
...

[ACTION ITEMS — at the end]
Priority: fix auth.ts vulnerabilities before merge.
```

## 11.4 暫存檔

在長時間的調查中,代理可以將關鍵發現寫入暫存檔(scratchpad):

```
# investigation-scratchpad.md
## Key findings
- PaymentProcessor in src/payments/processor.ts inherits from BaseProcessor
- refund() is called from 3 places: OrderController, AdminPanel, CronJob
- External PaymentGateway API has a rate limit of 100 req/min
- Migration #47 added refund_reason (NOT NULL) — 2024-12-01
```

當上下文劣化時(或在新的工作階段中),代理可以查詢暫存檔,而不必重新執行探索。

## 11.5 委派給子代理以保護上下文

```
Main agent: "Investigate dependencies of the payments module"
  -> Subagent (Explore): reads 15 files, traces imports
  -> Returns: "Payments depends on AuthService, OrderModel, and the external PaymentGateway API"

Main agent: keeps one line in context instead of 15 files
```

**獨立的上下文層:**
在多代理系統中,每個子代理都在有限的上下文預算內運作——它只接收其任務所需的資訊。協調者扮演一個獨立的上下文層:它彙整子代理的輸出、儲存全域狀態,並配置上下文。這能防止「上下文洩漏」,亦即某個代理用與其他代理無關的資訊耗盡了視窗。

**子代理受限的上下文預算:**
- 傳送最少的上下文:一個明確的任務 + 必要的資料
- 指示子代理回傳結構化結果,而非原始資料傾印
- 使用子代理 `AgentDefinition` 中的 `tools` 清單(或 `disallowedTools`)來限制其工具集——工具越少代表干擾越少、上下文成本越低

## 11.6 結構化狀態持久化(用於當機復原)

每個代理都會將其狀態匯出至一個已知位置:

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

協調者在恢復時會載入一份清單(manifest):

```jsonc
// agent-state/manifest.json
{
  "web-search": "completed",
  "doc-analysis": "in_progress",
  "synthesis": "not_started"
}
```

---

# 第 12 章:保留出處來源

## 12.1 出處遺失問題

在彙整多個來源的結果時,「主張 → 來源」的連結可能會遺失:

```
不佳:「AI 音樂市場估值為 32 億美元。」(無來源、無年份。)

良好:
{
  "claim": "The AI music market is estimated at $3.2B.",
  "source_url": "https://example.com/report",
  "source_name": "Global AI Music Report 2024",
  "publication_date": "2024-06-15",
  "confidence": 0.9
}
```

## 12.2 處理衝突資料

當兩個來源提供不同的數值時:

```json
{
  "claim": "Share of AI-generated music on streaming platforms",
  "values": [
    {
      "value": "12%",
      "source": "Spotify Annual Report 2024",
      "date": "2024-03",
      "methodology": "Automated classification"
    },
    {
      "value": "8%",
      "source": "Music Industry Association Survey",
      "date": "2024-07",
      "methodology": "Survey of 500 labels"
    }
  ],
  "conflict_detected": true,
  "possible_explanation": "Difference in methodology and time period"
}
```

不要任意選擇其中一個數值。連同出處標註一併保留兩者,讓協調者決定。

## 12.3 納入日期以正確詮釋

若沒有日期,時間上的差異可能被誤解為相互矛盾:

```
不佳:「來源 A 說 10%,來源 B 說 15%。相互矛盾。」
良好:「來源 A(2023)說 10%,來源 B(2024)說 15%。可能是一年內成長了 +5%。」
```

## 12.4 依內容類型呈現

不要把所有內容硬塞進單一格式:
- 財務資料 -> 表格
- 新聞與分析 -> 散文
- 技術發現 -> 結構化清單
- 時間序列 -> 依時間順序排列

---

# 第 13 章:Claude Code 內建工具

## 13.1 工具選擇參考

| 任務 | 工具 | 範例 |
|---|---|---|
| 依名稱/模式尋找檔案 | **Glob** | `**/*.test.tsx`、`src/components/**/*.ts` |
| 在檔案內搜尋 | **Grep** | 函式名稱、錯誤訊息、import |
| 完整讀取一個檔案 | **Read** | 載入檔案以供分析 |
| 寫入新檔案 | **Write** | 從零開始建立檔案 |
| 精準編輯既有檔案 | **Edit** | 透過唯一的文字比對替換特定片段 |
| 執行 shell 命令 | **Bash** | git、npm、執行測試、建置 |

## 13.2 漸進式調查策略

不要一次讀取所有檔案。漸進式地建立理解:

```
1. Grep:尋找進入點(函式定義、export)
2. Read:讀取找到的檔案
3. Grep:尋找用法(import、呼叫)
4. Read:讀取使用端檔案
5. 重複,直到掌握完整全貌
```

## 13.3 後備方案:用 Read + Write 取代 Edit

當 Edit 因文字比對不唯一而失敗時:
1. Read — 載入完整的檔案內容
2. 以程式化方式修改內容
3. Write — 寫入更新後的版本

---

# 第二部分:考試領域筆記

---

# 領域 1:代理架構與編排(27%)

## 1.1 設計用於自主任務執行的代理迴圈

### 重點知識:
- 代理迴圈生命週期:發送 Claude 請求、檢查 `stop_reason`(`"tool_use"` 對比 `"end_turn"`)、執行工具、回傳結果以供下一次迭代使用
- 工具結果會附加到對話歷史中,讓模型能決定下一個動作
- 模型驅動的決策(由 Claude 選擇下一個工具)對比硬編碼的決策樹

### 重點技能:
- 流程控制:當 `stop_reason = "tool_use"` 時繼續迴圈,遇到 `"end_turn"` 時停止
- 在迭代之間將工具結果附加到上下文中
- 應避免的反模式:解析助理文字以判斷完成、將任意的迭代上限當作主要的停止機制

## 1.2 編排多代理系統(協調者—子代理)

### 重點知識:
- 中心輻射式架構:協調者掌管所有代理間的通訊、錯誤處理與路由
- 子代理在隔離的上下文中運作——它們不會自動繼承協調者的歷史
- 協調者職責:任務分解、委派、結果彙整、子代理的動態選擇
- 協調者過度狹隘分解的風險

### 重點技能:
- 在子代理之間分配研究範圍以盡量減少重複
- 實作迭代式精煉迴圈(協調者評估綜整結果並重新路由任務)
- 將所有通訊都透過協調者進行以利可觀測性

## 1.3 設定子代理呼叫、上下文傳遞與生成

### 重點知識:
- `Task` 工具用於生成子代理;協調者的 `allowedTools` 必須包含 `"Task"`(在目前的 Claude Code 與 Agent SDK 中為 `"Agent"`)
- 子代理的上下文必須明確包含在提示中;子代理不會繼承父層上下文
- `AgentDefinition` 設定:描述、系統提示、工具限制
- 透過 `fork_session` 進行工作階段管理以探索不同方案

### 重點技能:
- 在子代理提示中包含先前代理的完整輸出
- 在傳遞上下文時使用結構化格式,將資料與中繼資料分開
- 在單一協調者輪次中透過多個 `Task` 呼叫生成平行子代理
- 以目標與品質標準來撰寫協調者提示,而非逐步指令

## 1.4 以強制執行與交接模式實作多步驟工作流程

### 重點知識:
- **程式化強制執行**(hooks、前置條件)與**提示引導**在工作流程排序上的差異
- 當你需要確定性保證時(例如金融操作前的身分驗證),單靠提示是不夠的
- 升級期間的結構化交接協定(客戶 ID、原因、建議動作)

### 重點技能:
- 程式化前置條件,在先前步驟完成前阻擋下游呼叫(例如在 `get_customer` 回傳已驗證的 ID 之前阻擋 `process_refund`)
- 將多面向的客戶請求分解為個別項目
- 在升級至真人時產生結構化摘要

## 1.5 用於攔截工具呼叫與正規化資料的 Agent SDK Hooks

### 重點知識:
- Hook 模式(例如 `PostToolUse`),在模型取用工具結果之前加以攔截
- 攔截外送呼叫以強制執行合規規則的 Hooks(例如阻擋超過門檻的退款)
- Hooks 提供**確定性保證**,而提示指令僅提供**機率性合規**

### 重點技能:
- 用 `PostToolUse` hooks 正規化資料格式(Unix timestamps、ISO 8601、數值狀態碼)
- 攔截 hooks 以阻擋違反政策的動作,並重新導向至升級流程
- 當業務規則需要保證合規時,選擇 hooks 而非提示

## 1.6 複雜工作流程的任務分解策略

### 重點知識:
- **固定管線**(提示鏈接)對比根據中間結果進行的**動態自適應分解**
- 提示鏈接:循序步驟(分別分析每個檔案,再執行一次整合遍歷)
- 自適應調查計畫,根據所發現的內容產生子任務

### 重點技能:
- 對可預測的多面向審查使用提示鏈接;對開放式調查使用動態分解
- 將大型程式碼審查拆分為逐檔分析,加上獨立的跨檔整合遍歷
- 分解開放式任務:先盤點結構,再建立排定優先順序的計畫

## 1.7 工作階段狀態、恢復與分叉

### 重點知識:
- `--resume <session-name>` 用於繼續具名的工作階段
- `fork_session` 用於從共享上下文建立獨立的調查分支
- 在恢復工作階段時告知代理檔案變更的重要性
- 帶有結構化摘要的新工作階段,可能比帶著過時結果恢復更為可靠

### 重點技能:
- 使用 `--resume` 繼續具名的調查工作階段
- 使用 `fork_session` 平行比較不同做法
- 在恢復(上下文仍為最新)與啟動新工作階段(結果已過時)之間做出選擇

---

# 領域 2:工具設計與 MCP 整合(18%)

## 2.1 以清楚的描述設計工具介面

### 關鍵知識:
- 工具描述是 LLM 用來選擇工具的**主要機制**;描述過於精簡會導致選擇不可靠
- 納入輸入格式、範例查詢、邊界案例與適用範圍界線的重要性
- 模糊或重疊的描述會造成錯誤路由
- 系統提示的用字遣詞可能與工具產生非預期的關聯

### 關鍵技能:
- 撰寫能清楚區分各工具與相似替代工具的描述
- 重新命名工具以消除功能重疊(例如 `analyze_content` -> `extract_web_results`)
- 將通用型工具拆分成具有清楚輸入/輸出合約的專用工具

## 2.2 為 MCP 工具實作結構化錯誤回應

### 關鍵知識:
- MCP 工具回應中的 `isError` 旗標
- **暫時性錯誤**(逾時)、**驗證錯誤**(輸入錯誤)、**業務錯誤**(違反政策)與**存取/權限錯誤**之間的差異
- 通用錯誤(「Operation failed」)會妨礙做出正確的復原決策
- 可重試與不可重試錯誤之間的差異

### 關鍵技能:
- 回傳結構化中繼資料,例如 `errorCategory`(transient/validation/permission)、`isRetryable` 以及人類可讀的訊息
- 對違反業務規則的情況使用 `retryable: false`,並附上清楚的面向使用者的說明
- 對暫時性失敗在子代理內部進行本機復原;只將它們無法解決的錯誤向上傳遞
- 區分存取失敗(重試決策)與有效的空結果(無相符項目)

## 2.3 跨代理分配工具並設定 `tool_choice`

### 關鍵知識:
- 每個代理的工具過多(例如 18 個而非 4–5 個)會**降低**工具選擇的可靠性
- 擁有超出其專長範圍工具的代理往往會誤用它們
- 限定範圍的工具存取:只提供與角色相關的工具,加上一組有限的跨角色公用工具
- `tool_choice`:`"auto"`、`"any"` 以及強制工具選擇(`{"type": "tool", "name": "..."}`)

### 關鍵技能:
- 將每個子代理的工具集限制為與其角色相關的工具
- 以受約束的替代工具取代通用工具(例如 `fetch_url` -> `load_document`)
- 使用 `tool_choice: "any"` 以保證產生工具呼叫而非文字答案
- 強制使用特定工具以確保執行順序

## 2.4 將 MCP 伺服器整合至 Claude Code 與代理工作流程

### 關鍵知識:
- MCP 伺服器範圍:供團隊使用的專案層級(`.mcp.json`)vs 供實驗使用的使用者層級(`~/.claude.json`)
- 在 `.mcp.json` 中進行環境變數替換(例如 `${GITHUB_TOKEN}`)以管理機密
- 所有已連線 MCP 伺服器的工具會在連線時被探索並同時可用
- 將 MCP 資源作為「內容目錄」(任務摘要、資料庫結構描述)以減少探索性的工具呼叫

### 關鍵技能:
- 在專案 `.mcp.json` 中以環境變數為基礎的 token 設定共用的 MCP 伺服器
- 將個人/實驗性的伺服器保留在 `~/.claude.json` 中
- 對於標準整合,優先採用社群 MCP 伺服器而非自訂伺服器

## 2.5 選擇並運用內建工具(Read、Write、Edit、Bash、Grep、Glob)

### 關鍵知識:
- **Grep**:在檔案內容中搜尋(函式名稱、錯誤訊息、匯入)
- **Glob**:依名稱/副檔名模式尋找檔案
- **Read/Write**:整個檔案的操作;**Edit**:透過唯一文字比對進行精確變更
- 若 Edit 因比對不唯一而失敗,改用 Read + Write

### 關鍵技能:
- 使用 Grep 進行內容搜尋,使用 Glob 依模式探索檔案
- 漸進式建立理解:先 Grep 進入點,再 Read 追蹤流程
- 透過包裝模組追蹤函式的使用

---

# 領域 3:Claude Code 設定與工作流程(20%)

## 3.1 以階層、範圍與模組化組織設定 CLAUDE.md

### 關鍵知識:
- CLAUDE.md 階層:使用者(`~/.claude/CLAUDE.md`)、專案(`.claude/CLAUDE.md` 或根目錄的 `CLAUDE.md`)以及目錄層級(子目錄中的 CLAUDE.md)
- 使用者層級的設定只套用於單一使用者,且不會透過 VCS 共用
- 用於參照外部檔案的 `@path` 語法(例如 `@./standards/coding-style.md`),以模組化 CLAUDE.md
- 使用 `.claude/rules/` 目錄存放主題聚焦的規則檔案,而非單體式的 CLAUDE.md
- 設定檔中的權限規則(`permissions.allow` / `ask` / `deny`,依 deny → ask → allow 的順序評估)與 Claude Code 的 hooks(`PreToolUse`、`PostToolUse`)能強制執行 CLAUDE.md 只能提出要求的事項

### 關鍵技能:
- 診斷階層問題(新進團隊成員因為指令屬於使用者層級而非專案層級而錯過這些指令)
- 使用 `@path`(例如 `@./standards/testing.md`)以在每個套件的 CLAUDE.md 中選擇性納入標準
- 將龐大的 CLAUDE.md 拆分成多個 `.claude/rules/` 檔案(testing.md、api-conventions.md、deployment.md)
- 在 CLAUDE.md(偏好)、權限規則(禁令)與 hook(每次都必須執行的動作)之間做出選擇

## 3.2 建立並設定自訂斜線命令與技能

### 關鍵知識:
- 位於 `.claude/commands/` 的**專案命令**(透過 VCS 共用)vs 位於 `~/.claude/commands/` 的**使用者命令**
- 位於 `.claude/skills/` 並具有 `SKILL.md` frontmatter 的技能:`context: fork`、`allowed-tools`、`argument-hint`
- `context: fork` 會在隔離的子代理上下文中執行技能,使其不會汙染主工作階段
- 個人化的技能變體可以不同名稱存放在 `~/.claude/skills/` 中

### 關鍵技能:
- 將專案斜線命令存放在 `.claude/commands/`,讓整個團隊都能取得
- 使用 `context: fork` 來隔離具有冗長輸出的技能
- 使用 `allowed-tools` 限制技能可使用的工具
- 使用 `argument-hint` 提示開發者輸入必要的參數

## 3.3 使用路徑專屬規則進行條件式慣例載入

### 關鍵知識:
- `.claude/rules/` 檔案可包含 YAML frontmatter `paths`,依據 glob 模式啟用規則
- 路徑範圍規則**僅**在編輯符合的檔案時載入,可節省上下文與 token
- 當慣例適用於許多目錄(例如測試)時,以 glob 為基礎的路徑規則可能優於目錄層級的 CLAUDE.md

### 關鍵技能:
- 建立帶有 `paths: ["terraform/**/*"]` 的 `.claude/rules/` 檔案,僅在處理符合的檔案時載入
- 使用 glob 模式(`**/*.test.tsx`)依檔案類型套用慣例,而不受位置影響
- 當慣例橫跨整個程式碼庫時,優先採用路徑專屬規則而非目錄層級的 CLAUDE.md

## 3.4 決定何時使用規劃模式而非直接執行

### 關鍵知識:
- **規劃模式**:適用於變更量大、有多種可行做法且涉及架構決策的複雜任務
- **直接執行**:適用於簡單、充分理解的變更(例如新增單一驗證)
- 規劃模式可在做出變更前安全地探索程式碼庫
- Explore 子代理可隔離冗長的探查輸出

### 關鍵技能:
- 對具有架構影響的任務使用規劃模式(微服務、觸及 45 個以上檔案的遷移)
- 對具有清楚堆疊追蹤且僅涉及單一檔案的修正使用直接執行
- 使用 Explore 子代理以防止多階段任務耗盡上下文視窗
- 結合兩種做法:以規劃進行探查,接著以執行進行實作

## 3.5 透過迭代精修達成漸進式改善

### 關鍵知識:
- 具體的輸入/輸出範例是傳達期望最有效的方式
- **測試驅動迭代**:先撰寫測試,再依失敗結果進行迭代
- 「面談」模式:Claude 提出問題,以浮現非顯而易見的設計考量
- 何時在單一訊息中提供所有問題(彼此相依)vs 依序提供(彼此獨立)

### 關鍵技能:
- 提供 2–3 個具體的輸入/輸出範例,以釐清轉換需求
- 在實作前建立測試集,涵蓋預期行為、邊界案例與效能需求
- 使用面談模式以浮現設計面向(快取失效、失敗模式)
- 針對邊界案例提供具體的測試案例,含範例輸入與預期輸出

## 3.6 將 Claude Code 整合進 CI/CD 管線

### 關鍵知識:
- 在自動化管線中用於非互動模式的 `-p`(或 `--print`)旗標
- 在 CI 中用於結構化輸出的 `--output-format json` 與 `--json-schema`
- CLAUDE.md 為 CI 觸發的 Claude Code 提供專案上下文(測試標準、審查準則)
- **工作階段上下文隔離**:生成程式碼的同一個工作階段,在審查該程式碼時不如獨立執行個體有效
- `--max-turns` 與 `--max-budget-usd` 為無人值守的執行設下界限;`--system-prompt` 取代預設提示,`--append-system-prompt` 則附加在其後
- `REVIEW.md`:僅供程式碼審查使用的儲存庫指示,從基礎分支讀取

### 關鍵技能:
- 在 CI 中以 `-p` 執行 Claude Code,以避免因互動式輸入而卡住
- 使用 `--output-format json` + `--json-schema` 取得結構化結果(例如行內 PR 留言)
- 在有新提交後重新執行時納入先前的審查結果(僅回報新的/未修正的問題)
- 在 CLAUDE.md 中記錄測試標準與可用的 fixtures,以提升測試生成品質
- 生成新測試時將既有測試檔案納入上下文,以避免重複並維持風格一致
- 以 `--max-turns` 與 `--max-budget-usd` 為 CI 執行設定上限
- 將僅供審查使用的規則放進 `REVIEW.md`,一般慣例則保留在 CLAUDE.md

---

# 領域 4:提示工程與結構化輸出(20%)

## 4.1 以明確準則設計提示以提升準確度

### 關鍵知識:
- 明確準則比含糊指令更有效(例如「僅在註解與程式碼相矛盾時才標記」vs「檢查註解準確度」)
- 像「更保守一點」這類泛用指引,效果不如具體的分類準則
- 誤報對開發者信任的影響:某些類別的高誤報率會破壞對準確類別的信任

### 關鍵技能:
- 定義審查準則:應回報什麼(bug、安全性)vs 應忽略什麼(輕微風格問題)
- 暫時停用誤報率高的類別
- 為每個等級定義明確的嚴重度準則,並附上程式碼範例

## 4.2 使用少樣本提示以提升輸出一致性

### 關鍵知識:
- 少樣本範例是產生格式一致、可付諸行動的輸出最有效的方法
- 少樣本可示範如何處理模糊案例(工具選擇、測試涵蓋率的缺口)
- 少樣本協助模型推廣到新模式,而不僅是重複預設行為
- 少樣本可降低擷取任務中的幻覺

### 關鍵技能:
- 針對模糊情境提供 2–4 個有針對性的範例並附上理由
- 納入示範輸出格式的少樣本範例(位置、問題、嚴重度、建議修正)
- 提供範例以區分可接受的程式碼模式與真正的問題
- 提供從不同結構文件中正確擷取的範例

## 4.3 以 `tool_use` 與 JSON Schemas 強制結構化輸出

### 關鍵知識:
- 搭配 JSON Schemas 的 `tool_use` 是保證輸出符合結構描述並消除 JSON 語法錯誤最可靠的方式
- 在 `tool_choice: "auto"` 下模型可回傳文字;在 `"any"` 下則必須呼叫工具;強制選擇則會選定特定工具
- 嚴格的 JSON Schemas 可消除語法錯誤,但無法防止語意錯誤(總計加總不對;值放在錯誤欄位)
- 結構描述設計:必填 vs 選填欄位;列舉值加上「other」並搭配細節字串以利擴充

### 關鍵技能:
- 以 JSON Schemas 定義擷取工具,並從 `tool_use` 結果解析資料
- 當存在多個結構描述時,使用 `tool_choice: "any"` 以保證結構化輸出
- 強制特定的工具呼叫:`tool_choice: {"type": "tool", "name": "extract_metadata"}`
- 當來源可能不含某項資訊時,將欄位設為選填/可為 null,以避免捏造值
- 使用像 `"unclear"` 與 `"other"` 這類列舉值並搭配細節欄位,以利可擴充的分類

## 4.4 為擷取品質實作驗證、重試與回饋迴圈

### 關鍵知識:
- 帶錯誤回饋的重試:在重試提示中納入具體的驗證錯誤,以引導修正
- 當資訊根本不存在於來源中時,重試無效
- 回饋迴圈設計:追蹤觸發某個發現的模式(`detected_pattern`)
- 語意錯誤(總計無法對帳)相對於語法錯誤(由 `tool_use` 處理)

### 關鍵技能:
- 撰寫後續提示,附上原始文件、一份不正確的擷取結果,以及具體的驗證錯誤
- 辨識何時重試將無效(所需資訊只存在於外部文件中)
- 在發現中納入 `detected_pattern` 欄位,以分析誤報
- 透過同時擷取 `calculated_total` 與 `stated_total` 來偵測差異,設計自我修正

## 4.5 設計高效的批次處理策略

### 關鍵知識:
- Message Batches API:節省 50%、最長 24 小時的處理視窗、不保證延遲 SLA
- 批次處理適用於非阻斷式任務(隔夜報表、稽核),不適用於阻斷式任務(合併前檢查)
- 批次 API 不支援在單一請求內進行多輪工具呼叫
- `custom_id` 欄位用於在批次內關聯請求與回應

### 關鍵技能:
- 阻斷式檢查使用同步 API;隔夜/每週工作負載使用批次 API
- 依 SLA 需求規劃批次提交頻率(例如以 4 小時視窗搭配 24 小時處理,達成 30 小時保證)
- 處理失敗時只重新提交失敗的文件(以 `custom_id` 辨識)
- 在大規模處理之前,先用樣本反覆調整提示

## 4.6 設計多執行個體與多遍審查架構

### 關鍵知識:
- 自我審查的侷限:模型保留了自身的推理上下文,較不可能挑戰自己的決定
- 獨立的審查執行個體(不帶生成上下文)更擅長找出細微問題
- 多遍審查:每檔案的局部分析,加上跨檔案的整合遍,以避免注意力被稀釋

### 關鍵技能:
- 使用第二個獨立的 Claude 執行個體,在不帶生成上下文的情況下審查變更
- 將多檔案審查拆成每檔案遍,加上整合遍,以進行跨檔案的資料流分析
- 使用帶自我評定信心的驗證遍,以校準的方式路由審查

---

# 領域 5:上下文管理與可靠性(15%)

## 5.1 管理對話上下文以保留關鍵資訊

### 關鍵知識:
- 漸進式摘要的風險:數值、百分比與日期會被濃縮成模糊的摘要
- 迷失在中間效應:模型能可靠處理長輸入的開頭與結尾,但可能漏掉中間的發現
- 工具輸出在上下文中累積的比例可能與其相關性不成正比(需要 5 個欄位時卻有 40 多個)
- 在後續 API 請求中傳送完整對話歷史的重要性
- 對對話歷史與檢索結果使用滑動視窗:完整保留最近的輪次,將較舊的內容摘要或捨棄
- 工具定義同樣會佔用上下文:每個工具的名稱、描述與結構描述都會隨每次請求送出

### 關鍵技能:
- 將交易事實擷取到摘要歷史之外的持久「案件事實」區塊中
- 將冗長的工具輸出修剪到只剩相關欄位
- 將關鍵發現放在彙整資料的開頭,並加上明確的章節標題
- 要求子代理在結構化輸出中納入中繼資料(日期、來源)
- 只給代理其任務所需的工具,以節省上下文並改善工具選擇

## 5.2 設計有效的升級模式並解決不明確性

### 關鍵知識:
- 合適的升級觸發條件:明確要求真人、政策缺口/例外、無法取得進展
- 立即升級(明確要求)相對於嘗試解決(在代理職權範圍內)
- 情緒分析與模型信心自我評定,都不是案件複雜度的可靠替代指標
- 比對到多筆客戶時應要求額外的識別資訊,而非以啟發法猜測

### 關鍵技能:
- 在系統提示中以少樣本範例列出明確的升級準則
- 立即執行明確要求真人的請求,不做額外調查
- 當政策對特定請求不明確或未著墨時,進行升級
- 當工具結果包含多筆比對時,要求額外的識別資訊

## 5.3 在多代理系統中實作錯誤傳播策略

### 關鍵知識:
- 結構化的錯誤上下文(失敗類型、查詢、部分結果、替代方案)能讓協調者更聰明地復原
- 區分存取失敗(逾時需要重試決策)與有效的空結果(無相符項目)
- 籠統的錯誤狀態(「搜尋無法使用」)會對協調者隱藏有價值的上下文
- 在單一失敗時靜默抑制或中止整個工作流程,兩者都是反模式

### 關鍵技能:
- 回傳結構化的錯誤上下文:失敗類型、嘗試了什麼、部分結果、可能的替代方案
- 區分存取失敗與有效的空結果
- 在子代理內對暫時性失敗進行局部復原;只將不可復原的錯誤連同部分結果向上傳播
- 在綜整時標註涵蓋範圍:哪些有充分佐證、哪些仍有缺口

## 5.4 調查大型程式碼庫時的高效上下文管理

### 關鍵知識:
- 長工作階段中的上下文劣化:模型開始產生不穩定的答案,並提到「典型模式」而非具體類別
- 暫存檔(scratchpad)可跨上下文邊界保留關鍵發現
- 委派給子代理可隔離冗長的探索輸出
- 結構化的狀態持久化能在當機後復原

### 關鍵技能:
- 為特定問題生成子代理,同時在主代理中保留高層級的協調
- 使用暫存檔(scratchpad)儲存關鍵發現並於稍後參照
- 在生成下一階段子代理之前,先摘要關鍵發現
- 在長時間調查期間使用 `/compact` 以降低上下文用量

## 5.5 設計具備人工監督與信心校準的工作流程

### 關鍵知識:
- 彙總指標(例如 97% 的整體準確率)可能掩蓋在特定文件類型或欄位上的不佳表現
- 分層隨機抽樣可衡量高信心擷取結果的錯誤率
- 使用已標註的驗證集進行欄位層級的信心校準
- 在自動化之前,依文件類型與欄位區段驗證準確率

### 關鍵技能:
- 實作分層隨機抽樣以偵測新的錯誤模式
- 依文件類型與欄位分析準確率,以驗證穩定的表現
- 輸出欄位層級的信心分數,並使用已標註的資料校準審查門檻
- 將低信心或來源不明確的擷取結果路由至人工審查

## 5.6 在多來源綜整中保留出處來源並處理不確定性

### 關鍵知識:
- 在摘要過程中若未保留「主張 → 來源」對應,出處標註便會遺失
- 在彙整過程中必須保留結構化的對應關係
- 處理衝突的統計數據時,應以出處標註來註記衝突,而非任意選擇某一個值
- 納入發布/收集日期,以避免將時間差異誤讀為矛盾

### 關鍵技能:
- 要求子代理輸出「主張 → 來源」對應(URL、文件名稱、引文)
- 將報告結構化,以區分穩定的發現與有爭議的發現
- 保留衝突的值並加上註記,再傳遞給協調者進行調和
- 納入發布日期以利正確的時間解讀
- 依類型呈現內容:財務資料以表格呈現、新聞以散文呈現、技術發現以結構化清單呈現

---

# 實作練習

## 練習 1:具升級邏輯的多工具代理

**目標:** 設計一個整合工具、具結構化錯誤處理與升級機制的代理迴圈。

**步驟:**
1. 定義 3–4 個 MCP 工具並附上詳細描述(包含兩個相似的工具以測試工具選擇)
2. 實作一個檢查 `stop_reason`(`"tool_use"` / `"end_turn"`)的代理迴圈
3. 加入結構化的錯誤回應:`errorCategory`、`isRetryable`、描述
4. 實作一個攔截器 hook,封鎖超過門檻的操作並轉送至升級流程
5. 以多面向的請求進行測試

**涵蓋領域:** 1(代理架構)、2(工具與 MCP)、5(上下文與可靠性)

---

## 練習 2:為團隊開發設定 Claude Code

**目標:** 設定 CLAUDE.md、自訂命令、特定路徑規則,以及 MCP 伺服器。

**步驟:**
1. 建立一個含通用標準的專案層級 CLAUDE.md
2. 在 `.claude/rules/` 建立帶有 YAML frontmatter 的檔案,對應不同的程式碼範圍(`paths: ["src/api/**/*"]`、`paths: ["**/*.test.*"]`)
3. 在 `.claude/skills/` 下建立一個專案技能,設定 `context: fork` 與 `allowed-tools`
4. 在 `.mcp.json` 中設定一個帶環境變數的 MCP 伺服器,並在 `~/.claude.json` 中加上個人覆寫設定
5. 在不同複雜度的任務上測試規劃模式與直接執行的差異

**涵蓋領域:** 3(Claude Code 設定)、2(工具與 MCP)

---

## 練習 3:結構化資料擷取管線

**目標:** JSON 結構描述、用於結構化輸出的 `tool_use`、驗證／重試迴圈、批次處理。

**步驟:**
1. 定義一個帶 JSON 結構描述的擷取工具(必填／選填欄位、含 "other" 的列舉、可為 null 的欄位)
2. 建立一個驗證迴圈:發生錯誤時,帶上文件、錯誤的擷取結果,以及具體的驗證錯誤進行重試
3. 為不同結構的文件加入少樣本範例
4. 透過 Message Batches API 進行批次處理:100 份文件,藉由 `custom_id` 處理失敗的項目
5. 轉送至真人處理:欄位層級的信心分數、文件類型分析

**涵蓋領域:** 4(提示工程)、5(上下文與可靠性)

---

## 練習 4:設計與除錯多代理研究管線

**目標:** 子代理編排、上下文傳遞、錯誤傳播,以及附帶來源追蹤的彙整。

**步驟:**
1. 一個協調者搭配 2 個以上的子代理(`allowedTools` 包含 `"Agent"`,考試指南中稱為 `"Task"`;上下文在提示中明確傳遞)
2. 在單一回應中透過多個 `Task` 呼叫平行執行子代理
3. 要求子代理產出結構化輸出:主張、引述、來源 URL、發布日期
4. 模擬子代理逾時:將結構化的錯誤上下文回傳給協調者,並以部分結果繼續執行
5. 以衝突資料進行測試:保留兩個數值並標註出處;將已確認與有爭議的發現分開

**涵蓋領域:** 1(代理架構)、2(工具與 MCP)、5(上下文與可靠性)

---

# 附錄:技術與概念

| 技術 | 重點面向 |
|---|---|
| **Claude Agent SDK** | AgentDefinition、代理迴圈、`stop_reason`、hooks(PostToolUse)、透過 Task(現為 Agent 工具)生成子代理、`allowedTools` |
| **模型上下文協定(MCP)** | MCP 伺服器、工具、資源、`isError`、工具描述、`.mcp.json`、環境變數 |
| **Claude Code** | CLAUDE.md 階層、帶 glob 模式的 `.claude/rules/`、`.claude/commands/`、含 SKILL.md 的 `.claude/skills/`、規劃模式、`/compact`、`--resume`、`fork_session`、權限規則、設定中的 hooks、`REVIEW.md` |
| **Claude Code CLI** | 用於非互動模式的 `-p` / `--print`、`--output-format json`、`--json-schema`、`--max-turns`、`--max-budget-usd`、`--system-prompt`、`--append-system-prompt`、`--fork-session` |
| **Claude API** | 帶 JSON 結構描述的 `tool_use`、`tool_choice`（"auto"／"any"／強制／"none"）、`stop_reason`、`max_tokens`、系統提示 |
| **Message Batches API** | 節省 50%、最長 24 小時視窗、`custom_id`、不支援多輪工具呼叫 |
| **JSON Schema** | 必填與選填、可為 null 的欄位、列舉型別、"other" + 細節、嚴格模式 |
| **Pydantic** | 結構描述驗證、語意錯誤、驗證／重試迴圈 |
| **內建工具** | Read、Write、Edit、Bash、Grep、Glob — 用途與選用標準 |
| **少樣本提示** | 針對不明確情境的目標式範例、對新模式的泛化 |
| **提示鏈接** | 循序分解為聚焦的多個階段 |
| **上下文視窗** | token 預算、漸進式摘要、「迷失在中間」、暫存檔(scratchpad)、滑動視窗、工具定義大小 |
| **工作階段管理** | 恢復、`fork_session`、具名工作階段、上下文隔離 |
| **信心校準** | 欄位層級評分、在已標註資料集上的校準、分層抽樣 |

---

# 範圍外主題

以下相鄰主題**不會**出現在考試中:

- 微調 Claude 模型或訓練自訂模型
- Claude API 驗證、計費或帳戶管理
- 在特定程式語言或框架中的詳細實作(超出工具／結構描述設定所需的範圍)
- 部署或託管 MCP 伺服器(基礎架構、網路、容器編排)
- Claude 的內部架構、訓練程序或模型權重
- Constitutional AI、RLHF 或安全訓練方法論
- 嵌入模型或向量資料庫的實作細節
- 電腦使用(瀏覽器自動化、桌面互動)
- 影像分析能力(Vision)
- 串流 API 或 server-sent events
- 速率限制、配額或詳細的 API 成本計算
- OAuth、API 金鑰輪替或驗證協定細節
- 雲端供應商專屬設定(AWS、GCP、Azure)
- 效能基準測試或模型比較指標
- 提示快取的實作細節(僅需知道其存在)
- token 計數演算法或 tokenization 細節

---

# 準備建議

1. **使用 Claude Agent SDK 建構一個代理** — 實作一個完整的代理迴圈,包含工具呼叫、錯誤處理與工作階段管理。練習子代理與明確的上下文傳遞。

2. **為真實專案設定 Claude Code** — 運用 CLAUDE.md 階層、`.claude/rules/` 中的路徑專屬規則、搭配 `context: fork` 與 `allowed-tools` 的技能,以及 MCP 伺服器整合。

3. **設計並測試 MCP 工具** — 撰寫能區分相似工具的描述、回傳帶有類別與重試旗標的結構化錯誤,並針對不明確的使用者請求進行測試。

4. **建構一個資料擷取管線** — 使用搭配 JSON 結構描述的 `tool_use`、驗證/重試迴圈、可選/可為 null 的欄位,以及透過 Message Batches API 的批次處理。

5. **練習提示工程** — 為不明確的情境加入少樣本範例、明確的審查標準,以及用於大型程式碼審查的多遍架構。

6. **研讀上下文管理模式** — 從冗長的輸出中擷取事實、使用暫存檔(scratchpad),並將探查工作委派給子代理以因應上下文限制。

7. **理解升級與人在迴路(human-in-the-loop)** — 何時該升級(政策缺口、使用者明確要求、無法取得進展)以及以信心為基礎的路由工作流程。

8. 在正式考試前先**做一份模擬考**。它使用相同的情境與格式。

---

<!-- claude-guides-cta -->
> **線上練習：** 在 [claude-guides.com](https://claude-guides.com/zh-tw/?utm_source=github&utm_medium=study_guide&utm_campaign=guide_zh-tw) 免費練習全部五項 Claude 認證考試的題目與限時模擬考試
