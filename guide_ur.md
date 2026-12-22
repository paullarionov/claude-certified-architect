# Claude Certified Architect — Foundations Certification

## مطالعہ گائیڈ (سرکاری امتحانی گائیڈ کی بنیاد پر)

<!-- claude-guides-cta -->
> **آن لائن مشق کریں:** Claude کے پانچوں سرٹیفکیشن امتحانات کے لیے مفت مشقی سوالات اور ٹائمڈ امتحانات [claude-guides.com](https://claude-guides.com/ur/) پر · [60 سوالات کا عملی ٹیسٹ](https://claude-guides.com/practice/?lang=ur#/ccar-f-practical)

---

## تعارف

**Claude Certified Architect — Foundations** سرٹیفیکیشن اس بات کی تصدیق کرتی ہے کہ ایک ماہر حقیقی دنیا کے Claude-based حل نافذ کرتے وقت درست trade-off فیصلے کر سکتا ہے۔ یہ امتحان Claude Code، Claude Agent SDK، Claude API، اور Model Context Protocol (MCP) کے بنیادی علم کا جائزہ لیتا ہے — یعنی وہ بنیادی ٹیکنالوجیز جن سے Claude کے ساتھ پروڈکشن ایپلیکیشنز بنائی جاتی ہیں۔

امتحانی سوالات حقیقت پسندانہ صنعتی منظرناموں پر مبنی ہوتے ہیں: کسٹمر سپورٹ کے لیے agentic systems بنانا، multi-agent research pipelines ڈیزائن کرنا، Claude Code کو CI/CD میں ضم کرنا، developer productivity tools بنانا، اور غیر ساختہ دستاویزات سے structured data نکالنا۔

---

## ہدف امیدوار

مثالی امیدوار ایک **solution architect** ہے جو Claude کے ساتھ پروڈکشن ایپلیکیشنز ڈیزائن اور ship کرتا ہے۔ آپ کے پاس کم از کم 6 ماہ کا عملی تجربہ ہونا چاہیے:

- **Claude Agent SDK** — multi-agent orchestration، subagents کو delegate کرنا، tool integration، lifecycle hooks
- **Claude Code** — CLAUDE.md، MCP servers، Agent Skills، planning mode
- **Model Context Protocol (MCP)** — backend integration کے لیے tools اور resources
- **Prompt engineering** — JSON schemas، few-shot examples، data extraction templates
- **Context windows** — لمبی دستاویزات کے ساتھ کام، multi-agent context passing
- **CI/CD pipelines** — automated code review، test generation
- **Escalation and reliability** — error handling، human-in-the-loop

---

## امتحانی فارمیٹ

| پیرامیٹر | قدر |
|---|---|
| سوال کی قسم | Multiple choice (4 میں سے 1 درست) |
| اسکورنگ | 100–1000 scale، passing score **720** |
| Guessing penalty | نہیں (ہر سوال کا جواب دیں!) |
| Scenarios | 8 میں سے 4 (randomly selected) |

---

## امتحانی مواد: 5 ڈومینز

| ڈومین | وزن |
|---|---|
| 1. Agent architecture and orchestration | **27%** |
| 2. Tool design and MCP integration | **18%** |
| 3. Claude Code configuration and workflows | **20%** |
| 4. Prompt engineering and structured output | **20%** |
| 5. Context management and reliability | **15%** |

---

## امتحانی منظرنامے

### Scenario 1: Customer Support Agent
آپ ایک agent بناتے ہیں جو Claude Agent SDK استعمال کرتے ہوئے returns، billing disputes، اور account issues سنبھالتا ہے۔ یہ agent MCP tools (`get_customer`, `lookup_order`, `process_refund`, `escalate_to_human`) استعمال کرتا ہے۔ ہدف 80%+ first-contact resolution ہے، مناسب escalation کے ساتھ۔

### Scenario 2: Claude Code کے ساتھ Code Generation
آپ Claude Code کو development تیز کرنے کے لیے استعمال کرتے ہیں: code generation، refactoring، debugging، documentation۔ آپ کو اسے custom slash commands اور CLAUDE.md configuration کے ساتھ integrate کرنا ہے، اور یہ سمجھنا ہے کہ planning mode کب استعمال کرنا ہے۔

### Scenario 3: Multi-Agent Research System
ایک coordinator agent specialized subagents کو tasks سونپتا ہے: web research، document analysis، synthesis، اور report generation۔ سسٹم کو citations کے ساتھ مکمل reports تیار کرنے چاہئیں۔

### Scenario 4: Developer Productivity Tools
یہ agent engineers کو unfamiliar codebases explore کرنے، boilerplate code بنانے، اور routine tasks automate کرنے میں مدد دیتا ہے۔ Built-in tools (Read، Write، Bash، Grep، Glob) اور MCP servers استعمال کیے جاتے ہیں۔

### Scenario 5: Claude Code for Continuous Integration
Claude Code کو CI/CD pipeline میں ضم کریں تاکہ automated code reviews، test generation، اور pull request feedback حاصل ہو۔ Prompts ایسے ڈیزائن ہونے چاہئیں کہ false positives کم سے کم ہوں۔

### Scenario 6: Structured Data Extraction
سسٹم غیر ساختہ دستاویزات سے معلومات نکالتا ہے، output کو JSON schemas کے ذریعے validate کرتا ہے، اور high accuracy برقرار رکھتا ہے۔ اسے edge cases کو درست طور پر سنبھالنا چاہیے۔

### Scenario 7: Conversational AI Architecture Patterns
آپ multi-turn conversational systems ڈیزائن کرتے ہیں جن میں context window management، متعدد turns میں instructions کا برقرار رہنا، memory strategies، محفوظ execution کے لیے tool design، اور مبہم یا متضاد user inputs کو سنبھالنا شامل ہے۔

### Scenario 8: Agentic AI Tools *(مواد موجود نہیں — ہماری مدد کریں!)*
اس scenario کی اطلاع امتحان دینے والے candidates نے دی ہے لیکن یہ ابھی تک اس guide میں شامل نہیں ہے۔

---

# سرکاری دستاویزات

| وسیلہ | URL |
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

# حصہ I: نظریاتی بنیادیں

یہ حصہ وہ تمام نظریہ احاطہ کرتا ہے جس کی آپ کو امتحان میں کامیابی کے لیے ضرورت ہے۔ مواد کو ٹیکنالوجیز اور concepts کے مطابق ترتیب دیا گیا ہے، نہ کہ امتحانی domains کے مطابق — اس سے آپ ہر موضوع کی زیادہ گہری سمجھ پیدا کر سکتے ہیں۔

---

# باب 1: Claude API — Model Interaction کی بنیادیں

> دستاویزات: [Messages API](https://platform.claude.com/docs/en/api/messages) | [Prompt Engineering](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/overview)

## 1.1 API Request Structure

Claude API ایک request–response model کی پیروی کرتا ہے۔ Claude Messages API کی ہر request میں یہ شامل ہوتا ہے:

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

**اہم فیلڈز:**
- `model` — model selection (`claude-opus-4-6`, `claude-sonnet-4-6`, `claude-haiku-4-5`)
- `max_tokens` — response میں زیادہ سے زیادہ tokens کی تعداد
- `system` — system prompt (model کے رویے کی تعریف کرتا ہے)
- `messages` — conversation history (**تسلسل برقرار رکھنے کے لیے آپ کو مکمل history بھیجنی ہوتی ہے**)
- `tools` — دستیاب tools کی definitions
- `tool_choice` — tool selection strategy

## 1.2 Message Roles

`messages` array دو conversational roles اور ایک instructional role استعمال کرتا ہے:
- `user` — user messages، بشمول tool results (یہ ایک `user`-role message کے اندر `tool_result` content block کی صورت میں بھیجے جاتے ہیں، ایک الگ `tool` role کے طور پر نہیں)
- `assistant` — model responses (history بھیجتے وقت شامل کیے جاتے ہیں)، بشمول tool use requests (`tool_use` content blocks)
- `system` — top-level `system` field کے ذریعے سیٹ کیا جا سکتا ہے (پہلے turn سے لاگو ہوتا ہے) یا `messages` میں `{"role": "system", ...}` کے طور پر inline شامل کیا جا سکتا ہے (اس نقطے سے آگے لاگو ہوتا ہے، مخصوص placement rules کے تابع — نیچے دیکھیں)

Tool results کو `"tool"` role والے message کے طور پر نہیں بھیجا جاتا۔ یہ ایک `user`-role message کے طور پر بھیجے جاتے ہیں جس کے content میں ایک `tool_result` content block شامل ہوتا ہے:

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

`system` براہِ راست `messages` array میں بھی ایک role کے طور پر ظاہر ہو سکتا ہے، نہ صرف top-level `system` parameter کے ذریعے۔ اس کا مقصد top-level `system` field کے cached prefix کو invalidate کیے بغیر conversation کے درمیان instructions شامل کرنا ہے۔ اس کے مخصوص placement rules ہیں:
- یہ ایک `user` turn (بشمول وہ جس میں `tool_result` blocks ہوں) یا server tool use پر ختم ہونے والے `assistant` turn کے فوراً بعد آنا چاہیے۔
- یہ کسی `assistant` turn سے پہلے آنا چاہیے یا array کا آخری element ہونا چاہیے۔
- یہ کسی `tool_use` block اور اس کے `tool_result` کے درمیان نہیں آ سکتا — ایسا کرنے پر 400 error ملتا ہے۔
- بعد میں آنے والے `system` messages (بشمول conversation کے درمیان شامل کیے گئے) پہلے والوں پر اور بعد کے turns کے لیے top-level `system` field پر فوقیت رکھتے ہیں۔

**انتہائی اہم:** ہر API request میں آپ کو **مکمل conversation history** بھیجنی چاہیے۔ Model requests کے درمیان state محفوظ نہیں رکھتا — ہر call آزاد ہوتا ہے۔

## 1.3 Response میں `stop_reason` Field

Claude API response میں `stop_reason` شامل ہوتا ہے، جو بتاتا ہے کہ model نے generation کیوں روکی:

| Value | Description | Action |
|---|---|---|
| `"end_turn"` | Model نے response مکمل کر لیا | نتیجہ user کو دکھائیں |
| `"tool_use"` | Model tool call کرنا چاہتا ہے | Tool execute کریں اور result واپس دیں |
| `"max_tokens"` | Token limit ختم ہو گئی | Response truncated ہے; ممکن ہے limit بڑھانی پڑے |
| `"stop_sequence"` | Stop sequence مل گئی | اپنی application logic کے مطابق handle کریں |

Agentic systems میں `"tool_use"` اور `"end_turn"` سب سے اہم ہیں — یہی agent loop کو کنٹرول کرتے ہیں۔

## 1.4 System Prompt

System prompt ایک خاص instruction ہے جو context اور behavioral rules متعین کرتا ہے۔ یہ:
- `messages` array کا حصہ نہیں ہوتا؛ یہ الگ `system` field میں دیا جاتا ہے
- user messages پر فوقیت رکھتا ہے
- ایک بار load ہوتا ہے اور پوری conversation میں لاگو رہتا ہے
- role، constraints، اور output format کی تعریف کے لیے استعمال ہوتا ہے

**امتحان کے لیے اہم:** system prompt کی wording غیر ارادی tool associations پیدا کر سکتی ہے۔ مثال کے طور پر، “ہمیشہ customer کی تصدیق کریں” جیسی ہدایت model کو `get_customer` کو ضرورت سے زیادہ استعمال کرنے پر مجبور کر سکتی ہے، حتیٰ کہ جب یہ ضروری نہ ہو۔

## 1.5 Context Window

Context window text (tokens) کی کل مقدار ہے جسے model ایک وقت میں process کر سکتا ہے۔ اس میں شامل ہے:
- System prompt
- مکمل message history
- Tool definitions
- Tool results

**اہم context-window مسائل:**

1. **Lost-in-the-middle effect:** models لمبے input کے آغاز اور اختتام پر موجود معلومات کو زیادہ اعتماد سے process کرتے ہیں، مگر درمیان کی تفصیلات miss کر سکتے ہیں۔ حل: اہم معلومات شروع یا آخر کے قریب رکھیں۔

2. **Tool results کا جمع ہونا:** ہر tool call context میں output شامل کرتا ہے۔ اگر tool 40+ fields واپس کرے مگر صرف 5 اہم ہوں، تو context کا بڑا حصہ ضائع ہو جاتا ہے۔

3. **Progressive summarization:** history compress کرتے وقت numeric values، percentages، اور dates اکثر گم ہو کر غیر واضح ہو جاتے ہیں (“تقریباً”، “کچھ”، “چند”)۔

---

# باب 2: Tools اور `tool_use`

> دستاویزات: [Tool Use](https://platform.claude.com/docs/en/build-with-claude/tool-use)

## 2.1 `tool_use` کیا ہے

`tool_use` ایک mechanism ہے جو Claude کو external functions call کرنے کی اجازت دیتا ہے۔ Model براہِ راست code نہیں چلاتا — وہ structured tool call request بناتا ہے؛ آپ کا code اسے execute کرتا ہے اور result واپس کرتا ہے۔

## 2.2 Tool Definition

ہر tool ایک JSON schema کے ذریعے define کیا جاتا ہے:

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

**Tool description کے انتہائی اہم پہلو:**

1. **Description tool selection کا بنیادی mechanism ہے۔** LLM tools کو ان کی descriptions کی بنیاد پر منتخب کرتا ہے۔ Minimal descriptions (“Customer information retrieve کرتا ہے”) اُن مواقع پر غلطیوں کا باعث بنتی ہیں جب tools ایک دوسرے سے overlap کرتے ہوں۔

2. **Description میں شامل کریں:**
   - Tool کیا کرتا ہے اور کیا واپس کرتا ہے
   - Input formats اور example values
   - Edge cases اور constraints
   - یہ tool similar alternatives کے مقابلے میں کب استعمال ہو

3. **ایک جیسے یا overlapping descriptions سے بچیں۔** اگر `analyze_content` اور `analyze_document` کی descriptions تقریباً ایک جیسی ہوں، تو model انہیں خلط ملط کر دے گا۔

4. **Built-in tools بمقابلہ MCP tools:** agents similar functionality والے built-in tools (Read، Grep) کو MCP tools پر ترجیح دے سکتے ہیں۔ اس سے بچنے کے لیے MCP tool descriptions مضبوط بنائیں — concrete advantages، unique data، یا وہ context نمایاں کریں جو built-in tools فراہم نہیں کر سکتے۔

## 2.3 `tool_choice` Parameter

`tool_choice` یہ کنٹرول کرتا ہے کہ model tools کیسے منتخب کرتا ہے:

| Value | Behavior | کب استعمال کریں |
|---|---|---|
| `{ "type": "auto" }` | Model خود طے کرتا ہے کہ tool call کرنا ہے یا text میں جواب دینا ہے | زیادہ تر حالات میں default |
| `{ "type": "any" }` | Model کو لازماً کوئی tool call کرنا ہوگی | جب آپ کو guaranteed structured output چاہیے |
| `{ "type": "tool", "name": "extract_metadata" }` | Model کو لازماً ایک مخصوص tool call کرنی ہوگی | جب آپ کو forced first step / execution order چاہیے |

**اہم منظرنامے:**
- `tool_choice: "any"` + multiple extraction tools → model بہترین tool منتخب کرتا ہے، مگر پھر بھی structured output ملتا ہے
- Forced selection → جب آپ کو کسی خاص پہلی action کی ضمانت چاہیے (مثلاً enrichment سے پہلے `extract_metadata`)

## 2.4 Structured Output کے لیے JSON Schemas

JSON schemas کے ساتھ `tool_use` استعمال کرنا Claude سے structured output حاصل کرنے کا **سب سے قابلِ اعتماد** طریقہ ہے۔ یہ:
- Syntax کے اعتبار سے درست JSON کی ضمانت دیتا ہے (braces غائب نہیں ہوتے، trailing commas نہیں ہوتے)
- مطلوبہ structure نافذ کرتا ہے (required fields موجود ہوتے ہیں)
- Semantic correctness کی ضمانت نہیں دیتا (values پھر بھی غلط ہو سکتی ہیں)

**Schema design — بنیادی اصول:**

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

**Schema design rules:**
1. **Required بمقابلہ optional:** صرف اُن fields کو required بنائیں جن کی معلومات ہمیشہ دستیاب ہو۔ Required fields model کو data غائب ہونے پر values گھڑنے پر مجبور کر سکتی ہیں۔
2. **Nullable fields:** ایسی معلومات کے لیے `"type": ["string", "null"]` استعمال کریں جو ممکنہ طور پر موجود نہ ہوں۔ Model `null` واپس کر سکتا ہے بجائے اس کے کہ وہ خود ساختہ value بنائے۔
3. **Enums with `"other"`:** اپنی predefined categories سے باہر کی معلومات ضائع ہونے سے بچانے کے لیے `"other"` + ایک detail string شامل کریں۔
4. **Enum `"unclear"`:** اُن صورتوں کے لیے جب model category کے بارے میں پُراعتماد نہ ہو — ایماندار `"unclear"` غلط category سے بہتر ہے۔

## 2.5 Syntax بمقابلہ Semantic Errors

| Error type | Example | Mitigation |
|---|---|---|
| **Syntax** | Invalid JSON، غلط field type | JSON schema کے ساتھ `tool_use` (ختم کر دیتا ہے) |
| **Semantic** | Totals match نہیں کرتے، value غلط field میں، hallucination | Validation checks، feedback کے ساتھ retry، self-correction |

---

# باب 3: Claude Agent SDK — Agentic Systems بنانا

> دستاویزات: [Agent SDK](https://platform.claude.com/docs/en/agent-sdk/overview) | [Hooks](https://platform.claude.com/docs/en/agent-sdk/hooks) | [Subagents](https://platform.claude.com/docs/en/agent-sdk/subagents) | [Sessions](https://platform.claude.com/docs/en/agent-sdk/sessions)

## 3.1 Agentic Loop کیا ہے

Agentic loop خودکار task execution کا بنیادی pattern ہے۔ Model صرف جواب نہیں دیتا — وہ actions کی ایک sequence انجام دیتا ہے:

```
1. Claude کو tools کے ساتھ request بھیجیں
2. Response وصول کریں
3. stop_reason چیک کریں:
   - "tool_use" -> tool execute کریں، result history میں append کریں، step 1 پر واپس جائیں
   - "end_turn" -> task مکمل، result user کو دکھائیں
4. مکمل ہونے تک repeat کریں
```

**یہ model-driven approach ہے:** Claude اپنے context اور پچھلے tool results کی بنیاد پر اگلا tool خود منتخب کرتا ہے۔ یہ hard-coded decision trees سے مختلف ہے جہاں action sequence پہلے سے fixed ہوتی ہے۔

**Anti-patterns (ان سے بچیں):**
- Completion detect کرنے کے لیے assistant text parse کرنا (“Task completed”)
- Primary stop condition کے طور پر arbitrary iteration limit استعمال کرنا (مثلاً `max_iterations=5`)
- یہ چیک کرنا کہ assistant نے textual content دیا ہے یا نہیں، اسے completion signal سمجھنا

**درست طریقہ:** completion کا واحد قابلِ اعتماد signal `stop_reason == "end_turn"` ہے۔

## 3.2 `AgentDefinition` Configuration

`AgentDefinition` Claude Agent SDK میں agent configuration object ہے:

```python
agent = AgentDefinition(
    name="customer_support",
    description="Handles customer requests for returns and order issues",
    system_prompt="You are a customer support agent...",
    allowed_tools=["get_customer", "lookup_order", "process_refund", "escalate_to_human"],
    # Coordinator کے لیے:
    # allowed_tools=["Task", "get_customer", ...]
)
```

**اہم parameters:**
- `name` / `description` — agent کی شناخت اور وضاحت
- `system_prompt` — ہدایات والا system prompt
- `allowed_tools` — اجازت یافتہ tools کی فہرست (least privilege اصول)

## 3.3 Hub-and-Spoke: Coordinator اور Subagents

Multi-agent architecture عموماً hub-and-spoke topology میں بنائی جاتی ہے:

```
         Coordinator
        /     |      \
   Subagent1  Subagent2  Subagent3
    (search)   (analysis)   (synthesis)
```

**Coordinator کی ذمہ داریاں:**
- Task کو subtasks میں تقسیم کرنا
- یہ طے کرنا کہ کون سے subagents درکار ہیں (dynamic selection)
- کام subagents کو سونپنا
- نتائج جمع اور validate کرنا
- Errors اور retries handle کرنا
- نتائج user تک پہنچانا

**اہم اصول: subagents کا context الگ ہوتا ہے۔**
- Subagents خود بخود coordinator کی conversation history inherit نہیں کرتے
- تمام ضروری context subagent prompt میں **واضح طور پر** دینا ہوتا ہے
- Subagents calls کے درمیان memory share نہیں کرتے
- تمام communication coordinator کے ذریعے گزرتی ہے (observability اور error control کے لیے)

## 3.4 Subagents بنانے کے لیے `Task` Tool

Subagents `Task` tool کے ذریعے spawn کیے جاتے ہیں:

```python
# Coordinator کے allowedTools میں "Task" ہونا چاہیے
coordinator_agent = AgentDefinition(
    allowed_tools=["Task", "get_customer"]
)
```

**Explicit context passing لازمی ہے:**

```
# Bad: subagent کے پاس context نہیں ہے
Task: "Analyze the document"

# Good: مکمل context prompt میں
Task: "Analyze the following document.
Document: [full document text]
Prior search results: [web search results]
Output format requirements: [schema]"
```

**Parallel spawning:** coordinator ایک response میں متعدد `Task`s call کر سکتا ہے — subagents parallel چلتے ہیں:

```
# Coordinator کے ایک response میں یہ شامل ہے:
Task 1: "Search for articles about X"
Task 2: "Analyze document Y"
Task 3: "Search for articles about Z"
# تینوں ایک ساتھ چلتے ہیں
```

## 3.5 Agent SDK میں Hooks

Hooks agent lifecycle کے مخصوص points پر interception اور transformation کی اجازت دیتے ہیں۔

**PostToolUse** tool result کو model تک پہنچانے سے پہلے intercept کرتا ہے:

```python
# مثال: مختلف MCP tools سے تاریخ کے formats normalize کریں
@hook("PostToolUse")
def normalize_dates(tool_result):
    # Unix timestamp -> ISO 8601
    # "Mar 5, 2025" -> "2025-03-05"
    return normalized_result
```

**Outgoing-call interception hook** policy کی خلاف ورزی کرنے والے actions کو block کرتا ہے:

```python
# مثال: $500 سے اوپر refunds block کریں
@hook("PreToolUse")
def enforce_refund_limit(tool_call):
    if tool_call.name == "process_refund" and tool_call.args.amount > 500:
        return redirect_to_escalation(tool_call)
```

**Hooks اور prompt instructions میں فرق**

| Attribute | Hooks | Prompt instructions |
|---|---|---|
| Guarantee | **Deterministic** (100%) | **Probabilistic** (>90%, 100% نہیں) |
| کب استعمال کریں | Critical business rules، financial operations، compliance | General preferences، recommendations، formatting |
| مثال | Refunds > $500 block کریں | “Try to solve before escalating” |

**قاعدہ:** جب failure کے مالی، قانونی، یا حفاظتی نتائج ہوں — prompts نہیں، hooks استعمال کریں۔

# باب 4: Model Context Protocol (MCP)

> دستاویزات: [MCP](https://modelcontextprotocol.io/) | [Tools](https://modelcontextprotocol.io/docs/concepts/tools) | [Resources](https://modelcontextprotocol.io/docs/concepts/resources) | [Servers](https://modelcontextprotocol.io/docs/concepts/servers)

## 4.1 MCP کیا ہے

Model Context Protocol (MCP) ایک open protocol ہے جو external systems کو Claude سے جوڑتا ہے۔ MCP تین بنیادی resource types define کرتا ہے:

1. **Tools** — functions جنہیں agent actions انجام دینے کے لیے call کر سکتا ہے (CRUD operations، API calls، command execution)
2. **Resources** — context کے لیے data جسے agent پڑھ سکتا ہے (documentation، database schemas، content catalogs)
3. **Prompts** — عام tasks کے لیے predefined prompt templates

## 4.2 MCP Servers

MCP server ایک process ہے جو MCP protocol implement کرتا ہے اور tools/resources فراہم کرتا ہے۔ جب آپ MCP server سے connect کرتے ہیں:
- تمام tools خود بخود discover ہو جاتے ہیں
- تمام connected servers کے tools ایک ساتھ دستیاب ہوتے ہیں
- Tool descriptions طے کرتی ہیں کہ model انہیں کیسے استعمال کرے گا

## 4.3 MCP Servers کو Configure کرنا

**Project configuration (`.mcp.json`)** — team usage کے لیے:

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

**اہم نکات:**
- `.mcp.json` project root میں محفوظ ہوتا ہے اور version control میں ہوتا ہے
- Environment variables (`${GITHUB_TOKEN}`) secrets کے لیے استعمال ہوتے ہیں — tokens خود commit نہیں کیے جاتے
- یہ project کے تمام contributors کے لیے دستیاب ہوتا ہے

**User configuration (`~/.claude.json`)** — personal/experimental servers کے لیے:
- User کے home directory میں محفوظ ہوتا ہے
- Version control کے ذریعے share نہیں ہوتا
- Personal experiments اور testing کے لیے موزوں

**Servers کا انتخاب:**
- Standard integrations (Jira، GitHub، Slack) کے لیے پہلے سے موجود community MCP servers کو ترجیح دیں
- اپنی custom servers صرف unique، team-specific workflows کے لیے بنائیں

## 4.4 MCP میں `isError` Flag

جب MCP tool میں error آتا ہے تو response میں `isError: true` استعمال ہوتا ہے۔ یہ agent کو بتاتا ہے کہ call fail ہوئی ہے۔

**Structured error (اچھا):**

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

Generic error agent کو فیصلہ سازی کے لیے کوئی معلومات نہیں دیتا — کیا retry کریں، query بدلیں، یا escalate کریں؟

## 4.5 MCP Resources

Resources ایسا data ہیں جو agent context حاصل کرنے کے لیے actions کیے بغیر طلب کر سکتا ہے:

- Content catalogs (مثلاً تمام project tasks کی فہرست، hierarchical navigation)
- Database schemas (data structure سمجھنے کے لیے)
- Documentation (API references، internal guides)
- Issue/task summaries

**Resource کا فائدہ:** agent کو یہ سمجھنے کے لیے exploratory tool calls کی ضرورت نہیں پڑتی کہ data موجود کیا ہے۔ Resource فوری “map” فراہم کرتا ہے۔

---

# باب 5: Claude Code — Configuration اور Workflows

> دستاویزات: [Claude Code](https://code.claude.com/docs/en/overview) | [Memory / CLAUDE.md](https://code.claude.com/docs/en/memory) | [Skills](https://code.claude.com/docs/en/skills) | [MCP](https://code.claude.com/docs/en/mcp) | [Hooks](https://code.claude.com/docs/en/hooks) | [Sub-agents](https://code.claude.com/docs/en/sub-agents) | [GitHub Actions](https://code.claude.com/docs/en/github-actions) | [Headless](https://code.claude.com/docs/en/headless)

## 5.1 CLAUDE.md Hierarchy

CLAUDE.md وہ instruction file(s) ہیں جو Claude Code استعمال کرتا ہے۔ اس کی تین سطحی hierarchy ہے:

```
1. User-level: ~/.claude/CLAUDE.md
   - صرف اسی user پر لاگو
   - VCS کے ذریعے share نہیں ہوتا
   - ذاتی preferences اور working style

2. Project-level: .claude/CLAUDE.md یا root CLAUDE.md
   - تمام project contributors پر لاگو
   - VCS کے ذریعے manage ہوتا ہے
   - Coding standards، testing standards، architectural decisions

3. Directory-level: subdirectories میں CLAUDE.md
   - جب اسی directory کی files کے ساتھ کام ہو تو لاگو ہوتا ہے
   - codebase کے اُس حصے کے مخصوص conventions
```

**عام غلطی:** ایک نئے team member کو project instructions نہیں ملتیں کیونکہ وہ `.claude/CLAUDE.md` (project-level) کے بجائے `~/.claude/CLAUDE.md` (user-level) میں رکھی گئی تھیں۔

## 5.2 `@path` Syntax (File Imports)

CLAUDE.md بیرونی files کو `@path` کے ذریعے refer کر سکتا ہے، جس سے configuration modular ہو جاتی ہے:

```markdown
# Project CLAUDE.md

Coding standards @./standards/coding-style.md میں بیان کیے گئے ہیں
Test requirements @./standards/testing-requirements.md میں ہیں
Project overview @README.md میں اور dependencies @package.json میں ہیں
```

**`@path` کے قواعد:**
- `@` کے فوراً بعد file path آئے (کوئی space نہیں)
- Relative اور absolute دونوں paths supported ہیں
- Relative paths اُس file کے مطابق resolve ہوتے ہیں جس میں import ہے
- Maximum import nesting depth 5 ہے

اس سے duplication کم ہوتی ہے اور ہر package میں صرف متعلقہ standards شامل ہوتے ہیں۔

## 5.3 `.claude/rules/` Directory

`.claude/rules/` monolithic CLAUDE.md کا متبادل ہے، جو rules کو topic کے حساب سے organize کرنے کے لیے استعمال ہوتا ہے:

```
.claude/rules/
  testing.md          -- testing conventions
  api-conventions.md  -- API conventions
  deployment.md       -- deployment rules
  react-patterns.md   -- React patterns
```

**YAML frontmatter کے ساتھ `paths` conditional loading:**

```yaml
---
paths: ["src/api/**/*"]
---

API files کے لیے async/await کے ساتھ explicit error handling استعمال کریں۔
ہر endpoint standard response wrapper واپس کرے۔
```

```yaml
---
paths: ["**/*.test.tsx", "**/*.test.ts"]
---

Tests میں describe/it blocks استعمال ہونے چاہئیں۔
Data factories استعمال کریں، hardcoding نہیں۔
Database mock نہ کریں — test database استعمال کریں۔
```

**یہ کیسے کام کرتا ہے:**
- Rule صرف اس وقت load ہوتا ہے جب Claude Code ایسا file edit کرے جو `paths` pattern سے match کرتا ہو
- اس سے context اور tokens بچتے ہیں — غیر متعلقہ rules load نہیں ہوتے
- Glob patterns آپ کو file type کے لحاظ سے conventions apply کرنے دیتے ہیں، چاہے files codebase میں کہیں بھی ہوں (tests کے لیے بہت مفید)

**`paths` والے `.claude/rules/` بمقابلہ directory-level CLAUDE.md کب استعمال کریں:**
- `.claude/rules/` with `paths` — جب conventions کئی directories میں بکھری files (tests، migrations) پر لاگو ہوں
- Directory-level CLAUDE.md — جب conventions کسی خاص directory سے وابستہ ہوں اور کہیں اور ضروری نہ ہوں

## 5.4 Custom Slash Commands اور Skills

> **نوٹ:** موجودہ Claude Code version میں custom commands (`.claude/commands/`) کو skills (`.claude/skills/`) کے ساتھ unify کر دیا گیا ہے۔ دونوں formats `/name` commands بناتے ہیں۔ امتحانی گائیڈ `.claude/commands/` کا ذکر کرتی ہے — وہ format اب بھی supported ہے۔

Slash commands reusable prompt templates ہیں جو `/name` کے ذریعے invoke ہوتے ہیں:

**`.claude/commands/` format (legacy، supported):**

```
.claude/commands/
  review.md        -- /review -- standard code review
  test-gen.md      -- /test-gen -- test generation
```

**`.claude/skills/` format (current):**

```
.claude/skills/
  review/SKILL.md  -- /review -- frontmatter configuration کے ساتھ
  test-gen/SKILL.md
```

**Project commands** (`.claude/commands/` یا `.claude/skills/`):
- VCS میں محفوظ ہوتے ہیں اور repo clone کرنے والے سب کے لیے دستیاب ہوتے ہیں
- ٹیم میں consistent workflows یقینی بناتے ہیں

**User commands** (`~/.claude/commands/` یا `~/.claude/skills/`):
- ذاتی commands جو VCS کے ذریعے share نہیں ہوتے
- انفرادی workflows کے لیے

## 5.5 Skills — `.claude/skills/`

Skills advanced commands ہیں جو SKILL.md frontmatter کے ذریعے configure ہوتے ہیں:

```yaml
---
context: fork
allowed-tools: ["Read", "Grep", "Glob"]
argument-hint: "Path to the directory to analyze"
---

دی گئی directory میں code structure کا تجزیہ کریں۔
Dependencies اور architectural patterns پر ایک report تیار کریں۔
```

**Frontmatter parameters:**

| Parameter | Description |
|---|---|
| `context: fork` | Skill کو isolated subagent میں چلاتا ہے۔ Verbose output main session کو pollute نہیں کرتا |
| `allowed-tools` | یہ محدود کرتا ہے کہ کون سے tools دستیاب ہوں گے (security — مثلاً skill files delete نہیں کر سکے گی اگر اجازت نہ ہو) |
| `argument-hint` | جب skill parameters کے بغیر invoke ہو تو argument مانگنے کا اشارہ |

**Skill بمقابلہ CLAUDE.md کب استعمال کریں:**
- **Skill** — مخصوص task کے لیے on-demand invocation (review، analysis، generation)
- **CLAUDE.md** — ہمیشہ لوڈ ہونے والے general standards اور conventions

**Personal skills (`~/.claude/skills/`):**
- اپنی personal variants مختلف ناموں سے بنائیں تاکہ teammates متاثر نہ ہوں

## 5.6 Planning Mode بمقابلہ Direct Execution

**Planning mode:**
- Model صرف investigate اور plan کرتا ہے؛ changes نہیں کرتا
- Codebase explore کرنے کے لیے Read، Grep، Glob استعمال کرتا ہے
- ایک implementation plan تیار کرتا ہے جسے user approve کرتا ہے
- بغیر side effects کے safe exploration

**Planning mode کب استعمال کریں:**
- بڑے changes (درجنوں files)
- Multiple plausible approaches (microservices: boundaries کیسے define ہوں؟)
- Architectural decisions (کون سا framework؟ کیا structure؟)
- Unfamiliar codebase (change کرنے سے پہلے سمجھنا ضروری ہے)
- Library migrations جو 45+ files کو متاثر کریں

**Direct execution کب استعمال کریں:**
- Single-file fixes واضح stack trace کے ساتھ
- ایک validation check شامل کرنا
- اچھی طرح سمجھے گئے، غیر مبہم changes

**Combined approach:**
1. Investigation اور design کے لیے planning mode
2. User plan approve کرے
3. Approved plan implement کرنے کے لیے direct execution

**Explore subagent** — codebase explore کرنے کے لیے specialized subagent:
- Verbose output کو main context سے isolate کرتا ہے
- صرف summary واپس کرتا ہے
- Multi-phase tasks میں context-window exhaustion روکتا ہے

## 5.7 `/compact` Command

`/compact` context compress کرنے کے لیے built-in command ہے:
- Pچھلی history کو summarize کر کے context window میں جگہ خالی کرتا ہے
- Long investigation sessions میں استعمال ہوتا ہے جب verbose tool output سے context بھر جائے
- Risk: exact numeric values، dates، اور specific details summarization میں گم ہو سکتے ہیں

## 5.8 `/memory` Command

`/memory` sessions کے درمیان memory manage کرنے کے لیے built-in command ہے:
- `CLAUDE.md` file editing کے لیے کھولتا ہے، تاکہ notes، preferences، اور context محفوظ کیے جا سکیں
- Information sessions کے پار برقرار رہتی ہے اور startup پر خود بخود load ہوتی ہے
- Project conventions، user preferences، frequently used commands، اور current work context محفوظ کرنے کے لیے مفید
- ہر session میں وہی instructions دوبارہ سمجھانے کا متبادل

## 5.9 Claude Code CLI for CI/CD

**`-p` (یا `--print`) flag:**

```bash
claude -p "Analyze this pull request for security issues"
```

- Non-interactive mode: prompt process کرتا ہے، stdout پر print کرتا ہے، اور exit ہو جاتا ہے
- User input کا انتظار نہیں کرتا
- CI/CD pipelines میں Claude چلانے کا واحد درست طریقہ

**CI کے لیے structured output:**

```bash
claude -p "Review this PR" --output-format json --json-schema '{"type":"object",...}'
```

- `--output-format json` — output کو JSON میں دیتا ہے
- `--json-schema` — output کو schema کے مطابق validate کرتا ہے
- Result کو automatically inline PR comments پوسٹ کرنے کے لیے parse کیا جا سکتا ہے

**Session context isolation:**
وہی Claude session جس نے code generate کیا ہو، اکثر review میں کم مؤثر ہوتی ہے (model اپنی reasoning context ساتھ رکھتا ہے اور اپنے فیصلوں کو challenge کرنے کا امکان کم ہوتا ہے)۔ Review کے لیے independent instance استعمال کریں۔

**Duplicate comments سے بچاؤ:**
نئے commits کے بعد دوبارہ review کرتے وقت، پچھلے review results context میں شامل کریں اور Claude کو صرف نئے یا unresolved issues report کرنے کی ہدایت دیں۔

## 5.10 `fork_session` اور Session Management

**`--resume <session-name>`** named session کو resume کرتا ہے:

```bash
claude --resume investigation-auth-bug
```

- saved context کے ساتھ پچھلی conversation جاری رکھتا ہے
- Long investigations جو متعدد sessions پر پھیلی ہوں ان کے لیے مفید
- Risk: اگر پچھلی session کے بعد files بدل چکی ہوں تو tool results stale ہو سکتے ہیں

**`fork_session`** shared context سے independent branch بناتا ہے:

```
Codebase investigation
         |
    fork_session
    /           \
Approach A:      Approach B:
Redux            Context API
```

- دونوں forks branch point تک context inherit کرتے ہیں
- اس کے بعد وہ آزادانہ طور پر diverge کرتے ہیں
- Approaches compare کرنے یا strategies test کرنے کے لیے مفید

**Resume کے بجائے نئی session کب شروع کریں:**
- Tool results stale ہوں (files بدل چکی ہوں)
- کافی وقت گزر چکا ہو اور context degrade ہو گیا ہو
- پرانے tool data کے ساتھ resume کرنے کے بجائے یہ بہتر ہے کہ "ہم نے جو پایا اس کا مختصر خلاصہ یہ ہے: ..." سے restart کیا جائے

---

# باب 6: Prompt Engineering — Advanced Techniques

> دستاویزات: [Prompt Engineering](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/overview) | [Anthropic Cookbook](https://github.com/anthropics/anthropic-cookbook)

## 6.1 Few-shot Prompting

Few-shot prompting وہ طریقہ ہے جس میں expected behavior دکھانے کے لیے prompt میں 2–4 input/output examples شامل کیے جاتے ہیں۔

**Few-shot text descriptions سے زیادہ مؤثر کیوں ہے:**
- مبہم instruction جیسے “زیادہ precise ہوں” کو کئی طریقوں سے سمجھا جا سکتا ہے
- Example غیر مبہم طور پر expected format اور decision logic دکھاتا ہے
- Model pattern کو نئے cases پر generalize کرتا ہے (صرف examples دہراتا نہیں)

**Few-shot examples کی اقسام اور استعمال:**

1. **Ambiguous scenarios کے لیے examples:**

```
Request: "My order is broken"
Action: Call get_customer -> lookup_order -> check status.
Rationale: “broken” damaged item بھی ہو سکتا ہے؛ آپ کو order details درکار ہیں۔

Request: "Get me a manager"
Action: فوراً escalate_to_human call کریں.
Rationale: Customer واضح طور پر human مانگ رہا ہے۔ خود حل کرنے کی کوشش نہ کریں۔
```

2. **Output formatting کے لیے examples:**

```
Finding example:
{
  "location": "src/auth/login.ts:42",
  "issue": "SQL injection in the username parameter",
  "severity": "critical",
  "suggested_fix": "Use a parameterized query"
}
```

3. **Acceptable بمقابلہ problematic code الگ کرنے کے لیے examples:**

```javascript
// Acceptable (flag نہ کریں):
const items = data.filter(x => x.active);

// Problem (flag کریں):
const items = data.filter(x => x.active == true); // Use strict equality ===
```

4. **Different document formats سے extraction کے examples:**

```
Document with inline citations:
"As shown in the study (Smith, 2023), the rate is 42%."
-> {"value": "42%", "source": "Smith, 2023", "type": "inline_citation"}

Document with bibliography references:
"The rate is 42%. [1]"
-> {"value": "42%", "source": "reference_1", "type": "bibliography"}
```

5. **Informal measurements کے لیے examples:**

```
Text: "about two handfuls of rice"
-> {"amount": "~100g", "original_text": "two handfuls", "precision": "approximate"}

Text: "a pinch of salt"
-> {"amount": "~1g", "original_text": "a pinch", "precision": "approximate"}
```

Few-shot خاص طور پر informal اور non-standard measurement units نکالنے میں مؤثر ہے جو purely rule-based instructions کے لیے بہت متنوع ہوتی ہیں۔

**Prompts میں format normalization rules:**
جب structured output کے لیے strict JSON schemas استعمال کریں، prompt میں normalization rules شامل کریں:

```
Normalization:
- Dates: ہمیشہ ISO 8601 (YYYY-MM-DD); "yesterday" -> absolute date compute کریں
- Currency: numeric amount + currency code; "five bucks" -> {"amount": 5, "currency": "USD"}
- Percentages: decimal fraction; "half" -> 0.5
```

اس سے semantic errors کم ہوتے ہیں جہاں JSON syntactically درست ہو مگر values inconsistent ہوں۔

## 6.2 Explicit Criteria بمقابلہ Vague Instructions

**Bad (vague):**

```
Code comments کی accuracy چیک کریں۔
Conservative رہیں — صرف high-confidence findings report کریں۔
```

**Good (explicit criteria):**

```
Comment کو problematic صرف اُس صورت میں flag کریں جب:
1. Comment کا بیان actual code behavior سے CONTRADICT کرتا ہو
2. Comment کسی غیر موجود function یا variable کا حوالہ دے
3. TODO/FIXME comment کسی ایسے bug کی طرف اشارہ کرے جو code میں پہلے ہی fix ہو چکا ہو

Flag نہ کریں:
- ایسے comments جو صرف style کے لحاظ سے پرانے ہوں
- معمولی wording inaccuracies
- Missing comments (یہ الگ category ہے)
```

**Severity criteria examples کے ساتھ define کریں:**

```
CRITICAL: User کے لیے runtime failure
  Example: Payment process کرتے وقت NullPointerException

HIGH: Security vulnerability
  Example: SQL injection، XSS، missing authorization checks

MEDIUM: Logic bug بغیر فوری impact کے
  Example: Wrong sorting، off-by-one error

LOW: Code quality
  Example: Duplication، چھوٹے data کے لیے suboptimal algorithm
```

## 6.3 Prompt Chaining

Prompt chaining ایک complex task کو focused steps کی sequence میں توڑتا ہے:

```
Step 1: auth.ts analyze کریں (صرف local issues)
       -> Output: auth.ts میں issues کی list

Step 2: database.ts analyze کریں (صرف local issues)
       -> Output: database.ts میں issues کی list

Step 3: Integration pass (cross-file dependencies)
       -> Output: module boundaries پر issues
```

**یہ کیوں اہم ہے:**
- **Attention dilution** سے بچاتا ہے—جب model ایک ساتھ بہت سی files دیکھتا ہے تو کچھ files کے bugs miss کر سکتا ہے اور باقی پر shallow commentary دے سکتا ہے
- ہر file کے لیے consistent analysis quality یقینی بناتا ہے
- Cross-file interactions کے لیے الگ analysis کی اجازت دیتا ہے

**Prompt chaining بمقابلہ dynamic decomposition کب استعمال کریں:**
- **Prompt chaining** — predictable، repeatable tasks (code review، file migrations)
- **Dynamic decomposition** — open-ended investigations جہاں subtasks execution کے دوران واضح ہوتے ہیں

## 6.4 “Interview” Pattern

Solution implement کرنے سے پہلے Claude clarifying questions پوچھتا ہے:

```
Claude: "API کے لیے caching implement کرنے سے پہلے چند سوالات:
1. آپ TTL یا event-based میں سے کون سی cache invalidation strategy پسند کرتے ہیں؟
2. اگر cache unavailable ہو تو کیا stale data قابلِ قبول ہے؟
3. Caching per-user ہونی چاہیے یا global؟
4. Cache کرنے کے لیے expected data volume کیا ہے؟"
```

**یہ کب مفید ہے:**
- Unfamiliar domain (fintech، healthcare، legal systems)
- غیر واضح implications والے tasks (cache strategies، failure modes)
- متعدد viable approaches جہاں بہترین انتخاب context پر منحصر ہو

## 6.5 Validation اور Retry-with-Feedback

جب extracted data validation fail کرے:

```
Step 1: Document سے data extract کریں
Step 2: Validate کریں (Pydantic، JSON Schema، business rules)
Step 3: اگر error ہو — context کے ساتھ retry کریں:
  - Original document
  - Previous (incorrect) extraction
  - Specific error: "Field 'total' = 150, but sum(line_items) = 145. Re-check values."
```

**Retry کب مؤثر ہوگا:**
- Format errors (date غلط format میں)
- Structural errors (field غلط جگہ)
- Arithmetic inconsistencies (model دوبارہ check کر سکتا ہے)

**Retry کب مدد نہیں کرے گا:**
- Information source document میں موجود ہی نہیں
- Required context external ہے (data کسی اور document میں ہے جو فراہم نہیں کیا گیا)

**Pydantic بطور validation tool:**
Pydantic Python library ہے جو schema-based data validation کے لیے استعمال ہوتی ہے۔ امتحان کے لیے اہم نکات یہ ہیں:
- **Structural validation:** types، requiredness، enum constraints JSON کے بعد code میں چیک کیے جاتے ہیں
- **Semantic validation:** custom validators business logic enforce کرتے ہیں (sum of items equals total؛ start_date < end_date)
- **Validate–retry loops:** Pydantic validation failure پر error message بنا کر Claude کو error context کے ساتھ دوبارہ prompt کریں
- **JSON Schema generation:** Pydantic models `tool_use` کے لیے JSON Schema generate کر سکتے ہیں، جو ایک single source of truth فراہم کرتا ہے

## 6.6 Self-correction

Internal contradictions detect کرنے کا pattern:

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

Model stated value اور computed value دونوں نکالتا ہے — اگر وہ مختلف ہوں تو `conflict_detected` آپ کو discrepancy handle کرنے دیتا ہے۔

---

# باب 7: Message Batches API

> دستاویزات: [Message Batches](https://platform.claude.com/docs/en/build-with-claude/message-batches)

## 7.1 Overview

Message Batches API آپ کو asynchronous processing کے لیے requests کے batches submit کرنے دیتا ہے:

| Attribute | Value |
|---|---|
| Savings | synchronous calls کے مقابلے میں **50%** |
| Processing window | زیادہ سے زیادہ **24 hours** (latency SLA guarantee نہیں) |
| Multi-turn tool calling | **Supported نہیں** (ایک request = ایک response) |
| Correlation | request اور response کو جوڑنے کے لیے `custom_id` field |

## 7.2 Batch API بمقابلہ Synchronous API کب استعمال کریں

| Task | API | Why |
|---|---|---|
| Pre-merge PR check | **Synchronous** | Developer انتظار کر رہا ہے؛ 24 hours قابلِ قبول نہیں |
| Overnight tech-debt report | **Batch** | Result صبح تک چاہیے؛ 50% savings |
| Weekly security audit | **Batch** | فوری نہیں؛ 50% savings |
| Interactive code review | **Synchronous** | فوری response درکار ہے |
| 10,000 documents process کرنا | **Batch** | Bulk processing؛ savings اہم ہیں |

## 7.3 `custom_id` کا استعمال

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

`custom_id` آپ کو یہ کرنے دیتا ہے:
- Result کو original document سے link کرنا
- Failure کی صورت میں صرف failed documents دوبارہ submit کرنا
- Successful documents کو دوبارہ process کرنے سے بچنا

## 7.4 Batch میں Failures کو Handle کرنا

1. 100 documents کا batch submit کریں
2. 95 succeed کریں؛ 5 fail ہوں (context limit exceeded)
3. Failures کو `custom_id` سے identify کریں
4. Strategy بدلیں (مثلاً long documents کو chunks میں تقسیم کریں)
5. صرف اُن 5 failed documents کو دوبارہ submit کریں

## 7.5 SLA Planning

اگر آپ کو 30 hours میں result چاہیے اور Batch API کو 24 hours تک لگ سکتے ہیں:
- Submission window: 30 - 24 = **6 hours**
- Batches کو deadline سے کم از کم 24 hours پہلے submit کرنا ہوگا
- Frequent submissions کے لیے 4-hour windows میں تقسیم کریں

---

# باب 8: Task Decomposition Strategies

## 8.1 Fixed Pipelines (Prompt Chaining)

ہر step پہلے سے defined ہوتا ہے:

```
Document -> Metadata extraction -> Data extraction -> Validation -> Enrichment -> Final output
```

**کب استعمال کریں:**
- Task structure predictable ہو (reviews ہمیشہ ایک ہی template follow کریں)
- تمام steps پہلے سے معلوم ہوں
- آپ کو stability اور reproducibility چاہیے

## 8.2 Dynamic Adaptive Decomposition

Subtasks intermediate results کی بنیاد پر generate ہوتے ہیں:

```
1. "Legacy codebase کے لیے tests add کریں"
2. -> پہلے structure map کریں (Glob, Grep)
3. -> ملا: 3 modules بغیر tests کے، 2 partial coverage کے ساتھ
4. -> Prioritize: payments module سے شروع کریں (high risk)
5. -> کام کے دوران: external API پر dependency دریافت ہوئی
6. -> Adapt: tests لکھنے سے پہلے external API کے لیے mock add کریں
```

**کب استعمال کریں:**
- Open-ended investigative tasks
- جب مکمل scope شروع میں معلوم نہ ہو
- جب ہر step پچھلے step کے results پر منحصر ہو

## 8.3 Multi-pass Code Review

10+ files والی pull requests کے لیے:

```
Pass 1 (per-file): auth.ts analyze کریں -> local issues کی list
Pass 1 (per-file): database.ts analyze کریں -> local issues کی list
Pass 1 (per-file): routes.ts analyze کریں -> local issues کی list
...
Pass 2 (integration): files کے درمیان relationships analyze کریں
  -> Cross-file issues: inconsistent types, circular dependencies
```

**14 files پر ایک ہی pass کیوں خراب ہے:**
- Attention dilution: کچھ files کی deep analysis، کچھ کی shallow
- Inconsistent comments: ایک file میں pattern flag، دوسری میں approve
- Missed bugs: cognitive overload کی وجہ سے واضح errors چھوٹ جاتے ہیں

---

# باب 9: Escalation اور Human-in-the-Loop

## 9.1 کب Human کی طرف Escalate کریں

**Escalation triggers (واضح rules):**

| Situation | Action |
|---|---|
| Customer واضح طور پر کہے “get me a manager” | فوراً escalate کریں؛ حل کرنے کی کوشش نہ کریں |
| Policy request کو cover نہ کرتی ہو | Escalate کریں (مثلاً competitor price matching جب policy خاموش ہو) |
| Agent پیش رفت نہ کر سکے | مناسب تعداد میں attempts کے بعد escalate کریں |
| Threshold سے اوپر financial operation | Escalate کریں (ترجیحاً hook کے ذریعے enforce، prompt کے ذریعے نہیں) |
| Customer تلاش کرتے وقت multiple matches | مزید identifiers مانگیں؛ اندازہ نہ لگائیں |

**جو reliable trigger نہیں ہے:**

| Unreliable method | Why it fails |
|---|---|
| Sentiment analysis | Customer کا mood case complexity سے correlate نہیں کرتا |
| Model self-rated confidence (1–10) | Model confidently غلط ہو سکتا ہے؛ calibration کمزور ہے |
| Automatic classifier | Overengineering؛ ممکن ہے training data موجود نہ ہو |

## 9.2 Escalation Patterns

**Immediate escalation:**

```
Customer: "I want to speak to a manager"
Agent: [فوراً escalate_to_human call کرتا ہے]
NOT: "I can help with your issue, let me..."
```

**Resolve کرنے کی کوشش کے بعد escalation:**

```
Customer: "My refrigerator broke two days after purchase"
Agent: [order چیک کرتا ہے، warranty replacement offer کرتا ہے]
اگر customer مطمئن نہ ہو -> escalate
```

**Nuanced escalation (acknowledge → resolve → reiteration پر escalate):**

```
Customer: "This is outrageous, I'm very unhappy with the quality!"
Agent: [frustration acknowledge] "میں آپ کی frustration سمجھتا ہوں."
       [resolution offer] "میں replacement یا refund پیش کر سکتا ہوں."
Customer: "No, I want to talk to someone!"
Agent: [customer دوبارہ insist کرے -> immediate escalation]
```

بنیادی اصول: پہلے emotion acknowledge کریں، پھر concrete solution دیں، اور صرف اسی وقت escalate کریں جب customer human کی خواہش دہرائے۔ dissatisfaction کے پہلے اظہار پر escalate نہ کریں (یہ manager مانگنے کے برابر نہیں ہے)۔

**Policy gap کے لیے escalation:**

```
Customer: "Competitor X has this item 30% cheaper—give me a discount"
Policy: صرف اپنی site پر price adjustments cover کرتی ہے
Agent: [escalate — policy competitor price matching کو cover نہیں کرتی]
```

## 9.3 Structured Handoff Protocols

Escalation پر agent کو structured summary human کو دینی چاہیے:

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

Human operator کو full conversation transcript تک رسائی نہیں ہوتی — وہ صرف یہ summary دیکھتا ہے۔ اس لیے یہ مکمل اور self-contained ہونی چاہیے۔

## 9.4 Confidence Calibration اور Human Oversight

Data extraction systems کے لیے:

1. **Field-level confidence scores:** model ہر extracted field کے لیے confidence score نکالتا ہے
2. **Calibration:** labeled validation sets استعمال کر کے thresholds tune کریں
3. **Routing:**
   - High confidence + stable accuracy -> automated processing
   - Low confidence یا ambiguous sources -> human review

**Stratified random sampling:**
- High-confidence extractions کے لیے بھی باقاعدگی سے sample audit کریں
- Aggregate 97% accuracy کسی مخصوص document type کے لیے 40% errors چھپا سکتی ہے
- Accuracy کو صرف overall نہیں، document type اور field کے حساب سے analyze کریں

---

# باب 10: Multi-agent Systems میں Error Handling

## 10.1 Error Categories

| Category | Examples | Retryable | Agent action |
|---|---|---|---|
| **Transient** | Timeout، 503، network failure | Yes | Exponential backoff کے ساتھ retry |
| **Validation** | Invalid input format، missing required field | No (input fix کریں) | Request modify کریں اور retry کریں |
| **Business** | Policy violation، threshold exceeded | No | User کو سمجھائیں؛ alternative پیش کریں |
| **Permission** | Access denied | No | Escalate کریں |

## 10.2 Error-handling Anti-patterns

| Anti-pattern | Problem | Correct approach |
|---|---|---|
| Generic status “search unavailable” | Coordinator decide نہیں کر سکتا کہ recover کیسے کرنا ہے | Error type، query، partial results، alternatives واپس کریں |
| Silent suppression (empty result = success) | Coordinator سمجھتا ہے match نہیں ملا، حالانکہ failure ہوا تھا | “no results” اور “search failure” میں فرق کریں |
| ایک failure پر پورا workflow abort کرنا | تمام partial results ضائع ہو جاتے ہیں | Partial results کے ساتھ جاری رکھیں؛ gaps annotate کریں |
| Subagent میں infinite retries | Latency اور resources کا ضیاع | Local recovery (1–2 retries)، پھر coordinator تک propagate |

## 10.3 Structured Subagent Error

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

یہ coordinator کو فیصلہ کرنے کے لیے ضروری معلومات دیتا ہے:
- Modified query کے ساتھ retry کریں؟
- Partial results استعمال کریں؟
- کسی اور subagent کو delegate کریں؟
- اس section کے بغیر جاری رکھیں اور gap annotate کریں؟

## 10.4 Final Synthesis میں Coverage Annotations

```markdown
## Report: AI Impact on Creative Industries

### Visual Art (FULL COVERAGE)
[research results]

### Music (PARTIAL COVERAGE — search agent timeout)
[partial results]
⚠️ Note: اس section کی coverage search agent timeout کی وجہ سے محدود ہے.

### Literature (FULL COVERAGE)
[research results]
```

---

# باب 11: Production Systems میں Context Management

## 11.1 Facts کو Separate Block میں Extract کریں

Conversation history پر انحصار کرنے کے بجائے (جو summarization کے دوران degrade ہو جاتی ہے)، key facts کو structured block میں extract کریں:

```
=== CASE FACTS (جب بھی نیا fact آئے update کیا جائے) ===
Customer ID: CUST-12345
Order ID: ORD-67890
Order Date: 2025-01-15
Order Amount: $89.99
Issue: Damaged item on delivery
Customer Request: Full refund
Status: Pending manager approval
===
```

یہ block ہر prompt میں شامل کریں، چاہے history کتنی ہی summarized کیوں نہ ہو۔

## 11.2 Tool Results کو Trimming کرنا

اگر `lookup_order` 40+ fields واپس کرتا ہے مگر current task کے لیے صرف 5 درکار ہیں:

```python
# PostToolUse hook: صرف relevant fields رکھیں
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

اس سے context بچتا ہے اور noise کم ہوتی ہے۔

## 11.3 Position-aware Input

Lost-in-the-middle effect کو ذہن میں رکھتے ہوئے critical information رکھیں:

```
[KEY FINDINGS — اوپر]
3 critical vulnerabilities ملیں...

[DETAILED RESULTS — درمیان]
=== File auth.ts ===
...
=== File database.ts ===
...

[ACTION ITEMS — آخر میں]
Priority: merge سے پہلے auth.ts vulnerabilities fix کریں.
```

## 11.4 Scratchpad Files

Long investigations میں agent key findings scratchpad file میں لکھ سکتا ہے:

```
# investigation-scratchpad.md
## Key findings
- PaymentProcessor in src/payments/processor.ts inherits from BaseProcessor
- refund() تین places سے call ہوتی ہے: OrderController، AdminPanel، CronJob
- External PaymentGateway API limit: 100 req/min
- Migration #47 نے refund_reason (NOT NULL) add کیا — 2024-12-01
```

جب context degrade ہو جائے (یا نئی session میں)، agent discovery دوبارہ چلانے کے بجائے scratchpad consult کر سکتا ہے۔

## 11.5 Context بچانے کے لیے Subagents کو Delegate کرنا

```
Main agent: "payments module کی dependencies investigate کریں"
  -> Subagent (Explore): 15 files read کرتا ہے، imports trace کرتا ہے
  -> Returns: "Payments depends on AuthService, OrderModel, and the external PaymentGateway API"

Main agent: context میں 15 files کے بجائے ایک line رکھتا ہے
```

**Separate context layer:**
Multi-agent systems میں ہر subagent محدود context budget میں کام کرتا ہے — اسے صرف اپنے task کے لیے ضروری information ملتی ہے۔ Coordinator ایک separate context layer کے طور پر کام کرتا ہے: وہ subagent outputs aggregate کرتا ہے، global state store کرتا ہے، اور context allocate کرتا ہے۔ اس سے “context leakage” نہیں ہوتا، جہاں ایک agent window کو ایسی information سے بھر دیتا ہے جو دوسروں کے لیے غیر متعلق ہو۔

**Subagents کے لیے constrained context budgets:**
- Minimal context بھیجیں: specific task + ضروری data
- Subagent کو raw data dumps کے بجائے structured results واپس کرنے کی ہدایت دیں
- `allowedTools` سے subagent کے toolset کو limit کریں — کم tools کا مطلب کم distractions اور کم context cost

## 11.6 Structured State Persistence (crash recovery کے لیے)

ہر agent اپنی state ایک معلوم location پر export کرتا ہے:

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

Coordinator resume پر ایک manifest load کرتا ہے:

```json
// agent-state/manifest.json
{
  "web-search": "completed",
  "doc-analysis": "in_progress",
  "synthesis": "not_started"
}
```

---

# باب 12: Provenance کو محفوظ رکھنا

## 12.1 Attribution Loss Problem

جب متعدد sources سے results summarize کیے جاتے ہیں، تو “claim → source” link گم ہو سکتا ہے:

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

## 12.2 Conflicting Data کو Handle کرنا

جب دو sources مختلف values دیں:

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
  "possible_explanation": "Methodology اور time period کا فرق"
}
```

کسی ایک value کو اندھا دھند منتخب نہ کریں۔ دونوں کو attribution کے ساتھ محفوظ رکھیں اور coordinator کو فیصلہ کرنے دیں۔

## 12.3 Correct Interpretation کے لیے Dates شامل کریں

Dates کے بغیر temporal differences کو contradiction سمجھ لیا جا سکتا ہے:

```
Bad: "Source A says 10%, source B says 15%. Contradiction."
Good: "Source A (2023) says 10%, source B (2024) says 15%. Likely ایک سال میں +5% growth."
```

## 12.4 Content Type کے مطابق Render کریں

ہر چیز کو ایک ہی format میں نہ ٹھونسیں:
- Financial data -> tables
- News اور analysis -> prose
- Technical findings -> structured lists
- Time series -> chronological ordering

---

# باب 13: Claude Code کے Built-in Tools

## 13.1 Tool Selection Reference

| Task | Tool | Example |
|---|---|---|
| نام/pattern سے files تلاش کرنا | **Glob** | `**/*.test.tsx`, `src/components/**/*.ts` |
| File contents کے اندر search کرنا | **Grep** | Function name، error message، import |
| File مکمل پڑھنا | **Read** | Analysis کے لیے file load کرنا |
| نیا file بنانا | **Write** | Scratch سے file create کرنا |
| موجودہ file میں precise edit | **Edit** | Unique text match کے ذریعے specific snippet replace کرنا |
| Shell command چلانا | **Bash** | git، npm، tests، build |

## 13.2 Incremental Investigation Strategy

ایک ساتھ تمام files نہ پڑھیں۔ سمجھ بوجھ کو رفتہ رفتہ بنائیں:

```
1. Grep: entry points تلاش کریں (function definition، export)
2. Read: ملنے والی files پڑھیں
3. Grep: usages تلاش کریں (import، calls)
4. Read: consumer files پڑھیں
5. جب تک مکمل picture نہ مل جائے repeat کریں
```

## 13.3 Fallback: Edit کے بجائے Read + Write

جب Edit non-unique text match کی وجہ سے fail ہو جائے:
1. Read — مکمل file content لوڈ کریں
2. Content کو programmatically modify کریں
3. Write — updated version لکھ دیں

---

# حصہ II: امتحانی ڈومین نوٹس

---

# ڈومین 1: Agent Architecture اور Orchestration (27%)

## 1.1 Autonomous Task Execution کے لیے Agentic Loops Design کرنا

### Key knowledge:
- Agent loop lifecycle: Claude request بھیجیں، `stop_reason` (`"tool_use"` بمقابلہ `"end_turn"`) چیک کریں، tools execute کریں، اگلی iteration کے لیے results واپس کریں
- Tool results conversation history میں append ہوتے ہیں تاکہ model اگلا action طے کر سکے
- Model-driven decision making (Claude اگلا tool چنتا ہے) بمقابلہ hard-coded decision trees

### Key skills:
- Flow control: جب `stop_reason = "tool_use"` ہو تو loop جاری رکھیں اور `"end_turn"` پر رک جائیں
- Iterations کے درمیان tool results کو context میں append کرنا
- Anti-patterns سے بچنا: completion کے لیے assistant text parse کرنا، primary stopping mechanism کے طور پر arbitrary iteration limits استعمال کرنا

## 1.2 Multi-agent Systems (Coordinator–Subagent) Orchestrate کرنا

### Key knowledge:
- Hub-and-spoke architecture: coordinator تمام inter-agent communication، error handling، اور routing کا مالک ہوتا ہے
- Subagents isolated context میں کام کرتے ہیں — وہ خود بخود coordinator کی history inherit نہیں کرتے
- Coordinator responsibilities: task decomposition، delegation، result aggregation، dynamic selection of subagents
- Coordinator کی overly narrow decomposition کا خطرہ

### Key skills:
- Research coverage کو subagents کے درمیان تقسیم کریں تاکہ duplication کم ہو
- Iterative refinement loops implement کریں (coordinator synthesis evaluate کرے اور tasks re-route کرے)
- Observability کے لیے تمام communication coordinator کے ذریعے route کریں

## 1.3 Subagent Calls، Context Passing، اور Spawning Configure کرنا

### Key knowledge:
- `Task` tool subagents spawn کرتا ہے؛ coordinator کے `allowedTools` میں `"Task"` شامل ہونا چاہیے
- Subagent context prompt میں explicitly شامل ہونا چاہیے؛ subagents parent context inherit نہیں کرتے
- `AgentDefinition` configuration: descriptions، system prompts، tool constraints
- Alternatives explore کرنے کے لیے `fork_session` کے ذریعے session management

### Key skills:
- Previous agents کے full outputs subagent prompt میں شامل کریں
- Context pass کرتے وقت data اور metadata کو separate کرنے کے لیے structured formats استعمال کریں
- ایک coordinator turn میں متعدد `Task` calls کے ذریعے parallel subagents spawn کریں
- Coordinator prompts goals اور quality criteria کے طور پر لکھیں، step-by-step instructions کے طور پر نہیں

## 1.4 Enforcement اور Handoff Patterns کے ساتھ Multi-step Workflows Implement کرنا

### Key knowledge:
- Workflow ordering کے لیے **programmatic enforcement** (hooks، preconditions) اور **prompt guidance** کے درمیان فرق
- جب deterministic guarantees درکار ہوں (مثلاً مالی operations سے پہلے identity verification)، prompts کافی نہیں ہوتے
- Escalation کے دوران structured handoff protocols (customer ID، reason، recommended action)

### Key skills:
- ایسے programmatic preconditions جو downstream calls کو block کریں جب تک پہلے steps مکمل نہ ہوں (مثلاً `get_customer` کے verified ID واپس کرنے تک `process_refund` block کریں)
- Multi-aspect customer requests کو الگ items میں تقسیم کریں
- Human کو escalate کرتے وقت structured summaries produce کریں

## 1.5 Tool Calls Intercept کرنے اور Data Normalize کرنے کے لیے Agent SDK Hooks

### Key knowledge:
- Hook patterns (مثلاً `PostToolUse`) tool results کو model کے consume کرنے سے پہلے intercept کرتے ہیں
- Hooks outgoing calls intercept کر کے compliance rules enforce کرتے ہیں (مثلاً threshold سے اوپر refunds block کرنا)
- Hooks **deterministic guarantees** دیتے ہیں، جبکہ prompt instructions **probabilistic compliance** دیتی ہیں

### Key skills:
- `PostToolUse` hooks سے data formats normalize کریں (Unix timestamps، ISO 8601، numeric status codes)
- Policy-violating actions block کرنے کے لیے interception hooks استعمال کریں اور escalation کی طرف redirect کریں
- جب business rules کو guaranteed compliance چاہیے ہو تو prompts کے بجائے hooks منتخب کریں

## 1.6 Complex Workflows کے لیے Task Decomposition Strategies

### Key knowledge:
- **Fixed pipelines** (prompt chaining) بمقابلہ intermediate results کی بنیاد پر **dynamic adaptive decomposition**
- Prompt chaining: sequential steps (ہر file کو الگ analyze کریں، پھر integration pass)
- Adaptive investigation plans جو discovered information کی بنیاد پر subtasks generate کرتے ہیں

### Key skills:
- Predictable multi-aspect reviews کے لیے prompt chaining استعمال کریں؛ open-ended investigations کے لیے dynamic decomposition
- Large code reviews کو per-file analysis + separate cross-file integration pass میں تقسیم کریں
- Open-ended tasks کو degrade کریں: پہلے structure map کریں، پھر prioritized plan بنائیں

## 1.7 Session State، Resuming، اور Forking

### Key knowledge:
- Named sessions continue کرنے کے لیے `--resume <session-name>`
- Shared context سے independent investigation branches بنانے کے لیے `fork_session`
- Resume کرتے وقت agent کو file changes بتانے کی اہمیت
- Structured summary کے ساتھ نئی session، stale results کے ساتھ resuming سے زیادہ reliable ہو سکتی ہے

### Key skills:
- Named investigation sessions continue کرنے کے لیے `--resume` استعمال کریں
- Approaches parallel compare کرنے کے لیے `fork_session` استعمال کریں
- Resuming (context ابھی current ہے) اور نئی session شروع کرنے (results stale ہیں) کے درمیان انتخاب کریں

---

# ڈومین 2: Tool Design اور MCP Integration (18%)

## 2.1 Clear Descriptions کے ساتھ Tool Interfaces Design کرنا

### Key knowledge:
- Tool descriptions وہ **بنیادی mechanism** ہیں جن سے LLM tools select کرتا ہے؛ minimal descriptions unreliable selection دیتی ہیں
- Input formats، example queries، edge cases، اور applicability boundaries شامل کرنے کی اہمیت
- Ambiguous یا overlapping descriptions misrouting کا سبب بنتی ہیں
- System prompt wording tools کے ساتھ غیر ارادی associations بنا سکتی ہے

### Key skills:
- ایسی descriptions لکھیں جو ہر tool کو similar alternatives سے واضح طور پر distinguish کریں
- Functional overlap ختم کرنے کے لیے tools rename کریں (مثلاً `analyze_content` -> `extract_web_results`)
- General-purpose tools کو specialized tools میں تقسیم کریں جن کے input/output contracts واضح ہوں

## 2.2 MCP Tools کے لیے Structured Error Responses Implement کرنا

### Key knowledge:
- MCP tool responses میں `isError` flag
- **Transient errors** (timeouts)، **validation errors** (bad input)، **business errors** (policy violations)، اور **access/permission errors** کے درمیان فرق
- Generic errors ("Operation failed") صحیح recovery decisions روک دیتے ہیں
- Retryable اور non-retryable errors میں فرق

### Key skills:
- `errorCategory` (transient/validation/permission)، `isRetryable`، اور human-readable message جیسی structured metadata واپس کریں
- Business-rule violations کے لیے واضح user-facing explanations کے ساتھ `retryable: false` استعمال کریں
- Transient failures کے لیے subagents میں local recovery کریں؛ صرف وہ errors propagate کریں جو وہ خود حل نہ کر سکیں
- Access failures (retry decision) اور valid empty results (no matches) میں فرق کریں

## 2.3 Agents میں Tools Allocation اور `tool_choice` Configure کرنا

### Key knowledge:
- بہت زیادہ tools (مثلاً 18 کے بجائے 4–5) tool selection reliability کم کرتی ہے
- Specialization سے باہر tools رکھنے والے agents انہیں غلط استعمال کرتے ہیں
- Scoped tool access: صرف role-relevant tools + محدود cross-role utilities
- `tool_choice`: `"auto"`, `"any"`, اور forced tool selection (`{"type": "tool", "name": "..."}`)

### Key skills:
- ہر subagent کا toolset صرف relevant tools تک محدود رکھیں
- General tools کو constrained alternatives سے بدلیں (مثلاً `fetch_url` -> `load_document`)
- `tool_choice: "any"` استعمال کریں تاکہ text answer کے بجائے tool call یقینی ہو
- Specific tool force کریں تاکہ execution order assured ہو

## 2.4 MCP Servers کو Claude Code اور Agent Workflows میں Integrate کرنا

### Key knowledge:
- MCP server scope: ٹیموں کے لیے project (`.mcp.json`) بمقابلہ experiments کے لیے user (`~/.claude.json`)
- Secrets management کے لیے `.mcp.json` میں environment variable substitution (مثلاً `${GITHUB_TOKEN}`)
- تمام connected MCP servers کے tools connection پر discover ہو جاتے ہیں اور ایک ساتھ available ہوتے ہیں
- MCP resources بطور “content catalogs” (task summaries، database schemas) exploratory tool calls کم کرتے ہیں

### Key skills:
- Shared MCP servers کو project `.mcp.json` میں env-var-based tokens کے ساتھ configure کریں
- Personal/experimental servers کو `~/.claude.json` میں رکھیں
- Standard integrations کے لیے community MCP servers کو custom servers پر ترجیح دیں

## 2.5 Built-in Tools (Read, Write, Edit, Bash, Grep, Glob) منتخب اور Apply کرنا

### Key knowledge:
- **Grep**: file contents کے اندر search (function names، error messages، imports)
- **Glob**: name/extension patterns سے files تلاش کرنا
- **Read/Write**: full-file operations؛ **Edit**: unique text matches کے ذریعے precise changes
- اگر Edit non-unique matches کی وجہ سے fail ہو تو Read + Write پر واپس جائیں

### Key skills:
- Content search کے لیے Grep اور pattern-based discovery کے لیے Glob استعمال کریں
- سمجھ بوجھ رفتہ رفتہ بنائیں: entry points کے لیے Grep، پھر flows trace کرنے کے لیے Read
- Wrapper modules کے ذریعے function usage trace کریں

---

# ڈومین 3: Claude Code Configuration اور Workflows (20%)

## 3.1 Hierarchy، Scope، اور Modular Organization کے ساتھ CLAUDE.md Configure کرنا

### Key knowledge:
- CLAUDE.md hierarchy: user (`~/.claude/CLAUDE.md`)، project (`.claude/CLAUDE.md` یا root `CLAUDE.md`)، اور directory-level (subdirectories میں CLAUDE.md)
- User-level settings صرف ایک user پر لاگو ہوتے ہیں اور VCS کے ذریعے share نہیں ہوتے
- External files refer کرنے کے لیے `@path` syntax (مثلاً `@./standards/coding-style.md`) تاکہ CLAUDE.md modular بنے
- Monolithic CLAUDE.md کے بجائے topic-focused rule files کے لیے `.claude/rules/` directory

### Key skills:
- Hierarchy issues diagnose کریں (نئے team member کو instructions اس لیے نہیں ملتیں کیونکہ وہ user-level میں تھیں، project-level میں نہیں)
- ہر package کے CLAUDE.md میں standards selectively include کرنے کے لیے `@path` (مثلاً `@./standards/testing.md`) استعمال کریں
- بڑے CLAUDE.md کو متعدد `.claude/rules/` files (testing.md، api-conventions.md، deployment.md) میں تقسیم کریں

## 3.2 Custom Slash Commands اور Skills بنانا اور Configure کرنا

### Key knowledge:
- `.claude/commands/` میں **Project commands** (VCS کے ذریعے shared) بمقابلہ `~/.claude/commands/` میں **user commands**
- `.claude/skills/` میں SKILL.md frontmatter: `context: fork`، `allowed-tools`، `argument-hint`
- `context: fork` skill کو isolated subagent context میں چلاتا ہے تاکہ main session pollute نہ ہو
- Personal skill variants `~/.claude/skills/` میں مختلف ناموں سے رہ سکتے ہیں

### Key skills:
- Project slash commands `.claude/commands/` میں رکھیں تاکہ پوری team انہیں حاصل کرے
- Verbose output والے skills isolate کرنے کے لیے `context: fork` استعمال کریں
- Skill کے استعمال کردہ tools محدود کرنے کے لیے `allowed-tools` استعمال کریں
- Required parameters مانگنے کے لیے `argument-hint` استعمال کریں

## 3.3 Conditional Convention Loading کے لیے Path-specific Rules استعمال کرنا

### Key knowledge:
- `.claude/rules/` files میں YAML frontmatter `paths` شامل ہو سکتا ہے تاکہ glob patterns کے مطابق rules activate ہوں
- Path-scoped rules صرف matching files edit کرتے وقت load ہوتے ہیں، context اور tokens بچتے ہیں
- Glob-based path rules directory-level CLAUDE.md سے بہتر ہو سکتے ہیں جب conventions کئی directories میں apply ہوں (مثلاً tests)

### Key skills:
- `paths: ["terraform/**/*"]` کے ساتھ `.claude/rules/` files بنائیں تاکہ صرف matching files پر load ہوں
- Glob patterns (`**/*.test.tsx`) استعمال کریں تاکہ location سے قطع نظر file type کے لحاظ سے conventions apply ہوں
- جب conventions codebase بھر میں پھیلی ہوں تو directory-level CLAUDE.md کے بجائے path-specific rules کو ترجیح دیں

## 3.4 Planning Mode بمقابلہ Direct Execution کب استعمال کریں

### Key knowledge:
- **Planning mode**: complex tasks، بڑے changes، multiple viable approaches، اور architectural decisions کے لیے
- **Direct execution**: سادہ، اچھی طرح سمجھے گئے changes (مثلاً single validation شامل کرنا)
- Planning mode changes سے پہلے codebase کی safe exploration ممکن بناتا ہے
- Explore subagent verbose discovery output isolate کرتا ہے

### Key skills:
- Architectural consequences والے tasks (microservices، 45+ files والی migrations) کے لیے planning mode استعمال کریں
- واضح stack trace اور single file والے fixes کے لیے direct execution استعمال کریں
- Multi-phase tasks میں context-window exhaustion روکنے کے لیے Explore subagent استعمال کریں
- Approaches کو combine کریں: discovery کے لیے plan، implementation کے لیے execute

## 3.5 Progressive Improvement کے لیے Iterative Refinement

### Key knowledge:
- Concrete input/output examples expectations communicate کرنے کا سب سے مؤثر طریقہ ہیں
- **Test-driven iteration**: پہلے tests لکھیں، پھر failures کی بنیاد پر iterate کریں
- “Interview” pattern: Claude clarifying questions پوچھتا ہے تاکہ non-obvious design considerations سامنے آئیں
- تمام issues ایک message میں کب دیں (interdependent) اور sequentially کب (independent)

### Key skills:
- Transformation requirements واضح کرنے کے لیے 2–3 concrete input/output examples فراہم کریں
- Implementation سے پہلے expected behavior، edge cases، اور performance requirements کے ساتھ test sets بنائیں
- Design aspects (cache invalidation، failure modes) سامنے لانے کے لیے interview pattern استعمال کریں
- Edge cases کے لیے sample inputs اور expected outputs کے ساتھ concrete test cases دیں

## 3.6 Claude Code کو CI/CD Pipelines میں Integrate کرنا

### Key knowledge:
- Automated pipelines میں non-interactive mode کے لیے `-p` (یا `--print`) flag
- CI میں structured output کے لیے `--output-format json` اور `--json-schema`
- CLAUDE.md project context (testing standards، review criteria) فراہم کرتا ہے
- **Session context isolation**: code generate کرنے والی same session اسے review کرنے میں کم مؤثر ہوتی ہے

### Key skills:
- Interactive input پر hang ہونے سے بچنے کے لیے CI میں Claude Code کو `-p` کے ساتھ چلائیں
- Structured results (مثلاً inline PR comments) کے لیے `--output-format json` + `--json-schema` استعمال کریں
- نئے commits کے بعد دوبارہ run کرتے وقت پچھلے review results شامل کریں (صرف new/unfixed issues report کریں)
- Test generation quality بہتر کرنے کے لیے CLAUDE.md میں testing standards اور available fixtures document کریں
- نئے tests generate کرتے وقت existing test files کو context میں شامل کریں تاکہ duplication نہ ہو اور style consistent رہے

---

# ڈومین 4: Prompt Engineering اور Structured Output (20%)

## 4.1 Accuracy بہتر کرنے کے لیے Explicit Criteria کے ساتھ Prompts Design کرنا

### Key knowledge:
- Explicit criteria vague instructions سے زیادہ مؤثر ہوتے ہیں (مثلاً “flag comments only when they contradict code” بمقابلہ “check comment accuracy”)
- “be more conservative” جیسی generic guidance concrete categorical criteria سے کم مؤثر ہے
- False positives developer trust پر اثر انداز ہوتے ہیں: کچھ categories میں high false-positive rates درست categories پر بھی trust کم کر دیتی ہیں

### Key skills:
- Review criteria define کریں: کیا report کرنا ہے (bugs، security) اور کیا ignore کرنا ہے (minor style)
- High false-positive rates والی categories عارضی طور پر disable کریں
- ہر level کے لیے code examples کے ساتھ explicit severity criteria define کریں

## 4.2 Output Consistency بہتر کرنے کے لیے Few-shot Prompting استعمال کرنا

### Key knowledge:
- Few-shot examples consistently formatted، actionable output پیدا کرنے کا سب سے مؤثر method ہیں
- Few-shot مبہم cases (tool selection، test coverage gaps) کو دکھا سکتا ہے
- Few-shot model کو نئے patterns پر generalize کرنے میں مدد دیتا ہے، صرف defaults دہرانے میں نہیں
- Few-shot extraction tasks میں hallucinations کم کر سکتا ہے

### Key skills:
- Ambiguous scenarios کے لیے rationale کے ساتھ 2–4 targeted examples دیں
- Output format (location، issue، severity، suggested fix) دکھانے والے examples شامل کریں
- ایسے examples دیں جو acceptable code patterns اور real issues میں فرق دکھائیں
- مختلف structures والے documents سے درست extraction کے examples دیں

## 4.3 `tool_use` اور JSON Schemas کے ساتھ Structured Output Enforce کرنا

### Key knowledge:
- `tool_use` with JSON Schemas schema-conformant output کی ضمانت دینے اور JSON syntax errors ختم کرنے کا سب سے reliable طریقہ ہے
- `tool_choice: "auto"` میں model text واپس کر سکتا ہے؛ `"any"` میں اسے لازماً tool call کرنی ہوتی ہے؛ forced selection specific tool منتخب کرتی ہے
- Strict JSON Schemas syntax errors ختم کرتی ہیں مگر semantic errors نہیں روکتیں (totals نہیں ملتے؛ values غلط fields میں)
- Schema design: required vs optional fields؛ enums کے ساتھ “other” + detail string extensibility کے لیے

### Key skills:
- JSON Schemas کے ساتھ extraction tools define کریں اور `tool_use` results سے data parse کریں
- متعدد schemas ہوں تو structured output یقینی بنانے کے لیے `tool_choice: "any"` استعمال کریں
- Specific tool call force کریں: `tool_choice: {"type": "tool", "name": "extract_metadata"}`
- Source میں information نہ ہونے کی صورت میں values fabricate ہونے سے بچانے کے لیے fields optional/nullable رکھیں
- Extensible categorization کے لیے `"unclear"` اور `"other"` جیسے enum values + detail fields استعمال کریں

## 4.4 Extraction Quality کے لیے Validation، Retries، اور Feedback Loops Implement کرنا

### Key knowledge:
- Retry-with-error-feedback: correction guide کرنے کے لیے retry prompt میں concrete validation errors شامل کریں
- اگر information source میں موجود ہی نہ ہو تو retries بے فائدہ ہوتے ہیں
- Feedback loop design: finding کو trigger کرنے والا pattern (`detected_pattern`) track کریں
- Semantic errors (totals reconcile نہیں ہوتے) بمقابلہ syntax errors (جو `tool_use` سے address ہوتے ہیں)

### Key skills:
- Original document، incorrect extraction، اور specific validation errors کے ساتھ follow-up prompts دیں
- جب retry بے فائدہ ہو (required info صرف external document میں ہو) تو اس کی شناخت کریں
- False positives analyze کرنے کے لیے findings میں `detected_pattern` fields شامل کریں
- Discrepancies detect کرنے کے لیے `calculated_total` اور `stated_total` دونوں extract کر کے self-correction design کریں

## 4.5 Efficient Batch Processing Strategies Design کرنا

### Key knowledge:
- Message Batches API: 50% savings، 24-hour تک processing window، latency SLA guarantee نہیں
- Batch processing non-blocking tasks (overnight reports، audits) کے لیے مناسب ہے اور blocking tasks (pre-merge checks) کے لیے نہیں
- Batch API ایک single request میں multi-turn tool calling support نہیں کرتا
- `custom_id` fields batch کے اندر request/response correlate کرتی ہیں

### Key skills:
- Blocking checks کے لیے synchronous API اور overnight/weekly workloads کے لیے Batch API استعمال کریں
- SLA needs کے مطابق batch submission cadence plan کریں (مثلاً 30-hour guarantee کے لیے 24-hour processing کے ساتھ 4-hour windows)
- Failed documents (identified by `custom_id`) صرف انہی کو دوبارہ submit کر کے failures handle کریں
- Large-scale processing سے پہلے sample کے ساتھ prompts iterate کریں

## 4.6 Multi-instance اور Multi-pass Review Architectures Design کرنا

### Key knowledge:
- Self-review limitations: model اپنی reasoning context ساتھ رکھتا ہے اور اپنے فیصلوں کو challenge کرنے کا امکان کم ہوتا ہے
- Independent review instances (generation context کے بغیر) subtle issues تلاش کرنے میں بہتر ہوتی ہیں
- Multi-pass review: per-file local analysis + cross-file integration pass attention dilution سے بچاتا ہے

### Key skills:
- Changes review کرنے کے لیے generation context کے بغیر second independent Claude instance استعمال کریں
- Multi-file reviews کو per-file passes + integration passes میں تقسیم کریں تاکہ cross-file dataflow analysis ہو سکے
- Self-rated confidence کے ساتھ verification passes استعمال کر کے reviews کو calibrated طریقے سے route کریں

---

# ڈومین 5: Context Management اور Reliability (15%)

## 5.1 Critical Information محفوظ رکھنے کے لیے Conversation Context Manage کرنا

### Key knowledge:
- Progressive summarization کے خطرات: numeric values، percentages، اور dates vague summaries میں بدل جاتے ہیں
- Lost-in-the-middle effect: models long inputs کے شروع اور آخر کو زیادہ reliable طریقے سے process کرتے ہیں، لیکن درمیان کے findings miss کر سکتے ہیں
- Tool outputs relevance کے مقابلے میں context میں disproportionally جمع ہو سکتے ہیں (40+ fields جب 5 درکار ہوں)
- Subsequent API requests میں full conversation history بھیجنے کی اہمیت

### Key skills:
- Transactional facts کو summarized history سے باہر ایک persistent “case facts” block میں نکالیں
- Verbose tool outputs کو relevant fields تک trim کریں
- Key findings کو aggregated data کے شروع میں explicit section headings کے ساتھ رکھیں
- Subagents سے structured outputs میں metadata (dates، sources) شامل کروائیں

## 5.2 Effective Escalation Patterns Design کرنا اور Ambiguity Resolve کرنا

### Key knowledge:
- Suitable escalation triggers: human کی explicit request، policy gaps/exceptions، پیش رفت نہ ہو پانا
- Immediate escalation (explicit request) بمقابلہ attempt-to-resolve (agent scope کے اندر)
- Sentiment analysis اور model confidence self-ratings case complexity کے unreliable proxies ہیں
- Multiple customer matches کے لیے heuristic guessing کے بجائے additional identifiers مانگنے چاہئیں

### Key skills:
- System prompt میں explicit escalation criteria few-shot examples کے ساتھ دیں
- Human کی explicit request کو بغیر اضافی investigation کے فوراً execute کریں
- جب policy کسی specific request کے لیے ambiguous یا silent ہو تو escalate کریں
- Tool results میں multiple matches ہوں تو additional identifiers مانگیں

## 5.3 Multi-agent Systems میں Error Propagation Strategies Implement کرنا

### Key knowledge:
- Structured error context (failure type، query، partial results، alternatives) coordinator کو smarter recovery دیتا ہے
- Access failures (timeouts retry decision چاہتے ہیں) اور valid empty results (no matches) میں فرق کریں
- Generic error statuses (“search unavailable”) coordinator سے valuable context چھپا دیتے ہیں
- Silent suppression یا ایک failure پر پورا workflow abort کرنا دونوں anti-patterns ہیں

### Key skills:
- Structured error context واپس کریں: failure type، کیا attempt کیا گیا، partial results، possible alternatives
- Access failures کو valid empty results سے الگ کریں
- Transient failures کے لیے subagents میں local recovery کریں؛ صرف non-recoverable errors partial results کے ساتھ propagate کریں
- Synthesis میں coverage annotate کریں: کیا اچھی طرح supported ہے اور کہاں gaps باقی ہیں

## 5.4 Large Codebases Investigate کرتے وقت Context Efficiently Manage کرنا

### Key knowledge:
- Long sessions میں context degradation: model unstable answers دینے لگتا ہے اور مخصوص classes کے بجائے “typical patterns” کا حوالہ دیتا ہے
- Scratchpad files key findings کو context boundaries کے پار محفوظ رکھتے ہیں
- Subagents کو delegate کرنے سے verbose discovery output isolate ہو جاتی ہے
- Structured state persistence crash recovery ممکن بناتی ہے

### Key skills:
- Specific questions کے لیے subagents spawn کریں جبکہ high-level coordination main agent میں رکھیں
- Key findings محفوظ رکھنے اور بعد میں refer کرنے کے لیے scratchpad files استعمال کریں
- اگلے phase کے subagents spawn کرنے سے پہلے key findings summarize کریں
- Long investigations کے دوران context usage کم کرنے کے لیے `/compact` استعمال کریں

## 5.5 Human Oversight اور Confidence Calibration کے ساتھ Workflows Design کرنا

### Key knowledge:
- Aggregate metrics (مثلاً 97% overall accuracy) specific document types یا fields پر کمزوری چھپا سکتے ہیں
- Stratified random sampling high-confidence extractions میں error rates measure کرتا ہے
- Field-level confidence calibration labeled validation sets کے ذریعے
- Automation سے پہلے document type اور field segment کے حساب سے accuracy validate کریں

### Key skills:
- New error patterns detect کرنے کے لیے stratified random sampling implement کریں
- Stable performance validate کرنے کے لیے document type اور field کے حساب سے accuracy analyze کریں
- Field-level confidence scores output کریں اور labeled data کے ذریعے review thresholds calibrate کریں
- Low-confidence یا ambiguous-source extractions human review کی طرف route کریں

## 5.6 Multi-source Synthesis میں Provenance Preserve کرنا اور Uncertainty Handle کرنا

### Key knowledge:
- Summarization کے دوران attribution کھو جاتی ہے اگر “claim → source” mappings محفوظ نہ رہیں
- Aggregation کے دوران structured mappings برقرار رہنی چاہئیں
- Conflicting statistics کو arbitrarily ایک value منتخب کرنے کے بجائے attribution کے ساتھ conflict annotate کر کے handle کریں
- Temporal differences کو contradiction سمجھنے سے بچنے کے لیے publication/collection dates شامل کریں

### Key skills:
- Subagents سے “claim → source” mappings (URL، document name، quotes) output کروائیں
- Reports کو stable findings اور disputed ones میں الگ structure کریں
- Conflicting values کو annotations کے ساتھ محفوظ رکھیں اور reconciliation کے لیے coordinator کو دیں
- Correct temporal interpretation کے لیے publication dates شامل کریں
- Content type کے مطابق render کریں: financial data tables میں، news prose میں، technical findings structured lists میں

---

# امتحانی سوالات کی مثالیں (وضاحت کے ساتھ)

## سوال 1 (Scenario: Customer Support Agent)

**صورتحال:** Data سے پتہ چلتا ہے کہ 12% cases میں agent `get_customer` کو چھوڑ دیتا ہے اور صرف customer کے نام کی بنیاد پر `lookup_order` کو call کرتا ہے، جس کے نتیجے میں غلط refunds ہوتے ہیں۔

**کونسی تبدیلی سب سے زیادہ مؤثر ہے؟**

- A) ایک programmatic precondition شامل کریں جو `lookup_order` اور `process_refund` کو اس وقت تک block کرے جب تک `get_customer` سے ID حاصل نہ ہو جائے **[درست]**
- B) System prompt کو بہتر بنائیں
- C) Few-shot examples شامل کریں
- D) ایک routing classifier implement کریں

**A کیوں:** جب اہم business logic کو tools کی ایک مخصوص ترتیب درکار ہو تو software وہ **deterministic guarantees** فراہم کرتا ہے جو prompt-based approaches (B، C) نہیں دے سکتیں۔ D availability سے متعلق ہے، tools کی ترتیب سے نہیں۔

---

## سوال 2 (Scenario: Customer Support Agent)

**صورتحال:** Order سے متعلق سوالات کے لیے agent اکثر `lookup_order` کے بجائے `get_customer` کو call کرتا ہے۔ Tool descriptions مختصر اور ایک جیسی ہیں۔

**پہلا قدم کیا ہے؟**

- A) Few-shot examples
- B) ہر tool کی description کو input formats، examples اور boundaries کے ساتھ وسعت دیں **[درست]**
- C) ایک routing layer شامل کریں
- D) Tools کو merge کر دیں

**B کیوں:** Tool descriptions ہی model کے انتخاب کا بنیادی ذریعہ ہیں۔ یہ سب سے کم محنت اور سب سے زیادہ اثر والا حل ہے۔ A بنیادی وجہ کو حل کیے بغیر tokens بڑھاتا ہے۔ C overengineering ہے۔ D میں جواز سے زیادہ محنت درکار ہے۔

---

## سوال 3 (Scenario: Customer Support Agent)

**صورتحال:** Agent صرف 55% مسائل حل کرتا ہے جبکہ ہدف 80% ہے۔ یہ سادہ cases کو escalate کر دیتا ہے اور پیچیدہ policy exceptions کو خود سے handle کرنے کی کوشش کرتا ہے۔

**آپ calibration کو کیسے بہتر بنائیں گے؟**

- A) Few-shot examples کے ساتھ واضح escalation criteria شامل کریں **[درست]**
- B) خود سے لگایا گیا confidence (1–10) اور automatic escalation
- C) Historical data پر trained ایک الگ classifier
- D) Sentiment analysis

**A کیوں:** یہ براہ راست بنیادی وجہ یعنی غیر واضح decision boundaries کو حل کرتا ہے۔ B ناقابل اعتماد ہے (model پورے اعتماد کے ساتھ غلط ہو سکتا ہے)۔ C overengineering ہے۔ D ایک مختلف مسئلہ حل کرتا ہے (mood != complexity)۔

---

## سوال 4 (Scenario: Code Generation with Claude Code)

**صورتحال:** آپ کو standard code review کے لیے ایک custom `/review` command چاہیے جو repository clone کرنے پر پوری team کو دستیاب ہو۔

**Command file کہاں بنانی چاہیے؟**

- A) Project repository میں `.claude/commands/` **[درست]**
- B) `~/.claude/commands/`
- C) Root `CLAUDE.md`
- D) `.claude/config.json`

**A کیوں:** `.claude/commands/` میں محفوظ project commands version-controlled ہوتی ہیں اور خودکار طور پر سب کو دستیاب ہوتی ہیں۔ B ذاتی commands کے لیے ہے۔ C instructions کے لیے ہے، command definitions کے لیے نہیں۔ D موجود ہی نہیں ہے۔

---

## سوال 5 (Scenario: Code Generation with Claude Code)

**صورتحال:** آپ کو ایک monolith کو microservices میں restructure کرنا ہے (درجنوں files، service-boundary کے فیصلے)۔

**آپ کو کونسی approach استعمال کرنی چاہیے؟**

- A) Planning mode: codebase کو explore کریں، dependencies کو سمجھیں، ایک approach design کریں **[درست]**
- B) مرحلہ وار direct execution
- C) پہلے سے تفصیلی instructions کے ساتھ direct execution
- D) Direct execution، اور مشکل ہونے پر planning پر switch کریں

**A کیوں:** Planning mode بڑی تبدیلیوں، متعدد ممکنہ approaches اور architectural فیصلوں کے لیے بنایا گیا ہے۔ B میں مہنگے rework کا خطرہ ہے۔ C یہ فرض کرتا ہے کہ آپ structure پہلے سے جانتے ہیں۔ D reactive ہے۔

---

## سوال 6 (Scenario: Code Generation with Claude Code)

**صورتحال:** ایک codebase کے مختلف حصوں (React، API، database) میں مختلف conventions ہیں۔ Tests code کے ساتھ ہی رکھے گئے ہیں۔ آپ چاہتے ہیں کہ conventions خودکار طور پر لاگو ہوں۔

**آپ کو کونسی approach استعمال کرنی چاہیے؟**

- A) YAML frontmatter اور glob patterns کے ساتھ `.claude/rules/` files **[درست]**
- B) سب کچھ root CLAUDE.md میں ڈال دیں
- C) `.claude/skills/` میں Skills
- D) ہر directory میں CLAUDE.md

**A کیوں:** Glob patterns (مثلاً `**/*.test.tsx`) کے ساتھ `.claude/rules/` file paths کی بنیاد پر conventions کو خودکار طور پر لاگو کرنا ممکن بناتا ہے، جو پورے codebase میں پھیلے tests کے لیے مثالی ہے۔ B model کے اندازے پر انحصار کرتا ہے۔ C manual/on-demand ہے۔ D اس وقت اچھی طرح کام نہیں کرتا جب متعلقہ files بہت سی directories میں ہوں۔

---

## سوال 7 (Scenario: Multi-agent Research System)

**صورتحال:** System “تخلیقی صنعتوں پر AI کے اثرات” پر research کرتا ہے، لیکن reports صرف visual art کا احاطہ کرتی ہیں۔ Coordinator نے موضوع کو یوں تقسیم کیا: “digital art میں AI”، “graphic design میں AI”، “photography میں AI”۔

**اس کی وجہ کیا ہے؟**

- A) Synthesis agent خلا (gaps) کا پتہ نہیں لگاتا
- B) Coordinator نے task کو بہت محدود انداز میں تقسیم کیا **[درست]**
- C) Web search agent کافی گہرائی سے search نہیں کرتا
- D) Document analysis agent غیر visual sources کو filter کر دیتا ہے

**B کیوں:** Logs سے ظاہر ہوتا ہے کہ coordinator نے “تخلیقی صنعتوں” کو صرف visual subtopics میں تقسیم کیا اور music، ادب اور film کو مکمل طور پر نظرانداز کر دیا۔ Subagents نے درست طریقے سے execute کیا؛ مسئلہ اس میں ہے جو انہیں سونپا گیا۔

---

## سوال 8 (Scenario: Multi-agent Research System)

**صورتحال:** ایک پیچیدہ موضوع پر research کے دوران web-search subagent کا timeout ہو جاتا ہے۔ آپ کو design کرنا ہے کہ error کی معلومات coordinator تک کیسے واپس پہنچائی جائیں۔

**کونسی error propagation approach ذہین recovery کو سب سے بہتر طور پر ممکن بناتی ہے؟**

- A) Coordinator کو structured error context واپس کریں: failure کی قسم، query، جزوی نتائج اور متبادل **[درست]**
- B) Subagent کے اندر exponential backoff کے ساتھ automatic retries implement کریں، پھر ایک عمومی “search unavailable” status واپس کریں
- C) Subagent کے اندر timeout کو catch کریں اور success کے طور پر marked ایک خالی result set واپس کریں
- D) Timeout exception کو ایک top-level handler تک propagate کریں جو پورا workflow ختم کر دے

**A کیوں:** Structured error context coordinator کو وہ سب کچھ دیتا ہے جو یہ فیصلہ کرنے کے لیے درکار ہے کہ ترمیم شدہ query کے ساتھ retry کیا جائے، کوئی متبادل approach آزمائی جائے، یا جزوی نتائج کے ساتھ آگے بڑھا جائے۔ B context کو ایک عمومی status کے پیچھے چھپا دیتا ہے۔ C failure کو success ظاہر کرتا ہے۔ D غیر ضروری طور پر پورا workflow روک دیتا ہے۔

---

## سوال 9 (Scenario: Multi-agent Research System)

**صورتحال:** نتائج کو merge کرتے وقت synthesis agent کو اکثر مخصوص دعووں کی تصدیق کرنی پڑتی ہے۔ فی الحال، جب تصدیق درکار ہو تو synthesis agent control واپس coordinator کو دے دیتا ہے، جو web-search agent کو call کرتا ہے اور پھر نئے نتائج کے ساتھ synthesis دوبارہ چلاتا ہے۔ اس سے ہر task میں 2–3 اضافی round trips شامل ہوتے ہیں اور latency 40% بڑھ جاتی ہے۔ آپ کے جائزے سے معلوم ہوتا ہے کہ ان میں سے 85% checks سادہ fact checks ہیں (تاریخیں، نام، اعداد و شمار)، جبکہ 15% کو گہری تحقیق درکار ہوتی ہے۔

**آپ reliability برقرار رکھتے ہوئے overhead کیسے کم کریں گے؟**

- A) Synthesis agent کو سادہ checks کے لیے ایک محدود `verify_fact` tool دیں، اور پیچیدہ تصدیق کو بدستور coordinator کے ذریعے route کریں **[درست]**
- B) تصدیق کی تمام ضروریات کو ایک batch میں جمع کریں اور آخر میں coordinator کو واپس کریں
- C) Synthesis agent کو تمام web-search tools تک مکمل رسائی دیں
- D) ہر source کے گرد اضافی context کو پیشگی cache کریں

**A کیوں:** یہ least privilege کے اصول کو لاگو کرتا ہے: synthesis agent کو 85% عام case (سادہ fact checks) کے لیے بالکل وہی ملتا ہے جو اسے چاہیے، جبکہ پیچیدہ تحقیقات کے لیے coordinator کے ذریعے والا راستہ برقرار رہتا ہے۔ B blocking dependencies پیدا کرتا ہے (synthesis کے بعد والے steps پہلے تصدیق شدہ facts پر منحصر ہو سکتے ہیں)۔ C ذمہ داریوں کی علیحدگی کو توڑتا ہے۔ D قیاسی caching پر انحصار کرتا ہے جو ضروریات کا قابل اعتماد اندازہ نہیں لگا سکتی۔

---

## سوال 10 (Scenario: Claude Code for CI)

**صورتحال:** ایک pipeline `claude "Analyze this pull request for security issues"` چلاتی ہے، لیکن interactive input کے انتظار میں رک جاتی ہے۔

**درست approach کیا ہے؟**

- A) `-p` flag استعمال کریں: `claude -p "Analyze this pull request for security issues"` **[درست]**
- B) `CLAUDE_HEADLESS=true` set کریں
- C) stdin کو `/dev/null` سے redirect کریں
- D) `--batch` استعمال کریں

**A کیوں:** `-p` (یا `--print`) Claude Code کو non-interactive mode میں چلانے کا documented طریقہ ہے۔ یہ prompt کو process کرتا ہے، stdout پر print کرتا ہے اور exit کر جاتا ہے۔ باقی options یا تو غیر موجود features ہیں یا Unix workarounds۔

---

## سوال 11 (Scenario: Claude Code for CI)

**صورتحال:** Team automated analysis کی API لاگت کم کرنا چاہتی ہے۔ Claude فی الحال real time میں دو workflows چلاتا ہے: (1) ایک blocking pre-merge check جسے developers کے PR merge کرنے سے پہلے مکمل ہونا ضروری ہے، اور (2) ایک tech-debt report جو صبح کے جائزے کے لیے رات بھر میں تیار ہوتی ہے۔ ایک manager 50% بچت کے لیے دونوں کو Message Batches API پر منتقل کرنے کی تجویز دیتا ہے۔

**آپ اس تجویز کا جائزہ کیسے لیں گے؟**

- A) Batch processing صرف tech-debt reports کے لیے استعمال کریں؛ pre-merge checks کے لیے real-time calls برقرار رکھیں **[درست]**
- B) دونوں workflows کو batch processing پر منتقل کریں اور completion کے لیے poll کریں
- C) Batch results میں ترتیب کے مسائل سے بچنے کے لیے دونوں کے لیے real-time calls برقرار رکھیں
- D) دونوں کو batch processing پر منتقل کریں، اور اگر batch میں بہت دیر لگے تو real time پر fallback رکھیں

**A کیوں:** Message Batches API سے 50% بچت ہوتی ہے، لیکن processing میں 24 گھنٹے تک لگ سکتے ہیں اور latency کی کوئی guaranteed SLA نہیں ہے۔ اس لیے یہ blocking pre-merge checks کے لیے غیر موزوں ہے جہاں developers انتظار کر رہے ہوتے ہیں، لیکن tech-debt reports جیسے رات بھر چلنے والے batch workloads کے لیے مثالی ہے۔

---

## سوال 12 (Scenario: Multi-file Code Review)

**صورتحال:** ایک pull request inventory tracking module کی 14 files میں تبدیلیاں کرتی ہے۔ تمام files کا single-pass review غیر مستقل نتائج دیتا ہے: کچھ files کے لیے تفصیلی comments لیکن دوسروں کے لیے سطحی، واضح bugs رہ جاتے ہیں، اور متضاد feedback ملتا ہے (ایک pattern کو ایک file میں مسئلہ قرار دیا جاتا ہے لیکن دوسری file میں بالکل یکساں code میں منظور کر لیا جاتا ہے)۔

**آپ review کو کیسے restructure کریں گے؟**

- A) Focused passes میں تقسیم کریں: local مسائل کے لیے ہر file کا الگ الگ تجزیہ کریں، پھر cross-file data flows کے لیے ایک الگ integration pass چلائیں **[درست]**
- B) Developers سے تقاضا کریں کہ بڑے PRs کو 3–4 files کی submissions میں تقسیم کریں
- C) تمام 14 files کو ایک ہی pass میں review کرنے کے لیے بڑی context window والے higher-tier model پر switch کریں
- D) پورے PR کے تین آزاد review passes چلائیں اور صرف وہ issues report کریں جو کم از کم دو runs میں ملیں

**A کیوں:** Focused passes براہ راست بنیادی وجہ کو حل کرتے ہیں، یعنی ایک ساتھ بہت سی files process کرنے پر attention کا بکھر جانا۔ Per-file analysis یکساں گہرائی کو یقینی بناتا ہے، اور ایک الگ integration pass cross-file مسائل پکڑتا ہے۔ B system کو بہتر کیے بغیر بوجھ developers پر ڈال دیتا ہے۔ C ایک غلط فہمی ہے: بڑا context attention کے معیار کو ٹھیک نہیں کرتا۔ D غیر مستقل detections میں اتفاق رائے کی شرط لگا کر حقیقی bugs کو دبا دیتا ہے۔

---

# Practice Test

> 4 scenarios میں 60 سوالات۔ Format اور difficulty اصل امتحان جیسی ہے۔
> 
> متبادل طور پر، آپ یہ سوالات exam جیسی HTML file میں بھی practice کر سکتے ہیں: [Practical Test (EN)](https://claude-guides.com/practice/?lang=ur#/ccar-f-practical)

## Scenario: Multi-agent Research System

---

## سوال 1 (Scenario: Multi-agent Research System)

**صورتحال:** ایک document analysis agent کو پتہ چلتا ہے کہ دو معتبر sources میں ایک اہم metric کے لیے براہ راست متضاد اعداد و شمار ہیں: ایک سرکاری رپورٹ 40% growth بتاتی ہے، جبکہ ایک industry analysis 12% بتاتا ہے۔ دونوں sources معتبر لگتے ہیں، اور یہ تضاد research کے نتائج پر نمایاں اثر ڈال سکتا ہے۔ Document analysis agent کو اس صورتحال کو سب سے مؤثر طریقے سے کیسے handle کرنا چاہیے؟

**سب سے مؤثر approach کونسی ہے؟**

- A) Credibility heuristics استعمال کر کے سب سے زیادہ ممکنہ درست عدد منتخب کریں، اسی value کے ساتھ analysis مکمل کریں، اور تضاد کا ذکر کرتے ہوئے ایک footnote شامل کریں۔
- B) دونوں اعداد کو متضاد قرار دیے بغیر analysis output میں شامل کریں، اور synthesis agent کو وسیع تر context کی بنیاد پر فیصلہ کرنے دیں کہ کونسا استعمال کرنا ہے۔
- C) Analysis روک دیں اور فوراً coordinator کو escalate کریں، اور اس سے کہیں کہ آگے بڑھنے سے پہلے فیصلہ کرے کہ کونسا source زیادہ مستند ہے۔
- D) دونوں اعداد کے ساتھ analysis مکمل کریں، source attribution کے ساتھ تضاد کو واضح طور پر annotate کریں، اور synthesis کو بھیجنے سے پہلے coordinator کو فیصلہ کرنے دیں کہ data کو کیسے reconcile کیا جائے۔ **[درست]**

**D کیوں:** یہ approach ذمہ داریوں کی علیحدگی برقرار رکھتی ہے: analysis agent بغیر رکے اپنا بنیادی کام مکمل کرتا ہے، دونوں متضاد values کو واضح attribution کے ساتھ محفوظ رکھتا ہے، اور reconciliation کو درست طور پر coordinator کے سپرد کرتا ہے، جس کے پاس وسیع تر context ہوتا ہے۔

---

## سوال 2 (Scenario: Multi-agent Research System)

**صورتحال:** Web-search اور document-analysis agents اپنے tasks مکمل کر کے نتائج coordinator کو واپس کر چکے ہیں۔ ایک مربوط research report بنانے کے لیے اگلا قدم کیا ہے؟

**سب سے مناسب اگلا قدم کونسا ہے؟**

- A) ہر agent اپنے نتائج coordinator کو bypass کرتے ہوئے براہ راست report-writing agent کو بھیجتا ہے۔
- B) Document analysis agent web-search کے نتائج مانگتا ہے اور انہیں اندرونی طور پر merge کرتا ہے۔
- C) Coordinator نتائج کے دونوں sets کو یکجا integration کے لیے synthesis agent کو بھیجتا ہے۔ **[درست]**
- D) Coordinator دونوں agents کے raw outputs کو جوڑ کر حتمی نتیجے کے طور پر واپس کرتا ہے۔

**C کیوں:** Coordinator–subagent architecture میں coordinator مرکزی integration کے لیے نتائج کے دونوں sets synthesis agent کو forward کرتا ہے، جس سے control برقرار رہتا ہے اور اعلیٰ معیار کی merging یقینی بنتی ہے۔

---

## سوال 3 (Scenario: Multi-agent Research System)

**صورتحال:** ایک document analysis subagent PDF files کو process کرتے ہوئے اکثر fail ہو جاتا ہے: کچھ files میں خراب sections ہوتے ہیں جو parsing exceptions trigger کرتے ہیں، کچھ password-protected ہوتی ہیں، اور بعض اوقات parsing library بڑی files پر hang ہو جاتی ہے۔ فی الحال کوئی بھی exception فوراً subagent کو terminate کر دیتی ہے اور coordinator کو error واپس کرتی ہے، جسے فیصلہ کرنا پڑتا ہے کہ retry کرے، skip کرے، یا پورے task کو fail کرے۔ اس کی وجہ سے معمول کی error handling میں coordinator کی ضرورت سے زیادہ شمولیت ہوتی ہے۔ کونسی architectural بہتری سب سے مؤثر ہے؟

**کونسی بہتری سب سے مؤثر ہے؟**

- A) ایک مخصوص error-handling agent بنائیں جو ایک shared queue کے ذریعے تمام failures کی نگرانی کرے اور recovery actions کا فیصلہ کرے، اور restart commands براہ راست subagents کو بھیجے۔
- B) Subagent کو configure کریں کہ وہ ہمیشہ success status کے ساتھ partial results واپس کرے اور error details کو metadata میں شامل کرے؛ coordinator تمام responses کو کامیاب سمجھتا ہے۔
- C) Coordinator سے تمام documents کو subagent کو بھیجنے سے پہلے validate کروائیں، اور ان documents کو reject کریں جو failures کا سبب بن سکتے ہیں۔
- D) Transient failures کے لیے subagent میں local recovery implement کریں اور coordinator کو صرف وہ errors escalate کریں جنہیں وہ حل نہیں کر سکتا، آزمائے گئے steps اور partial results سمیت۔ **[درست]**

**D کیوں:** Errors کو اس سب سے نچلی سطح پر handle کریں جو انہیں حل کرنے کی صلاحیت رکھتی ہو۔ Local recovery coordinator کا بوجھ کم کرتی ہے، جبکہ حقیقتاً ناقابل بحالی مسائل کو مکمل context اور partial progress کے ساتھ escalate بھی کرتی ہے۔

---

## سوال 4 (Scenario: Multi-agent Research System)

**صورتحال:** “AI impact on creative industries” پر system چلانے کے بعد آپ دیکھتے ہیں کہ ہر subagent کامیابی سے مکمل ہوتا ہے: web-search agent متعلقہ articles ڈھونڈتا ہے، document analysis agent ان کا درست خلاصہ کرتا ہے، اور synthesis agent مربوط متن تیار کرتا ہے۔ تاہم، حتمی reports صرف visual art کا احاطہ کرتی ہیں اور music، literature اور film کو مکمل طور پر نظرانداز کر دیتی ہیں۔ Coordinator logs میں آپ دیکھتے ہیں کہ اس نے topic کو تین subtasks میں تقسیم کیا: “AI in digital art”، “AI in graphic design” اور “AI in photography”۔ سب سے ممکنہ بنیادی وجہ کیا ہے؟

**سب سے ممکنہ بنیادی وجہ کیا ہے؟**

- A) Synthesis agent کے پاس coverage gaps کا پتہ لگانے کی instructions نہیں ہیں۔
- B) Document analysis agent حد سے زیادہ سخت relevance criteria کی وجہ سے non-visual sources کو filter کر دیتا ہے۔
- C) Coordinator کی task decomposition بہت محدود ہے، جو subagents کو ایسا کام سونپتی ہے جو تمام متعلقہ شعبوں کا احاطہ نہیں کرتا۔ **[درست]**
- D) Web-search agent کی queries ناکافی ہیں اور انہیں مزید sectors کا احاطہ کرنے کے لیے وسیع کیا جانا چاہیے۔

**C کیوں:** Coordinator نے ایک وسیع topic کو صرف visual-art subtasks میں تقسیم کیا، اور music، literature اور film کو مکمل طور پر چھوڑ دیا۔ چونکہ subagents نے اپنی assignments درست طور پر انجام دیں، اس لیے محدود decomposition ہی واضح بنیادی وجہ ہے۔

---

## سوال 5 (Scenario: Multi-agent Research System)

**صورتحال:** Web-search subagent مطلوبہ 5 میں سے صرف 3 source categories کے نتائج واپس کرتا ہے (competitor sites اور industry reports کامیاب رہتی ہیں، لیکن news archives اور social feeds time out ہو جاتے ہیں)۔ Document analysis subagent فراہم کردہ تمام documents کو کامیابی سے process کرتا ہے۔ Synthesis subagent کو ملے جلے معیار کے upstream inputs سے ایک summary تیار کرنی ہے۔ کونسی error-propagation strategy سب سے مؤثر ہے؟

**کونسی error-propagation strategy سب سے مؤثر ہے؟**

- A) صرف کامیاب sources استعمال کرتے ہوئے synthesis جاری رکھیں اور یہ بتائے بغیر output تیار کریں کہ کونسا data دستیاب نہیں تھا۔
- B) Synthesis subagent نامکمل data کی وجہ سے coordinator کو error واپس کرتا ہے، جس سے مکمل retry یا task failure trigger ہوتا ہے۔
- C) Synthesis subagent، synthesis شروع کرنے سے پہلے coordinator سے کہتا ہے کہ time out ہونے والے sources کو طویل timeout کے ساتھ retry کرے۔
- D) Synthesis output کو coverage annotations کے ساتھ structure کریں جو بتائیں کہ کونسے نتائج اچھی طرح ثابت شدہ ہیں اور غیر دستیاب sources کی وجہ سے کہاں gaps موجود ہیں۔ **[درست]**

**D کیوں:** Coverage annotations شفافیت کے ساتھ graceful degradation implement کرتی ہیں، مکمل شدہ کام کی قدر محفوظ رکھتی ہیں اور غیر یقینی صورتحال کو آگے propagate کرتی ہیں تاکہ confidence کے بارے میں باخبر فیصلے کیے جا سکیں۔

---

## سوال 6 (Scenario: Multi-agent Research System)

**صورتحال:** Document analysis subagent کو ایک خراب PDF file ملتی ہے جسے وہ parse نہیں کر سکتا۔ System کی error handling design کرتے وقت، اس failure کو handle کرنے کا سب سے مؤثر طریقہ کیا ہے؟

**سب سے مؤثر approach کونسی ہے؟**

- A) Coordinator agent کو context کے ساتھ error واپس کریں، تاکہ وہ فیصلہ کر سکے کہ آگے کیسے بڑھنا ہے۔ **[درست]**
- B) Workflow میں خلل سے بچنے کے لیے خراب document کو خاموشی سے skip کریں اور باقی files کو process کرنا جاری رکھیں۔
- C) Failure report کرنے سے پہلے exponential backoff کے ساتھ document کو تین بار خودکار طور پر دوبارہ parse کرنے کی کوشش کریں۔
- D) ایک exception throw کریں جو پورے research workflow کو terminate کر دے۔

**A کیوں:** Coordinator کو context کے ساتھ error واپس کرنا سب سے مؤثر approach ہے کیونکہ یہ coordinator کو باخبر فیصلہ کرنے دیتا ہے—file کو skip کرنا، کوئی متبادل parsing طریقہ آزمانا، یا user کو مطلع کرنا—جبکہ failure کی visibility بھی برقرار رہتی ہے۔

---

## سوال 7 (Scenario: Multi-agent Research System)

**صورتحال:** Production logs ایک مستقل pattern دکھاتے ہیں: “analyze the uploaded quarterly report” جیسی requests 45% وقت document analysis agent کے بجائے web-search agent کو route ہو جاتی ہیں۔ Tool definitions کا جائزہ لینے پر آپ کو پتہ چلتا ہے کہ web-search agent کے پاس `analyze_content` نامی tool ہے جس کی description “analyzes content and extracts key information” ہے، جبکہ document analysis agent کے پاس `analyze_document` نامی tool ہے جس کی description “analyzes documents and extracts key information” ہے۔ آپ کو misrouting کا مسئلہ کیسے حل کرنا چاہیے؟

**آپ کو misrouting کا مسئلہ کیسے حل کرنا چاہیے؟**

- A) ایک pre-routing classifier شامل کریں جو coordinator کے delegation کا فیصلہ کرنے سے پہلے پتہ لگائے کہ user uploaded files کا حوالہ دے رہا ہے یا web content کا۔
- B) Web-search tool کا نام بدل کر `extract_web_results` رکھیں اور اس کی description کو “processes and returns information retrieved from web search and URLs” میں update کریں۔ **[درست]**
- C) Coordinator prompt میں درست routing دکھانے والی few-shot examples شامل کریں: “User uploads a quarterly report → document analysis agent” اور “User asks about a web page → web-search agent”۔
- D) Document analysis tool کی description کو “Use for uploaded PDFs, Word docs, and spreadsheets” جیسی usage examples کے ساتھ وسیع کریں، اور web-search tool کو تبدیل نہ کریں۔

**B کیوں:** Web-search tool کا نام بدل کر `extract_web_results` رکھنا اور اس کی description کو web search اور URLs کا واضح حوالہ دینے کے لیے update کرنا، دونوں tool names اور descriptions کے درمیان semantic overlap ختم کر کے براہ راست بنیادی وجہ کو دور کرتا ہے۔ اس سے ہر tool کا مقصد غیر مبہم ہو جاتا ہے، اور coordinator قابل اعتماد طریقے سے document analysis کو web search سے الگ پہچان سکتا ہے۔

---

## سوال 8 (Scenario: Multi-agent Research System)

**صورتحال:** ایک ساتھی تجویز دیتا ہے کہ document analysis agent اپنے نتائج coordinator کو bypass کرتے ہوئے براہ راست synthesis agent کو بھیجے۔ Subagents کے درمیان تمام communication کے لیے coordinator کو مرکزی hub کے طور پر برقرار رکھنے کا بنیادی فائدہ کیا ہے؟

**Coordinator کو مرکزی hub کے طور پر برقرار رکھنے کا بنیادی فائدہ کیا ہے؟**

- A) Coordinator تمام interactions کا مشاہدہ کر سکتا ہے، errors کو یکساں طور پر handle کر سکتا ہے، اور فیصلہ کر سکتا ہے کہ ہر subagent کو کونسی معلومات ملنی چاہییں۔ **[درست]**
- B) Coordinator subagents کو بھیجی جانے والی متعدد requests کو batch کرتا ہے، جس سے کل API calls اور مجموعی latency کم ہوتی ہے۔
- C) Coordinator کے ذریعے routing خودکار retry logic ممکن بناتی ہے جسے براہ راست inter-agent calls support نہیں کر سکتیں۔
- D) Subagents الگ تھلگ memory استعمال کرتے ہیں، اور براہ راست communication کے لیے پیچیدہ serialization درکار ہوگی جو صرف coordinator ہی انجام دے سکتا ہے۔

**A کیوں:** Coordinator pattern تمام interactions کی مرکزی visibility، پورے system میں یکساں error handling، اور اس بات پر باریک بینی سے control فراہم کرتا ہے کہ ہر subagent کو کونسی معلومات ملیں—یہی star-shaped communication topology کے بنیادی فوائد ہیں۔

---

## سوال 9 (Scenario: Multi-agent Research System)

**صورتحال:** ایک پیچیدہ topic پر research کرتے ہوئے web-search subagent time out ہو جاتا ہے۔ آپ کو design کرنا ہے کہ اس failure کے بارے میں معلومات coordinator کو کیسے واپس کی جائیں۔ کونسی error-propagation approach ذہین recovery کو بہترین طور پر ممکن بناتی ہے؟

**کونسی error-propagation approach ذہین recovery کو بہترین طور پر ممکن بناتی ہے؟**

- A) Coordinator کو structured error context واپس کریں جس میں failure type، execute کی گئی query، کوئی بھی partial results، اور ممکنہ متبادل approaches شامل ہوں۔ **[درست]**
- B) Subagent کے اندر timeout کو catch کریں اور کامیاب قرار دیا گیا ایک خالی result set واپس کریں۔
- C) Subagent کے اندر خودکار exponential-backoff retries implement کریں، اور retries ختم ہونے کے بعد ہی ایک عمومی “search unavailable” status واپس کریں۔
- D) Timeout exception کو براہ راست top-level handler تک propagate کریں، جس سے پورا research workflow terminate ہو جائے۔

**A کیوں:** Structured error context واپس کرنا—جس میں failure type، execute کی گئی query، partial results اور متبادل approaches شامل ہوں—coordinator کو ذہین recovery فیصلوں کے لیے درکار سب کچھ دیتا ہے (مثلاً تبدیل شدہ query کے ساتھ retry کرنا یا partial results کے ساتھ جاری رکھنا)۔ یہ coordination کی سطح پر باخبر فیصلہ سازی کے لیے زیادہ سے زیادہ context محفوظ رکھتا ہے۔

---

## سوال 10 (Scenario: Multi-agent Research System)

**صورتحال:** اپنے system design میں آپ نے document analysis agent کو ایک general-purpose tool `fetch_url` تک رسائی دی تاکہ وہ URL کے ذریعے documents download کر سکے۔ Production logs دکھاتے ہیں کہ یہ agent اب اکثر ad hoc web search کرنے کے لیے search engine results pages download کرتا ہے—ایسا رویہ جسے web-search agent کے ذریعے route ہونا چاہیے—جس سے غیر مستقل نتائج پیدا ہوتے ہیں۔ کونسا fix سب سے مؤثر ہے؟

**کونسا fix سب سے مؤثر ہے؟**

- A) `fetch_url` کو ایک `load_document` tool سے replace کریں جو validate کرے کہ URLs document formats کی طرف اشارہ کرتے ہیں۔ **[درست]**
- B) Document analysis agent سے `fetch_url` ہٹا دیں اور تمام URL fetching کو coordinator کے ذریعے web-search agent کی طرف route کریں۔
- C) ایسی filtering implement کریں جو معروف search engine domains پر `fetch_url` calls کو block کرے جبکہ دیگر URLs کی اجازت دے۔
- D) Document analysis agent کے prompt میں instructions شامل کریں کہ `fetch_url` صرف document URLs download کرنے کے لیے استعمال ہونا چاہیے، search کے لیے نہیں۔

**A کیوں:** General-purpose tool کو ایک document-specific tool سے replace کرنا جو URLs کو document formats کے مقابل validate کرے، interface کی سطح پر صلاحیت کو محدود کر کے بنیادی وجہ کو دور کرتا ہے۔ یہ least privilege کے اصول کی پیروی کرتا ہے، اور ناپسندیدہ search رویے کو محض حوصلہ شکنی کے بجائے ناممکن بنا دیتا ہے۔

---

## سوال 11 (Scenario: Multi-agent Research System)

**صورتحال:** ایک وسیع topic پر research کرتے ہوئے آپ دیکھتے ہیں کہ web-search agent اور document analysis agent ایک ہی subtopics کی تحقیق کرتے ہیں، جس سے ان کے outputs میں کافی duplication پیدا ہوتی ہے۔ Token usage تقریباً دوگنا ہو جاتا ہے جبکہ research کی وسعت یا گہرائی میں متناسب اضافہ نہیں ہوتا۔ اس مسئلے سے نمٹنے کا سب سے مؤثر طریقہ کیا ہے؟

**اس مسئلے سے نمٹنے کا سب سے مؤثر طریقہ کیا ہے؟**

- A) دونوں agents کو parallel میں مکمل ہونے دیں، پھر coordinator synthesis agent کو بھیجنے سے پہلے overlapping نتائج کو deduplicate کرے۔
- B) Coordinator delegate کرنے سے پہلے research space کو واضح طور پر تقسیم کرتا ہے، اور ہر agent کو الگ subtopics یا source types سونپتا ہے۔ **[درست]**
- C) ایک shared-state mechanism implement کریں جس میں agents اپنا موجودہ focus area log کریں تاکہ دوسرے agents execution کے دوران dynamically duplication سے بچ سکیں۔
- D) Sequential execution پر switch کریں جس میں document analysis صرف web search مکمل ہونے کے بعد چلے، اور duplication سے بچنے کے لیے web-search نتائج کو context کے طور پر استعمال کرے۔

**B کیوں:** Coordinator کا delegate کرنے سے پہلے research space کو واضح طور پر تقسیم کرنا سب سے مؤثر ہے کیونکہ یہ کوئی بھی کام شروع ہونے سے پہلے بنیادی وجہ—task کی غیر واضح حدود—کو حل کرتا ہے۔ یہ parallelism برقرار رکھتے ہوئے دہری محنت اور ضائع ہونے والے tokens کو روکتا ہے۔

---

## سوال 12 (Scenario: Multi-agent Research System)

**صورتحال:** Research کے دوران web-search subagent تین source categories کو query کرتا ہے جن کے نتائج مختلف ہوتے ہیں: academic databases 15 متعلقہ papers واپس کرتے ہیں، industry reports “0 results” واپس کرتی ہیں، اور patent databases “Connection timeout” واپس کرتے ہیں۔ Coordinator کو error propagation design کرتے وقت، کونسی approach بہترین recovery فیصلے ممکن بناتی ہے؟

**کونسی approach بہترین recovery فیصلے ممکن بناتی ہے؟**

- A) نتائج کو ایک واحد success-percentage metric میں جمع کریں (مثلاً “67% source coverage”) اور تفصیلی logs طلب کرنے پر دستیاب ہوں۔
- B) “timeout” اور “0 results” دونوں کو ایسی failures کے طور پر report کریں جن کے لیے coordinator کی مداخلت درکار ہے۔
- C) Transient failures کو اندرونی طور پر retry کریں اور صرف مستقل errors report کریں۔
- D) Access failures (timeout)، جن کے لیے retry کا فیصلہ درکار ہے، کو درست خالی نتائج (“0 results”) سے الگ کریں جو کامیاب queries کی نمائندگی کرتے ہیں۔ **[درست]**

**D کیوں:** Timeout (access failure) اور “0 results” (درست خالی نتیجہ) معنوی طور پر مختلف نتائج ہیں جن کے لیے مختلف ردعمل درکار ہیں۔ ان میں فرق کرنے سے coordinator patent database کو retry کر سکتا ہے جبکہ industry reports کے “0 results” کو ایک درست اور معلوماتی finding کے طور پر قبول کر سکتا ہے۔

---

## سوال 13 (Scenario: Multi-agent Research System)

**صورتحال:** Production monitoring synthesis کے غیر مستقل معیار کو ظاہر کرتی ہے۔ جب aggregated نتائج ~75K tokens کے ہوتے ہیں، تو synthesis agent پہلے 15K tokens (web-search headlines/snippets) اور آخری 10K tokens (document analysis conclusions) سے معلومات قابل اعتماد طور پر cite کرتا ہے، لیکن درمیانی 50K tokens میں موجود اہم findings کو اکثر نظرانداز کر دیتا ہے—حتیٰ کہ جب وہ research question کا براہ راست جواب دیتی ہوں۔ آپ کو aggregated input کو کیسے دوبارہ structure کرنا چاہیے؟

**آپ کو aggregated input کو کیسے دوبارہ structure کرنا چاہیے؟**

- A) Aggregation سے پہلے تمام subagent outputs کا خلاصہ 20K tokens سے کم میں کریں تاکہ content model کی قابل اعتماد processing range کے اندر رہے۔
- B) Subagent نتائج کو synthesis agent تک بتدریج stream کریں، پہلے web-search نتائج کو مکمل طور پر process کریں، پھر document analysis نتائج شامل کریں۔
- C) Aggregated input کے شروع میں key-findings summary رکھیں اور آسان navigation کے لیے تفصیلی نتائج کو واضح section headings کے ساتھ منظم کریں۔ **[درست]**
- D) ایسی rotation implement کریں جو research tasks میں باری باری بدلے کہ کس subagent کے نتائج پہلے آئیں، تاکہ وقت کے ساتھ دونوں sources کو سب سے اوپر کی پوزیشن برابر ملے۔

**C کیوں:** شروع میں key-findings summary رکھنا primacy effects سے فائدہ اٹھاتا ہے تاکہ اہم معلومات سب سے زیادہ قابل اعتماد طور پر process ہونے والی پوزیشن میں ہوں۔ پورے input میں واضح section headings شامل کرنے سے model کو input کے درمیانی حصے کے content تک navigate کرنے اور اس پر توجہ دینے میں مدد ملتی ہے، جو براہ راست “lost in the middle” مظہر کو کم کرتا ہے۔

---

## سوال 14 (Scenario: Multi-agent Research System)

**صورتحال:** Testing میں web-search agent (page content سمیت 85K tokens) اور document analysis agent (chains of thought سمیت 70K tokens) کا مشترکہ output کل 155K tokens بنتا ہے، لیکن synthesis agent 50K tokens سے کم inputs کے ساتھ بہترین کارکردگی دکھاتا ہے۔ کونسا حل سب سے مؤثر ہے؟

**کونسا حل سب سے مؤثر ہے؟**

- A) Upstream agents میں تبدیلی کریں تاکہ وہ طویل content اور reasoning کے بجائے structured data (key facts، quotes، relevance scores) واپس کریں۔ **[درست]**
- B) ایک درمیانی summarization agent شامل کریں جو findings کو synthesis کو بھیجنے سے پہلے مختصر کرے۔
- C) Synthesis agent سے findings کو ترتیب وار batches میں process کروائیں، اور calls کے درمیان state برقرار رکھیں۔
- D) Findings کو ایک vector database میں store کریں اور synthesis agent کو اپنے کام کے دوران query کرنے کے لیے search tools دیں۔

**A کیوں:** Upstream agents میں تبدیلی کر کے structured data واپس کروانا، ضروری معلومات کو محفوظ رکھتے ہوئے source پر ہی token volume کم کر کے بنیادی وجہ کو دور کرتا ہے۔ یہ بھاری page content اور reasoning traces بھیجنے سے بچاتا ہے جو synthesis step کو بہتر بنائے بغیر tokens بڑھاتے ہیں۔

---

## سوال 15 (Scenario: Multi-agent Research System)

**صورتحال:** Testing میں آپ دیکھتے ہیں کہ synthesis agent کو نتائج merge کرتے ہوئے اکثر مخصوص دعووں کی تصدیق کرنی پڑتی ہے۔ فی الحال جب تصدیق درکار ہو تو synthesis agent control واپس coordinator کو دیتا ہے، جو web-search agent کو call کرتا ہے اور پھر نتائج کے ساتھ synthesis کو دوبارہ invoke کرتا ہے۔ اس سے ہر task میں 2–3 اضافی loops شامل ہوتے ہیں اور latency 40% بڑھ جاتی ہے۔ آپ کے جائزے سے پتہ چلتا ہے کہ ان میں سے 85% تصدیقیں سادہ fact checks (تاریخیں، نام، stats) ہیں اور 15% کے لیے گہری research درکار ہے۔ کونسی approach system کی reliability برقرار رکھتے ہوئے overhead کو سب سے مؤثر طریقے سے کم کرتی ہے؟

**سب سے مؤثر approach کونسی ہے؟**

- A) Synthesis agent کو تمام web-search tools تک رسائی دیں تاکہ وہ coordinator loops کے بغیر کسی بھی تصدیقی ضرورت کو براہ راست handle کر سکے۔
- B) Synthesis agent سے تمام تصدیقی ضروریات جمع کروائیں اور آخر میں انہیں ایک batch کی صورت میں coordinator کو واپس کروائیں، جو پھر انہیں ایک ساتھ web-search agent کو بھیجے۔
- C) Web-search agent سے ابتدائی research کے دوران ہر source کے گرد اضافی context کو پیشگی cache کروائیں، اس توقع میں کہ synthesis کو تصدیق کی ضرورت ہوگی۔
- D) Synthesis agent کو سادہ checks کے لیے ایک محدود دائرہ کار والا `verify_fact` tool دیں، جبکہ پیچیدہ تصدیقوں کو coordinator کے ذریعے web-search agent کی طرف route کریں۔ **[درست]**

**D کیوں:** ایک محدود دائرہ کار والا fact-verification tool synthesis agent کو 85% سادہ checks براہ راست handle کرنے دیتا ہے، جس سے زیادہ تر loops ختم ہو جاتے ہیں، جبکہ 15% پیچیدہ تصدیقوں کے لیے coordinator delegation کا راستہ برقرار رہتا ہے۔ یہ least privilege کا اطلاق کرتے ہوئے latency کو نمایاں طور پر کم کرتا ہے۔

---

## Scenario: Claude Code for Continuous Integration

---

## سوال 16 (Scenario: Claude Code for Continuous Integration)

**صورتحال:** آپ کی CI pipeline، code review کے لیے project context فراہم کرنے کی خاطر CLAUDE.md استعمال کرتے ہوئے Claude Code CLI (`--print` mode میں) چلاتی ہے، اور developers عموماً reviews کو ٹھوس اور مفید پاتے ہیں۔ تاہم وہ بتاتے ہیں کہ findings کو workflow میں شامل کرنا مشکل ہے — Claude بیانیہ paragraphs output کرتا ہے جنہیں دستی طور پر PR comments میں copy کرنا پڑتا ہے۔ ٹیم چاہتی ہے کہ ہر finding خودکار طور پر code میں متعلقہ جگہ پر ایک الگ inline PR comment کے طور پر post ہو، جس کے لیے file path، line number، severity level اور تجویز کردہ fix کے ساتھ structured data درکار ہے۔ کون سی approach سب سے مؤثر ہے؟

**سب سے مؤثر approach کونسی ہے؟**

- A) CLAUDE.md میں “Output Format for Review” section شامل کریں جس میں structured findings کی مثالیں ہوں تاکہ Claude project context سے متوقع format سیکھ لے۔
- B) Structured findings کو enforce کرنے کے لیے CLI flags `--output-format json` اور `--json-schema` استعمال کریں، پھر output کو parse کر کے GitHub API کے ذریعے inline comments post کریں۔ **[درست]**
- C) Review prompt میں واضح formatting instructions شامل کریں جن کے تحت ہر finding کو `[FILE:path] [LINE:n] [SEVERITY:level] ...` جیسے parseable template کی پیروی کرنی ہو۔
- D) بیانیہ review format برقرار رکھیں لیکن ایک summarization step شامل کریں جو Claude کو استعمال کر کے findings کا structured JSON summary تیار کرے۔

**B کیوں:** `--output-format json` کو `--json-schema` کے ساتھ استعمال کرنا CLI level پر structured output enforce کرتا ہے، اور مطلوبہ fields (file path، line number، severity، تجویز کردہ fix) کے ساتھ درست ساخت والے JSON کی ضمانت دیتا ہے جسے قابل اعتماد طریقے سے parse کر کے GitHub API کے ذریعے inline PR comments کے طور پر post کیا جا سکتا ہے۔ یہ CLI کی ان built-in صلاحیتوں سے فائدہ اٹھاتا ہے جو خاص طور پر structured output کے لیے بنائی گئی ہیں۔

---

## سوال 17 (Scenario: Claude Code for Continuous Integration)

**صورتحال:** آپ کی ٹیم code suggestions بنانے کے لیے Claude Code استعمال کرتی ہے، لیکن آپ ایک pattern نوٹ کرتے ہیں: غیر واضح مسائل — performance optimizations جو edge cases کو توڑ دیتی ہیں، cleanups جو غیر متوقع طور پر behavior بدل دیتی ہیں — صرف اس وقت پکڑے جاتے ہیں جب ٹیم کا کوئی دوسرا رکن PR review کرتا ہے۔ Generation کے دوران Claude کی reasoning دکھاتی ہے کہ اس نے ان cases پر غور کیا تھا لیکن یہ نتیجہ نکالا کہ اس کی approach درست تھی۔ کون سی approach اس self-check limitation کی بنیادی وجہ کو براہ راست حل کرتی ہے؟

**کون سی approach بنیادی وجہ کو براہ راست حل کرتی ہے؟**

- A) تبدیلیوں کو review کرنے کے لیے Claude Code کا ایک دوسرا آزاد instance چلائیں جس کی generator کی reasoning تک رسائی نہ ہو۔ **[درست]**
- B) Generation stage کے لیے extended thinking mode فعال کریں تاکہ suggestions تیار کرنے سے پہلے زیادہ گہرا غور و فکر ہو سکے۔
- C) Generation prompt میں واضح self-review instructions شامل کریں جن میں Claude سے کہا جائے کہ output کو حتمی شکل دینے سے پہلے اپنی suggestions پر تنقید کرے۔
- D) Prompt context میں مکمل test files اور documentation شامل کریں تاکہ Claude generation کے دوران متوقع behavior کو بہتر طور پر سمجھ سکے۔

**A کیوں:** Generator کی reasoning تک رسائی کے بغیر Claude Code کا دوسرا آزاد instance confirmation bias سے بچ کر بنیادی وجہ کو براہ راست حل کرتا ہے۔ یہ “fresh eyes” نقطہ نظر انسانی peer review کی عکاسی کرتا ہے، جہاں دوسرا reviewer وہ مسائل پکڑ لیتا ہے جنہیں مصنف نے اپنی دلیلوں سے درست ٹھہرا لیا تھا۔

---

## سوال 18 (Scenario: Claude Code for Continuous Integration)

**صورتحال:** آپ کا code review component iterative ہے: Claude تبدیل شدہ file کا تجزیہ کرتا ہے، پھر حتمی feedback دینے سے پہلے context سمجھنے کے لیے tool calls کے ذریعے متعلقہ files (imports، base classes، tests) طلب کر سکتا ہے۔ آپ کی application ایک tool define کرتی ہے جس کے ذریعے Claude file contents طلب کر سکتا ہے؛ Claude tool کو call کرتا ہے، نتائج حاصل کرتا ہے، اور تجزیہ جاری رکھتا ہے۔ آپ API cost کم کرنے کے لیے batch processing کا جائزہ لے رہے ہیں۔ اس workflow کے لیے batch processing پر غور کرتے وقت بنیادی technical limitation کیا ہے؟

**بنیادی technical limitation کیا ہے؟**

- A) Batch processing میں outputs کو واپس input requests سے map کرنے کے لیے correlation IDs شامل نہیں ہوتے۔
- B) Asynchronous model درخواست کے درمیان tools execute کر کے نتائج واپس نہیں کر سکتا تاکہ Claude تجزیہ جاری رکھ سکے۔ **[درست]**
- C) Batch API request parameters میں tool definitions کو support نہیں کرتی۔
- D) Batch processing کی 24 گھنٹے تک کی latency pull request feedback کے لیے بہت سست ہے، اگرچہ بصورت دیگر workflow کام کرے گا۔

**B کیوں:** “fire-and-forget” asynchronous Batch API model میں ایسا کوئی mechanism نہیں جو request کے دوران tool call کو روکے، tool execute کرے، اور نتائج واپس کرے تاکہ Claude تجزیہ جاری رکھ سکے۔ یہ بنیادی طور پر ان iterative tool-calling workflows سے مطابقت نہیں رکھتا جن میں ایک ہی منطقی interaction کے اندر tool request/response کے متعدد rounds درکار ہوتے ہیں۔

---

## سوال 19 (Scenario: Claude Code for Continuous Integration)

**صورتحال:** آپ کا CI/CD system Claude پر مبنی تین analyses چلاتا ہے: (1) ہر PR پر تیز style checks جو مکمل ہونے تک merging کو block کرتے ہیں، (2) پورے codebase کے جامع ہفتہ وار security audits، اور (3) حال ہی میں تبدیل شدہ modules کے لیے رات کو test-case generation۔ Message Batches API میں 50% بچت ملتی ہے لیکن processing میں 24 گھنٹے تک لگ سکتے ہیں۔ آپ قابل قبول developer experience برقرار رکھتے ہوئے API cost کو optimize کرنا چاہتے ہیں۔ کون سا combination ہر task کو درست طور پر API approach سے match کرتا ہے؟

**کون سا combination درست ہے؟**

- A) 50% بچت زیادہ سے زیادہ حاصل کرنے کے لیے تینوں tasks کے لیے Message Batches API استعمال کریں، اور pipeline کو batch completion کے لیے poll کرنے کے لیے configure کریں۔
- B) PR style checks کے لیے synchronous calls استعمال کریں؛ ہفتہ وار security audits اور رات کی test generation کے لیے Message Batches API استعمال کریں۔ **[درست]**
- C) یکساں response times کے لیے تینوں tasks کے لیے synchronous calls استعمال کریں، اور workloads میں costs کم کرنے کے لیے prompt caching پر انحصار کریں۔
- D) PR style checks اور رات کی test generation کے لیے synchronous calls استعمال کریں؛ Message Batches API صرف ہفتہ وار security audits کے لیے استعمال کریں۔

**B کیوں:** PR style checks developers کو روکے رکھتے ہیں اور synchronous calls کے ذریعے فوری responses درکار ہوتے ہیں، جبکہ ہفتہ وار security audits اور رات کی test generation لچکدار deadlines والے scheduled tasks ہیں جو 24 گھنٹے تک کی batch window برداشت کر سکتے ہیں — یوں دونوں پر 50% بچت حاصل ہوتی ہے۔

---

## سوال 20 (Scenario: Claude Code for Continuous Integration)

**صورتحال:** آپ کے automated reviews حقیقی مسائل ڈھونڈتے ہیں، لیکن developers بتاتے ہیں کہ feedback قابل عمل نہیں ہے۔ Findings میں “complex ticket routing logic” یا “potential null pointer” جیسے جملے ہوتے ہیں جن میں یہ واضح نہیں ہوتا کہ بالکل کیا تبدیل کرنا ہے۔ جب آپ “always include concrete fix suggestions” جیسی تفصیلی instructions شامل کرتے ہیں، تب بھی model غیر یکساں output دیتا ہے — کبھی تفصیلی، کبھی مبہم۔ کون سی prompting technique سب سے زیادہ قابل اعتماد طریقے سے مسلسل قابل عمل feedback پیدا کرتی ہے؟

**سب سے قابل اعتماد prompting technique کونسی ہے؟**

- A) Feedback format کے ہر حصے (location، issue، severity، تجویز کردہ fix) کے لیے مزید واضح requirements کے ساتھ instructions کو مزید بہتر بنائیں۔
- B) Context window کو وسیع کریں تاکہ اس میں ارد گرد کا مزید codebase شامل ہو اور model کے پاس ٹھوس fixes تجویز کرنے کے لیے کافی معلومات ہوں۔
- C) دو مرحلوں والی approach نافذ کریں جس میں ایک prompt مسائل کی نشاندہی کرے اور دوسرا fixes تیار کرے، تاکہ specialization ممکن ہو۔
- D) 3–4 few-shot examples شامل کریں جو بالکل مطلوبہ format دکھائیں: نشاندہی شدہ مسئلہ، code میں location، ٹھوس fix suggestion۔ **[درست]**

**D کیوں:** جب صرف instructions سے مختلف نتائج آئیں تو یکساں output format حاصل کرنے کے لیے few-shot examples سب سے مؤثر technique ہیں۔ بالکل مطلوبہ ڈھانچہ (issue، location، ٹھوس fix) دکھانے والی 3–4 مثالیں فراہم کرنا model کو پیروی کے لیے ایک ٹھوس pattern دیتا ہے، جو تجریدی instructions سے زیادہ قابل اعتماد ہے۔

---

## سوال 21 (Scenario: Claude Code for Continuous Integration)

**صورتحال:** آپ کی CI pipeline میں Claude پر مبنی دو code review modes شامل ہیں: ایک pre-merge-commit hook جو مکمل ہونے تک PR merge کو block کرتا ہے، اور ایک “deep analysis” جو رات بھر چلتا ہے، batch completion کے لیے poll کرتا ہے، اور PR پر تفصیلی suggestions post کرتا ہے۔ آپ Message Batches API استعمال کر کے API cost کم کرنا چاہتے ہیں، جو 50% بچت دیتی ہے لیکن polling درکار ہوتی ہے اور 24 گھنٹے تک لگ سکتے ہیں۔ کون سا mode batch processing استعمال کرے؟

**کون سا mode batch processing استعمال کرے؟**

- A) صرف pre-merge-commit hook۔
- B) صرف deep analysis۔ **[درست]**
- C) دونوں modes۔
- D) کوئی بھی mode نہیں۔

**B کیوں:** Deep analysis، batch processing کے لیے ایک مثالی امیدوار ہے کیونکہ یہ پہلے ہی رات بھر چلتا ہے، تاخیر برداشت کرتا ہے، اور نتائج شائع کرنے سے پہلے polling model استعمال کرتا ہے — جو Message Batches API کے asynchronous، polling پر مبنی architecture سے مطابقت رکھتا ہے اور ساتھ ہی 50% بچت بھی حاصل ہوتی ہے۔

---

## سوال 22 (Scenario: Claude Code for Continuous Integration)

**صورتحال:** آپ کا automated review comments اور docstrings کا تجزیہ کرتا ہے۔ موجودہ prompt Claude کو ہدایت دیتا ہے کہ “check that comments are accurate and up to date.” Findings اکثر قابل قبول patterns (TODO markers، سادہ وضاحتیں) کو flag کرتی ہیں جبکہ ایسے comments چھوٹ جاتے ہیں جو اس behavior کو بیان کرتے ہیں جو code اب implement نہیں کرتا۔ کون سی تبدیلی اس غیر یکساں تجزیے کی بنیادی وجہ کو حل کرتی ہے؟

**کون سی تبدیلی بنیادی وجہ کو حل کرتی ہے؟**

- A) `git blame` data شامل کریں تاکہ Claude ان comments کی نشاندہی کر سکے جو حالیہ code تبدیلیوں سے پہلے کے ہیں۔
- B) گمراہ کن comments کی few-shot examples شامل کریں تاکہ model کو codebase میں ملتے جلتے patterns پہچاننے میں مدد ملے۔
- C) شور کم کرنے کے لیے تجزیے سے پہلے TODO، FIXME اور وضاحتی comment patterns کو filter کریں۔
- D) واضح criteria متعین کریں: comments کو صرف اس وقت flag کریں جب ان کا دعویٰ کردہ behavior، code کے اصل behavior سے متصادم ہو۔ **[درست]**

**D کیوں:** واضح criteria — comments کو صرف اس وقت flag کرنا جب دعویٰ کردہ behavior اصل code behavior سے متصادم ہو — ایک مبہم instruction کو اس بات کی درست تعریف سے بدل کر بنیادی وجہ کو براہ راست حل کرتا ہے کہ مسئلہ کیا ہے۔ اس سے قابل قبول patterns پر false positives اور واقعی گمراہ کن comments کے چھوٹ جانے، دونوں میں کمی آتی ہے۔

---

## سوال 23 (Scenario: Claude Code for Continuous Integration)

**صورتحال:** آپ کا automated code review system غیر یکساں severity ratings دکھاتا ہے — null pointer risks جیسے ملتے جلتے مسائل کو کچھ PRs میں “critical” اور دوسروں میں صرف “medium” درجہ دیا جاتا ہے۔ Developer surveys بڑھتی ہوئی بے اعتمادی ظاہر کرتے ہیں — بہت سے developers findings کو پڑھے بغیر رد کرنے لگے ہیں کیونکہ “half are wrong.” زیادہ false-positive والی categories درست categories پر اعتماد کو بھی ختم کر رہی ہیں۔ کون سی approach system کو بہتر بناتے ہوئے developers کا اعتماد بہترین طریقے سے بحال کرتی ہے؟

**کون سی approach developers کا اعتماد بہترین طریقے سے بحال کرتی ہے؟**

- A) زیادہ false-positive والی categories (style، naming، documentation) کو عارضی طور پر غیر فعال کریں اور prompts بہتر بناتے وقت صرف زیادہ precision والی categories برقرار رکھیں۔ **[درست]**
- B) تمام categories فعال رکھیں لیکن ہر finding کے ساتھ confidence scores دکھائیں تاکہ developers فیصلہ کر سکیں کہ کس کی تحقیق کرنی ہے۔
- C) تمام categories فعال رکھیں اور اگلے چند ہفتوں میں ہر category کی درستگی بہتر بنانے کے لیے few-shot examples شامل کریں۔
- D) مجموعی false-positive rate کم کرنے کے لیے تمام categories میں یکساں طور پر سختی کم کریں۔

**A کیوں:** زیادہ false-positive والی categories کو عارضی طور پر غیر فعال کرنا ان شور والی findings کو ہٹا کر اعتماد کے زوال کو فوراً روک دیتا ہے جن کی وجہ سے developers ہر چیز رد کر دیتے ہیں، جبکہ security اور correctness جیسی زیادہ precision والی categories کی افادیت برقرار رہتی ہے۔ یہ مسئلہ والی categories کو دوبارہ فعال کرنے سے پہلے ان کے prompts بہتر بنانے کی گنجائش بھی پیدا کرتا ہے۔

---

## سوال 24 (Scenario: Claude Code for Continuous Integration)

**صورتحال:** آپ کا automated review ہر PR کے لیے test-case suggestions تیار کرتا ہے۔ Course completion tracking شامل کرنے والے ایک PR کو review کرتے ہوئے Claude 10 test cases تجویز کرتا ہے، لیکن developer feedback سے پتہ چلتا ہے کہ ان میں سے 6 ایسے scenarios کو دہراتے ہیں جو موجودہ test suite پہلے ہی cover کرتا ہے۔ کون سی تبدیلی دہرائی گئی suggestions کو سب سے مؤثر طریقے سے کم کرتی ہے؟

**سب سے مؤثر تبدیلی کونسی ہے؟**

- A) موجودہ test file کو context میں شامل کریں تاکہ Claude طے کر سکے کہ کون سے scenarios پہلے سے cover ہیں۔ **[درست]**
- B) مطلوبہ suggestions کی تعداد 10 سے کم کر کے 5 کر دیں، یہ فرض کرتے ہوئے کہ Claude سب سے قیمتی cases کو پہلے ترجیح دیتا ہے۔
- C) ایسی instructions شامل کریں جو Claude کو success paths کے بجائے صرف edge cases اور error conditions پر توجہ دینے کی ہدایت کریں۔
- D) Post-processing نافذ کریں جو keyword overlap کے ذریعے ان suggestions کو filter کرے جن کی descriptions موجودہ test names سے ملتی ہوں۔

**A کیوں:** موجودہ test file شامل کرنا duplication کی بنیادی وجہ کو حل کرتا ہے: Claude پہلے سے cover شدہ scenarios تجویز کرنے سے صرف اسی صورت بچ سکتا ہے جب اسے معلوم ہو کہ کون سے tests پہلے سے موجود ہیں۔ اس سے Claude کو واقعی نئے اور قیمتی tests تجویز کرنے کے لیے درکار معلومات مل جاتی ہیں۔

---

## سوال 25 (Scenario: Claude Code for Continuous Integration)

**صورتحال:** ابتدائی automated review کی جانب سے 12 findings کی نشاندہی کے بعد، ایک developer مسائل حل کرنے کے لیے نئے commits push کرتا ہے۔ Review دوبارہ چلانے پر 8 findings آتی ہیں، لیکن developers بتاتے ہیں کہ ان میں سے 5 ایسے code پر پچھلے comments کو دہراتی ہیں جو نئے commits میں پہلے ہی ٹھیک ہو چکا ہے۔ جامعیت برقرار رکھتے ہوئے اس غیر ضروری feedback کو ختم کرنے کا سب سے مؤثر طریقہ کیا ہے؟

**غیر ضروری feedback ختم کرنے کا سب سے مؤثر طریقہ کیا ہے؟**

- A) Review صرف اس وقت چلائیں جب PR بنایا جائے اور حتمی pre-merge حالت میں ہو، درمیانی commits کو چھوڑ دیں۔
- B) ایک post-processing filter شامل کریں جو comments post کرنے سے پہلے ان findings کو ہٹا دے جو file paths اور issue descriptions کی بنیاد پر پچھلی findings سے ملتی ہوں۔
- C) Review کا دائرہ صرف حالیہ ترین push میں تبدیل شدہ files تک محدود کریں، پہلے کے commits کی files کو خارج کر دیں۔
- D) پچھلی review findings کو context میں شامل کریں اور Claude کو ہدایت دیں کہ صرف نئے یا اب تک حل نہ ہونے والے مسائل رپورٹ کرے۔ **[درست]**

**D کیوں:** پچھلی review findings کو context میں شامل کرنا Claude کو نئے مسائل اور حالیہ commits میں پہلے ہی حل شدہ مسائل میں فرق کرنے دیتا ہے۔ یہ review کی جامعیت برقرار رکھتا ہے اور ساتھ ہی Claude کی reasoning کو استعمال کر کے ٹھیک شدہ code پر غیر ضروری feedback سے بچاتا ہے۔

---

## سوال 26 (Scenario: Claude Code for Continuous Integration)

**صورتحال:** آپ کا pipeline script `claude "Analyze this pull request for security issues"` چلاتا ہے، لیکن job غیر معینہ مدت تک رکی رہتی ہے۔ Logs دکھاتے ہیں کہ Claude Code interactive input کا انتظار کر رہا ہے۔ Automated pipeline میں Claude Code چلانے کی درست approach کیا ہے؟

**درست approach کیا ہے؟**

- A) `--batch` flag شامل کریں: `claude --batch "Analyze this pull request for security issues"`۔
- B) `-p` flag شامل کریں: `claude -p "Analyze this pull request for security issues"`۔ **[درست]**
- C) stdin کو `/dev/null` سے redirect کریں: `claude "Analyze this pull request for security issues" < /dev/null`۔
- D) Command چلانے سے پہلے environment variable `CLAUDE_HEADLESS=true` set کریں۔

**B کیوں:** `-p` (یا `--print`) flag، Claude Code کو non-interactive طریقے سے چلانے کا documented طریقہ ہے۔ یہ prompt کو process کرتا ہے، نتیجہ stdout پر print کرتا ہے، اور user input کا انتظار کیے بغیر exit ہو جاتا ہے — جو CI/CD pipelines کے لیے مثالی ہے۔

---

## سوال 27 (Scenario: Claude Code for Continuous Integration)

**صورتحال:** ایک pull request، inventory tracking module کی 14 files تبدیل کرتا ہے۔ ایک single-pass review جو تمام files کا ایک ساتھ تجزیہ کرتا ہے، غیر یکساں نتائج دیتا ہے: کچھ files پر تفصیلی feedback لیکن دوسروں پر سطحی comments، واضح bugs کا چھوٹ جانا، اور متضاد feedback (ایک file میں ایک pattern کو flag کیا جاتا ہے لیکن اسی PR کی دوسری file میں بالکل یکساں code کو منظور کر لیا جاتا ہے)۔ آپ کو review کی ساخت کیسے بدلنی چاہیے؟

**آپ کو review کی ساخت کیسے بدلنی چاہیے؟**

- A) تین آزاد full-PR review passes چلائیں اور صرف ان مسائل کو flag کریں جو تین میں سے کم از کم دو runs میں ظاہر ہوں۔
- B) مرکوز passes میں تقسیم کریں: مقامی مسائل کے لیے ہر file کو الگ سے review کریں، پھر cross-file data flows کا جائزہ لینے کے لیے ایک الگ integration پر مرکوز pass چلائیں۔ **[درست]**
- C) Automated review چلانے سے پہلے developers سے تقاضا کریں کہ بڑے PRs کو 3–4 files کی چھوٹی submissions میں تقسیم کریں۔
- D) بڑی context window والے بڑے model پر منتقل ہوں تاکہ وہ ایک ہی pass میں تمام 14 files پر کافی توجہ دے سکے۔

**B کیوں:** ہر file کے لیے مرکوز passes بنیادی وجہ — توجہ کی تقسیم (attention dilution) — کو یکساں گہرائی اور مقامی مسائل کی قابل اعتماد نشاندہی یقینی بنا کر حل کرتے ہیں۔ اس کے بعد ایک الگ integration پر مرکوز pass، cross-file معاملات جیسے dependency اور data-flow interactions کا احاطہ کرتا ہے۔

---

## سوال 28 (Scenario: Claude Code for Continuous Integration)

**صورتحال:** آپ کا automated code review فی pull request اوسطاً 15 findings دیتا ہے، اور developers 40% false-positive rate رپورٹ کرتے ہیں۔ رکاوٹ تحقیق کا وقت ہے: developers کو fix یا رد کرنے کا فیصلہ کرنے سے پہلے Claude کی دلیل پڑھنے کے لیے ہر finding پر click کرنا پڑتا ہے۔ آپ کے CLAUDE.md میں قابل قبول patterns کے لیے پہلے ہی جامع rules موجود ہیں، اور stakeholders نے ہر اس approach کو مسترد کر دیا ہے جو developers کے دیکھنے سے پہلے findings کو filter کرے۔ کون سی تبدیلی تحقیق کے وقت کو بہترین طریقے سے حل کرتی ہے؟

**کون سی تبدیلی تحقیق کے وقت کو بہترین طریقے سے حل کرتی ہے؟**

- A) Claude سے تقاضا کریں کہ ہر finding میں براہ راست اپنی دلیل اور confidence کا تخمینہ شامل کرے۔ **[درست]**
- B) ایک post-processor شامل کریں جو finding patterns کا تجزیہ کرے اور تاریخی false-positive signatures سے ملنے والی findings کو خودکار طور پر دبا دے۔
- C) Findings کو “blocking issues” بمقابلہ “suggestions” میں تقسیم کریں، ہر level کے لیے مختلف review requirements کے ساتھ۔
- D) Claude کو configure کریں کہ صرف زیادہ confidence والی findings دکھائے، اور غیر یقینی flags کو developers کے دیکھنے سے پہلے filter کر دے۔

**A کیوں:** ہر finding میں براہ راست دلیل اور confidence شامل کرنا developers کو ہر finding کھولے بغیر تیزی سے triage کرنے دے کر تحقیق کا وقت کم کرتا ہے۔ یہ “no filtering” کی شرط کو پورا کرتا ہے کیونکہ تمام findings نظر آتی رہتی ہیں جبکہ developers کے فیصلہ سازی کا عمل تیز ہو جاتا ہے۔

---

## سوال 29 (Scenario: Claude Code for Continuous Integration)

**صورتحال:** آپ کے automated code review کا تجزیہ finding category کے لحاظ سے false-positive rates میں بڑا فرق دکھاتا ہے: security/correctness findings میں 8% false positives ہیں، performance findings میں 18%، style/naming findings میں 52%، اور documentation findings میں 48%۔ Developer surveys بڑھتی ہوئی بے اعتمادی ظاہر کرتے ہیں — بہت سے developers findings کو پڑھے بغیر رد کرنے لگے ہیں کیونکہ “half are wrong.” زیادہ false-positive والی categories درست categories پر اعتماد کو بھی ختم کر رہی ہیں۔ کون سی approach system کو بہتر بناتے ہوئے developers کا اعتماد بہترین طریقے سے بحال کرتی ہے؟

**کون سی approach developers کا اعتماد بہترین طریقے سے بحال کرتی ہے؟**

- A) زیادہ false-positive والی categories (style، naming، documentation) کو عارضی طور پر غیر فعال کریں اور prompts بہتر بناتے وقت صرف زیادہ precision والی categories برقرار رکھیں۔ **[درست]**
- B) تمام categories فعال رکھیں لیکن ہر finding کے ساتھ confidence scores دکھائیں تاکہ developers فیصلہ کر سکیں کہ کس کی تحقیق کرنی ہے۔
- C) تمام categories فعال رکھیں اور اگلے چند ہفتوں میں ہر category کی درستگی بہتر بنانے کے لیے few-shot examples شامل کریں۔
- D) مجموعی false-positive rate کم کرنے کے لیے تمام categories میں یکساں طور پر سختی کم کریں۔

**A کیوں:** زیادہ false-positive والی categories کو عارضی طور پر غیر فعال کرنا ان شور والی findings کو ہٹا کر اعتماد کے زوال کو فوراً روک دیتا ہے جن کی وجہ سے developers ہر چیز رد کر دیتے ہیں، جبکہ security اور correctness جیسی زیادہ precision والی categories کی افادیت برقرار رہتی ہے۔ یہ مسئلہ والی categories کو دوبارہ فعال کرنے سے پہلے ان کے prompts بہتر بنانے کی گنجائش بھی پیدا کرتا ہے۔

---

## سوال 30 (Scenario: Claude Code for Continuous Integration)

**صورتحال:** آپ کی ٹیم automated analysis کے API costs کم کرنا چاہتی ہے۔ فی الحال synchronous Claude calls دو workflows کو support کرتی ہیں: (1) ایک blocking pre-merge check جسے developers کے merge کرنے سے پہلے مکمل ہونا ضروری ہے، اور (2) ایک technical debt report جو اگلی صبح review کے لیے رات کو تیار کی جاتی ہے۔ آپ کے manager تجویز دیتے ہیں کہ 50% بچت کے لیے دونوں کو Message Batches API پر منتقل کر دیا جائے۔ آپ کو اس تجویز کا جائزہ کیسے لینا چاہیے؟

**آپ کو اس تجویز کا جائزہ کیسے لینا چاہیے؟**

- A) دونوں کو batch processing پر منتقل کریں، اور اگر batches میں بہت زیادہ وقت لگے تو synchronous calls پر fallback رکھیں۔
- B) Completion کی تصدیق کے لیے status polling کے ساتھ دونوں workflows کو batch processing پر منتقل کریں۔
- C) Batch processing صرف technical debt reports کے لیے استعمال کریں؛ pre-merge checks کے لیے synchronous calls برقرار رکھیں۔ **[درست]**
- D) Batch result ordering کے مسائل سے بچنے کے لیے دونوں workflows کے لیے synchronous calls برقرار رکھیں۔

**C کیوں:** Message Batches API processing میں کسی latency SLA کے بغیر 24 گھنٹے تک لگ سکتے ہیں، جو رات کو تیار ہونے والی technical debt reports کے لیے قابل قبول ہے لیکن blocking pre-merge checks کے لیے ناقابل قبول ہے جہاں developers انتظار کرتے ہیں۔ یہ latency requirements کی بنیاد پر ہر workflow کو درست API سے match کرتا ہے۔

---

## Scenario: Code Generation with Claude Code

---

## سوال 31 (Scenario: Code Generation with Claude Code)

**صورتحال:** آپ نے Claude Code سے ایک function implement کرنے کو کہا جو API responses کو ایک internal normalized format میں transform کرے۔ دو iterations کے بعد بھی output structure توقعات کے مطابق نہیں ہے — کچھ fields مختلف طریقے سے nested ہیں اور timestamps غلط format میں ہیں۔ آپ نے requirements نثر (prose) میں بیان کیں، لیکن Claude ہر بار انہیں مختلف انداز میں سمجھتا ہے۔

**اگلی iteration کے لیے سب سے مؤثر approach کونسی ہے؟**

- A) متوقع output structure کو بیان کرنے والا ایک JSON schema لکھیں اور ہر iteration کے بعد Claude کے output کو اس کے خلاف validate کریں۔
- B) نمائندہ API responses کے لیے متوقع transformation دکھانے والی 2–3 ٹھوس input-output مثالیں فراہم کریں۔ **[درست]**
- C) Requirements کو زیادہ تکنیکی درستگی کے ساتھ دوبارہ لکھیں، جن میں exact field mappings، nesting rules، اور timestamp format strings واضح کی گئی ہوں۔
- D) Claude سے کہیں کہ وہ requirements کے بارے میں اپنی موجودہ سمجھ بیان کرے تاکہ پتہ چلے کہ تشریحات کہاں مختلف ہوتی ہیں۔

**B کیوں:** ٹھوس input-output مثالیں Claude کو exact متوقع transformation results دکھا کر نثری بیانات میں موجود ابہام ختم کر دیتی ہیں۔ یہ براہ راست اصل وجہ — تحریری requirements کی غلط تشریح — کو حل کرتی ہیں، کیونکہ یہ field nesting اور timestamp formatting کے لیے غیر مبہم patterns فراہم کرتی ہیں۔

---

## سوال 32 (Scenario: Code Generation with Claude Code)

**صورتحال:** آپ کو Slack کو ایک نئے notification channel کے طور پر شامل کرنا ہے۔ موجودہ codebase میں email، SMS، اور push channels کے لیے واضح اور طے شدہ patterns موجود ہیں۔ تاہم، Slack کی API بنیادی طور پر مختلف integration approaches پیش کرتی ہے — incoming webhooks (سادہ، یک طرفہ)، bot tokens (delivery confirmation اور programmatic control کو support کرتے ہیں)، یا Slack Apps (دو طرفہ events، workspace approval درکار)۔ آپ کے task میں صرف "add Slack support" لکھا ہے، نہ integration method بتایا گیا ہے اور نہ delivery tracking جیسی advanced features کی ضرورت بیان کی گئی ہے۔

**آپ کو اس task تک کیسے پہنچنا چاہیے؟**

- A) Direct execution mode میں incoming webhooks استعمال کرتے ہوئے شروع کریں تاکہ موجودہ یک طرفہ notification pattern سے مطابقت ہو۔
- B) Planning mode پر switch کریں تاکہ integration options اور architectural implications کو explore کیا جا سکے، پھر implementation سے پہلے ایک recommendation پیش کریں۔ **[درست]**
- C) Direct execution mode میں موجودہ patterns استعمال کرتے ہوئے ایک Slack channel class کا scaffold بنا کر شروع کریں، اور integration method کا فیصلہ مؤخر کر دیں۔
- D) Direct execution mode میں bot-token approach استعمال کرتے ہوئے شروع کریں تاکہ delivery confirmation ممکن ہو سکے۔

**B کیوں:** Slack integration کے کئی درست approaches ہیں جن کے architectural implications نمایاں طور پر مختلف ہیں، اور requirements مبہم ہیں۔ Planning mode آپ کو webhooks، bot tokens، اور Slack Apps کے درمیان trade-offs کا جائزہ لینے اور implementation سے پہلے کسی approach پر اتفاق کرنے دیتا ہے۔

---

## سوال 33 (Scenario: Code Generation with Claude Code)

**صورتحال:** آپ کی CLAUDE.md file بڑھ کر 400+ lines کی ہو گئی ہے جس میں coding standards، testing conventions، ایک تفصیلی PR review checklist، deployment instructions، اور database migration procedures شامل ہیں۔ آپ چاہتے ہیں کہ Claude ہمیشہ coding standards اور testing conventions کی پیروی کرے، لیکن PR review، deploy، اور migration کی رہنمائی صرف انہی tasks کے دوران لاگو کرے۔

**دوبارہ structure کرنے کی سب سے مؤثر approach کونسی ہے؟**

- A) تمام رہنمائی کو workflow type کے لحاظ سے منظم الگ Skills files میں منتقل کریں، اور CLAUDE.md میں صرف ایک مختصر project description چھوڑ دیں۔
- B) سب کچھ CLAUDE.md میں ہی رکھیں لیکن `@import` syntax استعمال کر کے اسے category کے لحاظ سے الگ الگ maintain ہونے والی files میں منظم کریں۔
- C) CLAUDE.md کو `.claude/rules/` کے تحت files میں تقسیم کریں جن میں path-bound glob patterns ہوں، تاکہ ہر rule صرف متعلقہ file types کے لیے load ہو۔
- D) Universal standards کو CLAUDE.md میں رکھیں اور workflow-specific رہنمائی (PR review، deploy، migrations) کے لیے trigger keywords کے ساتھ Skills بنائیں۔ **[درست]**

**D کیوں:** CLAUDE.md کا content ہر session میں load ہوتا ہے، جس سے یقینی بنتا ہے کہ coding standards اور testing conventions ہمیشہ لاگو ہوں، جبکہ Skills on demand اس وقت invoke ہوتی ہیں جب Claude trigger keywords کو detect کرتا ہے — جو PR review، deployment، اور migrations جیسی workflow-specific رہنمائی کے لیے مثالی ہے۔

---

## سوال 34 (Scenario: Code Generation with Claude Code)

**صورتحال:** آپ کو اپنی team کی monolithic application کو microservices میں دوبارہ structure کرنے کا کام سونپا گیا ہے۔ اس سے درجنوں files میں تبدیلیاں متاثر ہوتی ہیں اور service boundaries اور module dependencies کے بارے میں فیصلے درکار ہیں۔

**آپ کو کونسی approach منتخب کرنی چاہیے؟**

- A) Planning mode پر switch کریں تاکہ تبدیلیاں کرنے سے پہلے codebase کو explore کیا جا سکے، dependencies کو سمجھا جا سکے، اور implementation approach design کی جا سکے۔ **[درست]**
- B) Direct execution mode میں شروع کریں اور implementation کے دوران غیر متوقع پیچیدگی سامنے آنے کے بعد ہی planning پر switch کریں۔
- C) Direct execution mode میں شروع کریں اور تدریجی تبدیلیاں کریں، تاکہ implementation خود فطری service boundaries کو ظاہر کر دے۔
- D) تفصیلی پیشگی instructions کے ساتھ direct execution استعمال کریں جو ہر service کا structure واضح کریں۔

**A کیوں:** Monolith کو تقسیم کرنے جیسی پیچیدہ architectural restructuring کے لیے planning mode درست حکمت عملی ہے: یہ بہت سی files میں ممکنہ طور پر مہنگی تبدیلیوں کا عہد کرنے سے پہلے محفوظ exploration اور boundaries کے بارے میں باخبر فیصلوں کی اجازت دیتا ہے۔

---

## سوال 35 (Scenario: Code Generation with Claude Code)

**صورتحال:** آپ کی team نے ایک `/analyze-codebase` skill بنائی ہے جو گہرا code analysis کرتی ہے — dependency scanning، test coverage counts، اور code quality metrics۔ Command چلانے کے بعد team members رپورٹ کرتے ہیں کہ session میں Claude کم responsive ہو جاتا ہے اور اصل task کا context کھو دیتا ہے۔

**مکمل analysis capabilities برقرار رکھتے ہوئے آپ اسے سب سے مؤثر طریقے سے کیسے ٹھیک کریں گے؟**

- A) Skill frontmatter میں `context: fork` شامل کریں تاکہ analysis ایک isolated subagent context میں چلے۔ **[درست]**
- B) Frontmatter میں `model: haiku` شامل کریں تاکہ analysis کے لیے تیز تر اور سستا model استعمال ہو۔
- C) Skill کو تین چھوٹی skills میں تقسیم کریں، جن میں سے ہر ایک کم output پیدا کرے۔
- D) Skill میں instructions شامل کریں کہ تمام results کو display کرنے سے پہلے ایک مختصر summary میں compress کیا جائے۔

**A کیوں:** `context: fork` analysis کو ایک isolated subagent context میں چلاتا ہے تاکہ بڑا output main session کی context window کو آلودہ نہ کرے اور Claude اصل task سے بھٹکے نہیں۔ یہ main session کو responsive رکھتے ہوئے مکمل analysis capability کو برقرار رکھتا ہے۔

---

## سوال 36 (Scenario: Code Generation with Claude Code)

**صورتحال:** آپ کی team `.claude/skills/commit/SKILL.md` میں ایک `/commit` skill استعمال کرتی ہے۔ ایک developer اسے اپنے ذاتی workflow کے لیے customize کرنا چاہتا ہے (مختلف commit message format، اضافی checks) بغیر teammates کو متاثر کیے۔

**آپ کیا تجویز کرتے ہیں؟**

- A) `~/.claude/skills/` کے تحت ایک مختلف نام کے ساتھ ذاتی version بنائیں، مثلاً `/my-commit`۔
- B) Project skill frontmatter میں username کی بنیاد پر conditional logic شامل کریں۔
- C) `~/.claude/skills/commit/SKILL.md` پر اسی نام کے ساتھ ایک ذاتی version بنائیں۔ **[درست]**
- D) ذاتی skill frontmatter میں `override: true` set کریں تاکہ اسے project version پر ترجیح ملے۔

**C کیوں:** Skill resolution مقام (positional) پر مبنی ہے: enterprise، personal پر override کرتا ہے، اور personal، project پر override کرتا ہے۔ اس لیے `~/.claude/skills/commit/SKILL.md` پر موجود ذاتی skill صرف اسی developer کے لیے team کی `.claude/skills/commit/SKILL.md` کو shadow کر دیتی ہے — repository میں کچھ نہیں بدلتا، اس لیے teammates project version ہی چلاتے رہتے ہیں اور باقی سب کے لیے `/commit` ویسے ہی کام کرتا ہے۔ A میکانکی طور پر کام کرتا ہے لیکن کمزور تر تجویز ہے: project کا `/commit` `/my-commit` کے ساتھ ساتھ active رہتا ہے، اور تقریباً یکساں `description` fields والی دو skills Claude کے automatic skill selection کو غیر متوقع بنا دیتی ہیں، جبکہ یہ اس عادت اور team docs کو بھی توڑ دیتا ہے جو `/commit` چلانے کا کہتی ہیں۔ B اس لیے ناکام ہے کیونکہ skill frontmatter میں کوئی conditional یا username سہولت نہیں ہے، اور اس کے لیے shared project file میں ترمیم کرنی پڑے گی جسے scenario مسترد کرتا ہے۔ D اس لیے ناکام ہے کیونکہ کوئی `override` field موجود نہیں — ترجیح مقام سے آتی ہے، کسی declaration سے نہیں۔

---

## سوال 37 (Scenario: Code Generation with Claude Code)

**صورتحال:** آپ کی team مہینوں سے Claude Code استعمال کر رہی ہے۔ حال ہی میں تین developers رپورٹ کرتے ہیں کہ Claude "always include comprehensive error handling" کی رہنمائی پر عمل کرتا ہے، لیکن ایک چوتھا developer جو ابھی شامل ہوا ہے کہتا ہے کہ Claude اس پر عمل نہیں کرتا۔ چاروں ایک ہی repo میں کام کرتے ہیں اور ان کے پاس up-to-date code ہے۔

**سب سے ممکنہ وجہ اور حل کیا ہے؟**

- A) یہ رہنمائی اصل developers کی user-level `~/.claude/CLAUDE.md` files میں ہے، project کی `.claude/CLAUDE.md` میں نہیں۔ Instruction کو project-level file میں منتقل کریں تاکہ team کے تمام members اسے حاصل کریں۔ **[درست]**
- B) نئے developer کی `~/.claude/CLAUDE.md` میں متضاد instructions ہیں جو project settings کو override کر رہی ہیں؛ انہیں متضاد حصہ delete کر دینا چاہیے۔
- C) Claude Code وقت کے ساتھ ہر user کی preferences سیکھتا ہے؛ نئے developer کو requirement دہراتے رہنا ہوگا جب تک Claude اسے "یاد" نہ کر لے۔
- D) Claude Code پہلی بار پڑھنے کے بعد CLAUDE.md کو cache کر لیتا ہے؛ اصل developers cached versions استعمال کر رہے ہیں۔ سب کو Claude Code cache clear کرنا چاہیے۔

**A کیوں:** اگر رہنمائی صرف اصل developers کی user-level configs میں شامل کی گئی تھی اور project-level `.claude/CLAUDE.md` میں نہیں، تو team کے نئے members کو یہ نہیں ملے گی۔ اسے project-level configuration میں منتقل کرنا یقینی بناتا ہے کہ team کے تمام موجودہ اور آئندہ members کو یہ رہنمائی خود بخود مل جائے۔

---

## سوال 38 (Scenario: Code Generation with Claude Code)

**صورتحال:** آپ دیکھتے ہیں کہ نئے API endpoints generate کرتے وقت 2–3 مکمل endpoint implementation مثالیں بطور context شامل کرنے سے consistency نمایاں طور پر بہتر ہوتی ہے۔ تاہم، یہ context صرف نئے endpoints بناتے وقت مفید ہے — debugging، code review، یا API directory میں دیگر کام کے دوران نہیں۔

**سب سے مؤثر configuration approach کونسی ہے؟**

- A) Endpoint مثالیں اور pattern documentation project CLAUDE.md میں شامل کریں تاکہ وہ ہمیشہ دستیاب رہیں۔
- B) ہر generation request میں code کو prompt میں copy کر کے endpoint مثالوں کا دستی طور پر حوالہ دیں۔
- C) `.claude/rules/api/` میں path-specific rules configure کریں جن میں endpoint مثالیں شامل ہوں اور جو API directory میں کام کرتے وقت activate ہوں۔
- D) ایک skill بنائیں جو endpoint مثالوں کا حوالہ دے اور pattern-following instructions پر مشتمل ہو، جو slash command کے ذریعے on demand invoke ہو۔ **[درست]**

**D کیوں:** On demand invoke ہونے والی skill مثالوں کا context صرف نئے endpoints generate کرتے وقت load کرتی ہے، debugging یا review جیسے غیر متعلقہ tasks کے دوران نہیں۔ یہ main context کو صاف رکھتی ہے اور ضرورت پڑنے پر اعلیٰ معیار کی generation کو برقرار رکھتی ہے۔

---

## سوال 39 (Scenario: Code Generation with Claude Code)

**صورتحال:** آپ کی team نے ایک `/migration` skill بنائی ہے جو database migration files generate کرتی ہے۔ یہ migration کا نام `$ARGUMENTS` کے ذریعے لیتی ہے۔ Production میں آپ تین مسائل دیکھتے ہیں: (1) developers اکثر skill کو arguments کے بغیر چلاتے ہیں، جس سے files کے نام خراب بنتے ہیں، (2) skill بعض اوقات غیر متعلقہ پچھلی conversations سے database schema کی تفصیلات استعمال کر لیتی ہے، اور (3) ایک developer نے غلطی سے destructive test cleanup چلا دیا جب skill کے پاس وسیع tool access تھی۔

**کونسی configuration approach تینوں مسائل کو حل کرتی ہے؟**

- A) مخصوص inputs نافذ کرنے کے لیے `$ARGUMENTS` کی بجائے positional parameters `$1` اور `$2` استعمال کریں، context control کے لیے `@` syntax کے ذریعے explicit schema file references شامل کریں، اور frontmatter description میں destructive operations کے بارے میں انتباہ شامل کریں۔
- B) مطلوبہ parameters طلب کرنے کے لیے frontmatter میں `argument-hint` شامل کریں، execution کو isolate کرنے کے لیے `context: fork` استعمال کریں، اور `allowed-tools` کو file-write operations تک محدود کریں۔ **[درست]**
- C) `/migration-create` اور `/migration-apply` skills میں تقسیم کریں، migration کا نام موجود نہ ہونے پر اسے طلب کرنے کے لیے validation instructions شامل کریں، اور ہر ایک کے لیے مختلف `allowed-tools` scopes استعمال کریں۔
- D) Skill کی SKILL.md میں validation instructions شامل کریں تاکہ یقینی بنے کہ `$ARGUMENTS` ایک درست نام ہے، پچھلی conversation کے context کو نظر انداز کرنے کے لیے prompts شامل کریں، اور ممنوعہ operations کی فہرست دیں جن سے بچنا ہے۔

**B کیوں:** یہ ہر مسئلے کو حل کرنے کے لیے تین الگ configuration features استعمال کرتا ہے: `argument-hint` argument entry کو بہتر بناتا ہے اور missing arguments کو کم کرتا ہے، `context: fork` پچھلی conversations سے context leakage کو روکتا ہے، اور `allowed-tools` skill کو محفوظ file-writing operations تک محدود کرتا ہے، جس سے destructive actions رک جاتے ہیں۔

---

## سوال 40 (Scenario: Code Generation with Claude Code)

**صورتحال:** آپ کے codebase میں مختلف coding conventions والے حصے ہیں: React components hooks کے ساتھ functional style استعمال کرتے ہیں، API handlers مخصوص error handling کے ساتھ async/await استعمال کرتے ہیں، اور database models repository pattern کی پیروی کرتے ہیں۔ Test files پورے codebase میں زیر test code کے ساتھ بکھری ہوئی ہیں (مثلاً `Button.tsx` کے ساتھ `Button.test.tsx`)، اور آپ چاہتے ہیں کہ تمام tests مقام سے قطع نظر یکساں conventions کی پیروی کریں۔

**یہ یقینی بنانے کا سب سے زیادہ supported طریقہ کیا ہے کہ Claude code generate کرتے وقت خود بخود درست conventions لاگو کرے؟**

- A) تمام conventions کو root CLAUDE.md میں ہر حصے کی headings کے تحت رکھیں اور Claude پر انحصار کریں کہ وہ اندازہ لگائے کہ کونسا section لاگو ہوتا ہے۔
- B) ہر code type کے لیے `.claude/skills/` میں skills بنائیں، اور ہر SKILL.md میں conventions شامل کریں۔
- C) ہر subdirectory میں ایک الگ CLAUDE.md file رکھیں جس میں اس حصے کے conventions ہوں۔
- D) `.claude/rules/` کے تحت rule files بنائیں جن کے YAML frontmatter میں glob patterns ہوں تاکہ file paths کی بنیاد پر conventions مشروط طور پر لاگو ہوں۔ **[درست]**

**D کیوں:** YAML frontmatter اور glob patterns (مثلاً `**/*.test.tsx`، `src/api/**/*.ts`) والی `.claude/rules/` files directory structure سے قطع نظر deterministic، path-based convention application ممکن بناتی ہیں۔ بکھری ہوئی test files جیسے cross-cutting patterns کے لیے یہ سب سے زیادہ supported approach ہے۔

---

## سوال 41 (Scenario: Code Generation with Claude Code)

**صورتحال:** آپ ایک custom slash command `/review` بنانا چاہتے ہیں جو آپ کی team کی standard code review checklist چلائے۔ یہ ہر developer کو repository clone یا update کرنے پر دستیاب ہونی چاہیے۔

**آپ کو command file کہاں بنانی چاہیے؟**

- A) ہر developer کی home directory میں `~/.claude/commands/` میں۔
- B) Project repository میں `.claude/commands/` کے تحت۔ **[درست]**
- C) `.claude/config.json` میں commands کی ایک array کے طور پر۔
- D) Root project CLAUDE.md میں۔

**B کیوں:** Custom slash commands کو project repository کے اندر `.claude/commands/` کے تحت رکھنا یقینی بناتا ہے کہ وہ version-controlled ہوں اور repo کو clone یا update کرنے والے ہر developer کو خود بخود دستیاب ہوں۔ Claude Code میں project-level custom commands کے لیے یہی مقررہ مقام ہے۔

---

## سوال 42 (Scenario: Code Generation with Claude Code)

**صورتحال:** آپ کی team کی CLAUDE.md بڑھ کر 500 lines سے تجاوز کر گئی ہے جس میں TypeScript conventions، testing رہنمائی، API patterns، اور deployment procedures آپس میں ملے ہوئے ہیں۔ Developers کو درست sections تلاش کرنے اور update کرنے میں دشواری ہوتی ہے۔

**Project-level instructions کو مرکوز موضوعاتی modules میں منظم کرنے کے لیے Claude Code کونسی approach کو support کرتا ہے؟**

- A) ایک `.claude/config.yaml` define کریں جو file patterns کو CLAUDE.md کے اندر مخصوص sections سے map کرے۔
- B) `.claude/rules/` میں الگ Markdown files بنائیں، جن میں سے ہر ایک ایک موضوع کا احاطہ کرے (مثلاً `testing.md`، `api-conventions.md`)۔ **[درست]**
- C) Instructions کو متعلقہ subdirectories میں README.md files میں تقسیم کریں جنہیں Claude خود بخود instructions کے طور پر load کرتا ہے۔
- D) Directory tree کی مختلف سطحوں پر CLAUDE.md نام کی متعدد files بنائیں، جن میں سے ہر ایک parent instructions کو override کرے۔

**B کیوں:** Claude Code ایک `.claude/rules/` directory کو support کرتا ہے جہاں آپ موضوعاتی رہنمائی کے لیے الگ Markdown files بنا سکتے ہیں (مثلاً `testing.md`، `api-conventions.md`)، جس سے teams بڑے instruction sets کو مرکوز اور قابل maintenance modules میں منظم کر سکتی ہیں۔

---

## سوال 43 (Scenario: Code Generation with Claude Code)

**صورتحال:** آپ ایک custom skill `/explore-alternatives` بناتے ہیں جسے آپ کی team کسی ایک کو منتخب کرنے سے پہلے implementation approaches پر brainstorm اور ان کا جائزہ لینے کے لیے استعمال کرتی ہے۔ Developers رپورٹ کرتے ہیں کہ skill چلانے کے بعد، Claude کے بعد والے responses alternatives کی بحث سے متاثر ہوتے ہیں — کبھی مسترد شدہ approaches کا حوالہ دیتے ہیں یا exploration کا context برقرار رکھتے ہیں جو اصل implementation میں مداخلت کرتا ہے۔

**آپ کو اس skill کو سب سے مؤثر طریقے سے کیسے configure کرنا چاہیے؟**

- A) Skill میں `!` prefix استعمال کریں تاکہ exploration logic ایک bash subprocess کے طور پر چلے۔
- B) Skill frontmatter میں `context: fork` شامل کریں۔ **[درست]**
- C) دو skills میں تقسیم کریں — `/explore-start` اور `/explore-end` — تاکہ وہ حدود نشان زد ہوں جب exploration context کو discard کیا جانا چاہیے۔
- D) Skill کو `.claude/skills/` کی بجائے `~/.claude/skills/` میں بنائیں۔

**B کیوں:** `context: fork` skill کو ایک isolated subagent context میں چلاتا ہے تاکہ exploration کی بحثیں main conversation history کو آلودہ نہ کریں۔ یہ مسترد شدہ approaches اور brainstorming context کو بعد کے implementation کام پر اثر انداز ہونے سے روکتا ہے۔

---

## سوال 44 (Scenario: Code Generation with Claude Code)

**صورتحال:** آپ کی team Claude Code کے ذریعے PRs تلاش کرنے اور CI status چیک کرنے کے لیے ایک GitHub MCP server شامل کرنا چاہتی ہے۔ چھ developers میں سے ہر ایک کا اپنا ذاتی GitHub access token ہے۔ آپ version control میں credentials commit کیے بغیر پوری team میں یکساں tooling چاہتے ہیں۔

**سب سے مؤثر configuration approach کونسی ہے؟**

- A) ہر developer سے کہیں کہ وہ `claude mcp add --scope user` کے ذریعے server کو user scope میں شامل کرے۔
- B) ایک MCP server wrapper بنائیں جو `.env` file سے tokens پڑھے اور GitHub API calls کو proxy کرے، پھر wrapper کو project `.mcp.json` میں شامل کریں۔
- C) Server کو project `.mcp.json` میں شامل کریں اور auth کے لیے environment variable substitution (`${GITHUB_TOKEN}`) استعمال کریں، اور مطلوبہ environment variable کو project README میں document کریں۔ **[درست]**
- D) Server کو project scope میں ایک placeholder token کے ساتھ configure کریں، پھر developers سے کہیں کہ وہ اسے اپنی local config میں override کریں۔

**C کیوں:** Environment variable substitution والی project `.mcp.json` idiomatic ہے: یہ MCP configuration کے لیے ایک واحد version-controlled source of truth فراہم کرتی ہے اور ہر developer کو environment variables کے ذریعے credentials فراہم کرنے دیتی ہے۔ Variable کو document کرنا secrets commit کیے بغیر onboarding کو آسان بنا دیتا ہے۔

---

## سوال 45 (Scenario: Code Generation with Claude Code)

**صورتحال:** آپ 120 files والے codebase میں external API calls کے گرد error-handling wrappers شامل کر رہے ہیں۔ کام کے تین مراحل ہیں: (1) تمام call sites اور patterns دریافت کرنا، (2) مل کر error-handling approach design کرنا، اور (3) wrappers کو یکساں طور پر implement کرنا۔ Phase 1 میں Claude سینکڑوں call sites کو context کے ساتھ list کرنے والا بڑا output پیدا کرتا ہے، جو discovery مکمل ہونے سے پہلے ہی context window کو تیزی سے بھر دیتا ہے۔

**Implementation consistency برقرار رکھتے ہوئے task مکمل کرنے کے لیے سب سے مؤثر approach کونسی ہے؟**

- A) Phase 1 کے لیے ایک Explore subagent استعمال کریں تاکہ تفصیلی discovery output isolate ہو اور ایک summary واپس آئے، پھر Phases 2–3 کو main conversation میں جاری رکھیں۔ **[درست]**
- B) تمام مراحل main conversation میں کریں، اور files سے گزرتے ہوئے context usage کم کرنے کے لیے وقتاً فوقتاً `/compact` استعمال کریں۔
- C) `--continue` کے ساتھ headless mode پر switch کریں، اور continuity برقرار رکھنے کے لیے batch calls کے درمیان explicit context summaries pass کریں۔
- D) Error-handling pattern کو CLAUDE.md میں define کریں، پھر consistency کے لیے shared memory file پر انحصار کرتے ہوئے متعدد sessions میں files کو batches میں process کریں۔

**A کیوں:** ایک Explore subagent تفصیلی discovery output کو ایک الگ context میں isolate کرتا ہے اور main conversation کو صرف ایک مختصر summary واپس کرتا ہے۔ یہ main context window کو collaborative design اور یکساں implementation کے مراحل کے لیے محفوظ رکھتا ہے جہاں برقرار context سب سے زیادہ قیمتی ہوتا ہے۔

---

## Scenario: Customer Support Agent

---

## سوال 46 (Scenario: Customer Support Agent)

**صورتحال:** Testing کے دوران آپ نوٹ کرتے ہیں کہ جب users order status کے بارے میں پوچھتے ہیں تو agent اکثر `get_customer` کو call کرتا ہے، حالانکہ `lookup_order` زیادہ موزوں ہوتا۔ اس مسئلے کو حل کرنے کے لیے آپ کو سب سے پہلے کیا چیک کرنا چاہیے؟

**آپ کو سب سے پہلے کیا چیک کرنا چاہیے؟**

- A) ایک preprocessing classifier implement کریں جو order سے متعلق requests کو پہچان کر انہیں براہ راست `lookup_order` کی طرف route کرے۔
- B) انتخاب کو آسان بنانے کے لیے agent کو دستیاب tools کی تعداد کم کریں۔
- C) Tool selection بہتر بنانے کے لیے system prompt میں ایسی few-shot examples شامل کریں جو order requests کے تمام ممکنہ patterns کا احاطہ کریں۔
- D) Tool descriptions چیک کریں تاکہ یقینی ہو کہ وہ ہر tool کے مقصد کو واضح طور پر الگ کرتی ہیں۔ **[درست]**

**D کیوں:** Tool descriptions وہ بنیادی input ہیں جن کی مدد سے model فیصلہ کرتا ہے کہ کونسا tool call کرنا ہے۔ جب agent مسلسل غلط tool چنتا ہے تو پہلا diagnostic قدم یہ تصدیق کرنا ہے کہ tool descriptions ہر tool کے مقصد اور استعمال کی حدود کو واضح طور پر الگ کرتی ہیں۔

---

## سوال 47 (Scenario: Customer Support Agent)

**صورتحال:** آپ کا agent single-issue requests کو 94% accuracy کے ساتھ handle کرتا ہے (مثلاً، “مجھے order #1234 کا refund چاہیے”)۔ لیکن جب customers ایک ہی message میں کئی مسائل شامل کرتے ہیں (مثلاً، “مجھے order #1234 کا refund چاہیے اور order #5678 کا shipping address بھی update کرنا ہے”)، تو tool selection accuracy گر کر 58% رہ جاتی ہے۔ Agent عموماً صرف ایک مسئلہ حل کرتا ہے یا requests کے درمیان parameters گڈمڈ کر دیتا ہے۔ کونسی approach multi-issue requests کے لیے reliability کو سب سے مؤثر طریقے سے بہتر بناتی ہے؟

**کونسی approach سب سے مؤثر ہے؟**

- A) ایک preprocessing layer implement کریں جو ایک الگ model call کے ذریعے multi-issue messages کو الگ الگ requests میں تقسیم کرے، ہر ایک کو آزادانہ طور پر handle کرے، اور نتائج کو merge کرے۔
- B) متعلقہ tools کو کم تعداد کے universal tools میں یکجا کریں۔
- C) Prompt میں ایسی few-shot examples شامل کریں جو multi-issue requests کے لیے درست reasoning اور tool sequencing دکھائیں۔ **[درست]**
- D) Response validation implement کریں جو نامکمل جوابات کو پہچانے اور agent کو خودکار طور پر دوبارہ prompt کرے تاکہ چھوٹے ہوئے مسائل حل ہوں۔

**C کیوں:** وہ few-shot examples جو multi-issue requests کے لیے درست reasoning اور tool sequencing دکھاتی ہیں سب سے مؤثر ہیں کیونکہ agent single issues پر پہلے ہی اچھی کارکردگی دکھاتا ہے—اسے جس چیز کی ضرورت ہے وہ متعدد مسائل کو تقسیم کرنے، route کرنے اور parameters کو الگ رکھنے کے pattern کے بارے میں رہنمائی ہے۔

---

## سوال 48 (Scenario: Customer Support Agent)

**صورتحال:** Production logs سے پتا چلتا ہے کہ “order #1234 کا refund” جیسی سادہ requests کے لیے آپ کا agent مسئلے کو 3–4 tool calls میں 91% کامیابی کے ساتھ حل کرتا ہے۔ لیکن “مجھ سے دو بار charge کیا گیا، میرا discount لاگو نہیں ہوا، اور میں cancel کرنا چاہتا ہوں” جیسی پیچیدہ requests کے لیے agent اوسطاً 12+ tool calls کرتا ہے اور کامیابی صرف 54% ہے—اکثر مسائل کی ترتیب وار تحقیق کرتا ہے اور ہر ایک کے لیے redundant customer data fetch کرتا ہے۔ کونسی تبدیلی پیچیدہ requests کی handling کو سب سے مؤثر طریقے سے بہتر بناتی ہے؟

**کونسی تبدیلی سب سے مؤثر ہے؟**

- A) مراحل کے درمیان واضح verification checkpoints شامل کریں، جن میں agent کو ہر مسئلہ حل کرنے کے بعد اگلے پر جانے سے پہلے progress record کرنا لازمی ہو۔
- B) `get_customer`، `lookup_order` اور billing سے متعلق tools کو ایک واحد `investigate_issue` tool میں یکجا کر کے tools کی تعداد کم کریں۔
- C) Request کو الگ الگ مسائل میں تقسیم کریں، پھر حتمی resolution synthesize کرنے سے پہلے shared customer context استعمال کرتے ہوئے ہر ایک کی parallel میں تحقیق کریں۔ **[درست]**
- D) System prompt میں ایسی few-shot examples شامل کریں جو مختلف کثیر الجہتی billing scenarios کے لیے مثالی tool-call sequences دکھائیں۔

**C کیوں:** الگ الگ مسائل میں تقسیم کرنا اور shared customer context کے ساتھ parallel میں تحقیق کرنا دونوں بنیادی مسائل کو حل کرتا ہے: یہ مسائل کے درمیان shared context کو دوبارہ استعمال کر کے redundant data retrieval ختم کرتا ہے، اور ایک واحد resolution synthesize کرنے سے پہلے تحقیق کو parallel کر کے tool-call loops کی کل تعداد کم کرتا ہے۔

---

## سوال 49 (Scenario: Customer Support Agent)

**صورتحال:** آپ کا agent 55% first-contact resolution حاصل کرتا ہے، جو 80% کے target سے کافی کم ہے۔ Logs سے پتا چلتا ہے کہ یہ سادہ cases (photo proof کے ساتھ خراب سامان کی standard replacements) کو escalate کر دیتا ہے، جبکہ policy exceptions کی ضرورت والی پیچیدہ صورتحال کو خود مختار طور پر handle کرنے کی کوشش کرتا ہے۔ Escalation calibration کو بہتر بنانے کا سب سے مؤثر طریقہ کیا ہے؟

**Escalation calibration کو بہتر بنانے کا سب سے مؤثر طریقہ کیا ہے؟**

- A) Agent سے ہر response سے پہلے 1–10 کے scale پر اپنے confidence کی self-rating لازمی کریں اور confidence ایک threshold سے نیچے جانے پر خودکار طور پر humans کی طرف route کریں۔

- B) ایک الگ classifier model deploy کریں جو historical tickets پر trained ہو اور main agent کے processing شروع کرنے سے پہلے پیش گوئی کرے کہ کن requests کو escalation کی ضرورت ہے۔
- C) System prompt میں واضح escalation criteria شامل کریں، ساتھ میں few-shot examples جو دکھائیں کہ کب escalate کرنا ہے اور کب خود مختار طور پر حل کرنا ہے۔ **[درست]**
- D) Customer کی frustration کی سطح جاننے کے لیے sentiment analysis implement کریں اور منفی sentiment threshold سے آگے جانے پر خودکار طور پر escalate کریں۔

**C کیوں:** Few-shot examples کے ساتھ واضح escalation criteria براہ راست بنیادی وجہ کو حل کرتے ہیں—سادہ اور پیچیدہ cases کے درمیان غیر واضح decision boundaries۔ یہ سب سے متناسب اور مؤثر پہلی intervention ہے جو اضافی infrastructure کے بغیر agent کو سکھاتی ہے کہ کب escalate کرنا ہے اور کب خود مختار طور پر حل کرنا ہے۔

---

## سوال 50 (Scenario: Customer Support Agent)

**صورتحال:** `get_customer` اور `lookup_order` کو call کرنے کے بعد agent کے پاس تمام دستیاب system data موجود ہے لیکن پھر بھی اسے غیر یقینی کا سامنا ہے۔ `escalate_to_human` کو call کرنے کے لیے کونسی صورتحال سب سے زیادہ جائز trigger ہے؟

**Escalation کے لیے کونسی صورتحال سب سے زیادہ جائز ہے؟**

- A) ایک customer وہ order cancel کرنا چاہتا ہے جو کل ship ہوا اور کل پہنچ جائے گا۔ Agent کو escalate کرنا چاہیے کیونکہ package ملنے کے بعد customer اپنا ارادہ بدل سکتا ہے۔
- B) ایک customer دعویٰ کرتا ہے کہ اسے order نہیں ملا، لیکن tracking دکھاتی ہے کہ یہ تین دن پہلے اس کے پتے پر deliver ہوا اور اس پر دستخط کیے گئے۔ Agent کو escalate کرنا چاہیے کیونکہ متضاد ثبوت پیش کرنا customer کے ساتھ تعلق کو نقصان پہنچا سکتا ہے۔
- C) ایک customer competitor price matching کی درخواست کرتا ہے۔ آپ کی policies 14 دن کے اندر آپ کی اپنی site پر قیمت گرنے کی صورت میں price adjustments کی اجازت دیتی ہیں، لیکن competitor قیمتوں کے بارے میں کچھ نہیں کہتیں۔ Agent کو policy کی تشریح کے لیے escalate کرنا چاہیے۔ **[درست]**
- D) ایک customer کے message میں billing سوال اور product return دونوں شامل ہیں۔ Agent کو escalate کرنا چاہیے تاکہ ایک human ایک ہی interaction میں دونوں مسائل کو coordinate کر سکے۔

**C کیوں:** یہ ایک حقیقی policy gap ہے: company کے قواعد آپ کی اپنی site پر قیمت گرنے کا احاطہ کرتے ہیں لیکن competitor price matching کے بارے میں کچھ نہیں کہتے۔ Agent کو policy ایجاد نہیں کرنی چاہیے اور موجودہ قواعد کی تشریح یا توسیع کے لیے human judgment کی خاطر escalate کرنا چاہیے۔

---

## سوال 51 (Scenario: Customer Support Agent)

**صورتحال:** Production logs سے پتا چلتا ہے کہ 12% cases میں آپ کا agent `get_customer` کو skip کر کے صرف customer کے فراہم کردہ نام کی بنیاد پر براہ راست `lookup_order` کو call کرتا ہے، جس سے کبھی کبھار accounts کی غلط شناخت اور غلط refunds ہو جاتے ہیں۔ کونسی تبدیلی اس reliability مسئلے کو سب سے مؤثر طریقے سے حل کرتی ہے؟

**کونسی تبدیلی سب سے مؤثر ہے؟**

- A) ایسی few-shot examples شامل کریں جو دکھائیں کہ agent ہمیشہ پہلے `get_customer` کو call کرتا ہے، چاہے customers خود سے order details فراہم کر دیں۔
- B) ایک routing classifier implement کریں جو ہر request کا تجزیہ کرے اور صرف اس request type کے لیے موزوں tools کا ایک subset فعال کرے۔
- C) ایک programmatic precondition شامل کریں جو `lookup_order` اور `process_refund` کو اس وقت تک block کرے جب تک `get_customer` ایک verified customer identifier واپس نہ کر دے۔ **[درست]**
- D) System prompt کو مضبوط کریں اور بیان کریں کہ کسی بھی order operation سے پہلے `get_customer` کے ذریعے customer verification لازمی ہے۔

**C کیوں:** Programmatic precondition اس بات کی deterministic ضمانت دیتی ہے کہ مطلوبہ sequencing کی پیروی ہو۔ یہ سب سے مؤثر approach ہے کیونکہ یہ LLM کے رویے سے قطع نظر verification کو skip کرنے کا امکان ختم کر دیتی ہے۔

---

## سوال 52 (Scenario: Customer Support Agent)

**صورتحال:** Production metrics سے پتا چلتا ہے کہ پیچیدہ billing disputes یا multi-order returns حل کرتے وقت customer satisfaction scores سادہ cases کے مقابلے میں 15% کم ہیں—چاہے resolution تکنیکی طور پر درست ہو۔ Root-cause analysis سے معلوم ہوتا ہے کہ agent درست حل فراہم کرتا ہے لیکن وجوہات کی وضاحت میں غیر مستقل ہے: کبھی متعلقہ policy details چھوڑ دیتا ہے، کبھی timeline کی معلومات یا اگلے اقدامات نہیں بتاتا۔ Context کی مخصوص کمیاں ہر case میں مختلف ہوتی ہیں۔ آپ human oversight شامل کیے بغیر حل کا معیار بہتر بنانا چاہتے ہیں۔ کونسی approach سب سے مؤثر ہے؟

**کونسی approach سب سے مؤثر ہے؟**

- A) ایک self-critique stage شامل کریں جس میں agent draft response کی completeness کا جائزہ لے—یقینی بنائے کہ یہ customer کا مسئلہ حل کرتا ہے، متعلقہ context شامل کرتا ہے، اور follow-up سوالات کا پیشگی اندازہ لگاتا ہے۔ **[درست]**
- B) ایک confirmation stage شامل کریں جس میں agent بند کرنے سے پہلے پوچھے “کیا اس سے آپ کا مسئلہ مکمل طور پر حل ہو گیا؟”، تاکہ customers ضرورت ہو تو اضافی معلومات کی درخواست کر سکیں۔
- C) پیچیدہ cases کے لیے model کو Haiku سے Sonnet پر upgrade کریں، ایک متعین complexity metric کی بنیاد پر routing کرتے ہوئے۔
- D) System prompt میں پانچ عام پیچیدہ case types کے لیے مکمل وضاحتیں دکھانے والی few-shot examples implement کریں، جو دکھائیں کہ policy context، timelines اور اگلے اقدامات کیسے شامل کیے جائیں۔

**A کیوں:** Self-critique stage (evaluator-optimizer pattern) وضاحت کی غیر مستقل completeness کو براہ راست حل کرتا ہے، کیونکہ یہ agent کو مجبور کرتا ہے کہ اپنا draft پیش کرنے سے پہلے اسے ٹھوس criteria—جیسے policy context، timelines اور اگلے اقدامات—کے مقابلے میں جانچے۔ یہ human oversight کے بغیر case-specific کمیوں کو پکڑ لیتا ہے۔

---

## سوال 53 (Scenario: Customer Support Agent)

**صورتحال:** Production metrics سے پتا چلتا ہے کہ آپ کا agent ہر resolution کے لیے اوسطاً 4+ API loops کرتا ہے۔ تجزیے سے معلوم ہوتا ہے کہ Claude اکثر `get_customer` اور `lookup_order` کو الگ الگ ترتیب وار turns میں request کرتا ہے، حالانکہ دونوں کی شروع میں ہی ضرورت ہوتی ہے۔ Loops کی تعداد کم کرنے کا سب سے مؤثر طریقہ کیا ہے؟

**Loops کم کرنے کا سب سے مؤثر طریقہ کیا ہے؟**

- A) Speculative execution implement کریں جو کسی بھی requested tool کے ساتھ parallel میں ممکنہ طور پر درکار tools کو خودکار طور پر call کرے اور تمام نتائج واپس کرے، قطع نظر اس کے کہ کیا request کیا گیا تھا۔
- B) `max_tokens` بڑھائیں تاکہ Claude کو planning کے لیے زیادہ گنجائش ملے اور وہ فطری طور پر tool requests کو یکجا کرے۔
- C) `get_customer_with_orders` جیسے composite tools بنائیں جو عام lookup combinations کو single calls میں bundle کریں۔
- D) Prompt میں Claude کو ہدایت دیں کہ tool requests کو ایک turn میں bundle کرے اور اگلی API call سے پہلے تمام نتائج ایک ساتھ واپس کیے جائیں۔ **[درست]**

**D کیوں:** Claude کو متعلقہ tool requests ایک single turn میں bundle کرنے کا prompt دینا اس کی ایک ساتھ متعدد tools request کرنے کی native صلاحیت سے فائدہ اٹھاتا ہے۔ یہ کم سے کم architectural تبدیلی کے ساتھ sequential-call pattern کو براہ راست ٹھیک کرتا ہے۔

---

## سوال 54 (Scenario: Customer Support Agent)

**صورتحال:** Production logs ایک pattern دکھاتے ہیں: customers مخصوص رقوم کا حوالہ دیتے ہیں (مثلاً، “وہ 15% discount جس کا میں نے ذکر کیا تھا”)، لیکن agent غلط values کے ساتھ جواب دیتا ہے۔ تحقیق سے پتا چلتا ہے کہ یہ details 20+ turns پہلے بیان کی گئی تھیں اور “promotional pricing پر بات ہوئی تھی” جیسی مبہم summaries میں سمٹ گئیں۔ کونسا fix سب سے مؤثر ہے؟

**کونسا fix سب سے مؤثر ہے؟**

- A) Summarization threshold کو 70% سے بڑھا کر 85% کریں تاکہ summarization trigger ہونے سے پہلے conversations کو زیادہ گنجائش ملے۔
- B) مکمل conversation history کو external storage میں محفوظ کریں اور جب agent “جیسا کہ میں نے بتایا تھا” جیسے حوالے detect کرے تو retrieval implement کریں۔
- C) Transactional facts (رقوم، تاریخیں، order numbers) کو ایک persistent “case facts” block میں extract کریں جو summarized history سے باہر ہر prompt میں شامل ہو۔ **[درست]**
- D) Summarization prompt میں ترمیم کریں تاکہ تمام numbers، percentages، تاریخیں اور customer کی بیان کردہ توقعات لفظ بہ لفظ محفوظ رہیں۔

**C کیوں:** Summarization فطری طور پر درست details کھو دیتی ہے۔ Transactional facts کو summarized history سے باہر ایک structured “case facts” block میں extract کرنا اہم معلومات کو محفوظ رکھتا ہے، تاکہ یہ ہر prompt میں قابل اعتماد طور پر دستیاب ہوں، چاہے کتنے ہی turns summarize ہو چکے ہوں۔

---

## سوال 55 (Scenario: Customer Support Agent)

**صورتحال:** آپ کا `get_customer` tool نام سے search کرنے پر تمام matches واپس کرتا ہے۔ فی الحال جب متعدد نتائج ہوں تو Claude سب سے حالیہ order والے customer کو چنتا ہے، لیکن production data دکھاتا ہے کہ مبہم matches کی صورت میں یہ 15% وقت غلط account منتخب کرتا ہے۔ آپ کو اس سے کیسے نمٹنا چاہیے؟

**آپ کو اس سے کیسے نمٹنا چاہیے؟**

- A) ایک confidence scoring system implement کریں جو 85% سے زیادہ confidence پر خود مختار طور پر عمل کرے اور threshold سے نیچے وضاحت طلب کرے۔
- B) Claude کو ہدایت دیں کہ جب `get_customer` متعدد matches واپس کرے تو کوئی بھی customer-specific action لینے سے پہلے ایک اضافی identifier (email، phone یا order number) طلب کرے۔ **[درست]**
- C) `get_customer` میں ترمیم کریں تاکہ یہ ranking algorithm کی بنیاد پر صرف ایک سب سے زیادہ ممکنہ match واپس کرے، اور ابہام ختم ہو جائے۔
- D) Prompt میں ایسی few-shot examples شامل کریں جو مبہم matches کے لیے درست reasoning اور tool sequencing دکھائیں۔

**B کیوں:** User سے اضافی identifier مانگنا ابہام دور کرنے کا سب سے قابل اعتماد طریقہ ہے کیونکہ user کو اپنی شناخت کا قطعی علم ہوتا ہے۔ غلط account چننے سے ہونے والی 15% error rate کو ختم کرنے کے لیے ایک اضافی conversational turn معمولی قیمت ہے۔

---

## سوال 56 (Scenario: Customer Support Agent)

**صورتحال:** Production logs ایک مستقل pattern دکھاتے ہیں: جب customers اپنے message میں لفظ “account” شامل کرتے ہیں (مثلاً، “میں اپنا account چیک کرنا چاہتا ہوں ایک order کے لیے جو میں نے کل کیا تھا”)، تو agent 78% وقت پہلے `get_customer` کو call کرتا ہے۔ جب customers ملتی جلتی requests “account” کے بغیر لکھتے ہیں (مثلاً، “میں ایک order چیک کرنا چاہتا ہوں جو میں نے کل کیا تھا”)، تو یہ 93% وقت پہلے `lookup_order` کو call کرتا ہے۔ Tool descriptions واضح اور غیر مبہم ہیں۔ اس فرق کی سب سے ممکنہ بنیادی وجہ کیا ہے؟

**سب سے ممکنہ بنیادی وجہ کیا ہے؟**

- A) System prompt میں keyword-sensitive instructions موجود ہیں جو “account” جیسے الفاظ کی بنیاد پر رویے کو موڑتی ہیں، جس سے غیر ارادی tool-selection patterns پیدا ہوتے ہیں۔ **[درست]**
- B) Model کی base training “account” کی اصطلاح اور customer سے متعلق operations کے درمیان ایسی associations پیدا کرتی ہے جو tool descriptions پر غالب آ جاتی ہیں۔
- C) Model کو multi-concept messages پر مزید training data کی ضرورت ہے اور اسے account اور order دونوں اصطلاحات والی examples پر fine-tune کیا جانا چاہیے۔
- D) Tool descriptions میں اضافی negative examples کی ضرورت ہے جو بتائیں کہ ہر tool کو کب استعمال نہیں کرنا ہے، تاکہ keyword سے پیدا ہونے والی اس الجھن کو روکا جا سکے۔

**A کیوں:** منظم keyword-driven pattern (78% بمقابلہ 93%) واضح طور پر system prompt میں موجود explicit routing logic کی نشاندہی کرتا ہے جو لفظ “account” پر ردعمل دیتی ہے اور agent کو customer سے متعلق tools کی طرف موڑتی ہے۔ چونکہ tool descriptions پہلے ہی واضح ہیں، یہ فرق prompt-level instructions کی طرف اشارہ کرتا ہے جو غیر ارادی behavioral steering پیدا کر رہی ہیں۔

---

## سوال 57 (Scenario: Customer Support Agent)

**صورتحال:** Production logs سے پتا چلتا ہے کہ جب users orders کے بارے میں پوچھتے ہیں (مثلاً، “میرا order #12345 چیک کریں”) تو agent اکثر `lookup_order` کے بجائے `get_customer` کو call کرتا ہے۔ دونوں tools کی descriptions مختصر ترین ہیں (“Gets customer information” / “Gets order details”) اور دونوں ملتے جلتے identifier formats قبول کرتے ہیں۔ Tool selection کی reliability بہتر بنانے کا سب سے مؤثر پہلا قدم کیا ہے؟

**سب سے مؤثر پہلا قدم کیا ہے؟**

- A) ایک routing layer implement کریں جو ہر turn سے پہلے user input کا تجزیہ کرے اور detected keywords اور ID patterns کی بنیاد پر درست tool پہلے سے منتخب کرے۔
- B) دونوں tools کو ایک واحد `lookup_entity` میں یکجا کریں جو کوئی بھی identifier قبول کرے اور اندرونی طور پر فیصلہ کرے کہ کس backend کو query کرنا ہے۔
- C) System prompt میں درست tool selection patterns دکھانے والی few-shot examples شامل کریں، جن میں 5–8 examples order سے متعلق queries کو `lookup_order` کی طرف route کریں۔
- D) ہر tool کی description کو وسعت دیں تاکہ اس میں input formats، example queries، edge cases، اور حدود شامل ہوں جو وضاحت کریں کہ اسے ملتے جلتے tools کے مقابلے میں کب استعمال کرنا ہے۔ **[درست]**

**D کیوں:** Tool descriptions کو input formats، example queries، edge cases اور واضح حدود کے ساتھ وسعت دینا براہ راست بنیادی وجہ کو ٹھیک کرتا ہے—مختصر ترین descriptions جو LLM کو ملتے جلتے tools میں فرق کرنے کے لیے کافی معلومات نہیں دیتیں۔ یہ کم محنت اور زیادہ اثر والا پہلا قدم ہے جو اس بنیادی mechanism کو بہتر بناتا ہے جسے LLM tool selection کے لیے استعمال کرتا ہے۔

---

## سوال 58 (Scenario: Customer Support Agent)

**صورتحال:** آپ اپنے support agent کے لیے agent loop implement کر رہے ہیں۔ ہر Claude API call کے بعد آپ کو فیصلہ کرنا ہوتا ہے کہ loop جاری رکھیں (requested tools چلائیں اور Claude کو دوبارہ call کریں) یا رک جائیں (customer کو حتمی جواب پیش کریں)۔ یہ فیصلہ کس چیز سے ہوتا ہے؟

**یہ فیصلہ کس چیز سے ہوتا ہے؟**

- A) Claude کے response میں `stop_reason` field چیک کریں—اگر یہ `tool_use` ہو تو جاری رکھیں اور اگر `end_turn` ہو تو رک جائیں۔ **[درست]**
- B) Claude کے text کو “میرا کام ہو گیا” یا “کیا میں کسی اور چیز میں مدد کر سکتا ہوں؟” جیسے جملوں کے لیے parse کریں—natural language signals task کی تکمیل کی نشاندہی کرتے ہیں۔
- C) زیادہ سے زیادہ iteration count (مثلاً، 10 calls) مقرر کریں اور اس تک پہنچنے پر رک جائیں، قطع نظر اس کے کہ Claude مزید کام کی ضرورت ظاہر کرے یا نہیں۔
- D) چیک کریں کہ response میں assistant text content موجود ہے یا نہیں—اگر Claude نے وضاحتی text generate کیا ہے تو loop ختم ہو جانا چاہیے۔

**A کیوں:** `stop_reason` loop control کے لیے Claude کا واضح structured signal ہے: `tool_use` ظاہر کرتا ہے کہ Claude ایک tool چلانا اور اس کے نتائج واپس لینا چاہتا ہے، جبکہ `end_turn` ظاہر کرتا ہے کہ Claude نے اپنا response مکمل کر لیا ہے اور loop ختم ہو جانا چاہیے۔

---

## سوال 59 (Scenario: Customer Support Agent)

**صورتحال:** Production logs سے پتا چلتا ہے کہ agent آپ کے MCP tools کے outputs کی غلط تشریح کرتا ہے: `get_customer` سے Unix timestamps، `lookup_order` سے ISO 8601 تاریخیں، اور numeric status codes (1=pending، 2=shipped)۔ کچھ tools third-party MCP servers ہیں جن میں آپ ترمیم نہیں کر سکتے۔ Data format normalization کی کونسی approach سب سے زیادہ maintainable ہے؟

**کونسی approach سب سے زیادہ maintainable ہے؟**

- A) Tool outputs کو intercept کرنے اور agent کے process کرنے سے پہلے formatting transformations لاگو کرنے کے لیے PostToolUse hook استعمال کریں۔ **[درست]**
- B) جن tools پر آپ کا کنٹرول ہے ان میں ترمیم کریں تاکہ وہ human-readable formats واپس کریں، اور third-party tools کے لیے wrappers بنائیں۔
- C) ایک `normalize_data` tool بنائیں جسے agent ہر data retrieval کے بعد values کو transform کرنے کے لیے call کرے۔
- D) System prompt میں تفصیلی format documentation شامل کریں جو ہر tool کے data conventions کی وضاحت کرے۔

**A کیوں:** PostToolUse hook تمام tool outputs کو—third-party MCP server data سمیت—agent کے process کرنے سے پہلے intercept اور normalize کرنے کے لیے ایک مرکزی، deterministic مقام فراہم کرتا ہے۔ یہ زیادہ maintainable ہے کیونکہ transformations code میں رہتی ہیں اور یکساں طور پر لاگو ہوتی ہیں، بجائے اس کے کہ LLM کی تشریح پر انحصار کیا جائے۔

---

## سوال 60 (Scenario: Customer Support Agent)

**صورتحال:** Production logs سے پتا چلتا ہے کہ agent کبھی کبھار `get_customer` چن لیتا ہے جبکہ `lookup_order` زیادہ موزوں ہوتا، خاص طور پر “مجھے اپنی حالیہ خریداری میں مدد چاہیے” جیسی مبہم queries میں۔ آپ tool selection بہتر بنانے کے لیے system prompt میں few-shot examples شامل کرنے کا فیصلہ کرتے ہیں۔ کونسی approach اس مسئلے کو سب سے مؤثر طریقے سے حل کرتی ہے؟

**کونسی approach سب سے مؤثر ہے؟**

- A) ہر tool description میں مبہم cases کا احاطہ کرنے والی واضح “کب استعمال کریں” اور “کب استعمال نہ کریں” رہنمائی شامل کریں۔
- B) Tool کے لحاظ سے گروپ کی گئی examples شامل کریں—تمام `get_customer` scenarios ایک ساتھ، پھر تمام `lookup_order` scenarios۔
- C) مبہم scenarios کو ہدف بنانے والی 4–6 examples شامل کریں، ہر ایک کے ساتھ یہ وجہ کہ ممکنہ متبادلات کے مقابلے میں ایک tool کیوں چنا گیا۔ **[درست]**
- D) ہر tool کے عام scenarios کے لیے درست tool choice دکھانے والی واضح، غیر مبہم requests کی 10–15 examples شامل کریں۔

**C کیوں:** Few-shot examples کو انہی مخصوص مبہم scenarios پر مرکوز کرنا جہاں errors ہوتی ہیں، اور واضح وجہ بتانا کہ ایک tool متبادلات سے کیوں بہتر ہے، model کو edge cases کے لیے درکار تقابلی فیصلہ سازی کا عمل سکھاتا ہے۔ یہ generic examples یا declarative rules سے زیادہ مؤثر ہے۔

---

# Scenario 7 کے مشق سوالات: Conversational AI Architecture Patterns

## سوال 61

**صورتحال:** آپ کے `remove_team_member` tool میں execution سے پہلے اثرات کا preview کرنے کے لیے `dry_run: boolean` parameter ہے۔ Production monitoring سے معلوم ہوتا ہے کہ agent براہ راست `dry_run=false` کے ساتھ call کر کے preview step کو bypass کرتا ہے۔ آپ کو یہ یقینی بنانا ہے کہ ہر deletion سے پہلے ایک preview ہو جسے user نے explicitly confirm کیا ہو۔

**سب سے قابل اعتماد approach کونسی ہے؟**

- A) Server-side validation شامل کریں جو `dry_run=false` صرف اسی وقت allow کرے جب پچھلے 60 seconds میں یکساں parameters کے ساتھ `dry_run=true` call ہوئی ہو۔
- B) Tool کو confirmation کی ضرورت کے طور پر annotate کریں اور orchestration layer کو configure کریں کہ annotated tools کو calls forward کرنے سے پہلے user کی approval مانگے۔
- C) Tool description میں تفصیلی instructions اور few-shot examples شامل کریں جن میں agent سے مطالبہ ہو کہ وہ ہمیشہ پہلے `dry_run=true` سے call کرے۔
- D) دو tools سے replace کریں: `preview_remove_member` impact details اور ایک single-use confirmation token واپس کرتا ہے؛ `execute_remove_member` کو وہ token درکار ہے، execution کو preview سے bind کرتا ہے۔ **[درست]**

**D کیوں:** Token-binding approach سے یہ architecturally ناممکن ہو جاتا ہے کہ پہلے preview کے بغیر execution ہو — execute tool کو literally وہ token چاہیے جو صرف preview tool ہی generate کر سکتا ہے۔ یہ واحد approach ہے جو LLM instructions کی پابندی (C)، timing heuristics (A)، یا orchestration infrastructure (B) پر انحصار کے بجائے code level پر constraint enforce کرتی ہے۔

---

## سوال 62

**صورتحال:** Production monitoring سے معلوم ہوتا ہے کہ آپ کا `search_catalog` tool 12% وقت fail ہوتا ہے: 8% network timeouts ہیں جو retry پر کامیاب ہوتے ہیں، اور 4% query syntax errors ہیں جو کبھی کامیاب نہیں ہوتے۔ فی الحال دونوں error types یکساں طریقے سے return ہوتے ہیں، جس سے بے فائدہ retries ہوتی ہیں۔

**آپ tool کی error handling کیسے modify کریں گے؟**

- A) System prompt میں few-shot examples شامل کریں جو demonstrate کریں کہ network errors اور syntax errors میں فرق کیسے کریں۔
- B) تمام errors پر uniformly exponential backoff retry logic apply کریں۔
- C) Tool کے اندر network timeouts کے لیے automatic retry with backoff implement کریں؛ syntax errors کو parameter validation details کے ساتھ فوری واپس کریں۔ **[درست]**
- D) تمام errors کو `retryable` boolean flag اور error type details کے ساتھ واپس کریں۔

**C کیوں:** Tool level پر transient errors کے لیے retries handle کرنا صحیح abstraction boundary ہے — tool کو error type کے بارے میں یقینی علم ہے اور وہ deterministic retry logic implement کر سکتا ہے بغیر agent پر انحصار کے کہ وہ flag (D) interpret کرے یا prompt instructions (A) follow کرے۔ Uniform backoff (B) syntax errors پر وقت ضائع کرتا ہے جو کبھی کامیاب نہیں ہوں گے۔

---

## سوال 63

**صورتحال:** Investment strategy کی گفتگو کے کئی turns میں، user نے کہا "میری risk tolerance بہت کم ہے" اور پھر "میں اپنے returns maximize کرنا چاہتا ہوں۔" اب وہ پوچھتا ہے: "مجھے کس چیز میں invest کرنا چاہیے؟"

**کونسا approach سب سے بہتر طریقے سے یقینی بناتا ہے کہ recommendation user کی اصل priority سے ہم آہنگ ہو؟**

- A) تضاد کو سامنے لائیں اور user سے پوچھیں کہ کونسی چیز زیادہ اہم ہے۔ **[درست]**
- B) دونوں scenarios کے لیے الگ الگ recommendations فراہم کریں۔
- C) سب سے حال میں بیان کی گئی preference کے ساتھ آگے بڑھیں۔
- D) تضاد کو حل کیے بغیر balanced portfolio تجویز کریں۔

**A کیوں:** جب user کی preferences براہ راست متضاد ہوں، تو تضاد سامنے لانا اور clarification مانگنا ہی واحد طریقہ ہے کہ recommendation user کے اصل ارادے سے ہم آہنگ ہو۔ Returns maximize کرنا اور low risk tolerance بنیادی طور پر ناقابل مطابقت اہداف ہیں جن کے لیے انسانی فیصلہ درکار ہے۔

---

## سوال 64

**صورتحال:** Users کئی conversation turns میں playlist preferences refine کرتے ہیں۔ User کے "مجھے jazz پسند ہے" کہنے کے دو messages بعد، Claude پوچھتا ہے "آپ کو کون سے genres پسند ہیں؟"

**سب سے زیادہ ممکنہ وجہ کیا ہے؟**

- A) Claude کو conversation memory برقرار رکھنے کے لیے vector database connection درکار ہے۔
- B) Model کی context window exceed ہو گئی ہے۔
- C) Claude API کو `session_id` parameter درکار ہے۔
- D) آپ کی application `messages` array میں پچھلے messages شامل نہیں کر رہی۔ **[درست]**

**D کیوں:** Claude کے پاس server-side memory نہیں ہے — ہر API call stateless ہے۔ ہر request کے `messages` array میں مکمل conversation history شامل کیے بغیر، Claude کے پاس پچھلے turns کا کوئی علم نہیں ہوتا۔ Vector databases (A) اور `session_id` (C) Claude کے architecture کا حصہ نہیں ہیں؛ دو messages کے exchange کے لیے context window overflow (B) ناممکن ہے۔

---

## سوال 65

**صورتحال:** 40 منٹ کے cooking session کے بعد، conversation 78,000 tokens تک پہنچ گئی ہے۔ History میں allergies، recipe scaling، clarified cooking terms، اور عمومی discussion شامل ہیں۔ آپ کو اہم معلومات محفوظ رکھتے ہوئے tokens کم کرنے ہیں۔

**کونسا approach preservation اور token reduction کے درمیان بہترین توازن رکھتا ہے؟**

- A) پوری conversation history کا خلاصہ کریں۔
- B) صرف سب سے حالیہ 20,000 tokens رکھیں۔
- C) اہم structured data (allergies، quantities، preferences) نکالیں، عمومی discussion کا خلاصہ کریں، اور حالیہ exchanges کو verbatim رکھیں۔ **[درست]**
- D) مکمل conversation externally store کریں اور semantic search کے ذریعے متعلقہ حصے retrieve کریں۔

**C کیوں:** Hybrid approach سب سے کم cost پر سب سے زیادہ valuable معلومات محفوظ رکھتی ہے۔ Allergies اور recipe quantities جیسے critical facts ایک compact structured block میں extract ہوتے ہیں (summarization کے دوران precision loss سے بچاتے ہوئے)، عمومی discussion summarize ہوتی ہے، اور حالیہ exchanges conversational coherence کے لیے verbatim رہتے ہیں۔ Options A اور B اہم dietary information کھو سکتے ہیں؛ D ایک cooking session کے لیے ضرورت سے زیادہ پیچیدہ ہے۔

---

## سوال 66

**صورتحال:** Users رپورٹ کرتے ہیں کہ طویل conversations میں assistant پہلے کے topics اور preferences کا حساب کھو دیتا ہے۔ آپ کی موجودہ implementation صرف آخری 25 message pairs رکھتی ہے۔

**سب سے مؤثر solution کیا ہے؟**

- A) Hybrid approach: پرانے messages کا خلاصہ کرتے ہوئے حالیہ messages verbatim رکھیں۔ **[درست]**
- B) مکمل conversation history پر vector similarity search۔
- C) Window کو 50 message pairs تک بڑھائیں۔
- D) ہر turn میں dropped messages کا خلاصہ کریں اور running summary آگے جوڑیں۔

**A کیوں:** Hybrid approach مسئلے کے دونوں پہلوؤں کو حل کرتی ہے: exact recent context محفوظ رکھتی ہے (conversational coherence کے لیے اہم) جبکہ پہلے کی preferences کی compressed representation برقرار رکھتی ہے۔ Window بڑھانا (C) صرف اسی مسئلے کو ملتوی کرتا ہے۔ Vector search (B) اہم context کو miss کر سکتی ہے جو current query سے semantically مشابہ نہ ہو۔

---

## سوال 67

**صورتحال:** Users رپورٹ کرتے ہیں کہ جب conversations 50 turns سے زیادہ ہوتے ہیں تو latency بڑھ جاتی ہے اور costs بھی۔

**بنیادی وجہ کیا ہے؟**

- A) ہر API request کے ساتھ پوری conversation history شامل ہوتی ہے۔ **[درست]**
- B) Model gradually لمبے responses generate کرتا ہے۔
- C) History بڑھنے کے ساتھ database operations سست ہو جاتے ہیں۔
- D) Model زیادہ processing کی ضرورت والا internal user profile بناتا ہے۔

**A کیوں:** Claude کی API مکمل طور پر stateless ہے — ہر request کو `messages` array میں پوری conversation history شامل کرنی ہوتی ہے۔ جیسے جیسے conversations بڑھتی ہیں، ہر request زیادہ tokens لے جاتی ہے، جو directly processing latency اور cost دونوں بڑھاتا ہے۔ Model calls کے درمیان کوئی internal state نہیں رکھتا (D غلط ہے)۔

---

## سوال 68

**صورتحال:** تین مہینوں کے weekly sessions کے بعد، conversation history 85,000 tokens تک بڑھ گئی ہے۔ جب user پوچھتا ہے "ہم نے isolation کے theme کے بارے میں کیا نتیجہ اخذ کیا تھا؟"، تو assistant پچھلی discussions reference کرنے کے بجائے عام جوابات دیتا ہے۔

**سب سے مؤثر approach کیا ہے؟**

- A) Rolling window truncation۔
- B) Key conclusions capture کرتے ہوئے progressive summarization۔
- C) Relevant exchanges retrieve کرنے کے لیے semantic embeddings۔ **[درست]**
- D) Discussion conclusions mark کرنے کے لیے structured XML tags شامل کریں۔

**C کیوں:** Conversation history پر semantic search واحد approach ہے جو تین مہینوں کی discussion کو scale کر سکتی ہے جبکہ demand پر specific relevant exchanges surface کر سکتی ہے۔ Rolling window truncation (A) history کا بیشتر حصہ ضائع کر دے گی۔ Progressive summarization (B) discussions کو abstractions میں compress کرتی ہے، specific conclusions کھو دیتی ہے جن کے بارے میں users پوچھتے ہیں۔

---

## سوال 69

**صورتحال:** QA testing کے دوران، Claude پہلے 10–15 turns میں system prompt guidelines follow کرتا ہے، لیکن بعد کے responses میں deviation آ جاتی ہے۔ Conversation ابھی token limits کے اندر ہے۔

**بہترین solution کیا ہے؟**

- A) Behavioral guidelines کو پہلے user message میں منتقل کریں۔
- B) 20 turns کے بعد نئی conversation شروع کریں۔
- C) Conversation breakpoints پر guidelines reinforce کرنے والے user-role messages insert کریں۔ **[درست]**
- D) Non-compliant responses کو regenerate کرنے کے لیے post-response validation استعمال کریں۔

**C کیوں:** Behavioral reminders کا periodic injection instruction drift کا براہ راست مقابلہ کرتا ہے، history accumulate ہونے کے ساتھ regular intervals پر constraints re-establish کر کے۔ Guidelines کو پہلے user message میں منتقل کرنا (A) ان کا authority کم کرتا ہے۔ Post-response validation (D) corrective ہے نہ کہ preventive اور significant latency شامل کرتی ہے۔

---

## سوال 70

**صورتحال:** آپ کے AI tutor میں 2,800-token system prompt ہے جو teaching methodology اور adaptation rules define کرتا ہے۔ 12 turns کے بعد، assistant proficiency levels کو نظرانداز کرنا شروع کر دیتا ہے۔

**سب سے مؤثر fix کیا ہے؟**

- A) ہر 4–5 turns میں reminders inject کریں۔
- B) Verbose rules کو proficiency-level adaptation demonstrate کرنے والے few-shot examples سے replace کریں۔ **[درست]**
- C) Critical rules کو system prompt کے آخر میں رکھیں۔
- D) Responses evaluate کریں اور اگر difficulty level match نہ ہو تو regenerate کریں۔

**B کیوں:** Declarative rules والا 2,800-token system prompt drift کے لیے vulnerable ہے کیونکہ abstract rules ہر turn میں model سے reasoning کا تقاضا کرتے ہیں۔ Verbose rules کو concrete few-shot examples سے replace کرنا جو correct proficiency-level adaptation demonstrate کریں، model کو match کرنے کے لیے clear behavioral patterns دیتا ہے — یہ کئی turns میں abstract instructions سے زیادہ reliably follow ہوتا ہے۔

---

## سوال 71

**صورتحال:** آپ کے assistant کو enthusiastic tone برقرار رکھنا، اپنی reasoning explain کرنا، اور clarifying questions پوچھنے ہیں۔ یہ behavioral guidelines کہاں define ہونی چاہئیں؟

**یہ behavioral guidelines کہاں define ہونی چاہئیں؟**

- A) ہر user message سے پہلے prepend کریں۔
- B) System prompt میں۔ **[درست]**
- C) پہلے assistant message میں۔
- D) Environment variables میں۔

**B کیوں:** System prompt خاص طور پر پوری conversation میں apply ہونے والی persistent behavioral constraints اور guidelines کے لیے ڈیزائن کیا گیا ہے۔ ہر user message سے پہلے شامل کرنا (A) redundant overhead ہے۔ پہلا assistant message (C) unreliable ہے کیونکہ model اپنے پہلے statements سے deviate کر سکتا ہے۔ Environment variables (D) model کے behavior پر اثر نہیں ڈالتے۔

---

## سوال 72

**صورتحال:** Users repetitive response openings جیسے "یقیناً!" اور "میں مدد کرنے میں خوش ہوں!" رپورٹ کرتے ہیں۔

**سب سے مؤثر approach کیا ہے؟**

- A) Direct response opening کے ساتھ partial assistant message append کریں۔ **[درست]**
- B) Temperature setting کم کریں۔
- C) Greetings ہٹانے کے لیے responses کو post-process کریں۔
- D) System prompt میں ان phrases سے بچنے کی instructions شامل کریں۔

**A کیوں:** Assistant کے response کو direct جواب کی شروعات سے prefill کرنا generation level پر greeting patterns روکتا ہے — model prefill سے continue کرتا ہے بجائے نئے opening phrases generate کرنے کے۔ System prompt instructions (D) مدد کر سکتی ہیں لیکن کم reliable ہیں۔ Post-processing (C) ایک fragile workaround ہے۔ Temperature (B) randomness control کرتا ہے، specific phrase patterns نہیں۔

---

## سوال 73

**صورتحال:** ایک webhook آپ کے system کو notify کرتا ہے کہ user کا package ship ہو گیا ہے جبکہ user actively chat کر رہا ہے۔ آپ چاہتے ہیں کہ assistant اسے اگلے response میں naturally شامل کرے۔

**بہترین approach کیا ہے؟**

- A) Shipping status کو system prompt میں شامل کریں۔
- B) فوری synthetic user message بھیجیں۔
- C) ہر turn میں assistant کو status tool call کرنے پر مجبور کریں۔
- D) Status update کو اگلے user message کے prefix کے طور پر append کریں۔ **[درست]**

**D کیوں:** Status update کو اگلے user message کے prefix کے طور پر شامل کرنا flow کو interrupt کیے بغیر natural conversation boundary پر real-time context inject کرتا ہے۔ System prompt modify کرنا (A) session rebuild کی ضرورت ہے۔ Synthetic user message (B) natural dialogue flow کو disrupt کر سکتا ہے۔ ہر turn میں tool call force کرنا (C) اس وقت wasteful ہے جب events rare ہوں۔

---

## سوال 74

**صورتحال:** Users اکثر "پارٹی کے لیے venue book کریں" جیسے requests بھیجتے ہیں۔ Assistant 4+ clarifying questions پوچھتا ہے، جس سے 35% abandonment ہوتا ہے۔

**کونسا approach trade-off کو بہترین طریقے سے improve کرتا ہے؟**

- A) Hidden defaults کے ساتھ آگے بڑھیں۔
- B) تمام clarifying questions ایک compound message میں پوچھیں۔
- C) Assumptions explicitly بیان کریں اور corrections مدعو کرتے ہوئے آگے بڑھیں۔ **[درست]**
- D) Structured intake form استعمال کریں۔

**C کیوں:** Assumptions explicitly بیان کرنا اور آگے بڑھنا user کو فوری، مفید response دیتا ہے جبکہ غلط assumptions کو correct کرنے کی صلاحیت برقرار رکھتا ہے۔ Hidden defaults (A) user کو نہیں بتاتے کہ کیا assume کیا گیا۔ Compound question list (B) پھر بھی user سے upfront effort کا تقاضا کرتی ہے۔ Structured form (D) کم friction کی بجائے زیادہ شامل کرتا ہے۔

---

## سوال 75

**صورتحال:** آپ کا assistant contractor-persona system prompt استعمال کرتا ہے۔ ابتدائی turns rules follow کرتے ہیں، لیکن turn 7 تک assistant generic advice دیتا ہے۔ Conversation length صرف 2,500 tokens ہے۔

**سب سے زیادہ ممکنہ وجہ کیا ہے؟**

- A) System prompts صرف initial behavior establish کرتے ہیں۔
- B) Turns accumulate ہونے کے ساتھ model کی attention کمزور ہوتی ہے۔
- C) Accumulated assistant responses system prompt کے اثر کو dilute کرتے ہیں۔ **[درست]**
- D) System prompt صرف ایک بار بھیجا جاتا ہے۔

**C کیوں:** جیسے جیسے conversation history میں assistant responses جمع ہوتے ہیں، system prompt کے behavioral constraints کو reflect کرنے والے text کا proportion بڑھتے ہوئے assistant-generated content کے relative کم ہوتا جاتا ہے۔ Model چھوٹے token lengths پر بھی system prompt instructions کے بجائے اپنے پہلے outputs کے patterns کو زیادہ follow کرتا ہے، drift کو compound کرتا ہے۔

---

## سوال 76

**صورتحال:** Users مبہم requests کرتے ہیں جیسے "کیا آپ report میں مدد کر سکتے ہیں؟" Assistant کئی سوالات پوچھ کر respond کرتا ہے (کون سی report؟ کیا مدد؟ deadline کیا ہے؟)، جس سے 40% abandonment ہوتا ہے۔

**بہترین solution کیا ہے؟**

- A) Reasonable assumptions کریں، انہیں explicitly بیان کریں، اور adjustments کی پیشکش کریں۔ **[درست]**
- B) Respond کرنے سے پہلے smaller model کے ساتھ ambiguity classify کریں۔
- C) Assumptions بیان کیے بغیر predefined interpretations استعمال کریں۔
- D) Assistant کو ہر turn میں ایک clarifying question تک محدود کریں۔

**A کیوں:** Reasonable stated assumptions کے ساتھ آگے بڑھنا user کو informed اور in control رکھتے ہوئے back-and-forth کو مکمل طور پر ختم کرتا ہے۔ Silent predefined interpretations (C) users کو confuse کرتی ہیں جب response ان کے ارادے سے match نہ ہو۔ One-question limit (D) پھر بھی back-and-forth turns کی ضرورت ہے۔ Smaller classification model (B) core UX مسئلہ حل کیے بغیر latency اور infrastructure complexity شامل کرتا ہے۔

---

# عملی مشقیں

## Exercise 1: Multi-tool Agent with Escalation Logic

Goal: tool integration، structured errors، اور escalation کے ساتھ agent loop بنائیں۔

## Exercise 2: Configuring Claude Code for Team Development

Goal: CLAUDE.md، custom commands، path-specific rules، اور MCP servers configure کریں۔

## Exercise 3: Structured Data Extraction Pipeline

Goal: JSON schema، validation/retry loops، اور Message Batches API کے ساتھ extraction pipeline بنائیں۔

## Exercise 4: Designing and Debugging a Multi-agent Research Pipeline

Goal: subagent orchestration، explicit context passing، error propagation، اور source tracking implement کریں۔

---

# Appendix: Technologies and Concepts

| Technology | Key aspects |
|---|---|
| **Claude Agent SDK** | agent loops, `stop_reason`, hooks, `Task`, `allowedTools` |
| **MCP** | servers, tools, resources, `isError`, `.mcp.json` |
| **Claude Code** | CLAUDE.md, `.claude/rules/`, `.claude/commands/`, `.claude/skills/`, planning mode |
| **Claude Code CLI** | `-p`, `--output-format json`, `--json-schema` |
| **Claude API** | `tool_use`, `tool_choice`, `stop_reason`, `max_tokens` |
| **Message Batches API** | 50% savings, 24-hour window, `custom_id` |
| **JSON Schema** | required/optional, nullable, enum values |
| **Few-shot prompting** | ambiguous scenarios کے لیے examples |
| **Prompt chaining** | sequential decomposition |
| **Context window** | token budget, lost-in-the-middle |
| **Confidence calibration** | field-level scoring, stratified sampling |

---

# Out-of-Scope Topics

یہ موضوعات امتحان میں شامل نہیں ہیں:

- Claude models کی fine-tuning
- Authentication، billing، یا account management
- مخصوص programming languages کی تفصیلی implementation
- MCP servers کی hosting/infrastructure
- Claude کی internal architecture یا model weights
- Constitutional AI، RLHF، یا safety training
- Embeddings یا vector databases کی implementation details
- Computer use / browser automation
- Vision / image analysis
- Streaming API یا SSE
- Rate limiting اور detailed API cost calculations
- OAuth اور API key rotation details
- Cloud-provider-specific configs
- Performance benchmarks
- Prompt caching implementation details
- Token counting algorithms

---

# Preparation Recommendations

1. Claude Agent SDK کے ساتھ ایک agent بنائیں
2. Claude Code کو real project پر configure کریں
3. MCP tools design اور test کریں
4. Data extraction pipeline بنائیں
5. Prompt engineering practice کریں
6. Context management patterns سیکھیں
7. Escalation اور human-in-the-loop workflows سمجھیں
8. Practice exam حل کریں

---

<!-- claude-guides-cta -->
> **آن لائن مشق کریں:** Claude کے پانچوں سرٹیفکیشن امتحانات کے لیے مفت مشقی سوالات اور ٹائمڈ امتحانات [claude-guides.com](https://claude-guides.com/ur/) پر · [60 سوالات کا عملی ٹیسٹ](https://claude-guides.com/practice/?lang=ur#/ccar-f-practical)
