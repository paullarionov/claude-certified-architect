# Claude Certified Architect — Foundations Certification

## स्टडी गाइड (आधिकारिक Exam Guide पर आधारित)

<!-- claude-guides-cta -->
> **ऑनलाइन अभ्यास करें:** Claude की पाँचों सर्टिफ़िकेशन परीक्षाओं के लिए मुफ़्त अभ्यास प्रश्न और टाइम्ड टेस्ट [claude-guides.com](https://claude-guides.com/hi/?utm_source=github&utm_medium=study_guide&utm_campaign=guide_hi) पर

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
| Scenarios | 6 संभावित में से 4 (random रूप से चुने गए) |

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

---

# आधिकारिक Documentation

| Resource | URL |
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
- `model` — model का चयन (`claude-opus-5-6`, `claude-sonnet-5-6`, `claude-haiku-5-5`)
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
| `"pause_turn"` | लंबे समय तक चलने वाले server tool ने turn को रोक दिया | Claude को जारी रखने देने के लिए response को जैसा है वैसा ही वापस भेजें |
| `"refusal"` | Safety classifiers ने request अस्वीकार कर दी | वही input दोबारा न भेजें; `stop_details` देखें |
| `"model_context_window_exceeded"` | Context window भर गई | Context को छोटा करें या उसका सारांश बनाएँ, फिर जारी रखें |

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

> Documentation: [Tool Use](https://platform.claude.com/docs/en/agents-and-tools/tool-use/overview)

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
- `{"type": "none"}` → tools defined रहते हैं, लेकिन model text में जवाब देता है

> **नोट (मौजूदा docs):** परीक्षा ऊपर बताए अनुसार `auto`, `any` और forced selection की जाँच करती है। सबसे नए models (Claude Opus 5.6/5.5, Sonnet 5.6/5.5, Fable 5.2/5.1) पर API `any` और forced `tool` को 400 error के साथ अस्वीकार कर देता है; वहाँ structured output की गारंटी `strict: true` वाले tools या `output_config.format` से मिलती है।

## 2.4 Structured Output के लिए JSON Schemas

JSON schemas के साथ `tool_use` का उपयोग Claude से structured output पाने का **सबसे भरोसेमंद** तरीका है। Tool पर `strict: true` (या `output_config.format` के ज़रिए JSON outputs) के साथ यह:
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

> Documentation: [Agent SDK](https://code.claude.com/docs/en/agent-sdk/overview) | [Hooks](https://code.claude.com/docs/en/agent-sdk/hooks) | [Subagents](https://code.claude.com/docs/en/agent-sdk/subagents) | [Sessions](https://code.claude.com/docs/en/agent-sdk/sessions)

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
customer_support_agent = AgentDefinition(
    description="Handles customer requests for returns and order issues",
    prompt="You are a customer support agent...",
    tools=["mcp__support__get_customer", "mcp__support__lookup_order",
           "mcp__support__process_refund", "mcp__support__escalate_to_human"],
)
options = ClaudeAgentOptions(agents={"customer_support": customer_support_agent})
```

**मुख्य parameters:**
- `description` — agent की पहचान और विवरण
- `prompt` — instructions वाला system prompt
- `tools` — अनुमत tools की सूची (principle of least privilege)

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

> **नोट (मौजूदा docs):** Claude Code v2.1.63 ने इस tool का नाम बदलकर `Agent` कर दिया, और Agent SDK भी `Agent` का ही उपयोग करता है। Exam guide अब भी इसे `Task` कहता है, इसलिए परीक्षा में यही नाम मिलने की उम्मीद रखें।

```python
# The coordinator's allowedTools must include "Agent" ("Task" in the exam guide and before Claude Code v2.1.63)
options = ClaudeAgentOptions(
    allowed_tools=["Agent", "mcp__support__get_customer"],
    agents={"customer_support": customer_support_agent},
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
async def normalize_dates(input_data, tool_use_id, context):
    # Convert Unix timestamp -> ISO 8601
    # Convert "Mar 5, 2025" -> "2025-03-05"
    normalized = normalize(input_data["tool_response"])
    return {"hookSpecificOutput": {"hookEventName": "PostToolUse",
                                   "updatedToolOutput": normalized}}

options = ClaudeAgentOptions(hooks={"PostToolUse": [
    HookMatcher(matcher="^mcp__", hooks=[normalize_dates])]})
```

**Outgoing-call interception hook** policy का उल्लंघन करने वाली actions को रोकता है:

```python
# Example: block refunds above $500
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

**मुख्य अंतर: hooks बनाम prompt instructions**

| विशेषता | Hooks | Prompt instructions |
|---|---|---|
| गारंटी | **Deterministic** (100%) | **Probabilistic** (>90%, लेकिन 100% नहीं) |
| कब उपयोग करें | महत्वपूर्ण business rules, financial operations, compliance | सामान्य प्राथमिकताएँ, सुझाव, formatting |
| उदाहरण | $500 से ज़्यादा के refunds को रोकना | "Escalate करने से पहले हल करने की कोशिश करें" |

**नियम:** जब विफलता के financial, legal या safety परिणाम हों—hooks का उपयोग करें, prompts का नहीं।

# अध्याय 4: Model Context Protocol (MCP)

> Documentation: [MCP](https://modelcontextprotocol.io/) | [Tools](https://modelcontextprotocol.io/specification/2026-07-28/server/tools) | [Resources](https://modelcontextprotocol.io/specification/2026-07-28/server/resources) | [Servers](https://modelcontextprotocol.io/docs/learn/server-concepts)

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

**मुख्य बिंदु:**
- `.mcp.json` project root में रखी जाती है और version control में manage होती है
- Secrets के लिए environment variables (`${GITHUB_TOKEN}`) का उपयोग होता है—tokens ख़ुद commit नहीं किए जाते
- Atlassian server (Jira, Confluence) के लिए file में token की ज़रूरत नहीं—हर व्यक्ति `/mcp` से OAuth द्वारा sign in करता है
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

**Generic error (anti-pattern):**

```json
{
  "isError": true,
  "content": [{"type": "text", "text": "Operation failed"}]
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
- Import की गई files आगे दूसरी files import कर सकती हैं, अधिकतम चार hops की गहराई तक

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
- कोई rule **केवल** तब load होता है जब Claude `paths` pattern से match करने वाली file को पढ़ता, लिखता या edit करता है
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

> **नोट (मौजूदा docs):** आज के Claude Code में `allowed-tools` सूचीबद्ध tools को पहले से अनुमति देता है (skill चलते समय कोई permission prompt नहीं) और बाकी tools को नहीं हटाता; tools को block करने के लिए `disallowed-tools` या settings में deny rule (5.11) का उपयोग करें। `argument-hint` autocomplete में दिखने वाला hint है, जैसे `[directory]`।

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
- User और project scopes में आपकी `CLAUDE.md`, `CLAUDE.local.md` और अन्य memory files की सूची दिखाता है; किसी एक को चुनकर उसे अपने editor में खोलें (जो file अभी मौजूद नहीं है, वह बना दी जाती है)
- Auto memory को on या off भी करता है और वे notes खोलता है जो Claude ने वहाँ save किए हैं
- इन files में आप जो save करते हैं, वह हर session की शुरुआत में अपने-आप load होता है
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
claude -p "Review this PR" --output-format json \
  --json-schema '{"type":"object","properties":{"findings":{"type":"array","items":{"type":"string"}}},"required":["findings"]}'
```

- `--output-format json` — JSON में output
- `--json-schema` — output को एक schema के विरुद्ध validate करना
- परिणाम को parse करके PR पर inline comments अपने-आप post किए जा सकते हैं
- Validated JSON परिणाम के `structured_output` field में होता है

**बिना निगरानी वाले runs के लिए limits और prompts:**

```bash
claude -p "Review this PR" --max-turns 5 --max-budget-usd 2 \
  --append-system-prompt "Report only security and correctness issues"
```

- `--max-turns` — agentic turns की संख्या सीमित करता है (केवल print mode में)
- `--max-budget-usd` — अनुमानित खर्च इस राशि तक पहुँचते ही run रोक देता है (केवल print mode में)
- `--system-prompt` पूरे default system prompt को बदल देता है; `--append-system-prompt` उसमें जोड़ता है और Claude Code के built-in instructions बनाए रखता है, जो CI में आमतौर पर ज़्यादा सुरक्षित विकल्प है

**`REVIEW.md`** में केवल code review के लिए repository instructions होते हैं: किन बातों को flag करना है और किन्हें छोड़ना है। Code Review इसे base branch से पढ़ता है, कभी pull request के अपने बदलावों से नहीं, इसलिए कोई pull request अपने ही review rules दोबारा नहीं लिख सकता। सामान्य conventions CLAUDE.md में ही रहते हैं।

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
- `fork_session=True` Agent SDK का option है; CLI में यही काम `claude --resume investigation-auth-bug --fork-session` करता है

**Resume करने के बजाय नया session कब शुरू करें:**
- Tool results पुराने हो गए हैं (files बदल गई हैं)
- बहुत समय बीत गया है और context कमज़ोर हो गया है
- पुराने tool data के साथ resume करने से बेहतर है कि "हमने जो पाया उसका संक्षिप्त सारांश यह है: ..." से नई शुरुआत करें

## 5.11 Permission Rules और Hooks

कोई rule कहाँ रखा जाए, यह इस पर निर्भर करता है कि उसे कितनी सख़्ती से लागू होना है:

| आपको क्या चाहिए | यह कहाँ जाता है | क्यों |
|---|---|---|
| एक पसंद ("prefer pnpm", "keep functions small") | CLAUDE.md | Model इस मार्गदर्शन का पालन करता है; इसे कोई लागू नहीं करता |
| एक प्रतिबंध ("never read `.env`", "no `git push`") | Settings में एक permission rule | Claude Code tool चलने से पहले इसे जाँचता है |
| एक action जो हर बार चलना ही चाहिए (हर edit के बाद format) | एक hook | हर मेल खाने वाले event पर चलता है, model चाहे जो तय करे |

**Permission rules** `.claude/settings.json` (team के साथ साझा), `.claude/settings.local.json` (व्यक्तिगत, commit नहीं होती) या `~/.claude/settings.json` (आपके सभी projects) में रहते हैं:

```json
{
  "permissions": {
    "allow": ["Bash(npm run test *)"],
    "ask": ["Bash(git push *)"],
    "deny": ["Read(./.env)", "Bash(curl *)"]
  }
}
```

- Rules का मूल्यांकन इस क्रम में होता है: पहले deny, फिर ask, फिर allow; पहला match ही लागू होता है
- एक संकरा allow rule किसी व्यापक deny rule में छूट नहीं बना सकता
- "allow" जवाब देने वाला PreToolUse hook किसी मेल खाने वाले deny rule को bypass नहीं करता

उन्हीं settings files में **Hooks** किसी lifecycle event पर command चलाते हैं:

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

- Events वही हैं जो Agent SDK hooks (3.5) में हैं: `PreToolUse`, `PostToolUse` और अन्य, जिन्हें code के बजाय settings में configure किया जाता है
- एक `PreToolUse` command hook किसी call को code 2 के साथ exit करके (उसका stderr Claude को जाता है) या `"permissionDecision": "deny"` वाला JSON print करके block करता है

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

> Documentation: [Message Batches](https://platform.claude.com/docs/en/build-with-claude/batch-processing)

## 7.1 अवलोकन

Message Batches API आपको asynchronous processing के लिए requests के batches भेजने देता है:

| विशेषता | मान |
|---|---|
| बचत | Synchronous calls की तुलना में **50%** |
| Processing window | **24 घंटे** तक (कोई latency SLA गारंटी नहीं) |
| Batch size limit | प्रति batch **100,000** requests या **256 MB**, जो भी पहले पहुँच जाए |
| Multi-turn tool calling | **Supported नहीं** (एक request = एक response) |
| Correlation | Request और response को जोड़ने के लिए `custom_id` field |

जो jobs batch size limit से बड़े हों, उन्हें कई batches में बाँटना ज़रूरी है।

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
async def trim_order_fields(input_data, tool_use_id, context):
    result = json.loads(input_data["tool_response"])
    keep = ("order_id", "status", "total", "items", "return_eligible")
    trimmed = {k: result[k] for k in keep}
    return {"hookSpecificOutput": {"hookEventName": "PostToolUse",
                                   "updatedToolOutput": json.dumps(trimmed)}}

options = ClaudeAgentOptions(hooks={"PostToolUse": [
    HookMatcher(matcher="mcp__orders__lookup_order", hooks=[trim_order_fields])]})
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
- Subagent के toolset को सीमित करने के लिए उसके `AgentDefinition` की `tools` list (या `disallowedTools`) का उपयोग करें—कम tools का मतलब कम भटकाव और कम context लागत

## 11.6 Structured State Persistence (crash recovery के लिए)

हर agent अपनी state को एक तय location पर export करता है:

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

Resume करने पर coordinator एक manifest load करता है:

```jsonc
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
- `Task` tool subagents को spawn करता है; coordinator के `allowedTools` में `"Task"` (मौजूदा Claude Code और Agent SDK में `"Agent"`) शामिल होना चाहिए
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
- Settings files में permission rules (`permissions.allow` / `ask` / `deny`, मूल्यांकन क्रम deny → ask → allow) और Claude Code hooks (`PreToolUse`, `PostToolUse`) वह लागू करते हैं जिसे CLAUDE.md केवल माँग सकता है

### मुख्य कौशल:
- Hierarchy की समस्याओं का निदान (team के नए सदस्य को instructions नहीं मिलते क्योंकि वे project-level के बजाय user-level पर हैं)
- हर package के CLAUDE.md में standards को चुनकर शामिल करने के लिए `@path` (जैसे `@./standards/testing.md`) का उपयोग
- बड़े CLAUDE.md को कई `.claude/rules/` files (testing.md, api-conventions.md, deployment.md) में बाँटना
- CLAUDE.md (एक पसंद), permission rule (एक प्रतिबंध) और hook (एक action जो हर बार चलना ही चाहिए) के बीच चुनना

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
- `--max-turns` और `--max-budget-usd` बिना निगरानी वाले runs को सीमित करते हैं; `--system-prompt` default prompt को बदल देता है, `--append-system-prompt` उसमें जोड़ता है
- `REVIEW.md`: केवल code review के लिए repository instructions, जो base branch से पढ़े जाते हैं

### मुख्य कौशल:
- Interactive input पर अटकने से बचने के लिए CI में Claude Code को `-p` के साथ चलाना
- Structured results (जैसे inline PR comments) के लिए `--output-format json` + `--json-schema`
- नए commits के बाद दोबारा चलाते समय पिछले review परिणाम शामिल करना (केवल नई/अनसुलझी समस्याएँ report करें)
- Test generation की गुणवत्ता सुधारने के लिए CLAUDE.md में testing standards और उपलब्ध fixtures document करना
- Duplication से बचने और style एक जैसी रखने के लिए नए tests बनाते समय मौजूदा test files को context में शामिल करना
- CI runs को `--max-turns` और `--max-budget-usd` से सीमित करना
- केवल review वाले rules `REVIEW.md` में रखना और सामान्य conventions CLAUDE.md में रखना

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
- बातचीत के इतिहास और retrieved results पर sliding windows: नवीनतम turns पूरे रखें, पुराने turns का सारांश बनाएँ या उन्हें हटा दें
- Tool definitions भी context घेरती हैं: हर tool का नाम, description और schema हर request के साथ भेजा जाता है

### मुख्य कौशल:
- Transactional तथ्यों को summarized इतिहास से बाहर एक स्थायी "case facts" block में निकालना
- Verbose tool outputs को प्रासंगिक fields तक छोटा करना
- Aggregated data की शुरुआत में स्पष्ट section headings के साथ मुख्य findings रखना
- Subagents से structured outputs में metadata (तारीखें, sources) शामिल करवाना
- Context बचाने और tool selection सुधारने के लिए agent को केवल वही tools देना जिनकी उसके काम को ज़रूरत है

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
1. 2+ subagents वाला एक coordinator (`allowedTools` में `"Agent"` शामिल है, जिसे exam guide में `"Task"` कहा गया है; context prompts में स्पष्ट रूप से पास होता है)
2. एक ही response में कई `Task` calls से subagents को parallel में चलाएँ
3. Subagent से structured output की माँग करें: दावा, quote, source URL, प्रकाशन तिथि
4. Subagent timeout simulate करें: coordinator को structured error context लौटाएँ और partial results के साथ आगे बढ़ें
5. परस्पर-विरोधी data के साथ test करें: दोनों मानों को attribution के साथ सुरक्षित रखें; पुष्ट और विवादित findings को अलग रखें

**Domains:** 1 (Agent architecture), 2 (Tools और MCP), 5 (Context और reliability)

---

# परिशिष्ट: Technologies और Concepts

| Technology | मुख्य पहलू |
|---|---|
| **Claude Agent SDK** | AgentDefinition, agent loops, `stop_reason`, hooks (PostToolUse), Task (अब Agent tool) से subagents spawn करना, `allowedTools` |
| **Model Context Protocol (MCP)** | MCP servers, tools, resources, `isError`, tool descriptions, `.mcp.json`, environment variables |
| **Claude Code** | CLAUDE.md hierarchy, glob patterns वाला `.claude/rules/`, `.claude/commands/`, SKILL.md वाला `.claude/skills/`, planning mode, `/compact`, `--resume`, `fork_session`, permission rules, settings में hooks, `REVIEW.md` |
| **Claude Code CLI** | Non-interactive mode के लिए `-p` / `--print`, `--output-format json`, `--json-schema`, `--max-turns`, `--max-budget-usd`, `--system-prompt`, `--append-system-prompt`, `--fork-session` |
| **Claude API** | JSON schemas के साथ `tool_use`, `tool_choice` ("auto"/"any"/forced/"none"), `stop_reason`, `max_tokens`, system prompts |
| **Message Batches API** | 50% बचत, 24 घंटे तक की window, `custom_id`, multi-turn tool calling नहीं |
| **JSON Schema** | Required बनाम optional, nullable fields, enum types, "other" + detail, strict mode |
| **Pydantic** | Schema validation, semantic errors, validation/retry loops |
| **Built-in tools** | Read, Write, Edit, Bash, Grep, Glob — उद्देश्य और चयन मानदंड |
| **Few-shot prompting** | अस्पष्ट स्थितियों के लिए लक्षित उदाहरण, नए patterns पर generalization |
| **Prompt chaining** | केंद्रित passes में क्रमिक decomposition |
| **Context window** | Token budgets, progressive summarization, "lost in the middle", scratchpad files, sliding windows, tool definitions का आकार |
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
> **ऑनलाइन अभ्यास करें:** Claude की पाँचों सर्टिफ़िकेशन परीक्षाओं के लिए मुफ़्त अभ्यास प्रश्न और टाइम्ड टेस्ट [claude-guides.com](https://claude-guides.com/hi/?utm_source=github&utm_medium=study_guide&utm_campaign=guide_hi) पर
