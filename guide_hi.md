# Claude Certified Architect — Foundations Certification

## स्टडी गाइड (आधिकारिक Exam Guide पर आधारित)

<!-- claude-guides-cta -->
> **ऑनलाइन अभ्यास करें:** Claude की पाँचों सर्टिफ़िकेशन परीक्षाओं के लिए मुफ़्त अभ्यास प्रश्न और टाइम्ड टेस्ट [claude-guides.com](https://claude-guides.com/hi/) पर · [60 प्रश्नों का प्रैक्टिकल टेस्ट](https://claude-guides.com/practice/?lang=hi#/ccar-f-practical)

---

## परिचय

**Claude Certified Architect — Foundations** सर्टिफिकेशन यह प्रमाणित करता है कि कोई विशेषज्ञ वास्तविक दुनिया के Claude-आधारित solutions लागू करते समय सही trade-off निर्णय ले सकता है। यह exam Claude Code, Claude Agent SDK, Claude API और Model Context Protocol (MCP) की बुनियादी समझ का आकलन करता है—ये वे मुख्य technologies हैं जिनसे Claude के साथ production applications बनाए जाते हैं।

Exam के प्रश्न वास्तविक industry scenarios पर आधारित हैं: customer support के लिए agentic systems बनाना, multi-agent research pipelines डिज़ाइन करना, Claude Code को CI/CD में integrate करना, developer productivity tools बनाना, और unstructured documents से structured data निकालना।

---

## लक्षित उम्मीदवार

आदर्श उम्मीदवार एक **solution architect** है जो Claude के साथ production applications डिज़ाइन और ship करता है। आपके पास इनके साथ कम से कम 6 महीने का hands-on अनुभव होना चाहिए:

- **Claude Agent SDK** — multi-agent orchestration, subagents को काम सौंपना (delegation), tool integration, lifecycle hooks
- **Claude Code** — CLAUDE.md, MCP servers, Agent Skills, planning mode
- **Model Context Protocol (MCP)** — backend integration के लिए tools और resources
- **Prompt engineering** — JSON schemas, few-shot examples, data extraction templates
- **Context windows** — लंबे documents के साथ काम, multi-agent context passing
- **CI/CD pipelines** — automated code review, test generation
- **Escalation और reliability** — error handling, human-in-the-loop

---

## Exam का प्रारूप

| पैरामीटर | मान |
|---|---|
| प्रश्न का प्रकार | Multiple choice (4 में से 1 सही) |
| स्कोरिंग | 100–1000 स्केल, पासिंग स्कोर **720** |
| अनुमान लगाने पर पेनल्टी | कोई नहीं (हर प्रश्न का उत्तर दें!) |
| Scenarios | 8 संभावित में से 4 (random रूप से चुने गए) |

---

## Exam की सामग्री: 5 Domains

| Domain | वेटेज |
|---|---|
| 1. Agent architecture और orchestration | **27%** |
| 2. Tool design और MCP integration | **18%** |
| 3. Claude Code configuration और workflows | **20%** |
| 4. Prompt engineering और structured output | **20%** |
| 5. Context management और reliability | **15%** |

---

## Exam Scenarios

### Scenario 1: Customer Support Agent
आप Claude Agent SDK का उपयोग करके returns, billing disputes और account से जुड़ी समस्याओं को संभालने वाला एक agent बनाते हैं। Agent MCP tools (`get_customer`, `lookup_order`, `process_refund`, `escalate_to_human`) का उपयोग करता है। लक्ष्य है उचित escalation के साथ 80%+ first-contact resolution।

### Scenario 2: Claude Code के साथ Code Generation
आप development को तेज़ करने के लिए Claude Code का उपयोग करते हैं: code generation, refactoring, debugging, documentation। आपको इसे custom slash commands और CLAUDE.md configuration के साथ integrate करना होगा, और समझना होगा कि planning mode कब उपयोग करना है।

### Scenario 3: Multi-Agent Research System
एक coordinator agent विशेषीकृत subagents को काम सौंपता है: web research, document analysis, synthesis और report generation। System को citations के साथ पूर्ण reports बनानी होती हैं।

### Scenario 4: Developer Productivity Tools
Agent engineers को अपरिचित codebases समझने, boilerplate code generate करने और रोज़मर्रा के कामों को automate करने में मदद करता है। Built-in tools (Read, Write, Bash, Grep, Glob) और MCP servers का उपयोग होता है।

### Scenario 5: Continuous Integration के लिए Claude Code
Automated code reviews, test generation और pull request feedback के लिए Claude Code को CI/CD pipeline में integrate करें। Prompts इस तरह डिज़ाइन होने चाहिए कि false positives कम से कम हों।

### Scenario 6: Structured Data Extraction
System unstructured documents से जानकारी निकालता है, JSON schemas से output को validate करता है और उच्च accuracy बनाए रखता है। इसे edge cases को सही ढंग से संभालना होगा।

### Scenario 7: Conversational AI Architecture Patterns
आप multi-turn conversational systems डिज़ाइन करते हैं, जिनमें शामिल हैं: context window management, turns के बीच instructions का बने रहना (instruction persistence), memory strategies, सुरक्षित execution के लिए tool design, और अस्पष्ट या परस्पर-विरोधी user inputs को संभालना।

### Scenario 8: Agentic AI Tools *(सामग्री उपलब्ध नहीं — इसे भरने में हमारी मदद करें!)*
इस scenario की जानकारी exam देने वाले उम्मीदवारों ने दी है, लेकिन यह अभी इस गाइड में शामिल नहीं है।

---

# आधिकारिक Documentation

| Resource | URL |
|---|---|
| **Claude API — Messages** | https://platform.claude.com/docs/en/api/messages |
| **Claude API — Tool Use** | https://platform.claude.com/docs/en/build-with-claude/tool-use |
| **Claude API — Message Batches** | https://platform.claude.com/docs/en/build-with-claude/message-batches |
| **Claude Agent SDK — Overview** | https://platform.claude.com/docs/en/agent-sdk/overview |
| **Claude Agent SDK — Hooks** | https://platform.claude.com/docs/en/agent-sdk/hooks |
| **Claude Agent SDK — Subagents** | https://platform.claude.com/docs/en/agent-sdk/subagents |
| **Claude Agent SDK — Sessions** | https://platform.claude.com/docs/en/agent-sdk/sessions |
| **Model Context Protocol (MCP)** | https://modelcontextprotocol.io/ |
| **MCP — Tools** | https://modelcontextprotocol.io/docs/concepts/tools |
| **MCP — Resources** | https://modelcontextprotocol.io/docs/concepts/resources |
| **MCP — Servers** | https://modelcontextprotocol.io/docs/concepts/servers |
| **Claude Code — Documentation** | https://code.claude.com/docs/en/overview |
| **Claude Code — CLAUDE.md और Memory** | https://code.claude.com/docs/en/memory |
| **Claude Code — Skills (slash commands सहित)** | https://code.claude.com/docs/en/skills |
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

# भाग I: सैद्धांतिक आधार

यह भाग वह सारा सिद्धांत कवर करता है जिसकी आपको exam सफलतापूर्वक पास करने के लिए ज़रूरत है। सामग्री exam domains के बजाय technologies और concepts के अनुसार व्यवस्थित है—इससे आपको हर विषय की गहरी समझ बनाने में मदद मिलती है।

---

# अध्याय 1: Claude API — Model के साथ Interaction की बुनियादी बातें

> Documentation: [Messages API](https://platform.claude.com/docs/en/api/messages) | [Prompt Engineering](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/overview)

## 1.1 API Request की संरचना

Claude API एक request–response model पर काम करता है। Claude Messages API की हर request में शामिल होता है:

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

**मुख्य fields:**
- `model` — model का चयन (`claude-opus-4-6`, `claude-sonnet-4-6`, `claude-haiku-4-5`)
- `max_tokens` — response में tokens की अधिकतम संख्या
- `system` — system prompt (model का व्यवहार तय करता है)
- `messages` — बातचीत का इतिहास (coherence बनाए रखने के लिए **आपको पूरा इतिहास भेजना होगा**)
- `tools` — उपलब्ध tools की definitions
- `tool_choice` — tool चुनने की रणनीति

## 1.2 Message Roles

`messages` array में दो conversational roles और एक instructional role होते हैं:
- `user` — user के messages, जिनमें tool results भी शामिल हैं (ये `user`-role message के अंदर `tool_result` content block के रूप में भेजे जाते हैं, अलग `tool` role के रूप में नहीं)
- `assistant` — model के responses (इतिहास भेजते समय शामिल किए जाते हैं), जिनमें tool use requests (`tool_use` content blocks) भी शामिल हैं
- `system` — इसे top-level `system` field से सेट किया जा सकता है (पहले turn से लागू होता है) या `messages` के अंदर `{"role": "system", ...}` के रूप में inline (उस बिंदु से आगे लागू होता है, placement नियमों के अधीन — नीचे देखें)

Tool results किसी role: `"tool"` message के रूप में नहीं भेजे जाते। इन्हें एक `user`-role message के रूप में भेजा जाता है जिसके content में `tool_result` content block होता है:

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

`system` केवल top-level `system` parameter के रूप में ही नहीं, बल्कि सीधे `messages` array में एक role के रूप में भी आ सकता है। इसका उद्देश्य बातचीत के बीच में instructions जोड़ना है, बिना top-level `system` field से बने cached prefix को अमान्य किए। इसके placement के विशेष नियम हैं:
- यह किसी `user` turn (जिसमें `tool_result` blocks वाला turn भी शामिल है) या server tool use पर ख़त्म होने वाले `assistant` turn के ठीक बाद आना चाहिए।
- यह किसी `assistant` turn से पहले आना चाहिए या array के अंत में होना चाहिए।
- यह किसी `tool_use` block और उसके `tool_result` के बीच नहीं आ सकता—ऐसा करने पर 400 error मिलता है।
- बाद वाले `system` messages (बातचीत के बीच वाले भी) पहले वाले messages और top-level `system` field पर, आगे आने वाले turns के लिए, प्राथमिकता रखते हैं।

**अत्यंत महत्वपूर्ण:** हर API request पर आपको **बातचीत का पूरा इतिहास** भेजना होगा। Model requests के बीच state नहीं रखता—हर call स्वतंत्र होती है।

## 1.3 Response में `stop_reason` Field

Claude API के response में `stop_reason` शामिल होता है, जो बताता है कि model ने generate करना क्यों रोका:

| मान | विवरण | कार्रवाई |
|---|---|---|
| `"end_turn"` | Model ने अपना response पूरा कर लिया | User को परिणाम दिखाएँ |
| `"tool_use"` | Model कोई tool call करना चाहता है | Tool execute करें और परिणाम वापस भेजें |
| `"max_tokens"` | Token limit पूरी हो गई | Response अधूरा (truncated) है; limit बढ़ाने की ज़रूरत हो सकती है |
| `"stop_sequence"` | कोई stop sequence मिला | अपने application logic के अनुसार संभालें |

Agentic systems के लिए `"tool_use"` और `"end_turn"` सबसे महत्वपूर्ण हैं—यही agent loop को नियंत्रित करते हैं।

## 1.4 System Prompt

System prompt एक विशेष instruction है जो context और व्यवहार के नियम तय करता है। यह:
- `messages` array का हिस्सा नहीं है; इसे अलग से `system` field में भेजा जाता है
- User messages पर प्राथमिकता रखता है
- एक बार load होता है और पूरी बातचीत में लागू रहता है
- Role, constraints और output format तय करने के लिए उपयोग होता है

**Exam के लिए महत्वपूर्ण:** system prompt की शब्दावली अनचाहे tool associations पैदा कर सकती है। उदाहरण के लिए, "हमेशा customer को verify करें" जैसा instruction model से `get_customer` का ज़रूरत से ज़्यादा उपयोग करवा सकता है, तब भी जब इसकी आवश्यकता न हो।

## 1.5 Context Window

Context window टेक्स्ट (tokens में) की वह कुल मात्रा है जिसे model एक बार में process कर सकता है। इसमें शामिल हैं:
- System prompt
- Messages का पूरा इतिहास
- Tool definitions
- Tool results

**Context window की मुख्य समस्याएँ:**

1. **Lost-in-the-middle effect:** models लंबे input की शुरुआत और अंत की जानकारी को भरोसेमंद तरीके से process करते हैं, लेकिन बीच के details छूट सकते हैं। उपाय: मुख्य जानकारी शुरुआत या अंत के पास रखें।

2. **Tool results का जमा होना:** हर tool call context में output जोड़ती है। अगर कोई tool 40+ fields लौटाता है लेकिन केवल 5 काम के हैं, तो context का अधिकांश हिस्सा बर्बाद होता है।

3. **Progressive summarization:** इतिहास को compress करते समय संख्यात्मक मान, प्रतिशत और तारीखें अक्सर खो जाती हैं और अस्पष्ट हो जाती हैं ("लगभग", "करीब", "कुछ")।

---

# अध्याय 2: Tools और `tool_use`

> Documentation: [Tool Use](https://platform.claude.com/docs/en/build-with-claude/tool-use)

## 2.1 `tool_use` क्या है

`tool_use` एक mechanism है जो Claude को external functions call करने देता है। Model सीधे code नहीं चलाता—वह एक structured tool call request generate करता है; आपका code उसे execute करता है और परिणाम वापस भेजता है।

## 2.2 Tool Definition

हर tool को एक JSON schema से define किया जाता है:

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

**Tool description के अत्यंत महत्वपूर्ण पहलू:**

1. **Description ही चयन का मुख्य mechanism है।** LLM tools को उनके descriptions के आधार पर चुनता है। बहुत छोटे descriptions ("Customer की जानकारी लाता है") से tools के overlap होने पर गलतियाँ होती हैं।

2. **Description में शामिल करें:**
   - Tool क्या करता है और क्या लौटाता है
   - Input formats और उदाहरण मान
   - Edge cases और constraints
   - इस tool को मिलते-जुलते विकल्पों की तुलना में कब उपयोग करना है

3. **बचें:** अलग-अलग tools के एक जैसे या overlapping descriptions से। अगर `analyze_content` और `analyze_document` के descriptions लगभग एक जैसे हैं, तो model इन्हें आपस में confuse करेगा।

4. **Built-in tools बनाम MCP tools:** agents मिलती-जुलती functionality वाले MCP tools की तुलना में built-in tools (Read, Grep) को प्राथमिकता दे सकते हैं। इसे रोकने के लिए MCP tool descriptions को मज़बूत बनाएँ—ठोस फ़ायदे, unique data, या ऐसा context highlight करें जो built-in tools नहीं दे सकते।

## 2.3 `tool_choice` Parameter

`tool_choice` नियंत्रित करता है कि model tools कैसे चुनता है:

| मान | व्यवहार | कब उपयोग करें |
|---|---|---|
| `{"type": "auto"}` | Model तय करता है कि tool call करना है या text में जवाब देना है | ज़्यादातर मामलों के लिए default |
| `{"type": "any"}` | Model को कोई न कोई tool **ज़रूर** call करना होगा | जब आपको structured output की गारंटी चाहिए |
| `{"type": "tool", "name": "extract_metadata"}` | Model को एक विशेष tool **ज़रूर** call करना होगा | जब आपको forced पहला कदम / execution order चाहिए |

**महत्वपूर्ण scenarios:**
- `tool_choice: "any"` + कई extraction tools → model सबसे उपयुक्त tool चुनता है, फिर भी आपको structured output मिलता है
- Forced selection → जब आपको किसी विशेष पहली action की गारंटी चाहिए (जैसे enrichment से पहले `extract_metadata`)

## 2.4 Structured Output के लिए JSON Schemas

JSON schemas के साथ `tool_use` का उपयोग Claude से structured output पाने का **सबसे भरोसेमंद** तरीका है। यह:
- Syntactically valid JSON की गारंटी देता है (कोई missing braces नहीं, कोई trailing commas नहीं)
- ज़रूरी संरचना लागू करता है (required fields मौजूद रहते हैं)
- Semantic सटीकता की गारंटी **नहीं** देता (मान फिर भी गलत हो सकते हैं)

**Schema design — मुख्य सिद्धांत:**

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
      "minimum": 0,
      "maximum": 1
    },
    "optional_field": {
      "type": ["string", "null"],
      "description": "Null if the information was not found in the source"
    }
  },
  "required": ["category", "severity"]
}
```

**Schema design के नियम:**
1. **Required बनाम optional:** fields को required तभी mark करें जब जानकारी हमेशा उपलब्ध हो। Required fields data न होने पर model को मान गढ़ने (fabricate करने) के लिए मजबूर करते हैं।
2. **Nullable fields:** जो जानकारी अनुपस्थित हो सकती है उसके लिए `"type": ["string", "null"]` का उपयोग करें। Model hallucinate करने के बजाय `null` लौटा सकता है।
3. **`"other"` वाले Enums:** अपनी पहले से तय categories से बाहर के data को खोने से बचाने के लिए `"other"` + एक detail string जोड़ें।
4. **Enum `"unclear"`:** उन मामलों के लिए जहाँ model भरोसे के साथ category नहीं चुन पाता—ईमानदार `"unclear"` गलत category से बेहतर है।

## 2.5 Syntax बनाम Semantic Errors

| Error का प्रकार | उदाहरण | समाधान |
|---|---|---|
| **Syntax** | Invalid JSON, गलत field type | JSON schema के साथ `tool_use` (पूरी तरह ख़त्म करता है) |
| **Semantic** | Totals मेल नहीं खाते, मान गलत field में, hallucination | Validation checks, feedback के साथ retry, self-correction |

---

# अध्याय 3: Claude Agent SDK — Agentic Systems बनाना

> Documentation: [Agent SDK](https://platform.claude.com/docs/en/agent-sdk/overview) | [Hooks](https://platform.claude.com/docs/en/agent-sdk/hooks) | [Subagents](https://platform.claude.com/docs/en/agent-sdk/subagents) | [Sessions](https://platform.claude.com/docs/en/agent-sdk/sessions)

## 3.1 Agentic Loop क्या है

Agentic loop स्वायत्त (autonomous) task execution का मुख्य pattern है। Model केवल जवाब नहीं देता—वह actions का एक क्रम पूरा करता है:

```
1. Send a request to Claude with tools
2. Receive a response
3. Check stop_reason:
   - "tool_use" -> execute the tool, append the result to history, go back to step 1
   - "end_turn" -> the task is complete, show the result to the user
4. Repeat until completion
```

**यह एक model-driven approach है:** Claude context और पिछले tool results के आधार पर तय करता है कि अगला कौन-सा tool call करना है। यह hard-coded decision trees से अलग है, जहाँ actions का क्रम पहले से तय होता है।

**Anti-patterns (इनसे बचें):**
- Completion पहचानने के लिए assistant के text को parse करना ("Task completed")
- किसी मनमानी iteration limit (जैसे `max_iterations=5`) को रुकने की मुख्य शर्त बनाना
- Assistant ने text content दिया या नहीं, इसे completion का संकेत मानना

**सही approach:** completion का एकमात्र भरोसेमंद संकेत `stop_reason == "end_turn"` है।

## 3.2 `AgentDefinition` Configuration

`AgentDefinition` Claude Agent SDK में agent का configuration object है:

```python
agent = AgentDefinition(
    name="customer_support",
    description="Handles customer requests for returns and order issues",
    system_prompt="You are a customer support agent...",
    allowed_tools=["get_customer", "lookup_order", "process_refund", "escalate_to_human"],
    # For a coordinator:
    # allowed_tools=["Task", "get_customer", ...]
)
```

**मुख्य parameters:**
- `name` / `description` — agent की पहचान और विवरण
- `system_prompt` — instructions वाला system prompt
- `allowed_tools` — अनुमत tools की सूची (principle of least privilege)

## 3.3 Hub-and-Spoke: Coordinator और Subagents

Multi-agent architecture आमतौर पर hub-and-spoke topology के रूप में बनाया जाता है:

```
         Coordinator
        /     |      \
   Subagent1  Subagent2  Subagent3
    (search)   (analysis)   (synthesis)
```

**Coordinator की ज़िम्मेदारियाँ:**
- Task को subtasks में बाँटना (decomposition)
- तय करना कि कौन-से subagents चाहिए (dynamic selection)
- Subagents को काम सौंपना
- परिणामों को एकत्र और validate करना
- Errors और retries संभालना
- User तक परिणाम पहुँचाना

**महत्वपूर्ण सिद्धांत: subagents का context अलग (isolated) होता है।**
- Subagents coordinator के बातचीत के इतिहास को अपने-आप inherit **नहीं** करते
- सारा ज़रूरी context subagent prompt में **स्पष्ट रूप से पास** करना होगा
- Subagents calls के बीच memory साझा नहीं करते
- सारा communication coordinator के माध्यम से होता है (observability और error control के लिए)

## 3.4 Subagents बनाने के लिए `Task` Tool

Subagents `Task` tool के ज़रिए spawn किए जाते हैं:

```python
# The coordinator's allowedTools must include "Task"
coordinator_agent = AgentDefinition(
    allowed_tools=["Task", "get_customer"]
)
```

**स्पष्ट रूप से context पास करना अनिवार्य है:**

```
# Bad: the subagent has no context
Task: "Analyze the document"

# Good: full context in the prompt
Task: "Analyze the following document.
Document: [full document text]
Prior search results: [web search results]
Output format requirements: [schema]"
```

**Parallel spawning:** coordinator एक ही response में कई `Task` call कर सकता है—subagents parallel में चलते हैं:

```
# One coordinator response contains:
Task 1: "Search for articles about X"
Task 2: "Analyze document Y"
Task 3: "Search for articles about Z"
# All three run concurrently
```

## 3.5 Agent SDK में Hooks

Hooks agent lifecycle के विशेष बिंदुओं पर interception और transformation की सुविधा देते हैं।

**PostToolUse** किसी tool result को model तक पहुँचने से पहले intercept करता है:

```python
# Example: normalize date formats from different MCP tools
@hook("PostToolUse")
def normalize_dates(tool_result):
    # Convert Unix timestamp -> ISO 8601
    # Convert "Mar 5, 2025" -> "2025-03-05"
    return normalized_result
```

**Outgoing-call interception hook** policy का उल्लंघन करने वाली actions को रोकता है:

```python
# Example: block refunds above $500
@hook("PreToolUse")
def enforce_refund_limit(tool_call):
    if tool_call.name == "process_refund" and tool_call.args.amount > 500:
        return redirect_to_escalation(tool_call)
```

**मुख्य अंतर: hooks बनाम prompt instructions**

| विशेषता | Hooks | Prompt instructions |
|---|---|---|
| गारंटी | **Deterministic** (100%) | **Probabilistic** (>90%, लेकिन 100% नहीं) |
| कब उपयोग करें | महत्वपूर्ण business rules, financial operations, compliance | सामान्य प्राथमिकताएँ, सुझाव, formatting |
| उदाहरण | $500 से ज़्यादा के refunds को रोकना | "Escalate करने से पहले हल करने की कोशिश करें" |

**नियम:** जब विफलता के financial, legal या safety परिणाम हों—hooks का उपयोग करें, prompts का नहीं।

# अध्याय 4: Model Context Protocol (MCP)

> Documentation: [MCP](https://modelcontextprotocol.io/) | [Tools](https://modelcontextprotocol.io/docs/concepts/tools) | [Resources](https://modelcontextprotocol.io/docs/concepts/resources) | [Servers](https://modelcontextprotocol.io/docs/concepts/servers)

## 4.1 MCP क्या है

Model Context Protocol (MCP) external systems को Claude से जोड़ने का एक open protocol है। MCP तीन मुख्य resource types define करता है:

1. **Tools** — functions जिन्हें agent actions करने के लिए call कर सकता है (CRUD operations, API calls, command execution)
2. **Resources** — data जिसे agent context के लिए पढ़ सकता है (documentation, database schemas, content catalogs)
3. **Prompts** — आम कामों के लिए पहले से तय prompt templates

## 4.2 MCP Servers

MCP server एक process है जो MCP protocol लागू करता है और tools/resources उपलब्ध कराता है। जब आप किसी MCP server से connect करते हैं:
- सभी tools अपने-आप discover हो जाते हैं
- सभी connected servers के tools एक साथ उपलब्ध होते हैं
- Tool descriptions तय करते हैं कि model उनका उपयोग कैसे करेगा

## 4.3 MCP Servers को Configure करना

**Project configuration (`.mcp.json`)** — team के उपयोग के लिए:

```json
{
  "mcpServers": {
    "github": {
      "command": "npx",
      "args": ["-y", "@modelcontextprotocol/server-github"],
      "env": {
        "GITHUB_TOKEN": "${GITHUB_TOKEN}"
      }
    },
    "jira": {
      "command": "npx",
      "args": ["-y", "mcp-server-jira"],
      "env": {
        "JIRA_TOKEN": "${JIRA_TOKEN}"
      }
    }
  }
}
```

**मुख्य बिंदु:**
- `.mcp.json` project root में रखी जाती है और version control में manage होती है
- Secrets के लिए environment variables (`${GITHUB_TOKEN}`) का उपयोग होता है—tokens ख़ुद commit नहीं किए जाते
- Project के सभी contributors के लिए उपलब्ध

**User configuration (`~/.claude.json`)** — personal/experimental servers के लिए:
- User की home directory में रखी जाती है
- Version control से साझा नहीं होती
- निजी प्रयोगों और testing के लिए उपयुक्त

**Servers का चयन:**
- Standard integrations (Jira, GitHub, Slack) के लिए मौजूदा community MCP servers को प्राथमिकता दें
- अपने ख़ुद के servers केवल unique, team-specific workflows के लिए बनाएँ

## 4.4 MCP में `isError` Flag

जब किसी MCP tool में error आता है, तो वह response में `isError: true` का उपयोग करता है। यह agent को संकेत देता है कि call विफल रही।

**Structured error (अच्छा):**

```json
{
  "isError": true,
  "content": {
    "errorCategory": "transient",
    "isRetryable": true,
    "message": "The service is temporarily unavailable. Timeout while calling the orders API.",
    "attempted_query": "order_id=12345",
    "partial_results": null
  }
}
```

**Generic error (anti-pattern):**

```json
{
  "isError": true,
  "content": "Operation failed"
}
```

Generic error agent को निर्णय लेने के लिए कोई जानकारी नहीं देता—क्या उसे retry करना चाहिए, query बदलनी चाहिए, या escalate करना चाहिए?

## 4.5 MCP Resources

Resources वह data है जिसे agent बिना कोई action लिए context पाने के लिए माँग सकता है:

- Content catalogs (जैसे project के सभी tasks की सूची, hierarchical navigation)
- Database schemas (data की संरचना समझना)
- Documentation (API references, internal guides)
- Issue/task summaries

**Resources का फ़ायदा:** agent को यह समझने के लिए exploratory tool calls की ज़रूरत नहीं पड़ती कि कौन-सा data मौजूद है। Resource तुरंत एक "नक्शा" दे देता है।

---

# अध्याय 5: Claude Code — Configuration और Workflows

> Documentation: [Claude Code](https://code.claude.com/docs/en/overview) | [Memory / CLAUDE.md](https://code.claude.com/docs/en/memory) | [Skills](https://code.claude.com/docs/en/skills) | [MCP](https://code.claude.com/docs/en/mcp) | [Hooks](https://code.claude.com/docs/en/hooks) | [Sub-agents](https://code.claude.com/docs/en/sub-agents) | [GitHub Actions](https://code.claude.com/docs/en/github-actions) | [Headless](https://code.claude.com/docs/en/headless)

## 5.1 CLAUDE.md का Hierarchy

CLAUDE.md, Claude Code के लिए instruction file(s) है। इसका तीन-स्तरीय hierarchy है:

```
1. User-level: ~/.claude/CLAUDE.md
   - Applies only to that user
   - NOT shared via VCS
   - Personal preferences and working style

2. Project-level: .claude/CLAUDE.md or a root CLAUDE.md
   - Applies to all project contributors
   - Managed via VCS
   - Coding standards, testing standards, architectural decisions

3. Directory-level: CLAUDE.md in subdirectories
   - Applies when working with files in that directory
   - Conventions specific to that part of the codebase
```

संक्षेप में: **User-level** केवल उस user पर लागू होता है और VCS से साझा नहीं होता; **Project-level** सभी contributors पर लागू होता है और VCS में रहता है; **Directory-level** उस directory की files पर काम करते समय लागू होता है।

**आम गलती:** team के नए सदस्य को project instructions नहीं मिलते, क्योंकि उन्हें `.claude/CLAUDE.md` (project-level) के बजाय `~/.claude/CLAUDE.md` (user-level) में रखा गया था।

## 5.2 `@path` Syntax (File Imports)

CLAUDE.md `@path` का उपयोग करके external files को reference कर सकता है, जिससे configuration modular बनता है:

```markdown
# Project CLAUDE.md

Coding standards are described in @./standards/coding-style.md
Test requirements are in @./standards/testing-requirements.md
Project overview is in @README.md and dependencies are in @package.json
```

**`@path` के नियम:**
- File path से ठीक पहले `@` लगाएँ (बीच में space नहीं)
- Relative और absolute दोनों paths supported हैं
- Relative paths उस file के सापेक्ष resolve होते हैं जिसमें import लिखा है
- Imports की अधिकतम nesting depth 5 है

इससे duplication से बचाव होता है और हर package केवल अपने काम के standards शामिल कर पाता है।

## 5.3 `.claude/rules/` Directory

`.claude/rules/` एक बड़े monolithic CLAUDE.md का विकल्प है, जिसका उपयोग rules को विषय के अनुसार व्यवस्थित करने के लिए होता है:

```
.claude/rules/
  testing.md          -- testing conventions
  api-conventions.md  -- API conventions
  deployment.md       -- deployment rules
  react-patterns.md   -- React patterns
```

**मुख्य विशेषता: conditional loading के लिए `paths` के साथ YAML frontmatter:**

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

**यह कैसे काम करता है:**
- कोई rule **केवल** तब load होता है जब Claude Code `paths` pattern से match करने वाली file edit करता है
- इससे context और tokens बचते हैं—अप्रासंगिक rules load नहीं होते
- Glob patterns से आप conventions को file type के अनुसार लागू कर सकते हैं, location चाहे जो हो (codebase में बिखरे tests के लिए आदर्श)

**`paths` वाले `.claude/rules/` बनाम directory-level CLAUDE.md कब उपयोग करें:**
- `paths` वाला `.claude/rules/` — जब conventions कई directories में फैली files पर लागू हों (tests, migrations)
- Directory-level CLAUDE.md — जब conventions किसी विशेष directory से जुड़ी हों और कहीं और ज़रूरी न हों

## 5.4 Custom Slash Commands और Skills

> **नोट:** Claude Code के मौजूदा version में custom commands (`.claude/commands/`) को skills (`.claude/skills/`) के साथ एकीकृत कर दिया गया है। दोनों formats `/name` commands बनाते हैं। Exam guide `.claude/commands/` का उल्लेख करता है—यह format अभी भी supported है।

Slash commands दोबारा उपयोग होने वाले prompt templates हैं, जिन्हें `/name` से invoke किया जाता है:

**`.claude/commands/` format (legacy, supported):**

```
.claude/commands/
  review.md        -- /review -- standard code review
  test-gen.md      -- /test-gen -- test generation
```

**`.claude/skills/` format (मौजूदा):**

```
.claude/skills/
  review/SKILL.md  -- /review -- with frontmatter configuration
  test-gen/SKILL.md
```

**Project commands** (`.claude/commands/` या `.claude/skills/`):
- VCS में रखे जाते हैं और repo clone करने पर सभी को उपलब्ध होते हैं
- पूरी team में एक जैसे workflows सुनिश्चित करते हैं

**User commands** (`~/.claude/commands/` या `~/.claude/skills/`):
- निजी commands जो VCS से साझा नहीं होते
- व्यक्तिगत workflows के लिए

## 5.5 Skills — `.claude/skills/`

Skills उन्नत commands हैं जिन्हें SKILL.md frontmatter से configure किया जाता है:

```yaml
---
context: fork
allowed-tools: ["Read", "Grep", "Glob"]
argument-hint: "Path to the directory to analyze"
---

Analyze the code structure in the specified directory.
Output a report on dependencies and architectural patterns.
```

**Frontmatter parameters:**

| Parameter | विवरण |
|---|---|
| `context: fork` | Skill को एक isolated subagent में चलाता है। लंबा (verbose) output मुख्य session को प्रदूषित नहीं करता |
| `allowed-tools` | उपलब्ध tools को सीमित करता है (security—जैसे, अनुमति न होने पर skill files delete नहीं कर सकती) |
| `argument-hint` | Hint जो बिना parameters के invoke करने पर argument माँगता है |

**Skill बनाम CLAUDE.md कब उपयोग करें:**
- **Skill** — किसी विशेष काम के लिए ज़रूरत पर invoke (review, analysis, generation)
- **CLAUDE.md** — हमेशा load रहने वाले सामान्य standards और conventions

**Personal skills (`~/.claude/skills/`):**
- अलग नामों से अपने निजी variants बनाएँ ताकि teammates प्रभावित न हों

## 5.6 Planning Mode बनाम Direct Execution

**Planning mode:**
- Model केवल जाँच और योजना बनाता है; कोई बदलाव नहीं करता
- Codebase explore करने के लिए Read, Grep, Glob का उपयोग करता है
- एक implementation plan बनाता है जिसे user approve करता है
- बिना side effects के सुरक्षित exploration

**Planning mode कब उपयोग करें:**
- बड़े बदलाव (दर्जनों files)
- कई संभावित approaches (microservices: boundaries कैसे तय करें?)
- Architectural निर्णय (कौन-सा framework? कैसी संरचना?)
- अपरिचित codebase (बदलने से पहले समझना ज़रूरी है)
- 45+ files को प्रभावित करने वाले library migrations

**Direct execution कब उपयोग करें:**
- स्पष्ट stack trace वाले single-file fixes
- एक validation check जोड़ना
- अच्छी तरह समझे गए, स्पष्ट बदलाव

**संयुक्त approach:**
1. जाँच और design के लिए planning mode
2. User plan approve करता है
3. Approved plan लागू करने के लिए direct execution

**Explore subagent** — codebase explore करने के लिए एक विशेष subagent:
- Verbose output को मुख्य context से अलग रखता है
- केवल एक summary लौटाता है
- Multi-phase कामों में context window ख़त्म होने से बचाता है

## 5.7 `/compact` Command

`/compact` context को compress करने का एक built-in command है:
- खाली जगह बनाने के लिए पिछले इतिहास का summary बनाता है
- लंबे investigation sessions में उपयोग होता है जब context verbose tool output से भर जाता है
- जोखिम: summarization के दौरान सटीक संख्यात्मक मान, तारीखें और विशेष details खो सकते हैं

## 5.8 `/memory` Command

`/memory` sessions के बीच memory manage करने का एक built-in command है:
- `CLAUDE.md` file को editing के लिए खोलता है, जिससे आप notes, preferences और context save कर सकते हैं
- जानकारी sessions के बीच बनी रहती है और startup पर अपने-आप load होती है
- Project conventions, user preferences, अक्सर उपयोग होने वाले commands और मौजूदा काम का context रखने के लिए उपयोगी
- हर session में वही instructions दोबारा समझाने का विकल्प

## 5.9 CI/CD के लिए Claude Code CLI

**`-p` (या `--print`) flag:**

```bash
claude -p "Analyze this pull request for security issues"
```

- Non-interactive mode: prompt process करता है, stdout पर print करता है, और बंद हो जाता है
- User input का इंतज़ार नहीं करता
- CI/CD pipelines में Claude चलाने का एकमात्र सही तरीका

**CI के लिए structured output:**

```bash
claude -p "Review this PR" --output-format json --json-schema '{"type":"object",...}'
```

- `--output-format json` — JSON में output
- `--json-schema` — output को एक schema के विरुद्ध validate करना
- परिणाम को parse करके PR पर inline comments अपने-आप post किए जा सकते हैं

**Session context isolation:**
जिस Claude session ने code generate किया है, वह अक्सर उसे review करने में कम प्रभावी होता है (model अपना reasoning context बनाए रखता है और अपने ही निर्णयों पर सवाल उठाने की संभावना कम होती है)। Review के लिए एक स्वतंत्र instance का उपयोग करें।

**Duplicate comments से बचाव:**
नए commits के बाद दोबारा review करते समय, पिछले review के परिणाम context में शामिल करें और Claude को केवल नई या अनसुलझी समस्याएँ report करने का निर्देश दें।

## 5.10 `fork_session` और Session Management

**`--resume <session-name>`** किसी नाम वाले session को फिर से शुरू करता है:

```bash
claude --resume investigation-auth-bug
```

- Save किए गए context के साथ पिछली बातचीत जारी रखता है
- कई sessions में चलने वाली लंबी जाँच के लिए उपयोगी
- जोखिम: अगर पिछले session के बाद files बदल गई हैं, तो tool results पुराने (stale) हो सकते हैं

**`fork_session`** साझा context से एक स्वतंत्र branch बनाता है:

```
Codebase investigation
         |
    fork_session
    /           \
Approach A:      Approach B:
Redux            Context API
```

- दोनों forks branch point तक का context inherit करते हैं
- उसके बाद वे स्वतंत्र रूप से अलग-अलग चलते हैं
- Approaches या testing strategies की तुलना करने के लिए उपयोगी

**Resume करने के बजाय नया session कब शुरू करें:**
- Tool results पुराने हो गए हैं (files बदल गई हैं)
- बहुत समय बीत गया है और context कमज़ोर हो गया है
- पुराने tool data के साथ resume करने से बेहतर है कि "हमने जो पाया उसका संक्षिप्त सारांश यह है: ..." से नई शुरुआत करें

---

# अध्याय 6: Prompt Engineering — उन्नत तकनीकें

> Documentation: [Prompt Engineering](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/overview) | [Anthropic Cookbook](https://github.com/anthropics/anthropic-cookbook)

## 6.1 Few-shot Prompting

Few-shot prompting का मतलब है अपेक्षित व्यवहार दिखाने के लिए prompt में 2–4 input/output उदाहरण शामिल करना।

**Few-shot textual descriptions से ज़्यादा प्रभावी क्यों है:**
- "ज़्यादा सटीक रहो" जैसा अस्पष्ट instruction कई तरह से समझा जा सकता है
- एक उदाहरण अपेक्षित format और decision logic को बिना किसी अस्पष्टता के दिखाता है
- Model pattern को नए मामलों पर लागू (generalize) करता है (वह केवल उदाहरणों को दोहराता नहीं)

**Few-shot उदाहरणों के प्रकार और उन्हें कब उपयोग करें:**

1. **अस्पष्ट scenarios के लिए उदाहरण:**

```
Request: "My order is broken"
Action: Call get_customer -> lookup_order -> check status.
Rationale: “broken” may mean a damaged item; you need order details.

Request: "Get me a manager"
Action: Immediately call escalate_to_human.
Rationale: The customer explicitly requests a human. Do not attempt to solve autonomously.
```

2. **Output formatting के लिए उदाहरण:**

```
Finding example:
{
  "location": "src/auth/login.ts:42",
  "issue": "SQL injection in the username parameter",
  "severity": "critical",
  "suggested_fix": "Use a parameterized query"
}
```

3. **स्वीकार्य बनाम समस्याग्रस्त code को अलग करने के लिए उदाहरण:**

```
// Acceptable (do not flag):
const items = data.filter(x => x.active);

// Problem (flag):
const items = data.filter(x => x.active == true); // Use strict equality ===
```

4. **अलग-अलग document formats से extraction के लिए उदाहरण:**

```
Document with inline citations:
"As shown in the study (Smith, 2023), the rate is 42%."
-> {"value": "42%", "source": "Smith, 2023", "type": "inline_citation"}

Document with bibliography references:
"The rate is 42%. [1]"
-> {"value": "42%", "source": "reference_1", "type": "bibliography"}
```

5. **अनौपचारिक मापों (informal measurements) के लिए उदाहरण:**

```
Text: "about two handfuls of rice"
-> {"amount": "~100g", "original_text": "two handfuls", "precision": "approximate"}

Text: "a pinch of salt"
-> {"amount": "~1g", "original_text": "a pinch", "precision": "approximate"}
```

Few-shot विशेष रूप से अनौपचारिक और non-standard माप इकाइयों को निकालने में प्रभावी है, जो केवल rule-based instructions के लिए बहुत विविध होती हैं।

**Prompts में format normalization के नियम:**
Structured output के लिए strict JSON schemas का उपयोग करते समय, prompt में normalization नियम जोड़ें:

```
Normalization:
- Dates: always ISO 8601 (YYYY-MM-DD); "yesterday" -> compute an absolute date
- Currency: numeric amount + currency code; "five bucks" -> {"amount": 5, "currency": "USD"}
- Percentages: decimal fraction; "half" -> 0.5
```

इससे ऐसे semantic errors से बचाव होता है जहाँ JSON syntactically valid होता है लेकिन मान असंगत होते हैं।

## 6.2 स्पष्ट मानदंड बनाम अस्पष्ट Instructions

**खराब (अस्पष्ट):**

```
Check code comments for accuracy.
Be conservative—report only high-confidence findings.
```

**अच्छा (स्पष्ट मानदंड):**

```
Flag a comment as problematic ONLY if:
1. The comment describes behavior that CONTRADICTS the actual code behavior
2. The comment references a non-existent function or variable
3. A TODO/FIXME comment refers to a bug that has already been fixed in code

Do NOT flag:
- Comments that are merely stylistically outdated
- Comments with minor wording inaccuracies
- Missing comments (that is a separate category)
```

**उदाहरणों के साथ severity मानदंड तय करें:**

```
CRITICAL: Runtime failure for users
  Example: NullPointerException while processing a payment

HIGH: Security vulnerability
  Example: SQL injection, XSS, missing authorization checks

MEDIUM: Logic bug without immediate impact
  Example: Wrong sorting, off-by-one error

LOW: Code quality
  Example: Duplication, suboptimal algorithm for small data
```

## 6.3 Prompt Chaining

Prompt chaining एक जटिल task को केंद्रित (focused) चरणों के क्रम में बाँटता है:

```
Step 1: Analyze auth.ts (local issues only)
       -> Output: list of issues in auth.ts

Step 2: Analyze database.ts (local issues only)
       -> Output: list of issues in database.ts

Step 3: Integration pass (cross-file dependencies)
       -> Output: issues at module boundaries
```

**यह क्यों महत्वपूर्ण है:**
- **Attention dilution** से बचाता है—जब model को एक साथ बहुत सारी files मिलती हैं, तो वह कुछ files में bugs छोड़ सकता है और दूसरों पर सतही टिप्पणी कर सकता है
- हर file के लिए analysis की एक जैसी गुणवत्ता सुनिश्चित करता है
- Cross-file interactions का अलग से analysis संभव बनाता है

**Prompt chaining बनाम dynamic decomposition कब उपयोग करें:**
- **Prompt chaining** — अनुमानित, दोहराए जाने वाले tasks (code review, file migrations)
- **Dynamic decomposition** — खुली (open-ended) जाँच, जहाँ subtasks execution के दौरान ही स्पष्ट होते हैं

## 6.4 "Interview" Pattern

Solution लागू करने से पहले Claude स्पष्टता के लिए प्रश्न पूछता है:

```
Claude: "Before implementing caching for the API, a few questions:
1. Which cache invalidation strategy do you prefer—TTL or event-based?
2. Is stale data acceptable when the cache is unavailable?
3. Should caching be per-user or global?
4. What is the expected data volume to cache?"
```

**यह कब उपयोगी है:**
- अपरिचित domain (fintech, healthcare, legal systems)
- ऐसे tasks जिनके परिणाम स्पष्ट नहीं हैं (cache strategies, failure modes)
- कई व्यावहारिक approaches, जहाँ सबसे अच्छा विकल्प context पर निर्भर करता है

## 6.5 Validation और Retry-with-Feedback

जब निकाला गया (extracted) data validation में विफल होता है:

```
Step 1: Extract data from the document
Step 2: Validate (Pydantic, JSON Schema, business rules)
Step 3: If there's an error—retry with context:
  - The original document
  - The previous (incorrect) extraction
  - The specific error: "Field 'total' = 150, but sum(line_items) = 145. Re-check values."
```

**Retry कब प्रभावी होगा:**
- Format errors (तारीख गलत format में)
- Structural errors (field गलत जगह पर)
- Arithmetic असंगतियाँ (model दोबारा जाँच सकता है)

**Retry कब मदद नहीं करेगा:**
- जानकारी source document में मौजूद ही नहीं है
- ज़रूरी context बाहरी है (data किसी दूसरे document में है जो दिया नहीं गया)

**Validation tool के रूप में Pydantic:**
Pydantic schema-based data validation के लिए एक Python library है। Exam के लिए मुख्य बिंदु:
- **Structural validation:** Claude से JSON मिलने के बाद code में types, requiredness, enum constraints की जाँच
- **Semantic validation:** custom validators business logic लागू करते हैं (items का योग total के बराबर; start_date < end_date)
- **Validate–retry loops:** Pydantic validation विफल होने पर एक error message बनाएँ और error context के साथ Claude को फिर से prompt करें
- **JSON Schema generation:** Pydantic models `tool_use` के लिए JSON Schema generate कर सकते हैं, जिससे सच्चाई का एक ही स्रोत (single source of truth) बनता है

## 6.6 Self-correction

आंतरिक विरोधाभासों को पकड़ने का एक pattern:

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

Model लिखा हुआ मान (stated) और गणना किया गया मान (computed) दोनों निकालता है—अगर दोनों अलग हैं, तो `conflict_detected` से आप इस अंतर को संभाल सकते हैं।

---

# अध्याय 7: Message Batches API

> Documentation: [Message Batches](https://platform.claude.com/docs/en/build-with-claude/message-batches)

## 7.1 अवलोकन

Message Batches API आपको asynchronous processing के लिए requests के batches भेजने देता है:

| विशेषता | मान |
|---|---|
| बचत | Synchronous calls की तुलना में **50%** |
| Processing window | **24 घंटे** तक (कोई latency SLA गारंटी नहीं) |
| Multi-turn tool calling | **Supported नहीं** (एक request = एक response) |
| Correlation | Request और response को जोड़ने के लिए `custom_id` field |

## 7.2 Batch API बनाम Synchronous API कब उपयोग करें

| Task | API | क्यों |
|---|---|---|
| Merge से पहले PR check | **Synchronous** | Developer इंतज़ार कर रहा है; 24 घंटे स्वीकार्य नहीं |
| रात भर में बनने वाली tech-debt report | **Batch** | परिणाम सुबह तक चाहिए; 50% बचत |
| साप्ताहिक security audit | **Batch** | ज़रूरी नहीं; 50% बचत |
| Interactive code review | **Synchronous** | तुरंत response चाहिए |
| 10,000 documents process करना | **Batch** | Bulk processing; बचत काफ़ी बड़ी है |

## 7.3 `custom_id` का उपयोग

```json
{
  "custom_id": "doc-invoice-2024-001",
  "params": {
    "model": "claude-sonnet-4-6",
    "max_tokens": 1024,
    "messages": [{"role": "user", "content": "Extract data from: ..."}]
  }
}
```

`custom_id` से आप:
- परिणाम को मूल document से जोड़ सकते हैं
- विफलता पर केवल विफल documents दोबारा भेज सकते हैं
- सफल documents को दोबारा process करने से बच सकते हैं

## 7.4 Batches में विफलताओं को संभालना

1. 100 documents का batch भेजें
2. 95 सफल; 5 विफल (context limit पार हो गई)
3. `custom_id` से विफल documents पहचानें
4. रणनीति बदलें (जैसे लंबे documents को chunks में बाँटें)
5. केवल 5 विफल documents दोबारा भेजें

## 7.5 SLA Planning

अगर आपको 30 घंटे में परिणाम चाहिए और Batch API 24 घंटे तक ले सकता है:
- Submission window: 30 - 24 = **6 घंटे**
- Batches deadline से कम से कम 24 घंटे पहले भेजे जाने चाहिए
- बार-बार submission के लिए 4-घंटे की windows में बाँटें

---

# अध्याय 8: Task Decomposition की रणनीतियाँ

## 8.1 Fixed Pipelines (Prompt Chaining)

हर चरण पहले से तय होता है:

```
Document -> Metadata extraction -> Data extraction -> Validation -> Enrichment -> Final output
```

**कब उपयोग करें:**
- Task की संरचना अनुमानित है (reviews हमेशा एक ही template का पालन करते हैं)
- सभी चरण पहले से पता हैं
- आपको स्थिरता और reproducibility चाहिए

## 8.2 Dynamic Adaptive Decomposition

Subtasks बीच के (intermediate) परिणामों के आधार पर बनाए जाते हैं:

```
1. "Add tests for a legacy codebase"
2. -> First: map the structure (Glob, Grep)
3. -> Found: 3 modules with no tests, 2 with partial coverage
4. -> Prioritize: start with the payments module (high risk)
5. -> During work: discovered a dependency on an external API
6. -> Adapt: add a mock for the external API before writing tests
```

**कब उपयोग करें:**
- खुले (open-ended) जाँच वाले tasks
- जब पूरा दायरा पहले से पता न हो
- जब हर चरण पिछले चरण के परिणामों पर निर्भर हो

## 8.3 Multi-pass Code Review

10+ files वाले pull requests के लिए:

```
Pass 1 (per-file): Analyze auth.ts -> list local issues
Pass 1 (per-file): Analyze database.ts -> list local issues
Pass 1 (per-file): Analyze routes.ts -> list local issues
...
Pass 2 (integration): Analyze relationships between files
  -> Cross-file issues: inconsistent types, circular dependencies
```

**14 files पर एक ही pass क्यों खराब है:**
- Attention dilution: कुछ files का गहरा analysis, दूसरों का सतही
- असंगत comments: एक file में किसी pattern को flag किया जाता है, दूसरी में उसी को approve
- छूटे हुए bugs: cognitive overload के कारण स्पष्ट errors भी छूट जाते हैं

---

# अध्याय 9: Escalation और Human-in-the-Loop

## 9.1 इंसान को कब Escalate करें

**Escalation triggers (स्पष्ट नियम):**

| स्थिति | कार्रवाई |
|---|---|
| Customer स्पष्ट रूप से कहता है "मुझे manager से बात करनी है" | तुरंत escalate करें; ख़ुद हल करने की कोशिश न करें |
| Policy उस request को कवर नहीं करती | Escalate करें (जैसे competitor price matching, जब policy इस पर कुछ नहीं कहती) |
| Agent आगे नहीं बढ़ पा रहा | उचित संख्या में प्रयासों के बाद escalate करें |
| Threshold से ऊपर का financial operation | Escalate करें (बेहतर है कि prompt के बजाय hook से लागू किया जाए) |
| Customer खोजते समय कई matches मिलना | अतिरिक्त identifiers माँगें; अनुमान न लगाएँ |

**क्या भरोसेमंद trigger नहीं है:**

| अविश्वसनीय तरीका | यह क्यों विफल होता है |
|---|---|
| Sentiment analysis | Customer का मूड case की जटिलता से संबंधित नहीं होता |
| Model का ख़ुद का confidence rating (1–10) | Model पूरे भरोसे के साथ गलत हो सकता है; calibration कमज़ोर है |
| एक automatic classifier | Overengineering; ऐसे training data की ज़रूरत पड़ सकती है जो आपके पास नहीं है |

## 9.2 Escalation Patterns

**तुरंत escalation:**

```
Customer: "I want to speak to a manager"
Agent: [immediately calls escalate_to_human]
NOT: "I can help with your issue, let me..."
```

**हल करने की कोशिश के बाद escalation:**

```
Customer: "My refrigerator broke two days after purchase"
Agent: [checks the order, offers a warranty replacement]
If the customer is not satisfied -> escalate
```

**सूक्ष्म escalation (स्वीकार करें → हल करें → दोहराने पर escalate करें):**

```
Customer: "This is outrageous, I'm very unhappy with the quality!"
Agent: [acknowledges frustration] "I understand your frustration."
       [offers resolution] "I can offer a replacement or a refund."
Customer: "No, I want to talk to someone!"
Agent: [customer insists again -> immediate escalation]
```

मुख्य सिद्धांत: पहले भावना को स्वीकार करें, फिर एक ठोस समाधान प्रस्तावित करें, और केवल तब escalate करें जब customer दोबारा किसी इंसान से बात करने की इच्छा जताए। असंतोष की पहली अभिव्यक्ति पर escalate न करें (यह manager माँगने के समान नहीं है)।

**Policy में कमी (gap) होने पर escalation:**

```
Customer: "Competitor X has this item 30% cheaper—give me a discount"
Policy: covers price adjustments only on your own site
Agent: [escalates — policy does not cover competitor price matching]
```

## 9.3 Structured Handoff Protocols

Escalation पर agent को इंसान को एक structured summary देना चाहिए:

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

Human operator के पास बातचीत का पूरा transcript नहीं होता—वह केवल यह summary देखता है। इसलिए यह पूर्ण और अपने-आप में संपूर्ण (self-contained) होना चाहिए।

## 9.4 Confidence Calibration और Human Oversight

Data extraction systems के लिए:

1. **Field-level confidence scores:** model हर extracted field के लिए एक confidence score देता है
2. **Calibration:** thresholds तय करने के लिए labeled validation sets का उपयोग करें
3. **Routing:**
   - High confidence + स्थिर accuracy -> automated processing
   - Low confidence या अस्पष्ट sources -> human review

**Stratified random sampling:**
- High-confidence extractions का भी नियमित रूप से एक sample audit करें
- कुल 97% accuracy किसी विशेष document type के लिए 40% errors को छिपा सकती है
- Accuracy का analysis केवल कुल मिलाकर नहीं, बल्कि document type और field के अनुसार करें

---

# अध्याय 10: Multi-agent Systems में Error Handling

## 10.1 Error Categories

| Category | उदाहरण | Retry योग्य | Agent की कार्रवाई |
|---|---|---|---|
| **Transient** | Timeout, 503, network failure | हाँ | Exponential backoff के साथ retry |
| **Validation** | Invalid input format, required field missing | नहीं (input ठीक करें) | Request बदलें और retry करें |
| **Business** | Policy का उल्लंघन, threshold पार | नहीं | User को समझाएँ; विकल्प प्रस्तावित करें |
| **Permission** | Access denied | नहीं | Escalate करें |

## 10.2 Error-handling Anti-patterns

| Anti-pattern | समस्या | सही approach |
|---|---|---|
| Generic status "search unavailable" | Coordinator तय नहीं कर पाता कि recover कैसे करे | Error type, query, partial results, विकल्प लौटाएँ |
| चुपचाप दबा देना (खाली परिणाम = सफलता) | Coordinator सोचता है कि कोई match नहीं मिला, जबकि असल में विफलता थी | "कोई परिणाम नहीं" और "search विफल" में अंतर करें |
| एक विफलता पर पूरा workflow रोक देना | सारे partial results खो जाते हैं | Partial results के साथ आगे बढ़ें; कमियों को annotate करें |
| Subagent के अंदर अनंत retries | Latency और संसाधनों की बर्बादी | Local recovery (1–2 retries), फिर coordinator तक पहुँचाएँ |

## 10.3 एक Structured Subagent Error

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

यह coordinator को निर्णय लेने के लिए ज़रूरी जानकारी देता है:
- बदली हुई query के साथ retry करें?
- Partial results का उपयोग करें?
- किसी दूसरे subagent को सौंपें?
- इस section के बिना आगे बढ़ें और कमी को annotate करें?

## 10.4 अंतिम Synthesis में Coverage Annotations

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

# अध्याय 11: Production Systems में Context Management

## 11.1 तथ्यों को एक अलग Block में निकालें

बातचीत के इतिहास पर निर्भर रहने के बजाय (जो summarization के दौरान कमज़ोर हो जाता है), मुख्य तथ्यों को एक structured block में निकालें:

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

इतिहास का summary चाहे जैसे बने, इस block को हर prompt में शामिल करें।

## 11.2 Tool Results को छोटा (Trim) करना

अगर `lookup_order` 40+ fields लौटाता है लेकिन मौजूदा task के लिए आपको केवल 5 चाहिए:

```python
# PostToolUse hook: keep only relevant fields
@hook("PostToolUse", tool="lookup_order")
def trim_order_fields(result):
    return {
        "order_id": result["order_id"],
        "status": result["status"],
        "total": result["total"],
        "items": result["items"],
        "return_eligible": result["return_eligible"]
    }
```

इससे context बचता है और noise कम होता है।

## 11.3 Position-aware Input

Lost-in-the-middle effect को ध्यान में रखते हुए महत्वपूर्ण जानकारी रखें:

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

## 11.4 Scratchpad Files

लंबी जाँच में agent मुख्य findings को एक scratchpad file में लिख सकता है:

```
# investigation-scratchpad.md
## Key findings
- PaymentProcessor in src/payments/processor.ts inherits from BaseProcessor
- refund() is called from 3 places: OrderController, AdminPanel, CronJob
- External PaymentGateway API has a rate limit of 100 req/min
- Migration #47 added refund_reason (NOT NULL) — 2024-12-01
```

जब context कमज़ोर हो जाए (या नए session में), तो agent discovery दोबारा चलाने के बजाय scratchpad देख सकता है।

## 11.5 Context बचाने के लिए Subagents को काम सौंपना

```
Main agent: "Investigate dependencies of the payments module"
  -> Subagent (Explore): reads 15 files, traces imports
  -> Returns: "Payments depends on AuthService, OrderModel, and the external PaymentGateway API"

Main agent: keeps one line in context instead of 15 files
```

**अलग context layer:**
Multi-agent systems में हर subagent एक सीमित context budget में काम करता है—उसे केवल अपने task के लिए ज़रूरी जानकारी मिलती है। Coordinator एक अलग context layer की तरह काम करता है: वह subagents के outputs को एकत्र करता है, global state रखता है, और context बाँटता है। इससे "context leakage" रुकता है, जहाँ एक agent दूसरों के लिए अप्रासंगिक जानकारी से window भर देता है।

**Subagents के लिए सीमित context budgets:**
- न्यूनतम context भेजें: एक विशेष task + ज़रूरी data
- Subagent को raw data dumps के बजाय structured results लौटाने का निर्देश दें
- Subagent के toolset को सीमित करने के लिए `allowedTools` का उपयोग करें—कम tools का मतलब कम भटकाव और कम context लागत

## 11.6 Structured State Persistence (crash recovery के लिए)

हर agent अपनी state को एक तय location पर export करता है:

```json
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

Resume करने पर coordinator एक manifest load करता है:

```json
// agent-state/manifest.json
{
  "web-search": "completed",
  "doc-analysis": "in_progress",
  "synthesis": "not_started"
}
```

---

# अध्याय 12: स्रोत (Provenance) को सुरक्षित रखना

## 12.1 Attribution खोने की समस्या

कई sources से परिणामों का summary बनाते समय "दावा → स्रोत" का संबंध खो सकता है:

```
Bad: "The AI music market is estimated at $3.2B." (No source, no year.)

Good:
{
  "claim": "The AI music market is estimated at $3.2B.",
  "source_url": "https://example.com/report",
  "source_name": "Global AI Music Report 2024",
  "publication_date": "2024-06-15",
  "confidence": 0.9
}
```

## 12.2 परस्पर-विरोधी Data को संभालना

जब दो sources अलग-अलग मान देते हैं:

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

मनमाने ढंग से एक मान न चुनें। दोनों को attribution के साथ सुरक्षित रखें और coordinator को निर्णय लेने दें।

## 12.3 सही व्याख्या के लिए तारीखें शामिल करें

तारीखों के बिना, समय के अंतर को विरोधाभास समझा जा सकता है:

```
Bad: "Source A says 10%, source B says 15%. Contradiction."
Good: "Source A (2023) says 10%, source B (2024) says 15%. Likely +5% growth over a year."
```

## 12.4 Content Type के अनुसार प्रस्तुत करें

हर चीज़ को एक ही format में ज़बरदस्ती न डालें:
- Financial data -> tables
- News और analysis -> गद्य (prose)
- Technical findings -> structured lists
- Time series -> कालक्रम (chronological order) में

---

# अध्याय 13: Claude Code के Built-in Tools

## 13.1 Tool चयन संदर्भ

| Task | Tool | उदाहरण |
|---|---|---|
| नाम/pattern से files ढूँढना | **Glob** | `**/*.test.tsx`, `src/components/**/*.ts` |
| Files के अंदर खोजना | **Grep** | Function का नाम, error message, import |
| पूरी file पढ़ना | **Read** | Analysis के लिए file load करना |
| नई file लिखना | **Write** | शुरू से file बनाना |
| मौजूदा file को सटीक रूप से edit करना | **Edit** | Unique text match से किसी विशेष snippet को बदलना |
| Shell command चलाना | **Bash** | git, npm, tests चलाना, build |

## 13.2 क्रमिक (Incremental) जाँच की रणनीति

सारी files एक साथ न पढ़ें। समझ धीरे-धीरे बनाएँ:

```
1. Grep: find entry points (function definition, export)
2. Read: read the found files
3. Grep: find usages (import, calls)
4. Read: read consumer files
5. Repeat until you have a complete picture
```

## 13.3 Fallback: Edit के बजाय Read + Write

जब text match unique न होने के कारण Edit विफल हो:
1. Read — file का पूरा content load करें
2. Content को programmatically बदलें
3. Write — अपडेट किया गया version लिखें

---

# भाग II: Exam Domains के Notes

---

# Domain 1: Agent Architecture और Orchestration (27%)

## 1.1 स्वायत्त Task Execution के लिए Agentic Loops डिज़ाइन करना

### मुख्य ज्ञान:
- Agent loop का lifecycle: Claude को request भेजें, `stop_reason` जाँचें (`"tool_use"` बनाम `"end_turn"`), tools execute करें, अगले iteration के लिए परिणाम लौटाएँ
- Tool results बातचीत के इतिहास में जोड़े जाते हैं ताकि model अगली action तय कर सके
- Model-driven decision making (Claude अगला tool चुनता है) बनाम hard-coded decision trees

### मुख्य कौशल:
- Flow control: `stop_reason = "tool_use"` होने पर loop जारी रखें और `"end_turn"` पर रोकें
- Iterations के बीच tool results को context में जोड़ना
- बचने योग्य anti-patterns: completion के लिए assistant के text को parse करना, मनमानी iteration limits को रुकने का मुख्य mechanism बनाना

## 1.2 Multi-agent Systems का Orchestration (Coordinator–Subagent)

### मुख्य ज्ञान:
- Hub-and-spoke architecture: सारा inter-agent communication, error handling और routing coordinator के पास होता है
- Subagents isolated context के साथ काम करते हैं—वे coordinator का इतिहास अपने-आप inherit नहीं करते
- Coordinator की ज़िम्मेदारियाँ: task decomposition, delegation, परिणामों का aggregation, subagents का dynamic selection
- Coordinator द्वारा बहुत संकीर्ण (overly narrow) decomposition का जोखिम

### मुख्य कौशल:
- Duplication कम करने के लिए research coverage को subagents में बाँटना
- Iterative refinement loops लागू करना (coordinator synthesis का मूल्यांकन करता है और tasks को फिर से route करता है)
- Observability के लिए सारा communication coordinator से होकर route करना

## 1.3 Subagent Calls, Context Passing और Spawning को Configure करना

### मुख्य ज्ञान:
- `Task` tool subagents को spawn करता है; coordinator के `allowedTools` में `"Task"` शामिल होना चाहिए
- Subagent का context prompt में स्पष्ट रूप से शामिल करना होगा; subagents parent का context inherit नहीं करते
- `AgentDefinition` configuration: descriptions, system prompts, tool constraints
- विकल्पों को explore करने के लिए `fork_session` से session management

### मुख्य कौशल:
- पिछले agents के पूरे outputs को subagent prompt में शामिल करना
- Context पास करते समय data और metadata को अलग करने के लिए structured formats का उपयोग
- Coordinator के एक ही turn में कई `Task` calls से parallel subagents spawn करना
- Coordinator prompts को step-by-step instructions के बजाय लक्ष्यों और गुणवत्ता मानदंडों के रूप में लिखना

## 1.4 Enforcement और Handoff Patterns के साथ Multi-step Workflows लागू करना

### मुख्य ज्ञान:
- Workflow का क्रम तय करने के लिए **programmatic enforcement** (hooks, preconditions) और **prompt guidance** के बीच अंतर
- जब deterministic गारंटी चाहिए (जैसे financial operations से पहले identity verification), तो केवल prompts पर्याप्त नहीं हैं
- Escalation के दौरान structured handoff protocols (customer ID, कारण, सुझाई गई कार्रवाई)

### मुख्य कौशल:
- Programmatic preconditions जो पिछले चरण पूरे होने तक आगे की calls को रोकते हैं (जैसे `get_customer` से verified ID मिलने तक `process_refund` को रोकना)
- कई पहलुओं वाले customer requests को अलग-अलग items में बाँटना
- इंसान को escalate करते समय structured summaries बनाना

## 1.5 Tool Calls को Intercept करने और Data Normalize करने के लिए Agent SDK Hooks

### मुख्य ज्ञान:
- Model द्वारा tool results उपयोग करने से पहले उन्हें intercept करने के लिए hook patterns (जैसे `PostToolUse`)
- Compliance नियम लागू करने के लिए outgoing calls को intercept करने वाले hooks (जैसे threshold से ऊपर के refunds को रोकना)
- Hooks **deterministic गारंटी** देते हैं, जबकि prompt instructions **probabilistic compliance** देते हैं

### मुख्य कौशल:
- Data formats (Unix timestamps, ISO 8601, numeric status codes) को normalize करने के लिए `PostToolUse` hooks
- Policy का उल्लंघन करने वाली actions को रोकने और escalation की ओर redirect करने के लिए interception hooks
- जब business rules को गारंटीड compliance चाहिए, तो prompts के बजाय hooks चुनना

## 1.6 जटिल Workflows के लिए Task Decomposition की रणनीतियाँ

### मुख्य ज्ञान:
- **Fixed pipelines** (prompt chaining) बनाम बीच के परिणामों पर आधारित **dynamic adaptive decomposition**
- Prompt chaining: क्रमिक चरण (हर file का अलग से analysis, फिर एक integration pass)
- Adaptive investigation plans जो खोजी गई चीज़ों के आधार पर subtasks बनाते हैं

### मुख्य कौशल:
- अनुमानित multi-aspect reviews के लिए prompt chaining; open-ended जाँच के लिए dynamic decomposition
- बड़े code reviews को per-file analysis और एक अलग cross-file integration pass में बाँटना
- Open-ended tasks को decompose करना: पहले संरचना map करें, फिर प्राथमिकता वाली योजना बनाएँ

## 1.7 Session State, Resume करना और Fork करना

### मुख्य ज्ञान:
- नाम वाले sessions जारी रखने के लिए `--resume <session-name>`
- साझा context से स्वतंत्र investigation branches बनाने के लिए `fork_session`
- Sessions resume करते समय agent को file changes के बारे में बताने का महत्व
- Structured summary के साथ नया session पुराने परिणामों के साथ resume करने से ज़्यादा भरोसेमंद हो सकता है

### मुख्य कौशल:
- नाम वाले investigation sessions जारी रखने के लिए `--resume` का उपयोग
- Approaches की parallel तुलना के लिए `fork_session` का उपयोग
- Resume करने (context अभी भी ताज़ा) बनाम नया session शुरू करने (परिणाम पुराने) के बीच चुनाव

---

# Domain 2: Tool Design और MCP Integration (18%)

## 2.1 स्पष्ट Descriptions के साथ Tool Interfaces डिज़ाइन करना

### मुख्य ज्ञान:
- Tool descriptions वह **मुख्य mechanism** हैं जिससे LLM tools चुनता है; बहुत छोटे descriptions से चयन अविश्वसनीय होता है
- Input formats, उदाहरण queries, edge cases और उपयोग की सीमाएँ शामिल करने का महत्व
- अस्पष्ट या overlapping descriptions से गलत routing होती है
- System prompt की शब्दावली tools के साथ अनचाहे associations बना सकती है

### मुख्य कौशल:
- ऐसे descriptions लिखना जो हर tool को मिलते-जुलते विकल्पों से स्पष्ट रूप से अलग करें
- Functional overlap ख़त्म करने के लिए tools का नाम बदलना (जैसे `analyze_content` -> `extract_web_results`)
- सामान्य-उद्देश्य वाले tools को स्पष्ट input/output contracts वाले विशेष tools में बाँटना

## 2.2 MCP Tools के लिए Structured Error Responses लागू करना

### मुख्य ज्ञान:
- MCP tool responses में `isError` flag
- **Transient errors** (timeouts), **validation errors** (गलत input), **business errors** (policy उल्लंघन), और **access/permission errors** के बीच अंतर
- Generic errors ("Operation failed") सही recovery निर्णय लेने से रोकते हैं
- Retry योग्य और retry न होने योग्य errors के बीच अंतर

### मुख्य कौशल:
- `errorCategory` (transient/validation/permission), `isRetryable`, और इंसान के पढ़ने योग्य message जैसा structured metadata लौटाना
- Business-rule उल्लंघनों के लिए user को स्पष्ट explanation के साथ `retryable: false` का उपयोग
- Transient failures के लिए subagents के अंदर local recovery करना; केवल वही errors आगे भेजना जिन्हें वे हल नहीं कर सकते
- Access failures (retry का निर्णय) को valid खाली परिणामों (कोई match नहीं) से अलग पहचानना

## 2.3 Agents में Tools बाँटना और `tool_choice` Configure करना

### मुख्य ज्ञान:
- एक agent के पास बहुत ज़्यादा tools (जैसे 4–5 के बजाय 18) tool selection की विश्वसनीयता को **कम** करते हैं
- अपनी विशेषज्ञता से बाहर के tools वाले agents उनका गलत उपयोग करते हैं
- Scoped tool access: केवल role से संबंधित tools और कुछ सीमित cross-role utilities
- `tool_choice`: `"auto"`, `"any"`, और forced tool selection (`{"type": "tool", "name": "..."}`)

### मुख्य कौशल:
- हर subagent के toolset को उसके role के लिए प्रासंगिक tools तक सीमित करना
- सामान्य tools को सीमित विकल्पों से बदलना (जैसे `fetch_url` -> `load_document`)
- Text जवाब के बजाय tool call की गारंटी के लिए `tool_choice: "any"` का उपयोग
- Execution order सुनिश्चित करने के लिए किसी विशेष tool को force करना

## 2.4 MCP Servers को Claude Code और Agent Workflows में Integrate करना

### मुख्य ज्ञान:
- MCP server का scope: teams के लिए project (`.mcp.json`) बनाम प्रयोगों के लिए user (`~/.claude.json`)
- Secret management के लिए `.mcp.json` में environment variable substitution (जैसे `${GITHUB_TOKEN}`)
- सभी connected MCP servers के tools connection पर discover होते हैं और एक साथ उपलब्ध रहते हैं
- Exploratory tool calls कम करने के लिए "content catalogs" के रूप में MCP resources (task summaries, database schemas)

### मुख्य कौशल:
- Env-var-आधारित tokens के साथ project `.mcp.json` में साझा MCP servers configure करना
- निजी/प्रयोगात्मक servers को `~/.claude.json` में रखना
- Standard integrations के लिए custom servers के बजाय community MCP servers को प्राथमिकता देना

## 2.5 Built-in Tools (Read, Write, Edit, Bash, Grep, Glob) का चयन और उपयोग

### मुख्य ज्ञान:
- **Grep**: file contents के अंदर खोज (function names, error messages, imports)
- **Glob**: नाम/extension patterns से files ढूँढना
- **Read/Write**: पूरी file वाले operations; **Edit**: unique text matches से सटीक बदलाव
- अगर non-unique matches के कारण Edit विफल हो, तो Read + Write पर लौटें

### मुख्य कौशल:
- Content खोज के लिए Grep और patterns से file discovery के लिए Glob का उपयोग
- समझ धीरे-धीरे बनाना: पहले Grep से entry points, फिर flows trace करने के लिए Read
- Wrapper modules के माध्यम से function usage trace करना

---

# Domain 3: Claude Code Configuration और Workflows (20%)

## 3.1 Hierarchy, Scope और Modular Organization के साथ CLAUDE.md Configure करना

### मुख्य ज्ञान:
- CLAUDE.md hierarchy: user (`~/.claude/CLAUDE.md`), project (`.claude/CLAUDE.md` या root `CLAUDE.md`), और directory-level (subdirectories में CLAUDE.md)
- User-level settings केवल एक user पर लागू होती हैं और VCS से साझा नहीं होतीं
- CLAUDE.md को modular बनाने के लिए external files reference करने का `@path` syntax (जैसे `@./standards/coding-style.md`)
- Monolithic CLAUDE.md के बजाय विषय-केंद्रित rule files के लिए `.claude/rules/` directory

### मुख्य कौशल:
- Hierarchy की समस्याओं का निदान (team के नए सदस्य को instructions नहीं मिलते क्योंकि वे project-level के बजाय user-level पर हैं)
- हर package के CLAUDE.md में standards को चुनकर शामिल करने के लिए `@path` (जैसे `@./standards/testing.md`) का उपयोग
- बड़े CLAUDE.md को कई `.claude/rules/` files (testing.md, api-conventions.md, deployment.md) में बाँटना

## 3.2 Custom Slash Commands और Skills बनाना और Configure करना

### मुख्य ज्ञान:
- `.claude/commands/` में **project commands** (VCS से साझा) बनाम `~/.claude/commands/` में **user commands**
- `SKILL.md` frontmatter के साथ `.claude/skills/` में skills: `context: fork`, `allowed-tools`, `argument-hint`
- `context: fork` skill को एक isolated subagent context में चलाता है ताकि वह मुख्य session को प्रदूषित न करे
- निजी skill variants अलग नामों से `~/.claude/skills/` में रखे जा सकते हैं

### मुख्य कौशल:
- Project slash commands को `.claude/commands/` में रखना ताकि पूरी team को मिलें
- Verbose output वाली skills को isolate करने के लिए `context: fork` का उपयोग
- Skill किन tools का उपयोग कर सकती है, यह सीमित करने के लिए `allowed-tools`
- Developers से ज़रूरी parameters माँगने के लिए `argument-hint`

## 3.3 Conditional Convention Loading के लिए Path-specific Rules का उपयोग

### मुख्य ज्ञान:
- `.claude/rules/` files में glob patterns के आधार पर rules सक्रिय करने के लिए YAML frontmatter `paths` हो सकता है
- Path-scoped rules **केवल** matching files edit करते समय load होते हैं, जिससे context और tokens बचते हैं
- जब conventions कई directories में लागू हों (जैसे tests), तो glob-आधारित path rules directory-level CLAUDE.md से बेहतर हो सकते हैं

### मुख्य कौशल:
- `paths: ["terraform/**/*"]` वाली `.claude/rules/` files बनाना ताकि वे केवल matching files पर काम करते समय load हों
- Location से स्वतंत्र, file type के अनुसार conventions लागू करने के लिए glob patterns (`**/*.test.tsx`) का उपयोग
- जब conventions पूरे codebase में फैली हों, तो directory-level CLAUDE.md के बजाय path-specific rules को प्राथमिकता देना

## 3.4 Planning Mode बनाम Direct Execution का निर्णय

### मुख्य ज्ञान:
- **Planning mode**: बड़े बदलावों, कई व्यावहारिक approaches और architectural निर्णयों वाले जटिल tasks के लिए
- **Direct execution**: सरल, अच्छी तरह समझे गए बदलावों के लिए (जैसे एक validation जोड़ना)
- Planning mode बदलाव करने से पहले codebase का सुरक्षित exploration संभव बनाता है
- Explore subagent verbose discovery output को अलग रखता है

### मुख्य कौशल:
- Architectural परिणामों वाले tasks के लिए planning mode (microservices, 45+ files को छूने वाले migrations)
- स्पष्ट stack trace और एक file वाले fixes के लिए direct execution
- Multi-phase tasks में context window ख़त्म होने से बचाने के लिए Explore subagent
- Approaches को मिलाना: discovery के लिए plan, फिर implementation के लिए execute

## 3.5 क्रमिक सुधार के लिए Iterative Refinement

### मुख्य ज्ञान:
- ठोस input/output उदाहरण अपेक्षाएँ बताने का सबसे प्रभावी तरीका हैं
- **Test-driven iteration**: पहले tests लिखें, फिर failures के आधार पर iterate करें
- "Interview" pattern: Claude ऐसे design पहलुओं को सामने लाने के लिए प्रश्न पूछता है जो स्पष्ट नहीं हैं
- कब सारी समस्याएँ एक message में दें (परस्पर-निर्भर) बनाम क्रम से (स्वतंत्र)

### मुख्य कौशल:
- Transformation की ज़रूरतें स्पष्ट करने के लिए 2–3 ठोस input/output उदाहरण देना
- Implementation से पहले अपेक्षित व्यवहार, edge cases और performance ज़रूरतों के साथ test sets बनाना
- Design पहलुओं (cache invalidation, failure modes) को सामने लाने के लिए interview pattern
- Edge cases के लिए sample inputs और अपेक्षित outputs वाले ठोस test cases देना

## 3.6 Claude Code को CI/CD Pipelines में Integrate करना

### मुख्य ज्ञान:
- Automated pipelines में non-interactive mode के लिए `-p` (या `--print`) flag
- CI में structured output के लिए `--output-format json` और `--json-schema`
- CLAUDE.md, CI से trigger होने वाले Claude Code को project context (testing standards, review criteria) देता है
- **Session context isolation**: जिस session ने code generate किया, वह उसे review करने में एक स्वतंत्र instance से कम प्रभावी होता है

### मुख्य कौशल:
- Interactive input पर अटकने से बचने के लिए CI में Claude Code को `-p` के साथ चलाना
- Structured results (जैसे inline PR comments) के लिए `--output-format json` + `--json-schema`
- नए commits के बाद दोबारा चलाते समय पिछले review परिणाम शामिल करना (केवल नई/अनसुलझी समस्याएँ report करें)
- Test generation की गुणवत्ता सुधारने के लिए CLAUDE.md में testing standards और उपलब्ध fixtures document करना
- Duplication से बचने और style एक जैसी रखने के लिए नए tests बनाते समय मौजूदा test files को context में शामिल करना

---

# Domain 4: Prompt Engineering और Structured Output (20%)

## 4.1 Accuracy सुधारने के लिए स्पष्ट मानदंडों वाले Prompts डिज़ाइन करना

### मुख्य ज्ञान:
- स्पष्ट मानदंड अस्पष्ट instructions से ज़्यादा प्रभावी होते हैं (जैसे "comments को केवल तब flag करें जब वे code का विरोध करें" बनाम "comment की accuracy जाँचें")
- "ज़्यादा conservative रहो" जैसा सामान्य मार्गदर्शन ठोस categorical मानदंडों से कम प्रभावी होता है
- Developer के भरोसे पर false positives का असर: कुछ categories में ज़्यादा false positives सटीक categories पर भी भरोसा कम कर देते हैं

### मुख्य कौशल:
- Review मानदंड तय करना: क्या report करें (bugs, security) बनाम क्या नज़रअंदाज़ करें (छोटी style बातें)
- ज़्यादा false positives वाली categories को अस्थायी रूप से बंद करना
- हर स्तर के लिए code उदाहरणों के साथ स्पष्ट severity मानदंड तय करना

## 4.2 Output की एकरूपता सुधारने के लिए Few-shot Prompting

### मुख्य ज्ञान:
- Few-shot उदाहरण एक जैसे format वाला, actionable output पाने का सबसे प्रभावी तरीका हैं
- Few-shot अस्पष्ट मामलों (tool selection, test coverage में कमियाँ) को संभालना दिखा सकता है
- Few-shot model को केवल defaults दोहराने के बजाय नए patterns पर generalize करने में मदद करता है
- Few-shot extraction tasks में hallucinations कम कर सकता है

### मुख्य कौशल:
- अस्पष्ट scenarios के लिए कारण सहित 2–4 लक्षित उदाहरण देना
- Output format (location, issue, severity, suggested fix) दिखाने वाले few-shot उदाहरण शामिल करना
- स्वीकार्य code patterns को वास्तविक समस्याओं से अलग करने वाले उदाहरण देना
- अलग-अलग संरचना वाले documents से सही extraction के उदाहरण देना

## 4.3 `tool_use` और JSON Schemas से Structured Output लागू करना

### मुख्य ज्ञान:
- JSON Schemas के साथ `tool_use` schema के अनुरूप output की गारंटी और JSON syntax errors ख़त्म करने का सबसे भरोसेमंद तरीका है
- `tool_choice: "auto"` के साथ model text लौटा सकता है; `"any"` के साथ उसे tool call करना ही होगा; forced selection एक विशेष tool चुनता है
- Strict JSON Schemas syntax errors ख़त्म करते हैं लेकिन semantic errors नहीं रोकते (totals मेल नहीं खाते; मान गलत fields में)
- Schema design: required बनाम optional fields; extensibility के लिए "other" और एक detail string वाले enums

### मुख्य कौशल:
- JSON Schemas के साथ extraction tools define करना और `tool_use` परिणामों से data parse करना
- कई schemas होने पर structured output की गारंटी के लिए `tool_choice: "any"` का उपयोग
- किसी विशेष tool call को force करना: `tool_choice: {"type": "tool", "name": "extract_metadata"}`
- जब source में जानकारी न हो सकती हो, तो मान गढ़ने से बचने के लिए fields को optional/nullable बनाना
- Extensible categorization के लिए `"unclear"` और `"other"` जैसे enum मान और detail fields का उपयोग

## 4.4 Extraction की गुणवत्ता के लिए Validation, Retries और Feedback Loops लागू करना

### मुख्य ज्ञान:
- Retry-with-error-feedback: सुधार के लिए retry prompt में ठोस validation errors शामिल करें
- जब जानकारी source में है ही नहीं, तो retries बेअसर होते हैं
- Feedback loop design: finding को trigger करने वाले pattern को track करें (`detected_pattern`)
- Semantic errors (totals मेल नहीं खाते) बनाम syntax errors (`tool_use` से हल होते हैं)

### मुख्य कौशल:
- मूल document, गलत extraction और विशेष validation errors के साथ follow-up prompts
- पहचानना कि retry कब बेअसर होगा (ज़रूरी जानकारी केवल किसी external document में है)
- False positives का analysis करने के लिए findings में `detected_pattern` fields शामिल करना
- अंतर पकड़ने के लिए `calculated_total` और `stated_total` दोनों निकालकर self-correction डिज़ाइन करना

## 4.5 कुशल Batch Processing रणनीतियाँ डिज़ाइन करना

### मुख्य ज्ञान:
- Message Batches API: 50% बचत, 24 घंटे तक की processing window, कोई latency SLA गारंटी नहीं
- Batch processing non-blocking tasks (रात की reports, audits) के लिए उपयुक्त है, blocking tasks (merge से पहले checks) के लिए नहीं
- Batch API एक ही request के अंदर multi-turn tool calling support नहीं करता
- `custom_id` fields batches में request/response को जोड़ते हैं

### मुख्य कौशल:
- Blocking checks के लिए synchronous API; रात/साप्ताहिक workloads के लिए Batch API
- SLA की ज़रूरतों के आधार पर batch submission का cadence तय करना (जैसे 24-घंटे processing के साथ 30-घंटे की गारंटी के लिए 4-घंटे की windows)
- केवल विफल documents (`custom_id` से पहचाने गए) दोबारा भेजकर failures संभालना
- बड़े पैमाने पर processing से पहले एक sample पर prompts को iterate करना

## 4.6 Multi-instance और Multi-pass Review Architectures डिज़ाइन करना

### मुख्य ज्ञान:
- Self-review की सीमाएँ: model अपना reasoning context बनाए रखता है और अपने निर्णयों पर सवाल उठाने की संभावना कम होती है
- स्वतंत्र review instances (generation context के बिना) सूक्ष्म समस्याएँ पकड़ने में बेहतर हैं
- Multi-pass review: attention dilution से बचने के लिए per-file local analysis और एक cross-file integration pass

### मुख्य कौशल:
- Generation context के बिना बदलावों को review करने के लिए दूसरे स्वतंत्र Claude instance का उपयोग
- Multi-file reviews को per-file passes और cross-file dataflow analysis के लिए integration passes में बाँटना
- Calibrated तरीके से reviews route करने के लिए self-rated confidence वाले verification passes का उपयोग

---

# Domain 5: Context Management और Reliability (15%)

## 5.1 महत्वपूर्ण जानकारी बचाने के लिए बातचीत के Context को Manage करना

### मुख्य ज्ञान:
- Progressive summarization के जोखिम: संख्यात्मक मान, प्रतिशत और तारीखें अस्पष्ट summaries में सिकुड़ जाती हैं
- Lost-in-the-middle effect: models लंबे inputs की शुरुआत और अंत को भरोसेमंद तरीके से process करते हैं, लेकिन बीच की findings छोड़ सकते हैं
- Tool outputs प्रासंगिकता के अनुपात से ज़्यादा context में जमा हो सकते हैं (5 की ज़रूरत पर 40+ fields)
- आगे की API requests में बातचीत का पूरा इतिहास भेजने का महत्व

### मुख्य कौशल:
- Transactional तथ्यों को summarized इतिहास से बाहर एक स्थायी "case facts" block में निकालना
- Verbose tool outputs को प्रासंगिक fields तक छोटा करना
- Aggregated data की शुरुआत में स्पष्ट section headings के साथ मुख्य findings रखना
- Subagents से structured outputs में metadata (तारीखें, sources) शामिल करवाना

## 5.2 प्रभावी Escalation Patterns डिज़ाइन करना और अस्पष्टता दूर करना

### मुख्य ज्ञान:
- उपयुक्त escalation triggers: इंसान की स्पष्ट माँग, policy में कमियाँ/अपवाद, आगे न बढ़ पाना
- तुरंत escalation (स्पष्ट माँग) बनाम हल करने की कोशिश (agent के दायरे में)
- Sentiment analysis और model का confidence self-rating case की जटिलता के अविश्वसनीय संकेतक हैं
- कई customer matches होने पर अतिरिक्त identifiers माँगने चाहिए, heuristic अनुमान नहीं

### मुख्य कौशल:
- System prompt में few-shot उदाहरणों के साथ स्पष्ट escalation मानदंड
- इंसान की स्पष्ट माँग को बिना अतिरिक्त जाँच के तुरंत पूरा करना
- जब policy किसी विशेष request पर अस्पष्ट या मौन हो तो escalate करना
- Tool results में कई matches होने पर अतिरिक्त identifiers माँगना

## 5.3 Multi-agent Systems में Error Propagation रणनीतियाँ लागू करना

### मुख्य ज्ञान:
- Structured error context (failure type, query, partial results, विकल्प) coordinator को बेहतर recovery करने देता है
- Access failures (timeouts पर retry का निर्णय चाहिए) को valid खाली परिणामों (कोई match नहीं) से अलग पहचानें
- Generic error statuses ("search unavailable") coordinator से महत्वपूर्ण context छिपाते हैं
- चुपचाप दबा देना या एक विफलता पर पूरा workflow रोक देना—दोनों anti-patterns हैं

### मुख्य कौशल:
- Structured error context लौटाना: failure type, क्या प्रयास किया गया, partial results, संभावित विकल्प
- Access failures को valid खाली परिणामों से अलग पहचानना
- Transient failures के लिए subagents में local recovery; केवल recover न होने वाले errors partial results के साथ आगे भेजना
- Synthesis में coverage annotate करना: क्या अच्छी तरह समर्थित है और कहाँ कमियाँ बाकी हैं

## 5.4 बड़े Codebases की जाँच करते समय Context को कुशलता से Manage करना

### मुख्य ज्ञान:
- लंबे sessions में context का कमज़ोर होना: model अस्थिर जवाब देने लगता है और विशेष classes के बजाय "typical patterns" का हवाला देता है
- Scratchpad files context की सीमाओं के पार मुख्य findings बचाकर रखती हैं
- Subagents को काम सौंपना verbose discovery output को अलग रखता है
- Structured state persistence crash recovery संभव बनाता है

### मुख्य कौशल:
- High-level coordination मुख्य agent में रखते हुए विशेष प्रश्नों के लिए subagents spawn करना
- मुख्य findings रखने और बाद में उनका हवाला देने के लिए scratchpad files का उपयोग
- अगले चरण के subagents spawn करने से पहले मुख्य findings का summary बनाना
- लंबी जाँच के दौरान context उपयोग कम करने के लिए `/compact` का उपयोग

## 5.5 Human Oversight और Confidence Calibration के साथ Workflows डिज़ाइन करना

### मुख्य ज्ञान:
- Aggregate metrics (जैसे 97% कुल accuracy) विशेष document types या fields पर खराब प्रदर्शन को छिपा सकते हैं
- Stratified random sampling high-confidence extractions में error rates मापता है
- Labeled validation sets का उपयोग करके field-level confidence calibration
- Automate करने से पहले document type और field segment के अनुसार accuracy validate करें

### मुख्य कौशल:
- नए error patterns पकड़ने के लिए stratified random sampling लागू करना
- स्थिर प्रदर्शन validate करने के लिए document type और field के अनुसार accuracy का analysis
- Field-level confidence scores देना और labeled data से review thresholds calibrate करना
- Low-confidence या अस्पष्ट-source वाले extractions को human review पर भेजना

## 5.6 Multi-source Synthesis में Provenance बचाना और अनिश्चितता संभालना

### मुख्य ज्ञान:
- "दावा → स्रोत" mappings बचाए बिना summarization के दौरान attribution खो जाता है
- Aggregation के दौरान structured mappings सुरक्षित रखने होंगे
- परस्पर-विरोधी आँकड़ों को मनमाने ढंग से एक मान चुनने के बजाय attribution के साथ conflict annotate करके संभालें
- समय के अंतर को विरोधाभास समझने से बचने के लिए प्रकाशन/संग्रह की तारीखें शामिल करें

### मुख्य कौशल:
- Subagents से "दावा → स्रोत" mappings (URL, document का नाम, quotes) देने की माँग करना
- Reports को इस तरह संरचित करना कि स्थापित findings विवादित findings से अलग रहें
- परस्पर-विरोधी मानों को annotations के साथ सुरक्षित रखना और सामंजस्य के लिए coordinator को भेजना
- समय की सही व्याख्या के लिए प्रकाशन की तारीखें शामिल करना
- Content को प्रकार के अनुसार प्रस्तुत करना: financial data tables में, news गद्य में, technical findings structured lists में

---

# Exam के प्रश्नों के उदाहरण, व्याख्या सहित

## प्रश्न 1 (Scenario: Customer Support Agent)

**स्थिति:** Data दिखाता है कि 12% मामलों में agent `get_customer` को छोड़ देता है और केवल customer के नाम से `lookup_order` call करता है, जिससे गलत refunds होते हैं।

**कौन-सा बदलाव सबसे प्रभावी है?**

- A) एक programmatic precondition जोड़ें जो `get_customer` से ID मिलने तक `lookup_order` और `process_refund` को रोके **[सही उत्तर]**
- B) System prompt सुधारें
- C) Few-shot उदाहरण जोड़ें
- D) एक routing classifier लागू करें

**A क्यों:** जब महत्वपूर्ण business logic को tools के एक विशेष क्रम की ज़रूरत हो, तो software वह **deterministic गारंटी** देता है जो prompt-आधारित approaches (B, C) नहीं दे सकते। D availability की समस्या हल करता है, tools के क्रम की नहीं।

---

## प्रश्न 2 (Scenario: Customer Support Agent)

**स्थिति:** Order से जुड़े प्रश्नों पर agent अक्सर `lookup_order` के बजाय `get_customer` call करता है। Tool descriptions बहुत छोटे और एक जैसे हैं।

**पहला कदम क्या है?**

- A) Few-shot उदाहरण
- B) हर tool के description को input formats, उदाहरणों और सीमाओं के साथ विस्तृत करें **[सही उत्तर]**
- C) एक routing layer जोड़ें
- D) Tools को merge करें

**B क्यों:** Tool descriptions model के चयन का मुख्य mechanism हैं। यह सबसे कम मेहनत और सबसे ज़्यादा असर वाला सुधार है। A मूल कारण हल किए बिना tokens बढ़ाता है। C overengineering है। D में उचित से ज़्यादा मेहनत लगती है।

---

## प्रश्न 3 (Scenario: Customer Support Agent)

**स्थिति:** Agent 80% के लक्ष्य के मुकाबले केवल 55% समस्याएँ हल करता है। वह सरल मामलों को escalate कर देता है और जटिल policy अपवादों को ख़ुद संभालने की कोशिश करता है।

**आप calibration कैसे सुधारेंगे?**

- A) Few-shot उदाहरणों के साथ स्पष्ट escalation मानदंड जोड़ें **[सही उत्तर]**
- B) Automatic escalation के साथ self-rated confidence (1–10)
- C) Historical data पर train किया गया एक अलग classifier
- D) Sentiment analysis

**A क्यों:** यह सीधे मूल कारण—अस्पष्ट निर्णय सीमाओं—को हल करता है। B अविश्वसनीय है (model पूरे भरोसे के साथ गलत हो सकता है)। C overengineering है। D एक अलग समस्या हल करता है (मूड != जटिलता)।

---

## प्रश्न 4 (Scenario: Claude Code के साथ Code Generation)

**स्थिति:** आपको standard code review के लिए एक custom `/review` command चाहिए जो repository clone करने पर पूरी team को उपलब्ध हो।

**Command file कहाँ बनानी चाहिए?**

- A) Project repository में `.claude/commands/` **[सही उत्तर]**
- B) `~/.claude/commands/`
- C) Root `CLAUDE.md`
- D) `.claude/config.json`

**A क्यों:** `.claude/commands/` में रखे project commands version control में रहते हैं और अपने-आप सभी को उपलब्ध होते हैं। B निजी commands के लिए है। C instructions के लिए है, command definitions के लिए नहीं। D मौजूद ही नहीं है।

---

## प्रश्न 5 (Scenario: Claude Code के साथ Code Generation)

**स्थिति:** आपको एक monolith को microservices में बदलना है (दर्जनों files, service-boundary के निर्णय)।

**कौन-सा approach अपनाना चाहिए?**

- A) Planning mode: codebase explore करें, dependencies समझें, एक approach डिज़ाइन करें **[सही उत्तर]**
- B) धीरे-धीरे direct execution
- C) पहले से विस्तृत instructions के साथ direct execution
- D) Direct execution, और मुश्किल होने पर planning पर switch करें

**A क्यों:** Planning mode बड़े बदलावों, कई संभावित approaches और architectural निर्णयों के लिए ही बना है। B में महँगे rework का जोखिम है। C मानता है कि आप संरचना पहले से जानते हैं। D प्रतिक्रियात्मक (reactive) है।

---

## प्रश्न 6 (Scenario: Claude Code के साथ Code Generation)

**स्थिति:** एक codebase में अलग-अलग हिस्सों (React, API, database) के लिए अलग conventions हैं। Tests code के साथ ही रखे गए हैं। आप चाहते हैं कि conventions अपने-आप लागू हों।

**कौन-सा approach अपनाना चाहिए?**

- A) YAML frontmatter और glob patterns वाली `.claude/rules/` files **[सही उत्तर]**
- B) सब कुछ root CLAUDE.md में रखें
- C) `.claude/skills/` में skills
- D) हर directory में CLAUDE.md

**A क्यों:** Glob patterns (जैसे `**/*.test.tsx`) वाला `.claude/rules/` file paths के आधार पर conventions को अपने-आप लागू करता है—codebase में फैले tests के लिए आदर्श। B model के अनुमान पर निर्भर है। C manual/ज़रूरत पर है। D तब ठीक से काम नहीं करता जब संबंधित files कई directories में हों।

---

## प्रश्न 7 (Scenario: Multi-agent Research System)

**स्थिति:** System "रचनात्मक उद्योगों पर AI का प्रभाव" पर research करता है, लेकिन reports केवल visual art को कवर करती हैं। Coordinator ने विषय को इनमें बाँटा: "digital art में AI," "graphic design में AI," "photography में AI।"

**कारण क्या है?**

- A) Synthesis agent कमियाँ नहीं पकड़ता
- B) Coordinator ने task को बहुत संकीर्ण रूप से बाँटा **[सही उत्तर]**
- C) Web search agent पर्याप्त गहराई से नहीं खोजता
- D) Document analysis agent non-visual sources को filter कर देता है

**B क्यों:** Logs दिखाते हैं कि coordinator ने "रचनात्मक उद्योगों" को केवल visual उप-विषयों में बाँटा, और music, literature और film पूरी तरह छूट गए। Subagents ने सही ढंग से काम किया—समस्या उन्हें सौंपे गए काम में है।

---

## प्रश्न 8 (Scenario: Multi-agent Research System)

**स्थिति:** एक जटिल विषय पर research करते समय web-search subagent का timeout हो जाता है। आपको डिज़ाइन करना है कि error की जानकारी coordinator तक कैसे पहुँचे।

**कौन-सा error propagation approach समझदारी भरा recovery सबसे अच्छी तरह संभव बनाता है?**

- A) Coordinator को structured error context लौटाएँ: failure type, query, partial results और विकल्प **[सही उत्तर]**
- B) Subagent के अंदर exponential backoff के साथ automatic retries लागू करें, फिर एक generic "search unavailable" status लौटाएँ
- C) Subagent के अंदर timeout पकड़ें और सफलता के रूप में marked एक खाली result set लौटाएँ
- D) Timeout exception को एक top-level handler तक पहुँचाएँ जो पूरा workflow बंद कर दे

**A क्यों:** Structured error context coordinator को वह देता है जिसकी उसे यह तय करने के लिए ज़रूरत है कि बदली हुई query के साथ retry करे, कोई वैकल्पिक approach आज़माए, या partial results के साथ आगे बढ़े। B context को generic status के पीछे छिपा देता है। C विफलता को सफलता के रूप में छिपाता है। D बेवजह पूरा workflow रोक देता है।

---

## प्रश्न 9 (Scenario: Multi-agent Research System)

**स्थिति:** Results merge करते समय synthesis agent को अक्सर विशेष दावों की पुष्टि (verify) करनी पड़ती है। अभी, verification की ज़रूरत होने पर synthesis agent नियंत्रण coordinator को लौटा देता है, जो web-search agent को call करता है और फिर नए results के साथ synthesis दोबारा चलाता है। इससे हर task में 2–3 अतिरिक्त round trips जुड़ते हैं और latency 40% बढ़ जाती है। आपके आकलन से पता चलता है कि इनमें से 85% checks सरल fact checks हैं (तारीखें, नाम, आँकड़े), जबकि 15% को गहरी जाँच चाहिए।

**विश्वसनीयता बनाए रखते हुए overhead कैसे कम करें?**

- A) Synthesis agent को सरल checks के लिए एक सीमित `verify_fact` tool दें, और जटिल verification को coordinator से ही route करते रहें **[सही उत्तर]**
- B) सारी verification ज़रूरतों को एक batch में जमा करें और अंत में coordinator को लौटाएँ
- C) Synthesis agent को सभी web-search tools का पूरा access दें
- D) हर source के आसपास अतिरिक्त context पहले से cache करें

**A क्यों:** यह principle of least privilege लागू करता है: synthesis agent को 85% आम मामलों (सरल fact checks) के लिए ठीक उतना मिलता है जितना चाहिए, और जटिल जाँच के लिए coordinator वाला रास्ता बना रहता है। B blocking dependencies लाता है (बाद के synthesis चरण पहले verify किए गए तथ्यों पर निर्भर हो सकते हैं)। C ज़िम्मेदारियों का विभाजन तोड़ता है। D अनुमान पर आधारित caching पर निर्भर है जो ज़रूरतों का भरोसेमंद अनुमान नहीं लगा सकती।

---

## प्रश्न 10 (Scenario: CI के लिए Claude Code)

**स्थिति:** एक pipeline `claude "Analyze this pull request for security issues"` चलाती है, लेकिन interactive input के इंतज़ार में अटक जाती है।

**सही approach क्या है?**

- A) `-p` flag का उपयोग करें: `claude -p "Analyze this pull request for security issues"` **[सही उत्तर]**
- B) `CLAUDE_HEADLESS=true` सेट करें
- C) stdin को `/dev/null` से redirect करें
- D) `--batch` का उपयोग करें

**A क्यों:** `-p` (या `--print`) Claude Code को non-interactive mode में चलाने का documented तरीका है। यह prompt process करता है, stdout पर print करता है और बंद हो जाता है। बाकी विकल्प या तो मौजूद ही नहीं हैं या Unix के जुगाड़ (workarounds) हैं।

---

## प्रश्न 11 (Scenario: CI के लिए Claude Code)

**स्थिति:** Team automated analysis की API लागत कम करना चाहती है। Claude अभी real time में दो workflows चलाता है: (1) merge से पहले का एक blocking check जो developers के PR merge करने से पहले पूरा होना चाहिए, और (2) सुबह के review के लिए रात भर में बनने वाली tech-debt report। एक manager 50% बचत के लिए दोनों को Message Batches API पर ले जाने का प्रस्ताव देता है।

**इस प्रस्ताव का मूल्यांकन कैसे करें?**

- A) Batch processing केवल tech-debt reports के लिए; merge से पहले के checks के लिए real-time calls रखें **[सही उत्तर]**
- B) दोनों workflows को batch processing पर ले जाएँ और completion के लिए poll करें
- C) Batch results में क्रम की समस्याओं से बचने के लिए दोनों के लिए real-time calls रखें
- D) दोनों को batch processing पर ले जाएँ, और batch में बहुत देर लगे तो real time पर fallback करें

**A क्यों:** Message Batches API 50% बचाता है, लेकिन processing में 24 घंटे तक लग सकते हैं और कोई गारंटीड latency SLA नहीं है। इसलिए यह merge से पहले के blocking checks के लिए अनुपयुक्त है जहाँ developers इंतज़ार कर रहे हैं, लेकिन tech-debt reports जैसे रात के batch workloads के लिए आदर्श है।

---

## प्रश्न 12 (Scenario: Multi-file Code Review)

**स्थिति:** एक pull request inventory tracking module की 14 files बदलता है। सभी files का single-pass review असंगत परिणाम देता है: कुछ files पर विस्तृत comments लेकिन दूसरों पर सतही, स्पष्ट bugs छूट जाते हैं, और विरोधाभासी feedback मिलता है (एक file में किसी pattern को समस्याग्रस्त बताया जाता है, लेकिन दूसरी file के बिल्कुल वैसे ही code में उसे approve कर दिया जाता है)।

**Review को कैसे पुनर्गठित करें?**

- A) केंद्रित passes में बाँटें: हर file का local समस्याओं के लिए अलग analysis करें, फिर cross-file data flows के लिए एक अलग integration pass चलाएँ **[सही उत्तर]**
- B) Developers से बड़े PRs को 3–4 files के submissions में बाँटने को कहें
- C) सभी 14 files को एक pass में review करने के लिए बड़े context window वाले ऊँचे tier के model पर switch करें
- D) पूरे PR के तीन स्वतंत्र review passes चलाएँ और केवल वे समस्याएँ report करें जो कम से कम दो runs में मिलीं

**A क्यों:** केंद्रित passes सीधे मूल कारण—एक साथ कई files process करते समय attention dilution—को हल करते हैं। Per-file analysis एक जैसी गहराई सुनिश्चित करता है, और अलग integration pass cross-file समस्याएँ पकड़ता है। B system सुधारे बिना बोझ developers पर डाल देता है। C एक गलतफ़हमी है: बड़ा context attention की गुणवत्ता ठीक नहीं करता। D असंगत detections में सहमति की माँग करके वास्तविक bugs को दबा देता है।

---

# Practice Test

> 4 scenarios में 60 प्रश्न। Format और कठिनाई स्तर असली exam जैसा है।
> 
> आप इन प्रश्नों का अभ्यास exam जैसी HTML file में भी कर सकते हैं: [Practical Test (EN)](https://claude-guides.com/practice/?lang=hi#/ccar-f-practical)

## Scenario: Multi-agent Research System

---

## प्रश्न 1 (Scenario: Multi-agent Research System)

**स्थिति:** एक document analysis agent को पता चलता है कि दो विश्वसनीय sources में एक मुख्य metric के लिए सीधे विरोधाभासी आँकड़े हैं: एक सरकारी report 40% वृद्धि बताती है, जबकि एक industry analysis 12% बताता है। दोनों sources विश्वसनीय लगते हैं, और यह अंतर research के निष्कर्षों को काफ़ी प्रभावित कर सकता है। Document analysis agent को यह स्थिति सबसे प्रभावी ढंग से कैसे संभालनी चाहिए?

**कौन-सा approach सबसे प्रभावी है?**

- A) सबसे संभावित सही संख्या चुनने के लिए credibility heuristics लागू करें, उसी मान के साथ analysis पूरा करें, और अंतर का उल्लेख करते हुए एक footnote जोड़ें।
- B) दोनों संख्याओं को conflicting mark किए बिना analysis output में शामिल करें, और synthesis agent को व्यापक context के आधार पर तय करने दें कि किसका उपयोग करना है।
- C) Analysis रोकें और तुरंत coordinator को escalate करें, और आगे बढ़ने से पहले उससे तय करवाएँ कि कौन-सा source ज़्यादा प्रामाणिक है।
- D) दोनों संख्याओं के साथ analysis पूरा करें, source attribution के साथ conflict को स्पष्ट रूप से annotate करें, और synthesis को भेजने से पहले coordinator को तय करने दें कि data का सामंजस्य कैसे करना है। **[सही उत्तर]**

**D क्यों:** यह approach ज़िम्मेदारियों का विभाजन बनाए रखता है: analysis agent बिना रुकावट अपना मुख्य काम पूरा करता है, स्पष्ट attribution के साथ दोनों विरोधाभासी मान सुरक्षित रखता है, और सामंजस्य का काम सही तरीके से coordinator को सौंपता है, जिसके पास व्यापक context है।

---

## प्रश्न 2 (Scenario: Multi-agent Research System)

**स्थिति:** Web-search और document-analysis agents ने अपने tasks पूरे कर लिए हैं और परिणाम coordinator को लौटा दिए हैं। एक एकीकृत research report बनाने के लिए अगला कदम क्या है?

**कौन-सा अगला कदम सबसे उपयुक्त है?**

- A) हर agent coordinator को bypass करके अपने परिणाम सीधे report-writing agent को भेजता है।
- B) Document analysis agent web-search के परिणाम माँगता है और उन्हें अंदर ही merge करता है।
- C) Coordinator दोनों परिणाम sets को एकीकृत integration के लिए synthesis agent को भेजता है। **[सही उत्तर]**
- D) Coordinator दोनों agents के raw outputs को जोड़ता है और उन्हें अंतिम परिणाम के रूप में लौटाता है।

**C क्यों:** Coordinator–subagent architecture में coordinator दोनों परिणाम sets को केंद्रीकृत integration के लिए synthesis agent को भेजता है, जिससे नियंत्रण बना रहता है और उच्च-गुणवत्ता merging सुनिश्चित होती है।

---

## प्रश्न 3 (Scenario: Multi-agent Research System)

**स्थिति:** एक document analysis subagent PDF files process करते समय अक्सर विफल होता है: कुछ के sections corrupted हैं जो parsing exceptions पैदा करते हैं, कुछ password-protected हैं, और कभी-कभी parsing library बड़ी files पर अटक जाती है। अभी कोई भी exception तुरंत subagent को बंद कर देता है और coordinator को error लौटाता है, जिसे तय करना पड़ता है कि retry करे, skip करे या पूरा task विफल करे। इससे रोज़मर्रा के error handling में coordinator की ज़रूरत से ज़्यादा भागीदारी होती है। कौन-सा architectural सुधार सबसे प्रभावी है?

**कौन-सा सुधार सबसे प्रभावी है?**

- A) एक समर्पित error-handling agent बनाएँ जो एक shared queue से सभी failures monitor करे और recovery actions तय करे, और सीधे subagents को restart commands भेजे।
- B) Subagent को हमेशा success status के साथ partial results लौटाने के लिए configure करें, error details को metadata में रखें; coordinator सभी responses को सफल माने।
- C) Coordinator से सभी documents को subagent को भेजने से पहले validate करवाएँ, और विफलता पैदा कर सकने वाले documents को reject करें।
- D) Transient failures के लिए subagent में local recovery लागू करें और coordinator को केवल वे errors escalate करें जिन्हें वह हल नहीं कर सकता, जिनमें प्रयास किए गए कदम और partial results शामिल हों। **[सही उत्तर]**

**D क्यों:** Errors को उस सबसे निचले स्तर पर संभालें जो उन्हें हल करने में सक्षम हो। Local recovery coordinator का काम कम करता है, और वास्तव में recover न होने वाली समस्याएँ पूरे context और आंशिक प्रगति के साथ फिर भी escalate होती हैं।

---

## प्रश्न 4 (Scenario: Multi-agent Research System)

**स्थिति:** "रचनात्मक उद्योगों पर AI का प्रभाव" पर system चलाने के बाद आप देखते हैं कि हर subagent सफलतापूर्वक काम पूरा करता है: web-search agent प्रासंगिक articles ढूँढता है, document analysis agent उनका सही summary बनाता है, और synthesis agent सुसंगत text बनाता है। फिर भी, अंतिम reports केवल visual art को कवर करती हैं और music, literature और film पूरी तरह छूट जाते हैं। Coordinator logs में आप देखते हैं कि उसने विषय को तीन subtasks में बाँटा: "digital art में AI," "graphic design में AI," और "photography में AI।" सबसे संभावित मूल कारण क्या है?

**सबसे संभावित मूल कारण क्या है?**

- A) Synthesis agent के पास coverage की कमियाँ पकड़ने के instructions नहीं हैं।
- B) Document analysis agent बहुत सख़्त relevance मानदंडों के कारण non-visual sources को filter कर देता है।
- C) Coordinator का task decomposition बहुत संकीर्ण है, जो subagents को ऐसा काम सौंपता है जो सभी प्रासंगिक क्षेत्रों को कवर नहीं करता। **[सही उत्तर]**
- D) Web-search agent की queries अपर्याप्त हैं और ज़्यादा क्षेत्रों को कवर करने के लिए उन्हें व्यापक बनाना चाहिए।

**C क्यों:** Coordinator ने एक व्यापक विषय को केवल visual-art subtasks में बाँटा, और music, literature और film पूरी तरह छूट गए। चूँकि subagents ने अपना सौंपा गया काम सही ढंग से किया, इसलिए संकीर्ण decomposition ही स्पष्ट मूल कारण है।

---

## प्रश्न 5 (Scenario: Multi-agent Research System)

**स्थिति:** Web-search subagent माँगी गई 5 source categories में से केवल 3 के परिणाम लौटाता है (competitor sites और industry reports सफल होते हैं, लेकिन news archives और social feeds का timeout हो जाता है)। Document analysis subagent सभी दिए गए documents को सफलतापूर्वक process करता है। Synthesis subagent को मिली-जुली गुणवत्ता वाले upstream inputs से summary बनाना है। कौन-सी error-propagation रणनीति सबसे प्रभावी है?

**कौन-सी error-propagation रणनीति सबसे प्रभावी है?**

- A) केवल सफल sources के साथ synthesis जारी रखें और यह बताए बिना output बनाएँ कि कौन-सा data उपलब्ध नहीं था।
- B) Synthesis subagent coordinator को error लौटाता है, जिससे अधूरे data के कारण पूरा retry या task विफलता trigger होती है।
- C) Synthesis subagent synthesis शुरू करने से पहले coordinator से timeout वाले sources को लंबे timeout के साथ retry करने को कहता है।
- D) Synthesis output को coverage annotations के साथ संरचित करें जो बताएँ कि कौन-से निष्कर्ष अच्छी तरह समर्थित हैं और अनुपलब्ध sources के कारण कहाँ कमियाँ हैं। **[सही उत्तर]**

**D क्यों:** Coverage annotations पारदर्शिता के साथ graceful degradation लागू करते हैं, पूरे हो चुके काम का मूल्य बचाते हैं और अनिश्चितता को आगे पहुँचाते हैं ताकि confidence के बारे में सोच-समझकर निर्णय लिए जा सकें।

---

## प्रश्न 6 (Scenario: Multi-agent Research System)

**स्थिति:** Document analysis subagent को एक corrupted PDF file मिलती है जिसे वह parse नहीं कर सकता। System का error handling डिज़ाइन करते समय, इस विफलता को संभालने का सबसे प्रभावी तरीका क्या है?

**कौन-सा approach सबसे प्रभावी है?**

- A) Coordinator agent को context के साथ error लौटाएँ, ताकि वह तय कर सके कि आगे कैसे बढ़ना है। **[सही उत्तर]**
- B) Workflow में रुकावट से बचने के लिए corrupted document को चुपचाप छोड़ दें और बाकी files process करते रहें।
- C) विफलता report करने से पहले exponential backoff के साथ document को तीन बार parse करने का अपने-आप retry करें।
- D) एक exception फेंकें जो पूरे research workflow को बंद कर दे।

**A क्यों:** Coordinator को context के साथ error लौटाना सबसे प्रभावी है क्योंकि इससे coordinator सोच-समझकर निर्णय ले सकता है—file छोड़ना, कोई वैकल्पिक parsing तरीका आज़माना, या user को सूचित करना—और विफलता की जानकारी भी दिखती रहती है।

---

## प्रश्न 7 (Scenario: Multi-agent Research System)

**स्थिति:** Production logs एक लगातार pattern दिखाते हैं: "upload की गई quarterly report का analysis करो" जैसी requests 45% बार document analysis agent के बजाय web-search agent को route हो जाती हैं। Tool definitions देखने पर आप पाते हैं कि web-search agent के पास `analyze_content` नाम का tool है जिसका description है "content का analysis करता है और मुख्य जानकारी निकालता है," जबकि document analysis agent के पास `analyze_document` tool है जिसका description है "documents का analysis करता है और मुख्य जानकारी निकालता है।" गलत routing की समस्या कैसे ठीक करें?

**गलत routing की समस्या कैसे ठीक करें?**

- A) एक pre-routing classifier जोड़ें जो coordinator के delegation तय करने से पहले पहचाने कि user upload की गई files की बात कर रहा है या web content की।
- B) Web-search tool का नाम बदलकर `extract_web_results` करें और उसका description अपडेट करें: "web search और URLs से प्राप्त जानकारी को process करके लौटाता है।" **[सही उत्तर]**
- C) Coordinator prompt में सही routing दिखाने वाले few-shot उदाहरण जोड़ें: "User quarterly report upload करता है → document analysis agent" और "User किसी web page के बारे में पूछता है → web-search agent।"
- D) Document analysis tool के description को "upload की गई PDFs, Word docs और spreadsheets के लिए उपयोग करें" जैसे उदाहरणों के साथ विस्तृत करें, और web-search tool को वैसा ही छोड़ दें।

**B क्यों:** Web-search tool का नाम `extract_web_results` करना और उसके description में स्पष्ट रूप से web search और URLs का उल्लेख करना दोनों tool names और descriptions के बीच semantic overlap ख़त्म करके सीधे मूल कारण दूर करता है। इससे हर tool का उद्देश्य स्पष्ट हो जाता है, और coordinator document analysis को web search से भरोसेमंद तरीके से अलग पहचान पाता है।

---

## प्रश्न 8 (Scenario: Multi-agent Research System)

**स्थिति:** एक सहकर्मी प्रस्ताव देता है कि document analysis agent को coordinator को bypass करके अपने परिणाम सीधे synthesis agent को भेजने चाहिए। Subagents के बीच सारे communication के लिए coordinator को केंद्रीय hub बनाए रखने का मुख्य फ़ायदा क्या है?

**Coordinator को केंद्रीय hub बनाए रखने का मुख्य फ़ायदा क्या है?**

- A) Coordinator सभी interactions देख सकता है, errors को एक समान तरीके से संभाल सकता है, और तय कर सकता है कि हर subagent को कौन-सी जानकारी मिलनी चाहिए। **[सही उत्तर]**
- B) Coordinator subagents को जाने वाली कई requests को batch करता है, जिससे कुल API calls और latency कम होती है।
- C) Coordinator से routing automatic retry logic संभव बनाती है, जिसे agents के बीच सीधी calls support नहीं कर सकतीं।
- D) Subagents isolated memory का उपयोग करते हैं, और सीधे communication के लिए जटिल serialization चाहिए जो केवल coordinator कर सकता है।

**A क्यों:** Coordinator pattern सभी interactions की केंद्रीकृत visibility, पूरे system में एक समान error handling, और हर subagent को मिलने वाली जानकारी पर बारीक नियंत्रण देता है—ये star-आकार की communication topology के मुख्य फ़ायदे हैं।

---

## प्रश्न 9 (Scenario: Multi-agent Research System)

**स्थिति:** एक जटिल विषय पर research करते समय web-search subagent का timeout हो जाता है। आपको डिज़ाइन करना है कि इस विफलता की जानकारी coordinator को कैसे लौटाई जाए। कौन-सा error-propagation approach समझदारी भरा recovery सबसे अच्छी तरह संभव बनाता है?

**कौन-सा error-propagation approach समझदारी भरा recovery सबसे अच्छी तरह संभव बनाता है?**

- A) Coordinator को structured error context लौटाएँ जिसमें failure type, चलाई गई query, कोई भी partial results और संभावित वैकल्पिक approaches शामिल हों। **[सही उत्तर]**
- B) Subagent के अंदर timeout पकड़ें और सफल mark किया गया एक खाली result set लौटाएँ।
- C) Subagent के अंदर automatic exponential-backoff retries लागू करें, और retries ख़त्म होने के बाद ही एक generic "search unavailable" status लौटाएँ।
- D) Timeout exception को सीधे top-level handler तक पहुँचाएँ, जिससे पूरा research workflow बंद हो जाए।

**A क्यों:** Structured error context लौटाना—जिसमें failure type, चलाई गई query, partial results और वैकल्पिक approaches हों—coordinator को समझदारी भरे recovery निर्णय लेने के लिए सब कुछ देता है (जैसे बदली हुई query से retry या partial results के साथ आगे बढ़ना)। यह coordination-स्तर पर सोच-समझकर निर्णय लेने के लिए अधिकतम context बचाता है।

---

## प्रश्न 10 (Scenario: Multi-agent Research System)

**स्थिति:** अपने system design में आपने document analysis agent को एक सामान्य-उद्देश्य tool `fetch_url` का access दिया ताकि वह URL से documents download कर सके। Production logs दिखाते हैं कि यह agent अब अक्सर ad hoc web search करने के लिए search engine के results pages download करता है—यह व्यवहार web-search agent से route होना चाहिए—जिससे असंगत परिणाम आते हैं। कौन-सा सुधार सबसे प्रभावी है?

**कौन-सा सुधार सबसे प्रभावी है?**

- A) `fetch_url` को एक `load_document` tool से बदलें जो validate करे कि URLs document formats की ओर इशारा करते हैं। **[सही उत्तर]**
- B) Document analysis agent से `fetch_url` हटाएँ और सारी URL fetching को coordinator के माध्यम से web-search agent पर route करें।
- C) ऐसी filtering लागू करें जो ज्ञात search engine domains पर `fetch_url` calls को रोके और दूसरे URLs की अनुमति दे।
- D) Document analysis agent के prompt में instructions जोड़ें कि `fetch_url` का उपयोग केवल document URLs download करने के लिए हो, search के लिए नहीं।

**A क्यों:** सामान्य-उद्देश्य tool को एक document-specific tool से बदलना, जो URLs को document formats के विरुद्ध validate करता है, interface के स्तर पर क्षमता को सीमित करके मूल कारण ठीक करता है। यह principle of least privilege का पालन करता है और अनचाहे search व्यवहार को केवल हतोत्साहित करने के बजाय असंभव बना देता है।

---

## प्रश्न 11 (Scenario: Multi-agent Research System)

**स्थिति:** एक व्यापक विषय पर research करते समय आप देखते हैं कि web-search agent और document analysis agent एक ही उप-विषयों की जाँच करते हैं, जिससे उनके outputs में काफ़ी duplication होता है। Research की चौड़ाई या गहराई में आनुपातिक वृद्धि के बिना token उपयोग लगभग दोगुना हो जाता है। इसे संभालने का सबसे प्रभावी तरीका क्या है?

**इसे संभालने का सबसे प्रभावी तरीका क्या है?**

- A) दोनों agents को parallel में पूरा होने दें, फिर synthesis agent को भेजने से पहले coordinator से overlapping परिणामों का deduplication करवाएँ।
- B) Coordinator delegate करने से पहले research क्षेत्र को स्पष्ट रूप से बाँटता है, और हर agent को अलग उप-विषय या source types सौंपता है। **[सही उत्तर]**
- C) एक shared-state mechanism लागू करें जहाँ agents अपना मौजूदा focus area log करें ताकि दूसरे agents execution के दौरान duplication से dynamically बच सकें।
- D) Sequential execution पर switch करें जहाँ document analysis केवल web search पूरा होने के बाद चले, और duplication से बचने के लिए web-search परिणामों को context के रूप में उपयोग करे।

**B क्यों:** Delegate करने से पहले coordinator द्वारा research क्षेत्र को स्पष्ट रूप से बाँटना सबसे प्रभावी है क्योंकि यह कोई भी काम शुरू होने से पहले मूल कारण—अस्पष्ट task सीमाओं—को हल करता है। यह parallelism बनाए रखते हुए दोहराए गए प्रयास और बर्बाद tokens को रोकता है।

---

## प्रश्न 12 (Scenario: Multi-agent Research System)

**स्थिति:** Research के दौरान web-search subagent तीन source categories से query करता है और अलग-अलग परिणाम मिलते हैं: academic databases 15 प्रासंगिक papers लौटाते हैं, industry reports "0 results" लौटाते हैं, और patent databases "Connection timeout" लौटाते हैं। Coordinator तक error propagation डिज़ाइन करते समय, कौन-सा approach सबसे अच्छे recovery निर्णय संभव बनाता है?

**कौन-सा approach सबसे अच्छे recovery निर्णय संभव बनाता है?**

- A) परिणामों को एक single success-percentage metric में जोड़ें (जैसे "67% source coverage"), और विस्तृत logs माँगने पर उपलब्ध हों।
- B) "timeout" और "0 results" दोनों को ऐसी विफलताओं के रूप में report करें जिनमें coordinator के हस्तक्षेप की ज़रूरत है।
- C) Transient failures को अंदर ही retry करें और केवल लगातार बने रहने वाले errors report करें।
- D) Retry निर्णय की ज़रूरत वाले access failures (timeout) को सफल queries दर्शाने वाले valid खाली परिणामों ("0 results") से अलग पहचानें। **[सही उत्तर]**

**D क्यों:** Timeout (access failure) और "0 results" (valid खाली परिणाम) अर्थ में अलग परिणाम हैं जिनके लिए अलग responses चाहिए। इन्हें अलग पहचानने से coordinator patent database को retry कर सकता है, जबकि industry reports के "0 results" को एक valid, जानकारीपूर्ण finding के रूप में स्वीकार कर सकता है।

---

## प्रश्न 13 (Scenario: Multi-agent Research System)

**स्थिति:** Production monitoring synthesis की असंगत गुणवत्ता दिखाती है। जब aggregated results ~75K tokens के होते हैं, तो synthesis agent पहले 15K tokens (web-search headlines/snippets) और आख़िरी 10K tokens (document analysis के निष्कर्ष) की जानकारी भरोसेमंद तरीके से cite करता है, लेकिन बीच के 50K tokens में महत्वपूर्ण findings अक्सर छोड़ देता है—तब भी जब वे सीधे research प्रश्न का उत्तर देती हैं। Aggregated input को कैसे पुनर्गठित करें?

**Aggregated input को कैसे पुनर्गठित करें?**

- A) Model की भरोसेमंद processing सीमा में रहने के लिए aggregation से पहले सभी subagent outputs को 20K tokens से कम में summarize करें।
- B) Subagent परिणामों को synthesis agent को धीरे-धीरे stream करें, पहले web-search परिणाम पूरी तरह process करें, फिर document analysis परिणाम जोड़ें।
- C) Aggregated input की शुरुआत में मुख्य findings का summary रखें और आसान navigation के लिए विस्तृत परिणामों को स्पष्ट section headings के साथ व्यवस्थित करें। **[सही उत्तर]**
- D) ऐसा rotation लागू करें जो research tasks में बारी-बारी से बदले कि किस subagent के परिणाम पहले आएँ, ताकि समय के साथ दोनों sources को बराबर शीर्ष स्थान मिले।

**C क्यों:** शुरुआत में मुख्य findings का summary रखना primacy effect का लाभ उठाता है, जिससे महत्वपूर्ण जानकारी सबसे भरोसेमंद तरीके से process होने वाली जगह पर रहती है। पूरे input में स्पष्ट section headings जोड़ने से model को बीच के content तक पहुँचने और उस पर ध्यान देने में मदद मिलती है, जो सीधे "lost in the middle" समस्या को कम करता है।

---

## प्रश्न 14 (Scenario: Multi-agent Research System)

**स्थिति:** Testing में web-search agent (page content सहित 85K tokens) और document analysis agent (chains of thought सहित 70K tokens) का संयुक्त output कुल 155K tokens है, लेकिन synthesis agent 50K tokens से कम के inputs के साथ सबसे अच्छा प्रदर्शन करता है। कौन-सा समाधान सबसे प्रभावी है?

**कौन-सा समाधान सबसे प्रभावी है?**

- A) Upstream agents को बदलें ताकि वे verbose content और reasoning के बजाय structured data (मुख्य तथ्य, quotes, relevance scores) लौटाएँ। **[सही उत्तर]**
- B) एक intermediate summarization agent जोड़ें जो synthesis को भेजने से पहले findings को संक्षिप्त करे।
- C) Synthesis agent से findings को क्रमिक batches में process करवाएँ, calls के बीच state बनाए रखते हुए।
- D) Findings को एक vector database में रखें और synthesis agent को काम के दौरान query करने के लिए search tools दें।

**A क्यों:** Upstream agents को structured data लौटाने के लिए बदलना ज़रूरी जानकारी बचाते हुए source पर ही token की मात्रा कम करके मूल कारण ठीक करता है। यह भारी page content और reasoning traces भेजने से बचाता है जो synthesis चरण को बेहतर बनाए बिना tokens बढ़ाते हैं।

---

## प्रश्न 15 (Scenario: Multi-agent Research System)

**स्थिति:** Testing में आप देखते हैं कि results merge करते समय synthesis agent को अक्सर विशेष दावों को verify करना पड़ता है। अभी, verification की ज़रूरत होने पर synthesis agent नियंत्रण coordinator को लौटा देता है, जो web-search agent को call करता है और फिर परिणामों के साथ synthesis को दोबारा invoke करता है। इससे हर task में 2–3 अतिरिक्त loops जुड़ते हैं और latency 40% बढ़ जाती है। आपके आकलन से पता चलता है कि इनमें से 85% verifications सरल fact checks हैं (तारीखें, नाम, आँकड़े) और 15% को गहरी research चाहिए। कौन-सा approach system की विश्वसनीयता बनाए रखते हुए overhead को सबसे प्रभावी ढंग से कम करता है?

**कौन-सा approach सबसे प्रभावी है?**

- A) Synthesis agent को सभी web-search tools का access दें ताकि वह coordinator loops के बिना किसी भी verification ज़रूरत को सीधे संभाल सके।
- B) Synthesis agent से सारी verification ज़रूरतें जमा करवाएँ और अंत में उन्हें batch के रूप में coordinator को लौटवाएँ, जो फिर उन सभी को एक साथ web-search agent को भेजे।
- C) Web-search agent से शुरुआती research के दौरान हर source के आसपास अतिरिक्त context पहले से cache करवाएँ, इस अनुमान में कि synthesis को verification की ज़रूरत होगी।
- D) Synthesis agent को सरल checks के लिए सीमित दायरे वाला `verify_fact` tool दें, और जटिल verifications को coordinator के माध्यम से web-search agent पर route करें। **[सही उत्तर]**

**D क्यों:** सीमित दायरे वाला fact-verification tool synthesis agent को 85% सरल checks सीधे संभालने देता है, जिससे ज़्यादातर loops ख़त्म हो जाते हैं, और 15% जटिल verifications के लिए coordinator delegation का रास्ता बना रहता है। यह least privilege लागू करते हुए latency को काफ़ी कम करता है।

---

## Scenario: Continuous Integration के लिए Claude Code

---

## प्रश्न 16 (Scenario: Continuous Integration के लिए Claude Code)

**स्थिति:** आपकी CI pipeline code review के लिए project context देने हेतु CLAUDE.md का उपयोग करते हुए Claude Code CLI (`--print` mode में) चलाती है, और developers आमतौर पर reviews को ठोस पाते हैं। लेकिन वे बताते हैं कि findings को workflow में जोड़ना मुश्किल है—Claude वर्णनात्मक paragraphs देता है जिन्हें हाथ से PR comments में copy करना पड़ता है। Team चाहती है कि हर finding को code में संबंधित जगह पर एक अलग inline PR comment के रूप में अपने-आप post किया जाए, जिसके लिए file path, line number, severity level और suggested fix वाला structured data चाहिए। कौन-सा approach सबसे प्रभावी है?

**कौन-सा approach सबसे प्रभावी है?**

- A) CLAUDE.md में structured findings के उदाहरणों के साथ एक "Review के लिए Output Format" section जोड़ें ताकि Claude project context से अपेक्षित format सीखे।
- B) Structured findings लागू करने के लिए CLI flags `--output-format json` और `--json-schema` का उपयोग करें, फिर output को parse करके GitHub API से inline comments post करें। **[सही उत्तर]**
- C) Review prompt में स्पष्ट formatting instructions शामिल करें कि हर finding `[FILE:path] [LINE:n] [SEVERITY:level] ...` जैसे parse करने योग्य template का पालन करे।
- D) वर्णनात्मक review format रखें लेकिन एक summarization चरण जोड़ें जो Claude से findings का structured JSON summary बनवाए।

**B क्यों:** `--json-schema` के साथ `--output-format json` का उपयोग CLI के स्तर पर structured output लागू करता है, और ज़रूरी fields (file path, line number, severity, suggested fix) के साथ सही JSON की गारंटी देता है, जिसे भरोसेमंद तरीके से parse करके GitHub API से inline PR comments के रूप में post किया जा सकता है। यह structured output के लिए ही बनी built-in CLI क्षमताओं का उपयोग करता है।

---

## प्रश्न 17 (Scenario: Continuous Integration के लिए Claude Code)

**स्थिति:** आपकी team code suggestions बनाने के लिए Claude Code का उपयोग करती है, लेकिन आप एक pattern देखते हैं: गैर-स्पष्ट समस्याएँ—edge cases तोड़ने वाले performance optimizations, अप्रत्याशित रूप से व्यवहार बदलने वाले cleanups—तभी पकड़ी जाती हैं जब team का कोई दूसरा सदस्य PR review करता है। Generation के दौरान Claude की reasoning दिखाती है कि उसने इन मामलों पर विचार किया था लेकिन निष्कर्ष निकाला कि उसका approach सही है। कौन-सा approach इस self-check सीमा के मूल कारण को सीधे संबोधित करता है?

**कौन-सा approach सीधे मूल कारण को संबोधित करता है?**

- A) Generator की reasoning तक access के बिना बदलावों को review करने के लिए Claude Code का एक दूसरा स्वतंत्र instance चलाएँ। **[सही उत्तर]**
- B) Suggestions बनाने से पहले ज़्यादा गहन विचार के लिए generation चरण में extended thinking mode चालू करें।
- C) Generation prompt में स्पष्ट self-review instructions जोड़ें, जिसमें Claude से output अंतिम करने से पहले अपने suggestions की आलोचना करने को कहा जाए।
- D) Prompt context में पूरी test files और documentation शामिल करें ताकि Claude generation के दौरान अपेक्षित व्यवहार बेहतर समझे।

**A क्यों:** Generator की reasoning तक access के बिना दूसरा स्वतंत्र Claude Code instance confirmation bias से बचकर सीधे मूल कारण को संबोधित करता है। यह "नई नज़र" वाला दृष्टिकोण इंसानी peer review जैसा है, जहाँ दूसरा reviewer वे समस्याएँ पकड़ता है जिन्हें लेखक ने तर्क से सही ठहरा दिया था।

---

## प्रश्न 18 (Scenario: Continuous Integration के लिए Claude Code)

**स्थिति:** आपका code review component iterative है: Claude बदली हुई file का analysis करता है, फिर अंतिम feedback देने से पहले context समझने के लिए tool calls से संबंधित files (imports, base classes, tests) माँग सकता है। आपका application एक tool define करता है जिससे Claude file contents माँग सकता है; Claude tool call करता है, परिणाम पाता है और analysis जारी रखता है। आप API लागत कम करने के लिए batch processing का मूल्यांकन कर रहे हैं। इस workflow के लिए batch processing पर विचार करते समय मुख्य technical सीमा क्या है?

**मुख्य technical सीमा क्या है?**

- A) Batch processing में outputs को input requests से जोड़ने के लिए correlation IDs नहीं होते।
- B) Asynchronous model request के बीच में tools execute करके परिणाम नहीं लौटा सकता ताकि Claude analysis जारी रखे। **[सही उत्तर]**
- C) Batch API request parameters में tool definitions support नहीं करता।
- D) Batch processing की 24 घंटे तक की latency pull request feedback के लिए बहुत धीमी है, हालाँकि workflow अन्यथा काम करेगा।

**B क्यों:** "Fire-and-forget" asynchronous Batch API model में request के दौरान tool call को intercept करने, tool execute करने और परिणाम लौटाने का कोई mechanism नहीं है ताकि Claude analysis जारी रख सके। यह उन iterative tool-calling workflows के साथ मूल रूप से असंगत है जिन्हें एक ही logical interaction में कई tool request/response rounds चाहिए।

---

## प्रश्न 19 (Scenario: Continuous Integration के लिए Claude Code)

**स्थिति:** आपका CI/CD system Claude-आधारित तीन analyses चलाता है: (1) हर PR पर तेज़ style checks जो पूरे होने तक merge रोकते हैं, (2) पूरे codebase का व्यापक साप्ताहिक security audit, और (3) हाल में बदले modules के लिए रात में test-case generation। Message Batches API 50% बचत देता है लेकिन processing में 24 घंटे तक लग सकते हैं। आप स्वीकार्य developer experience बनाए रखते हुए API लागत optimize करना चाहते हैं। कौन-सा संयोजन हर task को सही API approach से जोड़ता है?

**कौन-सा संयोजन सही है?**

- A) 50% बचत अधिकतम करने के लिए तीनों tasks के लिए Message Batches API का उपयोग करें, और pipeline को batch completion के लिए poll करने को configure करें।
- B) PR style checks के लिए synchronous calls; साप्ताहिक security audits और रात के test generation के लिए Message Batches API। **[सही उत्तर]**
- C) एक जैसे response times के लिए तीनों tasks में synchronous calls, और workloads में लागत कम करने के लिए prompt caching पर निर्भर रहें।
- D) PR style checks और रात के test generation के लिए synchronous calls; केवल साप्ताहिक security audits के लिए Message Batches API।

**B क्यों:** PR style checks developers को रोकते हैं और synchronous calls से तुरंत responses चाहिए, जबकि साप्ताहिक security audits और रात का test generation लचीली deadlines वाले scheduled tasks हैं जो 24 घंटे की batch window सह सकते हैं—जिससे दोनों में 50% बचत मिलती है।

---

## प्रश्न 20 (Scenario: Continuous Integration के लिए Claude Code)

**स्थिति:** आपके automated reviews वास्तविक समस्याएँ ढूँढते हैं, लेकिन developers बताते हैं कि feedback actionable नहीं है। Findings में "जटिल ticket routing logic" या "संभावित null pointer" जैसे वाक्यांश होते हैं, बिना यह बताए कि वास्तव में क्या बदलना है। जब आप "हमेशा ठोस fix suggestions शामिल करें" जैसे विस्तृत instructions जोड़ते हैं, तब भी model असंगत output देता है—कभी विस्तृत, कभी अस्पष्ट। कौन-सी prompting तकनीक सबसे भरोसेमंद तरीके से लगातार actionable feedback देती है?

**कौन-सी prompting तकनीक सबसे भरोसेमंद है?**

- A) Feedback format के हर हिस्से (location, issue, severity, proposed fix) के लिए और स्पष्ट ज़रूरतों के साथ instructions को और निखारें।
- B) Context window को बढ़ाकर आसपास का ज़्यादा codebase शामिल करें ताकि model के पास ठोस fixes सुझाने के लिए पर्याप्त जानकारी हो।
- C) Two-pass approach लागू करें जहाँ एक prompt समस्याएँ पहचाने और दूसरा fixes बनाए, जिससे specialization संभव हो।
- D) सटीक ज़रूरी format दिखाने वाले 3–4 few-shot उदाहरण जोड़ें: पहचानी गई समस्या, code में location, ठोस fix suggestion। **[सही उत्तर]**

**D क्यों:** जब केवल instructions से परिवर्तनशील परिणाम मिलते हैं, तो एक जैसा output format पाने के लिए few-shot उदाहरण सबसे प्रभावी तकनीक हैं। सटीक वांछित संरचना (issue, location, ठोस fix) दिखाने वाले 3–4 उदाहरण model को पालन करने के लिए एक ठोस pattern देते हैं, जो अमूर्त instructions से ज़्यादा भरोसेमंद है।

---

## प्रश्न 21 (Scenario: Continuous Integration के लिए Claude Code)

**स्थिति:** आपकी CI pipeline में Claude-आधारित दो code review modes हैं: एक pre-merge-commit hook जो पूरा होने तक PR merge रोकता है, और एक "deep analysis" जो रात भर चलता है, batch completion के लिए poll करता है, और PR पर विस्तृत suggestions post करता है। आप Message Batches API से API लागत कम करना चाहते हैं, जो 50% बचत देता है लेकिन polling की ज़रूरत होती है और 24 घंटे तक लग सकते हैं। किस mode में batch processing का उपयोग होना चाहिए?

**किस mode में batch processing का उपयोग होना चाहिए?**

- A) केवल pre-merge-commit hook।
- B) केवल deep analysis। **[सही उत्तर]**
- C) दोनों modes।
- D) किसी भी mode में नहीं।

**B क्यों:** Deep analysis batch processing के लिए आदर्श है क्योंकि यह पहले से ही रात भर चलता है, देरी सह सकता है, और परिणाम प्रकाशित करने से पहले polling model का उपयोग करता है—जो Message Batches API के asynchronous, polling-आधारित architecture से मेल खाता है और 50% बचत देता है।

---

## प्रश्न 22 (Scenario: Continuous Integration के लिए Claude Code)

**स्थिति:** आपका automated review comments और docstrings का analysis करता है। मौजूदा prompt Claude को "जाँचें कि comments सटीक और अद्यतन हैं" का निर्देश देता है। Findings अक्सर स्वीकार्य patterns (TODO markers, सरल विवरण) को flag करती हैं, जबकि उन comments को छोड़ देती हैं जो ऐसे व्यवहार का वर्णन करते हैं जिसे code अब लागू नहीं करता। कौन-सा बदलाव इस असंगत analysis के मूल कारण को संबोधित करता है?

**कौन-सा बदलाव मूल कारण को संबोधित करता है?**

- A) `git blame` data शामिल करें ताकि Claude उन comments को पहचान सके जो हाल के code बदलावों से पहले के हैं।
- B) भ्रामक comments के few-shot उदाहरण जोड़ें ताकि model codebase में मिलते-जुलते patterns पहचान सके।
- C) Noise कम करने के लिए analysis से पहले TODO, FIXME और वर्णनात्मक comment patterns को filter करें।
- D) स्पष्ट मानदंड तय करें: comments को केवल तब flag करें जब उनके द्वारा बताया गया व्यवहार code के वास्तविक व्यवहार का विरोध करता हो। **[सही उत्तर]**

**D क्यों:** स्पष्ट मानदंड—comments को केवल तब flag करना जब बताया गया व्यवहार code के वास्तविक व्यवहार का विरोध करे—एक अस्पष्ट instruction को समस्या की सटीक परिभाषा से बदलकर सीधे मूल कारण को संबोधित करता है। इससे स्वीकार्य patterns पर false positives और वास्तव में भ्रामक comments के छूटने, दोनों में कमी आती है।

---

## प्रश्न 23 (Scenario: Continuous Integration के लिए Claude Code)

**स्थिति:** आपका automated code review system असंगत severity ratings दिखाता है—null pointer जोखिम जैसी मिलती-जुलती समस्याओं को कुछ PRs में "critical" और दूसरों में केवल "medium" rate किया जाता है। Developer surveys बढ़ता अविश्वास दिखाते हैं—कई लोग findings को बिना पढ़े ख़ारिज करने लगे हैं क्योंकि "आधी गलत होती हैं।" ज़्यादा false-positive वाली categories सटीक categories पर भी भरोसा कम कर रही हैं। कौन-सा approach system सुधारते हुए developers का भरोसा सबसे अच्छी तरह वापस लाता है?

**कौन-सा approach developers का भरोसा सबसे अच्छी तरह वापस लाता है?**

- A) ज़्यादा false-positive वाली categories (style, naming, documentation) को अस्थायी रूप से बंद करें और prompts सुधारते समय केवल उच्च-सटीकता वाली categories रखें। **[सही उत्तर]**
- B) सभी categories चालू रखें लेकिन हर finding के साथ confidence scores दिखाएँ ताकि developers तय कर सकें कि किसकी जाँच करनी है।
- C) सभी categories चालू रखें और अगले कुछ हफ़्तों में हर category की accuracy सुधारने के लिए few-shot उदाहरण जोड़ें।
- D) कुल false-positive rate कम करने के लिए सभी categories में एक समान सख़्ती कम करें।

**A क्यों:** ज़्यादा false-positive वाली categories को अस्थायी रूप से बंद करना उन noisy findings को हटाकर भरोसे का क्षरण तुरंत रोकता है जिनके कारण developers सब कुछ ख़ारिज कर देते हैं, और security व correctness जैसी उच्च-सटीकता वाली categories का मूल्य बचाता है। इससे समस्याग्रस्त categories को फिर से चालू करने से पहले उनके prompts सुधारने का समय भी मिलता है।

---

## प्रश्न 24 (Scenario: Continuous Integration के लिए Claude Code)

**स्थिति:** आपका automated review हर PR के लिए test-case suggestions बनाता है। Course completion tracking जोड़ने वाले एक PR को review करते समय Claude 10 test cases सुझाता है, लेकिन developer feedback दिखाता है कि उनमें से 6 उन scenarios को दोहराते हैं जो मौजूदा test suite में पहले से कवर हैं। कौन-सा बदलाव duplicate suggestions को सबसे प्रभावी ढंग से कम करता है?

**कौन-सा बदलाव सबसे प्रभावी है?**

- A) मौजूदा test file को context में शामिल करें ताकि Claude तय कर सके कि कौन-से scenarios पहले से कवर हैं। **[सही उत्तर]**
- B) Suggestions की माँगी गई संख्या 10 से घटाकर 5 करें, यह मानते हुए कि Claude सबसे मूल्यवान मामलों को पहले प्राथमिकता देता है।
- C) Instructions जोड़ें कि Claude success paths के बजाय केवल edge cases और error conditions पर ध्यान दे।
- D) Post-processing लागू करें जो keyword overlap से मौजूदा test names से मेल खाने वाले descriptions वाले suggestions को filter करे।

**A क्यों:** मौजूदा test file शामिल करना duplication के मूल कारण को ठीक करता है: Claude पहले से कवर scenarios सुझाने से तभी बच सकता है जब उसे पता हो कि कौन-से tests पहले से मौजूद हैं। इससे Claude को वास्तव में नए, मूल्यवान tests प्रस्तावित करने के लिए ज़रूरी जानकारी मिलती है।

---

## प्रश्न 25 (Scenario: Continuous Integration के लिए Claude Code)

**स्थिति:** शुरुआती automated review में 12 findings मिलने के बाद, एक developer समस्याएँ ठीक करने के लिए नए commits push करता है। Review दोबारा चलाने पर 8 findings मिलती हैं, लेकिन developers बताते हैं कि उनमें से 5 उस code पर पिछले comments को दोहराती हैं जो नए commits में पहले ही ठीक हो चुका है। पूर्णता बनाए रखते हुए इस अनावश्यक feedback को ख़त्म करने का सबसे प्रभावी तरीका क्या है?

**अनावश्यक feedback ख़त्म करने का सबसे प्रभावी तरीका क्या है?**

- A) Review केवल PR बनने पर और merge से पहले की अंतिम स्थिति में चलाएँ, बीच के commits छोड़ दें।
- B) Comments post करने से पहले एक post-processing filter जोड़ें जो file paths और issue descriptions से पिछली findings से मेल खाने वाली findings हटा दे।
- C) Review का दायरा सबसे हाल के push में बदली files तक सीमित करें, पिछले commits की files को छोड़ दें।
- D) पिछली review findings को context में शामिल करें और Claude को केवल नई या अभी भी अनसुलझी समस्याएँ report करने का निर्देश दें। **[सही उत्तर]**

**D क्यों:** पिछली review findings को context में शामिल करने से Claude नई समस्याओं को उन समस्याओं से अलग पहचान पाता है जो हाल के commits में पहले ही ठीक हो चुकी हैं। यह review की पूर्णता बनाए रखता है और ठीक हो चुके code पर अनावश्यक feedback से बचने के लिए Claude की reasoning का उपयोग करता है।

---

## प्रश्न 26 (Scenario: Continuous Integration के लिए Claude Code)

**स्थिति:** आपकी pipeline script `claude "Analyze this pull request for security issues"` चलाती है, लेकिन job अनिश्चित काल तक अटक जाता है। Logs दिखाते हैं कि Claude Code interactive input का इंतज़ार कर रहा है। Automated pipeline में Claude Code चलाने का सही approach क्या है?

**सही approach क्या है?**

- A) `--batch` flag जोड़ें: `claude --batch "Analyze this pull request for security issues"`।
- B) `-p` flag जोड़ें: `claude -p "Analyze this pull request for security issues"`। **[सही उत्तर]**
- C) stdin को `/dev/null` से redirect करें: `claude "Analyze this pull request for security issues" < /dev/null`।
- D) Command चलाने से पहले environment variable `CLAUDE_HEADLESS=true` सेट करें।

**B क्यों:** `-p` (या `--print`) flag Claude Code को non-interactive रूप से चलाने का documented तरीका है। यह prompt process करता है, परिणाम stdout पर print करता है, और user input का इंतज़ार किए बिना बंद हो जाता है—CI/CD pipelines के लिए आदर्श।

---

## प्रश्न 27 (Scenario: Continuous Integration के लिए Claude Code)

**स्थिति:** एक pull request inventory tracking module की 14 files बदलता है। सभी files का एक साथ analysis करने वाला single-pass review असंगत परिणाम देता है: कुछ files पर विस्तृत feedback लेकिन दूसरों पर सतही comments, स्पष्ट bugs छूट जाते हैं, और विरोधाभासी feedback (एक file में किसी pattern को flag किया जाता है, लेकिन उसी PR की दूसरी file में बिल्कुल वैसे ही code को approve कर दिया जाता है)। Review को कैसे पुनर्गठित करें?

**Review को कैसे पुनर्गठित करें?**

- A) पूरे PR के तीन स्वतंत्र review passes चलाएँ और केवल वे समस्याएँ flag करें जो तीन में से कम से कम दो runs में आएँ।
- B) केंद्रित passes में बाँटें: हर file को local समस्याओं के लिए अलग से review करें, फिर cross-file data flows की जाँच के लिए एक अलग integration-केंद्रित pass चलाएँ। **[सही उत्तर]**
- C) Automated review चलाने से पहले developers से बड़े PRs को 3–4 files के छोटे submissions में बाँटने को कहें।
- D) बड़े context window वाले बड़े model पर switch करें ताकि वह एक pass में सभी 14 files पर पर्याप्त ध्यान दे सके।

**B क्यों:** केंद्रित per-file passes मूल कारण—attention dilution—को संबोधित करते हैं, एक जैसी गहराई और भरोसेमंद local issue detection सुनिश्चित करते हैं। फिर एक अलग integration-केंद्रित pass dependency और data-flow interactions जैसी cross-file चिंताओं को कवर करता है।

---

## प्रश्न 28 (Scenario: Continuous Integration के लिए Claude Code)

**स्थिति:** आपका automated code review प्रति pull request औसतन 15 findings देता है, और developers 40% false-positive rate बताते हैं। रुकावट जाँच के समय में है: developers को fix या dismiss करने का निर्णय लेने से पहले हर finding में click करके Claude का तर्क पढ़ना पड़ता है। आपके CLAUDE.md में पहले से स्वीकार्य patterns के व्यापक नियम हैं, और stakeholders ने ऐसा हर approach अस्वीकार कर दिया जो developers के देखने से पहले findings को filter करे। कौन-सा बदलाव जाँच के समय को सबसे अच्छी तरह संबोधित करता है?

**कौन-सा बदलाव जाँच के समय को सबसे अच्छी तरह संबोधित करता है?**

- A) Claude से हर finding में सीधे अपना तर्क और confidence का अनुमान शामिल करवाएँ। **[सही उत्तर]**
- B) एक post-processor जोड़ें जो finding patterns का analysis करे और historical false-positive signatures से मेल खाने वालों को अपने-आप दबा दे।
- C) Findings को "blocking issues" बनाम "suggestions" में categorize करें, और हर स्तर के लिए अलग review ज़रूरतें रखें।
- D) Claude को केवल high-confidence findings दिखाने के लिए configure करें, और अनिश्चित flags को developers के देखने से पहले filter करें।

**A क्यों:** हर finding में सीधे तर्क और confidence शामिल करने से developers हर finding खोले बिना जल्दी से triage कर सकते हैं, जिससे जाँच का समय कम होता है। यह "कोई filtering नहीं" की शर्त पूरी करता है क्योंकि सभी findings दिखती रहती हैं, और developers का निर्णय लेना तेज़ होता है।

---

## प्रश्न 29 (Scenario: Continuous Integration के लिए Claude Code)

**स्थिति:** आपके automated code review के analysis से finding category के अनुसार false-positive rates में बड़ा अंतर दिखता है: security/correctness findings में 8% false positives, performance findings में 18%, style/naming findings में 52%, और documentation findings में 48%। Developer surveys बढ़ता अविश्वास दिखाते हैं—कई लोग findings को बिना पढ़े ख़ारिज करने लगे हैं क्योंकि "आधी गलत होती हैं।" ज़्यादा false-positive वाली categories सटीक categories पर भी भरोसा कम कर रही हैं। कौन-सा approach system सुधारते हुए developers का भरोसा सबसे अच्छी तरह वापस लाता है?

**कौन-सा approach developers का भरोसा सबसे अच्छी तरह वापस लाता है?**

- A) ज़्यादा false-positive वाली categories (style, naming, documentation) को अस्थायी रूप से बंद करें और prompts सुधारते समय केवल उच्च-सटीकता वाली categories रखें। **[सही उत्तर]**
- B) सभी categories चालू रखें लेकिन हर finding के साथ confidence scores दिखाएँ ताकि developers तय कर सकें कि किसकी जाँच करनी है।
- C) सभी categories चालू रखें और अगले कुछ हफ़्तों में हर category की accuracy सुधारने के लिए few-shot उदाहरण जोड़ें।
- D) कुल false-positive rate कम करने के लिए सभी categories में एक समान सख़्ती कम करें।

**A क्यों:** ज़्यादा false-positive वाली categories को अस्थायी रूप से बंद करना उन noisy findings को हटाकर भरोसे का क्षरण तुरंत रोकता है जिनके कारण developers सब कुछ ख़ारिज कर देते हैं, और security व correctness जैसी उच्च-सटीकता वाली categories का मूल्य बचाता है। इससे समस्याग्रस्त categories को फिर से चालू करने से पहले उनके prompts सुधारने का समय भी मिलता है।

---

## प्रश्न 30 (Scenario: Continuous Integration के लिए Claude Code)

**स्थिति:** आपकी team automated analysis की API लागत कम करना चाहती है। अभी synchronous Claude calls दो workflows चलाती हैं: (1) merge से पहले का एक blocking check जो developers के merge करने से पहले पूरा होना चाहिए, और (2) अगली सुबह review के लिए रात भर में बनने वाली technical debt report। आपके manager 50% बचत के लिए दोनों को Message Batches API पर ले जाने का प्रस्ताव देते हैं। इस प्रस्ताव का मूल्यांकन कैसे करें?

**इस प्रस्ताव का मूल्यांकन कैसे करें?**

- A) दोनों को batch processing पर ले जाएँ, और batches में बहुत देर लगे तो synchronous calls पर fallback करें।
- B) दोनों workflows को batch processing पर ले जाएँ और completion verify करने के लिए status polling करें।
- C) Batch processing केवल technical debt reports के लिए; merge से पहले के checks के लिए synchronous calls रखें। **[सही उत्तर]**
- D) Batch results के क्रम की समस्याओं से बचने के लिए दोनों workflows में synchronous calls रखें।

**C क्यों:** Message Batches API processing में बिना latency SLA के 24 घंटे तक लग सकते हैं, जो रात की technical debt reports के लिए स्वीकार्य है लेकिन merge से पहले के blocking checks के लिए अस्वीकार्य है जहाँ developers इंतज़ार करते हैं। यह latency ज़रूरतों के आधार पर हर workflow को सही API से जोड़ता है।

---

## Scenario: Claude Code के साथ Code Generation

---

## प्रश्न 31 (Scenario: Claude Code के साथ Code Generation)

**स्थिति:** आपने Claude Code से एक function लागू करने को कहा जो API responses को एक internal normalized format में बदले। दो iterations के बाद भी output की संरचना अपेक्षा से मेल नहीं खाती—कुछ fields अलग तरह से nested हैं और timestamps गलत format में हैं। आपने ज़रूरतें गद्य (prose) में बताई थीं, लेकिन Claude हर बार उन्हें अलग तरह से समझता है।

**अगले iteration के लिए कौन-सा approach सबसे प्रभावी है?**

- A) अपेक्षित output संरचना बताने वाला एक JSON schema लिखें और हर iteration के बाद Claude के output को उसके विरुद्ध validate करें।
- B) प्रतिनिधि API responses के लिए अपेक्षित transformation दिखाने वाले 2–3 ठोस input-output उदाहरण दें। **[सही उत्तर]**
- C) सटीक field mappings, nesting नियमों और timestamp format strings को बताते हुए ज़रूरतों को ज़्यादा technical सटीकता से दोबारा लिखें।
- D) Claude से ज़रूरतों की अपनी मौजूदा समझ समझाने को कहें ताकि पता चले कि व्याख्याएँ कहाँ अलग होती हैं।

**B क्यों:** ठोस input-output उदाहरण Claude को सटीक अपेक्षित transformation परिणाम दिखाकर गद्य विवरणों में निहित अस्पष्टता को दूर करते हैं। यह field nesting और timestamp formatting के लिए स्पष्ट patterns देकर सीधे मूल कारण—text ज़रूरतों की गलत व्याख्या—को संबोधित करता है।

---

## प्रश्न 32 (Scenario: Claude Code के साथ Code Generation)

**स्थिति:** आपको Slack को एक नए notification channel के रूप में जोड़ना है। मौजूदा codebase में email, SMS और push channels के लिए स्पष्ट, स्थापित patterns हैं। लेकिन Slack का API मूल रूप से अलग integration approaches देता है—incoming webhooks (सरल, एक-तरफ़ा), bot tokens (delivery confirmation और programmatic control support करते हैं), या Slack Apps (दो-तरफ़ा events, workspace approval ज़रूरी)। आपका task कहता है "Slack support जोड़ें" लेकिन integration method नहीं बताता और न ही delivery tracking जैसे advanced features की माँग करता है।

**इस task को कैसे करें?**

- A) मौजूदा एक-तरफ़ा notification pattern से मेल खाने के लिए incoming webhooks का उपयोग करते हुए direct execution mode में शुरू करें।
- B) Integration विकल्पों और architectural प्रभावों को explore करने के लिए planning mode पर switch करें, फिर implementation से पहले एक सिफ़ारिश प्रस्तुत करें। **[सही उत्तर]**
- C) मौजूदा patterns से एक Slack channel class का ढाँचा बनाते हुए direct execution mode में शुरू करें, और integration method का निर्णय बाद के लिए टाल दें।
- D) Delivery confirmation संभव बनाने के लिए bot-token approach के साथ direct execution mode में शुरू करें।

**B क्यों:** Slack integration के कई वैध approaches हैं जिनके architectural प्रभाव काफ़ी अलग हैं, और ज़रूरतें अस्पष्ट हैं। Planning mode से आप webhooks, bot tokens और Slack Apps के बीच trade-offs का मूल्यांकन कर सकते हैं और implementation से पहले एक approach पर सहमति बना सकते हैं।

---

## प्रश्न 33 (Scenario: Claude Code के साथ Code Generation)

**स्थिति:** आपकी CLAUDE.md file 400+ lines की हो गई है जिसमें coding standards, testing conventions, एक विस्तृत PR review checklist, deployment instructions और database migration procedures हैं। आप चाहते हैं कि Claude हमेशा coding standards और testing conventions का पालन करे, लेकिन PR review, deploy और migration मार्गदर्शन केवल वे काम करते समय लागू करे।

**कौन-सा पुनर्गठन approach सबसे प्रभावी है?**

- A) सारा मार्गदर्शन workflow type के अनुसार व्यवस्थित अलग Skills files में ले जाएँ, और CLAUDE.md में केवल project का संक्षिप्त विवरण छोड़ें।
- B) सब कुछ CLAUDE.md में रखें लेकिन `@import` syntax से category के अनुसार अलग-अलग maintain होने वाली files में व्यवस्थित करें।
- C) CLAUDE.md को path-bound glob patterns वाली `.claude/rules/` files में बाँटें ताकि हर rule केवल संबंधित file types के लिए load हो।
- D) सार्वभौमिक standards को CLAUDE.md में रखें और workflow-specific मार्गदर्शन (PR review, deploy, migrations) के लिए trigger keywords वाली Skills बनाएँ। **[सही उत्तर]**

**D क्यों:** CLAUDE.md का content हर session में load होता है, जिससे coding standards और testing conventions हमेशा लागू रहते हैं, जबकि Skills ज़रूरत पर तब invoke होती हैं जब Claude trigger keywords पहचानता है—PR review, deployment और migrations जैसे workflow-specific मार्गदर्शन के लिए आदर्श।

---

## प्रश्न 34 (Scenario: Claude Code के साथ Code Generation)

**स्थिति:** आपको अपनी team के monolithic application को microservices में पुनर्गठित करने का काम मिला है। इससे दर्जनों files में बदलाव होंगे और service boundaries और module dependencies के बारे में निर्णय लेने होंगे।

**कौन-सा approach चुनना चाहिए?**

- A) बदलाव करने से पहले codebase explore करने, dependencies समझने और implementation approach डिज़ाइन करने के लिए planning mode पर switch करें। **[सही उत्तर]**
- B) Direct execution mode में शुरू करें और implementation के दौरान अप्रत्याशित जटिलता आने पर ही planning पर switch करें।
- C) Direct execution mode में शुरू करें और क्रमिक बदलाव करें, implementation को ही स्वाभाविक service boundaries दिखाने दें।
- D) हर service की संरचना बताने वाले विस्तृत शुरुआती instructions के साथ direct execution का उपयोग करें।

**A क्यों:** Monolith को बाँटने जैसे जटिल architectural पुनर्गठन के लिए planning mode सही रणनीति है: यह कई files में संभावित रूप से महँगे बदलावों के लिए प्रतिबद्ध होने से पहले सुरक्षित exploration और boundaries के बारे में सोच-समझकर निर्णय लेने देता है।

---

## प्रश्न 35 (Scenario: Claude Code के साथ Code Generation)

**स्थिति:** आपकी team ने एक `/analyze-codebase` skill बनाई है जो गहन code analysis करती है—dependency scanning, test coverage की गिनती और code quality metrics। Command चलाने के बाद team के सदस्य बताते हैं कि session में Claude कम responsive हो जाता है और मूल task का context खो देता है।

**पूरी analysis क्षमता बनाए रखते हुए इसे सबसे प्रभावी ढंग से कैसे ठीक करें?**

- A) Analysis को एक isolated subagent context में चलाने के लिए skill frontmatter में `context: fork` जोड़ें। **[सही उत्तर]**
- B) Analysis के लिए तेज़, सस्ते model का उपयोग करने के लिए frontmatter में `model: haiku` जोड़ें।
- C) Skill को तीन छोटी skills में बाँटें, जिनमें से हर एक कम output दे।
- D) Skill में instructions जोड़ें कि सभी परिणामों को दिखाने से पहले एक छोटे summary में compress करे।

**A क्यों:** `context: fork` analysis को एक isolated subagent context में चलाता है ताकि बड़ा output मुख्य session की context window को प्रदूषित न करे और Claude मूल task को न भूले। यह पूरी analysis क्षमता बनाए रखते हुए मुख्य session को responsive रखता है।

---

## प्रश्न 36 (Scenario: Claude Code के साथ Code Generation)

**स्थिति:** आपकी team `.claude/skills/commit/SKILL.md` में एक `/commit` skill का उपयोग करती है। एक developer teammates को प्रभावित किए बिना इसे अपने निजी workflow (अलग commit message format, अतिरिक्त checks) के लिए customize करना चाहता है।

**आप क्या सुझाव देंगे?**

- A) `~/.claude/skills/` में अलग नाम से एक निजी version बनाएँ, जैसे `/my-commit`।
- B) Project skill frontmatter में username के आधार पर conditional logic जोड़ें।
- C) उसी नाम से `~/.claude/skills/commit/SKILL.md` पर एक निजी version बनाएँ। **[सही उत्तर]**
- D) निजी skill frontmatter में `override: true` सेट करें ताकि वह project version पर प्राथमिकता ले।

**C क्यों:** Skill resolution स्थान (location) पर आधारित है: enterprise, personal पर प्राथमिकता रखता है, और personal, project पर। इसलिए `~/.claude/skills/commit/SKILL.md` पर बनी निजी skill केवल उस developer के लिए team की `.claude/skills/commit/SKILL.md` को ढक (shadow) देती है — repository में कुछ नहीं बदलता, इसलिए teammates project version ही चलाते रहते हैं और बाकी सभी के लिए `/commit` वैसे ही काम करता है। A तकनीकी रूप से काम करता है लेकिन कमज़ोर सुझाव है: project का `/commit`, `/my-commit` के साथ सक्रिय रहता है, और लगभग एक जैसे `description` fields वाली दो skills Claude के automatic skill selection को अप्रत्याशित बना देती हैं, साथ ही आदत और उन team docs को भी तोड़ती हैं जो `/commit` चलाने को कहते हैं। B विफल है क्योंकि skill frontmatter में कोई conditional या username सुविधा नहीं है, और इसके लिए साझा project file edit करनी पड़ेगी जिसे scenario मना करता है। D विफल है क्योंकि कोई `override` field नहीं है — प्राथमिकता location से तय होती है, किसी declaration से नहीं।

---

## प्रश्न 37 (Scenario: Claude Code के साथ Code Generation)

**स्थिति:** आपकी team महीनों से Claude Code का उपयोग कर रही है। हाल ही में तीन developers बताते हैं कि Claude "हमेशा व्यापक error handling शामिल करें" वाले मार्गदर्शन का पालन करता है, लेकिन अभी-अभी जुड़ा चौथा developer कहता है कि Claude इसका पालन नहीं करता। चारों एक ही repo में काम करते हैं और सबके पास अद्यतन code है।

**सबसे संभावित कारण और समाधान क्या है?**

- A) यह मार्गदर्शन मूल developers की user-level `~/.claude/CLAUDE.md` files में है, project की `.claude/CLAUDE.md` में नहीं। Instruction को project-level file में ले जाएँ ताकि team के सभी सदस्यों को मिले। **[सही उत्तर]**
- B) नए developer की `~/.claude/CLAUDE.md` में परस्पर-विरोधी instructions हैं जो project settings को override करते हैं; उसे वह section हटा देना चाहिए।
- C) Claude Code समय के साथ हर user की preferences सीखता है; नए developer को तब तक ज़रूरत दोहरानी होगी जब तक Claude उसे "याद" न कर ले।
- D) Claude Code पहली बार पढ़ने के बाद CLAUDE.md को cache करता है; मूल developers cached versions का उपयोग करते हैं। सभी को Claude Code cache साफ़ करना चाहिए।

**A क्यों:** अगर मार्गदर्शन केवल मूल developers के user-level configs में जोड़ा गया था और project-level `.claude/CLAUDE.md` में नहीं, तो team के नए सदस्यों को यह नहीं मिलेगा। इसे project-level configuration में ले जाने से team के सभी मौजूदा और भविष्य के सदस्यों को यह मार्गदर्शन अपने-आप मिलता है।

---

## प्रश्न 38 (Scenario: Claude Code के साथ Code Generation)

**स्थिति:** आप पाते हैं कि नए API endpoints generate करते समय context के रूप में 2–3 पूरे endpoint implementation उदाहरण शामिल करने से एकरूपता काफ़ी बढ़ती है। लेकिन यह context केवल नए endpoints बनाते समय उपयोगी है—API directory में debugging, code review या दूसरे कामों के दौरान नहीं।

**कौन-सा configuration approach सबसे प्रभावी है?**

- A) Endpoint उदाहरणों और pattern documentation को project CLAUDE.md में जोड़ें ताकि वे हमेशा उपलब्ध रहें।
- B) हर generation request में code को prompt में copy करके endpoint उदाहरणों का हाथ से हवाला दें।
- C) `.claude/rules/api/` में path-specific rules configure करें जिनमें endpoint उदाहरण हों और जो API directory में काम करते समय सक्रिय हों।
- D) एक skill बनाएँ जो endpoint उदाहरणों का हवाला दे और pattern-following instructions रखे, और जिसे slash command से ज़रूरत पर invoke किया जाए। **[सही उत्तर]**

**D क्यों:** ज़रूरत पर invoke होने वाली skill उदाहरणों वाला context केवल नए endpoints generate करते समय load करती है, debugging या review जैसे असंबंधित कामों के दौरान नहीं। इससे ज़रूरत पड़ने पर उच्च-गुणवत्ता generation बनी रहती है और मुख्य context साफ़ रहता है।

---

## प्रश्न 39 (Scenario: Claude Code के साथ Code Generation)

**स्थिति:** आपकी team ने एक `/migration` skill बनाई है जो database migration files generate करती है। यह migration का नाम `$ARGUMENTS` से लेती है। Production में आप तीन समस्याएँ देखते हैं: (1) developers अक्सर बिना arguments के skill चलाते हैं, जिससे files के नाम खराब बनते हैं, (2) skill कभी-कभी असंबंधित पिछली बातचीत से database schema details का उपयोग करती है, और (3) skill के पास व्यापक tool access होने पर एक developer ने गलती से विनाशकारी (destructive) test cleanup चला दिया।

**कौन-सा configuration approach तीनों समस्याएँ ठीक करता है?**

- A) विशेष inputs लागू करने के लिए `$ARGUMENTS` के बजाय positional parameters `$1` और `$2` का उपयोग करें, context control के लिए `@` syntax से स्पष्ट schema file references शामिल करें, और विनाशकारी operations के बारे में चेतावनी वाला frontmatter description जोड़ें।
- B) ज़रूरी parameters माँगने के लिए frontmatter में `argument-hint` जोड़ें, execution को isolate करने के लिए `context: fork` का उपयोग करें, और `allowed-tools` को file-write operations तक सीमित करें। **[सही उत्तर]**
- C) `/migration-create` और `/migration-apply` skills में बाँटें, migration का नाम न होने पर उसे माँगने के लिए validation instructions जोड़ें, और हर एक के लिए अलग `allowed-tools` scope रखें।
- D) Skill SKILL.md में validation instructions जोड़ें ताकि `$ARGUMENTS` एक valid नाम हो, पिछली बातचीत के context को नज़रअंदाज़ करने के prompts जोड़ें, और बचने योग्य निषिद्ध operations की सूची दें।

**B क्यों:** यह हर समस्या के लिए तीन अलग configuration features का उपयोग करता है: `argument-hint` argument दर्ज करना बेहतर बनाता है और छूटे arguments कम करता है, `context: fork` पिछली बातचीत से context leakage रोकता है, और `allowed-tools` skill को सुरक्षित file-writing operations तक सीमित करके विनाशकारी actions रोकता है।

---

## प्रश्न 40 (Scenario: Claude Code के साथ Code Generation)

**स्थिति:** आपके codebase में अलग-अलग coding conventions वाले हिस्से हैं: React components hooks के साथ functional style का उपयोग करते हैं, API handlers विशेष error handling के साथ async/await का उपयोग करते हैं, और database models repository pattern का पालन करते हैं। Test files पूरे codebase में test किए जा रहे code के बगल में रखी हैं (जैसे `Button.tsx` के बगल में `Button.test.tsx`), और आप चाहते हैं कि सभी tests location से स्वतंत्र एक जैसी conventions का पालन करें।

**Code generate करते समय Claude द्वारा सही conventions अपने-आप लागू करवाने का सबसे समर्थित तरीका क्या है?**

- A) सभी conventions को root CLAUDE.md में हर हिस्से की headings के नीचे रखें और Claude पर भरोसा करें कि वह अनुमान लगाएगा कि कौन-सा section लागू होता है।
- B) हर code type के लिए `.claude/skills/` में skills बनाएँ, और conventions को हर SKILL.md में रखें।
- C) हर subdirectory में उस हिस्से की conventions वाली एक अलग CLAUDE.md file रखें।
- D) `.claude/rules/` में rule files बनाएँ जिनके YAML frontmatter में glob patterns हों, ताकि file paths के आधार पर conventions conditionally लागू हों। **[सही उत्तर]**

**D क्यों:** YAML frontmatter और glob patterns (जैसे `**/*.test.tsx`, `src/api/**/*.ts`) वाली `.claude/rules/` files directory संरचना से स्वतंत्र, deterministic, path-आधारित convention लागू करना संभव बनाती हैं। बिखरी test files जैसे cross-cutting patterns के लिए यह सबसे समर्थित approach है।

---

## प्रश्न 41 (Scenario: Claude Code के साथ Code Generation)

**स्थिति:** आप एक custom slash command `/review` बनाना चाहते हैं जो आपकी team की standard code review checklist चलाए। यह हर developer को repository clone या update करने पर उपलब्ध होनी चाहिए।

**Command file कहाँ बनानी चाहिए?**

- A) हर developer की home directory में `~/.claude/commands/` में।
- B) Project repository में `.claude/commands/` के अंदर। **[सही उत्तर]**
- C) `.claude/config.json` में commands के array के रूप में।
- D) Project के root CLAUDE.md में।

**B क्यों:** Custom slash commands को project repository के अंदर `.claude/commands/` में रखने से वे version-controlled रहते हैं और repo clone या update करने वाले हर developer को अपने-आप उपलब्ध होते हैं। Claude Code में project-level custom commands के लिए यही निर्धारित location है।

---

## प्रश्न 42 (Scenario: Claude Code के साथ Code Generation)

**स्थिति:** आपकी team का CLAUDE.md 500 lines से ज़्यादा का हो गया है जिसमें TypeScript conventions, testing मार्गदर्शन, API patterns और deployment procedures मिले-जुले हैं। Developers को सही sections ढूँढना और update करना मुश्किल लगता है।

**Project-level instructions को केंद्रित विषयगत modules में व्यवस्थित करने के लिए Claude Code कौन-सा approach support करता है?**

- A) एक `.claude/config.yaml` define करें जो file patterns को CLAUDE.md के अंदर विशेष sections से map करे।
- B) `.claude/rules/` में अलग Markdown files बनाएँ, जिनमें से हर एक एक विषय कवर करे (जैसे `testing.md`, `api-conventions.md`)। **[सही उत्तर]**
- C) Instructions को संबंधित subdirectories में README.md files में बाँटें जिन्हें Claude अपने-आप instructions के रूप में load करता है।
- D) Directory tree के अलग-अलग स्तरों पर CLAUDE.md नाम की कई files बनाएँ, जिनमें से हर एक parent instructions को override करे।

**B क्यों:** Claude Code एक `.claude/rules/` directory support करता है जहाँ आप विषयगत मार्गदर्शन के लिए अलग Markdown files बना सकते हैं (जैसे `testing.md`, `api-conventions.md`), जिससे teams बड़े instruction sets को केंद्रित, maintain करने योग्य modules में व्यवस्थित कर सकती हैं।

---

## प्रश्न 43 (Scenario: Claude Code के साथ Code Generation)

**स्थिति:** आप एक custom skill `/explore-alternatives` बनाते हैं जिसका उपयोग आपकी team कोई approach चुनने से पहले implementation approaches पर brainstorm और मूल्यांकन करने के लिए करती है। Developers बताते हैं कि skill चलाने के बाद Claude के आगे के responses विकल्पों की चर्चा से प्रभावित होते हैं—कभी अस्वीकृत approaches का हवाला देते हैं या exploration context बनाए रखते हैं जो वास्तविक implementation में बाधा डालता है।

**इस skill को सबसे प्रभावी ढंग से कैसे configure करें?**

- A) Exploration logic को bash subprocess के रूप में चलाने के लिए skill में `!` prefix का उपयोग करें।
- B) Skill frontmatter में `context: fork` जोड़ें। **[सही उत्तर]**
- C) दो skills में बाँटें—`/explore-start` और `/explore-end`—ताकि वे सीमाएँ mark हों जब exploration context को हटाना हो।
- D) Skill को `.claude/skills/` के बजाय `~/.claude/skills/` में बनाएँ।

**B क्यों:** `context: fork` skill को एक isolated subagent context में चलाता है ताकि exploration की चर्चाएँ मुख्य बातचीत के इतिहास को प्रदूषित न करें। इससे अस्वीकृत approaches और brainstorming context आगे के implementation काम को प्रभावित नहीं करते।

---

## प्रश्न 44 (Scenario: Claude Code के साथ Code Generation)

**स्थिति:** आपकी team Claude Code से PRs खोजने और CI status जाँचने के लिए एक GitHub MCP server जोड़ना चाहती है। छह developers में से हर एक के पास अपना निजी GitHub access token है। आप credentials को version control में commit किए बिना पूरी team में एक जैसी tooling चाहते हैं।

**कौन-सा configuration approach सबसे प्रभावी है?**

- A) हर developer से `claude mcp add --scope user` के ज़रिए user scope में server जोड़वाएँ।
- B) एक MCP server wrapper बनाएँ जो `.env` file से tokens पढ़े और GitHub API calls को proxy करे, फिर wrapper को project `.mcp.json` में जोड़ें।
- C) Auth के लिए environment variable substitution (`${GITHUB_TOKEN}`) का उपयोग करते हुए server को project `.mcp.json` में जोड़ें और ज़रूरी environment variable को project README में document करें। **[सही उत्तर]**
- D) Server को placeholder token के साथ project scope में configure करें, फिर developers से उसे अपने local config में override करने को कहें।

**C क्यों:** Environment variable substitution के साथ project `.mcp.json` मानक तरीका है: यह MCP configuration के लिए version-controlled सच्चाई का एक स्रोत देता है, और हर developer को environment variables से अपने credentials देने देता है। Variable को document करने से secrets commit किए बिना onboarding आसान हो जाती है।

---

## प्रश्न 45 (Scenario: Claude Code के साथ Code Generation)

**स्थिति:** आप 120 files वाले codebase में external API calls के चारों ओर error-handling wrappers जोड़ रहे हैं। काम के तीन चरण हैं: (1) सभी call sites और patterns खोजना, (2) मिलकर error-handling approach डिज़ाइन करना, और (3) wrappers को एक जैसे ढंग से लागू करना। चरण 1 में Claude context के साथ सैकड़ों call sites की सूची वाला बड़ा output बनाता है, जो discovery पूरी होने से पहले ही context window को जल्दी भर देता है।

**Implementation की एकरूपता बनाए रखते हुए task पूरा करने का सबसे प्रभावी approach कौन-सा है?**

- A) Verbose discovery output को अलग रखने और एक summary लौटाने के लिए चरण 1 में Explore subagent का उपयोग करें, फिर चरण 2–3 मुख्य बातचीत में जारी रखें। **[सही उत्तर]**
- B) सभी चरण मुख्य बातचीत में करें, और files पर आगे बढ़ते हुए context उपयोग कम करने के लिए समय-समय पर `/compact` का उपयोग करें।
- C) `--continue` के साथ headless mode पर switch करें, और निरंतरता बनाए रखने के लिए batch calls के बीच स्पष्ट context summaries पास करें।
- D) Error-handling pattern को CLAUDE.md में define करें, फिर एकरूपता के लिए साझा memory file पर निर्भर रहते हुए कई sessions में files को batches में process करें।

**A क्यों:** Explore subagent verbose discovery output को एक अलग context में रखता है और मुख्य बातचीत को केवल एक संक्षिप्त summary लौटाता है। इससे मुख्य context window उन सहयोगी design और एकरूप implementation चरणों के लिए बची रहती है जहाँ बनाए रखा गया context सबसे मूल्यवान है।

---

## Scenario: Customer Support Agent

---

## प्रश्न 46 (Scenario: Customer Support Agent)

**स्थिति:** Testing के दौरान आप देखते हैं कि जब users order status के बारे में पूछते हैं तो agent अक्सर `get_customer` call करता है, जबकि `lookup_order` ज़्यादा उपयुक्त होता। इस समस्या को हल करने के लिए आपको सबसे पहले क्या जाँचना चाहिए?

**सबसे पहले क्या जाँचना चाहिए?**

- A) Order से जुड़ी requests पहचानने और उन्हें सीधे `lookup_order` पर route करने के लिए एक preprocessing classifier लागू करें।
- B) चुनाव आसान बनाने के लिए agent को उपलब्ध tools की संख्या कम करें।
- C) Tool selection सुधारने के लिए system prompt में सभी संभावित order request patterns को कवर करने वाले few-shot उदाहरण जोड़ें।
- D) Tool descriptions जाँचें ताकि सुनिश्चित हो कि वे हर tool के उद्देश्य को स्पष्ट रूप से अलग करते हैं। **[सही उत्तर]**

**D क्यों:** Tool descriptions वह मुख्य input हैं जिससे model तय करता है कि कौन-सा tool call करना है। जब कोई agent लगातार गलत tool चुनता है, तो निदान का पहला कदम यह जाँचना है कि tool descriptions हर tool के उद्देश्य और उपयोग की सीमाओं को स्पष्ट रूप से अलग करते हैं।

---

## प्रश्न 47 (Scenario: Customer Support Agent)

**स्थिति:** आपका agent एक समस्या वाली requests को 94% accuracy से संभालता है (जैसे "मुझे order #1234 का refund चाहिए")। लेकिन जब customers एक ही message में कई समस्याएँ बताते हैं (जैसे "मुझे order #1234 का refund चाहिए और order #5678 का shipping address भी update करना है"), तो tool selection की accuracy 58% तक गिर जाती है। Agent आमतौर पर केवल एक समस्या हल करता है या requests के बीच parameters मिला देता है। कौन-सा approach कई समस्याओं वाली requests की विश्वसनीयता सबसे प्रभावी ढंग से सुधारता है?

**कौन-सा approach सबसे प्रभावी है?**

- A) एक preprocessing layer लागू करें जो एक अलग model call से कई समस्याओं वाले messages को अलग requests में बाँटे, हर एक को स्वतंत्र रूप से संभाले, और परिणामों को merge करे।
- B) संबंधित tools को मिलाकर कम सार्वभौमिक tools बनाएँ।
- C) Prompt में ऐसे few-shot उदाहरण जोड़ें जो कई समस्याओं वाली requests के लिए सही reasoning और tools का क्रम दिखाएँ। **[सही उत्तर]**
- D) Response validation लागू करें जो अधूरे जवाब पकड़े और छूटी समस्याएँ हल करने के लिए agent को अपने-आप दोबारा prompt करे।

**C क्यों:** कई समस्याओं वाली requests के लिए सही reasoning और tools का क्रम दिखाने वाले few-shot उदाहरण सबसे प्रभावी हैं क्योंकि agent पहले से ही एक समस्या पर अच्छा प्रदर्शन करता है—उसे कई समस्याओं को बाँटने, route करने और parameters को अलग रखने के pattern पर मार्गदर्शन चाहिए।

---

## प्रश्न 48 (Scenario: Customer Support Agent)

**स्थिति:** Production logs दिखाते हैं कि "order #1234 का refund" जैसी सरल requests के लिए आपका agent 3–4 tool calls में 91% सफलता के साथ समस्या हल करता है। लेकिन "मुझसे दो बार पैसे कटे, मेरा discount लागू नहीं हुआ, और मैं cancel करना चाहता हूँ" जैसी जटिल requests के लिए agent औसतन 12+ tool calls करता है और केवल 54% सफल होता है—अक्सर समस्याओं की क्रम से जाँच करता है और हर एक के लिए customer data दोबारा लाता है। कौन-सा बदलाव जटिल requests को संभालना सबसे प्रभावी ढंग से सुधारता है?

**कौन-सा बदलाव सबसे प्रभावी है?**

- A) चरणों के बीच स्पष्ट verification checkpoints जोड़ें, जिसमें agent को हर समस्या हल करने के बाद अगली पर जाने से पहले प्रगति दर्ज करनी हो।
- B) `get_customer`, `lookup_order` और billing से जुड़े tools को एक `investigate_issue` tool में मिलाकर tools की संख्या कम करें।
- C) Request को अलग-अलग समस्याओं में बाँटें, फिर अंतिम समाधान बनाने से पहले साझा customer context का उपयोग करते हुए हर एक की parallel में जाँच करें। **[सही उत्तर]**
- D) System prompt में अलग-अलग बहुआयामी billing scenarios के लिए आदर्श tool-call क्रम दिखाने वाले few-shot उदाहरण जोड़ें।

**C क्यों:** अलग समस्याओं में बाँटना और साझा customer context के साथ parallel जाँच करना दोनों मुख्य समस्याएँ ठीक करता है: यह समस्याओं के बीच साझा context दोबारा उपयोग करके अनावश्यक data retrieval ख़त्म करता है, और एक समाधान बनाने से पहले जाँच को parallel करके कुल tool-call loops कम करता है।

---

## प्रश्न 49 (Scenario: Customer Support Agent)

**स्थिति:** आपका agent 55% first-contact resolution हासिल करता है, जो 80% के लक्ष्य से काफ़ी कम है। Logs दिखाते हैं कि वह सरल मामलों (photo proof के साथ ख़राब सामान का standard replacement) को escalate करता है, जबकि policy अपवादों की ज़रूरत वाली जटिल स्थितियों को ख़ुद संभालने की कोशिश करता है। Escalation calibration सुधारने का सबसे प्रभावी तरीका क्या है?

**Escalation calibration सुधारने का सबसे प्रभावी तरीका क्या है?**

- A) Agent से हर response से पहले 1–10 के पैमाने पर अपना confidence rate करवाएँ और confidence threshold से नीचे जाने पर अपने-आप इंसानों को route करें।

- B) Historical tickets पर train किया गया एक अलग classifier model लगाएँ जो मुख्य agent के processing शुरू करने से पहले अनुमान लगाए कि किन requests को escalation चाहिए।
- C) System prompt में few-shot उदाहरणों के साथ स्पष्ट escalation मानदंड जोड़ें जो दिखाएँ कि कब escalate करना है और कब ख़ुद हल करना है। **[सही उत्तर]**
- D) Customer की नाराज़गी का स्तर तय करने के लिए sentiment analysis लागू करें और नकारात्मक sentiment threshold पार होने पर अपने-आप escalate करें।

**C क्यों:** Few-shot उदाहरणों के साथ स्पष्ट escalation मानदंड सीधे मूल कारण—सरल और जटिल मामलों के बीच अस्पष्ट निर्णय सीमाओं—को संबोधित करते हैं। यह सबसे आनुपातिक, प्रभावी पहला हस्तक्षेप है जो बिना अतिरिक्त infrastructure के agent को सिखाता है कि कब escalate करना है और कब ख़ुद हल करना है।

---

## प्रश्न 50 (Scenario: Customer Support Agent)

**स्थिति:** `get_customer` और `lookup_order` call करने के बाद agent के पास सारा उपलब्ध system data है, फिर भी अनिश्चितता बनी है। `escalate_to_human` call करने के लिए कौन-सी स्थिति सबसे उचित trigger है?

**Escalation के लिए कौन-सी स्थिति सबसे उचित है?**

- A) एक customer कल ship हुआ और कल पहुँचने वाला order cancel करना चाहता है। Agent को escalate करना चाहिए क्योंकि package मिलने के बाद customer का मन बदल सकता है।
- B) एक customer कहता है कि उसे order नहीं मिला, लेकिन tracking दिखाती है कि तीन दिन पहले उसके पते पर delivery हुई और signature लिया गया। Agent को escalate करना चाहिए क्योंकि विरोधाभासी सबूत दिखाने से customer से संबंध खराब हो सकता है।
- C) एक customer competitor price matching माँगता है। आपकी policies 14 दिनों के भीतर आपकी अपनी site पर कीमत गिरने पर price adjustments की अनुमति देती हैं, लेकिन competitor की कीमतों के बारे में कुछ नहीं कहतीं। Agent को policy की व्याख्या के लिए escalate करना चाहिए। **[सही उत्तर]**
- D) एक customer के message में billing का प्रश्न और product return दोनों हैं। Agent को escalate करना चाहिए ताकि एक इंसान एक ही interaction में दोनों समस्याएँ संभाल सके।

**C क्यों:** यह policy में एक वास्तविक कमी है: कंपनी के नियम आपकी अपनी site पर कीमत गिरने को कवर करते हैं लेकिन competitor price matching को संबोधित नहीं करते। Agent को policy गढ़नी नहीं चाहिए और मौजूदा नियमों की व्याख्या या विस्तार कैसे करना है, इस पर इंसानी निर्णय के लिए escalate करना चाहिए।

---

## प्रश्न 51 (Scenario: Customer Support Agent)

**स्थिति:** Production logs दिखाते हैं कि 12% मामलों में आपका agent `get_customer` छोड़ देता है और केवल customer के बताए नाम से सीधे `lookup_order` call करता है, जिससे कभी-कभी गलत accounts की पहचान और गलत refunds होते हैं। कौन-सा बदलाव इस विश्वसनीयता समस्या को सबसे प्रभावी ढंग से ठीक करता है?

**कौन-सा बदलाव सबसे प्रभावी है?**

- A) Few-shot उदाहरण जोड़ें जो दिखाएँ कि agent हमेशा पहले `get_customer` call करता है, तब भी जब customers ख़ुद order details दे दें।
- B) एक routing classifier लागू करें जो हर request का analysis करे और केवल उस request type के लिए उपयुक्त tools का subset सक्षम करे।
- C) एक programmatic precondition जोड़ें जो `get_customer` से verified customer identifier मिलने तक `lookup_order` और `process_refund` को रोके। **[सही उत्तर]**
- D) System prompt को मज़बूत करें कि किसी भी order operation से पहले `get_customer` से customer verification अनिवार्य है।

**C क्यों:** Programmatic precondition deterministic गारंटी देता है कि ज़रूरी क्रम का पालन हो। यह सबसे प्रभावी approach है क्योंकि यह LLM के व्यवहार से स्वतंत्र, verification छोड़ने की संभावना ही ख़त्म कर देता है।

---

## प्रश्न 52 (Scenario: Customer Support Agent)

**स्थिति:** Production metrics दिखाते हैं कि जटिल billing विवादों या कई orders वाले returns को हल करते समय customer satisfaction scores सरल मामलों से 15% कम हैं—तब भी जब समाधान तकनीकी रूप से सही हो। मूल कारण analysis दिखाता है कि agent सटीक समाधान देता है लेकिन तर्क असंगत ढंग से समझाता है: कभी प्रासंगिक policy details छोड़ देता है, कभी समय-सीमा की जानकारी या अगले कदम। Context की विशेष कमियाँ हर मामले में अलग होती हैं। आप human oversight जोड़े बिना समाधान की गुणवत्ता सुधारना चाहते हैं। कौन-सा approach सबसे प्रभावी है?

**कौन-सा approach सबसे प्रभावी है?**

- A) एक self-critique चरण जोड़ें जहाँ agent draft response की पूर्णता का मूल्यांकन करे—सुनिश्चित करे कि वह customer की समस्या हल करता है, प्रासंगिक context शामिल करता है, और आगे के प्रश्नों का अनुमान लगाता है। **[सही उत्तर]**
- B) एक confirmation चरण जोड़ें जहाँ agent बंद करने से पहले पूछे "क्या इससे आपकी समस्या पूरी तरह हल हो गई?", ताकि customers ज़रूरत पड़ने पर अतिरिक्त जानकारी माँग सकें।
- C) एक तय complexity metric के आधार पर routing करते हुए जटिल मामलों के लिए model को Haiku से Sonnet पर upgrade करें।
- D) System prompt में पाँच आम जटिल मामलों के लिए पूरे explanations दिखाने वाले few-shot उदाहरण लागू करें, जो दिखाएँ कि policy context, समय-सीमा और अगले कदम कैसे शामिल करें।

**A क्यों:** Self-critique चरण (evaluator-optimizer pattern) agent को अपना draft प्रस्तुत करने से पहले ठोस मानदंडों—जैसे policy context, समय-सीमा और अगले कदम—के विरुद्ध आँकने के लिए मजबूर करके explanation की असंगत पूर्णता को सीधे संबोधित करता है। यह human oversight के बिना मामले-विशेष की कमियाँ पकड़ता है।

---

## प्रश्न 53 (Scenario: Customer Support Agent)

**स्थिति:** Production metrics दिखाते हैं कि आपका agent प्रति समाधान औसतन 4+ API loops करता है। Analysis से पता चलता है कि Claude अक्सर `get_customer` और `lookup_order` को अलग-अलग क्रमिक turns में माँगता है, तब भी जब दोनों शुरू में ही ज़रूरी हों। Loops की संख्या कम करने का सबसे प्रभावी तरीका क्या है?

**Loops कम करने का सबसे प्रभावी तरीका क्या है?**

- A) Speculative execution लागू करें जो किसी भी माँगे गए tool के साथ parallel में संभावित ज़रूरी tools को अपने-आप call करे और सभी परिणाम लौटाए, चाहे क्या माँगा गया हो।
- B) Claude को योजना बनाने और tool requests को स्वाभाविक रूप से जोड़ने के लिए ज़्यादा जगह देने के लिए `max_tokens` बढ़ाएँ।
- C) `get_customer_with_orders` जैसे composite tools बनाएँ जो आम lookup संयोजनों को एक call में बाँधें।
- D) Prompt में Claude को निर्देश दें कि tool requests को एक turn में bundle करे और अगली API call से पहले सभी परिणाम एक साथ लौटाए। **[सही उत्तर]**

**D क्यों:** Claude को संबंधित tool requests एक turn में bundle करने का prompt देना एक साथ कई tools माँगने की उसकी स्वाभाविक क्षमता का लाभ उठाता है। यह न्यूनतम architectural बदलाव के साथ क्रमिक-call pattern को सीधे ठीक करता है।

---

## प्रश्न 54 (Scenario: Customer Support Agent)

**स्थिति:** Production logs एक pattern दिखाते हैं: customers विशेष राशियों का हवाला देते हैं (जैसे "वह 15% discount जिसका मैंने ज़िक्र किया था"), लेकिन agent गलत मानों के साथ जवाब देता है। जाँच से पता चलता है कि ये details 20+ turns पहले बताई गई थीं और "promotional pricing पर चर्चा हुई थी" जैसी अस्पष्ट summaries में सिकुड़ गईं। कौन-सा सुधार सबसे प्रभावी है?

**कौन-सा सुधार सबसे प्रभावी है?**

- A) Summarization threshold को 70% से बढ़ाकर 85% करें ताकि summarization trigger होने से पहले बातचीत के लिए ज़्यादा जगह हो।
- B) पूरा बातचीत इतिहास external storage में रखें और जब agent "जैसा मैंने बताया था" जैसे हवाले पहचाने तो retrieval लागू करें।
- C) Transactional तथ्यों (राशियाँ, तारीखें, order numbers) को एक स्थायी "case facts" block में निकालें जो summarized इतिहास से बाहर हर prompt में शामिल हो। **[सही उत्तर]**
- D) Summarization prompt को बदलें ताकि सभी संख्याएँ, प्रतिशत, तारीखें और customer की बताई अपेक्षाएँ शब्दशः सुरक्षित रहें।

**C क्यों:** Summarization में स्वाभाविक रूप से सटीक details खोती हैं। Transactional तथ्यों को summarized इतिहास से बाहर एक structured "case facts" block में निकालना महत्वपूर्ण जानकारी बचाता है, ताकि वह हर prompt में भरोसेमंद तरीके से उपलब्ध रहे, चाहे कितने भी turns summarize हो चुके हों।

---

## प्रश्न 55 (Scenario: Customer Support Agent)

**स्थिति:** नाम से खोजने पर आपका `get_customer` tool सभी matches लौटाता है। अभी कई परिणाम होने पर Claude सबसे हाल के order वाले customer को चुनता है, लेकिन production data दिखाता है कि अस्पष्ट matches में यह 15% बार गलत account चुनता है। इसे कैसे संभालें?

**इसे कैसे संभालें?**

- A) एक confidence scoring system लागू करें जो 85% से ऊपर confidence पर ख़ुद काम करे और threshold से नीचे स्पष्टीकरण माँगे।
- B) Claude को निर्देश दें कि `get_customer` के कई matches लौटाने पर कोई भी customer-specific action लेने से पहले एक अतिरिक्त identifier (email, phone या order number) माँगे। **[सही उत्तर]**
- C) `get_customer` को बदलें ताकि वह ranking algorithm के आधार पर केवल एक सबसे संभावित match लौटाए, जिससे अस्पष्टता ख़त्म हो।
- D) Prompt में अस्पष्ट matches के लिए सही reasoning और tools का क्रम दिखाने वाले few-shot उदाहरण जोड़ें।

**B क्यों:** User से अतिरिक्त identifier माँगना अस्पष्टता दूर करने का सबसे भरोसेमंद तरीका है क्योंकि user को अपनी पहचान की निश्चित जानकारी होती है। गलत account चुनने से होने वाली 15% error rate ख़त्म करने के लिए बातचीत का एक अतिरिक्त turn छोटी कीमत है।

---

## प्रश्न 56 (Scenario: Customer Support Agent)

**स्थिति:** Production logs एक लगातार pattern दिखाते हैं: जब customers अपने message में "account" शब्द शामिल करते हैं (जैसे "मैं कल किए गए order के लिए अपना account check करना चाहता हूँ"), तो agent 78% बार पहले `get_customer` call करता है। जब customers वैसी ही requests "account" के बिना लिखते हैं (जैसे "मैं कल किया गया एक order check करना चाहता हूँ"), तो वह 93% बार पहले `lookup_order` call करता है। Tool descriptions स्पष्ट और असंदिग्ध हैं। इस अंतर का सबसे संभावित मूल कारण क्या है?

**सबसे संभावित मूल कारण क्या है?**

- A) System prompt में keyword-संवेदनशील instructions हैं जो "account" जैसे शब्दों के आधार पर व्यवहार को मोड़ते हैं, जिससे अनचाहे tool-selection patterns बनते हैं। **[सही उत्तर]**
- B) Model की base training "account" शब्दावली और customer से जुड़े operations के बीच ऐसे associations बनाती है जो tool descriptions पर हावी हो जाते हैं।
- C) Model को कई अवधारणाओं वाले messages पर ज़्यादा training data चाहिए और account व order दोनों शब्दावली वाले उदाहरणों पर fine-tune किया जाना चाहिए।
- D) इस keyword-जनित भ्रम को रोकने के लिए tool descriptions में अतिरिक्त नकारात्मक उदाहरण चाहिए जो बताएँ कि हर tool का उपयोग कब नहीं करना है।

**A क्यों:** व्यवस्थित keyword-आधारित pattern (78% बनाम 93%) दृढ़ता से संकेत देता है कि system prompt में स्पष्ट routing logic है जो "account" शब्द पर प्रतिक्रिया करके agent को customer से जुड़े tools की ओर मोड़ता है। चूँकि tool descriptions पहले से स्पष्ट हैं, यह अंतर prompt-स्तर के instructions की ओर इशारा करता है जो अनचाहा व्यवहार पैदा कर रहे हैं।

---

## प्रश्न 57 (Scenario: Customer Support Agent)

**स्थिति:** Production logs दिखाते हैं कि जब users orders के बारे में पूछते हैं (जैसे "मेरा order #12345 check करो") तो agent अक्सर `lookup_order` के बजाय `get_customer` call करता है। दोनों tools के descriptions बहुत छोटे हैं ("Customer की जानकारी लाता है" / "Order details लाता है") और दोनों एक जैसे दिखने वाले identifier formats स्वीकार करते हैं। Tool selection की विश्वसनीयता सुधारने का सबसे प्रभावी पहला कदम क्या है?

**सबसे प्रभावी पहला कदम क्या है?**

- A) एक routing layer लागू करें जो हर turn से पहले user input का analysis करे और पहचाने गए keywords और ID patterns के आधार पर सही tool पहले से चुने।
- B) दोनों tools को एक `lookup_entity` में मिलाएँ जो कोई भी identifier स्वीकार करे और अंदर ही तय करे कि किस backend से query करनी है।
- C) System prompt में सही tool selection patterns दिखाने वाले few-shot उदाहरण जोड़ें, जिनमें 5–8 उदाहरण order से जुड़ी queries को `lookup_order` पर route करें।
- D) हर tool के description को विस्तृत करें ताकि उसमें input formats, उदाहरण queries, edge cases, और मिलते-जुलते tools की तुलना में उसे कब उपयोग करना है, इसकी सीमाएँ शामिल हों। **[सही उत्तर]**

**D क्यों:** Input formats, उदाहरण queries, edge cases और स्पष्ट सीमाओं के साथ tool descriptions का विस्तार सीधे मूल कारण ठीक करता है—बहुत छोटे descriptions जो LLM को मिलते-जुलते tools में अंतर करने के लिए पर्याप्त जानकारी नहीं देते। यह कम मेहनत, ज़्यादा असर वाला पहला कदम है जो उस मुख्य mechanism को सुधारता है जिससे LLM tools चुनता है।

---

## प्रश्न 58 (Scenario: Customer Support Agent)

**स्थिति:** आप अपने support agent के लिए agent loop लागू कर रहे हैं। हर Claude API call के बाद आपको तय करना है कि loop जारी रखें (माँगे गए tools चलाएँ और Claude को फिर call करें) या रोकें (customer को अंतिम जवाब दिखाएँ)। यह निर्णय किससे तय होता है?

**यह निर्णय किससे तय होता है?**

- A) Claude के response में `stop_reason` field जाँचें—अगर यह `tool_use` है तो जारी रखें और `end_turn` है तो रोकें। **[सही उत्तर]**
- B) Claude के text में "मेरा काम हो गया" या "क्या मैं किसी और चीज़ में मदद कर सकता हूँ?" जैसे वाक्यांश parse करें—प्राकृतिक भाषा के संकेत task पूरा होने का इशारा करते हैं।
- C) अधिकतम iteration संख्या (जैसे 10 calls) तय करें और उस पर पहुँचते ही रोकें, चाहे Claude बताए कि और काम बाकी है।
- D) जाँचें कि response में assistant text content है या नहीं—अगर Claude ने व्याख्यात्मक text बनाया है, तो loop बंद होना चाहिए।

**A क्यों:** `stop_reason` loop control के लिए Claude का स्पष्ट structured संकेत है: `tool_use` बताता है कि Claude कोई tool चलाकर परिणाम वापस पाना चाहता है, जबकि `end_turn` बताता है कि Claude ने अपना response पूरा कर लिया है और loop ख़त्म होना चाहिए।

---

## प्रश्न 59 (Scenario: Customer Support Agent)

**स्थिति:** Production logs दिखाते हैं कि agent आपके MCP tools के outputs की गलत व्याख्या करता है: `get_customer` से Unix timestamps, `lookup_order` से ISO 8601 तारीखें, और numeric status codes (1=pending, 2=shipped)। कुछ tools third-party MCP servers हैं जिन्हें आप बदल नहीं सकते। Data format normalization का कौन-सा approach सबसे आसानी से maintain होने योग्य है?

**कौन-सा approach सबसे आसानी से maintain होने योग्य है?**

- A) Tool outputs को intercept करने और agent के process करने से पहले formatting transformations लागू करने के लिए PostToolUse hook का उपयोग करें। **[सही उत्तर]**
- B) जिन tools पर आपका नियंत्रण है उन्हें इंसान के पढ़ने योग्य formats लौटाने के लिए बदलें और third-party tools के लिए wrappers बनाएँ।
- C) एक `normalize_data` tool बनाएँ जिसे agent हर data retrieval के बाद मान बदलने के लिए call करे।
- D) System prompt में हर tool की data conventions समझाने वाला विस्तृत format documentation जोड़ें।

**A क्यों:** PostToolUse hook सभी tool outputs—third-party MCP server data सहित—को agent के process करने से पहले intercept और normalize करने का एक केंद्रीकृत, deterministic बिंदु देता है। यह ज़्यादा आसानी से maintain होता है क्योंकि transformations code में रहते हैं और LLM की व्याख्या पर निर्भर रहने के बजाय एक समान रूप से लागू होते हैं।

---

## प्रश्न 60 (Scenario: Customer Support Agent)

**स्थिति:** Production logs दिखाते हैं कि agent कभी-कभी `get_customer` चुनता है जबकि `lookup_order` ज़्यादा उपयुक्त होता, विशेषकर "मुझे अपनी हाल की ख़रीद में मदद चाहिए" जैसी अस्पष्ट queries के लिए। आप tool selection सुधारने के लिए system prompt में few-shot उदाहरण जोड़ने का निर्णय लेते हैं। कौन-सा approach समस्या को सबसे प्रभावी ढंग से संबोधित करता है?

**कौन-सा approach सबसे प्रभावी है?**

- A) हर tool description में अस्पष्ट मामलों को कवर करने वाला स्पष्ट "कब उपयोग करें" और "कब उपयोग न करें" मार्गदर्शन जोड़ें।
- B) Tool के अनुसार समूहित उदाहरण जोड़ें—सभी `get_customer` scenarios एक साथ, फिर सभी `lookup_order` scenarios।
- C) अस्पष्ट scenarios पर केंद्रित 4–6 उदाहरण जोड़ें, जिनमें से हर एक में बताया गया हो कि संभावित विकल्पों की तुलना में एक tool क्यों चुना गया। **[सही उत्तर]**
- D) हर tool के सामान्य scenarios के लिए सही tool चुनाव दिखाने वाले स्पष्ट, असंदिग्ध requests के 10–15 उदाहरण जोड़ें।

**C क्यों:** Few-shot उदाहरणों को उन विशेष अस्पष्ट scenarios पर केंद्रित करना जहाँ errors होते हैं, और साथ में स्पष्ट तर्क देना कि एक tool विकल्पों से बेहतर क्यों है, model को edge cases के लिए ज़रूरी तुलनात्मक निर्णय प्रक्रिया सिखाता है। यह सामान्य उदाहरणों या घोषणात्मक नियमों से ज़्यादा प्रभावी है।

---

## प्रश्न 61 (Scenario: Conversational AI Architecture Patterns)

**स्थिति:** आपका `remove_team_member` tool execution से पहले प्रभाव का preview देखने के लिए एक `dry_run: boolean` parameter का उपयोग करता है। Production monitoring दिखाती है कि agent सीधे `dry_run=false` के साथ call करके preview चरण को छोड़ देता है। आपको सुनिश्चित करना है कि हर removal से पहले एक preview हो जिसे user स्पष्ट रूप से confirm करे।

**सबसे भरोसेमंद approach क्या है?**

- A) Server-side validation जोड़ें जो `dry_run=false` की अनुमति तभी दे जब पिछले 60 seconds में बिल्कुल वैसे ही parameters के साथ `dry_run=true` call हुई हो।
- B) Tool को confirmation की ज़रूरत वाला annotate करें और orchestration layer को configure करें कि annotated tools को कोई भी call आगे भेजने से पहले user से approval माँगे।
- C) Tool description में विस्तृत instructions और few-shot उदाहरण जोड़ें कि agent हमेशा पहले `dry_run=true` के साथ call करे और दोबारा call करने से पहले user confirmation का इंतज़ार करे।
- D) दो tools से बदलें: `preview_remove_member` प्रभाव की details और एक बार उपयोग होने वाला confirmation token लौटाता है; `execute_remove_member` को वह token चाहिए, जिससे execution preview से बँध जाता है। **[सही उत्तर]**

**D क्यों:** दो-tool token-binding approach पहले preview के बिना execute करना architecture के स्तर पर असंभव बना देता है—execute tool को सचमुच एक ऐसा token चाहिए जो केवल preview tool बना सकता है। यह एकमात्र approach है जो instructions के LLM पालन (C), समय-आधारित heuristics (A), या orchestration infrastructure (B) पर निर्भर रहने के बजाय code के स्तर पर शर्त लागू करता है।

---

## प्रश्न 62 (Scenario: Conversational AI Architecture Patterns)

**स्थिति:** Production monitoring दिखाती है कि आपका `search_catalog` tool 12% बार विफल होता है: 8% network timeouts हैं जो retry पर सफल होते हैं, और 4% query syntax errors हैं जो कितने भी retries पर कभी सफल नहीं होते। अभी दोनों तरह के errors एक जैसे लौटाए जाते हैं, जिससे retries बर्बाद होते हैं।

**Tool के error handling को कैसे बदलें?**

- A) System prompt में network errors को syntax errors से अलग पहचानना दिखाने वाले few-shot उदाहरण जोड़ें।
- B) सभी errors पर एक समान exponential backoff retry logic लागू करें।
- C) Tool के अंदर network timeouts के लिए backoff के साथ automatic retry लागू करें; syntax errors को parameter validation details के साथ तुरंत लौटाएँ। **[सही उत्तर]**
- D) सभी errors को `retryable` boolean flag और error type details के साथ लौटाएँ।

**C क्यों:** Transient errors के लिए retries को tool के स्तर पर संभालना सही abstraction सीमा है—tool को error type की निश्चित जानकारी होती है और वह agent द्वारा flag की व्याख्या (D) या prompt-स्तर के instructions के पालन (A) पर निर्भर हुए बिना deterministic retry logic लागू कर सकता है। एक समान backoff (B) उन syntax errors पर समय बर्बाद करता है जो कभी सफल नहीं होंगे।

---

## प्रश्न 63 (Scenario: Conversational AI Architecture Patterns)

**स्थिति:** Investment strategy पर कई turns की चर्चा में एक user ने कहा "मेरी जोखिम सहने की क्षमता बहुत कम है" और बाद में "मैं अपना return अधिकतम करना चाहता हूँ।" अब वह पूछता है: "मुझे किसमें निवेश करना चाहिए?"

**कौन-सा approach सबसे अच्छी तरह सुनिश्चित करता है कि सिफ़ारिश user की वास्तविक प्राथमिकता से मेल खाए?**

- A) विरोधाभास को सामने रखें और user से स्पष्ट करने को कहें कि कौन-सी बात ज़्यादा महत्वपूर्ण है। **[सही उत्तर]**
- B) दोनों scenarios के लिए अलग-अलग सिफ़ारिशें दें।
- C) सबसे हाल में बताई गई preference के साथ आगे बढ़ें।
- D) Conflict को संबोधित किए बिना एक संतुलित portfolio की सिफ़ारिश करें।

**A क्यों:** जब user की preferences एक-दूसरे का सीधा विरोध करती हैं, तो conflict को सामने रखना और स्पष्टीकरण माँगना ही यह गारंटी देने का एकमात्र तरीका है कि सिफ़ारिश user के वास्तविक इरादे से मेल खाए। कोई भी दूसरा approach एक ऐसी धारणा बनाता है जो गलत हो सकती है—return अधिकतम करना और कम जोखिम सहनशीलता मूल रूप से असंगत लक्ष्य हैं जिनके लिए इंसानी निर्णय चाहिए।

---

## प्रश्न 64 (Scenario: Conversational AI Architecture Patterns)

**स्थिति:** Users बातचीत के कई turns में अपनी playlist preferences को निखारते हैं। User के "मुझे jazz बहुत पसंद है" कहने के दो messages बाद Claude पूछता है "आपको कौन-सी genres पसंद हैं?"

**सबसे संभावित कारण क्या है?**

- A) बातचीत की memory बनाए रखने के लिए Claude को vector database connection चाहिए।
- B) Model की context window पार हो गई है।
- C) Claude API को `session_id` parameter चाहिए।
- D) आपका application पिछले messages को `messages` array में शामिल नहीं कर रहा है। **[सही उत्तर]**

**D क्यों:** Claude के पास कोई server-side memory नहीं है—हर API call stateless है। हर request के `messages` array में बातचीत का पूरा इतिहास शामिल किए बिना Claude को पिछले turns की कोई जानकारी नहीं होती। Vector databases (A) और `session_id` (C) Claude के architecture का हिस्सा नहीं हैं; दो messages के आदान-प्रदान में context window overflow (B) असंभव है।

---

## प्रश्न 65 (Scenario: Conversational AI Architecture Patterns)

**स्थिति:** 40 मिनट के cooking session के बाद बातचीत 78,000 tokens तक पहुँच जाती है। इतिहास में allergies, recipe scaling, स्पष्ट किए गए cooking शब्द और सामान्य चर्चा शामिल है। आपको महत्वपूर्ण जानकारी बचाते हुए tokens कम करने हैं।

**कौन-सा approach जानकारी बचाने और tokens कम करने के बीच सबसे अच्छा संतुलन बनाता है?**

- A) पूरे बातचीत इतिहास का summary बनाएँ।
- B) केवल सबसे हाल के 20,000 tokens रखें।
- C) महत्वपूर्ण structured data (allergies, मात्राएँ, preferences) निकालें, सामान्य चर्चा का summary बनाएँ, और हाल के आदान-प्रदान शब्दशः रखें। **[सही उत्तर]**
- D) पूरी बातचीत को बाहर store करें और semantic search से प्रासंगिक हिस्से निकालें।

**C क्यों:** Hybrid approach सबसे कम लागत पर सबसे मूल्यवान जानकारी बचाता है। Allergies और recipe मात्राओं जैसे महत्वपूर्ण तथ्य एक संक्षिप्त structured block में निकाले जाते हैं (summarization के दौरान होने वाली सटीकता की हानि रोकते हुए), सामान्य चर्चा का summary बनता है, और बातचीत की सुसंगतता के लिए हाल के आदान-प्रदान शब्दशः रखे जाते हैं। विकल्प A और B में आहार से जुड़ी महत्वपूर्ण जानकारी खोने का जोखिम है; D एक cooking session के लिए architecture के हिसाब से ज़रूरत से ज़्यादा है।

---

## प्रश्न 66 (Scenario: Conversational AI Architecture Patterns)

**स्थिति:** Users बताते हैं कि लंबी बातचीत के दौरान assistant पिछले विषयों और preferences को भूल जाता है। आपका मौजूदा implementation केवल आख़िरी 25 message pairs रखता है।

**सबसे प्रभावी समाधान क्या है?**

- A) Hybrid approach: पुराने messages का summary बनाएँ और हाल के messages शब्दशः रखें। **[सही उत्तर]**
- B) पूरे बातचीत इतिहास पर vector similarity search।
- C) Window को बढ़ाकर 50 message pairs करें।
- D) हर turn में हटाए गए messages का summary बनाएँ और चल रहे summary को आगे जोड़ें।

**A क्यों:** Hybrid approach समस्या के दोनों आयामों को संबोधित करता है: सटीक हाल का context बनाए रखना (बातचीत की सुसंगतता के लिए ज़रूरी) और पिछली preferences का संक्षिप्त रूप बनाए रखना (pairs हटने पर पूरी हानि रोकना)। Window बढ़ाना (C) केवल उसी समस्या को टालता है। Vector search (B) ऐसा महत्वपूर्ण context छोड़ सकता है जो मौजूदा query से semantically मिलता-जुलता नहीं है। हर turn पर पूरा summarization (D) overhead बढ़ाता है और summarization errors जमा करता है।

---

## प्रश्न 67 (Scenario: Conversational AI Architecture Patterns)

**स्थिति:** Users बताते हैं कि बातचीत 50 turns से ज़्यादा होने पर latency और लागत बढ़ जाती है।

**मुख्य कारण क्या है?**

- A) हर API request के साथ पूरा बातचीत इतिहास शामिल होता है। **[सही उत्तर]**
- B) Model धीरे-धीरे लंबे responses बनाता है।
- C) इतिहास बढ़ने के साथ database operations धीमे हो जाते हैं।
- D) Model एक internal user profile बनाता है जिसके लिए ज़्यादा processing चाहिए।

**A क्यों:** Claude का API पूरी तरह stateless है—हर request में `messages` array में पूरा बातचीत इतिहास शामिल होना चाहिए। जैसे-जैसे बातचीत बढ़ती है, हर request में ज़्यादा tokens जाते हैं, जो सीधे processing latency और लागत दोनों बढ़ाते हैं। Model calls के बीच कोई internal state नहीं रखता (D गलत है), और response की लंबाई स्वाभाविक रूप से बातचीत की लंबाई से नहीं जुड़ी है (B)।

---

## प्रश्न 68 (Scenario: Conversational AI Architecture Patterns)

**स्थिति:** तीन महीने के साप्ताहिक sessions के बाद बातचीत का इतिहास 85,000 tokens तक बढ़ जाता है। जब user पूछता है "अकेलेपन (isolation) के विषय पर हमने क्या निष्कर्ष निकाला था?", तो assistant पिछली चर्चाओं का हवाला देने के बजाय सामान्य जवाब देता है।

**सबसे प्रभावी approach क्या है?**

- A) Rolling window truncation।
- B) मुख्य निष्कर्षों को पकड़ने वाला progressive summarization।
- C) प्रासंगिक आदान-प्रदान की retrieval के साथ semantic embeddings। **[सही उत्तर]**
- D) चर्चा के निष्कर्षों को mark करने वाले structured XML tags जोड़ें।

**C क्यों:** बातचीत इतिहास पर semantic search ही एकमात्र approach है जो तीन महीने की चर्चा तक scale होता है और ज़रूरत पर विशेष प्रासंगिक आदान-प्रदान सामने ला सकता है। Rolling window (A) ज़्यादातर इतिहास हटा देगा। Progressive summarization (B) चर्चाओं को ऐसी abstractions में compress करता है जो वही विशेष निष्कर्ष खो देती हैं जिनके बारे में users पूछ रहे हैं। XML tags (D) के लिए सारे पिछले content को पुनर्गठित करना पड़ता है और इस पैमाने पर retrieval की समस्या हल नहीं होती।

---

## प्रश्न 69 (Scenario: Conversational AI Architecture Patterns)

**स्थिति:** QA testing के दौरान Claude पहले 10–15 turns तक system prompt के दिशानिर्देशों का पालन करता है, लेकिन बाद के responses भटक जाते हैं। बातचीत अभी भी token limits के भीतर है।

**सबसे अच्छा समाधान क्या है?**

- A) व्यवहार संबंधी दिशानिर्देशों को पहले user message में ले जाएँ।
- B) 20 turns के बाद नई बातचीत शुरू करें।
- C) बातचीत के breakpoints पर दिशानिर्देशों को दोहराने वाले user-role messages डालें। **[सही उत्तर]**
- D) Non-compliant responses को दोबारा generate करने के लिए post-response validation का उपयोग करें।

**C क्यों:** व्यवहार संबंधी reminders को समय-समय पर डालना बातचीत इतिहास बढ़ने के साथ नियमित अंतराल पर constraints को फिर से स्थापित करके सीधे instruction drift से लड़ता है। दिशानिर्देशों को पहले user message में ले जाना (A) उनका अधिकार कम करता है। नई बातचीत शुरू करना (B) context नष्ट करता है। Post-response validation (D) रोकथाम के बजाय सुधार करता है और काफ़ी latency बढ़ाता है।

---

## प्रश्न 70 (Scenario: Conversational AI Architecture Patterns)

**स्थिति:** आपके AI tutor का 2,800-token का system prompt है जो पढ़ाने की पद्धति और adaptation नियम तय करता है। 12 turns के बाद assistant proficiency levels को नज़रअंदाज़ करने लगता है।

**सबसे प्रभावी सुधार क्या है?**

- A) हर 4–5 turns पर reminders डालें।
- B) लंबे नियमों को proficiency-level adaptation दिखाने वाले few-shot उदाहरणों से बदलें। **[सही उत्तर]**
- C) महत्वपूर्ण नियमों को system prompt के अंत में रखें।
- D) Responses का मूल्यांकन करें और कठिनाई स्तर मेल न खाने पर दोबारा generate करें।

**B क्यों:** घोषणात्मक नियमों वाला 2,800-token का system prompt drift के प्रति संवेदनशील है क्योंकि अमूर्त नियमों पर model को हर turn में विचार करना पड़ता है। लंबे नियमों को ठोस few-shot उदाहरणों से बदलना, जो सही proficiency-level adaptation दिखाते हैं, model को मेल करने के लिए स्पष्ट व्यवहार patterns देता है—कई turns में अमूर्त instructions से ज़्यादा भरोसेमंद ढंग से इनका पालन होता है। Reminder डालना (A) मदद करता है लेकिन लक्षणों को संबोधित करता है; अंत में रखना (C) शुरुआत में मदद करता है लेकिन turn-स्तर के drift में नहीं; दोबारा generate करना (D) महँगा और सुधारात्मक है।

---

## प्रश्न 71 (Scenario: Conversational AI Architecture Patterns)

**स्थिति:** आपके assistant को उत्साही लहजा बनाए रखना है, अपना तर्क समझाना है, और स्पष्टता के लिए प्रश्न पूछने हैं। ये व्यवहार संबंधी दिशानिर्देश कहाँ define होने चाहिए?

**ये व्यवहार संबंधी दिशानिर्देश कहाँ define होने चाहिए?**

- A) हर user message से पहले जोड़कर।
- B) System prompt में। **[सही उत्तर]**
- C) पहले assistant message में।
- D) Environment variables में।

**B क्यों:** System prompt विशेष रूप से उन स्थायी व्यवहार constraints और दिशानिर्देशों के लिए बना है जो पूरी बातचीत में लागू होते हैं। हर user message से पहले जोड़ना (A) अनावश्यक overhead है। पहला assistant message (C) अविश्वसनीय है क्योंकि model अपने ही पिछले कथनों से भटक सकता है। Environment variables (D) का model के व्यवहार पर कोई असर नहीं होता।

---

## प्रश्न 72 (Scenario: Conversational AI Architecture Patterns)

**स्थिति:** Users बताते हैं कि responses की शुरुआत बार-बार "Certainly!" और "I'd be happy to help!" जैसे वाक्यांशों से होती है।

**सबसे प्रभावी approach क्या है?**

- A) सीधी response शुरुआत के साथ एक आंशिक assistant message जोड़ें (prefill)। **[सही उत्तर]**
- B) Temperature setting कम करें।
- C) Greetings हटाने के लिए responses को post-process करें।
- D) उन वाक्यांशों से बचने के लिए system prompt में instructions जोड़ें।

**A क्यों:** Assistant के response को सीधे जवाब की शुरुआत से prefill करना generation के स्तर पर greeting patterns को रोकता है—model नए शुरुआती वाक्यांश बनाने के बजाय prefill से आगे लिखता है। System prompt instructions (D) मदद कर सकते हैं लेकिन कम भरोसेमंद हैं क्योंकि model फिर भी उनके variants बना सकता है। Post-processing (C) एक कमज़ोर जुगाड़ है। Temperature (B) randomness नियंत्रित करता है, विशेष वाक्यांश patterns नहीं।

---

## प्रश्न 73 (Scenario: Conversational AI Architecture Patterns)

**स्थिति:** जब user सक्रिय रूप से chat कर रहा है, तभी एक webhook आपके system को सूचित करता है कि user का package ship हो गया है। आप चाहते हैं कि assistant इसे अगले response में स्वाभाविक रूप से शामिल करे।

**सबसे अच्छा approach क्या है?**

- A) Shipping status को system prompt में जोड़ें।
- B) तुरंत एक synthetic user message भेजें।
- C) Assistant को हर turn पर एक status tool call करने के लिए मजबूर करें।
- D) Status update को अगले user message के prefix के रूप में जोड़ें। **[सही उत्तर]**

**D क्यों:** Status update को अगले user message के prefix के रूप में जोड़ना बातचीत के प्रवाह को बाधित किए बिना एक स्वाभाविक सीमा पर real-time context डालता है। System prompt बदलना (A) session को दोबारा बनाने की माँग करता है या architecture के हिसाब से असुविधाजनक है। Synthetic user message (B) संवाद के स्वाभाविक प्रवाह को तोड़ सकता है और attribution में भ्रम पैदा कर सकता है। हर turn पर tool call करवाना (C) तब बर्बादी है जब events कम होते हैं।

---

## प्रश्न 74 (Scenario: Conversational AI Architecture Patterns)

**स्थिति:** Users अक्सर "पार्टी के लिए venue book करो" जैसी requests भेजते हैं। Assistant 4+ स्पष्टीकरण प्रश्न पूछता है, जिससे 35% users बीच में ही छोड़ देते हैं।

**कौन-सा approach इस trade-off को सबसे अच्छी तरह सुधारता है?**

- A) छिपे हुए defaults के साथ आगे बढ़ें।
- B) सभी स्पष्टीकरण प्रश्न एक संयुक्त message में पूछें।
- C) धारणाओं को स्पष्ट रूप से बताएँ और सुधार आमंत्रित करते हुए आगे बढ़ें। **[सही उत्तर]**
- D) एक structured intake form का उपयोग करें।

**C क्यों:** धारणाओं को स्पष्ट रूप से बताकर आगे बढ़ना user को तुरंत उपयोगी response देता है और गलत धारणाओं को सुधारने की उसकी क्षमता बनाए रखता है। छिपे हुए defaults (A) user को यह नहीं बताते कि क्या माना गया। प्रश्नों की संयुक्त सूची (B) अभी भी user से पहले मेहनत माँगती है। Structured form (D) रुकावट घटाने के बजाय बढ़ाता है—जो बीच में छोड़ने को कम करने के लक्ष्य के विपरीत है।

---

## प्रश्न 75 (Scenario: Conversational AI Architecture Patterns)

**स्थिति:** आपका assistant एक contractor-persona वाले system prompt का उपयोग करता है। शुरुआती turns नियमों का पालन करते हैं, लेकिन turn 7 तक assistant सामान्य सलाह देने लगता है। बातचीत की लंबाई केवल 2,500 tokens है।

**सबसे संभावित कारण क्या है?**

- A) System prompts केवल शुरुआती व्यवहार स्थापित करते हैं।
- B) Turns बढ़ने के साथ model का attention कमज़ोर होता है।
- C) जमा होते assistant responses system prompt के प्रभाव को कमज़ोर कर देते हैं। **[सही उत्तर]**
- D) System prompt केवल एक बार भेजा जाता है।

**C क्यों:** जैसे-जैसे बातचीत इतिहास में assistant responses जमा होते हैं, assistant द्वारा बनाए गए बढ़ते content की तुलना में system prompt के व्यवहार constraints को दर्शाने वाले text का अनुपात घटता जाता है। Model system prompt के बजाय अपने पिछले outputs से ज़्यादा pattern-match करने लगता है, जिससे कम token लंबाई पर भी drift बढ़ता है। System prompt हर API call में शामिल होता है (D अकेले स्पष्टीकरण के रूप में गलत है), और model attention का कमज़ोर होना (B) 2,500 tokens पर लागू नहीं होता।

---

## प्रश्न 76 (Scenario: Conversational AI Architecture Patterns)

**स्थिति:** Users "क्या आप report में मदद कर सकते हो?" जैसी अस्पष्ट requests करते हैं। Assistant कई प्रश्न पूछकर जवाब देता है (कौन-सी report? कैसी मदद? deadline?), जिससे 40% users बीच में छोड़ देते हैं।

**सबसे अच्छा समाधान क्या है?**

- A) उचित धारणाएँ बनाएँ, उन्हें स्पष्ट रूप से बताएँ, और बदलाव की पेशकश करें। **[सही उत्तर]**
- B) Response से पहले एक छोटे model से अस्पष्टता को classify करें।
- C) धारणाएँ बताए बिना पहले से तय व्याख्याओं का उपयोग करें।
- D) Assistant को प्रति turn एक स्पष्टीकरण प्रश्न तक सीमित करें।

**A क्यों:** बताई गई उचित धारणाओं के साथ आगे बढ़ना user को जानकारी और नियंत्रण में रखते हुए आगे-पीछे की बातचीत को पूरी तरह ख़त्म कर देता है। पहले से तय चुपचाप व्याख्याएँ (C) users को तब उलझन में डालती हैं जब response उनके इरादे से मेल नहीं खाता। एक प्रश्न की सीमा (D) में भी आगे-पीछे के turns लगते हैं। छोटा classification model (B) मूल UX समस्या हल किए बिना latency और infrastructure की जटिलता बढ़ाता है।

---

# व्यावहारिक अभ्यास (Practical Exercises)

## अभ्यास 1: Escalation Logic वाला Multi-tool Agent

**लक्ष्य:** Tool integration, structured error handling और escalation के साथ एक agent loop डिज़ाइन करना।

**चरण:**
1. विस्तृत descriptions के साथ 3–4 MCP tools define करें (tool selection test करने के लिए दो मिलते-जुलते tools शामिल करें)
2. `stop_reason` (`"tool_use"` / `"end_turn"`) जाँचने वाला agent loop लागू करें
3. Structured error responses जोड़ें: `errorCategory`, `isRetryable`, विवरण
4. एक interceptor hook लागू करें जो threshold से ऊपर के operations को रोके और escalation पर route करे
5. कई पहलुओं वाली requests के साथ test करें

**Domains:** 1 (Agent architecture), 2 (Tools और MCP), 5 (Context और reliability)

---

## अभ्यास 2: Team Development के लिए Claude Code Configure करना

**लक्ष्य:** CLAUDE.md, custom commands, path-specific rules और MCP servers configure करना।

**चरण:**
1. सार्वभौमिक standards के साथ एक project-level CLAUDE.md बनाएँ
2. Code के अलग-अलग हिस्सों के लिए YAML frontmatter वाली `.claude/rules/` files बनाएँ (`paths: ["src/api/**/*"]`, `paths: ["**/*.test.*"]`)
3. `.claude/skills/` में `context: fork` और `allowed-tools` के साथ एक project skill बनाएँ
4. `.mcp.json` में environment variables के साथ एक MCP server configure करें + `~/.claude.json` में एक निजी override
5. अलग-अलग जटिलता वाले tasks पर planning mode बनाम direct execution test करें

**Domains:** 3 (Claude Code configuration), 2 (Tools और MCP)

---

## अभ्यास 3: Structured Data Extraction Pipeline

**लक्ष्य:** JSON schemas, structured output के लिए `tool_use`, validation/retry loops, batch processing।

**चरण:**
1. JSON schema के साथ एक extraction tool define करें (required/optional fields, "other" वाले enums, nullable fields)
2. एक validation loop बनाएँ: error होने पर document, गलत extraction और विशेष validation error के साथ retry करें
3. अलग-अलग संरचना वाले documents के लिए few-shot उदाहरण जोड़ें
4. Message Batches API से batch processing का उपयोग करें: 100 documents, `custom_id` से failures संभालें
5. इंसानों को route करें: field-level confidence scores, document-type analysis

**Domains:** 4 (Prompt engineering), 5 (Context और reliability)

---

## अभ्यास 4: Multi-agent Research Pipeline डिज़ाइन और Debug करना

**लक्ष्य:** Subagent orchestration, context passing, error propagation, source tracking के साथ synthesis।

**चरण:**
1. 2+ subagents वाला एक coordinator (`allowedTools` में `"Task"` शामिल है, context prompts में स्पष्ट रूप से पास होता है)
2. एक ही response में कई `Task` calls से subagents को parallel में चलाएँ
3. Subagent से structured output की माँग करें: दावा, quote, source URL, प्रकाशन तिथि
4. Subagent timeout simulate करें: coordinator को structured error context लौटाएँ और partial results के साथ आगे बढ़ें
5. परस्पर-विरोधी data के साथ test करें: दोनों मानों को attribution के साथ सुरक्षित रखें; पुष्ट और विवादित findings को अलग रखें

**Domains:** 1 (Agent architecture), 2 (Tools और MCP), 5 (Context और reliability)

---

# परिशिष्ट: Technologies और Concepts

| Technology | मुख्य पहलू |
|---|---|
| **Claude Agent SDK** | AgentDefinition, agent loops, `stop_reason`, hooks (PostToolUse), Task से subagents spawn करना, `allowedTools` |
| **Model Context Protocol (MCP)** | MCP servers, tools, resources, `isError`, tool descriptions, `.mcp.json`, environment variables |
| **Claude Code** | CLAUDE.md hierarchy, glob patterns वाला `.claude/rules/`, `.claude/commands/`, SKILL.md वाला `.claude/skills/`, planning mode, `/compact`, `--resume`, `fork_session` |
| **Claude Code CLI** | Non-interactive mode के लिए `-p` / `--print`, `--output-format json`, `--json-schema` |
| **Claude API** | JSON schemas के साथ `tool_use`, `tool_choice` ("auto"/"any"/forced), `stop_reason`, `max_tokens`, system prompts |
| **Message Batches API** | 50% बचत, 24 घंटे तक की window, `custom_id`, multi-turn tool calling नहीं |
| **JSON Schema** | Required बनाम optional, nullable fields, enum types, "other" + detail, strict mode |
| **Pydantic** | Schema validation, semantic errors, validation/retry loops |
| **Built-in tools** | Read, Write, Edit, Bash, Grep, Glob — उद्देश्य और चयन मानदंड |
| **Few-shot prompting** | अस्पष्ट स्थितियों के लिए लक्षित उदाहरण, नए patterns पर generalization |
| **Prompt chaining** | केंद्रित passes में क्रमिक decomposition |
| **Context window** | Token budgets, progressive summarization, "lost in the middle", scratchpad files |
| **Session management** | Resume, `fork_session`, नाम वाले sessions, context isolation |
| **Confidence calibration** | Field-level scoring, labeled sets पर calibration, stratified sampling |

---

# दायरे से बाहर के विषय

निम्नलिखित संबंधित विषय exam में **नहीं** होंगे:

- Claude models को fine-tune करना या custom models train करना
- Claude API authentication, billing या account management
- विशेष programming languages या frameworks में विस्तृत implementation (tool/schema configuration के लिए ज़रूरी से आगे)
- MCP servers को deploy या host करना (infrastructure, networking, container orchestration)
- Claude का internal architecture, training process या model weights
- Constitutional AI, RLHF, या safety training पद्धतियाँ
- Embedding models या vector database के implementation details
- Computer use (browser automation, desktop interaction)
- Image analysis क्षमताएँ (Vision)
- Streaming API या server-sent events
- Rate limiting, quotas, या API लागत की विस्तृत गणना
- OAuth, API key rotation, या authentication protocol details
- Cloud-provider-specific configurations (AWS, GCP, Azure)
- Performance benchmarks या model तुलना metrics
- Prompt caching के implementation details (इसके अस्तित्व की जानकारी से आगे)
- Token counting algorithms या tokenization की बारीकियाँ

---

# तैयारी के सुझाव

1. **Claude Agent SDK से एक agent बनाएँ** — tool calling, error handling और session management के साथ एक पूरा agent loop लागू करें। Subagents और context को स्पष्ट रूप से पास करने का अभ्यास करें।

2. **किसी वास्तविक project के लिए Claude Code configure करें** — CLAUDE.md hierarchy, `.claude/rules/` में path-specific rules, `context: fork` और `allowed-tools` वाली skills, और MCP server integration का उपयोग करें।

3. **MCP tools डिज़ाइन और test करें** — ऐसे descriptions लिखें जो मिलते-जुलते tools को अलग करें, categories और retry flags के साथ structured errors लौटाएँ, और अस्पष्ट user requests के साथ test करें।

4. **एक data extraction pipeline बनाएँ** — JSON schemas के साथ `tool_use`, validation/retry loops, optional/nullable fields, और Message Batches API से batch processing का उपयोग करें।

5. **Prompt engineering का अभ्यास करें** — अस्पष्ट scenarios के लिए few-shot उदाहरण, स्पष्ट review मानदंड, और बड़े code reviews के लिए multi-pass architectures जोड़ें।

6. **Context management patterns का अध्ययन करें** — verbose outputs से तथ्य निकालें, scratchpad files का उपयोग करें, और context limits संभालने के लिए discovery का काम subagents को सौंपें।

7. **Escalation और human-in-the-loop को समझें** — कब escalate करना है (policy में कमियाँ, user की स्पष्ट माँग, आगे न बढ़ पाना) और confidence-आधारित routing workflows।

8. **असली exam से पहले एक practice exam दें।** इसमें वही scenarios और format होते हैं।

---

<!-- claude-guides-cta -->
> **ऑनलाइन अभ्यास करें:** Claude की पाँचों सर्टिफ़िकेशन परीक्षाओं के लिए मुफ़्त अभ्यास प्रश्न और टाइम्ड टेस्ट [claude-guides.com](https://claude-guides.com/hi/) पर · [60 प्रश्नों का प्रैक्टिकल टेस्ट](https://claude-guides.com/practice/?lang=hi#/ccar-f-practical)
