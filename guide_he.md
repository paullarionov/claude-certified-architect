# Claude Certified Architect — תעודת Foundations

## מדריך לימוד (מבוסס על מדריך המבחן הרשמי)

<!-- claude-guides-cta -->
> **תרגלו אונליין:** שאלות תרגול בחינם ומבחנים עם הגבלת זמן לכל חמשת מבחני ההסמכה של Claude באתר [claude-guides.com](https://claude-guides.com/he/) · [מבחן מעשי של 60 שאלות](https://claude-guides.com/practice/?lang=he#/ccar-f-practical)

---

## הקדמה

תעודת **Claude Certified Architect — Foundations** מאשרת שמומחה מסוגל לקבל החלטות מאוזנות (trade-off) בעת מימוש פתרונות אמיתיים מבוססי Claude. המבחן בוחן ידע יסודי ב-Claude Code, ב-Claude Agent SDK, ב-Claude API וב-Model Context Protocol (MCP) — הטכנולוגיות המרכזיות לבניית אפליקציות פרודקשן עם Claude.

שאלות המבחן מבוססות על תרחישי תעשייה ריאליסטיים: בניית מערכות סוכן (agentic) לתמיכת לקוחות, תכנון פייפליין מחקר רב-סוכני, אינטגרציה של Claude Code ב-CI/CD, יצירת כלי פרודוקטיביות למפתחים, וחילוץ נתונים מובנים ממסמכים לא-מובנים.

---

## הפרופיל המבוקש

המועמד האידיאלי הוא **ארכיטקט פתרונות (solution architect)** שמתכנן ומשגר אפליקציות פרודקשן עם Claude. רצויה לפחות חצי שנת ניסיון מעשי ב:

- **Claude Agent SDK** — אורקסטרציה רב-סוכנית, הענקת משימות לתת-סוכנים, אינטגרציית כלים, hooks של מחזור חיים
- **Claude Code** — CLAUDE.md, שרתי MCP, Agent Skills, מצב תכנון (planning mode)
- **Model Context Protocol (MCP)** — כלים ומשאבים לאינטגרציה אל ה-backend
- **הנדסת פרומפט** — JSON schemas, דוגמאות few-shot, תבניות לחילוץ נתונים
- **חלון הקשר (context window)** — עבודה עם מסמכים ארוכים, העברת הקשר רב-סוכני
- **פייפליין CI/CD** — code review אוטומטי, יצירת בדיקות
- **הסלמה ואמינות** — טיפול בשגיאות, human-in-the-loop

---

## פורמט המבחן

| פרמטר | ערך |
|---|---|
| סוג שאלה | בחירה מרובה (1 נכון מתוך 4) |
| ניקוד | סולם 100–1000, ציון עובר **720** |
| עונש על ניחוש | אין (תענו על כל שאלה!) |
| תרחישים | 4 מתוך 8 אפשריים (בחירה אקראית) |

---

## תוכן המבחן: 5 דומיינים

| דומיין | משקל |
|---|---|
| 1. ארכיטקטורת סוכנים ואורקסטרציה | **27%** |
| 2. עיצוב כלים ואינטגרציית MCP | **18%** |
| 3. הגדרות Claude Code וזרימות עבודה | **20%** |
| 4. הנדסת פרומפט ופלט מובנה | **20%** |
| 5. ניהול הקשר ואמינות | **15%** |

---

## תרחישי המבחן

### תרחיש 1: סוכן תמיכת לקוחות
אתם בונים סוכן שמטפל בהחזרות, מחלוקות חיוב ובעיות חשבון תוך שימוש ב-Claude Agent SDK. הסוכן משתמש בכלי MCP (`get_customer`, `lookup_order`, `process_refund`, `escalate_to_human`). היעד הוא 80%+ פתרון במגע ראשון עם הסלמה מתאימה.

### תרחיש 2: יצירת קוד עם Claude Code
אתם משתמשים ב-Claude Code להאצת פיתוח: יצירת קוד, refactoring, debugging, תיעוד. צריך לשלב פקודות slash מותאמות אישית והגדרות CLAUDE.md, ולהבין מתי להשתמש במצב תכנון.

### תרחיש 3: מערכת מחקר רב-סוכנית
סוכן מתאם מאציל משימות לתת-סוכנים מתמחים: מחקר אינטרנטי, ניתוח מסמכים, סינתזה, ויצירת דוחות. המערכת חייבת להפיק דוחות מלאים עם ציטוטים.

### תרחיש 4: כלי פרודוקטיביות למפתחים
הסוכן עוזר למהנדסים לחקור codebase לא-מוכר, לייצר boilerplate ולאוטומט משימות שגרתיות. נעשה שימוש בכלים מובנים (Read, Write, Bash, Grep, Glob) ובשרתי MCP.

### תרחיש 5: Claude Code ל-Continuous Integration
שילוב Claude Code בפייפליין CI/CD ל-code review אוטומטי, יצירת בדיקות ופידבק על PR. הפרומפטים חייבים להיות מתוכננים למזער false positives.

### תרחיש 6: חילוץ נתונים מובנים
המערכת מחלצת מידע ממסמכים לא-מובנים, מאמתת פלט מול JSON schema ושומרת על דיוק גבוה. עליה לטפל נכון במקרי קצה.

### תרחיש 7: דפוסי ארכיטקטורת AI שיחתי
אתם מתכננים מערכות שיחה רב-תורניות שמכסות ניהול חלון הקשר, התמדה של הוראות בין תורים, אסטרטגיות זיכרון, עיצוב כלים לביצוע בטוח, וטיפול בקלט משתמש דו-משמעי או סותר.

### תרחיש 8: כלי AI סוכניים *(תוכן חסר — עזרו לנו להשלים!)*
תרחיש זה דווח על ידי נבחנים אך טרם כוסה במדריך.

---

# תיעוד רשמי

| משאב | כתובת |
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

# חלק I: יסודות תיאורטיים

חלק זה מכסה את כל התיאוריה שצריך לעבור בהצלחה את המבחן. החומר מאורגן לפי טכנולוגיות ומושגים ולא לפי דומיינים — כך בונים הבנה עמוקה יותר של כל נושא.

---

# פרק 1: Claude API — יסודות אינטראקציה עם המודל

> תיעוד: [Messages API](https://platform.claude.com/docs/en/api/messages) | [Prompt Engineering](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/overview)

## 1.1 מבנה בקשת API

ה-Claude API פועל על פי מודל בקשה–תגובה. כל בקשה ל-Claude Messages API כוללת:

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

**שדות מפתח:**
- `model` — בחירת מודל (`claude-opus-4-6`, `claude-sonnet-4-6`, `claude-haiku-4-5`)
- `max_tokens` — מספר טוקנים מקסימלי בתגובה
- `system` — system prompt (מגדיר התנהגות המודל)
- `messages` — היסטוריית שיחה (**חובה לשלוח את ההיסטוריה המלאה** כדי לשמור על קוהרנטיות)
- `tools` — הגדרות הכלים הזמינים
- `tool_choice` — אסטרטגיית בחירת כלי

## 1.2 תפקידי הודעות (Message Roles)

מערך ה-`messages` משתמש בשני תפקידי שיח ותפקיד הנחיה נוסף אחד:
- `user` — הודעות משתמש, כולל תוצאות כלים (נשלחות כ-content block מסוג `tool_result` בתוך הודעה בתפקיד `user`, ולא כתפקיד `tool` נפרד)
- `assistant` — תגובות המודל (כלולות בשליחת היסטוריה), כולל בקשות לשימוש בכלים (content blocks מסוג `tool_use`)
- `system` — ניתן להגדיר דרך השדה העליון `system` (חל מהתור הראשון) או באופן משולב בתוך `messages` כ-`{"role": "system", ...}` (חל מאותה נקודה ואילך, בכפוף לכללי מיקום — ראו בהמשך)

תוצאות כלים אינן נשלחות כהודעה בתפקיד `"tool"`. הן נשלחות כהודעה בתפקיד `user` שתוכנה כולל content block מסוג `tool_result`:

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

`system` יכול להופיע גם כתפקיד ישירות בתוך מערך ה-`messages`, לא רק דרך הפרמטר העליון `system`. מטרת הדבר היא להוסיף הנחיות באמצע השיחה מבלי לבטל את ה-prefix השמור במטמון (cache) של השדה העליון `system`. לכך יש כללי מיקום מסוימים:
- חייב לבוא מיד אחרי תור `user` (כולל כזה שמכיל בלוקי `tool_result`) או תור `assistant` שמסתיים בשימוש בכלי מצד השרת.
- חייב לקדום תור `assistant` או להיות האחרון במערך.
- אינו יכול לשבת בין בלוק `tool_use` ל-`tool_result` שלו — עשיית כך מחזירה שגיאת 400.
- הודעות `system` מאוחרות יותר (כולל כאלה שבאמצע השיחה) גוברות על קודמות ועל השדה העליון `system` עבור התורות הבאים.

**חשוב במיוחד:** בכל בקשת API חייבים לשלוח את **כל היסטוריית השיחה**. המודל לא שומר state בין בקשות — כל קריאה עצמאית.

## 1.3 השדה `stop_reason` בתגובה

תגובת Claude API כוללת `stop_reason` שמציין מדוע המודל הפסיק לייצר:

| ערך | תיאור | פעולה |
|---|---|---|
| `"end_turn"` | המודל סיים את תגובתו | הציגו תוצאה למשתמש |
| `"tool_use"` | המודל רוצה לקרוא לכלי | הריצו את הכלי והחזירו תוצאה |
| `"max_tokens"` | הגעתם לגבול טוקנים | התגובה קטומה; ייתכן שצריך להגדיל גבול |
| `"stop_sequence"` | נתקלתם ב-stop sequence | טפלו לפי לוגיקת האפליקציה |

במערכות סוכן `"tool_use"` ו-`"end_turn"` הם החשובים ביותר — הם שולטים בלולאת הסוכן.

## 1.4 System Prompt

ה-system prompt הוא הוראה מיוחדת שמגדירה הקשר וכללי התנהגות. הוא:
- לא חלק ממערך ה-`messages`; מועבר בנפרד בשדה `system`
- בעדיפות גבוהה יותר מהודעות משתמש
- נטען פעם אחת וחל לאורך כל השיחה
- משמש להגדרת תפקיד, מגבלות ופורמט פלט

**חשוב למבחן:** ניסוח של system prompt יכול ליצור אסוציאציות לא-רצויות לכלים. למשל, הוראה כמו "תאמת תמיד את הלקוח" עלולה לגרום למודל להשתמש יותר מדי ב-`get_customer`, גם כשזה לא נחוץ.

## 1.5 חלון הקשר (Context Window)

חלון ההקשר הוא הכמות הכוללת של טקסט (בטוקנים) שהמודל יכול לעבד בבת אחת. הוא כולל:
- system prompt
- היסטוריית ההודעות המלאה
- הגדרות כלים
- תוצאות כלים

**בעיות מפתח של חלון ההקשר:**

1. **אפקט lost-in-the-middle:** מודלים מעבדים מידע באמינות בהתחלה ובסוף של קלט ארוך, אבל עלולים לפספס פרטים באמצע. מיתון: מקמו מידע קריטי קרוב לתחילה או לסוף.

2. **הצטברות תוצאות כלי:** כל קריאה לכלי מוסיפה פלט להקשר. אם כלי מחזיר 40+ שדות אבל רק 5 רלוונטיים — רוב ההקשר מבוזבז.

3. **סיכום פרוגרסיבי:** בעת דחיסת היסטוריה, ערכים מספריים, אחוזים ותאריכים אובדים לעיתים והופכים מעורפלים ("בערך", "בקירוב", "כמה").

---

# פרק 2: Tools ו-`tool_use`

> תיעוד: [Tool Use](https://platform.claude.com/docs/en/build-with-claude/tool-use)

## 2.1 מה זה `tool_use`

`tool_use` הוא מנגנון שמאפשר ל-Claude לקרוא לפונקציות חיצוניות. המודל לא מריץ קוד בעצמו — הוא מייצר בקשת קריאה מובנית; הקוד שלכם מריץ אותה ומחזיר את התוצאה.

## 2.2 הגדרת כלי

כל כלי מוגדר באמצעות JSON schema:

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

**היבטים קריטיים של תיאור הכלי:**

1. **התיאור הוא מנגנון הבחירה העיקרי.** LLM בוחר כלים על בסיס התיאור שלהם. תיאורים מינימליים ("מאחזר מידע לקוח") מובילים לטעויות כשכלים חופפים.

2. **כללו בתיאור:**
   - מה הכלי עושה ומחזיר
   - פורמטי קלט וערכים לדוגמה
   - מקרי קצה ומגבלות
   - מתי להשתמש בכלי הזה לעומת חלופות דומות

3. **הימנעו** מתיאורים זהים או חופפים בין כלים. אם ל-`analyze_content` ו-`analyze_document` יש תיאורים כמעט זהים — המודל יבלבל ביניהם.

4. **כלים מובנים מול כלי MCP:** סוכנים עשויים להעדיף כלים מובנים (Read, Grep) על פני כלי MCP עם פונקציונליות דומה. כדי למנוע — חזקו את תיאורי כלי MCP: הדגישו יתרונות קונקרטיים, נתונים ייחודיים או הקשר שכלים מובנים לא יכולים לספק.

## 2.3 הפרמטר `tool_choice`

`tool_choice` שולט באופן שבו המודל בוחר כלים:

| ערך | התנהגות | מתי להשתמש |
|---|---|---|
| `{"type": "auto"}` | המודל מחליט אם לקרוא לכלי או לענות בטקסט | ברירת מחדל לרוב המקרים |
| `{"type": "any"}` | המודל **חייב** לקרוא לאיזשהו כלי | כשצריך פלט מובנה מובטח |
| `{"type": "tool", "name": "extract_metadata"}` | המודל **חייב** לקרוא לכלי ספציפי | כשצריך לכפות צעד ראשון / סדר הפעלה |

**תרחישים חשובים:**
- `tool_choice: "any"` + מספר כלי חילוץ → המודל בוחר את המתאים ביותר אבל אתם עדיין מקבלים פלט מובנה
- בחירה כפויה → כשחייבים להבטיח פעולה ראשונה מסוימת (למשל `extract_metadata` לפני העשרה)

## 2.4 JSON Schemas לפלט מובנה

שימוש ב-`tool_use` עם JSON schemas הוא הדרך **האמינה ביותר** לקבל פלט מובנה מ-Claude. הוא:
- מבטיח JSON תקין מבחינה תחבירית (אין סוגריים חסרים, פסיקים מיותרים)
- אוכף את המבנה הנדרש (שדות required נוכחים)
- **לא** מבטיח נכונות סמנטית (ערכים עדיין יכולים להיות שגויים)

**עיצוב סכמה — עקרונות מפתח:**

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

**כללי עיצוב סכמה:**
1. **Required מול optional:** סמנו שדות כ-required רק אם המידע תמיד זמין. שדות required דוחפים את המודל לבדות ערכים כשהמידע חסר.
2. **שדות nullable:** השתמשו ב-`"type": ["string", "null"]` למידע שעלול להיות חסר. המודל יכול להחזיר `null` במקום להזות.
3. **Enums עם `"other"`:** הוסיפו `"other"` + שדה פירוט כדי לא לאבד נתונים מחוץ לקטגוריות שהגדרתם מראש.
4. **Enum `"unclear"`:** למקרים שבהם המודל לא יכול לבחור קטגוריה בביטחון — `"unclear"` כן הוא טוב יותר מקטגוריה שגויה.

## 2.5 שגיאות תחביריות מול סמנטיות

| סוג שגיאה | דוגמה | מיתון |
|---|---|---|
| **תחבירית** | JSON לא תקין, סוג שדה שגוי | `tool_use` עם JSON schema (מבטל) |
| **סמנטית** | סכומים לא מסתכמים, ערך בשדה לא נכון, הזיה | בדיקות אימות, retry-with-feedback, self-correction |

---

# פרק 3: Claude Agent SDK — בניית מערכות סוכן

> תיעוד: [Agent SDK](https://platform.claude.com/docs/en/agent-sdk/overview) | [Hooks](https://platform.claude.com/docs/en/agent-sdk/hooks) | [Subagents](https://platform.claude.com/docs/en/agent-sdk/subagents) | [Sessions](https://platform.claude.com/docs/en/agent-sdk/sessions)

## 3.1 מהי לולאת סוכן (Agentic Loop)

לולאת הסוכן היא הדפוס הליבתי לביצוע משימות אוטונומיות. המודל לא רק עונה — הוא מבצע רצף פעולות:

```
1. שלחו בקשה ל-Claude עם כלים
2. קבלו תגובה
3. בדקו stop_reason:
   - "tool_use" -> הריצו את הכלי, צרפו תוצאה להיסטוריה, חזרו לצעד 1
   - "end_turn" -> המשימה הושלמה, הציגו תוצאה למשתמש
4. חזרו עד להשלמה
```

**זוהי גישה model-driven:** Claude מחליט באיזה כלי לקרוא בא הלאה על בסיס הקשר ותוצאות קודמות. שונה מעצי החלטה מקודדים-קשיחים שבהם הרצף קבוע מראש.

**אנטי-פטרנים (להימנע):**
- ניתוח טקסט של ה-assistant כדי לזהות סיום ("Task completed")
- שימוש בגבול איטרציות שרירותי (`max_iterations=5`) כתנאי עצירה ראשי
- בדיקה אם ה-assistant ייצר תוכן טקסטואלי כאות סיום

**גישה נכונה:** הסימן האמין היחיד לסיום הוא `stop_reason == "end_turn"`.

## 3.2 הגדרת `AgentDefinition`

`AgentDefinition` הוא אובייקט הגדרת הסוכן ב-Claude Agent SDK:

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

**פרמטרים מרכזיים:**
- `name` / `description` — זיהוי ותיאור הסוכן
- `system_prompt` — system prompt עם הוראות
- `allowed_tools` — רשימת הכלים המותרים (עקרון הרשאה מינימלית)

## 3.3 Hub-and-Spoke: מתאם ותת-סוכנים

ארכיטקטורה רב-סוכנית בדרך כלל בנויה כטופולוגיית hub-and-spoke:

```
         Coordinator
        /     |      \
   Subagent1  Subagent2  Subagent3
    (search)   (analysis)   (synthesis)
```

**המתאם אחראי על:**
- פירוק המשימה לתת-משימות
- החלטה אילו תת-סוכנים נדרשים (בחירה דינמית)
- האצלת עבודה לתת-סוכנים
- צבירה ואימות תוצאות
- טיפול בשגיאות ו-retries
- העברת תוצאות למשתמש

**עקרון קריטי: לתת-סוכנים יש הקשר מבודד.**
- תת-סוכנים **אינם** יורשים אוטומטית את היסטוריית השיחה של המתאם
- כל ההקשר הנדרש חייב להיות **מועבר במפורש** בפרומפט של תת-הסוכן
- תת-סוכנים לא חולקים זיכרון בין קריאות
- כל התקשורת זורמת דרך המתאם (לצורך תצפיתיות ובקרת שגיאות)

## 3.4 הכלי `Task` ליצירת תת-סוכנים

תת-סוכנים נוצרים דרך הכלי `Task`:

```python
# The coordinator's allowedTools must include "Task"
coordinator_agent = AgentDefinition(
    allowed_tools=["Task", "get_customer"]
)
```

**העברת הקשר מפורשת היא חובה:**

```
# Bad: the subagent has no context
Task: "Analyze the document"

# Good: full context in the prompt
Task: "Analyze the following document.
Document: [full document text]
Prior search results: [web search results]
Output format requirements: [schema]"
```

**הפעלה מקבילית:** מתאם יכול לקרוא למספר `Task`-ים בתגובה אחת — תת-הסוכנים רצים במקביל:

```
# One coordinator response contains:
Task 1: "Search for articles about X"
Task 2: "Analyze document Y"
Task 3: "Search for articles about Z"
# All three run concurrently
```

## 3.5 Hooks ב-Agent SDK

Hooks מאפשרים יירוט וטרנספורמציה בנקודות ספציפיות במחזור החיים של הסוכן.

**PostToolUse** מיירט תוצאת כלי לפני שהיא מועברת למודל:

```python
# Example: normalize date formats from different MCP tools
@hook("PostToolUse")
def normalize_dates(tool_result):
    # Convert Unix timestamp -> ISO 8601
    # Convert "Mar 5, 2025" -> "2025-03-05"
    return normalized_result
```

**Hook ליירוט קריאות יוצאות** חוסם פעולות שמפרות מדיניות:

```python
# Example: block refunds above $500
@hook("PreToolUse")
def enforce_refund_limit(tool_call):
    if tool_call.name == "process_refund" and tool_call.args.amount > 500:
        return redirect_to_escalation(tool_call)
```

**הבדל מרכזי: hooks מול הוראות בפרומפט**

| תכונה | Hooks | הוראות בפרומפט |
|---|---|---|
| הבטחה | **דטרמיניסטית** (100%) | **הסתברותית** (>90%, לא 100%) |
| מתי להשתמש | כללי עסק קריטיים, פעולות פיננסיות, compliance | העדפות כלליות, המלצות, פורמט |
| דוגמה | חסום החזרים > 500$ | "נסה לפתור לפני הסלמה" |

**כלל:** כששגיאה יוצרת תוצאות פיננסיות, משפטיות או בטיחותיות — השתמשו ב-hooks, לא בפרומפטים.

# פרק 4: Model Context Protocol (MCP)

> תיעוד: [MCP](https://modelcontextprotocol.io/) | [Tools](https://modelcontextprotocol.io/docs/concepts/tools) | [Resources](https://modelcontextprotocol.io/docs/concepts/resources) | [Servers](https://modelcontextprotocol.io/docs/concepts/servers)

## 4.1 מה זה MCP

Model Context Protocol (MCP) הוא פרוטוקול פתוח לחיבור מערכות חיצוניות ל-Claude. MCP מגדיר שלושה סוגי משאבים עיקריים:

1. **Tools** — פונקציות שהסוכן יכול לקרוא להן כדי לבצע פעולות (CRUD, קריאות API, הרצת פקודות)
2. **Resources** — נתונים שהסוכן יכול לקרוא להקשר (תיעוד, סכמות DB, קטלוגי תוכן)
3. **Prompts** — תבניות פרומפט מוגדרות מראש למשימות נפוצות

## 4.2 שרתי MCP

שרת MCP הוא תהליך שמממש את פרוטוקול MCP ומספק tools/resources. כשמתחברים לשרת MCP:
- כל הכלים מתגלים אוטומטית
- כלים מכל השרתים המחוברים זמינים בו-זמנית
- תיאורי הכלים קובעים איך המודל ישתמש בהם

## 4.3 הגדרת שרתי MCP

**הגדרת פרויקט (`.mcp.json`)** — לשימוש צוותי:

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

**נקודות מפתח:**
- `.mcp.json` נשמר בשורש הפרויקט ומנוהל ב-VCS
- משתני סביבה (`${GITHUB_TOKEN}`) משמשים לסודות — הטוקנים עצמם לא מוקמטים
- זמין לכל תורמי הפרויקט

**הגדרת משתמש (`~/.claude.json`)** — לשרתים אישיים/ניסיוניים:
- נשמר ב-home directory של המשתמש
- לא משותף דרך VCS
- מתאים לניסיונות אישיים ובדיקות

**בחירת שרתים:**
- לאינטגרציות סטנדרטיות (Jira, GitHub, Slack) — העדיפו שרתי MCP קהילתיים קיימים
- בנו שרתים משלכם רק לזרימות עבודה ייחודיות וצוותיות

## 4.4 הדגל `isError` ב-MCP

כשכלי MCP נתקל בשגיאה, הוא משתמש ב-`isError: true` בתגובה. זה מסמן לסוכן שהקריאה נכשלה.

**שגיאה מובנית (טוב):**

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

**שגיאה גנרית (אנטי-פטרן):**

```json
{
  "isError": true,
  "content": "Operation failed"
}
```

שגיאה גנרית לא נותנת לסוכן שום מידע להחלטה — האם לנסות שוב, לשנות שאילתה או להסלים?

## 4.5 MCP Resources

Resources הם נתונים שסוכן יכול לבקש כדי לקבל הקשר בלי לבצע פעולות:

- קטלוגי תוכן (למשל רשימת כל משימות הפרויקט, ניווט היררכי)
- סכמות מסד נתונים (הבנת מבנה הנתונים)
- תיעוד (API references, מדריכים פנימיים)
- סיכומי issue/task

**יתרון Resources:** הסוכן לא צריך קריאות כלי חקרניות כדי להבין אילו נתונים קיימים. Resource מספק "מפה" מיידית.

---

# פרק 5: Claude Code — הגדרות וזרימות עבודה

> תיעוד: [Claude Code](https://code.claude.com/docs/en/overview) | [Memory / CLAUDE.md](https://code.claude.com/docs/en/memory) | [Skills](https://code.claude.com/docs/en/skills) | [MCP](https://code.claude.com/docs/en/mcp) | [Hooks](https://code.claude.com/docs/en/hooks) | [Sub-agents](https://code.claude.com/docs/en/sub-agents) | [GitHub Actions](https://code.claude.com/docs/en/github-actions) | [Headless](https://code.claude.com/docs/en/headless)

## 5.1 ההיררכיה של CLAUDE.md

CLAUDE.md הוא קובץ/קבצי ההוראות ל-Claude Code. יש היררכיה תלת-שכבתית:

```
1. רמת משתמש: ~/.claude/CLAUDE.md
   - חל רק על המשתמש הזה
   - לא משותף דרך VCS
   - העדפות אישיות וסגנון עבודה

2. רמת פרויקט: .claude/CLAUDE.md או CLAUDE.md בשורש
   - חל על כל תורמי הפרויקט
   - מנוהל דרך VCS
   - סטנדרטי קוד, סטנדרטי בדיקה, החלטות ארכיטקטוניות

3. רמת תיקייה: CLAUDE.md בתת-תיקיות
   - חל בעת עבודה עם קבצים בתיקייה
   - מוסכמות ספציפיות לחלק זה של ה-codebase
```

**טעות נפוצה:** חבר צוות חדש לא מקבל הוראות פרויקט כי הן הושמו ב-`~/.claude/CLAUDE.md` (רמת משתמש) במקום ב-`.claude/CLAUDE.md` (רמת פרויקט).

## 5.2 תחביר `@path` (יבוא קבצים)

CLAUDE.md יכול להתייחס לקבצים חיצוניים באמצעות `@path`, מה שהופך את ההגדרה למודולרית:

```markdown
# Project CLAUDE.md

Coding standards are described in @./standards/coding-style.md
Test requirements are in @./standards/testing-requirements.md
Project overview is in @README.md and dependencies are in @package.json
```

**כללי `@path`:**
- השתמשו ב-`@` מיד לפני נתיב הקובץ (בלי רווח)
- נתמכים נתיבים יחסיים ומוחלטים
- נתיבים יחסיים נפתרים יחסית לקובץ שמכיל את היבוא
- עומק קינון מקסימלי של יבוא הוא 5

זה מונע כפילויות ומאפשר לכל חבילה לכלול רק סטנדרטי רלוונטיים.

## 5.3 התיקייה `.claude/rules/`

`.claude/rules/` היא חלופה ל-CLAUDE.md מונוליטי, לארגון כללים לפי נושא:

```
.claude/rules/
  testing.md          -- testing conventions
  api-conventions.md  -- API conventions
  deployment.md       -- deployment rules
  react-patterns.md   -- React patterns
```

**תכונה מרכזית: YAML frontmatter עם `paths` לטעינה מותנית:**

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

**איך זה עובד:**
- כלל נטען **רק** כש-Claude Code עורך קובץ שמתאים לתבנית `paths`
- זה חוסך הקשר וטוקנים — כללים לא-רלוונטיים לא נטענים
- תבניות glob מאפשרות להחיל מוסכמות לפי סוג קובץ ללא תלות במיקום (אידיאלי לבדיקות פזורות)

**מתי להשתמש ב-`.claude/rules/` עם `paths` לעומת CLAUDE.md ברמת תיקייה:**
- `.claude/rules/` עם `paths` — כשמוסכמות חלות על קבצים פזורים בהרבה תיקיות (tests, migrations)
- CLAUDE.md ברמת תיקייה — כשמוסכמות קשורות לתיקייה ספציפית ולא נחוצות במקום אחר

## 5.4 Custom Slash Commands ו-Skills

> **הערה:** בגרסה הנוכחית של Claude Code, פקודות מותאמות אישית (`.claude/commands/`) מאוחדות עם skills (`.claude/skills/`). שני הפורמטים יוצרים פקודות `/name`. מדריך המבחן מתייחס ל-`.claude/commands/` — הפורמט הזה עדיין נתמך.

Slash commands הן תבניות פרומפט הניתנות לשימוש חוזר שמופעלות דרך `/name`:

**פורמט `.claude/commands/` (legacy, נתמך):**

```
.claude/commands/
  review.md        -- /review -- standard code review
  test-gen.md      -- /test-gen -- test generation
```

**פורמט `.claude/skills/` (נוכחי):**

```
.claude/skills/
  review/SKILL.md  -- /review -- with frontmatter configuration
  test-gen/SKILL.md
```

**פקודות פרויקט** (`.claude/commands/` או `.claude/skills/`):
- נשמרות ב-VCS וזמינות לכולם בעת clone של הריפו
- מבטיחות זרימות עבודה עקביות בכל הצוות

**פקודות משתמש** (`~/.claude/commands/` או `~/.claude/skills/`):
- פקודות אישיות שלא משותפות דרך VCS
- לזרימות עבודה אינדיבידואליות

## 5.5 Skills — `.claude/skills/`

Skills הן פקודות מתקדמות שמוגדרות דרך frontmatter של SKILL.md:

```yaml
---
context: fork
allowed-tools: ["Read", "Grep", "Glob"]
argument-hint: "Path to the directory to analyze"
---

Analyze the code structure in the specified directory.
Output a report on dependencies and architectural patterns.
```

**פרמטרי Frontmatter:**

| פרמטר | תיאור |
|---|---|
| `context: fork` | מריץ את ה-skill בתת-סוכן מבודד. פלט verbose לא מזהם את הסשן הראשי |
| `allowed-tools` | מגביל אילו כלים זמינים (אבטחה — למשל ה-skill לא יכול למחוק קבצים אם לא הותר) |
| `argument-hint` | רמז שמבקש ארגומנט בעת הפעלה ללא פרמטרים |

**מתי skill לעומת CLAUDE.md:**
- **Skill** — הפעלה on-demand למשימה ספציפית (review, ניתוח, יצירה)
- **CLAUDE.md** — סטנדרטי ומוסכמות כלליים שטעונים תמיד

**Skills אישיים (`~/.claude/skills/`):**
- צרו ואריאנטים אישיים בשמות שונים כדי לא להשפיע על חברי הצוות

## 5.6 מצב תכנון (Planning Mode) לעומת ביצוע ישיר

**מצב תכנון:**
- המודל רק חוקר ומתכנן; לא מבצע שינויים
- משתמש ב-Read, Grep, Glob כדי לחקור את ה-codebase
- מייצר תוכנית מימוש שהמשתמש מאשר
- חקירה בטוחה בלי תופעות לוואי

**מתי להשתמש במצב תכנון:**
- שינויים גדולים (עשרות קבצים)
- מספר גישות סבירות (microservices: איך להגדיר גבולות?)
- החלטות ארכיטקטוניות (איזה framework? איזה מבנה?)
- codebase לא מוכר (חייבים להבין לפני שמשנים)
- מיגרציות ספרייה שמשפיעות על 45+ קבצים

**מתי להשתמש בביצוע ישיר:**
- תיקון בקובץ יחיד עם stack trace ברור
- הוספת בדיקת validation בודדת
- שינויים מובנים היטב ולא דו-משמעיים

**גישה משולבת:**
1. מצב תכנון לחקירה ועיצוב
2. המשתמש מאשר את התוכנית
3. ביצוע ישיר ליישום התוכנית המאושרת

**Explore subagent** — תת-סוכן מתמחה לחקירת ה-codebase:
- מבודד פלט verbose מההקשר הראשי
- מחזיר רק סיכום
- מונע אזילת חלון הקשר במשימות רב-שלביות

## 5.7 הפקודה `/compact`

`/compact` היא פקודה מובנית לדחיסת הקשר:
- מסכמת היסטוריה קודמת כדי לפנות חלון הקשר
- משמשת בסשני חקירה ארוכים שבהם ההקשר מתמלא בפלט כלי verbose
- סיכון: ערכים מספריים מדויקים, תאריכים ופרטים ספציפיים עלולים ללכת לאיבוד בסיכום

## 5.8 הפקודה `/memory`

`/memory` היא פקודה מובנית לניהול זיכרון בין סשנים:
- פותחת את הקובץ `CLAUDE.md` לעריכה, מאפשרת לשמור הערות, העדפות והקשר
- מידע נמשך בין סשנים ונטען אוטומטית בהפעלה
- שימושית לשמירת מוסכמות פרויקט, העדפות משתמש, פקודות בשימוש תכוף, והקשר עבודה נוכחי
- חלופה להסבר חוזר של אותן הוראות בכל סשן

## 5.9 Claude Code CLI ל-CI/CD

**הדגל `-p` (או `--print`):**

```bash
claude -p "Analyze this pull request for security issues"
```

- מצב לא-אינטראקטיבי: מעבד את הפרומפט, מדפיס ל-stdout, יוצא
- לא מחכה לקלט משתמש
- הדרך הנכונה היחידה להריץ Claude בפייפליין CI/CD

**פלט מובנה ל-CI:**

```bash
claude -p "Review this PR" --output-format json --json-schema '{"type":"object",...}'
```

- `--output-format json` — פלט ב-JSON
- `--json-schema` — אימות פלט מול סכמה
- ניתן לפרסר את התוצאה כדי לפרסם הערות inline על ה-PR אוטומטית

**בידוד הקשר של סשן:**
אותו סשן Claude שייצר קוד הוא לרוב פחות אפקטיבי בסקירתו (המודל שומר את הקשר השיקול שלו ופחות סביר שיאתגר את ההחלטות של עצמו). השתמשו ב-instance עצמאי ל-review.

**מניעת הערות כפולות:**
בעת re-review אחרי קומיטים חדשים, כללו את תוצאות ה-review הקודמות בהקשר והנחו את Claude לדווח רק על בעיות חדשות או לא-פתורות.

## 5.10 `fork_session` וניהול סשנים

**`--resume <session-name>`** ממשיך סשן בעל שם:

```bash
claude --resume investigation-auth-bug
```

- ממשיך שיחה קודמת עם הקשר שמור
- שימושי לחקירות ארוכות שמתפרסות על מספר סשנים
- סיכון: אם קבצים השתנו מאז הסשן הקודם, תוצאות הכלים עלולות להיות מיושנות

**`fork_session`** יוצר סניף עצמאי מהקשר משותף:

```
Codebase investigation
         |
    fork_session
    /           \
Approach A:      Approach B:
Redux            Context API
```

- שני ה-forks יורשים הקשר עד נקודת ההסתעפות
- אחרי כן הם מתפצלים עצמאית
- שימושי להשוואת גישות או בדיקת אסטרטגיות

**מתי להתחיל סשן חדש במקום להמשיך:**
- תוצאות הכלים מיושנות (קבצים השתנו)
- עבר הרבה זמן וההקשר ירד באיכותו
- עדיף להתחיל מחדש עם "הנה סיכום קצר של מה שמצאנו: ..." במקום להמשיך עם נתוני כלי ישנים

---

# פרק 6: הנדסת פרומפט — טכניקות מתקדמות

> תיעוד: [Prompt Engineering](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/overview) | [Anthropic Cookbook](https://github.com/anthropics/anthropic-cookbook)

## 6.1 Few-shot Prompting

Few-shot prompting הוא הכללה של 2–4 דוגמאות קלט/פלט בפרומפט כדי להדגים את ההתנהגות הצפויה.

**למה few-shot אפקטיבי יותר מתיאורים טקסטואליים:**
- הוראה מעורפלת כמו "תהיה מדויק יותר" יכולה להתפרש בהרבה דרכים
- דוגמה מראה באופן חד-משמעי את הפורמט הצפוי ולוגיקת ההחלטה
- המודל מכליל את הדפוס למקרים חדשים (הוא לא רק חוזר על הדוגמאות)

**סוגי דוגמאות few-shot ומתי להשתמש בהן:**

1. **דוגמאות לתרחישים דו-משמעיים:**

```
Request: "My order is broken"
Action: Call get_customer -> lookup_order -> check status.
Rationale: "broken" may mean a damaged item; you need order details.

Request: "Get me a manager"
Action: Immediately call escalate_to_human.
Rationale: The customer explicitly requests a human. Do not attempt to solve autonomously.
```

2. **דוגמאות לפורמט פלט:**

```
Finding example:
{
  "location": "src/auth/login.ts:42",
  "issue": "SQL injection in the username parameter",
  "severity": "critical",
  "suggested_fix": "Use a parameterized query"
}
```

3. **דוגמאות להפרדת קוד מקובל מקוד בעייתי:**

```
// Acceptable (do not flag):
const items = data.filter(x => x.active);

// Problem (flag):
const items = data.filter(x => x.active == true); // Use strict equality ===
```

4. **דוגמאות לחילוץ מפורמטי מסמכים שונים:**

```
Document with inline citations:
"As shown in the study (Smith, 2023), the rate is 42%."
-> {"value": "42%", "source": "Smith, 2023", "type": "inline_citation"}

Document with bibliography references:
"The rate is 42%. [1]"
-> {"value": "42%", "source": "reference_1", "type": "bibliography"}
```

5. **דוגמאות למדידות לא-פורמליות:**

```
Text: "about two handfuls of rice"
-> {"amount": "~100g", "original_text": "two handfuls", "precision": "approximate"}

Text: "a pinch of salt"
-> {"amount": "~1g", "original_text": "a pinch", "precision": "approximate"}
```

Few-shot אפקטיבי במיוחד לחילוץ יחידות מדידה לא-פורמליות ולא-סטנדרטיות, שמגוונות מדי לכללים בלבד.

**כללי נורמליזציית פורמט בפרומפט:**
בעת שימוש ב-JSON schemas מחמירים לפלט מובנה, הוסיפו כללי נורמליזציה בפרומפט:

```
Normalization:
- Dates: always ISO 8601 (YYYY-MM-DD); "yesterday" -> compute an absolute date
- Currency: numeric amount + currency code; "five bucks" -> {"amount": 5, "currency": "USD"}
- Percentages: decimal fraction; "half" -> 0.5
```

זה מונע שגיאות סמנטיות שבהן ה-JSON תקין תחבירית אבל הערכים לא עקביים.

## 6.2 קריטריונים מפורשים לעומת הוראות מעורפלות

**רע (מעורפל):**

```
Check code comments for accuracy.
Be conservative—report only high-confidence findings.
```

**טוב (קריטריונים מפורשים):**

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

**הגדירו קריטריוני חומרה עם דוגמאות:**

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

Prompt chaining מפרק משימה מורכבת לרצף שלבים ממוקדים:

```
Step 1: Analyze auth.ts (local issues only)
       -> Output: list of issues in auth.ts

Step 2: Analyze database.ts (local issues only)
       -> Output: list of issues in database.ts

Step 3: Integration pass (cross-file dependencies)
       -> Output: issues at module boundaries
```

**למה זה חשוב:**
- מונע **דילול תשומת לב** — כשהמודל מקבל יותר מדי קבצים בבת אחת, הוא עלול לפספס באגים בחלקם ולתת הערות שטחיות על אחרים
- מבטיח איכות ניתוח עקבית לכל קובץ
- מאפשר ניתוח נפרד של אינטראקציות בין-קבצים

**מתי prompt chaining לעומת dynamic decomposition:**
- **Prompt chaining** — משימות צפויות וחזרתיות (code review, מיגרציות קבצים)
- **Dynamic decomposition** — חקירות פתוחות שבהן תת-המשימות מתבהרות רק במהלך הביצוע

## 6.4 דפוס ה-"Interview"

לפני יישום פתרון, Claude שואל שאלות הבהרה:

```
Claude: "Before implementing caching for the API, a few questions:
1. Which cache invalidation strategy do you prefer—TTL or event-based?
2. Is stale data acceptable when the cache is unavailable?
3. Should caching be per-user or global?
4. What is the expected data volume to cache?"
```

**מתי זה שימושי:**
- דומיין לא מוכר (fintech, healthcare, מערכות משפטיות)
- משימות עם השלכות לא-מובנות (אסטרטגיות cache, מצבי כשל)
- מספר גישות סבירות שבחירת הטובה תלויה בהקשר

## 6.5 Validation ו-Retry-with-Feedback

כשנתונים מחולצים נכשלים באימות:

```
Step 1: Extract data from the document
Step 2: Validate (Pydantic, JSON Schema, business rules)
Step 3: If there's an error—retry with context:
  - The original document
  - The previous (incorrect) extraction
  - The specific error: "Field 'total' = 150, but sum(line_items) = 145. Re-check values."
```

**מתי retry יהיה אפקטיבי:**
- שגיאות פורמט (תאריך בפורמט שגוי)
- שגיאות מבניות (שדה ממוקם במקום הלא נכון)
- אי-עקביות אריתמטיות (המודל יכול לבדוק מחדש)

**מתי retry לא יעזור:**
- המידע לא קיים במסמך המקור
- ההקשר הנדרש חיצוני (הנתונים במסמך אחר שלא סופק)

**Pydantic ככלי אימות:**
Pydantic היא ספריית Python לאימות נתונים מבוסס-סכמה. למבחן, הנקודות החשובות:
- **אימות מבני:** סוגים, requiredness, מגבלות enum נבדקות בקוד אחרי קבלת JSON מ-Claude
- **אימות סמנטי:** validators מותאמים אכופים לוגיקה עסקית (סכום פריטים שווה לסך הכל; start_date < end_date)
- **לולאות validate–retry:** עם כשל אימות Pydantic, בנו הודעת שגיאה וקראו שוב ל-Claude עם הקשר השגיאה
- **יצירת JSON Schema:** מודלים של Pydantic יכולים לייצר JSON Schema ל-`tool_use`, מספקים מקור אמת יחיד

## 6.6 Self-correction

דפוס לזיהוי סתירות פנימיות:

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

המודל מחלץ גם את הערך המוצהר וגם ערך מחושב — אם הם שונים, `conflict_detected` מאפשר לטפל באי-התאמה.

---

# פרק 7: Message Batches API

> תיעוד: [Message Batches](https://platform.claude.com/docs/en/build-with-claude/message-batches)

## 7.1 סקירה

ה-Message Batches API מאפשר לכם להגיש batch של בקשות לעיבוד אסינכרוני:

| תכונה | ערך |
|---|---|
| חיסכון | **50%** לעומת קריאות סינכרוניות |
| חלון עיבוד | עד **24 שעות** (אין הבטחת SLA לאיחור) |
| Multi-turn tool calling | **לא נתמך** (בקשה אחת = תגובה אחת) |
| קישור | שדה `custom_id` לקישור בין בקשה לתגובה |

## 7.2 מתי Batch API לעומת Synchronous API

| משימה | API | למה |
|---|---|---|
| בדיקת PR לפני merge | **Synchronous** | המפתח מחכה; 24 שעות לא מקובל |
| דוח tech-debt לילה | **Batch** | התוצאה נדרשת לבוקר; חיסכון של 50% |
| ביקורת אבטחה שבועית | **Batch** | לא דחוף; חיסכון של 50% |
| Code review אינטראקטיבי | **Synchronous** | נדרשת תגובה מיידית |
| עיבוד 10,000 מסמכים | **Batch** | עיבוד מסיבי; החיסכון משמעותי |

## 7.3 שימוש ב-`custom_id`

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

`custom_id` מאפשר לכם:
- לקשר את התוצאה למסמך המקורי
- בכשל, להגיש מחדש רק את המסמכים שנכשלו
- להימנע מעיבוד חוזר של מסמכים שהצליחו

## 7.4 טיפול בכשלים ב-Batches

1. הגישו batch של 100 מסמכים
2. 95 מצליחים; 5 נכשלים (חרגו מגבול ההקשר)
3. זהו כשלים לפי `custom_id`
4. שנו אסטרטגיה (למשל פצלו מסמכים ארוכים ל-chunks)
5. הגישו מחדש רק את 5 המסמכים שנכשלו

## 7.5 תכנון SLA

אם צריך תוצאה תוך 30 שעות ו-Batch API יכול לקחת עד 24 שעות:
- חלון הגשה: 30 - 24 = **6 שעות**
- Batches חייבים להיות מוגשים לא יאוחר מ-24 שעות לפני ה-deadline
- להגשות תכופות, פצלו לחלונות של 4 שעות

---

# פרק 8: אסטרטגיות פירוק משימות

## 8.1 Fixed Pipelines (Prompt Chaining)

כל שלב מוגדר מראש:

```
Document -> Metadata extraction -> Data extraction -> Validation -> Enrichment -> Final output
```

**מתי להשתמש:**
- מבנה המשימה צפוי (ביקורות תמיד עוקבות אחר אותה תבנית)
- כל השלבים ידועים מראש
- צריך יציבות ושחזוריות

## 8.2 Dynamic Adaptive Decomposition

תת-משימות נוצרות על בסיס תוצאות ביניים:

```
1. "Add tests for a legacy codebase"
2. -> First: map the structure (Glob, Grep)
3. -> Found: 3 modules with no tests, 2 with partial coverage
4. -> Prioritize: start with the payments module (high risk)
5. -> During work: discovered a dependency on an external API
6. -> Adapt: add a mock for the external API before writing tests
```

**מתי להשתמש:**
- משימות חקרניות פתוחות
- כשהיקף מלא לא ידוע מראש
- כשכל שלב תלוי בתוצאות הקודם

## 8.3 Multi-pass Code Review

ל-PRs עם 10+ קבצים:

```
Pass 1 (per-file): Analyze auth.ts -> list local issues
Pass 1 (per-file): Analyze database.ts -> list local issues
Pass 1 (per-file): Analyze routes.ts -> list local issues
...
Pass 2 (integration): Analyze relationships between files
  -> Cross-file issues: inconsistent types, circular dependencies
```

**למה pass יחיד מעל 14 קבצים גרוע:**
- דילול תשומת לב: ניתוח עמוק לחלק מהקבצים, שטחי לאחרים
- הערות לא-עקביות: דפוס מסומן בקובץ אחד ומאושר באחר
- באגים מפוספסים: שגיאות ברורות נדלגות עקב עומס קוגניטיבי

---

# פרק 9: הסלמה ו-Human-in-the-Loop

## 9.1 מתי להסלים לאדם

**טריגרים להסלמה (כללים ברורים):**

| מצב | פעולה |
|---|---|
| הלקוח מבקש מפורשות "תביא לי מנהל" | הסלימו מיד; אל תנסו לפתור |
| המדיניות לא מכסה את הבקשה | הסלימו (למשל התאמת מחיר למתחרה כשהמדיניות שותקת) |
| הסוכן לא מצליח להתקדם | הסלימו אחרי מספר ניסיונות סביר |
| פעולה פיננסית מעל סף | הסלימו (רצוי דרך hook, לא בפרומפט) |
| מספר תוצאות בחיפוש לקוח | בקשו מזהים נוספים; אל תנחשו |

**מה **לא** טריגר אמין:**

| שיטה לא-אמינה | למה נכשלת |
|---|---|
| ניתוח sentiment | מצב רוח של לקוח לא בקורלציה עם מורכבות התיק |
| ביטחון עצמי של המודל (1–10) | המודל יכול לטעות בביטחון; קליברציה גרועה |
| מסווג אוטומטי | over-engineering; עלול לדרוש training data שאין |

## 9.2 דפוסי הסלמה

**הסלמה מיידית:**

```
Customer: "I want to speak to a manager"
Agent: [immediately calls escalate_to_human]
NOT: "I can help with your issue, let me..."
```

**הסלמה אחרי ניסיון פתרון:**

```
Customer: "My refrigerator broke two days after purchase"
Agent: [checks the order, offers a warranty replacement]
If the customer is not satisfied -> escalate
```

**הסלמה ניואנסית (acknowledge → resolve → escalate on reiteration):**

```
Customer: "This is outrageous, I'm very unhappy with the quality!"
Agent: [acknowledges frustration] "I understand your frustration."
       [offers resolution] "I can offer a replacement or a refund."
Customer: "No, I want to talk to someone!"
Agent: [customer insists again -> immediate escalation]
```

עיקרון מפתח: הכירו ברגש קודם, אז הציעו פתרון קונקרטי, והסלימו רק אם הלקוח חוזר על הבקשה לבן אדם. אל תסלימו על ביטוי ראשון של חוסר שביעות רצון (זה לא זהה לבקשת מנהל).

**הסלמה על פער במדיניות:**

```
Customer: "Competitor X has this item 30% cheaper—give me a discount"
Policy: covers price adjustments only on your own site
Agent: [escalates — policy does not cover competitor price matching]
```

## 9.3 פרוטוקולי Handoff מובנים

בהסלמה, הסוכן צריך להעביר סיכום מובנה לאדם:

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

האופרטור האנושי לא רואה את כל תמלול השיחה — הוא רואה רק את הסיכום הזה. לכן הוא חייב להיות שלם ומכיל בתוך עצמו.

## 9.4 Confidence Calibration ופיקוח אנושי

למערכות חילוץ נתונים:

1. **ציוני ביטחון ברמת שדה:** המודל מוציא ציון ביטחון לכל שדה מחולץ
2. **קליברציה:** השתמשו בסטים מתויגים לכיוון ספים
3. **ניתוב:**
   - ביטחון גבוה + דיוק יציב -> עיבוד אוטומטי
   - ביטחון נמוך או מקורות עמומים -> סקירה אנושית

**Stratified random sampling:**
- גם לחילוצים בביטחון גבוה, בצעו audit שוטף של מדגם
- דיוק מצרפי של 97% יכול להסתיר 40% שגיאות לסוג מסמך מסוים
- נתחו דיוק לפי סוג מסמך ולפי שדה, לא רק כללי

---

# פרק 10: טיפול בשגיאות במערכות רב-סוכניות

## 10.1 קטגוריות שגיאה

| קטגוריה | דוגמאות | Retryable | פעולת סוכן |
|---|---|---|---|
| **Transient** | Timeout, 503, כשל רשת | כן | Retry עם exponential backoff |
| **Validation** | פורמט קלט לא תקין, שדה חובה חסר | לא (תקנו קלט) | שנו בקשה ונסו שוב |
| **Business** | הפרת מדיניות, חציית סף | לא | הסבירו למשתמש; הציעו חלופה |
| **Permission** | גישה נדחתה | לא | הסלימו |

## 10.2 אנטי-פטרנים בטיפול שגיאות

| אנטי-פטרן | בעיה | גישה נכונה |
|---|---|---|
| סטטוס גנרי "search unavailable" | המתאם לא יכול להחליט איך להתאושש | החזירו סוג שגיאה, query, תוצאות חלקיות, חלופות |
| השתקה שקטה (תוצאה ריקה = הצלחה) | המתאם חושב שלא היו תוצאות, אבל זה היה כשל | הבדילו "אין תוצאות" מ"כשל בחיפוש" |
| ביטול כל הזרימה על כשל אחד | אתם מאבדים את כל התוצאות החלקיות | המשיכו עם תוצאות חלקיות; סמנו פערים |
| Retries אינסופיים בתוך תת-סוכן | latency ובזבוז משאבים | החלמה מקומית (1–2 retries), אז הפצה למתאם |

## 10.3 שגיאת תת-סוכן מובנית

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

זה מספק למתאם את המידע הדרוש כדי להחליט:
- Retry עם query שונה?
- להשתמש בתוצאות חלקיות?
- להאציל לתת-סוכן אחר?
- להמשיך בלי הסקציה הזו ולסמן את הפער?

## 10.4 הערות כיסוי בסינתזה הסופית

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

# פרק 11: ניהול הקשר במערכות פרודקשן

## 11.1 חילוץ עובדות לבלוק נפרד

במקום להסתמך על היסטוריית שיחה (שיורדת באיכות בעת סיכום), חלצו עובדות מפתח לבלוק מובנה:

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

כללו את הבלוק הזה בכל פרומפט, ללא קשר לאיך ההיסטוריה מסוכמת.

## 11.2 קיצוץ תוצאות כלי

אם `lookup_order` מחזיר 40+ שדות אבל אתם צריכים רק 5 למשימה הנוכחית:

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

זה חוסך הקשר ומפחית רעש.

## 11.3 קלט מודע-מיקום

מקמו מידע קריטי תוך התחשבות באפקט lost-in-the-middle:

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

## 11.4 קבצי Scratchpad

בחקירות ארוכות, הסוכן יכול לכתוב ממצאים מרכזיים לקובץ scratchpad:

```
# investigation-scratchpad.md
## Key findings
- PaymentProcessor in src/payments/processor.ts inherits from BaseProcessor
- refund() is called from 3 places: OrderController, AdminPanel, CronJob
- External PaymentGateway API has a rate limit of 100 req/min
- Migration #47 added refund_reason (NOT NULL) — 2024-12-01
```

כשההקשר יורד באיכותו (או בסשן חדש), הסוכן יכול להתייעץ ב-scratchpad במקום להריץ discovery מחדש.

## 11.5 האצלה לתת-סוכנים כדי להגן על ההקשר

```
Main agent: "Investigate dependencies of the payments module"
  -> Subagent (Explore): reads 15 files, traces imports
  -> Returns: "Payments depends on AuthService, OrderModel, and the external PaymentGateway API"

Main agent: keeps one line in context instead of 15 files
```

**שכבת הקשר נפרדת:**
במערכות רב-סוכניות, כל תת-סוכן פועל בתוך תקציב הקשר מוגבל — הוא מקבל רק את המידע הנדרש למשימתו. המתאם פועל כשכבת הקשר נפרדת: הוא מצרף פלטי תת-סוכן, שומר state גלובלי, ומקצה הקשר. זה מונע "context leakage", שבו סוכן אחד צורך את החלון במידע לא רלוונטי לאחרים.

**תקציבי הקשר מוגבלים לתת-סוכנים:**
- שלחו הקשר מינימלי: משימה ספציפית + נתונים נדרשים
- הנחו את תת-הסוכן להחזיר תוצאות מובנות, לא dumps של נתונים גולמיים
- השתמשו ב-`allowedTools` כדי להגביל את ערכת הכלים של תת-הסוכן — פחות כלים פירושו פחות הסחות דעת ועלות הקשר נמוכה יותר

## 11.6 שמירת State מובנה (להתאוששות מקריסה)

כל סוכן מייצא את ה-state שלו למיקום ידוע:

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

---


```json
// agent-state/manifest.json
{
  "web-search": "completed",
  "doc-analysis": "in_progress",
  "synthesis": "not_started"
}
```

המתאם טוען manifest בהמשך.

---

# פרק 12: שימור Provenance (מקור הציטוט)

## 12.1 בעיית אובדן Attribution

בעת סיכום תוצאות ממקורות מרובים, הקישור "טענה → מקור" יכול ללכת לאיבוד:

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

## 12.2 טיפול בנתונים סותרים

כששני מקורות מספקים ערכים שונים:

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

אל תבחרו ערך אחד שרירותית. שמרו את שניהם עם attribution ותנו למתאם להחליט.

## 12.3 כללו תאריכים לפרשנות נכונה

בלי תאריכים, הבדלים זמניים יכולים להתפרש בטעות כסתירות:

```
Bad: "Source A says 10%, source B says 15%. Contradiction."
Good: "Source A (2023) says 10%, source B (2024) says 15%. Likely +5% growth over a year."
```

## 12.4 רינדור לפי סוג תוכן

אל תכפו הכל לפורמט אחד:
- נתונים פיננסיים -> טבלאות
- חדשות וניתוח -> פרוזה
- ממצאים טכניים -> רשימות מובנות
- סדרות זמן -> סדר כרונולוגי

---

# פרק 13: כלים מובנים של Claude Code

## 13.1 הפניית בחירת כלי

| משימה | כלי | דוגמה |
|---|---|---|
| מציאת קבצים לפי שם/תבנית | **Glob** | `**/*.test.tsx`, `src/components/**/*.ts` |
| חיפוש בתוך קבצים | **Grep** | שם פונקציה, הודעת שגיאה, import |
| קריאת קובץ במלואו | **Read** | טעינת קובץ לניתוח |
| כתיבת קובץ חדש | **Write** | יצירת קובץ מאפס |
| עריכת קובץ קיים מדויקת | **Edit** | החלפת snippet ספציפי דרך התאמת טקסט ייחודית |
| הרצת פקודת shell | **Bash** | git, npm, הרצת בדיקות, build |

## 13.2 אסטרטגיית חקירה הדרגתית

אל תקראו את כל הקבצים בבת אחת. בנו הבנה הדרגתית:

```
1. Grep: find entry points (function definition, export)
2. Read: read the found files
3. Grep: find usages (import, calls)
4. Read: read consumer files
5. Repeat until you have a complete picture
```

## 13.3 Fallback: Read + Write במקום Edit

כש-Edit נכשל בגלל התאמת טקסט לא-ייחודית:
1. Read — טענו את תוכן הקובץ המלא
2. שנו את התוכן תוכנתית
3. Write — כתבו את הגרסה המעודכנת

---

# חלק II: הערות לפי דומיין מבחן

---

# דומיין 1: ארכיטקטורת סוכנים ואורקסטרציה (27%)

## 1.1 תכנון לולאות סוכן לביצוע משימות אוטונומיות

### ידע מפתח:
- מחזור חיים של לולאת סוכן: שלחו בקשת Claude, בדקו `stop_reason` (`"tool_use"` מול `"end_turn"`), הריצו כלים, החזירו תוצאות לאיטרציה הבאה
- תוצאות כלי מצורפות להיסטוריית השיחה כדי שהמודל יחליט על הפעולה הבאה
- קבלת החלטות model-driven (Claude בוחר את הכלי הבא) לעומת עצי החלטה מקודדים-קשיחים

### מיומנויות מפתח:
- בקרת זרימה: המשיכו את הלולאה כש-`stop_reason = "tool_use"` ועצרו ב-`"end_turn"`
- צירוף תוצאות כלי להקשר בין איטרציות
- אנטי-פטרנים להימנע: ניתוח טקסט assistant לסיום, שימוש בגבולות איטרציה שרירותיים כמנגנון עצירה ראשי

## 1.2 אורקסטרציה של מערכות רב-סוכניות (מתאם–תת-סוכן)

### ידע מפתח:
- ארכיטקטורת hub-and-spoke: המתאם מחזיק בכל התקשורת בין סוכנים, טיפול שגיאות וניתוב
- תת-סוכנים פועלים עם הקשר מבודד — הם לא יורשים אוטומטית את היסטוריית המתאם
- אחריות המתאם: פירוק משימה, האצלה, צבירת תוצאות, בחירה דינמית של תת-סוכנים
- סיכון של פירוק מצומצם מדי על ידי המתאם

### מיומנויות מפתח:
- חלקו כיסוי מחקרי בין תת-סוכנים כדי למזער כפילות
- מימשו לולאות שיפור איטרטיביות (המתאם מעריך סינתזה ומנתב מחדש משימות)
- נתבו את כל התקשורת דרך המתאם לצורך תצפיתיות

## 1.3 הגדרת קריאות תת-סוכן, העברת הקשר ויצירה

### ידע מפתח:
- הכלי `Task` יוצר תת-סוכנים; `allowedTools` של המתאם חייב לכלול `"Task"`
- הקשר תת-סוכן חייב להיכלל מפורשות בפרומפט; תת-סוכנים לא יורשים הקשר הורה
- הגדרת `AgentDefinition`: תיאורים, system prompts, מגבלות כלים
- ניהול סשנים דרך `fork_session` לחקירת חלופות

### מיומנויות מפתח:
- כללו פלטים מלאים מסוכנים קודמים בפרומפט תת-הסוכן
- השתמשו בפורמטים מובנים להפרדת נתונים ממטא-דאטה בהעברת הקשר
- צרו תת-סוכנים מקבילים דרך מספר קריאות `Task` בתור מתאם יחיד
- כתבו פרומפטי מתאם במונחי מטרות וקריטריוני איכות במקום הוראות שלב-אחר-שלב

## 1.4 מימוש זרימות עבודה רב-שלביות עם אכיפה ו-handoff

### ידע מפתח:
- ההבדל בין **אכיפה תוכנתית** (hooks, preconditions) לבין **הנחיית פרומפט** לסדר זרימת עבודה
- כשצריך הבטחות דטרמיניסטיות (למשל אימות זהות לפני פעולות פיננסיות), פרומפטים לבדם לא מספיקים
- פרוטוקולי handoff מובנים בהסלמה (זיהוי לקוח, סיבה, פעולה מומלצת)

### מיומנויות מפתח:
- Preconditions תוכנתיים שחוסמים קריאות במורד הזרימה עד שצעדים קודמים הושלמו (למשל חסום `process_refund` עד ש-`get_customer` מחזיר ID מאומת)
- פרקו בקשות לקוח רב-היבטיות לפריטים נפרדים
- הפיקו סיכומים מובנים בהסלמה לאדם

## 1.5 Hooks ב-Agent SDK ליירוט קריאות כלי ונורמליזציה

### ידע מפתח:
- דפוסי Hook (למשל `PostToolUse`) ליירוט תוצאות כלי לפני שהמודל צורך אותן
- Hooks שמיירטים קריאות יוצאות לאכיפת כללי compliance (למשל חסום החזרים מעל סף)
- Hooks מספקים **הבטחות דטרמיניסטיות** לעומת הוראות פרומפט שמספקות **compliance הסתברותי**

### מיומנויות מפתח:
- `PostToolUse` hooks לנורמליזציית פורמטי נתונים (Unix timestamps, ISO 8601, קודי סטטוס מספריים)
- Hooks ליירוט שחוסמים פעולות שמפרות מדיניות עם ניתוב להסלמה
- בחרו hooks על פני פרומפטים כשכללי עסק דורשים compliance מובטח

## 1.6 אסטרטגיות פירוק משימות לזרימות מורכבות

### ידע מפתח:
- **Fixed pipelines** (prompt chaining) לעומת **פירוק אדפטיבי דינמי** מבוסס תוצאות ביניים
- Prompt chaining: צעדים סדרתיים (נתחו כל קובץ בנפרד, ואז הריצו pass אינטגרציה)
- תוכניות חקירה אדפטיביות שיוצרות תת-משימות לפי מה שהתגלה

### מיומנויות מפתח:
- השתמשו ב-prompt chaining לסקירות צפויות רב-היבטיות; השתמשו בפירוק דינמי לחקירות פתוחות
- פצלו code reviews גדולים לניתוח לפי קובץ ועוד pass אינטגרציה נפרד לבין-קבצים
- פרקו משימות פתוחות: מפו מבנה קודם, אז בנו תוכנית מתועדפת

## 1.7 Session State, Resume ו-Fork

### ידע מפתח:
- `--resume <session-name>` להמשך סשנים בעלי שם
- `fork_session` ליצירת ענפי חקירה עצמאיים מהקשר משותף
- חשיבות יידוע הסוכן על שינויי קבצים בעת המשך סשנים
- סשן חדש עם סיכום מובנה יכול להיות אמין יותר מהמשך עם תוצאות מיושנות

### מיומנויות מפתח:
- השתמשו ב-`--resume` להמשך סשני חקירה בעלי שם
- השתמשו ב-`fork_session` להשוואת גישות במקביל
- בחרו בין resume (הקשר עדיין רלוונטי) לעומת התחלת סשן חדש (תוצאות מיושנות)

---

# דומיין 2: עיצוב כלים ואינטגרציית MCP (18%)

## 2.1 עיצוב ממשקי כלי עם תיאורים ברורים

### ידע מפתח:
- תיאורי כלי הם **המנגנון העיקרי** ש-LLM משתמש בו לבחירת כלים; תיאורים מינימליים מובילים לבחירה לא-אמינה
- חשיבות הכללת פורמטי קלט, שאילתות לדוגמה, מקרי קצה וגבולות תחולה
- תיאורים דו-משמעיים או חופפים גורמים לניתוב שגוי
- ניסוח system prompt יכול ליצור אסוציאציות לא-רצויות לכלים

### מיומנויות מפתח:
- כתבו תיאורים שמבדילים בבירור כל כלי מחלופות דומות
- שנו שמות כלים כדי לבטל חפיפה פונקציונלית (למשל `analyze_content` -> `extract_web_results`)
- פצלו כלים כלליים למתמחים עם חוזי קלט/פלט ברורים

## 2.2 מימוש תגובות שגיאה מובנות לכלי MCP

### ידע מפתח:
- הדגל `isError` בתגובות כלי MCP
- ההבדל בין **שגיאות transient** (timeouts), **שגיאות validation** (קלט שגוי), **שגיאות business** (הפרות מדיניות), ו**שגיאות גישה/הרשאה**
- שגיאות גנריות ("Operation failed") מונעות החלטות התאוששות נכונות
- ההבדל בין שגיאות retryable ל-non-retryable

### מיומנויות מפתח:
- החזירו מטא-דאטה מובנית כמו `errorCategory` (transient/validation/permission), `isRetryable`, והודעה קריאה לאדם
- השתמשו ב-`retryable: false` להפרות business-rule עם הסברים ברורים למשתמש
- בצעו החלמה מקומית בתוך תת-סוכנים לכשלים transient; הפיצו רק שגיאות שהם לא יכולים לפתור
- הבדילו כשלי גישה (החלטת retry) מתוצאות ריקות תקפות (אין תוצאות)

## 2.3 הקצאת כלים בין סוכנים והגדרת `tool_choice`

### ידע מפתח:
- יותר מדי כלים לסוכן (למשל 18 במקום 4–5) **מפחית** אמינות בחירת כלים
- סוכנים עם כלים מחוץ להתמחותם נוטים להשתמש בהם לרעה
- גישת כלים מצומצמת: רק כלים רלוונטיים לתפקיד ועוד ערכה מוגבלת של utilities בין-תפקידים
- `tool_choice`: `"auto"`, `"any"`, ובחירה כפויה (`{"type": "tool", "name": "..."}`)

### מיומנויות מפתח:
- הגבילו את ערכת הכלים של כל תת-סוכן למה שרלוונטי לתפקידו
- החליפו כלים כלליים בחלופות מוגבלות (למשל `fetch_url` -> `load_document`)
- השתמשו ב-`tool_choice: "any"` להבטחת קריאת כלי במקום תשובה טקסטואלית
- כפו כלי ספציפי כדי להבטיח סדר ביצוע

## 2.4 שילוב שרתי MCP ב-Claude Code וזרימות סוכן

### ידע מפתח:
- היקף שרת MCP: פרויקט (`.mcp.json`) לצוותים לעומת משתמש (`~/.claude.json`) לניסיונות
- החלפת משתני סביבה ב-`.mcp.json` (למשל `${GITHUB_TOKEN}`) לניהול סודות
- כלים מכל שרתי MCP המחוברים מתגלים בחיבור וזמינים בו-זמנית
- MCP resources כ"קטלוגי תוכן" (סיכומי משימות, סכמות DB) להפחתת קריאות כלי חקרניות

### מיומנויות מפתח:
- הגדירו שרתי MCP משותפים ב-`.mcp.json` של הפרויקט עם טוקנים מבוססי env-var
- שמרו שרתים אישיים/ניסיוניים ב-`~/.claude.json`
- העדיפו שרתי MCP קהילתיים על פני שרתים מותאמים אישית לאינטגרציות סטנדרטיות

## 2.5 בחירה ויישום של כלים מובנים (Read, Write, Edit, Bash, Grep, Glob)

### ידע מפתח:
- **Grep**: חיפוש בתוך תוכן קבצים (שמות פונקציות, הודעות שגיאה, imports)
- **Glob**: מציאת קבצים לפי תבניות שם/סיומת
- **Read/Write**: פעולות מלאות על קבצים; **Edit**: שינויים מדויקים דרך התאמות טקסט ייחודיות
- אם Edit נכשל עקב התאמות לא-ייחודיות, fallback ל-Read + Write

### מיומנויות מפתח:
- השתמשו ב-Grep לחיפוש תוכן וב-Glob לגילוי קבצים לפי תבניות
- בנו הבנה הדרגתית: Grep entry points, אז Read לעקיבת flows
- עקבו אחר שימוש בפונקציות דרך מודולי wrapper

---

# דומיין 3: הגדרות Claude Code וזרימות עבודה (20%)

## 3.1 הגדרת CLAUDE.md עם היררכיה, היקף וארגון מודולרי

### ידע מפתח:
- היררכיית CLAUDE.md: משתמש (`~/.claude/CLAUDE.md`), פרויקט (`.claude/CLAUDE.md` או CLAUDE.md בשורש), ורמת תיקייה (CLAUDE.md בתת-תיקיות)
- הגדרות ברמת משתמש חלות רק על משתמש אחד ולא משותפות דרך VCS
- תחביר `@path` להתייחסות לקבצים חיצוניים (למשל `@./standards/coding-style.md`) למודולריות CLAUDE.md
- תיקיית `.claude/rules/` לקבצי כללים ממוקדי-נושא במקום CLAUDE.md מונוליטי

### מיומנויות מפתח:
- אבחנו בעיות היררכיה (חבר צוות חדש מפספס הוראות כי הן ברמת משתמש במקום פרויקט)
- השתמשו ב-`@path` (למשל `@./standards/testing.md`) להכללה סלקטיבית של standards בכל חבילה
- פצלו CLAUDE.md גדול לקבצי `.claude/rules/` מרובים (testing.md, api-conventions.md, deployment.md)

## 3.2 יצירה והגדרה של Custom Slash Commands ו-Skills

### ידע מפתח:
- **פקודות פרויקט** ב-`.claude/commands/` (משותפות דרך VCS) לעומת **פקודות משתמש** ב-`~/.claude/commands/`
- Skills ב-`.claude/skills/` עם frontmatter של `SKILL.md`: `context: fork`, `allowed-tools`, `argument-hint`
- `context: fork` מריץ את ה-skill בהקשר תת-סוכן מבודד כדי שלא יזהם את הסשן הראשי
- ואריאנטי skills אישיים יכולים לחיות ב-`~/.claude/skills/` בשמות שונים

### מיומנויות מפתח:
- שמרו slash commands של פרויקט ב-`.claude/commands/` כדי שכל הצוות יקבל אותן
- השתמשו ב-`context: fork` לבידוד skills עם פלט verbose
- השתמשו ב-`allowed-tools` להגבלת אילו כלים skill יכול להשתמש בהם
- השתמשו ב-`argument-hint` כדי לדרבן מפתחים לפרמטרים נדרשים

## 3.3 שימוש בכללי Path Specific לטעינת מוסכמות מותנית

### ידע מפתח:
- קבצי `.claude/rules/` יכולים לכלול frontmatter YAML עם `paths` להפעלת כללים על בסיס תבניות glob
- כללים מסומני-path נטענים **רק** בעריכת קבצים תואמים, חוסכים הקשר וטוקנים
- כללי path מבוססי-glob יכולים להיות עדיפים על CLAUDE.md ברמת תיקייה כשמוסכמות חלות על הרבה תיקיות (למשל tests)

### מיומנויות מפתח:
- צרו קבצי `.claude/rules/` עם `paths: ["terraform/**/*"]` לטעינה רק בעבודה על קבצים תואמים
- השתמשו בתבניות glob (`**/*.test.tsx`) להחלת מוסכמות לפי סוג קובץ ללא תלות במיקום
- העדיפו כללים מסומני-path על CLAUDE.md ברמת תיקייה כשמוסכמות מתפרסות על ה-codebase

## 3.4 מתי להשתמש במצב תכנון מול ביצוע ישיר

### ידע מפתח:
- **מצב תכנון**: למשימות מורכבות עם שינויים גדולים, מספר גישות סבירות, והחלטות ארכיטקטוניות
- **ביצוע ישיר**: לשינויים פשוטים ומובנים היטב (למשל הוספת validation בודד)
- מצב תכנון מאפשר חקירה בטוחה של ה-codebase לפני ביצוע שינויים
- Explore subagent מבודד פלט discovery מילולי

### מיומנויות מפתח:
- השתמשו במצב תכנון למשימות עם השלכות ארכיטקטוניות (microservices, מיגרציות שנוגעות ל-45+ קבצים)
- השתמשו בביצוע ישיר לתיקונים עם stack trace ברור וקובץ יחיד
- השתמשו ב-Explore subagent כדי למנוע אזילת חלון הקשר במשימות רב-שלביות
- שלבו גישות: תכנון לגילוי, אז ביצוע ליישום

## 3.5 שיפור איטרטיבי לשיפור פרוגרסיבי

### ידע מפתח:
- דוגמאות קונקרטיות של קלט/פלט הן הדרך האפקטיבית ביותר לתקשר ציפיות
- **איטרציה מונחית-בדיקות**: כתבו בדיקות קודם, אז iterate על בסיס כשלים
- דפוס ה"interview": Claude שואל שאלות כדי להעלות שיקולי עיצוב לא-מובנים
- מתי לספק את כל הבעיות בהודעה אחת (תלויות הדדית) לעומת ברצף (עצמאיות)

### מיומנויות מפתח:
- ספקו 2–3 דוגמאות קונקרטיות של קלט/פלט להבהרת דרישות טרנספורמציה
- בנו ערכות בדיקה עם התנהגות צפויה, מקרי קצה ודרישות ביצועים לפני מימוש
- השתמשו בדפוס interview להעלאת היבטי עיצוב (cache invalidation, מצבי כשל)
- ספקו test cases קונקרטיים עם קלטים לדוגמה ופלטים צפויים למקרי קצה

## 3.6 שילוב Claude Code בפייפליין CI/CD

### ידע מפתח:
- הדגל `-p` (או `--print`) למצב לא-אינטראקטיבי בפייפליין אוטומטי
- `--output-format json` ו-`--json-schema` לפלט מובנה ב-CI
- CLAUDE.md מספק הקשר פרויקט (סטנדרטי בדיקות, קריטריוני review) ל-Claude Code שמופעל מ-CI
- **בידוד הקשר סשן**: אותו סשן שייצר קוד הוא פחות אפקטיבי בסקירתו מ-instance עצמאי

### מיומנויות מפתח:
- הריצו Claude Code ב-CI עם `-p` כדי להימנע מתליה על קלט אינטראקטיבי
- השתמשו ב-`--output-format json` + `--json-schema` לתוצאות מובנות (למשל הערות inline על PR)
- כללו תוצאות review קודמות בעת הרצה מחדש אחרי קומיטים חדשים (דווחו רק על בעיות חדשות/לא-מתוקנות)
- תעדו סטנדרטי בדיקות ו-fixtures זמינים ב-CLAUDE.md לשיפור איכות יצירת בדיקות
- כללו קבצי בדיקה קיימים בהקשר בעת יצירת בדיקות חדשות כדי להימנע מכפילות ולשמור על עקביות סגנון

---

# דומיין 4: הנדסת פרומפט ופלט מובנה (20%)

## 4.1 עיצוב פרומפטים עם קריטריונים מפורשים לשיפור דיוק

### ידע מפתח:
- קריטריונים מפורשים אפקטיביים יותר מהוראות מעורפלות (למשל "סמן הערות רק כשהן סותרות את הקוד" מול "בדוק דיוק הערות")
- הנחיה גנרית כמו "תהיה שמרני יותר" עובדת פחות טוב מקריטריונים קטגוריאליים קונקרטיים
- ההשפעה של false positives על אמון מפתחים: שיעורי false-positive גבוהים בקטגוריות מסוימות פוגעים באמון בקטגוריות מדויקות

### מיומנויות מפתח:
- הגדירו קריטריוני review: מה לדווח (באגים, אבטחה) לעומת מה להתעלם (סגנון מינורי)
- בטלו זמנית קטגוריות עם שיעורי false-positive גבוהים
- הגדירו קריטריוני חומרה מפורשים עם דוגמאות קוד לכל רמה

## 4.2 שימוש ב-Few-shot Prompting לשיפור עקביות פלט

### ידע מפתח:
- דוגמאות few-shot הן השיטה האפקטיבית ביותר להפקת פלט עקבי בפורמט וניתן לפעולה
- Few-shot יכול להדגים טיפול במקרים דו-משמעיים (בחירת כלי, פערים בכיסוי בדיקות)
- Few-shot עוזר למודל להכליל לדפוסים חדשים במקום רק לחזור על ברירות מחדל
- Few-shot יכול להפחית הזיות במשימות חילוץ

### מיומנויות מפתח:
- ספקו 2–4 דוגמאות ממוקדות לתרחישים דו-משמעיים עם הצדקה
- כללו דוגמאות few-shot שמדגימות את פורמט הפלט (מיקום, בעיה, חומרה, תיקון מוצע)
- ספקו דוגמאות שמבדילות דפוסי קוד מקובלים מבעיות אמיתיות
- ספקו דוגמאות לחילוץ נכון ממסמכים עם מבנים שונים

## 4.3 אכיפת פלט מובנה עם `tool_use` ו-JSON Schemas

### ידע מפתח:
- `tool_use` עם JSON Schemas הוא הדרך האמינה ביותר להבטיח פלט תואם-סכמה ולבטל שגיאות תחביר JSON
- עם `tool_choice: "auto"` המודל יכול להחזיר טקסט; עם `"any"` הוא חייב לקרוא לכלי; בחירה כפויה בוחרת כלי ספציפי
- JSON Schemas מחמירים מבטלים שגיאות תחביר אך לא מונעים שגיאות סמנטיות (סכומים לא מסתכמים; ערכים בשדות שגויים)
- עיצוב סכמה: שדות required לעומת optional; enums עם "other" ועוד שדה פירוט להרחבה

### מיומנויות מפתח:
- הגדירו כלי חילוץ עם JSON Schemas ופרסרו נתונים מתוצאות `tool_use`
- השתמשו ב-`tool_choice: "any"` להבטחת פלט מובנה כשקיימות מספר סכמות
- כפו קריאה לכלי ספציפי: `tool_choice: {"type": "tool", "name": "extract_metadata"}`
- הפכו שדות לאופציונליים/nullable כשהמקור עשוי לא להכיל מידע, כדי להימנע מבדיית ערכים
- השתמשו בערכי enum כמו `"unclear"` ו-`"other"` ועוד שדות פירוט לקטגוריזציה הניתנת להרחבה

## 4.4 מימוש Validation, Retries ולולאות פידבק לאיכות חילוץ

### ידע מפתח:
- Retry-with-error-feedback: כללו שגיאות validation קונקרטיות בפרומפט ה-retry לכוון תיקונים
- Retries לא אפקטיביים כשהמידע פשוט נעדר מהמקור
- עיצוב לולאת פידבק: עקבו אחר הדפוס שהפעיל ממצא (`detected_pattern`)
- שגיאות סמנטיות (סכומים לא מסתדרים) לעומת שגיאות תחביר (מטופלות על ידי `tool_use`)

### מיומנויות מפתח:
- פרומפטי follow-up עם המסמך המקורי, חילוץ שגוי ושגיאות validation ספציפיות
- זהו מתי retry לא יהיה אפקטיבי (המידע הנדרש רק במסמך חיצוני)
- כללו שדות `detected_pattern` בממצאים לניתוח false positives
- עצבו self-correction על ידי חילוץ גם `calculated_total` וגם `stated_total` לזיהוי אי-התאמות

## 4.5 עיצוב אסטרטגיות יעילות לעיבוד Batch

### ידע מפתח:
- Message Batches API: 50% חיסכון, חלון עיבוד עד 24 שעות, אין הבטחות SLA על latency
- עיבוד batch מתאים למשימות לא-חוסמות (דוחות לילה, audits) ולא מתאים למשימות חוסמות (בדיקות לפני merge)
- Batch API לא תומך ב-multi-turn tool calling בתוך בקשה יחידה
- שדות `custom_id` מקשרים request/response בתוך batches

### מיומנויות מפתח:
- השתמשו ב-API סינכרוני לבדיקות חוסמות; השתמשו ב-Batch API לעומסי לילה/שבועיים
- תכננו cadence הגשת batch על בסיס צרכי SLA (למשל חלונות של 4 שעות להבטחת 30 שעות עם עיבוד 24 שעות)
- טפלו בכשלים על ידי הגשה מחדש רק של מסמכים שנכשלו (מזוהים לפי `custom_id`)
- iterate על פרומפטים תוך שימוש במדגם לפני הרצת עיבוד בקנה מידה גדול

## 4.6 עיצוב ארכיטקטורות review רב-instance ורב-pass

### ידע מפתח:
- מגבלות self-review: המודל שומר את הקשר השיקול שלו ופחות סביר שיאתגר את ההחלטות של עצמו
- Instances ביקורת עצמאיים (בלי הקשר היצירה) טובים יותר במציאת בעיות עדינות
- Multi-pass review: ניתוח מקומי לכל קובץ ועוד pass אינטגרציה בין-קבצים כדי להימנע מדילול תשומת לב

### מיומנויות מפתח:
- השתמשו ב-Claude instance שני עצמאי לסקירת שינויים בלי הקשר היצירה
- פצלו ביקורות רב-קבציות ל-passes לפי קובץ ועוד passes אינטגרציה לניתוח זרימת נתונים בין-קבצים
- השתמשו ב-passes אימות עם ביטחון עצמי לניתוב ביקורות באופן מכויל

---

# דומיין 5: ניהול הקשר ואמינות (15%)

## 5.1 ניהול הקשר שיחה לשימור מידע קריטי

### ידע מפתח:
- סיכוני סיכום פרוגרסיבי: ערכים מספריים, אחוזים ותאריכים מתעבים לסיכומים מעורפלים
- אפקט lost-in-the-middle: מודלים מעבדים אמינות התחלה וסוף של קלטים ארוכים, אבל עלולים לפספס ממצאים מהאמצע
- פלטי כלי יכולים להצטבר בהקשר באופן לא-פרופורציוני לרלוונטיות (40+ שדות כש-5 נחוצים)
- חשיבות שליחת היסטוריית השיחה המלאה בבקשות API עוקבות

### מיומנויות מפתח:
- חלצו עובדות טרנזקציוניות לבלוק "case facts" קבוע מחוץ להיסטוריה המסוכמת
- קצצו פלטי כלי verbose לשדות רלוונטיים
- מקמו ממצאי מפתח בתחילת נתונים מצורפים עם כותרות סקציה מפורשות
- דרשו שתת-סוכנים יכללו מטא-דאטה (תאריכים, מקורות) בפלטים מובנים

## 5.2 עיצוב דפוסי הסלמה אפקטיביים ופתרון דו-משמעיות

### ידע מפתח:
- טריגרי הסלמה מתאימים: בקשה מפורשת לאדם, פערים/חריגים במדיניות, חוסר יכולת להתקדם
- הסלמה מיידית (בקשה מפורשת) לעומת ניסיון פתרון (בתחום הסוכן)
- ניתוח sentiment וביטחון עצמי של המודל הם פרוקסי לא-אמינים למורכבות תיק
- מספר התאמות לקוח דורש בקשת מזהים נוספים, לא ניחוש היוריסטי

### מיומנויות מפתח:
- קריטריוני הסלמה מפורשים עם דוגמאות few-shot ב-system prompt
- בצעו בקשות מפורשות לאדם מיד ללא חקירה נוספת
- הסלימו כשהמדיניות דו-משמעית או שותקת לבקשה ספציפית
- בקשו מזהים נוספים כשתוצאות כלי מכילות מספר התאמות

## 5.3 מימוש אסטרטגיות הפצת שגיאות במערכות רב-סוכניות

### ידע מפתח:
- הקשר שגיאה מובנה (סוג כשל, query, תוצאות חלקיות, חלופות) מאפשר התאוששות חכמה יותר של מתאם
- הבדילו כשלי גישה (timeouts דורשים החלטת retry) מתוצאות ריקות תקפות (אין התאמות)
- סטטוסי שגיאה גנריים ("search unavailable") מסתירים הקשר חשוב מהמתאם
- השתקה שקטה או ביטול כל הזרימה על כשל אחד הם אנטי-פטרנים

### מיומנויות מפתח:
- החזירו הקשר שגיאה מובנה: סוג כשל, מה נוסה, תוצאות חלקיות, חלופות אפשריות
- הבדילו כשלי גישה מתוצאות ריקות תקפות
- בצעו החלמה מקומית בתת-סוכנים לכשלים transient; הפיצו רק שגיאות לא-ניתנות-להתאוששות עם תוצאות חלקיות
- סמנו כיסוי בסינתזה: מה מבוסס היטב לעומת היכן נשארו פערים

## 5.4 ניהול הקשר יעיל בחקירת Codebases גדולים

### ידע מפתח:
- ירידה באיכות הקשר בסשנים ארוכים: המודל מתחיל להפיק תשובות לא-יציבות ומתייחס ל"דפוסים אופייניים" במקום למחלקות ספציפיות
- קבצי Scratchpad משמרים ממצאי מפתח מעבר לגבולות הקשר
- האצלה לתת-סוכנים מבודדת פלט discovery מילולי
- שמירת state מובנה מאפשרת התאוששות מקריסה

### מיומנויות מפתח:
- צרו תת-סוכנים לשאלות ספציפיות תוך שמירה על תיאום ברמה גבוהה בסוכן הראשי
- השתמשו בקבצי scratchpad לאחסון ממצאי מפתח והפניה אליהם בהמשך
- סכמו ממצאי מפתח לפני יצירת תת-סוכני שלב הבא
- השתמשו ב-`/compact` להפחתת שימוש בהקשר בחקירות ארוכות

## 5.5 עיצוב זרימות עם פיקוח אנושי וקליברציית ביטחון

### ידע מפתח:
- מדדים מצרפיים (למשל 97% דיוק כללי) יכולים להסוות ביצועים גרועים בסוגי מסמכים או שדות ספציפיים
- Stratified random sampling מודד שיעורי שגיאה בחילוצים בביטחון גבוה
- קליברציית ביטחון ברמת שדה תוך שימוש בסטים מתויגים
- אמתו דיוק לפי סוג מסמך ומגזר שדה לפני אוטומציה

### מיומנויות מפתח:
- מימשו stratified random sampling לזיהוי דפוסי שגיאה חדשים
- נתחו דיוק לפי סוג מסמך ושדה לאימות ביצועים יציבים
- הוציאו ציוני ביטחון ברמת שדה וכיילו ספי review תוך שימוש בנתונים מתויגים
- נתבו חילוצים בביטחון נמוך או ממקורות עמומים לסקירה אנושית

## 5.6 שימור Provenance וטיפול באי-ודאות בסינתזה רב-מקורית

### ידע מפתח:
- Attribution אובד בסיכום ללא שימור מיפוי "טענה → מקור"
- מיפויים מובנים חייבים להישמר בעת צבירה
- טפלו בסטטיסטיקות סותרות על ידי הערה על קונפליקטים עם attribution במקום בחירה שרירותית של ערך אחד
- כללו תאריכי פרסום/איסוף כדי להימנע מקריאה שגויה של הבדלים זמניים כסתירות

### מיומנויות מפתח:
- דרשו שתת-סוכנים יוציאו מיפויי "טענה → מקור" (URL, שם מסמך, ציטוטים)
- בנו דוחות שמפרידים ממצאים יציבים מאלה הנמצאים במחלוקת
- שמרו ערכים סותרים עם הערות והעבירו אותם למתאם להתאמה
- כללו תאריכי פרסום לפרשנות זמנית נכונה
- רנדרו תוכן לפי סוג: נתונים פיננסיים כטבלאות, חדשות כפרוזה, ממצאים טכניים כרשימות מובנות

---

# דוגמאות שאלות מבחן עם הסברים

## שאלה 1 (תרחיש: Customer Support Agent)

**מצב:** הנתונים מראים שב-12% מהמקרים הסוכן מדלג על `get_customer` וקורא ל-`lookup_order` רק עם שם הלקוח, מה שמוביל להחזרים שגויים.

**איזה שינוי הכי אפקטיבי?**

- A) הוסיפו precondition תוכנתי שחוסם `lookup_order` ו-`process_refund` עד שמתקבל ID מ-`get_customer` **[נכון]**
- B) שפרו את ה-system prompt
- C) הוסיפו דוגמאות few-shot
- D) מימשו מסווג ניתוב

**למה A:** כשלוגיקה עסקית קריטית דורשת רצף כלים מסוים, תוכנה מספקת **הבטחות דטרמיניסטיות** שגישות מבוססות-פרומפט (B, C) לא יכולות. D מטפל בזמינות, לא בסדר כלים.

---

## שאלה 2 (תרחיש: Customer Support Agent)

**מצב:** הסוכן קורא ל-`get_customer` במקום ל-`lookup_order` לשאלות הקשורות בהזמנה. תיאורי הכלים מינימליים ודומים.

**מה הצעד הראשון?**

- A) דוגמאות few-shot
- B) הרחיבו את תיאור כל כלי עם פורמטי קלט, דוגמאות וגבולות **[נכון]**
- C) הוסיפו שכבת ניתוב
- D) מזגו את הכלים

**למה B:** תיאורי כלים הם מנגנון הבחירה העיקרי של המודל. זה התיקון בעלות הנמוכה ביותר עם ההשפעה הגבוהה ביותר. A מוסיף טוקנים בלי לטפל בשורש הבעיה. C זה over-engineering. D דורש יותר מאמץ מהמוצדק.

---

## שאלה 3 (תרחיש: Customer Support Agent)

**מצב:** הסוכן פותר רק 55% מהבעיות במטרת 80%. הוא מסלים מקרים פשוטים ומנסה לטפל באופן אוטונומי בחריגי מדיניות מורכבים.

**איך משפרים את הקליברציה?**

- A) הוסיפו קריטריוני הסלמה מפורשים עם דוגמאות few-shot **[נכון]**
- B) ביטחון עצמי (1–10) עם הסלמה אוטומטית
- C) מסווג נפרד שאומן על נתונים היסטוריים
- D) ניתוח sentiment

**למה A:** מטפל ישירות בשורש הבעיה — גבולות החלטה לא-ברורים. B לא אמין (המודל יכול לטעות בביטחון). C זה over-engineering. D פותר בעיה אחרת (מצב רוח != מורכבות).

---

## שאלה 4 (תרחיש: Code Generation with Claude Code)

**מצב:** אתם צריכים פקודה מותאמת `/review` ל-code review סטנדרטי שזמינה לכל הצוות בעת clone של הריפו.

**איפה ליצור את קובץ הפקודה?**

- A) `.claude/commands/` ב-repo הפרויקט **[נכון]**
- B) `~/.claude/commands/`
- C) `CLAUDE.md` בשורש
- D) `.claude/config.json`

**למה A:** פקודות פרויקט הנשמרות ב-`.claude/commands/` הן version-controlled וזמינות אוטומטית לכולם. B לפקודות אישיות. C להוראות, לא להגדרות פקודה. D לא קיים.

---

## שאלה 5 (תרחיש: Code Generation with Claude Code)

**מצב:** צריך לבצע ארגון מחדש של מונוליט ל-microservices (עשרות קבצים, החלטות גבולות שירות).

**באיזה גישה להשתמש?**

- A) מצב תכנון: חקרו את ה-codebase, הבינו תלויות, עצבו גישה **[נכון]**
- B) ביצוע ישיר הדרגתי
- C) ביצוע ישיר עם הוראות מפורטות מראש
- D) ביצוע ישיר ומעבר לתכנון כשנהיה קשה

**למה A:** מצב תכנון מתוכנן לשינויים גדולים, מספר גישות אפשריות והחלטות ארכיטקטוניות. B מסכן בעבודה חוזרת יקרה. C מניח שאתם כבר יודעים את המבנה. D ריאקטיבי.

---

## שאלה 6 (תרחיש: Code Generation with Claude Code)

**מצב:** ל-codebase יש מוסכמות שונות באזורים שונים (React, API, database). בדיקות ממוקמות יחד עם הקוד. אתם רוצים שמוסכמות יוחלו אוטומטית.

**באיזה גישה להשתמש?**

- A) קבצי `.claude/rules/` עם YAML frontmatter ותבניות glob **[נכון]**
- B) שמו הכל ב-CLAUDE.md בשורש
- C) Skills ב-`.claude/skills/`
- D) CLAUDE.md בכל תיקייה

**למה A:** `.claude/rules/` עם תבניות glob (למשל `**/*.test.tsx`) מאפשר החלת מוסכמות אוטומטית על בסיס נתיבי קבצים — אידיאלי לבדיקות פזורות ב-codebase. B מסתמך על הסקת המודל. C ידני/לפי דרישה. D לא עובד טוב כשקבצים רלוונטיים בהרבה תיקיות.

---

## שאלה 7 (תרחיש: Multi-agent Research System)

**מצב:** המערכת חוקרת "השפעת AI על תעשיות יצירה", אבל הדוחות מכסים רק אמנות חזותית. המתאם פירק את הנושא ל: "AI באמנות דיגיטלית", "AI בעיצוב גרפי", "AI בצילום".

**מה הסיבה?**

- A) סוכן הסינתזה לא מזהה פערים
- B) המתאם פירק את המשימה בצורה צרה מדי **[נכון]**
- C) סוכן חיפוש האינטרנט לא מחפש מספיק יסודית
- D) סוכן ניתוח המסמכים מסנן מקורות לא-חזותיים

**למה B:** הלוגים מראים שהמתאם פירק את "תעשיות יצירה" רק לתת-נושאים חזותיים, מפספס לגמרי מוזיקה, ספרות וקולנוע. תת-הסוכנים ביצעו נכון — הבעיה היא במה שהוקצה להם.

---

## שאלה 8 (תרחיש: Multi-agent Research System)

**מצב:** subagent של חיפוש אינטרנט נתקל ב-timeout בזמן מחקר על נושא מורכב. אתם צריכים לתכנן איך מידע על השגיאה מועבר חזרה למתאם.

**איזו גישה להעברת שגיאות הכי מאפשרת התאוששות חכמה?**

- A) החזירו למתאם הקשר שגיאה מובנה: סוג הכשל, השאילתה, תוצאות חלקיות וחלופות **[נכון]**
- B) מימשו ניסיונות חוזרים אוטומטיים עם exponential backoff בתוך ה-subagent, ואז החזירו סטטוס כללי "החיפוש לא זמין"
- C) תפסו את ה-timeout בתוך ה-subagent והחזירו קבוצת תוצאות ריקה שמסומנת כהצלחה
- D) העבירו את חריגת ה-timeout ל-handler ברמה העליונה שמפסיק את כל ה-workflow

**למה A:** הקשר שגיאה מובנה נותן למתאם את מה שהוא צריך כדי להחליט אם לנסות שוב עם שאילתה מעודכנת, לנסות גישה חלופית או להמשיך עם תוצאות חלקיות. B מסתיר את ההקשר מאחורי סטטוס כללי. C מסווה כשל כהצלחה. D עוצר את כל ה-workflow בלי צורך.

---

## שאלה 9 (תרחיש: Multi-agent Research System)

**מצב:** סוכן הסינתזה צריך לעתים קרובות לאמת טענות ספציפיות בזמן מיזוג התוצאות. כרגע, כשנדרש אימות, סוכן הסינתזה מחזיר את השליטה למתאם, שקורא לסוכן חיפוש האינטרנט ואז מריץ מחדש את הסינתזה עם התוצאות החדשות. זה מוסיף 2–3 סבבים נוספים לכל משימה ומגדיל את ה-latency ב-40%. הבדיקה שלכם מראה ש-85% מהבדיקות האלה הן בדיקות עובדות פשוטות (תאריכים, שמות, סטטיסטיקות), ו-15% דורשות חקירה מעמיקה יותר.

**איך מפחיתים את התקורה תוך שמירה על אמינות?**

- A) תנו לסוכן הסינתזה כלי `verify_fact` מוגבל לבדיקות פשוטות, והמשיכו לנתב אימותים מורכבים דרך המתאם **[נכון]**
- B) צברו את כל צורכי האימות ל-batch והחזירו אותם למתאם בסוף
- C) תנו לסוכן הסינתזה גישה מלאה לכל כלי חיפוש האינטרנט
- D) שמרו מראש ב-cache הקשר נוסף סביב כל מקור

**למה A:** זה מיישם את עקרון ההרשאה המינימלית: סוכן הסינתזה מקבל בדיוק את מה שהוא צריך ל-85% מהמקרים הנפוצים (בדיקות עובדות פשוטות), ובמקביל נשמר המסלול דרך המתאם לחקירות מורכבות. B יוצר תלויות חוסמות (שלבי סינתזה מאוחרים יותר עשויים להיות תלויים בעובדות שאומתו קודם). C שובר את הפרדת האחריות. D מסתמך על caching ספקולטיבי שלא יכול לחזות צרכים באופן אמין.

---

## שאלה 10 (תרחיש: Claude Code for CI)

**מצב:** pipeline מריץ `claude "Analyze this pull request for security issues"`, אבל נתקע בהמתנה לקלט אינטראקטיבי.

**מה הגישה הנכונה?**

- A) השתמשו בדגל `-p`: `claude -p "Analyze this pull request for security issues"` **[נכון]**
- B) הגדירו `CLAUDE_HEADLESS=true`
- C) הפנו את stdin מ-`/dev/null`
- D) השתמשו ב-`--batch`

**למה A:** `-p` (או `--print`) הוא הדרך המתועדת להריץ את Claude Code במצב לא-אינטראקטיבי. הוא מעבד את הפרומפט, מדפיס ל-stdout ויוצא. שאר האפשרויות הן פיצ'רים שלא קיימים או מעקפים של Unix.

---

## שאלה 11 (תרחיש: Claude Code for CI)

**מצב:** הצוות רוצה להפחית את עלות ה-API של ניתוח אוטומטי. כרגע Claude משרת שני workflows בזמן אמת: (1) בדיקת pre-merge חוסמת שחייבת להסתיים לפני שמפתחים יכולים למזג PR, ו-(2) דוח חוב טכני שנוצר במהלך הלילה לסקירה בבוקר. מנהל מציע להעביר את שניהם ל-Message Batches API כדי לחסוך 50%.

**איך צריך להעריך את ההצעה?**

- A) השתמשו בעיבוד batch רק לדוחות החוב הטכני; השאירו קריאות בזמן אמת לבדיקות pre-merge **[נכון]**
- B) העבירו את שני ה-workflows לעיבוד batch ובצעו polling לסיום
- C) השאירו קריאות בזמן אמת לשניהם כדי להימנע מבעיות סדר בתוצאות ה-batch
- D) העבירו את שניהם לעיבוד batch עם fallback לזמן אמת אם batch לוקח יותר מדי זמן

**למה A:** ה-Message Batches API חוסך 50%, אבל זמן העיבוד יכול להגיע עד 24 שעות בלי SLA מובטח ל-latency. זה הופך אותו ללא מתאים לבדיקות pre-merge חוסמות שבהן מפתחים מחכים, אבל אידיאלי לעומסי batch ליליים כמו דוחות חוב טכני.

---

## שאלה 12 (תרחיש: Multi-file Code Review)

**מצב:** pull request משנה 14 קבצים במודול מעקב מלאי. סקירה במעבר יחיד של כל הקבצים מניבה תוצאות לא עקביות: הערות מפורטות לחלק מהקבצים אבל שטחיות לאחרים, באגים ברורים שפוספסו, ומשוב סותר (תבנית מסומנת כבעייתית בקובץ אחד אבל מאושרת בקוד זהה בקובץ אחר).

**איך צריך לבנות מחדש את הסקירה?**

- A) פצלו למעברים ממוקדים: נתחו כל קובץ בנפרד לבעיות מקומיות, ואז הריצו מעבר אינטגרציה נפרד לזרימות נתונים בין קבצים **[נכון]**
- B) דרשו מהמפתחים לפצל PRs גדולים להגשות של 3–4 קבצים
- C) עברו למודל ברמה גבוהה יותר עם חלון הקשר גדול יותר כדי לסקור את כל 14 הקבצים במעבר אחד
- D) הריצו שלושה מעברי סקירה עצמאיים על כל ה-PR ודווחו רק על בעיות שנמצאו לפחות בשתי ריצות

**למה A:** מעברים ממוקדים מטפלים ישירות בשורש הבעיה — דילול הקשב כשמעבדים הרבה קבצים בבת אחת. ניתוח לכל קובץ מבטיח עומק עקבי, ומעבר אינטגרציה נפרד תופס בעיות בין קבצים. B מעביר את הנטל למפתחים בלי לשפר את המערכת. C זו תפיסה שגויה: הקשר גדול יותר לא מתקן את איכות הקשב. D מדכא באגים אמיתיים כי הוא דורש הסכמה בין זיהויים לא עקביים.

---

# מבחן תרגול

> 60 שאלות על פני 4 תרחישים. הפורמט ורמת הקושי תואמים את המבחן האמיתי.
> 
> לחלופין, אפשר לתרגל את השאלות האלה בקובץ HTML בסגנון מבחן: [Practical Test (EN)](https://claude-guides.com/practice/?lang=he#/ccar-f-practical)

## תרחיש: Multi-agent Research System

---

## שאלה 1 (תרחיש: Multi-agent Research System)

**מצב:** סוכן ניתוח מסמכים מגלה ששני מקורות אמינים מכילים סטטיסטיקות סותרות ישירות למדד מרכזי: דוח ממשלתי מציין צמיחה של 40%, בעוד ניתוח תעשייתי מציין 12%. שני המקורות נראים אמינים, והפער עלול להשפיע מהותית על מסקנות המחקר. איך סוכן ניתוח המסמכים צריך לטפל במצב הזה בצורה הכי אפקטיבית?

**איזו גישה הכי אפקטיבית?**

- A) הפעילו היוריסטיקות אמינות כדי לבחור את המספר שהכי סביר שהוא נכון, השלימו את הניתוח עם הערך הזה, והוסיפו הערת שוליים שמזכירה את הפער.
- B) כללו את שני המספרים בפלט הניתוח בלי לסמן אותם כסותרים, ותנו לסוכן הסינתזה להחליט באיזה להשתמש לפי ההקשר הרחב.
- C) עצרו את הניתוח והסלימו מיד למתאם, ובקשו ממנו להחליט איזה מקור סמכותי יותר לפני שממשיכים.
- D) השלימו את הניתוח עם שני המספרים, סמנו במפורש את הסתירה עם ייחוס למקורות, ותנו למתאם להחליט איך ליישב את הנתונים לפני ההעברה לסינתזה. **[נכון]**

**למה D:** הגישה הזו שומרת על הפרדת האחריות: סוכן הניתוח משלים את העבודה העיקרית שלו בלי לחסום, שומר את שני הערכים הסותרים עם ייחוס ברור, ומעביר נכון את היישוב למתאם, שיש לו הקשר רחב יותר.

---

## שאלה 2 (תרחיש: Multi-agent Research System)

**מצב:** סוכני חיפוש האינטרנט וניתוח המסמכים השלימו את המשימות שלהם והחזירו תוצאות למתאם. מה הצעד הבא ליצירת דוח מחקר משולב?

**איזה צעד הבא הכי מתאים?**

- A) כל סוכן שולח את התוצאות שלו ישירות לסוכן כתיבת הדוח, בעקיפת המתאם.
- B) סוכן ניתוח המסמכים מבקש את תוצאות חיפוש האינטרנט וממזג אותן אצלו.
- C) המתאם מעביר את שתי קבוצות התוצאות לסוכן הסינתזה לאינטגרציה מאוחדת. **[נכון]**
- D) המתאם משרשר את הפלטים הגולמיים של שני הסוכנים ומחזיר אותם כתוצאה הסופית.

**למה C:** בארכיטקטורת מתאם–subagent, המתאם מעביר את שתי קבוצות התוצאות לסוכן הסינתזה לאינטגרציה מרוכזת, וכך שומר על שליטה ומבטיח מיזוג איכותי.

---

## שאלה 3 (תרחיש: Multi-agent Research System)

**מצב:** subagent לניתוח מסמכים נכשל לעתים קרובות בעיבוד קבצי PDF: בחלקם יש קטעים פגומים שגורמים לחריגות parsing, אחרים מוגנים בסיסמה, ולפעמים ספריית ה-parsing נתקעת על קבצים גדולים. כרגע כל חריגה מפסיקה מיד את ה-subagent ומחזירה שגיאה למתאם, שצריך להחליט אם לנסות שוב, לדלג או להכשיל את כל המשימה. זה גורם למעורבות מוגזמת של המתאם בטיפול שגרתי בשגיאות. איזה שיפור ארכיטקטוני הכי אפקטיבי?

**איזה שיפור הכי אפקטיבי?**

- A) צרו סוכן ייעודי לטיפול בשגיאות שמנטר את כל הכשלים דרך תור משותף ומחליט על פעולות התאוששות, ושולח פקודות restart ישירות ל-subagents.
- B) הגדירו את ה-subagent להחזיר תמיד תוצאות חלקיות עם סטטוס הצלחה, ולהטמיע את פרטי השגיאה ב-metadata; המתאם מתייחס לכל התשובות כמוצלחות.
- C) גרמו למתאם לאמת את כל המסמכים לפני שליחתם ל-subagent, ולדחות מסמכים שעלולים לגרום לכשלים.
- D) מימשו התאוששות מקומית ב-subagent לכשלים זמניים, והסלימו למתאם רק שגיאות שהוא לא יכול לפתור, כולל הצעדים שנוסו ותוצאות חלקיות. **[נכון]**

**למה D:** טפלו בשגיאות ברמה הנמוכה ביותר שמסוגלת לפתור אותן. התאוששות מקומית מפחיתה את העומס על המתאם, ועדיין מסלימה בעיות שבאמת אי אפשר להתאושש מהן, עם הקשר מלא והתקדמות חלקית.

---

## שאלה 4 (תרחיש: Multi-agent Research System)

**מצב:** אחרי הרצת המערכת על "השפעת AI על תעשיות יצירה", אתם רואים שכל subagent מסיים בהצלחה: סוכן חיפוש האינטרנט מוצא מאמרים רלוונטיים, סוכן ניתוח המסמכים מסכם אותם נכון, וסוכן הסינתזה מפיק טקסט קוהרנטי. אבל הדוחות הסופיים מכסים רק אמנות חזותית ומפספסים לגמרי מוזיקה, ספרות וקולנוע. בלוגים של המתאם אתם רואים שהוא פירק את הנושא לשלוש תת-משימות: "AI באמנות דיגיטלית", "AI בעיצוב גרפי" ו-"AI בצילום". מה הסיבה השורשית הסבירה ביותר?

**מה הסיבה השורשית הסבירה ביותר?**

- A) לסוכן הסינתזה חסרות הוראות לזיהוי פערי כיסוי.
- B) סוכן ניתוח המסמכים מסנן מקורות לא-חזותיים בגלל קריטריוני רלוונטיות מחמירים מדי.
- C) פירוק המשימה של המתאם צר מדי, ומקצה ל-subagents עבודה שלא מכסה את כל התחומים הרלוונטיים. **[נכון]**
- D) השאילתות של סוכן חיפוש האינטרנט לא מספיקות וצריך להרחיב אותן כדי לכסות יותר מגזרים.

**למה C:** המתאם פירק נושא רחב רק לתת-משימות של אמנות חזותית, ופספס לגמרי מוזיקה, ספרות וקולנוע. מכיוון שה-subagents ביצעו את המשימות שלהם נכון, הפירוק הצר הוא הסיבה השורשית הברורה.

---

## שאלה 5 (תרחיש: Multi-agent Research System)

**מצב:** ה-subagent של חיפוש האינטרנט מחזיר תוצאות רק ל-3 מתוך 5 קטגוריות מקורות שהתבקשו (אתרי מתחרים ודוחות תעשייה מצליחים, אבל ארכיוני חדשות ופידים חברתיים נתקלים ב-timeout). ה-subagent של ניתוח המסמכים מעבד בהצלחה את כל המסמכים שסופקו. ה-subagent של הסינתזה צריך להפיק סיכום מקלטים באיכות מעורבת מהשלבים הקודמים. איזו אסטרטגיית העברת שגיאות הכי אפקטיבית?

**איזו אסטרטגיית העברת שגיאות הכי אפקטיבית?**

- A) המשיכו בסינתזה רק עם המקורות שהצליחו והפיקו פלט בלי לציין אילו נתונים לא היו זמינים.
- B) ה-subagent של הסינתזה מחזיר שגיאה למתאם, מה שמפעיל ניסיון חוזר מלא או כישלון המשימה בגלל נתונים חסרים.
- C) ה-subagent של הסינתזה מבקש מהמתאם לנסות שוב את המקורות שנתקלו ב-timeout עם timeout ארוך יותר לפני תחילת הסינתזה.
- D) בנו את פלט הסינתזה עם הערות כיסוי שמציינות אילו מסקנות מבוססות היטב ואיפה יש פערים בגלל מקורות לא זמינים. **[נכון]**

**למה D:** הערות כיסוי מממשות graceful degradation עם שקיפות: הן שומרות את הערך מהעבודה שהושלמה ומעבירות הלאה את אי-הוודאות, כדי לאפשר החלטות מושכלות לגבי רמת הביטחון.

---

## שאלה 6 (תרחיש: Multi-agent Research System)

**מצב:** ה-subagent של ניתוח המסמכים נתקל בקובץ PDF פגום שהוא לא מצליח לפרסר. בתכנון הטיפול בשגיאות של המערכת, מה הדרך הכי אפקטיבית לטפל בכשל הזה?

**איזו גישה הכי אפקטיבית?**

- A) החזירו שגיאה עם הקשר לסוכן המתאם, כדי שהוא יחליט איך להמשיך. **[נכון]**
- B) דלגו בשקט על המסמך הפגום והמשיכו לעבד את שאר הקבצים כדי לא לקטוע את ה-workflow.
- C) נסו שוב אוטומטית לפרסר את המסמך שלוש פעמים עם exponential backoff לפני שמדווחים על כשל.
- D) זרקו חריגה שמפסיקה את כל ה-workflow של המחקר.

**למה A:** החזרת שגיאה עם הקשר למתאם היא הגישה הכי אפקטיבית, כי היא מאפשרת למתאם לקבל החלטה מושכלת — לדלג על הקובץ, לנסות שיטת parsing חלופית או להודיע למשתמש — תוך שמירה על נראות של הכשל.

---

## שאלה 7 (תרחיש: Multi-agent Research System)

**מצב:** לוגים מ-production מראים תבנית קבועה: בקשות כמו "נתח את הדוח הרבעוני שהועלה" מנותבות לסוכן חיפוש האינטרנט ב-45% מהמקרים במקום לסוכן ניתוח המסמכים. בבדיקת הגדרות הכלים אתם מגלים שלסוכן חיפוש האינטרנט יש כלי `analyze_content` עם התיאור "מנתח תוכן ומחלץ מידע מרכזי", בעוד שלסוכן ניתוח המסמכים יש כלי `analyze_document` עם התיאור "מנתח מסמכים ומחלץ מידע מרכזי". איך צריך לתקן את בעיית הניתוב השגוי?

**איך צריך לתקן את בעיית הניתוב השגוי?**

- A) הוסיפו מסווג לפני הניתוב שמזהה אם המשתמש מתכוון לקבצים שהועלו או לתוכן מהאינטרנט, לפני שהמתאם מחליט על האצלה.
- B) שנו את שם כלי חיפוש האינטרנט ל-`extract_web_results` ועדכנו את התיאור שלו ל-"מעבד ומחזיר מידע שהתקבל מחיפוש אינטרנט ומ-URLs". **[נכון]**
- C) הוסיפו דוגמאות few-shot לפרומפט של המתאם שמראות ניתוב נכון: "המשתמש מעלה דוח רבעוני → סוכן ניתוח מסמכים" ו-"המשתמש שואל על דף אינטרנט → סוכן חיפוש אינטרנט".
- D) הרחיבו את תיאור כלי ניתוח המסמכים עם דוגמאות שימוש כמו "השתמש עבור קבצי PDF, מסמכי Word וגיליונות אלקטרוניים שהועלו", ואל תשנו את כלי חיפוש האינטרנט.

**למה B:** שינוי שם כלי חיפוש האינטרנט ל-`extract_web_results` ועדכון התיאור שלו כך שיתייחס במפורש לחיפוש אינטרנט ול-URLs מסירים ישירות את שורש הבעיה, כי הם מבטלים את החפיפה הסמנטית בין שמות שני הכלים ותיאוריהם. כך המטרה של כל כלי חד-משמעית, והמתאם יכול להבחין באופן אמין בין ניתוח מסמכים לחיפוש אינטרנט.

---

## שאלה 8 (תרחיש: Multi-agent Research System)

**מצב:** עמית מציע שסוכן ניתוח המסמכים ישלח את התוצאות שלו ישירות לסוכן הסינתזה, בעקיפת המתאם. מה היתרון העיקרי בשמירת המתאם כמוקד המרכזי לכל התקשורת בין ה-subagents?

**מה היתרון העיקרי בשמירת המתאם כמוקד המרכזי?**

- A) המתאם יכול לראות את כל האינטראקציות, לטפל בשגיאות באופן אחיד ולהחליט איזה מידע כל subagent צריך לקבל. **[נכון]**
- B) המתאם מקבץ כמה בקשות ל-subagents, ומפחית את סך קריאות ה-API ואת ה-latency הכולל.
- C) ניתוב דרך המתאם מאפשר לוגיקת retry אוטומטית שקריאות ישירות בין סוכנים לא יכולות לתמוך בה.
- D) ה-subagents משתמשים בזיכרון מבודד, ותקשורת ישירה הייתה דורשת serialization מורכב שרק המתאם יכול לבצע.

**למה A:** תבנית המתאם מספקת נראות מרוכזת של כל האינטראקציות, טיפול אחיד בשגיאות בכל המערכת ושליטה מדויקת באיזה מידע כל subagent מקבל — אלה היתרונות העיקריים של טופולוגיית תקשורת בצורת כוכב.

---

## שאלה 9 (תרחיש: Multi-agent Research System)

**מצב:** ה-subagent של חיפוש האינטרנט נתקל ב-timeout בזמן מחקר על נושא מורכב. אתם צריכים לתכנן איך מידע על הכשל הזה מוחזר למתאם. איזו גישה להעברת שגיאות הכי מאפשרת התאוששות חכמה?

**איזו גישה להעברת שגיאות הכי מאפשרת התאוששות חכמה?**

- A) החזירו למתאם הקשר שגיאה מובנה שכולל את סוג הכשל, השאילתה שהורצה, תוצאות חלקיות אם יש, וגישות חלופיות אפשריות. **[נכון]**
- B) תפסו את ה-timeout בתוך ה-subagent והחזירו קבוצת תוצאות ריקה שמסומנת כמוצלחת.
- C) מימשו ניסיונות חוזרים אוטומטיים עם exponential backoff בתוך ה-subagent, והחזירו סטטוס כללי "החיפוש לא זמין" רק אחרי שכל הניסיונות מוצו.
- D) העבירו את חריגת ה-timeout ישירות ל-handler ברמה העליונה, כך שכל ה-workflow של המחקר יופסק.

**למה A:** החזרת הקשר שגיאה מובנה — כולל סוג הכשל, השאילתה שהורצה, תוצאות חלקיות וגישות חלופיות — נותנת למתאם את כל מה שצריך כדי לקבל החלטות התאוששות חכמות (למשל, לנסות שוב עם שאילתה מעודכנת או להמשיך עם תוצאות חלקיות). היא שומרת מקסימום הקשר לקבלת החלטות מושכלת ברמת התיאום.

---

## שאלה 10 (תרחיש: Multi-agent Research System)

**מצב:** בתכנון המערכת נתתם לסוכן ניתוח המסמכים גישה לכלי כללי `fetch_url` כדי שיוכל להוריד מסמכים לפי URL. לוגים מ-production מראים שהסוכן הזה מוריד עכשיו לעתים קרובות דפי תוצאות של מנועי חיפוש כדי לבצע חיפוש אינטרנט מאולתר — התנהגות שאמורה להיות מנותבת דרך סוכן חיפוש האינטרנט — וזה גורם לתוצאות לא עקביות. איזה תיקון הכי אפקטיבי?

**איזה תיקון הכי אפקטיבי?**

- A) החליפו את `fetch_url` בכלי `load_document` שמוודא שה-URLs מפנים לפורמטים של מסמכים. **[נכון]**
- B) הסירו את `fetch_url` מסוכן ניתוח המסמכים ונתבו את כל הורדות ה-URL דרך המתאם לסוכן חיפוש האינטרנט.
- C) מימשו סינון שחוסם קריאות `fetch_url` לדומיינים ידועים של מנועי חיפוש ומאפשר URLs אחרים.
- D) הוסיפו לפרומפט של סוכן ניתוח המסמכים הוראות ש-`fetch_url` צריך לשמש רק להורדת URLs של מסמכים, לא לחיפוש.

**למה A:** החלפת כלי כללי בכלי ייעודי למסמכים שמאמת URLs מול פורמטים של מסמכים מתקנת את שורש הבעיה, כי היא מגבילה את היכולת ברמת הממשק. זה תואם את עקרון ההרשאה המינימלית, והופך את התנהגות החיפוש הלא רצויה לבלתי אפשרית במקום רק לא מומלצת.

---

## שאלה 11 (תרחיש: Multi-agent Research System)

**מצב:** במחקר על נושא רחב אתם רואים שסוכן חיפוש האינטרנט וסוכן ניתוח המסמכים חוקרים את אותם תת-נושאים, מה שמוביל לכפילות משמעותית בפלטים שלהם. צריכת הטוקנים כמעט מוכפלת בלי עלייה מקבילה ברוחב או בעומק המחקר. מה הדרך הכי אפקטיבית לטפל בזה?

**מה הדרך הכי אפקטיבית לטפל בזה?**

- A) תנו לשני הסוכנים לסיים במקביל, ואז שהמתאם יסיר כפילויות מהתוצאות החופפות לפני ההעברה לסוכן הסינתזה.
- B) המתאם מחלק במפורש את מרחב המחקר לפני ההאצלה, ומקצה לכל סוכן תת-נושאים או סוגי מקורות נפרדים. **[נכון]**
- C) מימשו מנגנון shared state שבו הסוכנים רושמים את תחום ההתמקדות הנוכחי שלהם, כדי שסוכנים אחרים יוכלו להימנע דינמית מכפילות בזמן הריצה.
- D) עברו לריצה סדרתית שבה ניתוח המסמכים רץ רק אחרי שחיפוש האינטרנט מסתיים, ומשתמש בתוצאות החיפוש כהקשר כדי להימנע מכפילות.

**למה B:** חלוקה מפורשת של מרחב המחקר על ידי המתאם לפני ההאצלה היא הכי אפקטיבית, כי היא מטפלת בשורש הבעיה — גבולות משימה לא ברורים — עוד לפני שמתחילה עבודה כלשהי. היא שומרת על מקביליות ומונעת מאמץ כפול ובזבוז טוקנים.

---

## שאלה 12 (תרחיש: Multi-agent Research System)

**מצב:** במהלך המחקר, ה-subagent של חיפוש האינטרנט מבצע שאילתות על שלוש קטגוריות מקורות עם תוצאות שונות: מאגרי מידע אקדמיים מחזירים 15 מאמרים רלוונטיים, דוחות תעשייה מחזירים "0 תוצאות", ומאגרי פטנטים מחזירים "Connection timeout". בתכנון העברת השגיאות למתאם, איזו גישה מאפשרת את החלטות ההתאוששות הטובות ביותר?

**איזו גישה מאפשרת את החלטות ההתאוששות הטובות ביותר?**

- A) צברו את התוצאות למדד יחיד של אחוז הצלחה (למשל "67% כיסוי מקורות") עם לוגים מפורטים שזמינים לפי דרישה.
- B) דווחו גם על "timeout" וגם על "0 תוצאות" ככשלים שדורשים התערבות של המתאם.
- C) נסו שוב כשלים זמניים באופן פנימי ודווחו רק על שגיאות מתמשכות.
- D) הבחינו בין כשלי גישה (timeout) שדורשים החלטה על ניסיון חוזר לבין תוצאות ריקות תקינות ("0 תוצאות") שמייצגות שאילתות מוצלחות. **[נכון]**

**למה D:** timeout (כשל גישה) ו-"0 תוצאות" (תוצאה ריקה תקינה) הן תוצאות שונות סמנטית שדורשות תגובות שונות. ההבחנה ביניהן מאפשרת למתאם לנסות שוב את מאגר הפטנטים ובמקביל לקבל את "0 תוצאות" של דוחות התעשייה כממצא תקין ואינפורמטיבי.

---

## שאלה 13 (תרחיש: Multi-agent Research System)

**מצב:** ניטור ב-production מראה איכות סינתזה לא עקבית. כשהתוצאות המצטברות הן בערך 75K טוקנים, סוכן הסינתזה מצטט באופן אמין מידע מ-15K הטוקנים הראשונים (כותרות/קטעים מחיפוש האינטרנט) ומ-10K הטוקנים האחרונים (מסקנות ניתוח המסמכים), אבל מפספס לעתים קרובות ממצאים קריטיים ב-50K הטוקנים האמצעיים — גם כשהם עונים ישירות על שאלת המחקר. איך צריך לבנות מחדש את הקלט המצטבר?

**איך צריך לבנות מחדש את הקלט המצטבר?**

- A) סכמו את כל הפלטים של ה-subagents לפחות מ-20K טוקנים לפני הצבירה, כדי שהתוכן יישאר בטווח שהמודל מעבד באופן אמין.
- B) הזרימו את תוצאות ה-subagents לסוכן הסינתזה באופן הדרגתי: עבדו קודם את תוצאות חיפוש האינטרנט עד הסוף, ואז הוסיפו את תוצאות ניתוח המסמכים.
- C) שימו סיכום של הממצאים המרכזיים בתחילת הקלט המצטבר וארגנו את התוצאות המפורטות עם כותרות סעיפים מפורשות לניווט קל יותר. **[נכון]**
- D) מימשו רוטציה שמחליפה את סדר התוצאות של ה-subagents בין משימות מחקר, כדי ששני המקורות יקבלו לאורך זמן מיקום עליון שווה.

**למה C:** סיכום ממצאים מרכזיים בהתחלה מנצל את אפקט הראשוניות, כך שמידע קריטי נמצא במיקום שמעובד בצורה הכי אמינה. הוספת כותרות סעיפים מפורשות לאורך הקלט עוזרת למודל לנווט ולשים לב לתוכן שבאמצע, ומפחיתה ישירות את תופעת "lost in the middle".

---

## שאלה 14 (תרחיש: Multi-agent Research System)

**מצב:** בבדיקות, הפלט המשולב של סוכן חיפוש האינטרנט (85K טוקנים כולל תוכן הדפים) וסוכן ניתוח המסמכים (70K טוקנים כולל שרשראות חשיבה) מגיע ל-155K טוקנים, אבל סוכן הסינתזה עובד הכי טוב עם קלטים של פחות מ-50K טוקנים. איזה פתרון הכי אפקטיבי?

**איזה פתרון הכי אפקטיבי?**

- A) שנו את הסוכנים שבשלבים הקודמים כך שיחזירו נתונים מובנים (עובדות מרכזיות, ציטוטים, ציוני רלוונטיות) במקום תוכן והסקה מפורטים. **[נכון]**
- B) הוסיפו סוכן סיכום ביניים שמתמצת את הממצאים לפני ההעברה לסינתזה.
- C) גרמו לסוכן הסינתזה לעבד את הממצאים ב-batches סדרתיים, תוך שמירת state בין הקריאות.
- D) שמרו את הממצאים במסד נתונים וקטורי ותנו לסוכן הסינתזה כלי חיפוש לשאילתות במהלך העבודה.

**למה A:** שינוי הסוכנים שבשלבים הקודמים כך שיחזירו נתונים מובנים מתקן את שורש הבעיה, כי הוא מקטין את נפח הטוקנים במקור ושומר על המידע החיוני. כך נמנעת העברה של תוכן דפים כבד ועקבות הסקה שמנפחים את מספר הטוקנים בלי לשפר את שלב הסינתזה.

---

## שאלה 15 (תרחיש: Multi-agent Research System)

**מצב:** בבדיקות אתם רואים שסוכן הסינתזה צריך לעתים קרובות לאמת טענות ספציפיות בזמן מיזוג התוצאות. כרגע, כשנדרש אימות, סוכן הסינתזה מחזיר את השליטה למתאם, שקורא לסוכן חיפוש האינטרנט ואז מפעיל מחדש את הסינתזה עם התוצאות. זה מוסיף 2–3 לולאות נוספות לכל משימה ומגדיל את ה-latency ב-40%. הבדיקה שלכם מראה ש-85% מהאימותים האלה הם בדיקות עובדות פשוטות (תאריכים, שמות, סטטיסטיקות) ו-15% דורשים מחקר מעמיק יותר. איזו גישה הכי אפקטיבית בהפחתת התקורה תוך שמירה על אמינות המערכת?

**איזו גישה הכי אפקטיבית?**

- A) תנו לסוכן הסינתזה גישה לכל כלי חיפוש האינטרנט, כדי שיוכל לטפל בכל צורך אימות ישירות בלי לולאות דרך המתאם.
- B) גרמו לסוכן הסינתזה לצבור את כל צורכי האימות ולהחזיר אותם כ-batch למתאם בסוף, והמתאם ישלח את כולם לסוכן חיפוש האינטרנט בבת אחת.
- C) גרמו לסוכן חיפוש האינטרנט לשמור מראש ב-cache הקשר נוסף סביב כל מקור במהלך המחקר הראשוני, בציפייה שהסינתזה תצטרך אימות.
- D) תנו לסוכן הסינתזה כלי `verify_fact` בהיקף מוגבל לבדיקות פשוטות, ונתבו אימותים מורכבים דרך המתאם לסוכן חיפוש האינטרנט. **[נכון]**

**למה D:** כלי אימות עובדות בהיקף מוגבל מאפשר לסוכן הסינתזה לטפל ישירות ב-85% מהבדיקות הפשוטות ומבטל את רוב הלולאות, ובמקביל שומר את מסלול ההאצלה דרך המתאם ל-15% מהאימותים המורכבים. זה מיישם הרשאה מינימלית ומפחית משמעותית את ה-latency.

---

## תרחיש: Claude Code for Continuous Integration

---

## שאלה 16 (תרחיש: Claude Code for Continuous Integration)

**מצב:** ה-CI pipeline שלכם מריץ את Claude Code CLI (במצב `--print`) עם CLAUDE.md שמספק הקשר פרויקט ל-code review, והמפתחים בדרך כלל מוצאים את הסקירות מהותיות. אבל הם מדווחים שקשה לשלב את הממצאים ב-workflow — Claude מוציא פסקאות נרטיביות שצריך להעתיק ידנית להערות ב-PR. הצוות רוצה לפרסם אוטומטית כל ממצא כהערת PR inline נפרדת במקום הרלוונטי בקוד, וזה דורש נתונים מובנים עם נתיב קובץ, מספר שורה, רמת חומרה ותיקון מוצע. איזו גישה הכי אפקטיבית?

**איזו גישה הכי אפקטיבית?**

- A) הוסיפו ל-CLAUDE.md סעיף "פורמט פלט לסקירה" עם דוגמאות לממצאים מובנים, כדי ש-Claude ילמד את הפורמט הצפוי מהקשר הפרויקט.
- B) השתמשו בדגלי ה-CLI `--output-format json` ו-`--json-schema` כדי לאכוף ממצאים מובנים, ואז פרסרו את הפלט כדי לפרסם הערות inline דרך GitHub API. **[נכון]**
- C) כללו בפרומפט הסקירה הוראות עיצוב מפורשות שמחייבות כל ממצא לעקוב אחרי תבנית שניתנת לפרסור, כמו `[FILE:path] [LINE:n] [SEVERITY:level] ...`.
- D) השאירו את פורמט הסקירה הנרטיבי, אבל הוסיפו שלב סיכום שמשתמש ב-Claude כדי לייצר סיכום JSON מובנה של הממצאים.

**למה B:** שימוש ב-`--output-format json` עם `--json-schema` אוכף פלט מובנה ברמת ה-CLI, ומבטיח JSON תקין עם השדות הנדרשים (נתיב קובץ, מספר שורה, חומרה, תיקון מוצע) שאפשר לפרסר באופן אמין ולפרסם כהערות PR inline דרך GitHub API. זה מנצל יכולות CLI מובנות שתוכננו במיוחד לפלט מובנה.

---

## שאלה 17 (תרחיש: Claude Code for Continuous Integration)

**מצב:** הצוות שלכם משתמש ב-Claude Code ליצירת הצעות קוד, אבל אתם מזהים תבנית: בעיות לא מובנות מאליהן — אופטימיזציות ביצועים ששוברות מקרי קצה, ניקויים שמשנים התנהגות באופן לא צפוי — נתפסות רק כשחבר צוות אחר סוקר את ה-PR. ההסקה של Claude בזמן היצירה מראה שהוא שקל את המקרים האלה אבל הגיע למסקנה שהגישה שלו נכונה. איזו גישה מטפלת ישירות בשורש הבעיה של מגבלת הבדיקה העצמית הזו?

**איזו גישה מטפלת ישירות בשורש הבעיה?**

- A) הריצו instance שני ועצמאי של Claude Code שיסקור את השינויים בלי גישה להסקה של ה-instance שיצר אותם. **[נכון]**
- B) הפעילו מצב extended thinking בשלב היצירה כדי לאפשר שיקול מעמיק יותר לפני הפקת ההצעות.
- C) הוסיפו לפרומפט היצירה הוראות מפורשות לסקירה עצמית, שמבקשות מ-Claude לבקר את ההצעות שלו לפני סיום הפלט.
- D) כללו בהקשר הפרומפט את קבצי הבדיקות המלאים ואת התיעוד, כדי ש-Claude יבין טוב יותר את ההתנהגות הצפויה בזמן היצירה.

**למה A:** instance שני ועצמאי של Claude Code בלי גישה להסקה של היוצר מטפל ישירות בשורש הבעיה, כי הוא נמנע מהטיית אישוש. נקודת המבט של "עיניים רעננות" מקבילה לסקירת עמיתים אנושית, שבה סוקר אחר תופס בעיות שהכותב הצדיק לעצמו.

---

## שאלה 18 (תרחיש: Claude Code for Continuous Integration)

**מצב:** רכיב ה-code review שלכם איטרטיבי: Claude מנתח את הקובץ שהשתנה, ואז עשוי לבקש קבצים קשורים (imports, מחלקות בסיס, בדיקות) דרך קריאות לכלים כדי להבין את ההקשר לפני שהוא נותן משוב סופי. האפליקציה שלכם מגדירה כלי שמאפשר ל-Claude לבקש תוכן קבצים; Claude קורא לכלי, מקבל תוצאות וממשיך בניתוח. אתם בוחנים עיבוד batch כדי להפחית את עלות ה-API. מה המגבלה הטכנית העיקרית בשקילת עיבוד batch עבור ה-workflow הזה?

**מה המגבלה הטכנית העיקרית?**

- A) עיבוד batch לא כולל correlation IDs למיפוי הפלטים חזרה לבקשות הקלט.
- B) המודל האסינכרוני לא יכול להריץ כלים באמצע בקשה ולהחזיר תוצאות כדי ש-Claude ימשיך בניתוח. **[נכון]**
- C) ה-Batch API לא תומך בהגדרות כלים בפרמטרים של הבקשה.
- D) ה-latency של עיבוד batch, עד 24 שעות, איטי מדי למשוב על pull requests, אם כי ה-workflow היה עובד בכל מקרה אחר.

**למה B:** במודל אסינכרוני של Batch API בסגנון "fire-and-forget" אין מנגנון ליירט קריאה לכלי במהלך בקשה, להריץ את הכלי ולהחזיר תוצאות כדי ש-Claude ימשיך בניתוח. זה לא תואם באופן יסודי workflows איטרטיביים של קריאה לכלים, שדורשים כמה סבבי בקשה/תשובה של כלים בתוך אינטראקציה לוגית אחת.

---

## שאלה 19 (תרחיש: Claude Code for Continuous Integration)

**מצב:** מערכת ה-CI/CD שלכם מריצה שלושה ניתוחים מבוססי Claude: (1) בדיקות סגנון מהירות על כל PR שחוסמות מיזוג עד שהן מסתיימות, (2) ביקורות אבטחה שבועיות מקיפות של כל ה-codebase, ו-(3) יצירה לילית של מקרי בדיקה למודולים שהשתנו לאחרונה. ה-Message Batches API מציע חיסכון של 50%, אבל העיבוד יכול להימשך עד 24 שעות. אתם רוצים לייעל את עלות ה-API תוך שמירה על חוויית מפתחים סבירה. איזה שילוב מתאים נכון כל משימה לגישת API?

**איזה שילוב נכון?**

- A) השתמשו ב-Message Batches API לכל שלוש המשימות כדי למקסם את חיסכון ה-50%, והגדירו את ה-pipeline לבצע polling לסיום ה-batch.
- B) השתמשו בקריאות סינכרוניות לבדיקות הסגנון ב-PR; השתמשו ב-Message Batches API לביקורות האבטחה השבועיות וליצירת הבדיקות הלילית. **[נכון]**
- C) השתמשו בקריאות סינכרוניות לכל שלוש המשימות לזמני תגובה עקביים, והסתמכו על prompt caching כדי להפחית עלויות בכל העומסים.
- D) השתמשו בקריאות סינכרוניות לבדיקות הסגנון ב-PR וליצירת הבדיקות הלילית; השתמשו ב-Message Batches API רק לביקורות האבטחה השבועיות.

**למה B:** בדיקות סגנון ב-PR חוסמות מפתחים ודורשות תגובה מיידית דרך קריאות סינכרוניות, בעוד שביקורות אבטחה שבועיות ויצירת בדיקות לילית הן משימות מתוזמנות עם מועדים גמישים שיכולות לסבול חלון batch של עד 24 שעות — וכך מושג חיסכון של 50% בשתיהן.

---

## שאלה 20 (תרחיש: Claude Code for Continuous Integration)

**מצב:** הסקירות האוטומטיות שלכם מוצאות בעיות אמיתיות, אבל המפתחים מדווחים שהמשוב לא ניתן ליישום. הממצאים כוללים ביטויים כמו "לוגיקת ניתוב טיקטים מורכבת" או "null pointer פוטנציאלי" בלי לפרט מה בדיוק לשנות. כשאתם מוסיפים הוראות מפורטות כמו "תמיד כלול הצעות תיקון קונקרטיות", המודל עדיין מפיק פלט לא עקבי — לפעמים מפורט, לפעמים מעורפל. איזו טכניקת prompting הכי אמינה בהפקת משוב שניתן ליישום באופן עקבי?

**איזו טכניקת prompting הכי אמינה?**

- A) חדדו עוד את ההוראות עם דרישות מפורשות יותר לכל חלק בפורמט המשוב (מיקום, בעיה, חומרה, תיקון מוצע).
- B) הרחיבו את חלון ההקשר כך שיכלול יותר מה-codebase הסובב, כדי שלמודל יהיה מספיק מידע להציע תיקונים קונקרטיים.
- C) מימשו גישה של שני מעברים שבה פרומפט אחד מזהה בעיות ופרומפט שני מייצר תיקונים, כדי לאפשר התמחות.
- D) הוסיפו 3–4 דוגמאות few-shot שמראות את הפורמט הנדרש בדיוק: הבעיה שזוהתה, המיקום בקוד, הצעת תיקון קונקרטית. **[נכון]**

**למה D:** דוגמאות few-shot הן הטכניקה הכי אפקטיבית להשגת פורמט פלט עקבי כשהוראות לבדן מניבות תוצאות משתנות. מתן 3–4 דוגמאות שמראות את המבנה הרצוי בדיוק (בעיה, מיקום, תיקון קונקרטי) נותן למודל תבנית קונקרטית לעקוב אחריה, וזה אמין יותר מהוראות מופשטות.

---

## שאלה 21 (תרחיש: Claude Code for Continuous Integration)

**מצב:** ה-CI pipeline שלכם כולל שני מצבי code review מבוססי Claude: hook של pre-merge-commit שחוסם מיזוג PR עד שהוא מסתיים, ו"ניתוח מעמיק" שרץ במהלך הלילה, מבצע polling לסיום ה-batch ומפרסם הצעות מפורטות ב-PR. אתם רוצים להפחית את עלות ה-API בעזרת ה-Message Batches API, שמציע חיסכון של 50% אבל דורש polling ויכול להימשך עד 24 שעות. איזה מצב צריך להשתמש בעיבוד batch?

**איזה מצב צריך להשתמש בעיבוד batch?**

- A) רק ה-hook של pre-merge-commit.
- B) רק הניתוח המעמיק. **[נכון]**
- C) שני המצבים.
- D) אף אחד מהמצבים.

**למה B:** הניתוח המעמיק הוא מועמד אידיאלי לעיבוד batch, כי הוא כבר רץ במהלך הלילה, סובל עיכוב ומשתמש במודל polling לפני פרסום התוצאות — וזה תואם את הארכיטקטורה האסינכרונית מבוססת ה-polling של ה-Message Batches API, תוך השגת חיסכון של 50%.

---

## שאלה 22 (תרחיש: Claude Code for Continuous Integration)

**מצב:** הסקירה האוטומטית שלכם מנתחת הערות ו-docstrings. הפרומפט הנוכחי מורה ל-Claude "לבדוק שההערות מדויקות ועדכניות". הממצאים מסמנים לעתים קרובות תבניות מקובלות (סימוני TODO, תיאורים פשוטים), ובמקביל מפספסים הערות שמתארות התנהגות שהקוד כבר לא מממש. איזה שינוי מטפל בשורש הבעיה של הניתוח הלא עקבי הזה?

**איזה שינוי מטפל בשורש הבעיה?**

- A) כללו נתוני `git blame` כדי ש-Claude יוכל לזהות הערות שקודמות לשינויי קוד אחרונים.
- B) הוסיפו דוגמאות few-shot של הערות מטעות כדי לעזור למודל לזהות תבניות דומות ב-codebase.
- C) סננו תבניות של TODO, FIXME והערות תיאוריות לפני הניתוח כדי להפחית רעש.
- D) הגדירו קריטריונים מפורשים: סמנו הערות רק כשההתנהגות שהן טוענות לה סותרת את ההתנהגות בפועל של הקוד. **[נכון]**

**למה D:** קריטריונים מפורשים — סימון הערות רק כשההתנהגות הנטענת סותרת את התנהגות הקוד בפועל — מטפלים ישירות בשורש הבעיה, כי הם מחליפים הוראה מעורפלת בהגדרה מדויקת של מה נחשב בעיה. זה מפחית false positives על תבניות מקובלות ופספוסים של הערות מטעות באמת.

---

## שאלה 23 (תרחיש: Claude Code for Continuous Integration)

**מצב:** מערכת ה-code review האוטומטית שלכם מציגה דירוגי חומרה לא עקביים — בעיות דומות כמו סיכוני null pointer מדורגות "קריטי" בחלק מה-PRs אבל רק "בינוני" באחרים. סקרי מפתחים מראים חוסר אמון גובר — רבים מתחילים לדחות ממצאים בלי לקרוא אותם כי "חצי מהם שגויים". קטגוריות עם הרבה false positives שוחקות את האמון גם בקטגוריות המדויקות. איזו גישה הכי משקמת את אמון המפתחים תוך שיפור המערכת?

**איזו גישה הכי משקמת את אמון המפתחים?**

- A) השביתו זמנית קטגוריות עם הרבה false positives (סגנון, שמות, תיעוד) והשאירו רק קטגוריות בעלות דיוק גבוה בזמן שאתם משפרים את הפרומפטים. **[נכון]**
- B) השאירו את כל הקטגוריות פעילות, אבל הציגו ציוני ביטחון לכל ממצא כדי שהמפתחים יחליטו מה לבדוק.
- C) השאירו את כל הקטגוריות פעילות והוסיפו דוגמאות few-shot כדי לשפר את הדיוק בכל קטגוריה במהלך השבועות הקרובים.
- D) הפחיתו באופן אחיד את רמת ההחמרה בכל הקטגוריות כדי להוריד את שיעור ה-false positives הכולל.

**למה A:** השבתה זמנית של קטגוריות עם הרבה false positives עוצרת מיד את שחיקת האמון, כי היא מסירה את הממצאים הרועשים שגורמים למפתחים לדחות הכל, ובמקביל שומרת את הערך מקטגוריות בעלות דיוק גבוה כמו אבטחה ונכונות. היא גם יוצרת מרחב לשפר את הפרומפטים לקטגוריות הבעייתיות לפני שמפעילים אותן מחדש.

---

## שאלה 24 (תרחיש: Claude Code for Continuous Integration)

**מצב:** הסקירה האוטומטית שלכם מייצרת הצעות למקרי בדיקה לכל PR. בסקירת PR שמוסיף מעקב אחר השלמת קורסים, Claude מציע 10 מקרי בדיקה, אבל משוב המפתחים מראה ש-6 מהם משכפלים תרחישים שכבר מכוסים בחבילת הבדיקות הקיימת. איזה שינוי הכי אפקטיבי בהפחתת הצעות כפולות?

**איזה שינוי הכי אפקטיבי?**

- A) כללו את קובץ הבדיקות הקיים בהקשר, כדי ש-Claude יוכל לקבוע אילו תרחישים כבר מכוסים. **[נכון]**
- B) הקטינו את מספר ההצעות המבוקש מ-10 ל-5, בהנחה ש-Claude נותן עדיפות למקרים החשובים ביותר קודם.
- C) הוסיפו הוראות שמכוונות את Claude להתמקד רק במקרי קצה ובמצבי שגיאה ולא במסלולי הצלחה.
- D) מימשו post-processing שמסנן הצעות שהתיאורים שלהן תואמים שמות בדיקות קיימות לפי חפיפת מילות מפתח.

**למה A:** הכללת קובץ הבדיקות הקיים מתקנת את שורש הכפילות: Claude יכול להימנע מהצעת תרחישים שכבר מכוסים רק אם הוא יודע אילו בדיקות כבר קיימות. זה נותן ל-Claude את המידע שהוא צריך כדי להציע בדיקות חדשות ובעלות ערך באמת.

---

## שאלה 25 (תרחיש: Claude Code for Continuous Integration)

**מצב:** אחרי שסקירה אוטומטית ראשונית מזהה 12 ממצאים, מפתח דוחף commits חדשים כדי לטפל בבעיות. הרצה חוזרת של הסקירה מפיקה 8 ממצאים, אבל המפתחים מדווחים ש-5 מהם משכפלים הערות קודמות על קוד שכבר תוקן ב-commits החדשים. מה הדרך הכי אפקטיבית לבטל את המשוב המיותר הזה תוך שמירה על יסודיות?

**מה הדרך הכי אפקטיבית לבטל משוב מיותר?**

- A) הריצו סקירה רק כשה-PR נוצר ובמצב הסופי לפני המיזוג, ודלגו על commits ביניים.
- B) הוסיפו מסנן post-processing שמסיר ממצאים שתואמים ממצאים קודמים לפי נתיבי קבצים ותיאורי בעיות לפני פרסום ההערות.
- C) הגבילו את היקף הסקירה לקבצים שהשתנו ב-push האחרון, והוציאו קבצים מ-commits קודמים.
- D) כללו בהקשר את ממצאי הסקירה הקודמת והורו ל-Claude לדווח רק על בעיות חדשות או כאלה שעדיין לא נפתרו. **[נכון]**

**למה D:** הכללת ממצאי הסקירה הקודמת בהקשר מאפשרת ל-Claude להבחין בין בעיות חדשות לבין כאלה שכבר טופלו ב-commits האחרונים. זה שומר על יסודיות הסקירה ומשתמש ביכולת ההסקה של Claude כדי להימנע ממשוב מיותר על קוד שתוקן.

---

## שאלה 26 (תרחיש: Claude Code for Continuous Integration)

**מצב:** סקריפט ה-pipeline שלכם מריץ `claude "Analyze this pull request for security issues"`, אבל ה-job נתקע ללא הגבלת זמן. הלוגים מראים ש-Claude Code ממתין לקלט אינטראקטיבי. מהי הדרך הנכונה להריץ את Claude Code ב-pipeline אוטומטי?

**מהי הגישה הנכונה?**

- A) הוסיפו דגל `--batch`: `claude --batch "Analyze this pull request for security issues"`.
- B) הוסיפו את הדגל `-p`: `claude -p "Analyze this pull request for security issues"`. **[נכון]**
- C) הפנו את stdin מ-`/dev/null`: `claude "Analyze this pull request for security issues" < /dev/null`.
- D) הגדירו את משתנה הסביבה `CLAUDE_HEADLESS=true` לפני הרצת הפקודה.

**למה B:** הדגל `-p` (או `--print`) הוא הדרך המתועדת להריץ את Claude Code באופן לא-אינטראקטיבי. הוא מעבד את הפרומפט, מדפיס את התוצאה ל-stdout ויוצא בלי להמתין לקלט מהמשתמש — אידיאלי ל-pipelines של CI/CD.

---

## שאלה 27 (תרחיש: Claude Code for Continuous Integration)

**מצב:** PR משנה 14 קבצים במודול למעקב מלאי. סקירה במעבר יחיד שמנתחת את כל הקבצים יחד מפיקה תוצאות לא עקביות: משוב מפורט על חלק מהקבצים אבל הערות שטחיות על אחרים, באגים ברורים שפוספסו, ומשוב סותר (דפוס מסוים מסומן כבעייתי בקובץ אחד, אבל קוד זהה מאושר בקובץ אחר באותו PR). איך כדאי לבנות מחדש את הסקירה?

**איך כדאי לבנות מחדש את הסקירה?**

- A) הריצו שלושה מעברי סקירה עצמאיים על כל ה-PR וסמנו רק בעיות שמופיעות לפחות בשתיים משלוש ההרצות.
- B) פצלו למעברים ממוקדים: סקרו כל קובץ בנפרד לאיתור בעיות מקומיות, ואז הריצו מעבר נפרד ממוקד אינטגרציה שבוחן את זרימות הנתונים בין הקבצים. **[נכון]**
- C) חייבו מפתחים לפצל PRs גדולים להגשות קטנות של 3–4 קבצים לפני הרצת הסקירה האוטומטית.
- D) עברו למודל גדול יותר עם חלון הקשר גדול יותר, כדי שיוכל להקדיש תשומת לב מספקת לכל 14 הקבצים במעבר אחד.

**למה B:** מעברים ממוקדים לכל קובץ מטפלים בשורש הבעיה — דילול תשומת הלב — כי הם מבטיחים עומק עקבי וזיהוי אמין של בעיות מקומיות. מעבר נפרד ממוקד אינטגרציה מכסה אחר כך היבטים חוצי-קבצים, כמו תלויות ואינטראקציות של זרימת נתונים.

---

## שאלה 28 (תרחיש: Claude Code for Continuous Integration)

**מצב:** ה-code review האוטומטי שלכם מפיק בממוצע 15 ממצאים ל-PR, והמפתחים מדווחים על שיעור false positives של 40%. צוואר הבקבוק הוא זמן הבדיקה: המפתחים צריכים להיכנס לכל ממצא ולקרוא את הנימוק של Claude לפני שהם מחליטים אם לתקן או לדחות. ה-CLAUDE.md שלכם כבר מכיל כללים מקיפים לדפוסים מקובלים, ובעלי העניין דחו כל גישה שמסננת ממצאים לפני שהמפתחים רואים אותם. איזה שינוי מטפל הכי טוב בזמן הבדיקה?

**איזה שינוי מטפל הכי טוב בזמן הבדיקה?**

- A) דרשו מ-Claude לכלול את הנימוק ואת הערכת הביטחון שלו ישירות בכל ממצא. **[נכון]**
- B) הוסיפו post-processor שמנתח דפוסי ממצאים ומדכא אוטומטית את אלה שתואמים חתימות היסטוריות של false positives.
- C) סווגו ממצאים כ"בעיות חוסמות" לעומת "הצעות", עם דרישות סקירה שונות לפי רמה.
- D) הגדירו את Claude להציג רק ממצאים בביטחון גבוה, ולסנן סימונים לא-ודאיים לפני שהמפתחים רואים אותם.

**למה A:** הכללת הנימוק והביטחון ישירות בכל ממצא מקצרת את זמן הבדיקה, כי היא מאפשרת למפתחים למיין במהירות בלי לפתוח כל ממצא. היא עומדת באילוץ "בלי סינון", כי כל הממצאים נשארים גלויים, ובו בזמן מאיצה את קבלת ההחלטות של המפתחים.

---

## שאלה 29 (תרחיש: Claude Code for Continuous Integration)

**מצב:** ניתוח של ה-code review האוטומטי שלכם מראה הבדלים גדולים בשיעור ה-false positives לפי קטגוריית ממצא: לממצאי security/correctness יש 8% false positives, לממצאי ביצועים 18%, לממצאי סגנון/שמות 52%, ולממצאי תיעוד 48%. סקרי מפתחים מראים חוסר אמון גובר — רבים מתחילים לדחות ממצאים בלי לקרוא אותם כי "חצי מהם שגויים". קטגוריות עם הרבה false positives שוחקות את האמון גם בקטגוריות המדויקות. איזו גישה הכי טובה להשבת אמון המפתחים תוך שיפור המערכת?

**איזו גישה הכי טובה להשבת אמון המפתחים?**

- A) השביתו זמנית את הקטגוריות עם הרבה false positives (סגנון, שמות, תיעוד) והשאירו רק קטגוריות בדיוק גבוה בזמן שאתם משפרים את הפרומפטים. **[נכון]**
- B) השאירו את כל הקטגוריות פעילות, אבל הציגו ציון ביטחון לכל ממצא כדי שהמפתחים יחליטו מה לבדוק.
- C) השאירו את כל הקטגוריות פעילות והוסיפו דוגמאות few-shot לשיפור הדיוק בכל קטגוריה במהלך השבועות הקרובים.
- D) הפחיתו את רמת ההקפדה באופן אחיד בכל הקטגוריות כדי להוריד את שיעור ה-false positives הכולל.

**למה A:** השבתה זמנית של קטגוריות עם הרבה false positives עוצרת מיד את שחיקת האמון, כי היא מסירה את הממצאים הרועשים שגורמים למפתחים לדחות הכל, ובמקביל שומרת על הערך של קטגוריות בדיוק גבוה כמו security ו-correctness. היא גם מפנה מקום לשיפור הפרומפטים של הקטגוריות הבעייתיות לפני שמפעילים אותן מחדש.

---

## שאלה 30 (תרחיש: Claude Code for Continuous Integration)

**מצב:** הצוות שלכם רוצה להוריד את עלויות ה-API של ניתוח אוטומטי. כרגע קריאות סינכרוניות ל-Claude משרתות שני תהליכי עבודה: (1) בדיקת pre-merge חוסמת שחייבת להסתיים לפני שמפתחים יכולים לבצע merge, ו-(2) דוח חוב טכני שנוצר במהלך הלילה לסקירה בבוקר שלמחרת. המנהל שלכם מציע להעביר את שניהם ל-Message Batches API כדי לחסוך 50%. איך כדאי להעריך את ההצעה?

**איך כדאי להעריך את ההצעה?**

- A) העבירו את שניהם לעיבוד batch, עם חזרה לקריאות סינכרוניות אם ה-batches לוקחים יותר מדי זמן.
- B) העבירו את שני תהליכי העבודה לעיבוד batch, עם polling של הסטטוס כדי לוודא שהעיבוד הסתיים.
- C) השתמשו בעיבוד batch רק לדוחות החוב הטכני; השאירו קריאות סינכרוניות לבדיקות ה-pre-merge. **[נכון]**
- D) השאירו קריאות סינכרוניות לשני תהליכי העבודה כדי להימנע מבעיות בסדר תוצאות ה-batch.

**למה C:** עיבוד ב-Message Batches API יכול להימשך עד 24 שעות בלי SLA על זמן תגובה. זה מקובל לדוחות חוב טכני שנוצרים בלילה, אבל לא מקובל לבדיקות pre-merge חוסמות שהמפתחים ממתינים להן. כך כל תהליך עבודה מותאם ל-API הנכון לפי דרישות זמן התגובה שלו.

---

## תרחיש: Code Generation with Claude Code

---

## שאלה 31 (תרחיש: Code Generation with Claude Code)

**מצב:** ביקשתם מ-Claude Code לממש פונקציה שממירה תגובות API לפורמט פנימי מנורמל. אחרי שתי איטרציות, מבנה הפלט עדיין לא תואם את הציפיות — חלק מהשדות מקוננים אחרת ו-timestamps מפורמטים לא נכון. תיארתם את הדרישות בפרוזה, אבל Claude מפרש אותן אחרת בכל פעם.

**איזו גישה הכי אפקטיבית לאיטרציה הבאה?**

- A) כתבו JSON schema שמתאר את מבנה הפלט הצפוי ובדקו את הפלט של Claude מולו אחרי כל איטרציה.
- B) ספקו 2–3 דוגמאות קלט-פלט קונקרטיות שמראות את ההמרה הצפויה לתגובות API מייצגות. **[נכון]**
- C) כתבו מחדש את הדרישות בדיוק טכני רב יותר, עם מיפוי שדות מדויק, כללי קינון ומחרוזות פורמט ל-timestamps.
- D) בקשו מ-Claude להסביר איך הוא מבין כרגע את הדרישות, כדי לזהות היכן הפרשנויות מתפצלות.

**למה B:** דוגמאות קלט-פלט קונקרטיות מסירות את העמימות הטבועה בתיאורים בפרוזה, כי הן מראות ל-Claude את תוצאות ההמרה המדויקות הצפויות. זה מטפל ישירות בשורש הבעיה — פרשנות שגויה של דרישות טקסטואליות — באמצעות דפוסים חד-משמעיים לקינון שדות ולפורמט timestamps.

---

## שאלה 32 (תרחיש: Code Generation with Claude Code)

**מצב:** אתם צריכים להוסיף את Slack כערוץ התראות חדש. ב-codebase הקיים יש דפוסים ברורים ומבוססים לערוצי email, SMS ו-push. אבל ה-API של Slack מציע גישות אינטגרציה שונות מהותית — incoming webhooks (פשוט, חד-כיווני), bot tokens (תומכים באישור מסירה ובשליטה תוכנתית), או Slack Apps (אירועים דו-כיווניים, דורש אישור של ה-workspace). המשימה שלכם אומרת "הוסיפו תמיכה ב-Slack" בלי לציין שיטת אינטגרציה ובלי לדרוש יכולות מתקדמות כמו מעקב מסירה.

**איך כדאי לגשת למשימה?**

- A) התחילו במצב ביצוע ישיר עם incoming webhooks, כדי להתאים לדפוס ההתראות החד-כיווני הקיים.
- B) עברו למצב תכנון כדי לבחון את אפשרויות האינטגרציה ואת ההשלכות הארכיטקטוניות, ואז הציגו המלצה לפני המימוש. **[נכון]**
- C) התחילו במצב ביצוע ישיר ובנו שלד של מחלקת ערוץ Slack לפי הדפוסים הקיימים, ודחו את ההחלטה על שיטת האינטגרציה.
- D) התחילו במצב ביצוע ישיר עם גישת bot token, כדי להבטיח שאישור מסירה יהיה אפשרי.

**למה B:** לאינטגרציה עם Slack יש כמה גישות תקפות עם השלכות ארכיטקטוניות שונות משמעותית, והדרישות עמומות. מצב תכנון מאפשר לשקול את ה-trade-offs בין webhooks, bot tokens ו-Slack Apps ולהסכים על גישה לפני המימוש.

---

## שאלה 33 (תרחיש: Code Generation with Claude Code)

**מצב:** קובץ ה-CLAUDE.md שלכם גדל ליותר מ-400 שורות, ומכיל תקני קוד, מוסכמות בדיקות, רשימת תיוג מפורטת ל-PR review, הוראות deploy ונהלי migration של מסד הנתונים. אתם רוצים ש-Claude תמיד יפעל לפי תקני הקוד ומוסכמות הבדיקות, אבל יחיל את ההנחיות ל-PR review, ל-deploy ול-migrations רק כשמבצעים את המשימות האלה.

**איזו גישת ארגון מחדש הכי אפקטיבית?**

- A) העבירו את כל ההנחיות לקבצי Skills נפרדים מאורגנים לפי סוג תהליך העבודה, והשאירו ב-CLAUDE.md רק תיאור קצר של הפרויקט.
- B) השאירו הכל ב-CLAUDE.md, אבל השתמשו בתחביר `@import` כדי לארגן לקבצים שמתוחזקים בנפרד לפי קטגוריה.
- C) פצלו את CLAUDE.md לקבצים תחת `.claude/rules/` עם תבניות glob קשורות לנתיבים, כך שכל כלל נטען רק לסוגי הקבצים הרלוונטיים.
- D) השאירו את התקנים האוניברסליים ב-CLAUDE.md וצרו Skills להנחיות ספציפיות לתהליכי עבודה (PR review, deploy, migrations) עם מילות טריגר. **[נכון]**

**למה D:** תוכן CLAUDE.md נטען בכל סשן, ולכן תקני הקוד ומוסכמות הבדיקות תמיד חלים, בעוד Skills מופעלים לפי דרישה כש-Claude מזהה מילות טריגר — אידיאלי להנחיות ספציפיות לתהליכי עבודה כמו PR review, deploy ו-migrations.

---

## שאלה 34 (תרחיש: Code Generation with Claude Code)

**מצב:** הוטל עליכם לארגן מחדש את האפליקציה המונוליתית של הצוות ל-microservices. זה כרוך בשינויים בעשרות קבצים ודורש החלטות לגבי גבולות שירותים ותלויות בין מודולים.

**איזו גישה כדאי לבחור?**

- A) עברו למצב תכנון כדי לחקור את ה-codebase, להבין תלויות ולעצב את גישת המימוש לפני ביצוע שינויים. **[נכון]**
- B) התחילו במצב ביצוע ישיר ועברו לתכנון רק אחרי שנתקלתם במורכבות בלתי צפויה במהלך המימוש.
- C) התחילו במצב ביצוע ישיר ובצעו שינויים הדרגתיים, ותנו למימוש לחשוף את גבולות השירותים הטבעיים.
- D) השתמשו בביצוע ישיר עם הוראות מפורטות מראש שמגדירות את המבנה של כל שירות.

**למה A:** מצב תכנון הוא האסטרטגיה הנכונה לארגון מחדש ארכיטקטוני מורכב כמו פיצול מונוליט: הוא מאפשר חקירה בטוחה והחלטות מושכלות על גבולות לפני שמתחייבים לשינויים שעלולים להיות יקרים בהרבה קבצים.

---

## שאלה 35 (תרחיש: Code Generation with Claude Code)

**מצב:** הצוות שלכם יצר skill בשם `/analyze-codebase` שמבצע ניתוח קוד מעמיק — סריקת תלויות, ספירות כיסוי בדיקות ומדדי איכות קוד. אחרי הרצת הפקודה, חברי הצוות מדווחים ש-Claude נעשה פחות responsive בסשן ומאבד את ההקשר של המשימה המקורית.

**איך הכי אפקטיבי לתקן את זה תוך שמירה על יכולות הניתוח המלאות?**

- A) הוסיפו `context: fork` ב-frontmatter של ה-skill כדי להריץ את הניתוח בהקשר subagent מבודד. **[נכון]**
- B) הוסיפו `model: haiku` ב-frontmatter כדי להשתמש במודל מהיר וזול יותר לניתוח.
- C) פצלו את ה-skill לשלושה skills קטנים יותר, שכל אחד מהם מפיק פחות פלט.
- D) הוסיפו ל-skill הוראות לדחוס את כל התוצאות לסיכום קצר לפני הצגתן.

**למה A:** `context: fork` מריץ את הניתוח בהקשר subagent מבודד, כך שהפלט הגדול לא מזהם את חלון ההקשר של הסשן הראשי ו-Claude לא מאבד את המשימה המקורית. זה שומר על יכולת הניתוח המלאה ובו בזמן משאיר את הסשן הראשי responsive.

---

## שאלה 36 (תרחיש: Code Generation with Claude Code)

**מצב:** הצוות שלכם משתמש ב-skill בשם `/commit` ב-`.claude/skills/commit/SKILL.md`. מפתח אחד רוצה להתאים אותו לתהליך העבודה האישי שלו (פורמט שונה להודעות commit, בדיקות נוספות) בלי להשפיע על חברי הצוות.

**מה אתם ממליצים?**

- A) צרו גרסה אישית תחת `~/.claude/skills/` עם שם אחר, למשל `/my-commit`.
- B) הוסיפו לוגיקה מותנית לפי שם המשתמש ב-frontmatter של ה-skill של הפרויקט.
- C) צרו גרסה אישית ב-`~/.claude/skills/commit/SKILL.md` עם אותו שם. **[נכון]**
- D) הגדירו `override: true` ב-frontmatter של ה-skill האישי כדי לתת לו עדיפות על פני גרסת הפרויקט.

**למה C:** הרזולוציה של skills תלויה במיקום: enterprise גובר על אישי, ואישי גובר על פרויקט. לכן skill אישי ב-`~/.claude/skills/commit/SKILL.md` מסתיר את `.claude/skills/commit/SKILL.md` של הצוות עבור המפתח הזה בלבד — שום דבר ב-repository לא משתנה, כך שחברי הצוות ממשיכים להריץ את גרסת הפרויקט ו-`/commit` מתנהג אותו דבר אצל כל השאר. A עובד מבחינה טכנית, אבל זו המלצה חלשה יותר: ה-`/commit` של הפרויקט נשאר פעיל לצד `/my-commit`, ושני skills עם שדות `description` כמעט זהים הופכים את הבחירה האוטומטית של Claude ב-skill ללא צפויה, וגם שוברים את הרגלי השימוש ואת תיעוד הצוות שאומרים להריץ `/commit`. B נכשל כי ל-frontmatter של skill אין מנגנון תנאים או שם משתמש, וזה גם היה מחייב לערוך את קובץ הפרויקט המשותף, מה שהתרחיש שולל. D נכשל כי אין שדה `override` — הקדימות נקבעת לפי המיקום, לא לפי הצהרה.

---

## שאלה 37 (תרחיש: Code Generation with Claude Code)

**מצב:** הצוות שלכם משתמש ב-Claude Code כבר חודשים. לאחרונה שלושה מפתחים מדווחים ש-Claude פועל לפי ההנחיה "תמיד לכלול טיפול מקיף בשגיאות", אבל מפתח רביעי שהצטרף זה עתה אומר ש-Claude לא פועל לפיה. כל הארבעה עובדים באותו repo ויש להם קוד מעודכן.

**מה הסיבה הסבירה ביותר ומה התיקון?**

- A) ההנחיה נמצאת בקבצי `~/.claude/CLAUDE.md` ברמת המשתמש של המפתחים המקוריים, ולא ב-`.claude/CLAUDE.md` של הפרויקט. העבירו את ההוראה לקובץ ברמת הפרויקט כדי שכל חברי הצוות יקבלו אותה. **[נכון]**
- B) ה-`~/.claude/CLAUDE.md` של המפתח החדש מכיל הוראות סותרות שגוברות על הגדרות הפרויקט; עליו למחוק את החלק הסותר.
- C) Claude Code לומד העדפות לכל משתמש לאורך זמן; המפתח החדש צריך לחזור על הדרישה עד ש-Claude "יזכור" אותה.
- D) Claude Code שומר את CLAUDE.md ב-cache אחרי הקריאה הראשונה; המפתחים המקוריים משתמשים בגרסאות מה-cache. כולם צריכים לנקות את ה-cache של Claude Code.

**למה A:** אם ההנחיה נוספה רק להגדרות ברמת המשתמש של המפתחים המקוריים ולא ל-`.claude/CLAUDE.md` ברמת הפרויקט, חברי צוות חדשים לא יקבלו אותה. העברתה להגדרות ברמת הפרויקט מבטיחה שכל חברי הצוות, הנוכחיים והעתידיים, יקבלו את ההנחיה אוטומטית.

---

## שאלה 38 (תרחיש: Code Generation with Claude Code)

**מצב:** גיליתם שהכללת 2–3 דוגמאות מימוש מלאות של endpoints כהקשר משפרת משמעותית את העקביות ביצירת API endpoints חדשים. אבל ההקשר הזה שימושי רק ביצירת endpoints חדשים — לא בדיבוג, ב-code review או בעבודה אחרת בתיקיית ה-API.

**איזו גישת הגדרה הכי אפקטיבית?**

- A) הוסיפו את דוגמאות ה-endpoints ותיעוד הדפוסים ל-CLAUDE.md של הפרויקט כדי שיהיו זמינים תמיד.
- B) הפנו ידנית לדוגמאות ה-endpoints בכל בקשת יצירה, על ידי העתקת הקוד לפרומפט.
- C) הגדירו כללים ספציפיים לנתיב ב-`.claude/rules/api/` שכוללים את דוגמאות ה-endpoints ומופעלים בעבודה בתיקיית ה-API.
- D) צרו skill שמפנה לדוגמאות ה-endpoints ומכיל הוראות לפעול לפי הדפוסים, ומופעל לפי דרישה באמצעות slash command. **[נכון]**

**למה D:** skill שמופעל לפי דרישה טוען את הקשר הדוגמאות רק ביצירת endpoints חדשים, ולא במשימות לא קשורות כמו דיבוג או review. כך ההקשר הראשי נשאר נקי, ואיכות היצירה נשמרת גבוהה כשצריך.

---

## שאלה 39 (תרחיש: Code Generation with Claude Code)

**מצב:** הצוות שלכם יצר skill בשם `/migration` שמייצר קבצי migration למסד הנתונים. הוא מקבל את שם ה-migration דרך `$ARGUMENTS`. ב-production אתם רואים שלוש בעיות: (1) מפתחים מריצים לעיתים קרובות את ה-skill בלי ארגומנטים, מה שיוצר קבצים עם שמות גרועים, (2) ה-skill משתמש לפעמים בפרטי schema של מסד הנתונים משיחות קודמות לא קשורות, ו-(3) מפתח הריץ בטעות ניקוי בדיקות הרסני כשל-skill הייתה גישה רחבה לכלים.

**איזו גישת הגדרה פותרת את שלוש הבעיות?**

- A) השתמשו בפרמטרים מיקומיים `$1` ו-`$2` במקום `$ARGUMENTS` כדי לאכוף קלטים ספציפיים, כללו הפניות מפורשות לקבצי schema בתחביר `@` לשליטה בהקשר, והוסיפו ל-frontmatter תיאור שמזהיר מפעולות הרסניות.
- B) הוסיפו `argument-hint` ב-frontmatter כדי לבקש את הפרמטרים הנדרשים, השתמשו ב-`context: fork` כדי לבודד את הביצוע, והגבילו את `allowed-tools` לפעולות כתיבת קבצים. **[נכון]**
- C) פצלו ל-skills `/migration-create` ו-`/migration-apply`, הוסיפו הוראות ולידציה שמבקשות את שם ה-migration אם הוא חסר, והשתמשו בהיקפי `allowed-tools` שונים לכל אחד.
- D) הוסיפו הוראות ולידציה ב-SKILL.md של ה-skill כדי לוודא ש-`$ARGUMENTS` הוא שם תקין, הוסיפו הנחיות להתעלם מהקשר שיחות קודמות, ופרטו פעולות אסורות שיש להימנע מהן.

**למה B:** הגישה הזו משתמשת בשלוש יכולות הגדרה נפרדות כדי לטפל בכל בעיה: `argument-hint` משפר את הזנת הארגומנטים ומצמצם ארגומנטים חסרים, `context: fork` מונע זליגת הקשר משיחות קודמות, ו-`allowed-tools` מגביל את ה-skill לפעולות כתיבת קבצים בטוחות ומונע פעולות הרסניות.

---

## שאלה 40 (תרחיש: Code Generation with Claude Code)

**מצב:** ב-codebase שלכם יש אזורים עם מוסכמות קוד שונות: קומפוננטות React משתמשות בסגנון פונקציונלי עם hooks, API handlers משתמשים ב-async/await עם טיפול שגיאות ספציפי, ומודלים של מסד הנתונים פועלים לפי repository pattern. קבצי הבדיקות מפוזרים ב-codebase ליד הקוד הנבדק (למשל `Button.test.tsx` ליד `Button.tsx`), ואתם רוצים שכל הבדיקות יפעלו לפי אותן מוסכמות בלי קשר למיקומן.

**מהי הדרך הנתמכת ביותר לוודא ש-Claude יחיל אוטומטית את המוסכמות הנכונות ביצירת קוד?**

- A) שימו את כל המוסכמות ב-CLAUDE.md בשורש תחת כותרות לכל אזור, וסמכו על Claude שיסיק איזה חלק רלוונטי.
- B) צרו skills ב-`.claude/skills/` לכל סוג קוד, עם המוסכמות בתוך כל SKILL.md.
- C) שימו קובץ CLAUDE.md נפרד בכל תת-תיקייה עם המוסכמות של אותו אזור.
- D) צרו קבצי כללים תחת `.claude/rules/` עם YAML frontmatter שמגדיר תבניות glob, כדי להחיל מוסכמות באופן מותנה לפי נתיבי קבצים. **[נכון]**

**למה D:** קבצי `.claude/rules/` עם YAML frontmatter ותבניות glob (למשל `**/*.test.tsx`, `src/api/**/*.ts`) מאפשרים החלה דטרמיניסטית של מוסכמות לפי נתיב, בלי קשר למבנה התיקיות. זו הגישה הנתמכת ביותר לדפוסים חוצי-codebase כמו קבצי בדיקות מפוזרים.

---

## שאלה 41 (תרחיש: Code Generation with Claude Code)

**מצב:** אתם רוצים ליצור slash command מותאם `/review` שמריץ את רשימת התיוג הסטנדרטית של הצוות ל-code review. הוא צריך להיות זמין לכל מפתח כשהוא עושה clone או מעדכן את ה-repository.

**איפה ליצור את קובץ הפקודה?**

- A) ב-`~/.claude/commands/` בתיקיית הבית של כל מפתח.
- B) ב-repository של הפרויקט תחת `.claude/commands/`. **[נכון]**
- C) ב-`.claude/config.json` כמערך של פקודות.
- D) ב-CLAUDE.md בשורש הפרויקט.

**למה B:** הצבת slash commands מותאמים תחת `.claude/commands/` בתוך ה-repository של הפרויקט מבטיחה שהם version-controlled וזמינים אוטומטית לכל מפתח שעושה clone או מעדכן את ה-repo. זה המיקום המיועד לפקודות מותאמות ברמת הפרויקט ב-Claude Code.

---

## שאלה 42 (תרחיש: Code Generation with Claude Code)

**מצב:** ה-CLAUDE.md של הצוות שלכם גדל מעבר ל-500 שורות ומערבב מוסכמות TypeScript, הנחיות בדיקות, דפוסי API ונהלי deploy. למפתחים קשה למצוא ולעדכן את החלקים הנכונים.

**באיזו גישה תומך Claude Code לארגון הוראות ברמת הפרויקט למודולים נושאיים ממוקדים?**

- A) הגדירו קובץ `.claude/config.yaml` שממפה תבניות קבצים לחלקים ספציפיים בתוך CLAUDE.md.
- B) צרו קבצי Markdown נפרדים ב-`.claude/rules/`, שכל אחד מהם מכסה נושא אחד (למשל `testing.md`, `api-conventions.md`). **[נכון]**
- C) פצלו את ההוראות לקבצי README.md בתת-תיקיות רלוונטיות, ש-Claude טוען אוטומטית כהוראות.
- D) צרו כמה קבצים בשם CLAUDE.md ברמות שונות של עץ התיקיות, שכל אחד מהם גובר על הוראות ההורה.

**למה B:** Claude Code תומך בתיקיית `.claude/rules/` שבה אפשר ליצור קבצי Markdown נפרדים להנחיות לפי נושא (למשל `testing.md`, `api-conventions.md`), מה שמאפשר לצוותים לארגן סטים גדולים של הוראות במודולים ממוקדים וקלים לתחזוקה.

---

## שאלה 43 (תרחיש: Code Generation with Claude Code)

**מצב:** יצרתם skill מותאם `/explore-alternatives` שהצוות שלכם משתמש בו כדי לעשות סיעור מוחות ולהעריך גישות מימוש לפני שבוחרים אחת. מפתחים מדווחים שאחרי הרצת ה-skill, התגובות הבאות של Claude מושפעות מדיון החלופות — לפעמים הוא מפנה לגישות שנדחו או שומר הקשר חקירה שמפריע למימוש בפועל.

**איך הכי אפקטיבי להגדיר את ה-skill הזה?**

- A) השתמשו בקידומת `!` ב-skill כדי להריץ את לוגיקת החקירה כתת-תהליך bash.
- B) הוסיפו `context: fork` ב-frontmatter של ה-skill. **[נכון]**
- C) פצלו לשני skills — `/explore-start` ו-`/explore-end` — כדי לסמן גבולות שבהם יש לזרוק את הקשר החקירה.
- D) צרו את ה-skill ב-`~/.claude/skills/` במקום ב-`.claude/skills/`.

**למה B:** `context: fork` מריץ את ה-skill בהקשר subagent מבודד, כך שדיוני החקירה לא מזהמים את היסטוריית השיחה הראשית. זה מונע מגישות שנדחו ומהקשר סיעור המוחות להשפיע על עבודת המימוש שאחר כך.

---

## שאלה 44 (תרחיש: Code Generation with Claude Code)

**מצב:** הצוות שלכם רוצה להוסיף שרת GitHub MCP לחיפוש PRs ולבדיקת סטטוס CI דרך Claude Code. לכל אחד משישת המפתחים יש GitHub access token אישי משלו. אתם רוצים כלים עקביים בכל הצוות בלי לבצע commit של credentials ל-version control.

**איזו גישת הגדרה הכי אפקטיבית?**

- A) כל מפתח יוסיף את השרת ב-user scope באמצעות `claude mcp add --scope user`.
- B) צרו wrapper לשרת MCP שקורא tokens מקובץ `.env` ומעביר קריאות ל-GitHub API כ-proxy, ואז הוסיפו את ה-wrapper ל-`.mcp.json` של הפרויקט.
- C) הוסיפו את השרת ל-`.mcp.json` של הפרויקט עם החלפת משתני סביבה (`${GITHUB_TOKEN}`) לאימות, ותעדו את משתנה הסביבה הנדרש ב-README של הפרויקט. **[נכון]**
- D) הגדירו את השרת ב-project scope עם token זמני (placeholder), ואמרו למפתחים לדרוס אותו בהגדרות המקומיות שלהם.

**למה C:** `.mcp.json` של הפרויקט עם החלפת משתני סביבה הוא הפתרון האידיומטי: הוא מספק מקור אמת יחיד ומנוהל ב-version control להגדרות MCP, ובו בזמן מאפשר לכל מפתח לספק credentials דרך משתני סביבה. תיעוד המשתנה מקל על קליטת מפתחים חדשים בלי לבצע commit של סודות.

---

## שאלה 45 (תרחיש: Code Generation with Claude Code)

**מצב:** אתם מוסיפים wrappers לטיפול בשגיאות סביב קריאות ל-API חיצוניים ב-codebase של 120 קבצים. לעבודה שלושה שלבים: (1) גילוי כל נקודות הקריאה והדפוסים, (2) עיצוב משותף של גישת הטיפול בשגיאות, ו-(3) מימוש עקבי של ה-wrappers. בשלב 1, Claude מפיק פלט גדול שמפרט מאות נקודות קריאה עם הקשר, וממלא במהירות את חלון ההקשר לפני שהגילוי מסתיים.

**איזו גישה הכי אפקטיבית להשלמת המשימה תוך שמירה על עקביות המימוש?**

- A) השתמשו ב-Explore subagent לשלב 1 כדי לבודד את פלט הגילוי המפורט ולהחזיר סיכום, ואז המשיכו את שלבים 2–3 בשיחה הראשית. **[נכון]**
- B) בצעו את כל השלבים בשיחה הראשית, והשתמשו מדי פעם ב-`/compact` כדי לצמצם את השימוש בהקשר תוך כדי מעבר על הקבצים.
- C) עברו ל-headless mode עם `--continue`, והעבירו סיכומי הקשר מפורשים בין קריאות ה-batch כדי לשמור על רציפות.
- D) הגדירו את דפוס הטיפול בשגיאות ב-CLAUDE.md, ואז עבדו על הקבצים ב-batches לאורך כמה סשנים, בהסתמך על קובץ הזיכרון המשותף לעקביות.

**למה A:** Explore subagent מבודד את פלט הגילוי המפורט בהקשר נפרד ומחזיר לשיחה הראשית רק סיכום תמציתי. זה שומר את חלון ההקשר הראשי לשלבי העיצוב המשותף והמימוש העקבי, שבהם להקשר השמור יש הכי הרבה ערך.

---

## תרחיש: Customer Support Agent

---

## שאלה 46 (תרחיש: Customer Support Agent)

**מצב:** במהלך הבדיקות אתם שמים לב שהסוכן קורא לעיתים קרובות ל-`get_customer` כשמשתמשים שואלים על סטטוס הזמנה, למרות ש-`lookup_order` היה מתאים יותר. מה כדאי לבדוק קודם כדי לטפל בבעיה?

**מה כדאי לבדוק קודם?**

- A) מימשו מסווג preprocessing שמזהה בקשות הקשורות בהזמנות ומנתב אותן ישירות ל-`lookup_order`.
- B) צמצמו את מספר הכלים הזמינים לסוכן כדי לפשט את הבחירה.
- C) הוסיפו ל-system prompt דוגמאות few-shot שמכסות את כל דפוסי בקשות ההזמנה האפשריים, כדי לשפר את בחירת הכלים.
- D) בדקו את תיאורי הכלים כדי לוודא שהם מבחינים בבירור בין המטרה של כל כלי. **[נכון]**

**למה D:** תיאורי הכלים הם הקלט העיקרי שהמודל משתמש בו כדי להחליט לאיזה כלי לקרוא. כשסוכן בוחר בעקביות בכלי הלא נכון, צעד האבחון הראשון הוא לוודא שתיאורי הכלים מפרידים בבירור בין המטרה וגבולות השימוש של כל כלי.

---

## שאלה 47 (תרחיש: Customer Support Agent)

**מצב:** הסוכן שלכם מטפל בבקשות עם בעיה אחת בדיוק של 94% (למשל "אני צריך החזר כספי על הזמנה #1234"). אבל כשלקוחות כוללים כמה בעיות בהודעה אחת (למשל "אני צריך החזר כספי על הזמנה #1234 ורוצה גם לעדכן את כתובת המשלוח של הזמנה #5678"), הדיוק בבחירת הכלים יורד ל-58%. הסוכן בדרך כלל פותר רק בעיה אחת או מערבב פרמטרים בין הבקשות. איזו גישה משפרת הכי אפקטיבית את האמינות בבקשות עם כמה בעיות?

**איזו גישה הכי אפקטיבית?**

- A) מימשו שכבת preprocessing שמשתמשת בקריאה נפרדת למודל כדי לפרק הודעות עם כמה בעיות לבקשות נפרדות, לטפל בכל אחת באופן עצמאי ולמזג את התוצאות.
- B) אחדו כלים קשורים לפחות כלים אוניברסליים.
- C) הוסיפו לפרומפט דוגמאות few-shot שמדגימות חשיבה נכונה וסדר כלים נכון לבקשות עם כמה בעיות. **[נכון]**
- D) מימשו ולידציה של תגובות שמזהה תשובות חלקיות ומפעילה אוטומטית את הסוכן מחדש כדי לפתור את הבעיות שפוספסו.

**למה C:** דוגמאות few-shot שמדגימות חשיבה נכונה וסדר כלים נכון לבקשות עם כמה בעיות הן האפקטיביות ביותר, כי הסוכן כבר מתפקד היטב בבעיות בודדות — מה שהוא צריך זה הכוונה לגבי הדפוס של פירוק וניתוב של כמה בעיות ושמירה על הפרדת הפרמטרים.

---

## שאלה 48 (תרחיש: Customer Support Agent)

**מצב:** לוגים מ-production מראים שבבקשות פשוטות כמו "החזר כספי על הזמנה #1234", הסוכן פותר את הבעיה ב-3–4 קריאות לכלים עם 91% הצלחה. אבל בבקשות מורכבות כמו "חויבתי פעמיים, ההנחה שלי לא הופעלה, ואני רוצה לבטל", הסוכן מבצע בממוצע 12+ קריאות לכלים עם הצלחה של 54% בלבד — לעיתים קרובות הוא חוקר את הבעיות אחת אחרי השנייה ושולף נתוני לקוח מיותרים לכל אחת. איזה שינוי משפר הכי אפקטיבית את הטיפול בבקשות מורכבות?

**איזה שינוי הכי אפקטיבי?**

- A) הוסיפו נקודות ביקורת מפורשות בין השלבים, שמחייבות את הסוכן לתעד התקדמות אחרי פתרון כל בעיה לפני המעבר לבאה.
- B) צמצמו את מספר הכלים על ידי איחוד `get_customer`, `lookup_order` והכלים הקשורים לחיוב לכלי יחיד `investigate_issue`.
- C) פרקו את הבקשה לבעיות נפרדות, ואז חקרו כל אחת במקביל עם הקשר לקוח משותף לפני סינתזה של פתרון סופי. **[נכון]**
- D) הוסיפו ל-system prompt דוגמאות few-shot שמדגימות רצפי קריאות כלים אידיאליים לתרחישי חיוב מורכבים שונים.

**למה C:** פירוק לבעיות נפרדות וחקירה מקבילית עם הקשר לקוח משותף פותרים את שתי הבעיות המרכזיות: הם מבטלים שליפת נתונים מיותרת באמצעות שימוש חוזר בהקשר המשותף בין הבעיות, ומצמצמים את סך לולאות קריאות הכלים באמצעות חקירה מקבילית לפני סינתזה של פתרון יחיד.

---

## שאלה 49 (תרחיש: Customer Support Agent)

**מצב:** הסוכן שלכם משיג 55% פתרון במגע ראשון, הרבה מתחת ליעד של 80%. הלוגים מראים שהוא מסלים מקרים פשוטים (החלפות סטנדרטיות של מוצרים פגומים עם הוכחה בתמונה), ובמקביל מנסה לטפל באופן אוטונומי במצבים מורכבים שדורשים חריגות ממדיניות. מהי הדרך האפקטיבית ביותר לשפר את הקליברציה של ההסלמה?

**מהי הדרך האפקטיבית ביותר לשפר את הקליברציה של ההסלמה?**

- A) דרשו מהסוכן לדרג את הביטחון שלו בסולם 1–10 לפני כל תגובה, ונתבו אוטומטית לבני אדם כשהביטחון יורד מתחת לסף.

- B) פרסו מודל מסווג נפרד שאומן על פניות היסטוריות, כדי לחזות אילו בקשות צריכות הסלמה לפני שהסוכן הראשי מתחיל לעבד אותן.
- C) הוסיפו ל-system prompt קריטריוני הסלמה מפורשים עם דוגמאות few-shot שמראות מתי להסלים ומתי לפתור באופן אוטונומי. **[נכון]**
- D) מימשו ניתוח sentiment כדי לקבוע את רמת התסכול של הלקוח, והסלימו אוטומטית מעבר לסף sentiment שלילי.

**למה C:** קריטריוני הסלמה מפורשים עם דוגמאות few-shot מטפלים ישירות בשורש הבעיה — גבולות החלטה לא ברורים בין מקרים פשוטים למורכבים. זו התערבות ראשונה מידתית ואפקטיבית ביותר, שמלמדת את הסוכן מתי להסלים ומתי לפתור באופן אוטונומי, בלי תשתית נוספת.

---

## שאלה 50 (תרחיש: Customer Support Agent)

**מצב:** אחרי קריאה ל-`get_customer` ול-`lookup_order`, לסוכן יש את כל נתוני המערכת הזמינים, אבל הוא עדיין מתמודד עם אי-ודאות. איזה מצב הוא הטריגר המוצדק ביותר לקריאה ל-`escalate_to_human`?

**איזה מצב הכי מצדיק הסלמה?**

- A) לקוח רוצה לבטל הזמנה שנשלחה אתמול ותגיע מחר. הסוכן צריך להסלים כי הלקוח עשוי לשנות את דעתו אחרי קבלת החבילה.
- B) לקוח טוען שלא קיבל הזמנה, אבל המעקב מראה שהיא נמסרה ונחתמה בכתובת שלו לפני שלושה ימים. הסוכן צריך להסלים כי הצגת ראיות סותרות עלולה לפגוע בקשר עם הלקוח.
- C) לקוח מבקש התאמת מחיר למתחרה. המדיניות שלכם מאפשרת התאמות מחיר לירידות מחיר באתר שלכם בתוך 14 ימים, אבל לא אומרת דבר על מחירי מתחרים. הסוכן צריך להסלים לצורך פרשנות מדיניות. **[נכון]**
- D) הודעת לקוח כוללת גם שאלת חיוב וגם החזרת מוצר. הסוכן צריך להסלים כדי שאדם יתאם את שתי הבעיות באינטראקציה אחת.

**למה C:** זה פער אמיתי במדיניות: כללי החברה מכסים ירידות מחיר באתר שלכם, אבל לא מתייחסים להתאמת מחיר למתחרים. אסור לסוכן להמציא מדיניות, והוא צריך להסלים לשיקול דעת אנושי לגבי האופן שבו יש לפרש או להרחיב את הכללים הקיימים.

---

## שאלה 51 (תרחיש: Customer Support Agent)

**מצב:** לוגים מ-production מראים שב-12% מהמקרים הסוכן מדלג על `get_customer` וקורא ישירות ל-`lookup_order` רק עם השם שהלקוח מסר, מה שלפעמים מוביל לזיהוי שגוי של חשבונות ולהחזרים שגויים. איזה שינוי מתקן את בעיית האמינות הזו בצורה הכי אפקטיבית?

**איזה שינוי הכי אפקטיבי?**

- A) הוסיפו דוגמאות few-shot שמראות שהסוכן תמיד קורא קודם ל-`get_customer`, גם כשלקוחות מוסרים פרטי הזמנה מיוזמתם.
- B) מימשו מסווג ניתוב שמנתח כל בקשה ומפעיל רק תת-קבוצה של כלים שמתאימה לסוג הבקשה.
- C) הוסיפו precondition תוכנתי שחוסם את `lookup_order` ו-`process_refund` עד ש-`get_customer` מחזיר מזהה לקוח מאומת. **[נכון]**
- D) חזקו את ה-system prompt עם הצהרה שאימות לקוח דרך `get_customer` הוא חובה לפני כל פעולה על הזמנות.

**למה C:** precondition תוכנתי נותן הבטחה דטרמיניסטית שהרצף הנדרש נשמר. זו הגישה הכי אפקטיבית כי היא מבטלת את האפשרות לדלג על האימות, בלי קשר להתנהגות ה-LLM.

---

## שאלה 52 (תרחיש: Customer Support Agent)

**מצב:** מדדי production מראים שבפתרון מחלוקות חיוב מורכבות או החזרות של כמה הזמנות, ציוני שביעות הרצון של הלקוחות נמוכים ב-15% לעומת מקרים פשוטים, גם כשהפתרון נכון מבחינה טכנית. ניתוח שורש הבעיה מראה שהסוכן מספק פתרונות מדויקים, אבל מסביר את הנימוקים בצורה לא עקבית: לפעמים משמיט פרטי מדיניות רלוונטיים, לפעמים חסרים מידע על לוחות זמנים או הצעדים הבאים. פערי ההקשר הספציפיים משתנים ממקרה למקרה. אתם רוצים לשפר את איכות הפתרונות בלי להוסיף פיקוח אנושי. איזו גישה הכי אפקטיבית?

**איזו גישה הכי אפקטיבית?**

- A) הוסיפו שלב ביקורת עצמית שבו הסוכן מעריך טיוטת תשובה מבחינת שלמות: מוודא שהיא פותרת את הבעיה של הלקוח, כוללת הקשר רלוונטי וצופה שאלות המשך. **[נכון]**
- B) הוסיפו שלב אישור שבו הסוכן שואל "האם זה פותר לגמרי את הבעיה שלך?" לפני הסגירה, כדי לאפשר ללקוחות לבקש מידע נוסף אם צריך.
- C) שדרגו את המודל מ-Haiku ל-Sonnet במקרים מורכבים, עם ניתוב לפי מדד מורכבות מוגדר.
- D) הוסיפו ל-system prompt דוגמאות few-shot שמראות הסברים מלאים לחמישה סוגים נפוצים של מקרים מורכבים, ומדגימות איך לכלול הקשר מדיניות, לוחות זמנים וצעדים הבאים.

**למה A:** שלב ביקורת עצמית (תבנית evaluator-optimizer) מטפל ישירות בחוסר העקביות בשלמות ההסברים, כי הוא מכריח את הסוכן להעריך את הטיוטה שלו מול קריטריונים קונקרטיים, כמו הקשר מדיניות, לוחות זמנים וצעדים הבאים, לפני שהוא מציג אותה. כך נתפסים פערים ספציפיים לכל מקרה בלי פיקוח אנושי.

---

## שאלה 53 (תרחיש: Customer Support Agent)

**מצב:** מדדי production מראים שהסוכן שלכם מבצע בממוצע 4+ לולאות API לכל פתרון. ניתוח מגלה ש-Claude מבקש לעתים קרובות את `get_customer` ואת `lookup_order` בתורות נפרדים ועוקבים, גם כששניהם נדרשים כבר מההתחלה. מה הדרך הכי אפקטיבית לצמצם את מספר הלולאות?

**מה הדרך הכי אפקטיבית לצמצם לולאות?**

- A) מימשו ביצוע ספקולטיבי שקורא אוטומטית, במקביל לכל כלי שהתבקש, לכלים שכנראה יידרשו, ומחזיר את כל התוצאות בלי קשר למה שהתבקש.
- B) הגדילו את `max_tokens` כדי לתת ל-Claude יותר מקום לתכנן ולאחד בקשות לכלים באופן טבעי.
- C) צרו כלים מורכבים כמו `get_customer_with_orders` שמאגדים צירופי חיפוש נפוצים לקריאה אחת.
- D) הנחו את Claude בפרומפט לאגד בקשות לכלים לתור אחד ולהחזיר את כל התוצאות יחד לפני קריאת ה-API הבאה. **[נכון]**

**למה D:** הנחיה ל-Claude לאגד בקשות לכלים קשורים לתור אחד מנצלת את היכולת המובנית שלו לבקש כמה כלים בבת אחת. זה מתקן ישירות את דפוס הקריאות העוקבות עם שינוי ארכיטקטוני מינימלי.

---

## שאלה 54 (תרחיש: Customer Support Agent)

**מצב:** לוגים מ-production מראים דפוס: לקוחות מתייחסים לסכומים ספציפיים (למשל "ההנחה של 15% שהזכרתי"), אבל הסוכן עונה עם ערכים שגויים. בדיקה מראה שהפרטים האלה הוזכרו לפני 20+ תורות ודוחסו לסיכומים מעורפלים כמו "נדון תמחור מבצע". איזה תיקון הכי אפקטיבי?

**איזה תיקון הכי אפקטיבי?**

- A) העלו את סף הסיכום מ-70% ל-85% כדי שלשיחות יהיה יותר מקום לפני שהסיכום מופעל.
- B) שמרו את היסטוריית השיחה המלאה באחסון חיצוני ומימשו שליפה כשהסוכן מזהה התייחסויות כמו "כמו שהזכרתי".
- C) חלצו עובדות עסקה (סכומים, תאריכים, מספרי הזמנה) לבלוק קבוע של "עובדות המקרה" שנכלל בכל פרומפט, מחוץ להיסטוריה המסוכמת. **[נכון]**
- D) שנו את פרומפט הסיכום כך שישמר במפורש, מילה במילה, את כל המספרים, האחוזים, התאריכים והציפיות שהלקוח הביע.

**למה C:** סיכום מאבד מטבעו פרטים מדויקים. חילוץ עובדות העסקה לבלוק מובנה של "עובדות המקרה" מחוץ להיסטוריה המסוכמת שומר על המידע הקריטי, כך שהוא זמין באופן אמין בכל פרומפט, לא משנה כמה תורות כבר סוכמו.

---

## שאלה 55 (תרחיש: Customer Support Agent)

**מצב:** הכלי `get_customer` שלכם מחזיר את כל ההתאמות בחיפוש לפי שם. כרגע, כשיש כמה תוצאות, Claude בוחר את הלקוח עם ההזמנה האחרונה, אבל נתוני production מראים שבהתאמות לא-חד-משמעיות זה בוחר בחשבון הלא נכון ב-15% מהמקרים. איך כדאי לטפל בזה?

**איך כדאי לטפל בזה?**

- A) מימשו מערכת ציוני ביטחון שפועלת באופן אוטונומי מעל ביטחון של 85% ומבקשת הבהרה מתחת לסף.
- B) הנחו את Claude לבקש מזהה נוסף (אימייל, טלפון או מספר הזמנה) כש-`get_customer` מחזיר כמה התאמות, לפני כל פעולה שקשורה ללקוח ספציפי. **[נכון]**
- C) שנו את `get_customer` כך שיחזיר רק את ההתאמה הסבירה ביותר לפי אלגוריתם דירוג, וכך תבוטל העמימות.
- D) הוסיפו לפרומפט דוגמאות few-shot שמדגימות חשיבה נכונה ורצף כלים נכון בהתאמות לא-חד-משמעיות.

**למה B:** לבקש מהמשתמש מזהה נוסף זו הדרך הכי אמינה לפתור עמימות, כי למשתמש יש ידיעה ודאית על הזהות שלו. תור שיחה אחד נוסף הוא מחיר קטן כדי לבטל שיעור שגיאה של 15% שנגרם מבחירת חשבון לא נכון.

---

## שאלה 56 (תרחיש: Customer Support Agent)

**מצב:** לוגים מ-production מראים דפוס עקבי: כשלקוחות כוללים בהודעה את המילה "account" (למשל "I want to check my account for an order I made yesterday"), הסוכן קורא קודם ל-`get_customer` ב-78% מהמקרים. כשלקוחות מנסחים בקשות דומות בלי "account" (למשל "I want to check an order I made yesterday"), הוא קורא קודם ל-`lookup_order` ב-93% מהמקרים. תיאורי הכלים ברורים וחד-משמעיים. מה שורש הבעיה הסביר ביותר לפער הזה?

**מה שורש הבעיה הסביר ביותר?**

- A) ה-system prompt מכיל הוראות רגישות למילות מפתח שמכוונות את ההתנהגות לפי מונחים כמו "account", ויוצרות דפוסי בחירת כלים לא מכוונים. **[נכון]**
- B) האימון הבסיסי של המודל יוצר אסוציאציות בין המונח "account" לפעולות שקשורות ללקוח, והן גוברות על תיאורי הכלים.
- C) המודל צריך יותר נתוני אימון על הודעות עם כמה מושגים, וצריך לעשות לו fine-tuning על דוגמאות שמכילות גם מונחי חשבון וגם מונחי הזמנה.
- D) תיאורי הכלים צריכים דוגמאות שליליות נוספות שמפרטות מתי לא להשתמש בכל כלי, כדי למנוע את הבלבול שנגרם ממילות המפתח.

**למה A:** הדפוס השיטתי שמונע ממילת מפתח (78% מול 93%) מעיד בבירור על לוגיקת ניתוב מפורשת ב-system prompt שמגיבה למילה "account" ומכוונת את הסוכן לכלים שקשורים ללקוח. מכיוון שתיאורי הכלים כבר ברורים, הפער מצביע על הוראות ברמת הפרומפט שיוצרות הכוונה התנהגותית לא מכוונת.

---

## שאלה 57 (תרחיש: Customer Support Agent)

**מצב:** לוגים מ-production מראים שהסוכן קורא לעתים קרובות ל-`get_customer` כשמשתמשים שואלים על הזמנות (למשל "check my order #12345") במקום לקרוא ל-`lookup_order`. לשני הכלים יש תיאורים מינימליים ("Gets customer information" / "Gets order details") והם מקבלים פורמטים של מזהים שנראים דומים. מה הצעד הראשון הכי אפקטיבי לשיפור האמינות של בחירת הכלים?

**מה הצעד הראשון הכי אפקטיבי?**

- A) מימשו שכבת ניתוב שמנתחת את קלט המשתמש לפני כל תור ובוחרת מראש את הכלי הנכון לפי מילות מפתח ודפוסי ID שזוהו.
- B) אחדו את שני הכלים לכלי אחד `lookup_entity` שמקבל כל מזהה ומחליט בפנים לאיזה backend לפנות.
- C) הוסיפו ל-system prompt דוגמאות few-shot שמדגימות דפוסי בחירת כלים נכונים, עם 5–8 דוגמאות שמנתבות שאילתות על הזמנות ל-`lookup_order`.
- D) הרחיבו את התיאור של כל כלי כך שיכלול פורמטי קלט, שאילתות לדוגמה, מקרי קצה וגבולות שמסבירים מתי להשתמש בו לעומת כלים דומים. **[נכון]**

**למה D:** הרחבת תיאורי הכלים עם פורמטי קלט, שאילתות לדוגמה, מקרי קצה וגבולות ברורים מתקנת ישירות את שורש הבעיה: תיאורים מינימליים שלא נותנים ל-LLM מספיק מידע כדי להבחין בין כלים דומים. זה צעד ראשון במאמץ נמוך ובהשפעה גבוהה, שמשפר את המנגנון העיקרי שבו ה-LLM משתמש לבחירת כלים.

---

## שאלה 58 (תרחיש: Customer Support Agent)

**מצב:** אתם מממשים את לולאת הסוכן עבור סוכן התמיכה שלכם. אחרי כל קריאה ל-Claude API צריך להחליט אם להמשיך בלולאה (להריץ את הכלים שהתבקשו ולקרוא שוב ל-Claude) או לעצור (להציג ללקוח את התשובה הסופית). מה קובע את ההחלטה הזו?

**מה קובע את ההחלטה הזו?**

- A) בדקו את השדה `stop_reason` בתגובה של Claude: המשיכו אם הוא `tool_use` ועצרו אם הוא `end_turn`. **[נכון]**
- B) נתחו את הטקסט של Claude וחפשו ביטויים כמו "I'm done" או "Can I help with anything else?", אותות בשפה טבעית מעידים על סיום המשימה.
- C) הגדירו מספר איטרציות מקסימלי (למשל 10 קריאות) ועצרו כשמגיעים אליו, בלי קשר לשאלה אם Claude מציין שנדרשת עוד עבודה.
- D) בדקו אם התגובה מכילה תוכן טקסט של ה-assistant: אם Claude יצר טקסט מסביר, הלולאה צריכה להסתיים.

**למה A:** `stop_reason` הוא האות המובנה והמפורש של Claude לשליטה בלולאה: `tool_use` מציין ש-Claude רוצה להריץ כלי ולקבל בחזרה תוצאות, ו-`end_turn` מציין ש-Claude סיים את התשובה שלו והלולאה צריכה להסתיים.

---

## שאלה 59 (תרחיש: Customer Support Agent)

**מצב:** לוגים מ-production מראים שהסוכן מפרש לא נכון פלטים מכלי ה-MCP שלכם: Unix timestamps מ-`get_customer`, תאריכי ISO 8601 מ-`lookup_order` וקודי סטטוס מספריים (1=pending, 2=shipped). חלק מהכלים הם שרתי MCP של צד שלישי שאי אפשר לשנות. איזו גישה לנרמול פורמט הנתונים הכי קלה לתחזוקה?

**איזו גישה הכי קלה לתחזוקה?**

- A) השתמשו ב-PostToolUse hook כדי ליירט את פלטי הכלים ולהחיל המרות פורמט לפני שהסוכן מעבד אותם. **[נכון]**
- B) שנו את הכלים שבשליטתכם כך שיחזירו פורמטים קריאים לבני אדם, וצרו wrappers לכלים של צד שלישי.
- C) צרו כלי `normalize_data` שהסוכן קורא לו אחרי כל שליפת נתונים כדי להמיר ערכים.
- D) הוסיפו ל-system prompt תיעוד מפורט של הפורמטים שמסביר את מוסכמות הנתונים של כל כלי.

**למה A:** PostToolUse hook נותן נקודה מרכזית ודטרמיניסטית ליירוט ונרמול של כל פלטי הכלים, כולל נתונים משרתי MCP של צד שלישי, לפני שהסוכן מעבד אותם. זה קל יותר לתחזוקה כי ההמרות נמצאות בקוד וחלות באופן אחיד, במקום להסתמך על הפרשנות של ה-LLM.

---

## שאלה 60 (תרחיש: Customer Support Agent)

**מצב:** לוגים מ-production מראים שהסוכן בוחר לפעמים ב-`get_customer` כש-`lookup_order` היה מתאים יותר, במיוחד בשאילתות לא-חד-משמעיות כמו "I need help with my recent purchase". החלטתם להוסיף ל-system prompt דוגמאות few-shot כדי לשפר את בחירת הכלים. איזו גישה מטפלת בבעיה בצורה הכי אפקטיבית?

**איזו גישה הכי אפקטיבית?**

- A) הוסיפו לתיאור של כל כלי הנחיות מפורשות של "use when" ו-"don't use when" שמכסות מקרים לא-חד-משמעיים.
- B) הוסיפו דוגמאות מקובצות לפי כלי: כל התרחישים של `get_customer` יחד, ואחר כך כל התרחישים של `lookup_order`.
- C) הוסיפו 4–6 דוגמאות שמכוונות לתרחישים לא-חד-משמעיים, כל אחת עם נימוק למה נבחר כלי אחד על פני חלופות סבירות. **[נכון]**
- D) הוסיפו 10–15 דוגמאות של בקשות ברורות וחד-משמעיות שמדגימות בחירת כלי נכונה בתרחישים טיפוסיים לכל כלי.

**למה C:** כיוון דוגמאות few-shot לתרחישים הלא-חד-משמעיים הספציפיים שבהם קורות השגיאות, עם נימוק מפורש למה כלי אחד עדיף על החלופות, מלמד את המודל את תהליך ההחלטה ההשוואתי שנדרש במקרי קצה. זה אפקטיבי יותר מדוגמאות כלליות או מכללים הצהרתיים.

---

## שאלה 61 (תרחיש: Conversational AI Architecture Patterns)

**מצב:** הכלי `remove_team_member` שלכם משתמש בפרמטר `dry_run: boolean` לתצוגה מקדימה של ההשפעות לפני הביצוע. ניטור ב-production מראה שהסוכן עוקף את שלב התצוגה המקדימה וקורא ישירות עם `dry_run=false`. אתם צריכים לוודא שלפני כל הסרה תהיה תצוגה מקדימה שהמשתמש מאשר במפורש.

**מה הגישה הכי אמינה?**

- A) הוסיפו ולידציה בצד השרת שמתירה `dry_run=false` רק אם הייתה קריאה עם `dry_run=true` ועם פרמטרים זהים ב-60 השניות האחרונות.
- B) סמנו את הכלי כדורש אישור והגדירו את שכבת התזמור כך שתבקש מהמשתמש אישור לפני העברת כל קריאה לכלים מסומנים.
- C) הוסיפו לתיאור הכלי הוראות מפורטות ודוגמאות few-shot שמחייבות את הסוכן לקרוא תמיד קודם עם `dry_run=true` ולחכות לאישור המשתמש לפני שהוא קורא שוב.
- D) החליפו בשני כלים: `preview_remove_member` מחזיר את פרטי ההשפעה ו-token אישור חד-פעמי; `execute_remove_member` דורש את ה-token הזה, וכך הביצוע קשור לתצוגה המקדימה. **[נכון]**

**למה D:** גישת שני הכלים עם קשירת token הופכת ביצוע בלי תצוגה מקדימה קודמת לבלתי אפשרי מבחינה ארכיטקטונית: כלי הביצוע ממש דורש token שרק כלי התצוגה המקדימה יכול ליצור. זו הגישה היחידה שאוכפת את האילוץ ברמת הקוד, במקום להסתמך על כך שה-LLM יציית להוראות (C), על היוריסטיקות תזמון (A) או על תשתית תזמור (B).

---

## שאלה 62 (תרחיש: Conversational AI Architecture Patterns)

**מצב:** ניטור ב-production מראה שהכלי `search_catalog` שלכם נכשל ב-12% מהמקרים: 8% הם timeouts של רשת שמצליחים בניסיון חוזר, ו-4% הם שגיאות תחביר בשאילתה שלעולם לא מצליחות, לא משנה כמה ניסיונות חוזרים יהיו. כרגע שני סוגי השגיאות מוחזרים באופן זהה, מה שגורם לניסיונות חוזרים מבוזבזים.

**איך כדאי לשנות את טיפול השגיאות של הכלי?**

- A) הוסיפו ל-system prompt דוגמאות few-shot שמדגימות איך להבחין בין שגיאות רשת לשגיאות תחביר.
- B) החילו לוגיקת ניסיון חוזר עם exponential backoff על כל השגיאות באופן אחיד.
- C) מימשו בתוך הכלי ניסיון חוזר אוטומטי עם backoff ל-timeouts של רשת; החזירו שגיאות תחביר מיד עם פרטי ולידציה של הפרמטרים. **[נכון]**
- D) החזירו את כל השגיאות עם דגל בוליאני `retryable` ופרטי סוג השגיאה.

**למה C:** טיפול בניסיונות חוזרים ברמת הכלי עבור שגיאות חולפות הוא גבול ההפשטה הנכון: לכלי יש ידיעה ודאית על סוג השגיאה, והוא יכול לממש לוגיקת ניסיון חוזר דטרמיניסטית בלי להסתמך על כך שהסוכן יפרש דגל (D) או יציית להוראות ברמת הפרומפט (A). backoff אחיד (B) מבזבז זמן על שגיאות תחביר שלעולם לא יצליחו.

---

## שאלה 63 (תרחיש: Conversational AI Architecture Patterns)

**מצב:** לאורך כמה תורות של דיון על אסטרטגיית השקעות, משתמש אמר "I have a very low risk tolerance" ומאוחר יותר "I want to maximize my returns." עכשיו הוא שואל: "What should I invest in?"

**איזו גישה מבטיחה בצורה הטובה ביותר שההמלצה תתאים לעדיפות האמיתית של המשתמש?**

- A) הציפו את הסתירה ובקשו מהמשתמש להבהיר מה חשוב לו יותר. **[נכון]**
- B) תנו המלצות נפרדות לשני התרחישים.
- C) המשיכו לפי ההעדפה שנאמרה אחרונה.
- D) המליצו על תיק מאוזן בלי להתייחס לסתירה.

**למה A:** כשהעדפות המשתמש סותרות זו את זו ישירות, הצפת הסתירה ובקשת הבהרה היא הדרך היחידה להבטיח שההמלצה תתאים לכוונה האמיתית של המשתמש. כל גישה אחרת כרוכה בהנחה שעלולה להיות שגויה: מקסום תשואות וסבילות נמוכה לסיכון הן מטרות שאינן מתיישבות מיסודן, והן דורשות החלטה של אדם.

---

## שאלה 64 (תרחיש: Conversational AI Architecture Patterns)

**מצב:** משתמשים מחדדים העדפות לפלייליסט לאורך כמה תורות בשיחה. שתי הודעות אחרי שמשתמש אמר "I love jazz", Claude שואל "What genres do you enjoy?"

**מה הסיבה הסבירה ביותר?**

- A) Claude דורש חיבור למסד נתונים וקטורי כדי לשמור זיכרון שיחה.
- B) חלון ההקשר של המודל חרג מהמגבלה.
- C) ה-Claude API דורש פרמטר `session_id`.
- D) האפליקציה שלכם לא כוללת את ההודעות הקודמות במערך `messages`. **[נכון]**

**למה D:** ל-Claude אין זיכרון בצד השרת: כל קריאת API היא stateless. בלי לכלול את היסטוריית השיחה המלאה במערך `messages` של כל בקשה, ל-Claude אין שום ידיעה על תורות קודמים. מסדי נתונים וקטוריים (A) ו-`session_id` (C) אינם חלק מהארכיטקטורה של Claude; חריגה מחלון ההקשר (B) בלתי אפשרית בחילופי דברים של שתי הודעות.

---

## שאלה 65 (תרחיש: Conversational AI Architecture Patterns)

**מצב:** אחרי סשן בישול של 40 דקות, השיחה מגיעה ל-78,000 טוקנים. ההיסטוריה כוללת אלרגיות, שינוי כמויות במתכונים, מונחי בישול שהובהרו ודיון כללי. צריך לצמצם טוקנים ולשמור על המידע החשוב.

**איזו גישה מאזנת הכי טוב בין שימור מידע לצמצום טוקנים?**

- A) סכמו את כל היסטוריית השיחה.
- B) שמרו רק את 20,000 הטוקנים האחרונים.
- C) חלצו נתונים מובנים קריטיים (אלרגיות, כמויות, העדפות), סכמו את הדיון הכללי ושמרו את חילופי הדברים האחרונים מילה במילה. **[נכון]**
- D) שמרו את השיחה המלאה באחסון חיצוני ושלפו חלקים רלוונטיים באמצעות חיפוש סמנטי.

**למה C:** הגישה ההיברידית שומרת על המידע בעל הערך הגבוה ביותר בעלות הנמוכה ביותר. עובדות קריטיות כמו אלרגיות וכמויות במתכון מחולצות לבלוק מובנה וקומפקטי (וכך נמנע אובדן הדיוק שקורה בסיכום), הדיון הכללי מסוכם, וחילופי הדברים האחרונים נשמרים מילה במילה כדי לשמור על רצף השיחה. אפשרויות A ו-B מסכנות אובדן של מידע תזונתי קריטי; D הוא over-engineering ארכיטקטוני לסשן בישול אחד.

---

## שאלה 66 (תרחיש: Conversational AI Architecture Patterns)

**מצב:** משתמשים מדווחים שבשיחות ארוכות העוזר מאבד את המעקב אחרי נושאים והעדפות מוקדמים. המימוש הנוכחי שלכם שומר רק את 25 זוגות ההודעות האחרונים.

**מה הפתרון הכי אפקטיבי?**

- A) גישה היברידית: סכמו הודעות ישנות ושמרו את האחרונות מילה במילה. **[נכון]**
- B) חיפוש דמיון וקטורי על כל היסטוריית השיחה.
- C) הגדילו את החלון ל-50 זוגות הודעות.
- D) סכמו בכל תור את ההודעות שנזרקו והוסיפו את הסיכום המצטבר בהתחלה.

**למה A:** הגישה ההיברידית מטפלת בשני הממדים של הבעיה: שמירת ההקשר האחרון במדויק (קריטי לרצף השיחה) לצד ייצוג דחוס של העדפות מוקדמות (מונע אובדן מוחלט כשזוגות נזרקים). הגדלת החלון (C) רק דוחה את אותה בעיה. חיפוש וקטורי (B) עלול לפספס הקשר חשוב שאינו דומה סמנטית לשאילתה הנוכחית. סיכום מלא בכל תור (D) מוסיף תקורה וצובר שגיאות סיכום.

---

## שאלה 67 (תרחיש: Conversational AI Architecture Patterns)

**מצב:** משתמשים מדווחים שה-latency עולה והעלויות גדלות כשהשיחות עוברות 50 תורות.

**מה הסיבה העיקרית?**

- A) כל היסטוריית השיחה נכללת בכל בקשת API. **[נכון]**
- B) המודל מייצר תשובות ארוכות יותר ויותר.
- C) פעולות מסד הנתונים מאטות ככל שההיסטוריה גדלה.
- D) המודל בונה פרופיל משתמש פנימי שדורש יותר עיבוד.

**למה A:** ה-API של Claude הוא stateless לחלוטין: כל בקשה חייבת לכלול את היסטוריית השיחה המלאה במערך `messages`. ככל שהשיחות גדלות, כל בקשה נושאת יותר טוקנים, וזה מגדיל ישירות גם את ה-latency של העיבוד וגם את העלות. המודל לא שומר שום מצב פנימי בין קריאות (D שגוי), ואורך התשובה לא קשור מטבעו לאורך השיחה (B).

---

## שאלה 68 (תרחיש: Conversational AI Architecture Patterns)

**מצב:** אחרי שלושה חודשים של סשנים שבועיים, היסטוריית השיחה גדלה ל-85,000 טוקנים. כשמשתמש שואל "What did we conclude about the theme of isolation?", העוזר נותן תשובות כלליות במקום להתייחס לדיונים קודמים.

**מה הגישה הכי אפקטיבית?**

- A) קיטוע בחלון מתגלגל.
- B) סיכום מדורג שלוכד מסקנות מפתח.
- C) embeddings סמנטיים עם שליפה של חילופי דברים רלוונטיים. **[נכון]**
- D) הוסיפו תגיות XML מובנות שמסמנות את מסקנות הדיונים.

**למה C:** חיפוש סמנטי על היסטוריית השיחה הוא הגישה היחידה שמתרחבת לשלושה חודשים של דיונים ועדיין יכולה לשלוף לפי דרישה חילופי דברים ספציפיים ורלוונטיים. חלון מתגלגל (A) יזרוק את רוב ההיסטוריה. סיכום מדורג (B) דוחס דיונים להפשטות שמאבדות בדיוק את המסקנות הספציפיות שהמשתמשים שואלים עליהן. תגיות XML (D) דורשות לבנות מחדש את כל התוכן הקודם ולא פותרות את בעיית השליפה בהיקף הזה.

---

## שאלה 69 (תרחיש: Conversational AI Architecture Patterns)

**מצב:** בבדיקות QA, Claude מציית להנחיות ה-system prompt ב-10–15 התורות הראשונים, אבל התשובות המאוחרות יותר סוטות. השיחה עדיין בתוך מגבלות הטוקנים.

**מה הפתרון הטוב ביותר?**

- A) העבירו את ההנחיות ההתנהגותיות להודעת המשתמש הראשונה.
- B) התחילו שיחה חדשה אחרי 20 תורות.
- C) הכניסו בנקודות מעבר בשיחה הודעות בתפקיד user שמחזקות את ההנחיות. **[נכון]**
- D) השתמשו בולידציה אחרי התשובה כדי לייצר מחדש תשובות שלא עומדות בהנחיות.

**למה C:** הזרקה תקופתית של תזכורות התנהגותיות נלחמת ישירות בסחיפה מההוראות, כי היא מבססת מחדש את האילוצים במרווחים קבועים בזמן שהיסטוריית השיחה מצטברת. העברת ההנחיות להודעת המשתמש הראשונה (A) מחלישה את הסמכות שלהן. התחלת שיחה חדשה (B) הורסת את ההקשר. ולידציה אחרי התשובה (D) מתקנת ולא מונעת, ומוסיפה latency משמעותי.

---

## שאלה 70 (תרחיש: Conversational AI Architecture Patterns)

**מצב:** למורה ה-AI שלכם יש system prompt של 2,800 טוקנים שמגדיר מתודולוגיית הוראה וכללי התאמה. אחרי 12 תורות העוזר מתחיל להתעלם מרמות הבקיאות.

**מה התיקון הכי אפקטיבי?**

- A) הזריקו תזכורות כל 4–5 תורות.
- B) החליפו כללים מילוליים ארוכים בדוגמאות few-shot שמדגימות התאמה לרמת הבקיאות. **[נכון]**
- C) מקמו את הכללים הקריטיים בסוף ה-system prompt.
- D) העריכו את התשובות וייצרו אותן מחדש אם רמת הקושי לא מתאימה.

**למה B:** system prompt של 2,800 טוקנים עם כללים הצהרתיים פגיע לסחיפה, כי כללים מופשטים דורשים מהמודל לחשוב עליהם בכל תור. החלפת כללים מילוליים ארוכים בדוגמאות few-shot קונקרטיות שמדגימות התאמה נכונה לרמת הבקיאות נותנת למודל דפוסי התנהגות ברורים להתאים אליהם, ואלה נשמרים בצורה אמינה יותר לאורך תורות רבים מאשר הוראות מופשטות. הזרקת תזכורות (A) עוזרת אבל מטפלת בסימפטומים; מיקום בסוף (C) עוזר בהתחלה אבל לא מול סחיפה ברמת התור; יצירה מחדש (D) יקרה ומתקנת בדיעבד.

---

## שאלה 71 (תרחיש: Conversational AI Architecture Patterns)

**מצב:** העוזר שלכם צריך לשמור על טון נלהב, להסביר את הנימוקים שלו ולשאול שאלות הבהרה. איפה צריך להגדיר את ההנחיות ההתנהגותיות האלה?

**איפה צריך להגדיר את ההנחיות ההתנהגותיות האלה?**

- A) בתחילת כל הודעת משתמש.
- B) ב-system prompt. **[נכון]**
- C) בהודעת ה-assistant הראשונה.
- D) במשתני סביבה.

**למה B:** ה-system prompt מיועד בדיוק לאילוצים ולהנחיות התנהגותיות קבועים שחלים לאורך כל השיחה. הוספה בתחילת כל הודעת משתמש (A) היא תקורה מיותרת. הודעת ה-assistant הראשונה (C) לא אמינה, כי המודל יכול לסטות מהצהרות קודמות שלו. למשתני סביבה (D) אין שום השפעה על התנהגות המודל.

---

## שאלה 72 (תרחיש: Conversational AI Architecture Patterns)

**מצב:** משתמשים מדווחים על פתיחות תשובה חוזרות כמו "Certainly!" ו-"I'd be happy to help!"

**מה הגישה הכי אפקטיבית?**

- A) הוסיפו הודעת assistant חלקית עם פתיחה ישירה של התשובה. **[נכון]**
- B) הורידו את הגדרת ה-temperature.
- C) עבדו את התשובות בדיעבד כדי להסיר את הברכות.
- D) הוסיפו ל-system prompt הוראות להימנע מהביטויים האלה.

**למה A:** מילוי מראש (prefill) של תשובת ה-assistant עם תחילת תשובה ישירה מונע את דפוסי הברכה ברמת היצירה: המודל ממשיך מה-prefill במקום לייצר ביטויי פתיחה חדשים. הוראות ב-system prompt (D) יכולות לעזור, אבל הן פחות אמינות כי המודל עדיין עלול לייצר וריאציות. עיבוד בדיעבד (C) הוא מעקף שביר. temperature (B) שולט באקראיות, לא בדפוסי ביטויים ספציפיים.

---

## שאלה 73 (תרחיש: Conversational AI Architecture Patterns)

**מצב:** webhook מודיע למערכת שלכם שהחבילה של משתמש נשלחה, בזמן שהמשתמש באמצע שיחה פעילה. אתם רוצים שהעוזר ישלב את המידע הזה באופן טבעי בתשובה הבאה.

**מה הגישה הטובה ביותר?**

- A) הוסיפו את סטטוס המשלוח ל-system prompt.
- B) שלחו מיד הודעת משתמש סינתטית.
- C) הכריחו את העוזר לקרוא לכלי סטטוס בכל תור.
- D) צרפו את עדכון הסטטוס כקידומת להודעת המשתמש הבאה. **[נכון]**

**למה D:** הוספת עדכון הסטטוס כקידומת להודעת המשתמש הבאה מזריקה הקשר בזמן אמת בגבול טבעי של השיחה, בלי לשבש את הזרימה. שינוי ה-system prompt (A) מחייב לבנות מחדש את הסשן או מסורבל מבחינה ארכיטקטונית. הודעת משתמש סינתטית (B) עלולה לשבור את הזרימה הטבעית של הדיאלוג ולבלבל לגבי מקור ההודעה. כפיית קריאה לכלי בכל תור (C) היא בזבוז כשאירועים נדירים.

---

## שאלה 74 (תרחיש: Conversational AI Architecture Patterns)

**מצב:** משתמשים שולחים לעתים קרובות בקשות כמו "Book a venue for the party." העוזר שואל 4+ שאלות הבהרה, מה שגורם לנטישה של 35%.

**איזו גישה משפרת הכי טוב את האיזון?**

- A) המשיכו עם ברירות מחדל נסתרות.
- B) שאלו את כל שאלות ההבהרה בהודעה מורכבת אחת.
- C) הציגו את ההנחות במפורש והמשיכו, תוך הזמנה לתיקונים. **[נכון]**
- D) השתמשו בטופס קליטה מובנה.

**למה C:** הצגת ההנחות במפורש והמשך העבודה נותנים למשתמש תשובה מיידית ושימושית, ועדיין משאירים לו את היכולת לתקן הנחות שגויות. ברירות מחדל נסתרות (A) משאירות את המשתמש בלי לדעת מה הונח. רשימת שאלות מורכבת (B) עדיין דורשת מהמשתמש מאמץ מראש. טופס מובנה (D) מוסיף חיכוך במקום להפחית אותו, בניגוד למטרה של צמצום הנטישה.

---

## שאלה 75 (תרחיש: Conversational AI Architecture Patterns)

**מצב:** העוזר שלכם משתמש ב-system prompt עם פרסונה של קבלן. בתורות הראשונים הוא מציית לכללים, אבל עד תור 7 הוא נותן עצות כלליות. אורך השיחה הוא רק 2,500 טוקנים.

**מה הסיבה הסבירה ביותר?**

- A) system prompts מבססים רק את ההתנהגות ההתחלתית.
- B) הקשב של המודל נחלש ככל שהתורות מצטברים.
- C) תשובות ה-assistant המצטברות מדללות את ההשפעה של ה-system prompt. **[נכון]**
- D) ה-system prompt נשלח רק פעם אחת.

**למה C:** ככל שתשובות ה-assistant מצטברות בהיסטוריית השיחה, החלק של הטקסט שמשקף את האילוצים ההתנהגותיים של ה-system prompt קטן ביחס לגוף ההולך וגדל של תוכן שה-assistant ייצר. המודל מתאים את עצמו יותר ויותר לפלטים הקודמים שלו ופחות ל-system prompt, וזה מעצים את הסחיפה גם באורכי טוקנים קצרים. ה-system prompt נכלל בכל קריאת API (D שגוי כהסבר עצמאי), ופגיעה בקשב של המודל (B) לא מתרחשת ב-2,500 טוקנים.

---

## שאלה 76 (תרחיש: Conversational AI Architecture Patterns)

**מצב:** משתמשים שולחים בקשות מעורפלות כמו "Can you help with the report?" העוזר מגיב בכמה שאלות (איזה דוח? איזו עזרה? מה הדדליין?), מה שגורם לנטישה של 40%.

**מה הפתרון הטוב ביותר?**

- A) הניחו הנחות סבירות, הציגו אותן במפורש והציעו להתאים. **[נכון]**
- B) סווגו את רמת העמימות בעזרת מודל קטן יותר לפני התשובה.
- C) השתמשו בפרשנויות מוגדרות מראש בלי להציג את ההנחות.
- D) הגבילו את העוזר לשאלת הבהרה אחת בכל תור.

**למה A:** המשך העבודה עם הנחות סבירות שמוצגות במפורש מבטל לגמרי את הלוך-ושוב, ועדיין משאיר את המשתמש מעודכן ובשליטה. פרשנויות שקטות מוגדרות מראש (C) משאירות את המשתמשים מבולבלים כשהתשובה לא תואמת את כוונתם. מגבלה של שאלה אחת (D) עדיין דורשת כמה תורות של הלוך-ושוב. מודל סיווג קטן יותר (B) מוסיף latency ומורכבות תשתיתית בלי לפתור את בעיית חוויית המשתמש המרכזית.

---

# תרגילים מעשיים

## תרגיל 1: סוכן רב-כלים עם לוגיקת הסלמה

**מטרה:** לתכנן לולאת סוכן עם אינטגרציית כלים, טיפול שגיאות מובנה והסלמה.

**שלבים:**
1. הגדירו 3–4 כלי MCP עם תיאורים מפורטים (כללו שני כלים דומים לבחינת בחירת כלי)
2. מימשו לולאת סוכן הבודקת `stop_reason` (`"tool_use"` / `"end_turn"`)
3. הוסיפו תגובות שגיאה מובנות: `errorCategory`, `isRetryable`, תיאור
4. מימשו hook ליירוט שחוסם פעולות מעל סף ומנתב להסלמה
5. בדקו עם בקשות רב-היבטיות

**דומיינים:** 1 (ארכיטקטורת סוכן), 2 (כלים ו-MCP), 5 (הקשר ואמינות)

---

## תרגיל 2: הגדרת Claude Code לפיתוח צוותי

**מטרה:** להגדיר CLAUDE.md, פקודות מותאמות אישית, כללי path ספציפיים ושרתי MCP.

**שלבים:**
1. צרו CLAUDE.md ברמת פרויקט עם סטנדרטי universal
2. צרו קבצי `.claude/rules/` עם YAML frontmatter לאזורי קוד שונים (`paths: ["src/api/**/*"]`, `paths: ["**/*.test.*"]`)
3. צרו skill פרויקט תחת `.claude/skills/` עם `context: fork` ו-`allowed-tools`
4. הגדירו שרת MCP ב-`.mcp.json` עם משתני סביבה + override אישי ב-`~/.claude.json`
5. בדקו מצב תכנון לעומת ביצוע ישיר במשימות בעלות מורכבות שונה

**דומיינים:** 3 (הגדרות Claude Code), 2 (כלים ו-MCP)

---

## תרגיל 3: Pipeline לחילוץ נתונים מובנים

**מטרה:** JSON schemas, `tool_use` לפלט מובנה, לולאות validation/retry, עיבוד batch.

**שלבים:**
1. הגדירו כלי חילוץ עם JSON schema (שדות required/optional, enums עם "other", שדות nullable)
2. בנו לולאת validation: בשגיאה, retry עם המסמך, חילוץ שגוי ושגיאת validation ספציפית
3. הוסיפו דוגמאות few-shot למסמכים עם מבנים שונים
4. השתמשו בעיבוד batch דרך Message Batches API: 100 מסמכים, טיפול בכשלים דרך `custom_id`
5. ניתוב לאדם: ציוני ביטחון ברמת שדה, ניתוח לפי סוג מסמך

**דומיינים:** 4 (הנדסת פרומפט), 5 (הקשר ואמינות)

---

## תרגיל 4: עיצוב ו-debugging של pipeline מחקרי רב-סוכני

**מטרה:** אורקסטרציית תת-סוכנים, העברת הקשר, הפצת שגיאות, סינתזה עם מעקב מקורות.

**שלבים:**
1. מתאם עם 2+ תת-סוכנים (`allowedTools` כולל `"Task"`, הקשר מועבר מפורשות בפרומפטים)
2. הריצו תת-סוכנים במקביל דרך מספר קריאות `Task` בתגובה אחת
3. דרשו פלט תת-סוכן מובנה: טענה, ציטוט, URL מקור, תאריך פרסום
4. דמו timeout של תת-סוכן: החזירו הקשר שגיאה מובנה למתאם והמשיכו עם תוצאות חלקיות
5. בדקו עם נתונים סותרים: שמרו את שני הערכים עם attribution; הפרידו ממצאים מאומתים ממוכרזים

**דומיינים:** 1 (ארכיטקטורת סוכן), 2 (כלים ו-MCP), 5 (הקשר ואמינות)

---

# נספח: טכנולוגיות ומושגים

| טכנולוגיה | היבטי מפתח |
|---|---|
| **Claude Agent SDK** | AgentDefinition, agent loops, `stop_reason`, hooks (PostToolUse), יצירת תת-סוכנים דרך Task, `allowedTools` |
| **Model Context Protocol (MCP)** | שרתי MCP, tools, resources, `isError`, תיאורי כלים, `.mcp.json`, משתני סביבה |
| **Claude Code** | היררכיית CLAUDE.md, `.claude/rules/` עם תבניות glob, `.claude/commands/`, `.claude/skills/` עם SKILL.md, מצב תכנון, `/compact`, `--resume`, `fork_session` |
| **Claude Code CLI** | `-p` / `--print` למצב לא-אינטראקטיבי, `--output-format json`, `--json-schema` |
| **Claude API** | `tool_use` עם JSON schemas, `tool_choice` ("auto"/"any"/forced), `stop_reason`, `max_tokens`, system prompts |
| **Message Batches API** | 50% חיסכון, חלון של עד 24 שעות, `custom_id`, אין multi-turn tool calling |
| **JSON Schema** | Required לעומת optional, שדות nullable, סוגי enum, "other" + פירוט, מצב strict |
| **Pydantic** | אימות סכמה, שגיאות סמנטיות, לולאות validation/retry |
| **כלים מובנים** | Read, Write, Edit, Bash, Grep, Glob — מטרה וקריטריוני בחירה |
| **Few-shot prompting** | דוגמאות ממוקדות למצבים דו-משמעיים, הכללה לדפוסים חדשים |
| **Prompt chaining** | פירוק סדרתי ל-passes ממוקדים |
| **חלון הקשר** | תקציבי טוקנים, סיכום פרוגרסיבי, "lost in the middle", קבצי scratchpad |
| **ניהול סשנים** | Resume, `fork_session`, סשנים בעלי שם, בידוד הקשר |
| **קליברציית ביטחון** | ניקוד ברמת שדה, קליברציה על סטים מתויגים, stratified sampling |

---

# נושאים מחוץ להיקף

הנושאים הסמוכים הבאים **לא** יהיו במבחן:

- Fine-tuning של מודלי Claude או אימון מודלים מותאמים
- אימות Claude API, חיוב או ניהול חשבון
- מימוש מפורט בשפות תכנות או frameworks ספציפיים (מעבר למה שדרוש להגדרת tool/schema)
- פריסה או אירוח של שרתי MCP (תשתית, רשת, container orchestration)
- ארכיטקטורה פנימית של Claude, תהליך אימון או משקלי מודל
- Constitutional AI, RLHF או מתודולוגיות אימון בטיחות
- פרטי מימוש של מודלי embedding או vector database
- Computer use (אוטומציית דפדפן, אינטראקציה דסקטופ)
- יכולות ניתוח תמונה (Vision)
- Streaming API או server-sent events
- Rate limiting, מכסות, או חישובי עלות API מפורטים
- OAuth, סבב API keys, או פרטי פרוטוקול אימות
- הגדרות ספציפיות לספק ענן (AWS, GCP, Azure)
- בנצ'מרקים של ביצועים או מדדי השוואת מודלים
- פרטי מימוש של prompt caching (מעבר לידיעה שזה קיים)
- אלגוריתמי ספירת טוקנים או פרטי tokenization

---

# המלצות הכנה

1. **בנו סוכן עם Claude Agent SDK** — מימשו לולאת סוכן מלאה עם קריאה לכלים, טיפול שגיאות וניהול סשנים. תתאמנו בתת-סוכנים והעברת הקשר מפורשת.

2. **הגדירו Claude Code לפרויקט אמיתי** — השתמשו בהיררכיית CLAUDE.md, כללי path ספציפיים ב-`.claude/rules/`, skills עם `context: fork` ו-`allowed-tools`, ושילוב שרת MCP.

3. **תכננו ובדקו כלי MCP** — כתבו תיאורים שמבדילים כלים דומים, החזירו שגיאות מובנות עם קטגוריות ודגלי retry, ובדקו מול בקשות משתמש דו-משמעיות.

4. **בנו pipeline לחילוץ נתונים** — השתמשו ב-`tool_use` עם JSON schemas, לולאות validation/retry, שדות optional/nullable, ועיבוד batch דרך Message Batches API.

5. **תתאמנו בהנדסת פרומפט** — הוסיפו דוגמאות few-shot לתרחישים דו-משמעיים, קריטריוני review מפורשים, וארכיטקטורות multi-pass ל-code reviews גדולים.

6. **למדו דפוסי ניהול הקשר** — חלצו עובדות מפלטים מילוליים, השתמשו בקבצי scratchpad, והאצילו discovery לתת-סוכנים כדי לטפל בגבולות הקשר.

7. **הבינו הסלמה ו-human-in-the-loop** — מתי להסלים (פערי מדיניות, בקשה מפורשת של משתמש, חוסר יכולת להתקדם) וזרימות ניתוב מבוסס-ביטחון.

8. **קחו מבחן תרגול** לפני האמיתי. הוא משתמש באותם תרחישים ופורמט.

---

> 📝 **על התרגום:** המדריך הזה הוא תרגום עברי של המדריך האנגלי `guide_en.md`, מותאם להישראלי-טכני. מונחים טכניים (CLAUDE.md, MCP, tool_use, וכו') נשמרו באנגלית לפי המוסכמה הישראלית. דוגמאות קוד, סכמות וערכי enum נשמרו באנגלית כיוון שהם תחביר API.
>
> תרומות לשיפור התרגום מתקבלות בברכה דרך [GitHub Issues](https://github.com/paullarionov/claude-certified-architect/issues).

---

<!-- claude-guides-cta -->
> **תרגלו אונליין:** שאלות תרגול בחינם ומבחנים עם הגבלת זמן לכל חמשת מבחני ההסמכה של Claude באתר [claude-guides.com](https://claude-guides.com/he/) · [מבחן מעשי של 60 שאלות](https://claude-guides.com/practice/?lang=he#/ccar-f-practical)
