# شهادة Claude Certified Architect — Foundations

## دليل الدراسة (بناءً على دليل الاختبار الرسمي)

<!-- claude-guides-cta -->
> **تدرّب عبر الإنترنت:** أسئلة تدريبية مجانية واختبارات موقوتة لامتحانات شهادات Claude الخمسة كلها على [claude-guides.com](https://claude-guides.com/ar/?utm_source=github&utm_medium=study_guide&utm_campaign=guide_ar)

---

## المقدمة

تؤكد شهادة **Claude Certified Architect — Foundations** أن المتخصص قادر على اتخاذ قرارات موازنة سليمة عند تنفيذ حلول واقعية مبنية على Claude. يقيّم الاختبار المعرفة الأساسية بـ Claude Code وClaude Agent SDK وClaude API وModel Context Protocol (MCP)، وهي التقنيات المحورية لبناء تطبيقات إنتاجية باستخدام Claude.

تعتمد أسئلة الاختبار على سيناريوهات صناعية واقعية: بناء أنظمة وكيلة لخدمة العملاء، وتصميم خطوط بحث متعددة الوكلاء، ودمج Claude Code في CI/CD، وإنشاء أدوات إنتاجية للمطورين، واستخراج بيانات منظمة من مستندات غير منظمة.

---

## المرشح المستهدف

المرشح المثالي هو **معماري حلول** يصمم ويطلق تطبيقات إنتاجية باستخدام Claude. ينبغي أن تكون لديك خبرة عملية لا تقل عن 6 أشهر في:

- **Claude Agent SDK** — تنسيق عدة وكلاء، والتفويض إلى وكلاء فرعيين، وتكامل الأدوات، وخطافات دورة الحياة
- **Claude Code** — ملفات CLAUDE.md، وخوادم MCP، ومهارات الوكيل، ووضع التخطيط
- **Model Context Protocol (MCP)** — الأدوات والموارد لتكامل الأنظمة الخلفية
- **هندسة المطالبات** — مخططات JSON، وأمثلة few-shot، وقوالب استخراج البيانات
- **نوافذ السياق** — العمل مع المستندات الطويلة، وتمرير السياق بين عدة وكلاء
- **خطوط CI/CD** — مراجعة الكود الآلية، وتوليد الاختبارات
- **التصعيد والموثوقية** — معالجة الأخطاء، وإدخال الإنسان في الحلقة

---

## صيغة الاختبار

| البند | القيمة |
|---|---|
| نوع السؤال | اختيار من متعدد (إجابة صحيحة واحدة من 4) |
| نظام الدرجات | من 100 إلى 1000، ودرجة النجاح **720** |
| عقوبة التخمين | لا توجد (أجب عن كل الأسئلة!) |
| السيناريوهات | 4 من أصل 6 سيناريوهات محتملة (يتم اختيارها عشوائيًا) |

---

## محتوى الاختبار: 5 مجالات

| المجال | الوزن |
|---|---|
| 1. بنية الوكلاء والتنسيق | **27%** |
| 2. تصميم الأدوات وتكامل MCP | **18%** |
| 3. إعداد Claude Code وسير العمل | **20%** |
| 4. هندسة المطالبات والمخرجات المنظمة | **20%** |
| 5. إدارة السياق والموثوقية | **15%** |

---

## سيناريوهات الاختبار

### السيناريو 1: وكيل خدمة العملاء
تبني وكيلًا للتعامل مع عمليات الإرجاع، ونزاعات الفوترة، ومشكلات الحساب باستخدام Claude Agent SDK. يستخدم الوكيل أدوات MCP مثل (`get_customer`, `lookup_order`, `process_refund`, `escalate_to_human`). الهدف هو تحقيق أكثر من 80% من حل المشكلات من أول تواصل، مع التصعيد المناسب.

### السيناريو 2: توليد الكود باستخدام Claude Code
تستخدم Claude Code لتسريع التطوير: توليد الكود، وإعادة الهيكلة، والتصحيح، والتوثيق. تحتاج إلى دمجه مع أوامر slash مخصصة وإعدادات CLAUDE.md، وفهم متى تستخدم وضع التخطيط.

### السيناريو 3: نظام بحث متعدد الوكلاء
يفوض وكيل منسّق المهام إلى وكلاء فرعيين متخصصين: بحث الويب، وتحليل المستندات، والتركيب، وتوليد التقارير. يجب أن ينتج النظام تقارير كاملة مع الاستشهادات.

### السيناريو 4: أدوات إنتاجية المطورين
يساعد الوكيل المهندسين على استكشاف قواعد كود غير مألوفة، وتوليد كود نمطي، وأتمتة المهام الروتينية. تُستخدم الأدوات المدمجة (Read, Write, Bash, Grep, Glob) وخوادم MCP.

### السيناريو 5: Claude Code للتكامل المستمر
دمج Claude Code في خط CI/CD لمراجعات الكود الآلية، وتوليد الاختبارات، وتقديم ملاحظات على طلبات السحب. يجب تصميم المطالبات لتقليل الإيجابيات الكاذبة.

### السيناريو 6: استخراج البيانات المنظمة
يستخرج النظام معلومات من مستندات غير منظمة، ويتحقق من المخرجات باستخدام مخططات JSON، ويحافظ على دقة عالية. يجب أن يتعامل بشكل صحيح مع الحالات الحدية.

---

# التوثيق الرسمي

| المورد | الرابط |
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

# الجزء الأول: الأسس النظرية

يغطي هذا الجزء كل النظرية التي تحتاجها لاجتياز الاختبار بنجاح. تم تنظيم المادة حسب التقنيات والمفاهيم بدلًا من مجالات الاختبار، لأن ذلك يساعدك على بناء فهم أعمق لكل موضوع.

---

# الفصل 1: Claude API — أساسيات التفاعل مع النموذج

> التوثيق: [Messages API](https://platform.claude.com/docs/en/api/messages) | [Prompt Engineering](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/overview)

## 1.1 بنية طلب API

يتبع Claude API نموذج طلب–استجابة. يتضمن كل طلب إلى Claude Messages API ما يلي:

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

**الحقول الأساسية:**
- `model` — اختيار النموذج (`claude-opus-5-6`, `claude-sonnet-5-6`, `claude-haiku-5-5`)
- `max_tokens` — الحد الأقصى لعدد الرموز في الاستجابة
- `system` — مطالبة النظام (تحدد سلوك النموذج)
- `messages` — سجل المحادثة (**يجب إرسال السجل الكامل** للحفاظ على الاتساق)
- `tools` — تعريفات الأدوات المتاحة
- `tool_choice` — استراتيجية اختيار الأداة

## 1.2 أدوار الرسائل

تستخدم مصفوفة `messages` دورين حواريين بالإضافة إلى دور توجيهي واحد:
- `user` — رسائل المستخدم، بما في ذلك نتائج الأدوات (تُرسل ككتلة محتوى `tool_result` ضمن رسالة بدور `user`، وليست دورًا منفصلاً باسم `tool`)
- `assistant` — ردود النموذج (تُدرج عند إرسال السجل)، بما في ذلك طلبات استخدام الأدوات (كتل محتوى `tool_use`)
- `system` — يمكن تعيينه عبر الحقل العلوي `system` (يسري من الدور الأول) أو ضمن `messages` كـ `{"role": "system", ...}` (يسري من تلك النقطة فصاعدًا، وفق قواعد وضع محددة — انظر أدناه)

نتائج الأدوات لا تُرسل كرسالة بدور `"tool"`. بل تُرسل كرسالة بدور `user` يتضمن محتواها كتلة محتوى `tool_result`:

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

يمكن لـ `system` أن يظهر أيضًا كدور مباشرة ضمن مصفوفة `messages`، وليس فقط عبر معامل `system` العلوي. الهدف من ذلك هو إضافة تعليمات في منتصف المحادثة دون إبطال البادئة المخزنة مؤقتًا (cached prefix) من الحقل العلوي `system`. ولهذا الأسلوب قواعد وضع محددة:
- يجب أن يأتي مباشرة بعد دور `user` (بما في ذلك دور يحتوي على كتل `tool_result`) أو دور `assistant` ينتهي باستخدام أداة من جهة الخادم (server tool use).
- يجب أن يسبق دور `assistant` أو أن يكون آخر عنصر في المصفوفة.
- لا يمكن أن يقع بين كتلة `tool_use` ونتيجتها `tool_result` — فعل ذلك يُرجع خطأ 400.
- رسائل `system` اللاحقة (بما في ذلك تلك التي تظهر في منتصف المحادثة) لها الأولوية على الرسائل السابقة وعلى الحقل العلوي `system` بالنسبة للأدوار التالية.

**مهم جدًا:** في كل طلب API يجب إرسال **سجل المحادثة الكامل**. لا يحتفظ النموذج بالحالة بين الطلبات، فكل استدعاء مستقل.

## 1.3 حقل `stop_reason` في الاستجابة

تتضمن استجابة Claude API الحقل `stop_reason`، وهو يوضح سبب توقف النموذج عن التوليد:

| القيمة | الوصف | الإجراء |
|---|---|---|
| `"end_turn"` | أنهى النموذج استجابته | اعرض النتيجة للمستخدم |
| `"tool_use"` | يريد النموذج استدعاء أداة | نفذ الأداة وأعد النتيجة |
| `"max_tokens"` | تم الوصول إلى حد الرموز | الاستجابة مبتورة؛ قد تحتاج إلى زيادة الحد |
| `"stop_sequence"` | تمت مصادفة تسلسل إيقاف | عالجه حسب منطق تطبيقك |
| `"pause_turn"` | أوقفت أداة خادم طويلة التشغيل الدور مؤقتًا | أعد إرسال الاستجابة كما هي ليواصل Claude |
| `"refusal"` | رفضت مصنفات الأمان الطلب | لا تعد المحاولة بالمدخل نفسه؛ افحص `stop_details` |
| `"model_context_window_exceeded"` | امتلأت نافذة السياق | قلّص السياق أو لخّصه، ثم تابع |

في الأنظمة الوكيلة، أهم قيمتين هما `"tool_use"` و`"end_turn"` لأنهما تتحكمان في حلقة الوكيل.

## 1.4 مطالبة النظام

مطالبة النظام هي تعليمات خاصة تحدد السياق والقواعد السلوكية. وهي:
- ليست جزءًا من مصفوفة `messages`؛ تُمرر منفصلة في الحقل `system`
- لها أولوية على رسائل المستخدم
- تُحمّل مرة واحدة وتُطبق طوال المحادثة
- تُستخدم لتعريف الدور والقيود وصيغة الإخراج

**مهم للاختبار:** صياغة مطالبة النظام قد تنشئ ارتباطات غير مقصودة بالأدوات. مثلًا، تعليمة مثل “تحقق دائمًا من العميل” قد تجعل النموذج يفرط في استخدام `get_customer` حتى عندما لا يكون ذلك ضروريًا.

## 1.5 نافذة السياق

نافذة السياق هي إجمالي النص (بالرموز) الذي يستطيع النموذج معالجته دفعة واحدة. وتشمل:
- مطالبة النظام
- سجل الرسائل الكامل
- تعريفات الأدوات
- نتائج الأدوات

**مشكلات نافذة السياق الأساسية:**

1. **تأثير ضياع المعلومات في الوسط:** تعالج النماذج المعلومات في بداية المدخلات ونهايتها بموثوقية أكبر، وقد تفوت تفاصيل في الوسط. المعالجة: ضع المعلومات المهمة قرب البداية أو النهاية.

2. **تراكم نتائج الأدوات:** يضيف كل استدعاء أداة مخرجات إلى السياق. إذا كانت الأداة ترجع أكثر من 40 حقلًا ولا يهم منها إلا 5، فمعظم السياق يُهدر.

3. **التلخيص التدريجي:** عند ضغط السجل، غالبًا ما تُفقد القيم الرقمية والنسب والتواريخ وتتحول إلى تعبيرات مبهمة مثل “تقريبًا” و“نحو” و“بعض”.

---

# الفصل 2: الأدوات و`tool_use`

> التوثيق: [Tool Use](https://platform.claude.com/docs/en/agents-and-tools/tool-use/overview)

## 2.1 ما هو `tool_use`

`tool_use` آلية تسمح لـ Claude باستدعاء وظائف خارجية. النموذج لا يشغل الكود مباشرة، بل يولد طلب استدعاء أداة منظمًا؛ ثم ينفذ كودك ذلك الطلب ويرجع النتيجة.

## 2.2 تعريف الأداة

تُعرّف كل أداة باستخدام مخطط JSON:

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

**نقاط مهمة جدًا في وصف الأداة:**

1. **الوصف هو آلية الاختيار الأساسية.** يختار نموذج اللغة الأدوات بناءً على أوصافها. الأوصاف المختصرة مثل “يجلب معلومات العميل” تؤدي إلى أخطاء عند تداخل الأدوات.

2. **ضمّن في الوصف:**
   - ما الذي تفعله الأداة وما الذي ترجعه
   - صيغ الإدخال وقيم أمثلة
   - الحالات الحدية والقيود
   - متى تستخدم هذه الأداة مقارنة بالبدائل المشابهة

3. **تجنب** الأوصاف المتطابقة أو المتداخلة بين الأدوات. إذا كان `analyze_content` و`analyze_document` يملكان أوصافًا شبه متطابقة، فسوف يخلط النموذج بينهما.

4. **الأدوات المدمجة مقابل أدوات MCP:** قد يفضل الوكلاء الأدوات المدمجة (Read, Grep) على أدوات MCP ذات الوظائف المشابهة. لمنع ذلك، قوِّ أوصاف أدوات MCP، وابرز المزايا المحددة أو البيانات الفريدة أو السياق الذي لا تستطيع الأدوات المدمجة توفيره.

## 2.3 معامل `tool_choice`

يتحكم `tool_choice` في كيفية اختيار النموذج للأدوات:

| القيمة | السلوك | متى تستخدمه |
|---|---|---|
| `{"type": "auto"}` | يقرر النموذج هل يستدعي أداة أم يجيب نصيًا | الافتراضي في معظم الحالات |
| `{"type": "any"}` | **يجب** على النموذج استدعاء أداة ما | عندما تحتاج إلى إخراج منظم مضمون |
| `{"type": "tool", "name": "extract_metadata"}` | **يجب** على النموذج استدعاء أداة محددة | عندما تحتاج إلى خطوة أولى/ترتيب تنفيذ مضمون |

**سيناريوهات مهمة:**
- `tool_choice: "any"` + أدوات استخراج متعددة → يختار النموذج أفضل أداة، لكنك تحصل على إخراج منظم على أي حال
- الاختيار الإجباري → عندما يجب ضمان إجراء أول محدد (مثل `extract_metadata` قبل الإثراء)
- `{"type": "none"}` → تبقى الأدوات معرّفة لكن النموذج يجيب نصيًا

> **ملاحظة (التوثيق الحالي):** يختبر الامتحان `auto` و`any` والاختيار الإجباري كما سبق. في أحدث النماذج (Claude Opus 5.6/5.5، وSonnet 5.6/5.5، وFable 5.2/5.1) يرفض API الخيارين `any` و`tool` الإجباري بخطأ 400؛ وهناك تحصل على إخراج منظم مضمون من أدوات `strict: true` أو من `output_config.format`.

## 2.4 مخططات JSON للمخرجات المنظمة

استخدام `tool_use` مع مخططات JSON هو **أوثق طريقة** للحصول على إخراج منظم من Claude. ومع `strict: true` على الأداة (أو مخرجات JSON عبر `output_config.format`) فهو:
- يضمن JSON صحيحًا نحويًا (لا أقواس ناقصة ولا فواصل زائدة)
- يفرض البنية المطلوبة (الحقول المطلوبة موجودة)
- **لا** يضمن الصحة الدلالية (قد تكون القيم خاطئة)

**تصميم المخطط — مبادئ أساسية:**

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

**قواعد تصميم المخطط:**
1. **الحقول المطلوبة مقابل الاختيارية:** اجعل الحقل مطلوبًا فقط إذا كانت المعلومة متاحة دائمًا. الحقول المطلوبة تدفع النموذج إلى اختلاق قيم عندما تكون البيانات مفقودة.
2. **الحقول القابلة للقيمة null:** استخدم `"type": ["string", "null"]` للمعلومات التي قد تكون غائبة. يستطيع النموذج إرجاع `null` بدلًا من الهلوسة.
3. **Enums مع `"other"`:** أضف `"other"` مع حقل تفاصيل لتجنب فقدان البيانات خارج الفئات المحددة مسبقًا.
4. **Enum `"unclear"`:** للحالات التي لا يستطيع فيها النموذج اختيار فئة بثقة؛ `"unclear"` الصادقة أفضل من فئة خاطئة.

## 2.5 الأخطاء النحوية مقابل الدلالية

| نوع الخطأ | مثال | التخفيف |
|---|---|---|
| **نحوي** | JSON غير صالح، نوع حقل خاطئ | `tool_use` مع مخطط JSON (يزيله) |
| **دلالي** | الإجماليات لا تتطابق، قيمة في حقل خاطئ، هلوسة | فحوصات تحقق، إعادة المحاولة مع تغذية راجعة، التصحيح الذاتي |

---

# الفصل 3: Claude Agent SDK — بناء الأنظمة الوكيلة

> التوثيق: [Agent SDK](https://code.claude.com/docs/en/agent-sdk/overview) | [Hooks](https://code.claude.com/docs/en/agent-sdk/hooks) | [Subagents](https://code.claude.com/docs/en/agent-sdk/subagents) | [Sessions](https://code.claude.com/docs/en/agent-sdk/sessions)

## 3.1 ما هي حلقة الوكيل

حلقة الوكيل هي النمط الأساسي لتنفيذ المهام ذاتيًا. النموذج لا يجيب فقط، بل ينفذ سلسلة من الإجراءات:

```
1. Send a request to Claude with tools
2. Receive a response
3. Check stop_reason:
   - "tool_use" -> execute the tool, append the result to history, go back to step 1
   - "end_turn" -> the task is complete, show the result to the user
4. Repeat until completion
```

**هذا نهج يقوده النموذج:** يقرر Claude الأداة التالية بناءً على السياق ونتائج الأدوات السابقة. وهذا يختلف عن أشجار القرار المبرمجة مسبقًا التي يكون فيها تسلسل الإجراءات ثابتًا.

**أنماط مضادة (تجنبها):**
- تحليل نص المساعد لاكتشاف الاكتمال (“Task completed”)
- استخدام حد تكرار اعتباطي (مثل `max_iterations=5`) كإشارة إيقاف أساسية
- التحقق مما إذا كان المساعد أنتج نصًا كإشارة اكتمال

**النهج الصحيح:** إشارة الاكتمال الموثوقة الوحيدة هي `stop_reason == "end_turn"`.

## 3.2 إعداد `AgentDefinition`

`AgentDefinition` هو كائن إعداد الوكيل في Claude Agent SDK:

```python
customer_support_agent = AgentDefinition(
    description="Handles customer requests for returns and order issues",
    prompt="You are a customer support agent...",
    tools=["mcp__support__get_customer", "mcp__support__lookup_order",
           "mcp__support__process_refund", "mcp__support__escalate_to_human"],
)
options = ClaudeAgentOptions(agents={"customer_support": customer_support_agent})
```

**المعاملات الأساسية:**
- `description` — تعريف الوكيل ووصفه
- `prompt` — مطالبة النظام مع التعليمات
- `tools` — قائمة الأدوات المسموحة (مبدأ أقل صلاحية)

## 3.3 نموذج المحور والأذرع: المنسق والوكلاء الفرعيون

عادة تُبنى البنية متعددة الوكلاء كطوبولوجيا محور وأذرع:

```
         Coordinator
        /     |      \
   Subagent1  Subagent2  Subagent3
    (search)   (analysis)   (synthesis)
```

**مسؤوليات المنسق:**
- تفكيك المهمة إلى مهام فرعية
- تحديد الوكلاء الفرعيين المطلوبين (اختيار ديناميكي)
- تفويض العمل للوكلاء الفرعيين
- تجميع النتائج والتحقق منها
- معالجة الأخطاء وإعادة المحاولة
- إيصال النتائج إلى المستخدم

**مبدأ حرج: الوكلاء الفرعيون لديهم سياق معزول.**
- **لا** يرث الوكلاء الفرعيون تلقائيًا سجل محادثة المنسق
- يجب أن يكون كل السياق المطلوب **مُمرَّرًا صراحةً** في مطالبة الوكيل الفرعي
- لا يتشارك الوكلاء الفرعيون الذاكرة بين الاستدعاءات
- تمر كل الاتصالات عبر المنسق (للملاحظة والتحكم في الأخطاء)

## 3.4 أداة `Task` لإنشاء الوكلاء الفرعيين

يتم إنشاء الوكلاء الفرعيين عبر أداة `Task`:

> **ملاحظة (التوثيق الحالي):** غيّر Claude Code في الإصدار v2.1.63 اسم الأداة إلى `Agent`، ويستخدم Agent SDK الاسم `Agent` أيضًا. لا يزال دليل الاختبار يسميها `Task`، لذا توقّع هذا الاسم في الامتحان.

```python
# The coordinator's allowedTools must include "Agent" ("Task" in the exam guide and before Claude Code v2.1.63)
options = ClaudeAgentOptions(
    allowed_tools=["Agent", "mcp__support__get_customer"],
    agents={"customer_support": customer_support_agent},
)
```

**تمرير السياق الصريح إلزامي:**

```
# Bad: the subagent has no context
Task: "Analyze the document"

# Good: full context in the prompt
Task: "Analyze the following document.
Document: [full document text]
Prior search results: [web search results]
Output format requirements: [schema]"
```

**الإنشاء المتوازي:** يستطيع المنسق استدعاء عدة `Task` في استجابة واحدة، فتعمل الوكلاء الفرعيون بالتوازي:

```
# One coordinator response contains:
Task 1: "Search for articles about X"
Task 2: "Analyze document Y"
Task 3: "Search for articles about Z"
# All three run concurrently
```

## 3.5 الخطافات في Agent SDK

تسمح الخطافات بالاعتراض والتحويل عند نقاط محددة في دورة حياة الوكيل.

**PostToolUse** يعترض نتيجة الأداة قبل تزويد النموذج بها:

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

**خطاف اعتراض الاستدعاء الصادر** يمنع الإجراءات التي تنتهك السياسة:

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

**الفرق الأساسي: الخطافات مقابل تعليمات المطالبة**

| الخاصية | الخطافات | تعليمات المطالبة |
|---|---|---|
| الضمان | **حتمي** (100%) | **احتمالي** (>90%، وليس 100%) |
| متى تُستخدم | قواعد الأعمال الحرجة، العمليات المالية، الامتثال | التفضيلات العامة، التوصيات، التنسيق |
| مثال | منع المبالغ المستردة فوق 500 دولار | “Try to solve before escalating” |

**القاعدة:** عندما يؤدي الفشل إلى عواقب مالية أو قانونية أو تتعلق بالسلامة، استخدم الخطافات لا المطالبات.

# الفصل 4: Model Context Protocol (MCP)

> التوثيق: [MCP](https://modelcontextprotocol.io/) | [Tools](https://modelcontextprotocol.io/specification/2026-07-28/server/tools) | [Resources](https://modelcontextprotocol.io/specification/2026-07-28/server/resources) | [Servers](https://modelcontextprotocol.io/docs/learn/server-concepts)

## 4.1 ما هو MCP

Model Context Protocol (MCP) هو بروتوكول مفتوح لربط الأنظمة الخارجية بـ Claude. يعرّف MCP ثلاثة أنواع أساسية من الموارد:

1. **Tools** — وظائف يستطيع الوكيل استدعاءها لتنفيذ إجراءات (عمليات CRUD، استدعاءات API، تنفيذ أوامر)
2. **Resources** — بيانات يستطيع الوكيل قراءتها كسياق (توثيق، مخططات قواعد بيانات، فهارس محتوى)
3. **Prompts** — قوالب مطالبات معدة مسبقًا للمهام الشائعة

## 4.2 خوادم MCP

خادم MCP هو عملية تنفذ بروتوكول MCP وتوفر أدوات/موارد. عند الاتصال بخادم MCP:
- يتم اكتشاف كل الأدوات تلقائيًا
- تكون أدوات كل الخوادم المتصلة متاحة في الوقت نفسه
- تحدد أوصاف الأدوات كيفية استخدام النموذج لها

## 4.3 إعداد خوادم MCP

**إعداد المشروع (`.mcp.json`)** — لاستخدام الفريق:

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

**نقاط أساسية:**
- يُخزن `.mcp.json` في جذر المشروع ويُدار ضمن نظام التحكم بالإصدارات
- تُستخدم متغيرات البيئة (`${GITHUB_TOKEN}`) للأسرار؛ لا تُحفظ الرموز نفسها في المستودع
- لا يحتاج خادم Atlassian (Jira وConfluence) إلى رمز في الملف؛ يسجّل كل شخص الدخول عبر OAuth باستخدام `/mcp`
- يكون متاحًا لكل المساهمين في المشروع

**إعداد المستخدم (`~/.claude.json`)** — للخوادم الشخصية/التجريبية:
- يُخزن في مجلد المنزل للمستخدم
- لا يُشارك عبر نظام التحكم بالإصدارات
- مناسب للتجارب الشخصية والاختبار

**اختيار الخوادم:**
- للتكاملات القياسية (Jira، GitHub، Slack)، فضّل خوادم MCP المجتمعية الحالية
- ابنِ خوادمك الخاصة فقط لسير العمل الفريدة الخاصة بالفريق

## 4.4 راية `isError` في MCP

عندما تواجه أداة MCP خطأ، تستخدم `isError: true` في الاستجابة. هذا يشير للوكيل إلى أن الاستدعاء فشل.

**خطأ منظم (جيد):**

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

**خطأ عام (نمط مضاد):**

```json
{
  "isError": true,
  "content": [{"type": "text", "text": "Operation failed"}]
}
```

الخطأ العام لا يعطي الوكيل أي معلومات لاتخاذ القرار: هل يعيد المحاولة، أم يغير الاستعلام، أم يصعّد؟

## 4.5 موارد MCP

الموارد هي بيانات يستطيع الوكيل طلبها للحصول على سياق دون تنفيذ إجراءات:

- فهارس المحتوى (مثل قائمة بكل مهام المشروع أو تنقل هرمي)
- مخططات قواعد البيانات (لفهم بنية البيانات)
- التوثيق (مراجع API، أدلة داخلية)
- ملخصات القضايا/المهام

**ميزة الموارد:** لا يحتاج الوكيل إلى استدعاءات أدوات استكشافية لفهم البيانات الموجودة. يقدّم المورد “خريطة” فورية.

---

# الفصل 5: Claude Code — الإعداد وسير العمل

> التوثيق: [Claude Code](https://code.claude.com/docs/en/overview) | [Memory / CLAUDE.md](https://code.claude.com/docs/en/memory) | [Skills](https://code.claude.com/docs/en/skills) | [MCP](https://code.claude.com/docs/en/mcp) | [Hooks](https://code.claude.com/docs/en/hooks) | [Sub-agents](https://code.claude.com/docs/en/sub-agents) | [GitHub Actions](https://code.claude.com/docs/en/github-actions) | [Headless](https://code.claude.com/docs/en/headless)

## 5.1 هرمية CLAUDE.md

CLAUDE.md هو ملف أو ملفات التعليمات الخاصة بـ Claude Code. توجد هرمية من ثلاثة مستويات:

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

**خطأ شائع:** لا يحصل عضو فريق جديد على تعليمات المشروع لأنها وُضعت في `~/.claude/CLAUDE.md` (مستوى المستخدم) بدلًا من `.claude/CLAUDE.md` (مستوى المشروع).

## 5.2 صيغة `@path` (استيراد الملفات)

يمكن أن يشير CLAUDE.md إلى ملفات خارجية باستخدام `@path`، مما يجعل الإعداد معياريًا:

```markdown
# Project CLAUDE.md

Coding standards are described in @./standards/coding-style.md
Test requirements are in @./standards/testing-requirements.md
Project overview is in @README.md and dependencies are in @package.json
```

**قواعد `@path`:**
- استخدم `@` مباشرة قبل مسار الملف (دون مسافة)
- المسارات النسبية والمطلقة مدعومة
- تُحل المسارات النسبية بالنسبة للملف الذي يحتوي على الاستيراد
- يمكن للملفات المستوردة أن تستورد ملفات أخرى، حتى عمق أربع قفزات

يساعد ذلك على تجنب التكرار ويتيح لكل حزمة تضمين المعايير ذات الصلة فقط.

## 5.3 مجلد `.claude/rules/`

`.claude/rules/` بديل عن ملف CLAUDE.md ضخم، ويستخدم لتنظيم القواعد حسب الموضوع:

```
.claude/rules/
  testing.md          -- testing conventions
  api-conventions.md  -- API conventions
  deployment.md       -- deployment rules
  react-patterns.md   -- React patterns
```

**الميزة الأساسية: YAML frontmatter مع `paths` للتحميل الشرطي:**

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

**كيف يعمل:**
- تُحمّل القاعدة **فقط** عندما يقرأ Claude ملفًا يطابق نمط `paths` أو يكتبه أو يحرره
- هذا يوفر السياق والرموز لأن القواعد غير ذات الصلة لا تُحمّل
- تتيح أنماط Glob تطبيق الاصطلاحات حسب نوع الملف بغض النظر عن الموقع (مثالي للاختبارات المنتشرة في قاعدة الكود)

**متى تستخدم `.claude/rules/` مع `paths` مقابل CLAUDE.md على مستوى المجلد:**
- `.claude/rules/` مع `paths` — عندما تنطبق الاصطلاحات على ملفات منتشرة عبر مجلدات كثيرة (الاختبارات، migrations)
- CLAUDE.md على مستوى المجلد — عندما تكون الاصطلاحات مرتبطة بمجلد محدد ولا تُحتاج في غيره

## 5.4 أوامر Slash المخصصة والمهارات

> **ملاحظة:** في الإصدار الحالي من Claude Code، تم توحيد الأوامر المخصصة (`.claude/commands/`) مع المهارات (`.claude/skills/`). كلا التنسيقين ينشئ أوامر `/name`. يشير دليل الاختبار إلى `.claude/commands/`، وهذا التنسيق لا يزال مدعومًا.

أوامر Slash هي قوالب مطالبات قابلة لإعادة الاستخدام وتُستدعى عبر `/name`:

**تنسيق `.claude/commands/` (قديم لكنه مدعوم):**

```
.claude/commands/
  review.md        -- /review -- standard code review
  test-gen.md      -- /test-gen -- test generation
```

**تنسيق `.claude/skills/` (الحالي):**

```
.claude/skills/
  review/SKILL.md  -- /review -- with frontmatter configuration
  test-gen/SKILL.md
```

**أوامر المشروع** (`.claude/commands/` أو `.claude/skills/`):
- تُخزن في VCS وتتاح للجميع عند استنساخ الريبو
- تضمن سير عمل متسقًا عبر الفريق

**أوامر المستخدم** (`~/.claude/commands/` أو `~/.claude/skills/`):
- أوامر شخصية لا تُشارك عبر VCS
- لسير العمل الفردي

## 5.5 المهارات — `.claude/skills/`

المهارات أوامر متقدمة تُعد عبر frontmatter في SKILL.md:

```yaml
---
context: fork
allowed-tools: ["Read", "Grep", "Glob"]
argument-hint: "Path to the directory to analyze"
---

Analyze the code structure in the specified directory.
Output a report on dependencies and architectural patterns.
```

**معاملات frontmatter:**

| المعامل | الوصف |
|---|---|
| `context: fork` | يشغّل المهارة في وكيل فرعي معزول. لا يلوث الإخراج المطول الجلسة الرئيسية |
| `allowed-tools` | يقيّد الأدوات المتاحة (أمان؛ مثلًا لا تستطيع المهارة حذف ملفات إذا لم يُسمح لها) |
| `argument-hint` | تلميح يطلب معاملًا عند الاستدعاء دون معاملات |

> **ملاحظة (التوثيق الحالي):** في Claude Code اليوم، يوافق `allowed-tools` مسبقًا على الأدوات المدرجة (بلا طلب إذن أثناء تشغيل المهارة) ولا يزيل الأدوات الأخرى؛ ولحظر أدوات استخدم `disallowed-tools` أو قاعدة deny في الإعدادات (5.11). أما `argument-hint` فهو التلميح الذي يظهر في الإكمال التلقائي، مثل `[directory]`.

**متى تستخدم مهارة مقابل CLAUDE.md:**
- **المهارة** — استدعاء عند الحاجة لمهمة محددة (مراجعة، تحليل، توليد)
- **CLAUDE.md** — معايير واصطلاحات عامة تُحمّل دائمًا

**المهارات الشخصية (`~/.claude/skills/`):**
- أنشئ نسخًا شخصية بأسماء مختلفة حتى لا تؤثر على زملائك

## 5.6 وضع التخطيط مقابل التنفيذ المباشر

**وضع التخطيط:**
- يحقق النموذج ويخطط فقط؛ لا يجري تغييرات
- يستخدم Read وGrep وGlob لاستكشاف قاعدة الكود
- ينتج خطة تنفيذ يوافق عليها المستخدم
- استكشاف آمن دون آثار جانبية

**متى تستخدم وضع التخطيط:**
- تغييرات كبيرة (عشرات الملفات)
- وجود عدة مقاربات محتملة (microservices: كيف نحدد الحدود؟)
- قرارات معمارية (أي إطار؟ أي بنية؟)
- قاعدة كود غير مألوفة (يجب الفهم قبل التغيير)
- ترحيلات مكتبات تؤثر على أكثر من 45 ملفًا

**متى تستخدم التنفيذ المباشر:**
- إصلاحات في ملف واحد مع stack trace واضح
- إضافة تحقق واحد
- تغييرات مفهومة وواضحة وغير ملتبسة

**نهج مدمج:**
1. وضع التخطيط للتحقيق والتصميم
2. يوافق المستخدم على الخطة
3. التنفيذ المباشر لتطبيق الخطة المعتمدة

**Explore subagent** — وكيل فرعي متخصص لاستكشاف قاعدة الكود:
- يعزل الإخراج المطول عن السياق الرئيسي
- يرجع ملخصًا فقط
- يمنع استنزاف نافذة السياق في المهام متعددة المراحل

## 5.7 الأمر `/compact`

`/compact` أمر مدمج لضغط السياق:
- يلخص السجل السابق لتحرير نافذة السياق
- يُستخدم في جلسات التحقيق الطويلة عندما يمتلئ السياق بإخراج أدوات مطول
- الخطر: قد تُفقد القيم الرقمية والتواريخ والتفاصيل الدقيقة أثناء التلخيص

## 5.8 الأمر `/memory`

`/memory` أمر مدمج لإدارة الذاكرة بين الجلسات:
- يعرض ملفاتك `CLAUDE.md` و`CLAUDE.local.md` وملفات الذاكرة الأخرى في نطاقي المستخدم والمشروع؛ اختر أحدها لفتحه في محررك (وإن لم يكن الملف موجودًا بعد فسيُنشأ)
- يتيح أيضًا تشغيل الذاكرة التلقائية (auto memory) أو إيقافها، ويفتح الملاحظات التي حفظها Claude فيها
- ما تحفظه في هذه الملفات يُحمّل تلقائيًا في بداية كل جلسة
- مفيد لتخزين اصطلاحات المشروع، وتفضيلات المستخدم، والأوامر المتكررة، وسياق العمل الحالي
- بديل عن إعادة شرح التعليمات نفسها في كل جلسة

## 5.9 واجهة Claude Code CLI لـ CI/CD

**العلم `-p` (أو `--print`):**

```bash
claude -p "Analyze this pull request for security issues"
```

- وضع غير تفاعلي: يعالج المطالبة، يطبع إلى stdout، ثم يخرج
- لا ينتظر إدخال المستخدم
- الطريقة الصحيحة الوحيدة لتشغيل Claude في خطوط CI/CD

**إخراج منظم لـ CI:**

```bash
claude -p "Review this PR" --output-format json \
  --json-schema '{"type":"object","properties":{"findings":{"type":"array","items":{"type":"string"}}},"required":["findings"]}'
```

- `--output-format json` — الإخراج بصيغة JSON
- `--json-schema` — التحقق من الإخراج مقابل مخطط
- يمكن تحليل النتيجة لنشر تعليقات PR داخلية تلقائيًا
- يوجد JSON الذي تم التحقق منه في الحقل `structured_output` من النتيجة

**حدود ومطالبات للتشغيل دون مراقبة:**

```bash
claude -p "Review this PR" --max-turns 5 --max-budget-usd 2 \
  --append-system-prompt "Report only security and correctness issues"
```

- `--max-turns` — يحدد سقفًا لعدد الأدوار الوكيلة (في وضع print فقط)
- `--max-budget-usd` — يوقف التشغيل عندما يبلغ الإنفاق المقدّر المبلغ المحدد (في وضع print فقط)
- `--system-prompt` يستبدل مطالبة النظام الافتراضية بالكامل؛ أما `--append-system-prompt` فيضيف إليها ويحتفظ بتعليمات Claude Code المدمجة، وهو غالبًا الخيار الأكثر أمانًا في CI

**`REVIEW.md`** يحوي تعليمات المستودع الخاصة بمراجعة الكود فقط: ما الذي يجب الإشارة إليه وما الذي يُتجاوز. تقرؤه Code Review من الفرع الأساسي، ولا تقرؤه أبدًا من تغييرات pull request نفسه، فلا يستطيع pull request إعادة كتابة قواعد مراجعته. وتبقى الاصطلاحات العامة في CLAUDE.md.

**عزل سياق الجلسة:**
الجلسة نفسها التي ولدت الكود غالبًا تكون أقل فعالية في مراجعته، لأن النموذج يحتفظ بسياق تفكيره ويكون أقل ميلًا لتحدي قراراته. استخدم مثيلًا مستقلًا للمراجعة.

**منع التعليقات المكررة:**
عند إعادة المراجعة بعد commits جديدة، ضمّن نتائج المراجعة السابقة في السياق واطلب من Claude الإبلاغ فقط عن المشكلات الجديدة أو غير المحلولة.

## 5.10 `fork_session` وإدارة الجلسات

**`--resume <session-name>`** يستأنف جلسة مسماة:

```bash
claude --resume investigation-auth-bug
```

- يواصل محادثة سابقة مع سياق محفوظ
- مفيد للتحقيقات الطويلة عبر عدة جلسات
- الخطر: إذا تغيرت الملفات منذ الجلسة السابقة، قد تكون نتائج الأدوات قديمة

**`fork_session`** ينشئ فرعًا مستقلًا من سياق مشترك:

```
Codebase investigation
         |
    fork_session
    /           \
Approach A:      Approach B:
Redux            Context API
```

- يرث الفرعان السياق حتى نقطة التفرع
- بعد ذلك يتباعدان بشكل مستقل
- مفيد لمقارنة المقاربات أو اختبار الاستراتيجيات
- `fork_session=True` هو خيار Agent SDK؛ وفي CLI يكون الأمر نفسه `claude --resume investigation-auth-bug --fork-session`

**متى تبدأ جلسة جديدة بدلًا من الاستئناف:**
- نتائج الأدوات قديمة (تغيرت الملفات)
- مر وقت طويل وتدهور السياق
- الأفضل أن تبدأ بـ "Here is a short summary of what we found: ..." بدلًا من الاستئناف بسياق أدوات قديم

## 5.11 قواعد الأذونات والخطافات

يعتمد مكان القاعدة على مدى صرامة تطبيقها:

| ما تحتاجه | أين يوضع | لماذا |
|---|---|---|
| تفضيل ("prefer pnpm"، "keep functions small") | CLAUDE.md | إرشاد يتبعه النموذج؛ لا شيء يفرضه |
| حظر ("never read `.env`"، "no `git push`") | قاعدة أذونات في الإعدادات | يتحقق منها Claude Code قبل تشغيل الأداة |
| إجراء يجب أن يعمل في كل مرة (التنسيق بعد كل تعديل) | خطاف | يعمل عند كل حدث مطابق، أيًا كان قرار النموذج |

**قواعد الأذونات** توجد في `.claude/settings.json` (مشتركة مع الفريق)، أو `.claude/settings.local.json` (شخصية، لا تُرفع إلى المستودع)، أو `~/.claude/settings.json` (لكل مشاريعك):

```json
{
  "permissions": {
    "allow": ["Bash(npm run test *)"],
    "ask": ["Bash(git push *)"],
    "deny": ["Read(./.env)", "Bash(curl *)"]
  }
}
```

- تُقيَّم القواعد بالترتيب deny ثم ask ثم allow؛ وأول تطابق هو الذي يُطبَّق
- لا تستطيع قاعدة allow أضيق أن تقتطع استثناءً من قاعدة deny واسعة
- خطاف PreToolUse الذي يجيب بـ "allow" لا يتجاوز قاعدة deny مطابقة

**الخطافات** في ملفات الإعدادات نفسها تشغّل أمرًا عند حدث من دورة الحياة:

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

- الأحداث هي نفسها أحداث خطافات Agent SDK (3.5): `PreToolUse` و`PostToolUse` وغيرها، لكنها تُعدّ في الإعدادات بدل الكود
- يحظر خطاف أوامر `PreToolUse` الاستدعاء بالخروج برمز 2 (ويذهب stderr الخاص به إلى Claude) أو بطباعة JSON يحوي `"permissionDecision": "deny"`

---

# الفصل 6: هندسة المطالبات — تقنيات متقدمة

> التوثيق: [Prompt Engineering](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/overview) | [Anthropic Cookbook](https://github.com/anthropics/anthropic-cookbook)

## 6.1 المطالبة بأمثلة قليلة Few-shot Prompting

Few-shot prompting هو تضمين 2–4 أمثلة إدخال/إخراج في المطالبة لتوضيح السلوك المتوقع.

**لماذا تكون أمثلة few-shot أكثر فعالية من الوصف النصي:**
- تعليمة مبهمة مثل “كن أكثر دقة” يمكن تفسيرها بطرق كثيرة
- المثال يوضح بلا لبس الصيغة ومنطق القرار المتوقعين
- يعمم النموذج النمط على حالات جديدة (لا يكرر الأمثلة فقط)

**أنواع أمثلة few-shot ومتى تستخدمها:**

1. **أمثلة للسيناريوهات الغامضة:**

```
Request: "My order is broken"
Action: Call get_customer -> lookup_order -> check status.
Rationale: “broken” may mean a damaged item; you need order details.

Request: "Get me a manager"
Action: Immediately call escalate_to_human.
Rationale: The customer explicitly requests a human. Do not attempt to solve autonomously.
```

2. **أمثلة لتنسيق الإخراج:**

```
Finding example:
{
  "location": "src/auth/login.ts:42",
  "issue": "SQL injection in the username parameter",
  "severity": "critical",
  "suggested_fix": "Use a parameterized query"
}
```

3. **أمثلة للتمييز بين الكود المقبول والمشكلة:**

```js
// Acceptable (do not flag):
const items = data.filter(x => x.active);

// Problem (flag):
const items = data.filter(x => x.active == true); // Use strict equality ===
```

4. **أمثلة للاستخراج من صيغ مستندات مختلفة:**

```
Document with inline citations:
"As shown in the study (Smith, 2023), the rate is 42%."
-> {"value": "42%", "source": "Smith, 2023", "type": "inline_citation"}

Document with bibliography references:
"The rate is 42%. [1]"
-> {"value": "42%", "source": "reference_1", "type": "bibliography"}
```

5. **أمثلة للقياسات غير الرسمية:**

```
Text: "about two handfuls of rice"
-> {"amount": "~100g", "original_text": "two handfuls", "precision": "approximate"}

Text: "a pinch of salt"
-> {"amount": "~1g", "original_text": "a pinch", "precision": "approximate"}
```

تكون few-shot فعالة خصوصًا لاستخراج وحدات القياس غير الرسمية وغير القياسية التي يصعب تغطيتها بتعليمات قاعدية فقط.

**قواعد تطبيع الصيغة في المطالبات:**
عند استخدام مخططات JSON صارمة للمخرجات المنظمة، أضف قواعد تطبيع في المطالبة:

```
Normalization:
- Dates: always ISO 8601 (YYYY-MM-DD); "yesterday" -> compute an absolute date
- Currency: numeric amount + currency code; "five bucks" -> {"amount": 5, "currency": "USD"}
- Percentages: decimal fraction; "half" -> 0.5
```

هذا يمنع الأخطاء الدلالية حيث يكون JSON صحيحًا نحويًا لكن القيم غير متسقة.

## 6.2 معايير صريحة مقابل تعليمات مبهمة

**سيئ (مبهم):**

```
Check code comments for accuracy.
Be conservative—report only high-confidence findings.
```

**جيد (معايير صريحة):**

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

**عرّف معايير الشدة مع أمثلة:**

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

## 6.3 سلاسل المطالبات Prompt Chaining

تكسر سلاسل المطالبات المهمة المعقدة إلى خطوات مركزة متتابعة:

```
Step 1: Analyze auth.ts (local issues only)
       -> Output: list of issues in auth.ts

Step 2: Analyze database.ts (local issues only)
       -> Output: list of issues in database.ts

Step 3: Integration pass (cross-file dependencies)
       -> Output: issues at module boundaries
```

**لماذا هذا مهم:**
- يتجنب **تشتت الانتباه**؛ عندما يستقبل النموذج ملفات كثيرة دفعة واحدة، قد يفوت أخطاء في بعضها ويقدم تعليقات سطحية على أخرى
- يضمن جودة تحليل متسقة لكل ملف
- يسمح بتحليل منفصل للتفاعلات بين الملفات

**متى تستخدم prompt chaining مقابل التفكيك الديناميكي:**
- **Prompt chaining** — مهام متوقعة ومتكررة (مراجعة كود، ترحيلات ملفات)
- **التفكيك الديناميكي** — تحقيقات مفتوحة تتضح مهامها الفرعية أثناء التنفيذ

## 6.4 نمط “المقابلة”

قبل تنفيذ حل، يطرح Claude أسئلة توضيحية:

```
Claude: "Before implementing caching for the API, a few questions:
1. Which cache invalidation strategy do you prefer—TTL or event-based?
2. Is stale data acceptable when the cache is unavailable?
3. Should caching be per-user or global?
4. What is the expected data volume to cache?"
```

**متى يكون مفيدًا:**
- مجال غير مألوف (fintech، الرعاية الصحية، الأنظمة القانونية)
- مهام ذات تبعات غير واضحة (استراتيجيات التخزين المؤقت، أنماط الفشل)
- عدة مقاربات قابلة للتطبيق يعتمد اختيار الأفضل منها على السياق

## 6.5 التحقق وإعادة المحاولة مع التغذية الراجعة

عندما تفشل البيانات المستخرجة في التحقق:

```
Step 1: Extract data from the document
Step 2: Validate (Pydantic, JSON Schema, business rules)
Step 3: If there's an error—retry with context:
  - The original document
  - The previous (incorrect) extraction
  - The specific error: "Field 'total' = 150, but sum(line_items) = 145. Re-check values."
```

**متى تكون إعادة المحاولة فعالة:**
- أخطاء الصيغة (تاريخ بصيغة خاطئة)
- أخطاء بنيوية (حقل في مكان خاطئ)
- عدم اتساق حسابي (يستطيع النموذج إعادة الفحص)

**متى لا تساعد إعادة المحاولة:**
- المعلومة غير موجودة في المستند المصدر
- السياق المطلوب خارجي (البيانات في مستند آخر غير مقدم)

**Pydantic كأداة تحقق:**
Pydantic مكتبة Python للتحقق من البيانات بناءً على المخططات. لأغراض الاختبار، النقاط الأساسية هي:
- **التحقق البنيوي:** الأنواع، الإلزام، وقيود enum تُفحص في الكود بعد استقبال JSON من Claude
- **التحقق الدلالي:** متحققات مخصصة تفرض منطق الأعمال (مجموع العناصر يساوي الإجمالي؛ `start_date < end_date`)
- **حلقات تحقق–إعادة محاولة:** عند فشل تحقق Pydantic، ابنِ رسالة خطأ وأعد مطالبة Claude مع سياق الخطأ
- **توليد JSON Schema:** تستطيع نماذج Pydantic توليد JSON Schema لـ `tool_use`، فتكون مصدر حقيقة واحدًا

## 6.6 التصحيح الذاتي

نمط لاكتشاف التناقضات الداخلية:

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

يستخرج النموذج القيمة المصرّح بها والقيمة المحسوبة؛ إذا اختلفتا، يسمح `conflict_detected` بالتعامل مع التعارض.

---

# الفصل 7: Message Batches API

> التوثيق: [Message Batches](https://platform.claude.com/docs/en/build-with-claude/batch-processing)

## 7.1 نظرة عامة

تتيح Message Batches API إرسال دفعات من الطلبات للمعالجة غير المتزامنة:

| الخاصية | القيمة |
|---|---|
| التوفير | **50%** مقارنة بالاستدعاءات المتزامنة |
| نافذة المعالجة | حتى **24 ساعة** (لا يوجد ضمان SLA للكمون) |
| حد حجم الدفعة | **100,000** طلب أو **256 MB** لكل دفعة، أيهما يتحقق أولاً |
| استدعاء أدوات متعدد الأدوار | **غير مدعوم** (طلب واحد = استجابة واحدة) |
| الربط | حقل `custom_id` لربط الطلب بالاستجابة |

يجب تقسيم المهام التي تتجاوز حد حجم الدفعة على عدة دفعات.

## 7.2 متى تستخدم Batch API مقابل Synchronous API

| المهمة | API | السبب |
|---|---|---|
| فحص PR قبل الدمج | **Synchronous** | المطور ينتظر؛ 24 ساعة غير مقبولة |
| تقرير ديون تقنية ليلي | **Batch** | النتيجة مطلوبة صباحًا؛ توفير 50% |
| تدقيق أمني أسبوعي | **Batch** | غير عاجل؛ توفير 50% |
| مراجعة كود تفاعلية | **Synchronous** | استجابة فورية مطلوبة |
| معالجة 10,000 مستند | **Batch** | معالجة ضخمة؛ التوفير كبير |

## 7.3 استخدام `custom_id`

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

يسمح `custom_id` بـ:
- ربط النتيجة بالمستند الأصلي
- عند الفشل، إعادة إرسال المستندات الفاشلة فقط
- تجنب إعادة معالجة المستندات الناجحة

## 7.4 التعامل مع الإخفاقات في الدفعات

1. أرسل دفعة من 100 مستند
2. نجح 95 وفشل 5 (تجاوز حد السياق)
3. حدد الإخفاقات عبر `custom_id`
4. عدّل الاستراتيجية (مثل تقسيم المستندات الطويلة إلى أجزاء)
5. أعد إرسال المستندات الخمسة الفاشلة فقط

## 7.5 التخطيط حسب SLA

إذا كنت تحتاج النتيجة خلال 30 ساعة وكان Batch API قد يستغرق حتى 24 ساعة:
- نافذة الإرسال: 30 - 24 = **6 ساعات**
- يجب إرسال الدفعات قبل الموعد النهائي بـ 24 ساعة على الأقل
- للإرسال المتكرر، قسّمها إلى نوافذ من 4 ساعات

---

# الفصل 8: استراتيجيات تفكيك المهام

## 8.1 خطوط ثابتة (Prompt Chaining)

تُعرّف كل خطوة مسبقًا:

```
Document -> Metadata extraction -> Data extraction -> Validation -> Enrichment -> Final output
```

**متى تستخدمها:**
- بنية المهمة متوقعة (المراجعات تتبع القالب نفسه دائمًا)
- كل الخطوات معروفة مسبقًا
- تحتاج إلى الاستقرار وإمكانية إعادة الإنتاج

## 8.2 التفكيك الديناميكي التكيفي

تُولّد المهام الفرعية بناءً على النتائج الوسيطة:

```
1. "Add tests for a legacy codebase"
2. -> First: map the structure (Glob, Grep)
3. -> Found: 3 modules with no tests, 2 with partial coverage
4. -> Prioritize: start with the payments module (high risk)
5. -> During work: discovered a dependency on an external API
6. -> Adapt: add a mock for the external API before writing tests
```

**متى تستخدمه:**
- المهام الاستقصائية المفتوحة
- عندما لا يكون النطاق الكامل معروفًا مسبقًا
- عندما تعتمد كل خطوة على نتائج الخطوة السابقة

## 8.3 مراجعة كود متعددة المرور

لطلبات السحب التي تحتوي على أكثر من 10 ملفات:

```
Pass 1 (per-file): Analyze auth.ts -> list local issues
Pass 1 (per-file): Analyze database.ts -> list local issues
Pass 1 (per-file): Analyze routes.ts -> list local issues
...
Pass 2 (integration): Analyze relationships between files
  -> Cross-file issues: inconsistent types, circular dependencies
```

**لماذا المرور الواحد على 14 ملفًا سيئ:**
- تشتت الانتباه: تحليل عميق لبعض الملفات وسطحي لأخرى
- تعليقات غير متسقة: يُرفع نمط في ملف ويُقبل في آخر
- أخطاء فائتة: تُتجاوز أخطاء واضحة بسبب الحمل المعرفي

---

# الفصل 9: التصعيد وإدخال الإنسان في الحلقة

## 9.1 متى تصعّد إلى إنسان

**محفزات التصعيد (قواعد واضحة):**

| الحالة | الإجراء |
|---|---|
| يطلب العميل صراحة “get me a manager” | صعّد فورًا؛ لا تحاول الحل |
| السياسة لا تغطي الطلب | صعّد (مثل مطابقة سعر منافس عندما تكون السياسة صامتة) |
| لا يستطيع الوكيل إحراز تقدم | صعّد بعد عدد معقول من المحاولات |
| عملية مالية فوق حد معين | صعّد (يفضل فرض ذلك بخطاف لا بمطالبة) |
| وجود عدة مطابقات عند البحث عن عميل | اطلب معرفات إضافية؛ لا تخمن |

**ما لا يُعد محفزًا موثوقًا:**

| طريقة غير موثوقة | لماذا تفشل |
|---|---|
| تحليل المشاعر | مزاج العميل لا يرتبط بتعقيد القضية |
| تقييم النموذج لثقته بنفسه (1–10) | قد يكون النموذج واثقًا وهو مخطئ؛ المعايرة ضعيفة |
| مصنف تلقائي | تعقيد زائد؛ قد يحتاج بيانات تدريب غير متاحة |

## 9.2 أنماط التصعيد

**تصعيد فوري:**

```
Customer: "I want to speak to a manager"
Agent: [immediately calls escalate_to_human]
NOT: "I can help with your issue, let me..."
```

**تصعيد بعد محاولة حل:**

```
Customer: "My refrigerator broke two days after purchase"
Agent: [checks the order, offers a warranty replacement]
If the customer is not satisfied -> escalate
```

**تصعيد دقيق (اعتراف → حل → تصعيد عند التكرار):**

```
Customer: "This is outrageous, I'm very unhappy with the quality!"
Agent: [acknowledges frustration] "I understand your frustration."
       [offers resolution] "I can offer a replacement or a refund."
Customer: "No, I want to talk to someone!"
Agent: [customer insists again -> immediate escalation]
```

المبدأ الأساسي: اعترف بالمشاعر أولًا، ثم اقترح حلًا ملموسًا، ولا تصعّد إلا إذا كرر العميل رغبته في إنسان. لا تصعّد عند أول تعبير عن عدم الرضا، فهذا ليس مثل طلب المدير.

**التصعيد بسبب فجوة في السياسة:**

```
Customer: "Competitor X has this item 30% cheaper—give me a discount"
Policy: covers price adjustments only on your own site
Agent: [escalates — policy does not cover competitor price matching]
```

## 9.3 بروتوكولات تسليم منظمة

عند التصعيد، ينبغي أن يمرر الوكيل ملخصًا منظمًا إلى الإنسان:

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

لا يرى المشغل البشري النص الكامل للمحادثة، بل هذا الملخص فقط. لذلك يجب أن يكون كاملًا ومكتفيًا بذاته.

## 9.4 معايرة الثقة والرقابة البشرية

لأنظمة استخراج البيانات:

1. **درجات ثقة على مستوى الحقول:** يخرج النموذج درجة ثقة لكل حقل مستخرج
2. **المعايرة:** استخدم مجموعات تحقق موسومة لضبط العتبات
3. **التوجيه:**
   - ثقة عالية + دقة مستقرة -> معالجة آلية
   - ثقة منخفضة أو مصادر غامضة -> مراجعة بشرية

**أخذ عينات عشوائية طبقية:**
- حتى للاستخراجات عالية الثقة، دقق عينة بانتظام
- قد تخفي دقة إجمالية 97% أخطاء بنسبة 40% لنوع مستند معين
- حلل الدقة حسب نوع المستند والحقل، لا الإجمالي فقط

---

# الفصل 10: معالجة الأخطاء في الأنظمة متعددة الوكلاء

## 10.1 فئات الأخطاء

| الفئة | أمثلة | قابلة للإعادة؟ | إجراء الوكيل |
|---|---|---|---|
| **عابر** | Timeout، 503، فشل شبكة | نعم | إعادة المحاولة مع backoff أسي |
| **تحقق** | صيغة إدخال غير صالحة، حقل مطلوب ناقص | لا (أصلح الإدخال) | عدّل الطلب وأعد المحاولة |
| **أعمال** | انتهاك سياسة، تجاوز حد | لا | اشرح للمستخدم واقترح بديلًا |
| **إذن** | رفض الوصول | لا | صعّد |

## 10.2 أنماط مضادة في معالجة الأخطاء

| النمط المضاد | المشكلة | النهج الصحيح |
|---|---|---|
| حالة عامة “search unavailable” | لا يستطيع المنسق تقرير كيفية التعافي | أرجع نوع الخطأ، الاستعلام، النتائج الجزئية، البدائل |
| الكبت الصامت (نتيجة فارغة = نجاح) | يظن المنسق أنه لا توجد مطابقات بينما كان هناك فشل | ميّز بين “لا نتائج” و“فشل البحث” |
| إيقاف سير العمل كله بسبب فشل واحد | تخسر كل النتائج الجزئية | تابع بالنتائج الجزئية وعلّق الفجوات |
| إعادة محاولات لا نهائية داخل وكيل فرعي | كمون وموارد مهدرة | تعافٍ محلي (1–2 محاولة)، ثم مرّر للمنسق |

## 10.3 خطأ وكيل فرعي منظم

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

يوفر هذا للمنسق المعلومات اللازمة لاتخاذ القرار:
- هل يعيد المحاولة باستعلام معدل؟
- هل يستخدم النتائج الجزئية؟
- هل يفوض لوكيل فرعي مختلف؟
- هل يتابع دون هذا القسم مع توضيح الفجوة؟

## 10.4 تعليقات التغطية في التركيب النهائي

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

# الفصل 11: إدارة السياق في أنظمة الإنتاج

## 11.1 استخراج الحقائق في كتلة منفصلة

بدلًا من الاعتماد على سجل المحادثة (الذي يتدهور أثناء التلخيص)، استخرج الحقائق الأساسية في كتلة منظمة:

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

أدرج هذه الكتلة في كل مطالبة بغض النظر عن كيفية تلخيص السجل.

## 11.2 تقليم نتائج الأدوات

إذا كان `lookup_order` يرجع أكثر من 40 حقلًا ولا تحتاج إلا 5 للمهمة الحالية:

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

هذا يحافظ على السياق ويقلل الضجيج.

## 11.3 إدخال واعٍ بالموقع

ضع المعلومات الحرجة مع مراعاة تأثير الضياع في الوسط:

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

## 11.4 ملفات Scratchpad

في التحقيقات الطويلة، يستطيع الوكيل كتابة النتائج الأساسية إلى ملف scratchpad:

```
# investigation-scratchpad.md
## Key findings
- PaymentProcessor in src/payments/processor.ts inherits from BaseProcessor
- refund() is called from 3 places: OrderController, AdminPanel, CronJob
- External PaymentGateway API has a rate limit of 100 req/min
- Migration #47 added refund_reason (NOT NULL) — 2024-12-01
```

عندما يتدهور السياق (أو في جلسة جديدة)، يستطيع الوكيل الرجوع إلى scratchpad بدلًا من إعادة الاستكشاف.

## 11.5 التفويض للوكلاء الفرعيين لحماية السياق

```
Main agent: "Investigate dependencies of the payments module"
  -> Subagent (Explore): reads 15 files, traces imports
  -> Returns: "Payments depends on AuthService, OrderModel, and the external PaymentGateway API"

Main agent: keeps one line in context instead of 15 files
```

**طبقة سياق منفصلة:**
في الأنظمة متعددة الوكلاء، يعمل كل وكيل فرعي ضمن ميزانية سياق محدودة، ولا يستقبل إلا المعلومات المطلوبة لمهمته. يعمل المنسق كطبقة سياق منفصلة: يجمع مخرجات الوكلاء الفرعيين، ويخزن الحالة العامة، ويوزع السياق. يمنع هذا “تسرب السياق”، حيث يستهلك وكيل واحد النافذة بمعلومات غير ذات صلة للآخرين.

**ميزانيات سياق مقيدة للوكلاء الفرعيين:**
- أرسل الحد الأدنى من السياق: مهمة محددة + البيانات اللازمة
- اطلب من الوكيل الفرعي إرجاع نتائج منظمة لا تفريغات بيانات خام
- استخدم قائمة `tools` في `AgentDefinition` الخاص بالوكيل الفرعي (أو `disallowedTools`) لتقييد مجموعة أدواته؛ أدوات أقل تعني مشتتات أقل وتكلفة سياق أقل

## 11.6 استمرار الحالة المنظمة (للتعافي من الانهيار)

يصدّر كل وكيل حالته إلى موقع معروف:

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

يحمّل المنسق manifest عند الاستئناف:

```jsonc
// agent-state/manifest.json
{
  "web-search": "completed",
  "doc-analysis": "in_progress",
  "synthesis": "not_started"
}
```

---

# الفصل 12: الحفاظ على المصدرية

## 12.1 مشكلة فقدان الإسناد

عند تلخيص نتائج من مصادر متعددة، قد تضيع صلة “الادعاء ← المصدر”:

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

## 12.2 التعامل مع البيانات المتعارضة

عندما يقدم مصدران قيمًا مختلفة:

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

لا تختر قيمة عشوائيًا. احتفظ بالقيمتين مع الإسناد ودع المنسق يقرر.

## 12.3 تضمين التواريخ للتفسير الصحيح

بدون التواريخ، قد تُفسر الفروق الزمنية كتعارضات:

```
Bad: "Source A says 10%, source B says 15%. Contradiction."
Good: "Source A (2023) says 10%, source B (2024) says 15%. Likely +5% growth over a year."
```

## 12.4 العرض حسب نوع المحتوى

لا تجبر كل شيء على صيغة واحدة:
- البيانات المالية -> جداول
- الأخبار والتحليل -> نثر
- النتائج التقنية -> قوائم منظمة
- السلاسل الزمنية -> ترتيب زمني

---

# الفصل 13: أدوات Claude Code المدمجة

## 13.1 مرجع اختيار الأدوات

| المهمة | الأداة | مثال |
|---|---|---|
| العثور على الملفات بالاسم/النمط | **Glob** | `**/*.test.tsx`, `src/components/**/*.ts` |
| البحث داخل الملفات | **Grep** | اسم دالة، رسالة خطأ، import |
| قراءة ملف كامل | **Read** | تحميل ملف للتحليل |
| كتابة ملف جديد | **Write** | إنشاء ملف من الصفر |
| تحرير ملف موجود بدقة | **Edit** | استبدال مقطع محدد عبر تطابق نص فريد |
| تشغيل أمر shell | **Bash** | git، npm، تشغيل الاختبارات، build |

## 13.2 استراتيجية التحقيق التدريجي

لا تقرأ كل الملفات دفعة واحدة. ابنِ الفهم تدريجيًا:

```
1. Grep: find entry points (function definition, export)
2. Read: read the found files
3. Grep: find usages (import, calls)
4. Read: read consumer files
5. Repeat until you have a complete picture
```

## 13.3 الرجوع إلى Read + Write بدلًا من Edit

عندما يفشل Edit بسبب تطابق نص غير فريد:
1. Read — حمّل محتوى الملف كاملًا
2. عدّل المحتوى برمجيًا
3. Write — اكتب النسخة المحدثة

---

# الجزء الثاني: ملاحظات مجالات الاختبار

---

# المجال 1: بنية الوكلاء والتنسيق (27%)

## 1.1 تصميم حلقات وكيلة لتنفيذ المهام ذاتيًا

### المعرفة الأساسية:
- دورة حياة حلقة الوكيل: أرسل طلب Claude، افحص `stop_reason` (`"tool_use"` مقابل `"end_turn"`)، نفذ الأدوات، أعد النتائج للتكرار التالي
- تُضاف نتائج الأدوات إلى سجل المحادثة حتى يستطيع النموذج تقرير الإجراء التالي
- اتخاذ القرار بقيادة النموذج (Claude يختار الأداة التالية) مقابل أشجار القرار المبرمجة مسبقًا

### المهارات الأساسية:
- التحكم في التدفق: تابع الحلقة عند `stop_reason = "tool_use"` وتوقف عند `"end_turn"`
- إضافة نتائج الأدوات إلى السياق بين التكرارات
- تجنب الأنماط المضادة: تحليل نص المساعد لاكتشاف الاكتمال، واستخدام حد تكرار اعتباطي كآلية توقف أساسية

## 1.2 تنسيق الأنظمة متعددة الوكلاء (منسق–وكيل فرعي)

### المعرفة الأساسية:
- بنية المحور والأذرع: يملك المنسق كل اتصالات الوكلاء، ومعالجة الأخطاء، والتوجيه
- تعمل الوكلاء الفرعيون بسياق معزول؛ لا يرثون سجل المنسق تلقائيًا
- مسؤوليات المنسق: تفكيك المهمة، التفويض، تجميع النتائج، الاختيار الديناميكي للوكلاء الفرعيين
- خطر التفكيك الضيق جدًا من المنسق

### المهارات الأساسية:
- تقسيم تغطية البحث بين الوكلاء الفرعيين لتقليل التكرار
- تنفيذ حلقات تحسين تكرارية (يقيم المنسق التركيب ويعيد توجيه المهام)
- توجيه كل الاتصالات عبر المنسق للملاحظة

## 1.3 إعداد استدعاءات الوكلاء الفرعيين، وتمرير السياق، والإنشاء

### المعرفة الأساسية:
- أداة `Task` تنشئ الوكلاء الفرعيين؛ يجب أن تتضمن `allowedTools` للمنسق `"Task"` (واسمها `"Agent"` في Claude Code الحالي وفي Agent SDK)
- يجب إدراج سياق الوكيل الفرعي صراحة في المطالبة؛ لا يرث الوكلاء الفرعيون سياق الأب
- إعداد `AgentDefinition`: الأوصاف، مطالبات النظام، قيود الأدوات
- إدارة الجلسات عبر `fork_session` لاستكشاف البدائل

### المهارات الأساسية:
- تضمين المخرجات الكاملة من الوكلاء السابقين في مطالبة الوكيل الفرعي
- استخدام صيغ منظمة لفصل البيانات عن البيانات الوصفية عند تمرير السياق
- إنشاء وكلاء فرعيين متوازيين عبر عدة استدعاءات `Task` في دور منسق واحد
- كتابة مطالبات المنسق من حيث الأهداف ومعايير الجودة لا التعليمات خطوة بخطوة

## 1.4 تنفيذ workflows متعددة الخطوات مع أنماط الإنفاذ والتسليم

### المعرفة الأساسية:
- الفرق بين **الإنفاذ البرمجي** (خطافات، شروط مسبقة) و**إرشاد المطالبة** لترتيب سير العمل
- عندما تحتاج إلى ضمانات حتمية (مثل التحقق من الهوية قبل العمليات المالية)، لا تكفي المطالبات وحدها
- بروتوكولات تسليم منظمة أثناء التصعيد (معرف العميل، السبب، الإجراء الموصى به)

### المهارات الأساسية:
- شروط مسبقة برمجية تمنع الاستدعاءات اللاحقة حتى تكتمل الخطوات السابقة (مثل منع `process_refund` حتى يرجع `get_customer` معرفًا محققًا)
- تفكيك طلبات العملاء متعددة الجوانب إلى عناصر منفصلة
- إنتاج ملخصات منظمة عند التصعيد إلى إنسان

## 1.5 خطافات Agent SDK لاعتراض استدعاءات الأدوات وتطبيع البيانات

### المعرفة الأساسية:
- أنماط الخطافات (مثل `PostToolUse`) لاعتراض نتائج الأدوات قبل استهلاك النموذج لها
- خطافات تعترض الاستدعاءات الصادرة لفرض قواعد الامتثال (مثل منع refunds فوق حد معين)
- تقدم الخطافات **ضمانات حتمية** مقابل تعليمات المطالبات التي تقدم **امتثالًا احتماليًا**

### المهارات الأساسية:
- خطافات `PostToolUse` لتطبيع صيغ البيانات (طوابع Unix، ISO 8601، رموز حالة رقمية)
- خطافات اعتراض لمنع الإجراءات المخالفة للسياسة مع إعادة التوجيه إلى التصعيد
- اختيار الخطافات بدل المطالبات عندما تتطلب قواعد الأعمال امتثالًا مضمونًا

## 1.6 استراتيجيات تفكيك المهام لسير العمل المعقد

### المعرفة الأساسية:
- **خطوط ثابتة** (prompt chaining) مقابل **تفكيك ديناميكي تكيفي** بناءً على النتائج الوسيطة
- Prompt chaining: خطوات متتابعة (حلل كل ملف منفصلًا، ثم نفذ تمرير تكامل)
- خطط تحقيق تكيفية تولد مهام فرعية بناءً على الاكتشافات

### المهارات الأساسية:
- استخدم prompt chaining للمراجعات متعددة الجوانب المتوقعة؛ واستخدم التفكيك الديناميكي للتحقيقات المفتوحة
- قسّم مراجعات الكود الكبيرة إلى تحليل لكل ملف ثم تمرير تكامل منفصل بين الملفات
- فكك المهام المفتوحة: ارسم البنية أولًا، ثم ابنِ خطة ذات أولوية

## 1.7 حالة الجلسة، والاستئناف، والتفريع

### المعرفة الأساسية:
- `--resume <session-name>` لمتابعة الجلسات المسماة
- `fork_session` لإنشاء فروع تحقيق مستقلة من سياق مشترك
- أهمية إبلاغ الوكيل بتغييرات الملفات عند استئناف الجلسات
- قد تكون الجلسة الجديدة مع ملخص منظم أكثر موثوقية من الاستئناف بنتائج قديمة

### المهارات الأساسية:
- استخدم `--resume` لمتابعة جلسات التحقيق المسماة
- استخدم `fork_session` لمقارنة المقاربات بالتوازي
- اختر بين الاستئناف (السياق ما يزال حديثًا) والبدء من جديد (النتائج قديمة)

---

# المجال 2: تصميم الأدوات وتكامل MCP (18%)

## 2.1 تصميم واجهات الأدوات بأوصاف واضحة

### المعرفة الأساسية:
- أوصاف الأدوات هي **الآلية الأساسية** التي يستخدمها LLM لاختيار الأدوات؛ الأوصاف المختصرة تؤدي إلى اختيار غير موثوق
- أهمية تضمين صيغ الإدخال، أمثلة الاستعلامات، الحالات الحدية، وحدود التطبيق
- الأوصاف الغامضة أو المتداخلة تسبب التوجيه الخاطئ
- صياغة مطالبة النظام قد تنشئ ارتباطات غير مقصودة بالأدوات

### المهارات الأساسية:
- كتابة أوصاف تميز كل أداة بوضوح عن البدائل المشابهة
- إعادة تسمية الأدوات لإزالة التداخل الوظيفي (مثل `analyze_content` -> `extract_web_results`)
- تقسيم الأدوات العامة إلى أدوات متخصصة بعقود إدخال/إخراج واضحة

## 2.2 تنفيذ استجابات أخطاء منظمة لأدوات MCP

### المعرفة الأساسية:
- راية `isError` في استجابات أدوات MCP
- الفرق بين **الأخطاء العابرة** (timeouts)، **أخطاء التحقق** (إدخال سيئ)، **أخطاء الأعمال** (انتهاكات سياسة)، و**أخطاء الوصول/الأذونات**
- الأخطاء العامة ("Operation failed") تمنع قرارات التعافي الصحيحة
- الفرق بين الأخطاء القابلة وغير القابلة لإعادة المحاولة

### المهارات الأساسية:
- إرجاع بيانات وصفية منظمة مثل `errorCategory` (transient/validation/permission)، و`isRetryable`، ورسالة مفهومة للإنسان
- استخدام `retryable: false` لانتهاكات قواعد الأعمال مع شروحات واضحة للمستخدم
- تنفيذ التعافي المحلي داخل الوكلاء الفرعيين للأخطاء العابرة؛ وتمرير فقط ما لا يستطيعون حله
- التمييز بين فشل الوصول (قرار إعادة المحاولة) والنتائج الفارغة الصالحة (لا توجد تطابقات)

## 2.3 توزيع الأدوات بين الوكلاء وإعداد `tool_choice`

### المعرفة الأساسية:
- الأدوات الكثيرة جدًا لكل وكيل (مثل 18 بدل 4–5) **تقلل** موثوقية اختيار الأداة
- الوكلاء الذين يملكون أدوات خارج تخصصهم يميلون إلى إساءة استخدامها
- نطاق وصول الأدوات: الأدوات ذات الصلة بالدور فقط، مع مجموعة محدودة من أدوات عابرة للأدوار
- `tool_choice`: `"auto"` و`"any"` والاختيار الإجباري (`{"type": "tool", "name": "..."}`)

### المهارات الأساسية:
- تقييد أدوات كل وكيل فرعي بما يناسب دوره
- استبدال الأدوات العامة ببدائل مقيدة (مثل `fetch_url` -> `load_document`)
- استخدام `tool_choice: "any"` لضمان استدعاء أداة بدل إجابة نصية
- إجبار أداة محددة لضمان ترتيب التنفيذ

## 2.4 دمج خوادم MCP في Claude Code وسير عمل الوكلاء

### المعرفة الأساسية:
- نطاق خادم MCP: المشروع (`.mcp.json`) للفِرق مقابل المستخدم (`~/.claude.json`) للتجارب
- استبدال متغيرات البيئة في `.mcp.json` (مثل `${GITHUB_TOKEN}`) لإدارة الأسرار
- تُكتشف أدوات كل خوادم MCP المتصلة عند الاتصال وتتاح في الوقت نفسه
- موارد MCP كـ “فهارس محتوى” (ملخصات مهام، مخططات قواعد بيانات) لتقليل استدعاءات الأدوات الاستكشافية

### المهارات الأساسية:
- إعداد خوادم MCP مشتركة في `.mcp.json` للمشروع مع رموز عبر متغيرات البيئة
- إبقاء الخوادم الشخصية/التجريبية في `~/.claude.json`
- تفضيل خوادم MCP المجتمعية على الخوادم المخصصة للتكاملات القياسية

## 2.5 اختيار وتطبيق الأدوات المدمجة (Read, Write, Edit, Bash, Grep, Glob)

### المعرفة الأساسية:
- **Grep**: البحث داخل محتوى الملفات (أسماء الدوال، رسائل الخطأ، imports)
- **Glob**: العثور على الملفات حسب أنماط الاسم/الامتداد
- **Read/Write**: عمليات على الملف كاملًا؛ **Edit**: تغييرات دقيقة عبر تطابق نص فريد
- إذا فشل Edit بسبب تطابقات غير فريدة، ارجع إلى Read + Write

### المهارات الأساسية:
- استخدم Grep للبحث في المحتوى وGlob لاكتشاف الملفات بالأنماط
- ابنِ الفهم تدريجيًا: Grep لنقاط الدخول، ثم Read لتتبع التدفقات
- تتبع استخدام الدالة عبر وحدات wrapper

---

# المجال 3: إعداد Claude Code وسير العمل (20%)

## 3.1 إعداد CLAUDE.md بالهرمية والنطاق والتنظيم المعياري

### المعرفة الأساسية:
- هرمية CLAUDE.md: المستخدم (`~/.claude/CLAUDE.md`)، المشروع (`.claude/CLAUDE.md` أو `CLAUDE.md` في الجذر)، ومستوى المجلد (CLAUDE.md في المجلدات الفرعية)
- إعدادات مستوى المستخدم تنطبق على مستخدم واحد فقط ولا تُشارك عبر VCS
- صيغة `@path` للإشارة إلى ملفات خارجية (مثل `@./standards/coding-style.md`) لجعل CLAUDE.md معياريًا
- مجلد `.claude/rules/` لملفات قواعد مركزة حسب الموضوع بدل CLAUDE.md ضخم
- قواعد الأذونات في ملفات الإعدادات (`permissions.allow` / `ask` / `deny`، وتُقيَّم بالترتيب deny → ask → allow) وخطافات Claude Code (`PreToolUse`، `PostToolUse`) تفرض ما لا يستطيع CLAUDE.md إلا أن يطلبه

### المهارات الأساسية:
- تشخيص مشكلات الهرمية (عضو فريق جديد لا يرى التعليمات لأنها على مستوى المستخدم بدل المشروع)
- استخدام `@path` (مثل `@./standards/testing.md`) لتضمين المعايير انتقائيًا في CLAUDE.md لكل حزمة
- تقسيم CLAUDE.md كبير إلى ملفات `.claude/rules/` متعددة (testing.md، api-conventions.md، deployment.md)
- الاختيار بين CLAUDE.md (تفضيل)، وقاعدة أذونات (حظر)، وخطاف (إجراء يجب أن يعمل في كل مرة)

## 3.2 إنشاء وإعداد أوامر Slash والمهارات المخصصة

### المعرفة الأساسية:
- **أوامر المشروع** في `.claude/commands/` (تُشارك عبر VCS) مقابل **أوامر المستخدم** في `~/.claude/commands/`
- المهارات في `.claude/skills/` مع frontmatter في `SKILL.md`: `context: fork`, `allowed-tools`, `argument-hint`
- `context: fork` يشغل المهارة في سياق وكيل فرعي معزول حتى لا يلوث الجلسة الرئيسية
- يمكن وضع نسخ مهارات شخصية في `~/.claude/skills/` بأسماء مختلفة

### المهارات الأساسية:
- تخزين أوامر slash الخاصة بالمشروع في `.claude/commands/` حتى يحصل عليها الفريق كله
- استخدام `context: fork` لعزل المهارات ذات الإخراج المطول
- استخدام `allowed-tools` لتقييد الأدوات التي تستطيع المهارة استخدامها
- استخدام `argument-hint` لمطالبة المطورين بالمعاملات المطلوبة

## 3.3 استخدام قواعد خاصة بالمسارات للتحميل الشرطي للاصطلاحات

### المعرفة الأساسية:
- تستطيع ملفات `.claude/rules/` تضمين YAML frontmatter مع `paths` لتفعيل القواعد حسب أنماط glob
- لا تُحمّل قواعد المسارات **إلا** عند تحرير ملفات مطابقة، مما يوفر السياق والرموز
- قد تكون القواعد المبنية على glob أفضل من CLAUDE.md على مستوى المجلد عندما تنطبق الاصطلاحات عبر عدة مجلدات (مثل الاختبارات)

### المهارات الأساسية:
- إنشاء ملفات `.claude/rules/` مع `paths: ["terraform/**/*"]` للتحميل فقط عند العمل على ملفات مطابقة
- استخدام أنماط glob (`**/*.test.tsx`) لتطبيق الاصطلاحات حسب نوع الملف بغض النظر عن الموقع
- تفضيل القواعد الخاصة بالمسار على CLAUDE.md مستوى المجلد عندما تمتد الاصطلاحات عبر قاعدة الكود

## 3.4 تحديد متى تستخدم وضع التخطيط مقابل التنفيذ المباشر

### المعرفة الأساسية:
- **وضع التخطيط**: للمهام المعقدة ذات التغييرات الكبيرة والمقاربات المتعددة والقرارات المعمارية
- **التنفيذ المباشر**: للتغييرات البسيطة المفهومة جيدًا (مثل إضافة تحقق واحد)
- يتيح وضع التخطيط استكشافًا آمنًا لقاعدة الكود قبل إجراء تغييرات
- يعزل Explore subagent إخراج الاكتشاف المطول

### المهارات الأساسية:
- استخدم وضع التخطيط للمهام ذات التبعات المعمارية (microservices، migrations تمس 45+ ملفًا)
- استخدم التنفيذ المباشر لإصلاحات ذات stack trace واضح وملف واحد
- استخدم Explore subagent لمنع استنزاف نافذة السياق في المهام متعددة المراحل
- اجمع بين النهجين: خطط للاكتشاف، ثم نفذ للتطبيق

## 3.5 التحسين التكراري للتطوير التدريجي

### المعرفة الأساسية:
- أمثلة الإدخال/الإخراج الملموسة هي أكثر الطرق فعالية لتوصيل التوقعات
- **التكرار الموجه بالاختبارات**: اكتب الاختبارات أولًا، ثم كرر بناءً على الإخفاقات
- نمط “المقابلة”: يطرح Claude أسئلة لكشف اعتبارات تصميم غير واضحة
- متى تقدم كل المشكلات في رسالة واحدة (مترابطة) مقابل متتابعة (مستقلة)

### المهارات الأساسية:
- تقديم 2–3 أمثلة إدخال/إخراج ملموسة لتوضيح متطلبات التحويل
- بناء مجموعات اختبار بالسلوك المتوقع، الحالات الحدية، ومتطلبات الأداء قبل التنفيذ
- استخدام نمط المقابلة لكشف جوانب التصميم (إبطال cache، أنماط الفشل)
- تقديم حالات اختبار ملموسة مع مدخلات عينة ومخرجات متوقعة للحالات الحدية

## 3.6 دمج Claude Code في خطوط CI/CD

### المعرفة الأساسية:
- العلم `-p` (أو `--print`) للوضع غير التفاعلي في خطوط الأتمتة
- `--output-format json` و`--json-schema` للمخرجات المنظمة في CI
- يوفر CLAUDE.md سياق المشروع (معايير الاختبار، معايير المراجعة) لـ Claude Code عند تشغيله من CI
- **عزل سياق الجلسة**: الجلسة نفسها التي ولدت الكود أقل فعالية في مراجعته من مثيل مستقل
- `--max-turns` و`--max-budget-usd` يضعان حدودًا للتشغيل دون مراقبة؛ `--system-prompt` يستبدل المطالبة الافتراضية، و`--append-system-prompt` يضيف إليها
- `REVIEW.md`: تعليمات المستودع الخاصة بمراجعة الكود فقط، وتُقرأ من الفرع الأساسي

### المهارات الأساسية:
- تشغيل Claude Code في CI باستخدام `-p` لتجنب التعليق بانتظار إدخال تفاعلي
- استخدام `--output-format json` + `--json-schema` للنتائج المنظمة (مثل تعليقات PR داخلية)
- تضمين نتائج المراجعة السابقة عند إعادة التشغيل بعد commits جديدة (الإبلاغ فقط عن الجديد/غير المُصلح)
- توثيق معايير الاختبار والfixtures المتاحة في CLAUDE.md لتحسين جودة توليد الاختبارات
- تضمين ملفات الاختبار الحالية في السياق عند توليد اختبارات جديدة لتجنب التكرار والحفاظ على الأسلوب
- وضع سقف لتشغيلات CI باستخدام `--max-turns` و`--max-budget-usd`
- وضع قواعد المراجعة فقط في `REVIEW.md` وإبقاء الاصطلاحات العامة في CLAUDE.md

---

# المجال 4: هندسة المطالبات والمخرجات المنظمة (20%)

## 4.1 تصميم مطالبات بمعايير صريحة لتحسين الدقة

### المعرفة الأساسية:
- المعايير الصريحة أكثر فعالية من التعليمات المبهمة (مثل “ارفع التعليقات فقط عندما تناقض الكود” بدل “افحص دقة التعليقات”)
- الإرشاد العام مثل “كن أكثر تحفظًا” يعمل أسوأ من معايير فئوية ملموسة
- أثر الإيجابيات الكاذبة على ثقة المطور: ارتفاع الإيجابيات الكاذبة في فئات معينة يقوض الثقة حتى في الفئات الدقيقة

### المهارات الأساسية:
- تعريف معايير المراجعة: ما يجب الإبلاغ عنه (أخطاء، أمن) وما يجب تجاهله (أسلوب بسيط)
- تعطيل الفئات ذات الإيجابيات الكاذبة العالية مؤقتًا
- تعريف معايير شدة صريحة مع أمثلة كود لكل مستوى

## 4.2 استخدام Few-shot لتحسين اتساق المخرجات

### المعرفة الأساسية:
- أمثلة few-shot هي أكثر الطرق فعالية لإنتاج إخراج منسق وقابل للتنفيذ باستمرار
- تستطيع few-shot توضيح التعامل مع الحالات الغامضة (اختيار الأداة، فجوات تغطية الاختبارات)
- تساعد few-shot النموذج على التعميم إلى أنماط جديدة بدل تكرار الافتراضات
- يمكن أن تقلل few-shot الهلوسة في مهام الاستخراج

### المهارات الأساسية:
- تقديم 2–4 أمثلة موجهة للسيناريوهات الغامضة مع مبررات
- تضمين أمثلة few-shot توضح صيغة الإخراج (الموقع، المشكلة، الشدة، الإصلاح المقترح)
- تقديم أمثلة تميز أنماط الكود المقبولة عن المشكلات الحقيقية
- تقديم أمثلة للاستخراج الصحيح من مستندات ذات بنى مختلفة

## 4.3 فرض المخرجات المنظمة باستخدام `tool_use` ومخططات JSON

### المعرفة الأساسية:
- `tool_use` مع JSON Schemas هو أوثق طريقة لضمان إخراج مطابق للمخطط وإزالة أخطاء JSON النحوية
- مع `tool_choice: "auto"` يستطيع النموذج إرجاع نص؛ ومع `"any"` يجب أن يستدعي أداة؛ والاختيار الإجباري يختار أداة محددة
- تزيل مخططات JSON الصارمة أخطاء الصيغة لكنها لا تمنع الأخطاء الدلالية (الإجماليات لا تتطابق، قيم في حقول خاطئة)
- تصميم المخطط: الحقول المطلوبة مقابل الاختيارية؛ قيم enum مع “other” مضافًا إليها حقل نصي للتفاصيل لقابلية التوسع

### المهارات الأساسية:
- تعريف أدوات استخراج بمخططات JSON Schemas وتحليل البيانات من نتائج `tool_use`
- استخدام `tool_choice: "any"` لضمان إخراج منظم عند وجود عدة مخططات
- فرض استدعاء أداة محددة: `tool_choice: {"type": "tool", "name": "extract_metadata"}`
- جعل الحقول اختيارية/nullable عندما قد لا يحتوي المصدر على المعلومة، لتجنب اختلاق القيم
- استخدام قيم enum مثل `"unclear"` و`"other"` مع حقول تفاصيل لتصنيف قابل للتوسع

## 4.4 تنفيذ التحقق وإعادة المحاولة وحلقات التغذية الراجعة لجودة الاستخراج

### المعرفة الأساسية:
- إعادة المحاولة مع ملاحظات الخطأ: تضمين أخطاء تحقق محددة في مطالبة إعادة المحاولة لتوجيه التصحيح
- إعادة المحاولة غير فعالة عندما تكون المعلومة غائبة ببساطة عن المصدر
- تصميم حلقة التغذية الراجعة: تتبع النمط الذي أطلق الملاحظة (`detected_pattern`)
- الأخطاء الدلالية (الإجماليات لا تتطابق) مقابل الأخطاء النحوية (التي يعالجها `tool_use`)

### المهارات الأساسية:
- مطالبات متابعة تتضمن المستند الأصلي، والاستخراج الخاطئ، وأخطاء التحقق المحددة
- تحديد متى تكون إعادة المحاولة غير فعالة (المعلومة المطلوبة موجودة فقط في مستند خارجي)
- تضمين حقول `detected_pattern` في الملاحظات لتحليل النتائج الإيجابية الخاطئة
- تصميم التصحيح الذاتي باستخراج كل من `calculated_total` و`stated_total` لاكتشاف التناقضات

## 4.5 تصميم استراتيجيات معالجة دفعات فعالة

### المعرفة الأساسية:
- Message Batches API: توفير 50%، ونافذة معالجة حتى 24 ساعة، ولا ضمانات SLA للكمون
- المعالجة بالدفعات مناسبة للمهام غير الحاجبة (التقارير الليلية، عمليات التدقيق) وغير مناسبة للمهام الحاجبة (الفحوصات قبل الدمج)
- Batch API لا يدعم استدعاء الأدوات متعدد الأدوار داخل طلب واحد
- حقول `custom_id` تربط الطلب بالاستجابة داخل الدفعات

### المهارات الأساسية:
- استخدام API المتزامن للفحوصات الحاجبة، وBatch API لأحمال العمل الليلية/الأسبوعية
- تخطيط وتيرة إرسال الدفعات وفق متطلبات SLA (مثلًا نوافذ كل 4 ساعات لضمان 30 ساعة مع معالجة تستغرق 24 ساعة)
- معالجة الإخفاقات بإعادة إرسال المستندات الفاشلة فقط (المحددة عبر `custom_id`)
- تحسين المطالبات تكراريًا على عينة قبل تشغيل المعالجة واسعة النطاق

## 4.6 تصميم بنى مراجعة متعددة المثيلات ومتعددة المرور

### المعرفة الأساسية:
- حدود المراجعة الذاتية: يحتفظ النموذج بسياق استدلاله ويقل احتمال أن يعترض على قراراته
- مثيلات المراجعة المستقلة (بلا سياق التوليد) أفضل في العثور على المشكلات الدقيقة
- المراجعة متعددة المرور: تحليل محلي لكل ملف مع مرور تكاملي بين الملفات لتجنب تشتت الانتباه

### المهارات الأساسية:
- استخدام مثيل Claude ثانٍ مستقل لمراجعة التغييرات بلا سياق التوليد
- تقسيم مراجعات الملفات المتعددة إلى مرور لكل ملف ومرور تكاملي لتحليل تدفق البيانات بين الملفات
- استخدام مرور تحقق مع ثقة يقيّمها النموذج ذاتيًا لتوجيه المراجعات بطريقة معايَرة

---

# المجال 5: إدارة السياق والموثوقية (15%)

## 5.1 إدارة سياق المحادثة للحفاظ على المعلومات الحرجة

### المعرفة الأساسية:
- مخاطر التلخيص التدريجي: تُختزل القيم الرقمية والنسب المئوية والتواريخ في ملخصات مبهمة
- تأثير lost-in-the-middle: تعالج النماذج بداية المدخلات الطويلة ونهايتها بموثوقية، لكنها قد تغفل نتائج من المنتصف
- قد تتراكم مخرجات الأدوات في السياق بشكل لا يتناسب مع أهميتها (40+ حقلًا بينما المطلوب 5)
- أهمية إرسال سجل المحادثة الكامل في طلبات API اللاحقة
- النوافذ المنزلقة على سجل المحادثة والنتائج المسترجعة: احتفظ بآخر الأدوار كاملة، ولخّص الأقدم أو احذفه
- تعريفات الأدوات تشغل السياق أيضًا: اسم كل أداة ووصفها ومخططها يُرسل مع كل طلب

### المهارات الأساسية:
- استخراج الحقائق المتعلقة بالمعاملات إلى كتلة دائمة من “حقائق الحالة” خارج السجل الملخَّص
- تقليم مخرجات الأدوات المطولة إلى الحقول ذات الصلة
- وضع النتائج الرئيسية في بداية البيانات المجمعة مع عناوين أقسام صريحة
- إلزام الوكلاء الفرعيين بتضمين البيانات الوصفية (التواريخ، المصادر) في المخرجات المنظمة
- إعطاء الوكيل الأدوات التي تحتاجها مهمته فقط، لتوفير السياق وتحسين اختيار الأدوات

## 5.2 تصميم أنماط تصعيد فعالة وحل الغموض

### المعرفة الأساسية:
- محفزات التصعيد المناسبة: طلب صريح لإنسان، فجوات/استثناءات في السياسة، العجز عن إحراز تقدم
- التصعيد الفوري (طلب صريح) مقابل محاولة الحل (ضمن نطاق الوكيل)
- تحليل المشاعر والتقييمات الذاتية لثقة النموذج مؤشرات غير موثوقة على تعقيد الحالة
- تعدد مطابقات العملاء يتطلب طلب معرفات إضافية، لا التخمين الاستدلالي

### المهارات الأساسية:
- معايير تصعيد صريحة مع أمثلة few-shot في مطالبة النظام
- تنفيذ الطلبات الصريحة لإنسان فورًا دون تحقيق إضافي
- التصعيد عندما تكون السياسة غامضة أو صامتة بشأن طلب محدد
- طلب معرفات إضافية عندما تحتوي نتائج الأدوات على عدة مطابقات

## 5.3 تنفيذ استراتيجيات انتشار الأخطاء في الأنظمة متعددة الوكلاء

### المعرفة الأساسية:
- سياق الخطأ المنظم (نوع الفشل، الاستعلام، النتائج الجزئية، البدائل) يتيح للمنسق تعافيًا أذكى
- التمييز بين فشل الوصول (المهلات تتطلب قرارًا بإعادة المحاولة) والنتائج الفارغة الصالحة (لا توجد تطابقات)
- حالات الخطأ العامة (“البحث غير متاح”) تخفي سياقًا قيّمًا عن المنسق
- الكتم الصامت للخطأ وإلغاء سير العمل كله بسبب فشل واحد كلاهما نمط مضاد

### المهارات الأساسية:
- إرجاع سياق خطأ منظم: نوع الفشل، ما الذي جرت محاولته، النتائج الجزئية، البدائل الممكنة
- التمييز بين فشل الوصول والنتائج الفارغة الصالحة
- تنفيذ التعافي المحلي في الوكلاء الفرعيين للأخطاء العابرة؛ وتمرير الأخطاء غير القابلة للتعافي فقط مع النتائج الجزئية
- توضيح التغطية في التركيب: ما هو مدعوم جيدًا مقابل أين تبقى الفجوات

## 5.4 إدارة السياق بكفاءة عند التحقيق في قواعد كود كبيرة

### المعرفة الأساسية:
- تدهور السياق في الجلسات الطويلة: يبدأ النموذج في إنتاج إجابات غير مستقرة والإشارة إلى “أنماط نموذجية” بدل أصناف محددة
- ملفات scratchpad تحفظ النتائج الرئيسية عبر حدود السياق
- التفويض إلى الوكلاء الفرعيين يعزل إخراج الاكتشاف المطول
- الحفظ المنظم للحالة يتيح التعافي بعد الأعطال

### المهارات الأساسية:
- إنشاء وكلاء فرعيين لأسئلة محددة مع إبقاء التنسيق عالي المستوى في الوكيل الرئيسي
- استخدام ملفات scratchpad لتخزين النتائج الرئيسية والرجوع إليها لاحقًا
- تلخيص النتائج الرئيسية قبل إنشاء وكلاء فرعيين للمرحلة التالية
- استخدام `/compact` لتقليل استهلاك السياق أثناء التحقيقات الطويلة

## 5.5 تصميم workflows برقابة بشرية ومعايرة ثقة

### المعرفة الأساسية:
- المقاييس الإجمالية (مثل دقة كلية 97%) قد تخفي أداءً ضعيفًا في أنواع مستندات أو حقول محددة
- أخذ العينات العشوائية الطبقية يقيس معدلات الخطأ في عمليات الاستخراج عالية الثقة
- معايرة الثقة على مستوى الحقل باستخدام مجموعات تحقق موسومة
- التحقق من الدقة حسب نوع المستند وشريحة الحقل قبل الأتمتة

### المهارات الأساسية:
- تنفيذ أخذ العينات العشوائية الطبقية لاكتشاف أنماط أخطاء جديدة
- تحليل الدقة حسب نوع المستند والحقل للتحقق من ثبات الأداء
- إخراج درجات ثقة على مستوى الحقل ومعايرة عتبات المراجعة باستخدام بيانات موسومة
- توجيه عمليات الاستخراج منخفضة الثقة أو ذات المصادر الغامضة إلى المراجعة البشرية

## 5.6 الحفاظ على المصدرية والتعامل مع عدم اليقين في التركيب متعدد المصادر

### المعرفة الأساسية:
- تضيع الإسناد أثناء التلخيص ما لم تُحفظ روابط “الادعاء → المصدر”
- يجب الحفاظ على الروابط المنظمة أثناء التجميع
- التعامل مع الإحصاءات المتعارضة بتوضيح التعارض مع الإسناد بدل اختيار قيمة واحدة اعتباطيًا
- تضمين تواريخ النشر/الجمع لتجنب قراءة الفروق الزمنية على أنها تناقضات

### المهارات الأساسية:
- إلزام الوكلاء الفرعيين بإخراج روابط “الادعاء → المصدر” (URL، اسم المستند، الاقتباسات)
- هيكلة التقارير لفصل النتائج الثابتة عن المتنازع عليها
- الحفاظ على القيم المتعارضة مع التوضيحات وتمريرها إلى المنسق للتوفيق بينها
- تضمين تواريخ النشر للتفسير الزمني الصحيح
- عرض المحتوى حسب نوعه: البيانات المالية في جداول، والأخبار نثرًا، والنتائج التقنية في قوائم منظمة

---

# تمارين عملية

## التمرين 1: وكيل متعدد الأدوات مع منطق تصعيد

**الهدف:** تصميم حلقة وكيل مع تكامل الأدوات، ومعالجة أخطاء منظمة، وتصعيد.

**الخطوات:**
1. عرّف 3–4 أدوات MCP بأوصاف مفصلة، وتضمين أداتين متشابهتين لاختبار اختيار الأداة.
2. نفذ حلقة وكيل تفحص `stop_reason` (`"tool_use"` / `"end_turn"`).
3. أضف استجابات أخطاء منظمة: `errorCategory`, `isRetryable`, description.
4. نفذ interceptor hook يمنع العمليات فوق حد معين ويوجهها إلى التصعيد.
5. اختبر الطلبات متعددة الجوانب.

**المجالات:** 1 (بنية الوكيل)، 2 (الأدوات وMCP)، 5 (السياق والموثوقية)

---

## التمرين 2: إعداد Claude Code لتطوير الفريق

**الهدف:** إعداد CLAUDE.md، والأوامر المخصصة، والقواعد الخاصة بالمسارات، وخوادم MCP.

**الخطوات:**
1. أنشئ CLAUDE.md على مستوى المشروع يحتوي على المعايير العامة.
2. أنشئ ملفات `.claude/rules/` مع YAML frontmatter لمناطق كود مختلفة (`paths: ["src/api/**/*"]`, `paths: ["**/*.test.*"]`).
3. أنشئ skill على مستوى المشروع تحت `.claude/skills/` مع `context: fork` و`allowed-tools`.
4. أعد خادم MCP في `.mcp.json` باستخدام متغيرات البيئة + override شخصي في `~/.claude.json`.
5. اختبر وضع التخطيط مقابل التنفيذ المباشر على مهام ذات تعقيد مختلف.

**المجالات:** 3 (إعداد Claude Code)، 2 (الأدوات وMCP)

---

## التمرين 3: خط استخراج بيانات منظمة

**الهدف:** مخططات JSON، و`tool_use` للمخرجات المنظمة، وحلقات التحقق/إعادة المحاولة، ومعالجة الدفعات.

**الخطوات:**
1. عرّف أداة استخراج مع JSON schema (حقول required/optional، وenums مع `"other"`، وحقول nullable).
2. ابنِ حلقة تحقق: عند الخطأ، أعد المحاولة مع المستند، والاستخراج غير الصحيح، وخطأ التحقق المحدد.
3. أضف أمثلة few-shot لمستندات ببنى مختلفة.
4. استخدم batch processing عبر Message Batches API: 100 مستند، وتعامل مع الإخفاقات عبر `custom_id`.
5. وجّه الحالات إلى البشر: درجات ثقة على مستوى الحقول، وتحليل حسب نوع المستند.

**المجالات:** 4 (هندسة المطالبات)، 5 (السياق والموثوقية)

---

## التمرين 4: تصميم وتصحيح خط بحث متعدد الوكلاء

**الهدف:** تنسيق الوكلاء الفرعيين، وتمرير السياق، وانتشار الأخطاء، والتركيب مع تتبع المصادر.

**الخطوات:**
1. منسق مع أكثر من وكيل فرعي (`allowedTools` يتضمن `"Agent"`، ويُسمّى `"Task"` في دليل الاختبار؛ ويتم تمرير السياق صراحة داخل المطالبات).
2. شغّل الوكلاء الفرعيين بالتوازي عبر عدة استدعاءات `Task` في استجابة واحدة.
3. اطلب إخراجًا منظمًا من الوكيل الفرعي: claim، quote، source URL، publication date.
4. حاكِ timeout لوكيل فرعي: أعد سياق خطأ منظم إلى المنسق وتابع بالنتائج الجزئية.
5. اختبر البيانات المتعارضة: احتفظ بالقيمتين مع الإسناد، وافصل النتائج المؤكدة عن المتنازع عليها.

**المجالات:** 1 (بنية الوكيل)، 2 (الأدوات وMCP)، 5 (السياق والموثوقية)

---

# الملحق: التقنيات والمفاهيم

| التقنية | الجوانب الأساسية |
|---|---|
| **Claude Agent SDK** | AgentDefinition، حلقات الوكيل، `stop_reason`، الخطافات (PostToolUse)، إنشاء الوكلاء الفرعيين عبر Task (الآن أداة Agent)، و`allowedTools` |
| **Model Context Protocol (MCP)** | خوادم MCP، الأدوات، الموارد، `isError`، أوصاف الأدوات، `.mcp.json`، متغيرات البيئة |
| **Claude Code** | هرمية CLAUDE.md، و`.claude/rules/` مع glob patterns، و`.claude/commands/`، و`.claude/skills/` مع SKILL.md، ووضع التخطيط، و`/compact`، و`--resume`، و`fork_session`، وقواعد الأذونات، والخطافات في الإعدادات، و`REVIEW.md` |
| **Claude Code CLI** | `-p` / `--print` للوضع غير التفاعلي، و`--output-format json`، و`--json-schema`، و`--max-turns`، و`--max-budget-usd`، و`--system-prompt`، و`--append-system-prompt`، و`--fork-session` |
| **Claude API** | `tool_use` مع JSON schemas، و`tool_choice` (`"auto"`/`"any"`/forced/`"none"`)، و`stop_reason`، و`max_tokens`، وsystem prompts |
| **Message Batches API** | توفير 50%، نافذة تصل إلى 24 ساعة، `custom_id`، لا يدعم tool calling متعدد الأدوار |
| **JSON Schema** | required مقابل optional، الحقول nullable، أنواع enum، `"other"` + detail، الوضع الصارم |
| **Pydantic** | التحقق من المخطط، الأخطاء الدلالية، حلقات التحقق/إعادة المحاولة |
| **الأدوات المدمجة** | Read, Write, Edit, Bash, Grep, Glob — الغرض ومعايير الاختيار |
| **Few-shot prompting** | أمثلة موجهة للحالات الغامضة، والتعميم إلى أنماط جديدة |
| **Prompt chaining** | تفكيك متتابع إلى تمريرات مركزة |
| **نافذة السياق** | ميزانيات الرموز، التلخيص التدريجي، “lost in the middle”، ملفات scratchpad، النوافذ المنزلقة، حجم تعريفات الأدوات |
| **إدارة الجلسات** | Resume، و`fork_session`، والجلسات المسماة، وعزل السياق |
| **معايرة الثقة** | درجات على مستوى الحقول، والمعايرة على بيانات موسومة، والعينات الطبقية |

---

# مواضيع خارج النطاق

المواضيع المجاورة التالية **لن تكون ضمن الاختبار**:

- Fine-tuning نماذج Claude أو تدريب نماذج مخصصة
- مصادقة Claude API أو الفوترة أو إدارة الحساب
- تفاصيل التنفيذ في لغات برمجة أو أطر عمل محددة، باستثناء ما يلزم لإعداد الأدوات/المخططات
- نشر أو استضافة خوادم MCP، مثل البنية التحتية، والشبكات، وcontainer orchestration
- البنية الداخلية لـ Claude، أو عملية التدريب، أو model weights
- Constitutional AI أو RLHF أو منهجيات تدريب السلامة
- نماذج embeddings أو تفاصيل تنفيذ vector database
- Computer use، مثل أتمتة المتصفح أو التفاعل مع سطح المكتب
- قدرات تحليل الصور (Vision)
- Streaming API أو server-sent events
- Rate limiting أو quotas أو حسابات تكلفة API التفصيلية
- OAuth أو تدوير API keys أو تفاصيل بروتوكولات المصادقة
- إعدادات خاصة بمزودي السحابة مثل AWS أو GCP أو Azure
- مقاييس الأداء أو مقارنة النماذج
- تفاصيل تنفيذ prompt caching، باستثناء معرفة أنه موجود
- خوارزميات عدّ الرموز أو تفاصيل tokenization

---

# توصيات الاستعداد

1. **ابنِ وكيلًا باستخدام Claude Agent SDK** — نفذ حلقة وكيل كاملة مع tool calling، ومعالجة الأخطاء، وإدارة الجلسات. تدرب على الوكلاء الفرعيين وتمرير السياق الصريح.

2. **أعد Claude Code لمشروع حقيقي** — استخدم هرمية CLAUDE.md، والقواعد الخاصة بالمسارات في `.claude/rules/`، والمهارات مع `context: fork` و`allowed-tools`، وتكامل خوادم MCP.

3. **صمم واختبر أدوات MCP** — اكتب أوصافًا تميز الأدوات المتشابهة، وأرجع أخطاء منظمة مع فئات وretry flags، واختبرها ضد طلبات مستخدم غامضة.

4. **ابنِ خط استخراج بيانات** — استخدم `tool_use` مع JSON schemas، وحلقات validation/retry، وحقول optional/nullable، ومعالجة الدفعات عبر Message Batches API.

5. **تدرب على هندسة المطالبات** — أضف أمثلة few-shot للحالات الغامضة، ومعايير مراجعة صريحة، وبنى متعددة المرور لمراجعات الكود الكبيرة.

6. **ادرس أنماط إدارة السياق** — استخرج الحقائق من المخرجات المطولة، واستخدم ملفات scratchpad، وفوض الاكتشاف إلى الوكلاء الفرعيين للتعامل مع حدود السياق.

7. **افهم التصعيد وإدخال الإنسان في الحلقة** — متى تصعّد: فجوات السياسة، طلب المستخدم الصريح، عدم القدرة على إحراز تقدم، وworkflows التوجيه حسب الثقة.

8. **خذ اختبارًا تدريبيًا قبل الاختبار الحقيقي.** فهو يستخدم السيناريوهات والصيغة نفسها.

---

<!-- claude-guides-cta -->
> **تدرّب عبر الإنترنت:** أسئلة تدريبية مجانية واختبارات موقوتة لامتحانات شهادات Claude الخمسة كلها على [claude-guides.com](https://claude-guides.com/ar/?utm_source=github&utm_medium=study_guide&utm_campaign=guide_ar)
