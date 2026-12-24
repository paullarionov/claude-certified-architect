# Claude Certified Architect — Foundations-Zertifizierung

## Studienleitfaden (basierend auf dem offiziellen Exam Guide)

<!-- claude-guides-cta -->
> **Online üben:** kostenlose Übungsfragen und Probeprüfungen mit Zeitlimit für alle fünf Claude-Zertifizierungen auf [claude-guides.com](https://claude-guides.com/de/?utm_source=github&utm_medium=study_guide&utm_campaign=guide_de)

---

## Einführung

Die Zertifizierung **Claude Certified Architect — Foundations** bestätigt, dass eine Fachperson fundierte Kompromissentscheidungen bei der Implementierung realer, auf Claude basierender Lösungen treffen kann. Die Prüfung testet grundlegendes Wissen zu Claude Code, dem Claude Agent SDK, der Claude API und dem Model Context Protocol (MCP) – den Kerntechnologien für den Aufbau produktiver Anwendungen mit Claude.

Die Prüfungsfragen basieren auf realistischen Praxisszenarien: dem Aufbau agentischer Systeme für den Kundensupport, dem Design von Multi-Agent-Rechercheverfahren (Pipelines), der Integration von Claude Code in CI/CD, der Entwicklung von Produktivitätswerkzeugen für Entwickler sowie der Extraktion strukturierter Daten aus unstrukturierten Dokumenten.

---

## Zielgruppe

Die ideale Zielgruppe sind **Solution Architects**, die produktive Anwendungen mit Claude entwerfen und ausliefern. Empfohlen werden mindestens 6 Monate praktische Erfahrung mit:

- **Claude Agent SDK** — Multi-Agent-Orchestrierung, Delegation an Subagents, Tool-Integration, Lifecycle-Hooks
- **Claude Code** — CLAUDE.md, MCP-Server, Agent Skills, Planungsmodus
- **Model Context Protocol (MCP)** — Tools und Ressourcen für die Backend-Integration
- **Prompt Engineering** — JSON-Schemas, Few-Shot-Beispiele, Vorlagen zur Datenextraktion
- **Kontextfenster** — Arbeiten mit langen Dokumenten, Kontextweitergabe zwischen mehreren Agents
- **CI/CD-Pipelines** — automatisierte Code-Reviews, Testgenerierung
- **Eskalation und Zuverlässigkeit** — Fehlerbehandlung, Human-in-the-Loop

---

## Prüfungsformat

| Parameter | Wert |
|---|---|
| Fragetyp | Multiple Choice (1 von 4 Antworten korrekt) |
| Bewertung | Skala 100–1000, Bestehensgrenze **720** |
| Rateabzug | Keiner (beantworte jede Frage!) |
| Szenarien | 4 von 6 möglichen (zufällig ausgewählt) |

---

## Prüfungsinhalt: 5 Domänen

| Domäne | Gewichtung |
|---|---|
| 1. Agent-Architektur und -Orchestrierung | **27 %** |
| 2. Tool-Design und MCP-Integration | **18 %** |
| 3. Claude-Code-Konfiguration und -Workflows | **20 %** |
| 4. Prompt Engineering und strukturierte Ausgabe | **20 %** |
| 5. Kontextmanagement und Zuverlässigkeit | **15 %** |

---

## Prüfungsszenarien

### Szenario 1: Kundensupport-Agent
Du baust mit dem Claude Agent SDK einen Agent, der Retouren, Rechnungsstreitigkeiten und Kontoprobleme bearbeitet. Der Agent nutzt MCP-Tools (`get_customer`, `lookup_order`, `process_refund`, `escalate_to_human`). Ziel ist eine Erstkontakt-Lösungsquote von über 80 % bei angemessener Eskalation.

### Szenario 2: Codegenerierung mit Claude Code
Du nutzt Claude Code, um die Entwicklung zu beschleunigen: Codegenerierung, Refactoring, Debugging, Dokumentation. Du musst es mit benutzerdefinierten Slash-Commands und einer CLAUDE.md-Konfiguration integrieren und verstehen, wann der Planungsmodus einzusetzen ist.

### Szenario 3: Multi-Agent-Recherchesystem
Ein Koordinator-Agent delegiert Aufgaben an spezialisierte Subagents: Web-Recherche, Dokumentenanalyse, Synthese und Berichtserstellung. Das System muss vollständige Berichte mit Quellenangaben erzeugen.

### Szenario 4: Produktivitätswerkzeuge für Entwickler
Der Agent hilft Entwicklungsteams, unbekannte Codebasen zu erkunden, Boilerplate-Code zu generieren und Routineaufgaben zu automatisieren. Dabei kommen eingebaute Tools (Read, Write, Bash, Grep, Glob) und MCP-Server zum Einsatz.

### Szenario 5: Claude Code für Continuous Integration
Integriere Claude Code in eine CI/CD-Pipeline für automatisierte Code-Reviews, Testgenerierung und Feedback zu Pull Requests. Prompts müssen so gestaltet sein, dass Fehlalarme (False Positives) minimiert werden.

### Szenario 6: Strukturierte Datenextraktion
Das System extrahiert Informationen aus unstrukturierten Dokumenten, validiert die Ausgabe mit JSON-Schemas und hält eine hohe Genauigkeit ein. Randfälle (Edge Cases) müssen korrekt behandelt werden.

---

# Offizielle Dokumentation

| Ressource | URL |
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
| **Claude Code — Headless (nicht interaktiver Modus)** | https://code.claude.com/docs/en/headless |
| **Prompt Engineering Guide** | https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/overview |
| **Extended Thinking** | https://platform.claude.com/docs/en/build-with-claude/extended-thinking |
| **Anthropic Cookbook (Code-Beispiele)** | https://github.com/anthropics/anthropic-cookbook |

---

# TEIL I: THEORETISCHE GRUNDLAGEN

Dieser Teil deckt die gesamte Theorie ab, die du benötigst, um die Prüfung erfolgreich zu bestehen. Der Stoff ist nach Technologien und Konzepten gegliedert statt nach Prüfungsdomänen – das hilft dir, ein tieferes Verständnis für jedes Thema aufzubauen.

---

# Kapitel 1: Claude API — Grundlagen der Modellinteraktion

> Dokumentation: [Messages API](https://platform.claude.com/docs/en/api/messages) | [Prompt Engineering](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/overview)

## 1.1 Struktur einer API-Anfrage

Die Claude API folgt einem Anfrage-Antwort-Modell (Request-Response). Jede Anfrage an die Claude Messages API enthält:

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

**Wichtige Felder:**
- `model` — Modellauswahl (`claude-opus-5-6`, `claude-sonnet-5-6`, `claude-haiku-5-5`)
- `max_tokens` — maximale Anzahl an Tokens in der Antwort
- `system` — der System-Prompt (definiert das Modellverhalten)
- `messages` — Konversationsverlauf (**du musst den vollständigen Verlauf senden**, um Kohärenz zu gewährleisten)
- `tools` — Definitionen der verfügbaren Tools
- `tool_choice` — Strategie zur Tool-Auswahl

## 1.2 Nachrichtenrollen

Das `messages`-Array verwendet zwei Konversationsrollen sowie eine zusätzliche Instruktionsrolle:
- `user` — Nutzernachrichten, einschließlich Tool-Ergebnissen (werden als `tool_result`-Content-Block innerhalb einer Nachricht mit der Rolle `user` gesendet, nicht als separate Rolle `tool`)
- `assistant` — Modellantworten (im Verlauf enthalten), einschließlich Tool-Use-Anfragen (`tool_use`-Content-Blöcke)
- `system` — kann über das Top-Level-Feld `system` gesetzt werden (gilt ab dem ersten Turn) oder inline in `messages` als `{"role": "system", ...}` (gilt ab diesem Punkt, unter Berücksichtigung der Platzierungsregeln — siehe unten)

Tool-Ergebnisse werden nicht als Nachricht mit der Rolle `"tool"` gesendet. Sie werden als Nachricht mit der Rolle `user` gesendet, deren Inhalt einen `tool_result`-Content-Block enthält:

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

`system` kann auch direkt als Rolle im `messages`-Array auftauchen, nicht nur über den Top-Level-Parameter `system`. Das dient dazu, mitten in der Konversation Anweisungen hinzuzufügen, ohne das gecachte Präfix des Top-Level-Felds `system` ungültig zu machen. Dabei gelten spezifische Platzierungsregeln:
- Muss unmittelbar auf einen `user`-Turn folgen (auch einen mit `tool_result`-Blöcken) oder auf einen `assistant`-Turn, der mit Server-Tool-Use endet.
- Muss vor einem `assistant`-Turn stehen oder das Array beenden.
- Darf nicht zwischen einem `tool_use`-Block und dem zugehörigen `tool_result` stehen — das führt zu einem 400-Fehler.
- Spätere `system`-Nachrichten (auch solche mitten in der Konversation) haben für nachfolgende Turns Vorrang vor früheren und vor dem Top-Level-Feld `system`.

**Entscheidend wichtig:** Bei jeder API-Anfrage musst du den **vollständigen Konversationsverlauf** senden. Das Modell hält keinen Zustand zwischen Anfragen – jeder Aufruf ist unabhängig.

## 1.3 Das Feld `stop_reason` in der Antwort

Die Antwort der Claude API enthält `stop_reason`, das angibt, warum das Modell die Generierung beendet hat:

| Wert | Beschreibung | Aktion |
|---|---|---|
| `"end_turn"` | Das Modell hat seine Antwort abgeschlossen | Ergebnis dem Nutzer anzeigen |
| `"tool_use"` | Das Modell möchte ein Tool aufrufen | Tool ausführen und Ergebnis zurückgeben |
| `"max_tokens"` | Token-Limit erreicht | Die Antwort ist abgeschnitten; das Limit muss ggf. erhöht werden |
| `"stop_sequence"` | Eine Stop-Sequenz wurde erkannt | Behandlung je nach Anwendungslogik |
| `"pause_turn"` | Ein lang laufendes Server-Tool hat den Turn pausiert | Die Antwort unverändert zurücksenden, damit Claude weitermacht |
| `"refusal"` | Sicherheitsklassifikatoren haben die Anfrage abgelehnt | Dieselbe Eingabe nicht wiederholen; `stop_details` prüfen |
| `"model_context_window_exceeded"` | Das Kontextfenster ist voll | Den Kontext kürzen oder zusammenfassen, dann fortfahren |

Für agentische Systeme sind `"tool_use"` und `"end_turn"` am wichtigsten – sie steuern die Agent-Loop.

## 1.4 System-Prompt

Der System-Prompt ist eine besondere Anweisung, die Kontext und Verhaltensregeln definiert. Er:
- ist nicht Teil des `messages`-Arrays, sondern wird separat im Feld `system` übergeben
- hat Vorrang vor Nutzernachrichten
- wird einmal geladen und gilt für die gesamte Konversation
- dient dazu, Rolle, Einschränkungen und Ausgabeformat festzulegen

**Wichtig für die Prüfung:** Die Formulierung des System-Prompts kann unbeabsichtigte Tool-Assoziationen erzeugen. Eine Anweisung wie „verifiziere immer den Kunden" kann beispielsweise dazu führen, dass das Modell `get_customer` übermäßig häufig aufruft, selbst wenn es nicht notwendig ist.

## 1.5 Kontextfenster

Das Kontextfenster ist die Gesamtmenge an Text (in Tokens), die das Modell auf einmal verarbeiten kann. Es umfasst:
- den System-Prompt
- den vollständigen Nachrichtenverlauf
- die Tool-Definitionen
- die Tool-Ergebnisse

**Wichtige Probleme mit dem Kontextfenster:**

1. **Lost-in-the-Middle-Effekt:** Modelle verarbeiten Informationen am Anfang und Ende einer langen Eingabe zuverlässig, können aber Details in der Mitte übersehen. Abhilfe: wichtige Informationen nahe an den Anfang oder das Ende stellen.

2. **Ansammlung von Tool-Ergebnissen:** Jeder Tool-Aufruf fügt dem Kontext weitere Ausgaben hinzu. Wenn ein Tool über 40 Felder zurückgibt, aber nur 5 davon relevant sind, wird der Großteil des Kontexts verschwendet.

3. **Fortschreitende Zusammenfassung (Progressive Summarization):** Beim Komprimieren des Verlaufs gehen numerische Werte, Prozentangaben und Datumsangaben häufig verloren und werden vage ("etwa", "ungefähr", "ein paar").

---

# Kapitel 2: Tools und `tool_use`

> Dokumentation: [Tool Use](https://platform.claude.com/docs/en/agents-and-tools/tool-use/overview)

## 2.1 Was ist `tool_use`

`tool_use` ist ein Mechanismus, der es Claude erlaubt, externe Funktionen aufzurufen. Das Modell führt keinen Code direkt aus – es erzeugt eine strukturierte Tool-Aufrufanfrage; dein Code führt sie aus und liefert das Ergebnis zurück.

## 2.2 Tool-Definition

Jedes Tool wird über ein JSON-Schema definiert:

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

**Entscheidend wichtige Aspekte einer Tool-Beschreibung:**

1. **Die Beschreibung ist der primäre Auswahlmechanismus.** Ein LLM wählt Tools anhand ihrer Beschreibungen aus. Minimale Beschreibungen ("Ruft Kundeninformationen ab") führen zu Fehlern, wenn sich Tools überschneiden.

2. **In der Beschreibung sollten enthalten sein:**
   - Was das Tool tut und zurückgibt
   - Eingabeformate und Beispielwerte
   - Randfälle (Edge Cases) und Einschränkungen
   - Wann dieses Tool im Vergleich zu ähnlichen Alternativen zu verwenden ist

3. **Vermeide** identische oder überlappende Beschreibungen zwischen Tools. Wenn `analyze_content` und `analyze_document` nahezu identische Beschreibungen haben, verwechselt das Modell sie.

4. **Eingebaute Tools vs. MCP-Tools:** Agents bevorzugen unter Umständen eingebaute Tools (Read, Grep) gegenüber MCP-Tools mit ähnlicher Funktionalität. Um das zu verhindern, sollten MCP-Tool-Beschreibungen gestärkt werden — hebe konkrete Vorteile, einzigartige Daten oder Kontext hervor, die eingebaute Tools nicht liefern können.

## 2.3 Der Parameter `tool_choice`

`tool_choice` steuert, wie das Modell Tools auswählt:

| Wert | Verhalten | Wann verwenden |
|---|---|---|
| `{"type": "auto"}` | Das Modell entscheidet, ob es ein Tool aufruft oder als Text antwortet | Standard für die meisten Fälle |
| `{"type": "any"}` | Das Modell **muss** irgendein Tool aufrufen | Wenn garantiert strukturierte Ausgabe benötigt wird |
| `{"type": "tool", "name": "extract_metadata"}` | Das Modell **muss** ein bestimmtes Tool aufrufen | Wenn ein erzwungener erster Schritt / eine feste Ausführungsreihenfolge benötigt wird |

**Wichtige Szenarien:**
- `tool_choice: "any"` + mehrere Extraktions-Tools → das Modell wählt das passendste aus, du erhältst aber trotzdem strukturierte Ausgabe
- Erzwungene Auswahl → wenn eine bestimmte erste Aktion garantiert werden muss (z.B. `extract_metadata` vor der Anreicherung)
- `{"type": "none"}` → die Tools bleiben definiert, aber das Modell antwortet mit Text

> **Hinweis (aktuelle Dokumentation):** Die Prüfung testet `auto`, `any` und die erzwungene Auswahl wie oben beschrieben. Bei den neuesten Modellen (Claude Opus 5.6/5.5, Sonnet 5.6/5.5, Fable 5.2/5.1) lehnt die API `any` und erzwungenes `tool` mit einem 400-Fehler ab; dort erhältst du garantiert strukturierte Ausgabe über Tools mit `strict: true` oder über `output_config.format`.

## 2.4 JSON-Schemas für strukturierte Ausgabe

Die Verwendung von `tool_use` mit JSON-Schemas ist der **zuverlässigste** Weg, strukturierte Ausgaben von Claude zu erhalten. Mit `strict: true` am Tool (oder JSON-Ausgaben über `output_config.format`) gilt:
- Syntaktisch gültiges JSON wird garantiert (keine fehlenden Klammern, keine überzähligen Kommas)
- Die erforderliche Struktur wird erzwungen (Pflichtfelder sind vorhanden)
- Semantische Korrektheit wird **nicht** garantiert (Werte können trotzdem falsch sein)

**Schema-Design — Kernprinzipien:**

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

**Regeln für das Schema-Design:**
1. **Pflicht- vs. optionale Felder:** Markiere Felder nur dann als erforderlich (`required`), wenn die Information immer verfügbar ist. Pflichtfelder verleiten das Modell dazu, Werte zu erfinden, wenn Daten fehlen.
2. **Nullable Felder:** Verwende `"type": ["string", "null"]` für Informationen, die fehlen können. Das Modell kann dann `null` zurückgeben, statt zu halluzinieren.
3. **Enums mit `"other"`:** Ergänze `"other"` plus ein Detail-String-Feld, um keine Daten außerhalb deiner vordefinierten Kategorien zu verlieren.
4. **Enum `"unclear"`:** Für Fälle, in denen das Modell keine Kategorie sicher zuordnen kann — ein ehrliches `"unclear"` ist besser als eine falsche Kategorie.

## 2.5 Syntaktische vs. semantische Fehler

| Fehlertyp | Beispiel | Abhilfe |
|---|---|---|
| **Syntaktisch** | Ungültiges JSON, falscher Feldtyp | `tool_use` mit JSON-Schema (eliminiert das Problem) |
| **Semantisch** | Summen stimmen nicht, Wert im falschen Feld, Halluzination | Validierungsprüfungen, Wiederholung mit Feedback, Selbstkorrektur |

---

# Kapitel 3: Claude Agent SDK — Aufbau agentischer Systeme

> Dokumentation: [Agent SDK](https://code.claude.com/docs/en/agent-sdk/overview) | [Hooks](https://code.claude.com/docs/en/agent-sdk/hooks) | [Subagents](https://code.claude.com/docs/en/agent-sdk/subagents) | [Sessions](https://code.claude.com/docs/en/agent-sdk/sessions)

## 3.1 Was ist eine Agent-Loop

Die Agent-Loop ist das zentrale Muster für die autonome Ausführung von Aufgaben. Das Modell antwortet nicht einfach nur — es führt eine Abfolge von Aktionen aus:

```
1. Send a request to Claude with tools
2. Receive a response
3. Check stop_reason:
   - "tool_use" -> execute the tool, append the result to history, go back to step 1
   - "end_turn" -> the task is complete, show the result to the user
4. Repeat until completion
```

**Das ist ein modellgesteuerter Ansatz:** Claude entscheidet anhand des Kontexts und vorheriger Tool-Ergebnisse, welches Tool als Nächstes aufgerufen wird. Das unterscheidet sich von fest codierten Entscheidungsbäumen, bei denen die Abfolge der Aktionen fixiert ist.

**Anti-Patterns (vermeiden):**
- Den Text des Assistant nach Formulierungen wie "Task completed" durchsuchen, um den Abschluss zu erkennen
- Ein willkürliches Iterationslimit (z.B. `max_iterations=5`) als primäre Abbruchbedingung verwenden
- Prüfen, ob der Assistant Textinhalt erzeugt hat, als Signal für den Abschluss

**Korrekter Ansatz:** Das einzige zuverlässige Abschlusssignal ist `stop_reason == "end_turn"`.

## 3.2 Konfiguration von `AgentDefinition`

`AgentDefinition` ist das Konfigurationsobjekt für Agents im Claude Agent SDK:

```python
customer_support_agent = AgentDefinition(
    description="Handles customer requests for returns and order issues",
    prompt="You are a customer support agent...",
    tools=["mcp__support__get_customer", "mcp__support__lookup_order",
           "mcp__support__process_refund", "mcp__support__escalate_to_human"],
)
options = ClaudeAgentOptions(agents={"customer_support": customer_support_agent})
```

**Wichtige Parameter:**
- `description` — Identifikation und Beschreibung des Agents
- `prompt` — System-Prompt mit Anweisungen
- `tools` — Liste der erlaubten Tools (Prinzip der geringsten Rechte)

## 3.3 Hub-and-Spoke: Koordinator und Subagents

Eine Multi-Agent-Architektur wird typischerweise als Hub-and-Spoke-Topologie aufgebaut:

```
         Coordinator
        /     |      \
   Subagent1  Subagent2  Subagent3
    (search)   (analysis)   (synthesis)
```

**Der Koordinator ist verantwortlich für:**
- Die Zerlegung der Aufgabe in Teilaufgaben
- Die Entscheidung, welche Subagents benötigt werden (dynamische Auswahl)
- Die Delegation der Arbeit an Subagents
- Die Aggregation und Validierung der Ergebnisse
- Die Behandlung von Fehlern und Wiederholungsversuchen
- Die Kommunikation der Ergebnisse an den Nutzer

**Kernprinzip: Subagents haben einen isolierten Kontext.**
- Subagents erben den Konversationsverlauf des Koordinators **nicht** automatisch
- Der gesamte benötigte Kontext muss **explizit** im Subagent-Prompt übergeben werden
- Subagents teilen sich über Aufrufe hinweg kein gemeinsames Gedächtnis
- Die gesamte Kommunikation läuft über den Koordinator (für Beobachtbarkeit und Fehlerkontrolle)

## 3.4 Das Tool `Task` zum Erzeugen von Subagents

Subagents werden über das Tool `Task` erzeugt:

> **Hinweis (aktuelle Dokumentation):** Claude Code v2.1.63 hat das Tool in `Agent` umbenannt, und auch das Agent SDK verwendet `Agent`. Der Exam Guide nennt es weiterhin `Task`, daher ist in der Prüfung mit diesem Namen zu rechnen.

```python
# The coordinator's allowedTools must include "Agent" ("Task" in the exam guide and before Claude Code v2.1.63)
options = ClaudeAgentOptions(
    allowed_tools=["Agent", "mcp__support__get_customer"],
    agents={"customer_support": customer_support_agent},
)
```

**Die explizite Weitergabe von Kontext ist zwingend erforderlich:**

```
# Bad: the subagent has no context
Task: "Analyze the document"

# Good: full context in the prompt
Task: "Analyze the following document.
Document: [full document text]
Prior search results: [web search results]
Output format requirements: [schema]"
```

**Paralleles Erzeugen:** Ein Koordinator kann in einer einzigen Antwort mehrere `Task`s aufrufen — die Subagents laufen dann parallel:

```
# One coordinator response contains:
Task 1: "Search for articles about X"
Task 2: "Analyze document Y"
Task 3: "Search for articles about Z"
# All three run concurrently
```

## 3.5 Hooks im Agent SDK

Hooks ermöglichen das Abfangen und Transformieren an bestimmten Punkten im Lebenszyklus des Agents.

**PostToolUse** fängt ein Tool-Ergebnis ab, bevor es dem Modell bereitgestellt wird:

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

**Der Hook zum Abfangen ausgehender Aufrufe** blockiert Aktionen, die gegen Richtlinien verstoßen:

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

**Wesentlicher Unterschied: Hooks vs. Prompt-Anweisungen**

| Attribut | Hooks | Prompt-Anweisungen |
|---|---|---|
| Garantie | **Deterministisch** (100 %) | **Probabilistisch** (>90 %, nicht 100 %) |
| Wann verwenden | Kritische Geschäftsregeln, Finanztransaktionen, Compliance | Allgemeine Präferenzen, Empfehlungen, Formatierung |
| Beispiel | Rückerstattungen > 500 $ blockieren | „Versuche zunächst, das Problem selbst zu lösen, bevor du eskalierst" |

**Regel:** Wenn ein Fehler finanzielle, rechtliche oder sicherheitsrelevante Konsequenzen hat — verwende Hooks, keine Prompts.

# Kapitel 4: Model Context Protocol (MCP)

> Dokumentation: [MCP](https://modelcontextprotocol.io/) | [Tools](https://modelcontextprotocol.io/specification/2026-07-28/server/tools) | [Resources](https://modelcontextprotocol.io/specification/2026-07-28/server/resources) | [Servers](https://modelcontextprotocol.io/docs/learn/server-concepts)

## 4.1 Was ist MCP

Das Model Context Protocol (MCP) ist ein offenes Protokoll zur Anbindung externer Systeme an Claude. MCP definiert drei primäre Ressourcentypen:

1. **Tools** — Funktionen, die der Agent aufrufen kann, um Aktionen auszuführen (CRUD-Operationen, API-Aufrufe, Befehlsausführung)
2. **Resources** — Daten, die der Agent zur Kontextgewinnung lesen kann (Dokumentation, Datenbankschemas, Inhaltskataloge)
3. **Prompts** — vordefinierte Prompt-Vorlagen für gängige Aufgaben

## 4.2 MCP-Server

Ein MCP-Server ist ein Prozess, der das MCP-Protokoll implementiert und Tools/Resources bereitstellt. Beim Verbinden mit einem MCP-Server gilt:
- Alle Tools werden automatisch erkannt
- Tools aller verbundenen Server sind gleichzeitig verfügbar
- Die Tool-Beschreibungen bestimmen, wie das Modell sie nutzt

## 4.3 MCP-Server konfigurieren

**Projektkonfiguration (`.mcp.json`)** — für die Teamnutzung:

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

**Wichtige Punkte:**
- `.mcp.json` liegt im Projekt-Root und wird versioniert
- Umgebungsvariablen (`${GITHUB_TOKEN}`) werden für Secrets verwendet — die Tokens selbst werden nicht committet
- Der Atlassian-Server (Jira, Confluence) braucht kein Token in der Datei: Jede Person meldet sich per OAuth über `/mcp` an
- Für alle Projektmitwirkenden verfügbar

**Nutzerkonfiguration (`~/.claude.json`)** — für persönliche/experimentelle Server:
- Wird im Home-Verzeichnis des Nutzers gespeichert
- Nicht über Versionskontrolle geteilt
- Geeignet für persönliche Experimente und Tests

**Server auswählen:**
- Für Standardintegrationen (Jira, GitHub, Slack) bestehende Community-MCP-Server bevorzugen
- Eigene Server nur für einzigartige, teamspezifische Workflows entwickeln

## 4.4 Das Flag `isError` in MCP

Wenn bei einem MCP-Tool ein Fehler auftritt, verwendet es `isError: true` in der Antwort. Das signalisiert dem Agent, dass der Aufruf fehlgeschlagen ist.

**Strukturierter Fehler (gut):**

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

**Generischer Fehler (Anti-Pattern):**

```json
{
  "isError": true,
  "content": [{"type": "text", "text": "Operation failed"}]
}
```

Ein generischer Fehler liefert dem Agent keine Informationen für die Entscheidungsfindung — soll er es erneut versuchen, die Anfrage ändern oder eskalieren?

## 4.5 MCP-Resources

Resources sind Daten, die ein Agent anfordern kann, um Kontext zu erhalten, ohne Aktionen auszuführen:

- Inhaltskataloge (z.B. eine Liste aller Projektaufgaben, hierarchische Navigation)
- Datenbankschemas (Verständnis der Datenstruktur)
- Dokumentation (API-Referenzen, interne Leitfäden)
- Zusammenfassungen von Issues/Aufgaben

**Vorteil von Resources:** Der Agent benötigt keine explorativen Tool-Aufrufe, um zu verstehen, welche Daten existieren. Eine Resource liefert sofort eine „Landkarte".

---

# Kapitel 5: Claude Code — Konfiguration und Workflows

> Dokumentation: [Claude Code](https://code.claude.com/docs/en/overview) | [Memory / CLAUDE.md](https://code.claude.com/docs/en/memory) | [Skills](https://code.claude.com/docs/en/skills) | [MCP](https://code.claude.com/docs/en/mcp) | [Hooks](https://code.claude.com/docs/en/hooks) | [Sub-agents](https://code.claude.com/docs/en/sub-agents) | [GitHub Actions](https://code.claude.com/docs/en/github-actions) | [Headless](https://code.claude.com/docs/en/headless)

## 5.1 Die CLAUDE.md-Hierarchie

CLAUDE.md ist die Anweisungsdatei (bzw. sind die Anweisungsdateien) für Claude Code. Es gibt eine dreistufige Hierarchie:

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

**Häufiger Fehler:** Ein neues Teammitglied erhält die Projektanweisungen nicht, weil diese in `~/.claude/CLAUDE.md` (Nutzerebene) statt in `.claude/CLAUDE.md` (Projektebene) abgelegt wurden.

## 5.2 `@path`-Syntax (Datei-Importe)

CLAUDE.md kann mit `@path` auf externe Dateien verweisen, wodurch die Konfiguration modular wird:

```markdown
# Project CLAUDE.md

Coding standards are described in @./standards/coding-style.md
Test requirements are in @./standards/testing-requirements.md
Project overview is in @README.md and dependencies are in @package.json
```

**Regeln für `@path`:**
- `@` unmittelbar vor dem Dateipfad verwenden (kein Leerzeichen)
- Relative und absolute Pfade werden unterstützt
- Relative Pfade werden relativ zur Datei aufgelöst, die den Import enthält
- Importierte Dateien können ihrerseits weitere Dateien importieren, bis zu vier Ebenen tief

Das vermeidet Duplizierung und ermöglicht es jedem Package, nur die relevanten Standards einzubinden.

## 5.3 Das Verzeichnis `.claude/rules/`

`.claude/rules/` ist eine Alternative zu einer monolithischen CLAUDE.md und dient dazu, Regeln nach Thema zu organisieren:

```
.claude/rules/
  testing.md          -- testing conventions
  api-conventions.md  -- API conventions
  deployment.md       -- deployment rules
  react-patterns.md   -- React patterns
```

**Kernfunktion: YAML-Frontmatter mit `paths` für bedingtes Laden:**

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

**Funktionsweise:**
- Eine Regel wird **nur** geladen, wenn Claude eine Datei liest, schreibt oder bearbeitet, die dem `paths`-Muster entspricht
- Das spart Kontext und Tokens — irrelevante Regeln werden nicht geladen
- Glob-Muster erlauben es, Konventionen nach Dateityp anzuwenden, unabhängig vom Ort (ideal für über die Codebasis verstreute Tests)

**Wann `.claude/rules/` mit `paths` vs. CLAUDE.md auf Verzeichnisebene verwenden:**
- `.claude/rules/` mit `paths` — wenn Konventionen für Dateien gelten, die über viele Verzeichnisse verteilt sind (Tests, Migrationen)
- CLAUDE.md auf Verzeichnisebene — wenn Konventionen an ein bestimmtes Verzeichnis gebunden sind und anderswo nicht benötigt werden

## 5.4 Benutzerdefinierte Slash-Commands und Skills

> **Hinweis:** In der aktuellen Claude-Code-Version sind benutzerdefinierte Commands (`.claude/commands/`) mit Skills (`.claude/skills/`) vereinheitlicht. Beide Formate erzeugen `/name`-Commands. Der Exam Guide bezieht sich auf `.claude/commands/` — dieses Format wird weiterhin unterstützt.

Slash-Commands sind wiederverwendbare Prompt-Vorlagen, die über `/name` aufgerufen werden:

**Format `.claude/commands/` (Legacy, unterstützt):**

```
.claude/commands/
  review.md        -- /review -- standard code review
  test-gen.md      -- /test-gen -- test generation
```

**Format `.claude/skills/` (aktuell):**

```
.claude/skills/
  review/SKILL.md  -- /review -- with frontmatter configuration
  test-gen/SKILL.md
```

**Projekt-Commands** (`.claude/commands/` oder `.claude/skills/`):
- Werden im VCS gespeichert und stehen allen beim Klonen des Repos zur Verfügung
- Sorgen für konsistente Workflows im gesamten Team

**Nutzer-Commands** (`~/.claude/commands/` oder `~/.claude/skills/`):
- Persönliche Commands, nicht über VCS geteilt
- Für individuelle Workflows

## 5.5 Skills — `.claude/skills/`

Skills sind erweiterte Commands, die über das Frontmatter von SKILL.md konfiguriert werden:

```yaml
---
context: fork
allowed-tools: ["Read", "Grep", "Glob"]
argument-hint: "Path to the directory to analyze"
---

Analyze the code structure in the specified directory.
Output a report on dependencies and architectural patterns.
```

**Frontmatter-Parameter:**

| Parameter | Beschreibung |
|---|---|
| `context: fork` | Führt den Skill in einem isolierten Subagent aus. Ausführliche Ausgaben belasten nicht die Hauptsitzung |
| `allowed-tools` | Schränkt ein, welche Tools verfügbar sind (Sicherheit — z.B. kann der Skill keine Dateien löschen, wenn dies nicht erlaubt ist) |
| `argument-hint` | Hinweis, der beim Aufruf ohne Parameter nach einem Argument fragt |

> **Hinweis (aktuelle Dokumentation):** In Claude Code genehmigt `allowed-tools` heute die aufgeführten Tools vorab (keine Berechtigungsabfrage, solange der Skill läuft) und entfernt keine anderen Tools; um Tools zu sperren, verwende `disallowed-tools` oder eine Deny-Regel in den Einstellungen (5.11). `argument-hint` ist der Hinweis, der in der Autovervollständigung angezeigt wird, z.B. `[directory]`.

**Wann einen Skill vs. CLAUDE.md verwenden:**
- **Skill** — bedarfsgesteuerter Aufruf für eine bestimmte Aufgabe (Review, Analyse, Generierung)
- **CLAUDE.md** — immer geladene allgemeine Standards und Konventionen

**Persönliche Skills (`~/.claude/skills/`):**
- Erstelle persönliche Varianten unter anderen Namen, damit Teammitglieder nicht beeinflusst werden

## 5.6 Planungsmodus vs. direkte Ausführung

**Planungsmodus:**
- Das Modell untersucht und plant nur; es nimmt keine Änderungen vor
- Nutzt Read, Grep, Glob, um die Codebasis zu erkunden
- Erstellt einen Implementierungsplan, den der Nutzer genehmigt
- Sichere Exploration ohne Nebenwirkungen

**Wann der Planungsmodus einzusetzen ist:**
- Große Änderungen (Dutzende von Dateien)
- Mehrere plausible Ansätze (Microservices: Wie werden die Grenzen definiert?)
- Architektonische Entscheidungen (welches Framework? welche Struktur?)
- Unbekannte Codebasis (Verständnis ist nötig, bevor Änderungen vorgenommen werden)
- Library-Migrationen, die 45+ Dateien betreffen

**Wann direkte Ausführung einzusetzen ist:**
- Fixes in einer einzelnen Datei mit klarem Stack Trace
- Hinzufügen einer einzelnen Validierungsprüfung
- Gut verstandene, eindeutige Änderungen

**Kombinierter Ansatz:**
1. Planungsmodus für Untersuchung und Design
2. Der Nutzer genehmigt den Plan
3. Direkte Ausführung zur Umsetzung des genehmigten Plans

**Explore-Subagent** — ein spezialisierter Subagent zum Erkunden der Codebasis:
- Isoliert ausführliche Ausgaben vom Hauptkontext
- Gibt nur eine Zusammenfassung zurück
- Verhindert die Erschöpfung des Kontextfensters bei mehrphasigen Aufgaben

## 5.7 Der Befehl `/compact`

`/compact` ist ein eingebauter Befehl zum Komprimieren des Kontexts:
- Fasst den bisherigen Verlauf zusammen, um das Kontextfenster zu entlasten
- Wird bei langen Untersuchungssitzungen eingesetzt, wenn sich der Kontext mit ausführlichen Tool-Ausgaben füllt
- Risiko: Exakte Zahlenwerte, Datumsangaben und konkrete Details können bei der Zusammenfassung verloren gehen

## 5.8 Der Befehl `/memory`

`/memory` ist ein eingebauter Befehl zur Verwaltung des Gedächtnisses (Memory) über Sitzungen hinweg:
- Listet `CLAUDE.md`, `CLAUDE.local.md` und weitere Memory-Dateien auf Benutzer- und Projektebene auf; die ausgewählte Datei öffnet sich im Editor (eine noch nicht vorhandene Datei wird angelegt)
- Schaltet außerdem Auto Memory ein oder aus und öffnet die Notizen, die Claude dort gespeichert hat
- Was in diesen Dateien gespeichert ist, wird zu Beginn jeder Sitzung automatisch geladen
- Nützlich, um Projektkonventionen, Nutzerpräferenzen, häufig verwendete Befehle und den aktuellen Arbeitskontext zu speichern
- Alternative dazu, dieselben Anweisungen in jeder Sitzung erneut zu erklären

## 5.9 Claude Code CLI für CI/CD

**Das Flag `-p` (bzw. `--print`):**

```bash
claude -p "Analyze this pull request for security issues"
```

- Nicht interaktiver Modus: verarbeitet den Prompt, gibt auf stdout aus, beendet sich
- Wartet nicht auf Nutzereingaben
- Die einzig korrekte Art, Claude in CI/CD-Pipelines auszuführen

**Strukturierte Ausgabe für CI:**

```bash
claude -p "Review this PR" --output-format json \
  --json-schema '{"type":"object","properties":{"findings":{"type":"array","items":{"type":"string"}}},"required":["findings"]}'
```

- `--output-format json` — Ausgabe in JSON
- `--json-schema` — Ausgabe gegen ein Schema validieren
- Das Ergebnis kann geparst werden, um automatisch Inline-Kommentare im PR zu posten
- Das validierte JSON steht im Feld `structured_output` des Ergebnisses

**Limits und Prompts für unbeaufsichtigte Läufe:**

```bash
claude -p "Review this PR" --max-turns 5 --max-budget-usd 2 \
  --append-system-prompt "Report only security and correctness issues"
```

- `--max-turns` — begrenzt die Anzahl der agentischen Turns (nur im Print-Modus)
- `--max-budget-usd` — stoppt den Lauf, sobald die geschätzten Kosten den Betrag erreichen (nur im Print-Modus)
- `--system-prompt` ersetzt den gesamten Standard-System-Prompt; `--append-system-prompt` ergänzt ihn und behält die eingebauten Anweisungen von Claude Code bei, in der CI meist die sicherere Wahl

**`REVIEW.md`** enthält Repository-Anweisungen nur für das Code-Review: was markiert und was übersprungen werden soll. Code Review liest die Datei aus dem Base-Branch, nie aus den Änderungen des Pull Requests selbst, sodass ein Pull Request seine eigenen Review-Regeln nicht umschreiben kann. Allgemeine Konventionen bleiben in CLAUDE.md.

**Isolation des Sitzungskontexts:**
Dieselbe Claude-Sitzung, die Code generiert hat, ist beim anschließenden Review oft weniger effektiv (das Modell behält seinen Reasoning-Kontext bei und stellt eigene Entscheidungen seltener infrage). Verwende für das Review eine unabhängige Instanz.

**Doppelte Kommentare vermeiden:**
Bei einem erneuten Review nach neuen Commits die vorherigen Review-Ergebnisse in den Kontext einbeziehen und Claude anweisen, nur neue oder ungelöste Probleme zu melden.

## 5.10 `fork_session` und Sitzungsverwaltung

**`--resume <session-name>`** setzt eine benannte Sitzung fort:

```bash
claude --resume investigation-auth-bug
```

- Setzt eine frühere Konversation mit gespeichertem Kontext fort
- Nützlich für lange Untersuchungen über mehrere Sitzungen hinweg
- Risiko: Wenn sich Dateien seit der vorherigen Sitzung geändert haben, können Tool-Ergebnisse veraltet sein

**`fork_session`** erstellt einen unabhängigen Zweig aus gemeinsamem Kontext:

```
Codebase investigation
         |
    fork_session
    /           \
Approach A:      Approach B:
Redux            Context API
```

- Beide Forks erben den Kontext bis zum Verzweigungspunkt
- Danach entwickeln sie sich unabhängig auseinander
- Nützlich, um Ansätze zu vergleichen oder Strategien zu testen
- `fork_session=True` ist die Option im Agent SDK; in der CLI erreichst du dasselbe mit `claude --resume investigation-auth-bug --fork-session`

**Wann eine neue Sitzung statt einer Fortsetzung gestartet werden sollte:**
- Tool-Ergebnisse sind veraltet (Dateien haben sich geändert)
- Es ist viel Zeit vergangen und der Kontext hat an Qualität verloren
- Ein Neustart mit "Hier ist eine kurze Zusammenfassung dessen, was wir gefunden haben: …" ist besser als eine Fortsetzung mit alten Tool-Daten

## 5.11 Berechtigungsregeln und Hooks

Wohin eine Regel gehört, hängt davon ab, wie strikt sie gelten muss:

| Was du brauchst | Wohin es gehört | Warum |
|---|---|---|
| Eine Präferenz ("pnpm bevorzugen", "Funktionen klein halten") | CLAUDE.md | Eine Vorgabe, der das Modell folgt; nichts erzwingt sie |
| Ein Verbot ("niemals `.env` lesen", "kein `git push`") | Eine Berechtigungsregel in den Einstellungen | Claude Code prüft sie, bevor das Tool läuft |
| Eine Aktion, die jedes Mal laufen muss (Formatieren nach jeder Bearbeitung) | Ein Hook | Läuft bei jedem passenden Ereignis, egal was das Modell entscheidet |

**Berechtigungsregeln** stehen in `.claude/settings.json` (mit dem Team geteilt), `.claude/settings.local.json` (persönlich, nicht committet) oder `~/.claude/settings.json` (alle deine Projekte):

```json
{
  "permissions": {
    "allow": ["Bash(npm run test *)"],
    "ask": ["Bash(git push *)"],
    "deny": ["Read(./.env)", "Bash(curl *)"]
  }
}
```

- Regeln werden in der Reihenfolge deny, dann ask, dann allow ausgewertet; der erste Treffer gewinnt
- Eine engere Allow-Regel kann keine Ausnahme aus einer breiten Deny-Regel herausschneiden
- Ein PreToolUse-Hook, der "allow" antwortet, umgeht keine passende Deny-Regel

**Hooks** in denselben Einstellungsdateien führen bei einem Lifecycle-Ereignis einen Befehl aus:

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

- Die Ereignisse sind dieselben wie bei den Hooks im Agent SDK (3.5): `PreToolUse`, `PostToolUse` und weitere, nur in den Einstellungen statt im Code konfiguriert
- Ein `PreToolUse`-Command-Hook blockiert einen Aufruf, indem er mit Code 2 endet (sein stderr geht an Claude) oder JSON mit `"permissionDecision": "deny"` ausgibt

---

# Kapitel 6: Prompt Engineering — Fortgeschrittene Techniken

> Dokumentation: [Prompt Engineering](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/overview) | [Anthropic Cookbook](https://github.com/anthropics/anthropic-cookbook)

## 6.1 Few-Shot-Prompting

Few-Shot-Prompting bedeutet, 2–4 Eingabe-/Ausgabebeispiele in einen Prompt aufzunehmen, um das erwartete Verhalten zu demonstrieren.

**Warum Few-Shot effektiver ist als textuelle Beschreibungen:**
- Eine vage Anweisung wie "sei präziser" lässt sich auf viele Arten interpretieren
- Ein Beispiel zeigt eindeutig das erwartete Format und die Entscheidungslogik
- Das Modell verallgemeinert das Muster auf neue Fälle (es wiederholt die Beispiele nicht einfach nur)

**Arten von Few-Shot-Beispielen und wann sie zu verwenden sind:**

1. **Beispiele für mehrdeutige Szenarien:**

```
Request: "My order is broken"
Action: Call get_customer -> lookup_order -> check status.
Rationale: “broken” may mean a damaged item; you need order details.

Request: "Get me a manager"
Action: Immediately call escalate_to_human.
Rationale: The customer explicitly requests a human. Do not attempt to solve autonomously.
```

2. **Beispiele für die Ausgabeformatierung:**

```
Finding example:
{
  "location": "src/auth/login.ts:42",
  "issue": "SQL injection in the username parameter",
  "severity": "critical",
  "suggested_fix": "Use a parameterized query"
}
```

3. **Beispiele zur Unterscheidung von akzeptablem und problematischem Code:**

```
// Acceptable (do not flag):
const items = data.filter(x => x.active);

// Problem (flag):
const items = data.filter(x => x.active == true); // Use strict equality ===
```

4. **Beispiele für die Extraktion aus unterschiedlichen Dokumentformaten:**

```
Document with inline citations:
"As shown in the study (Smith, 2023), the rate is 42%."
-> {"value": "42%", "source": "Smith, 2023", "type": "inline_citation"}

Document with bibliography references:
"The rate is 42%. [1]"
-> {"value": "42%", "source": "reference_1", "type": "bibliography"}
```

5. **Beispiele für informelle Maßangaben:**

```
Text: "about two handfuls of rice"
-> {"amount": "~100g", "original_text": "two handfuls", "precision": "approximate"}

Text: "a pinch of salt"
-> {"amount": "~1g", "original_text": "a pinch", "precision": "approximate"}
```

Few-Shot ist besonders effektiv beim Extrahieren informeller und nicht standardisierter Maßeinheiten, die für rein regelbasierte Anweisungen zu vielfältig sind.

**Regeln zur Formatnormalisierung in Prompts:**
Wenn strikte JSON-Schemas für strukturierte Ausgabe verwendet werden, sollten Normalisierungsregeln in den Prompt aufgenommen werden:

```
Normalization:
- Dates: always ISO 8601 (YYYY-MM-DD); "yesterday" -> compute an absolute date
- Currency: numeric amount + currency code; "five bucks" -> {"amount": 5, "currency": "USD"}
- Percentages: decimal fraction; "half" -> 0.5
```

Das verhindert semantische Fehler, bei denen das JSON syntaktisch gültig, die Werte aber inkonsistent sind.

## 6.2 Explizite Kriterien vs. vage Anweisungen

**Schlecht (vage):**

```
Check code comments for accuracy.
Be conservative—report only high-confidence findings.
```

**Gut (explizite Kriterien):**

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

**Schweregrad-Kriterien mit Beispielen definieren:**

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

Prompt Chaining zerlegt eine komplexe Aufgabe in eine Abfolge fokussierter Schritte:

```
Step 1: Analyze auth.ts (local issues only)
       -> Output: list of issues in auth.ts

Step 2: Analyze database.ts (local issues only)
       -> Output: list of issues in database.ts

Step 3: Integration pass (cross-file dependencies)
       -> Output: issues at module boundaries
```

**Warum das wichtig ist:**
- Vermeidet **Aufmerksamkeitsverdünnung (Attention Dilution)** — wenn das Modell zu viele Dateien auf einmal erhält, übersieht es möglicherweise Bugs in manchen Dateien, während es zu anderen nur oberflächliche Kommentare liefert
- Sichert eine konsistente Analysequalität pro Datei
- Ermöglicht die separate Analyse dateiübergreifender Interaktionen

**Wann Prompt Chaining vs. dynamische Dekomposition verwenden:**
- **Prompt Chaining** — vorhersehbare, wiederholbare Aufgaben (Code-Review, Datei-Migrationen)
- **Dynamische Dekomposition** — offene Untersuchungen, bei denen sich Teilaufgaben erst während der Ausführung klären

## 6.4 Das „Interview"-Muster

Bevor eine Lösung implementiert wird, stellt Claude klärende Fragen:

```
Claude: "Before implementing caching for the API, a few questions:
1. Which cache invalidation strategy do you prefer—TTL or event-based?
2. Is stale data acceptable when the cache is unavailable?
3. Should caching be per-user or global?
4. What is the expected data volume to cache?"
```

**Wann das nützlich ist:**
- Unbekannte Domäne (Fintech, Gesundheitswesen, Rechtssysteme)
- Aufgaben mit nicht offensichtlichen Auswirkungen (Cache-Strategien, Fehlermodi)
- Mehrere praktikable Ansätze, bei denen die beste Wahl vom Kontext abhängt

## 6.5 Validierung und Retry-with-Feedback

Wenn extrahierte Daten die Validierung nicht bestehen:

```
Step 1: Extract data from the document
Step 2: Validate (Pydantic, JSON Schema, business rules)
Step 3: If there's an error—retry with context:
  - The original document
  - The previous (incorrect) extraction
  - The specific error: "Field 'total' = 150, but sum(line_items) = 145. Re-check values."
```

**Wann ein erneuter Versuch effektiv ist:**
- Formatfehler (Datum im falschen Format)
- Strukturfehler (ein Feld an der falschen Stelle)
- Rechnerische Inkonsistenzen (das Modell kann nachprüfen)

**Wann ein erneuter Versuch NICHT hilft:**
- Die Information fehlt im Quelldokument
- Der benötigte Kontext ist extern (die Daten befinden sich in einem anderen, nicht bereitgestellten Dokument)

**Pydantic als Validierungswerkzeug:**
Pydantic ist eine Python-Bibliothek für schemabasierte Datenvalidierung. Für die Prüfung sind folgende Punkte zentral:
- **Strukturelle Validierung:** Typen, Pflichtfelder und Enum-Beschränkungen werden im Code geprüft, nachdem das JSON von Claude empfangen wurde
- **Semantische Validierung:** benutzerdefinierte Validatoren setzen Geschäftslogik durch (Summe der Positionen entspricht dem Gesamtbetrag; start_date < end_date)
- **Validate-Retry-Schleifen:** Bei einem Pydantic-Validierungsfehler wird eine Fehlermeldung erstellt und Claude mit dem Fehlerkontext erneut promptet
- **JSON-Schema-Generierung:** Pydantic-Modelle können ein JSON Schema für `tool_use` generieren und liefern so eine Single Source of Truth

## 6.6 Selbstkorrektur

Ein Muster zur Erkennung interner Widersprüche:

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

Das Modell extrahiert sowohl den angegebenen als auch einen berechneten Wert — weichen sie voneinander ab, ermöglicht `conflict_detected`, die Abweichung zu behandeln.

---

# Kapitel 7: Message Batches API

> Dokumentation: [Message Batches](https://platform.claude.com/docs/en/build-with-claude/batch-processing)

## 7.1 Überblick

Die Message Batches API erlaubt es, Batches von Anfragen zur asynchronen Verarbeitung einzureichen:

| Attribut | Wert |
|---|---|
| Ersparnis | **50 %** im Vergleich zu synchronen Aufrufen |
| Verarbeitungsfenster | Bis zu **24 Stunden** (keine Latenz-SLA-Garantie) |
| Größenlimit pro Batch | **100.000** Anfragen oder **256 MB** pro Batch, je nachdem, was zuerst erreicht wird |
| Mehrstufiger Tool-Aufruf (Multi-Turn) | **Nicht unterstützt** (eine Anfrage = eine Antwort) |
| Korrelation | Feld `custom_id` zur Verknüpfung von Anfrage und Antwort |

Aufträge, die das Größenlimit eines Batches überschreiten, müssen auf mehrere Batches aufgeteilt werden.

## 7.2 Wann die Batch API vs. die synchrone API verwenden

| Aufgabe | API | Warum |
|---|---|---|
| PR-Prüfung vor dem Merge | **Synchron** | Der Entwickler wartet; 24 Stunden sind inakzeptabel |
| Nächtlicher Tech-Debt-Bericht | **Batch** | Ergebnis wird erst am Morgen benötigt; 50 % Ersparnis |
| Wöchentliches Sicherheitsaudit | **Batch** | Nicht dringend; 50 % Ersparnis |
| Interaktives Code-Review | **Synchron** | Sofortige Antwort erforderlich |
| Verarbeitung von 10.000 Dokumenten | **Batch** | Massenverarbeitung; die Ersparnis ist erheblich |

## 7.3 Verwendung von `custom_id`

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

`custom_id` ermöglicht es:
- Das Ergebnis mit dem Originaldokument zu verknüpfen
- Bei einem Fehlschlag nur die fehlgeschlagenen Dokumente erneut einzureichen
- Eine erneute Verarbeitung erfolgreicher Dokumente zu vermeiden

## 7.4 Umgang mit Fehlschlägen in Batches

1. Einen Batch mit 100 Dokumenten einreichen
2. 95 sind erfolgreich; 5 schlagen fehl (Kontextlimit überschritten)
3. Fehlschläge anhand von `custom_id` identifizieren
4. Strategie anpassen (z.B. lange Dokumente in Chunks aufteilen)
5. Nur die 5 fehlgeschlagenen Dokumente erneut einreichen

## 7.5 SLA-Planung

Wenn ein Ergebnis innerhalb von 30 Stunden benötigt wird und die Batch API bis zu 24 Stunden dauern kann:
- Einreichungsfenster: 30 - 24 = **6 Stunden**
- Batches müssen spätestens 24 Stunden vor der Deadline eingereicht werden
- Bei häufigen Einreichungen in 4-Stunden-Fenster aufteilen

---

# Kapitel 8: Strategien zur Aufgabenzerlegung

## 8.1 Feste Pipelines (Prompt Chaining)

Jeder Schritt wird im Voraus festgelegt:

```
Document -> Metadata extraction -> Data extraction -> Validation -> Enrichment -> Final output
```

**Wann verwenden:**
- Die Aufgabenstruktur ist vorhersehbar (Reviews folgen immer derselben Vorlage)
- Alle Schritte sind im Voraus bekannt
- Stabilität und Reproduzierbarkeit sind erforderlich

## 8.2 Dynamische adaptive Zerlegung

Teilaufgaben werden basierend auf Zwischenergebnissen generiert:

```
1. "Add tests for a legacy codebase"
2. -> First: map the structure (Glob, Grep)
3. -> Found: 3 modules with no tests, 2 with partial coverage
4. -> Prioritize: start with the payments module (high risk)
5. -> During work: discovered a dependency on an external API
6. -> Adapt: add a mock for the external API before writing tests
```

**Wann verwenden:**
- Offene, explorative Aufgaben
- Wenn der vollständige Umfang im Voraus nicht bekannt ist
- Wenn jeder Schritt von den Ergebnissen des vorherigen Schritts abhängt

## 8.3 Mehrstufiges Code-Review

Für Pull Requests mit 10+ Dateien:

```
Pass 1 (per-file): Analyze auth.ts -> list local issues
Pass 1 (per-file): Analyze database.ts -> list local issues
Pass 1 (per-file): Analyze routes.ts -> list local issues
...
Pass 2 (integration): Analyze relationships between files
  -> Cross-file issues: inconsistent types, circular dependencies
```

**Warum ein einzelner Durchgang über 14 Dateien schlecht ist:**
- Aufmerksamkeitsverdünnung: tiefgehende Analyse bei manchen Dateien, oberflächliche bei anderen
- Inkonsistente Kommentare: ein Muster wird in einer Datei bemängelt, in einer anderen jedoch akzeptiert
- Übersehene Bugs: offensichtliche Fehler werden aufgrund kognitiver Überlastung übersprungen

---

# Kapitel 9: Eskalation und menschliche Aufsicht (Human-in-the-Loop)

## 9.1 Wann an einen Menschen eskaliert werden sollte

**Eskalationsauslöser (klare Regeln):**

| Situation | Aktion |
|---|---|
| Der Kunde verlangt explizit „einen Vorgesetzten" | Sofort eskalieren; keinen eigenen Lösungsversuch unternehmen |
| Die Richtlinie deckt die Anfrage nicht ab | Eskalieren (z.B. Preisanpassung an einen Mitbewerber, wenn die Richtlinie dazu schweigt) |
| Der Agent kommt nicht weiter | Nach einer angemessenen Anzahl von Versuchen eskalieren |
| Finanzoperation oberhalb eines Schwellenwerts | Eskalieren (idealerweise über einen hook erzwungen, nicht per Prompt) |
| Mehrere Treffer bei der Kundensuche | Nach zusätzlichen Identifikatoren fragen; nicht raten |

**Was KEIN zuverlässiger Auslöser ist:**

| Unzuverlässige Methode | Warum sie versagt |
|---|---|
| Sentiment-Analyse | Die Stimmung des Kunden korreliert nicht mit der Komplexität des Falls |
| Selbsteinschätzung der Konfidenz durch das Modell (1–10) | Das Modell kann selbstbewusst falsch liegen; die Kalibrierung ist schlecht |
| Ein automatischer Klassifikator | Überkonstruktion; erfordert unter Umständen nicht vorhandene Trainingsdaten |

## 9.2 Eskalationsmuster

**Sofortige Eskalation:**

```
Customer: "I want to speak to a manager"
Agent: [immediately calls escalate_to_human]
NOT: "I can help with your issue, let me..."
```

**Eskalation nach einem Lösungsversuch:**

```
Customer: "My refrigerator broke two days after purchase"
Agent: [checks the order, offers a warranty replacement]
If the customer is not satisfied -> escalate
```

**Nuancierte Eskalation (anerkennen → lösen → bei Wiederholung eskalieren):**

```
Customer: "This is outrageous, I'm very unhappy with the quality!"
Agent: [acknowledges frustration] "I understand your frustration."
       [offers resolution] "I can offer a replacement or a refund."
Customer: "No, I want to talk to someone!"
Agent: [customer insists again -> immediate escalation]
```

Kernprinzip: Zuerst die Emotion anerkennen, dann eine konkrete Lösung vorschlagen und nur eskalieren, wenn der Kunde erneut den Wunsch nach einem Menschen äußert. Nicht bei der ersten Unzufriedenheitsäußerung eskalieren (das ist nicht dasselbe wie die Forderung nach einem Vorgesetzten).

**Eskalation bei einer Richtlinienlücke:**

```
Customer: "Competitor X has this item 30% cheaper—give me a discount"
Policy: covers price adjustments only on your own site
Agent: [escalates — policy does not cover competitor price matching]
```

## 9.3 Strukturierte Übergabeprotokolle

Bei einer Eskalation sollte der Agent einem Menschen eine strukturierte Zusammenfassung übergeben:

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

Der menschliche Bearbeiter hat keinen Zugriff auf das vollständige Gesprächsprotokoll — er sieht nur diese Zusammenfassung. Sie muss daher vollständig und in sich abgeschlossen sein.

## 9.4 Konfidenzkalibrierung und menschliche Aufsicht

Für Systeme zur Datenextraktion:

1. **Konfidenzwerte auf Feldebene:** Das Modell gibt für jedes extrahierte Feld einen Konfidenzwert aus
2. **Kalibrierung:** Verwendung gelabelter Validierungsdatensätze zur Feinabstimmung der Schwellenwerte
3. **Routing:**
   - Hohe Konfidenz + stabile Genauigkeit -> automatisierte Verarbeitung
   - Niedrige Konfidenz oder mehrdeutige Quellen -> menschliche Prüfung

**Geschichtete Zufallsstichprobe:**
- Auch bei Extraktionen mit hoher Konfidenz regelmäßig eine Stichprobe prüfen
- Eine aggregierte Genauigkeit von 97 % kann eine Fehlerquote von 40 % für einen bestimmten Dokumenttyp verbergen
- Genauigkeit nach Dokumenttyp und Feld analysieren, nicht nur insgesamt

---

# Kapitel 10: Fehlerbehandlung in Multi-Agenten-Systemen

## 10.1 Fehlerkategorien

| Kategorie | Beispiele | Wiederholbar | Agentenaktion |
|---|---|---|---|
| **Transient** | Timeout, 503, Netzwerkfehler | Ja | Wiederholung mit exponentiellem Backoff |
| **Validierung** | Ungültiges Eingabeformat, fehlendes Pflichtfeld | Nein (Eingabe korrigieren) | Anfrage anpassen und wiederholen |
| **Geschäftslogik** | Richtlinienverstoß, Schwellenwert überschritten | Nein | Dem Nutzer erklären; Alternative vorschlagen |
| **Berechtigung** | Zugriff verweigert | Nein | Eskalieren |

## 10.2 Anti-Patterns bei der Fehlerbehandlung

| Anti-Pattern | Problem | Korrekter Ansatz |
|---|---|---|
| Generischer Status „Suche nicht verfügbar" | Der Koordinator kann nicht entscheiden, wie er sich erholen soll | Fehlertyp, Anfrage, Teilergebnisse und Alternativen zurückgeben |
| Stille Unterdrückung (leeres Ergebnis = Erfolg) | Der Koordinator denkt, es gab keine Treffer, dabei war es ein Fehler | Zwischen „keine Ergebnisse" und „Suche fehlgeschlagen" unterscheiden |
| Abbruch des gesamten Workflows bei einem einzelnen Fehler | Alle Teilergebnisse gehen verloren | Mit Teilergebnissen fortfahren; Lücken kennzeichnen |
| Endlose Wiederholungsversuche innerhalb eines subagent | Latenz und Ressourcenverschwendung | Lokale Wiederherstellung (1–2 Versuche), danach an den Koordinator weitergeben |

## 10.3 Ein strukturierter subagent-Fehler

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

Dies liefert dem Koordinator die nötigen Informationen für die Entscheidung:
- Mit einer geänderten Anfrage wiederholen?
- Teilergebnisse verwenden?
- An einen anderen subagent delegieren?
- Ohne diesen Abschnitt fortfahren und die Lücke kennzeichnen?

## 10.4 Abdeckungsvermerke in der finalen Synthese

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

# Kapitel 11: Kontextmanagement in Produktivsystemen

## 11.1 Fakten in einen separaten Block extrahieren

Statt sich auf den Gesprächsverlauf zu verlassen (der bei der Zusammenfassung an Qualität verliert), werden die wichtigsten Fakten in einen strukturierten Block extrahiert:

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

Dieser Block sollte in jedem Prompt enthalten sein, unabhängig davon, wie der Verlauf zusammengefasst wird.

## 11.2 Tool-Ergebnisse kürzen

Wenn `lookup_order` 40+ Felder zurückgibt, für die aktuelle Aufgabe aber nur 5 benötigt werden:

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

Dies spart Kontext und reduziert Rauschen.

## 11.3 Positionsbewusste Eingabe

Kritische Informationen sollten unter Berücksichtigung des Lost-in-the-Middle-Effekts platziert werden:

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

## 11.4 Scratchpad-Dateien

Bei langen Untersuchungen kann der Agent wichtige Erkenntnisse in eine Scratchpad-Datei schreiben:

```
# investigation-scratchpad.md
## Key findings
- PaymentProcessor in src/payments/processor.ts inherits from BaseProcessor
- refund() is called from 3 places: OrderController, AdminPanel, CronJob
- External PaymentGateway API has a rate limit of 100 req/min
- Migration #47 added refund_reason (NOT NULL) — 2024-12-01
```

Wenn der Kontext an Qualität verliert (oder in einer neuen Sitzung), kann der Agent statt einer erneuten Recherche das Scratchpad konsultieren.

## 11.5 Delegation an subagents zum Schutz des Kontexts

```
Main agent: "Investigate dependencies of the payments module"
  -> Subagent (Explore): reads 15 files, traces imports
  -> Returns: "Payments depends on AuthService, OrderModel, and the external PaymentGateway API"

Main agent: keeps one line in context instead of 15 files
```

**Separate Kontextebene:**
In Multi-Agenten-Systemen arbeitet jeder subagent innerhalb eines begrenzten Kontextbudgets — er erhält nur die für seine Aufgabe erforderlichen Informationen. Der Koordinator fungiert als separate Kontextebene: Er aggregiert die Ausgaben der subagents, speichert den globalen Zustand und verteilt den Kontext. Dies verhindert „Kontext-Leckagen", bei denen ein Agent das Kontextfenster mit für andere irrelevanten Informationen füllt.

**Begrenzte Kontextbudgets für subagents:**
- Minimalen Kontext senden: eine konkrete Aufgabe + notwendige Daten
- Den subagent anweisen, strukturierte Ergebnisse statt Rohdatenauszüge zurückzugeben
- Die `tools`-Liste in der `AgentDefinition` des Subagents (oder `disallowedTools`) verwenden, um sein Tool-Set zu begrenzen — weniger Tools bedeuten weniger Ablenkung und geringere Kontextkosten

## 11.6 Strukturierte Zustandspersistenz (für die Wiederherstellung nach Abstürzen)

Jeder Agent exportiert seinen Zustand an einen bekannten Ort:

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

Der Koordinator lädt beim Fortsetzen ein Manifest:

```jsonc
// agent-state/manifest.json
{
  "web-search": "completed",
  "doc-analysis": "in_progress",
  "synthesis": "not_started"
}
```

---

# Kapitel 12: Herkunft (Provenance) bewahren

## 12.1 Das Problem des Attributionsverlusts

Beim Zusammenfassen von Ergebnissen aus mehreren Quellen kann die Verbindung „Aussage → Quelle" verloren gehen:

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

## 12.2 Umgang mit widersprüchlichen Daten

Wenn zwei Quellen unterschiedliche Werte liefern:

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

Nicht willkürlich einen Wert auswählen. Beide Werte mit Attribution beibehalten und die Entscheidung dem Koordinator überlassen.

## 12.3 Daten für eine korrekte Interpretation einbeziehen

Ohne Datumsangaben können zeitliche Unterschiede fälschlich als Widersprüche interpretiert werden:

```
Bad: "Source A says 10%, source B says 15%. Contradiction."
Good: "Source A (2023) says 10%, source B (2024) says 15%. Likely +5% growth over a year."
```

## 12.4 Darstellung nach Inhaltstyp

Nicht alles in ein einziges Format pressen:
- Finanzdaten -> Tabellen
- Nachrichten und Analysen -> Fließtext
- Technische Erkenntnisse -> strukturierte Listen
- Zeitreihen -> chronologische Reihenfolge

---

# Kapitel 13: Integrierte Tools von Claude Code

## 13.1 Referenz zur Tool-Auswahl

| Aufgabe | Tool | Beispiel |
|---|---|---|
| Dateien nach Name/Muster finden | **Glob** | `**/*.test.tsx`, `src/components/**/*.ts` |
| Innerhalb von Dateien suchen | **Grep** | Funktionsname, Fehlermeldung, Import |
| Eine Datei vollständig lesen | **Read** | Eine Datei zur Analyse laden |
| Eine neue Datei schreiben | **Write** | Eine Datei von Grund auf erstellen |
| Eine bestehende Datei präzise bearbeiten | **Edit** | Ein bestimmtes Snippet über einen eindeutigen Textabgleich ersetzen |
| Einen Shell-Befehl ausführen | **Bash** | git, npm, Tests ausführen, Build |

## 13.2 Inkrementelle Untersuchungsstrategie

Nicht alle Dateien auf einmal lesen. Das Verständnis schrittweise aufbauen:

```
1. Grep: find entry points (function definition, export)
2. Read: read the found files
3. Grep: find usages (import, calls)
4. Read: read consumer files
5. Repeat until you have a complete picture
```

## 13.3 Fallback: Read + Write statt Edit

Wenn Edit aufgrund eines nicht eindeutigen Textabgleichs fehlschlägt:
1. Read — den vollständigen Dateiinhalt laden
2. Den Inhalt programmatisch ändern
3. Write — die aktualisierte Version schreiben

---

# TEIL II: NOTIZEN ZU DEN PRÜFUNGSDOMÄNEN

---

# Domäne 1: Agentenarchitektur und -orchestrierung (27 %)

## 1.1 Agentenschleifen für autonome Aufgabenausführung entwerfen

### Wichtiges Wissen:
- Lebenszyklus der Agentenschleife: eine Anfrage an Claude senden, `stop_reason` prüfen (`"tool_use"` vs. `"end_turn"`), Tools ausführen, Ergebnisse für die nächste Iteration zurückgeben
- Tool-Ergebnisse werden an den Gesprächsverlauf angehängt, damit das Modell die nächste Aktion bestimmen kann
- Modellgesteuerte Entscheidungsfindung (Claude wählt das nächste Tool) vs. fest codierte Entscheidungsbäume

### Wichtige Fähigkeiten:
- Ablaufsteuerung: die Schleife fortsetzen, wenn `stop_reason = "tool_use"`, und bei `"end_turn"` stoppen
- Tool-Ergebnisse zwischen den Iterationen an den Kontext anhängen
- Zu vermeidende Anti-Patterns: den Assistententext auf Abschlusssignale hin parsen, willkürliche Iterationslimits als primären Stoppmechanismus verwenden

## 1.2 Multi-Agenten-Systeme orchestrieren (Koordinator–subagent)

### Wichtiges Wissen:
- Hub-and-Spoke-Architektur: Der Koordinator ist für die gesamte agentenübergreifende Kommunikation, Fehlerbehandlung und das Routing zuständig
- subagents arbeiten mit isoliertem Kontext — sie erben den Verlauf des Koordinators nicht automatisch
- Verantwortlichkeiten des Koordinators: Aufgabenzerlegung, Delegation, Aggregation der Ergebnisse, dynamische Auswahl der subagents
- Risiko einer zu engen Zerlegung durch den Koordinator

### Wichtige Fähigkeiten:
- Die Recherche-Abdeckung auf subagents aufteilen, um Duplizierung zu minimieren
- Iterative Verfeinerungsschleifen implementieren (der Koordinator bewertet die Synthese und verteilt Aufgaben neu)
- Die gesamte Kommunikation über den Koordinator leiten, um Beobachtbarkeit sicherzustellen

## 1.3 Subagent-Aufrufe, Kontextübergabe und Erzeugung konfigurieren

### Wichtiges Wissen:
- Das `Task`-Tool erzeugt subagents; `allowedTools` des Koordinators muss `"Task"` enthalten (`"Agent"` im aktuellen Claude Code und im Agent SDK)
- Der Kontext für den subagent muss explizit im Prompt enthalten sein; subagents erben den Kontext des übergeordneten Agenten nicht
- `AgentDefinition`-Konfiguration: Beschreibungen, System-Prompts, Tool-Einschränkungen
- Sitzungsverwaltung über `fork_session` zur Untersuchung von Alternativen

### Wichtige Fähigkeiten:
- Vollständige Ausgaben vorheriger Agenten in den Prompt des subagent aufnehmen
- Strukturierte Formate verwenden, um Daten bei der Kontextübergabe von Metadaten zu trennen
- Parallele subagents über mehrere `Task`-Aufrufe in einem einzigen Koordinator-Turn erzeugen
- Koordinator-Prompts in Bezug auf Ziele und Qualitätskriterien statt Schritt-für-Schritt-Anweisungen formulieren

## 1.4 Mehrstufige Workflows mit Durchsetzungs- und Übergabemustern implementieren

### Wichtiges Wissen:
- Der Unterschied zwischen **programmatischer Durchsetzung** (hooks, Vorbedingungen) und **Prompt-Steuerung** zur Ordnung eines Workflows
- Wenn deterministische Garantien erforderlich sind (z.B. Identitätsprüfung vor Finanzoperationen), reichen Prompts allein nicht aus
- Strukturierte Übergabeprotokolle bei der Eskalation (Kunden-ID, Grund, empfohlene Aktion)

### Wichtige Fähigkeiten:
- Programmatische Vorbedingungen, die nachgelagerte Aufrufe blockieren, bis vorherige Schritte abgeschlossen sind (z.B. `process_refund` blockieren, bis `get_customer` eine verifizierte ID zurückgibt)
- Mehrteilige Kundenanfragen in einzelne Punkte zerlegen
- Strukturierte Zusammenfassungen bei der Eskalation an einen Menschen erstellen

## 1.5 Agent-SDK-hooks zum Abfangen von Tool-Aufrufen und Normalisieren von Daten

### Wichtiges Wissen:
- hook-Muster (z.B. `PostToolUse`), um Tool-Ergebnisse abzufangen, bevor das Modell sie verarbeitet
- hooks, die ausgehende Aufrufe abfangen, um Compliance-Regeln durchzusetzen (z.B. Rückerstattungen oberhalb eines Schwellenwerts blockieren)
- hooks bieten **deterministische Garantien** im Vergleich zu Prompt-Anweisungen, die nur **probabilistische Einhaltung** bieten

### Wichtige Fähigkeiten:
- `PostToolUse`-hooks zur Normalisierung von Datenformaten (Unix-Timestamps, ISO 8601, numerische Statuscodes)
- Interception-hooks, um richtlinienwidrige Aktionen mit Weiterleitung zur Eskalation zu blockieren
- hooks statt Prompts wählen, wenn Geschäftsregeln eine garantierte Einhaltung erfordern

## 1.6 Strategien zur Aufgabenzerlegung für komplexe Workflows

### Wichtiges Wissen:
- **Feste Pipelines** (Prompt Chaining) vs. **dynamische adaptive Zerlegung** basierend auf Zwischenergebnissen
- Prompt Chaining: sequenzielle Schritte (jede Datei einzeln analysieren, dann einen Integrationsdurchgang ausführen)
- Adaptive Untersuchungspläne, die Teilaufgaben basierend auf den bisherigen Erkenntnissen generieren

### Wichtige Fähigkeiten:
- Prompt Chaining für vorhersehbare mehrteilige Reviews verwenden; dynamische Zerlegung für offene Untersuchungen verwenden
- Große Code-Reviews in eine Analyse pro Datei plus einen separaten dateiübergreifenden Integrationsdurchgang aufteilen
- Offene Aufgaben zerlegen: zuerst die Struktur kartieren, dann einen priorisierten Plan erstellen

## 1.7 Sitzungszustand, Fortsetzen und Forken

### Wichtiges Wissen:
- `--resume <session-name>` zum Fortsetzen benannter Sitzungen
- `fork_session` zum Erstellen unabhängiger Untersuchungszweige aus einem gemeinsamen Kontext
- Die Wichtigkeit, den Agenten beim Fortsetzen von Sitzungen über Dateiänderungen zu informieren
- Eine neue Sitzung mit einer strukturierten Zusammenfassung kann zuverlässiger sein als das Fortsetzen mit veralteten Ergebnissen

### Wichtige Fähigkeiten:
- `--resume` verwenden, um benannte Untersuchungssitzungen fortzusetzen
- `fork_session` verwenden, um Ansätze parallel zu vergleichen
- Zwischen Fortsetzen (Kontext noch aktuell) und einer neuen Sitzung (Ergebnisse veraltet) abwägen

---

# Domäne 2: Tool-Design und MCP-Integration (18 %)

## 2.1 Tool-Schnittstellen mit klaren Beschreibungen entwerfen

### Wichtiges Wissen:
- Tool-Beschreibungen sind der **primäre Mechanismus**, mit dem ein LLM Tools auswählt; minimale Beschreibungen führen zu unzuverlässiger Auswahl
- Die Wichtigkeit, Eingabeformate, Beispielanfragen, Randfälle und Anwendungsgrenzen einzubeziehen
- Mehrdeutige oder überlappende Beschreibungen führen zu Fehlleitung
- Die Formulierung des System-Prompts kann unbeabsichtigte Assoziationen mit Tools erzeugen

### Wichtige Fähigkeiten:
- Beschreibungen schreiben, die jedes Tool klar von ähnlichen Alternativen unterscheiden
- Tools umbenennen, um funktionale Überschneidungen zu beseitigen (z.B. `analyze_content` -> `extract_web_results`)
- Allzweck-Tools in spezialisierte Tools mit klaren Eingabe-/Ausgabeverträgen aufteilen

## 2.2 Strukturierte Fehlerantworten für MCP-Tools implementieren

### Wichtiges Wissen:
- Das `isError`-Flag in MCP-Tool-Antworten
- Der Unterschied zwischen **transienten Fehlern** (Timeouts), **Validierungsfehlern** (fehlerhafte Eingabe), **Geschäftsfehlern** (Richtlinienverstöße) und **Zugriffs-/Berechtigungsfehlern**
- Generische Fehler („Operation failed") verhindern korrekte Wiederherstellungsentscheidungen
- Der Unterschied zwischen wiederholbaren und nicht wiederholbaren Fehlern

### Wichtige Fähigkeiten:
- Strukturierte Metadaten wie `errorCategory` (transient/validation/permission), `isRetryable` und eine für Menschen lesbare Nachricht zurückgeben
- `retryable: false` für Verstöße gegen Geschäftsregeln mit klaren, nutzerseitigen Erklärungen verwenden
- Lokale Wiederherstellung innerhalb von subagents für transiente Fehler durchführen; nur nicht lösbare Fehler weitergeben
- Zugriffsfehler (Wiederholungsentscheidung) von gültigen leeren Ergebnissen (keine Treffer) unterscheiden

## 2.3 Tools auf Agenten verteilen und `tool_choice` konfigurieren

### Wichtiges Wissen:
- Zu viele Tools pro Agent (z.B. 18 statt 4–5) **verringern** die Zuverlässigkeit der Tool-Auswahl
- Agenten mit Tools außerhalb ihrer Spezialisierung neigen dazu, diese falsch einzusetzen
- Begrenzter Tool-Zugriff: nur rollenrelevante Tools plus eine begrenzte Menge rollenübergreifender Hilfswerkzeuge
- `tool_choice`: `"auto"`, `"any"` und erzwungene Tool-Auswahl (`{"type": "tool", "name": "..."}`)

### Wichtige Fähigkeiten:
- Das Tool-Set jedes subagent auf das für seine Rolle Relevante beschränken
- Allgemeine Tools durch eingeschränkte Alternativen ersetzen (z.B. `fetch_url` -> `load_document`)
- `tool_choice: "any"` verwenden, um einen Tool-Aufruf statt einer Textantwort zu garantieren
- Ein bestimmtes Tool erzwingen, um die Ausführungsreihenfolge sicherzustellen

## 2.4 MCP-Server in Claude Code und Agenten-Workflows integrieren

### Wichtiges Wissen:
- Geltungsbereich von MCP-Servern: Projekt (`.mcp.json`) für Teams vs. Nutzer (`~/.claude.json`) für Experimente
- Substitution von Umgebungsvariablen in `.mcp.json` (z.B. `${GITHUB_TOKEN}`) zur Verwaltung von Secrets
- Tools aller verbundenen MCP-Server werden bei der Verbindung erkannt und stehen gleichzeitig zur Verfügung
- MCP-Ressourcen als „Inhaltskataloge" (Aufgabenzusammenfassungen, Datenbankschemas), um explorative Tool-Aufrufe zu reduzieren

### Wichtige Fähigkeiten:
- Gemeinsam genutzte MCP-Server im Projekt in `.mcp.json` mit auf Umgebungsvariablen basierenden Tokens konfigurieren
- Persönliche/experimentelle Server in `~/.claude.json` belassen
- Für Standardintegrationen Community-MCP-Server gegenüber eigenen Servern bevorzugen

## 2.5 Integrierte Tools auswählen und anwenden (Read, Write, Edit, Bash, Grep, Glob)

### Wichtiges Wissen:
- **Grep**: Suche innerhalb von Dateiinhalten (Funktionsnamen, Fehlermeldungen, Imports)
- **Glob**: Dateien nach Name-/Erweiterungsmustern finden
- **Read/Write**: Operationen auf der gesamten Datei; **Edit**: präzise Änderungen über eindeutige Textabgleiche
- Wenn Edit aufgrund nicht eindeutiger Treffer fehlschlägt, auf Read + Write zurückgreifen

### Wichtige Fähigkeiten:
- Grep für die Inhaltssuche und Glob für die musterbasierte Dateisuche verwenden
- Verständnis schrittweise aufbauen: mit Grep Einstiegspunkte finden, dann mit Read Abläufe nachvollziehen
- Die Verwendung von Funktionen über Wrapper-Module hinweg nachverfolgen

---

# Domäne 3: Konfiguration und Workflows von Claude Code (20 %)

## 3.1 CLAUDE.md mit Hierarchie, Geltungsbereich und modularer Organisation konfigurieren

### Wichtiges Wissen:
- CLAUDE.md-Hierarchie: Nutzer (`~/.claude/CLAUDE.md`), Projekt (`.claude/CLAUDE.md` oder Root-`CLAUDE.md`) und Verzeichnisebene (CLAUDE.md in Unterverzeichnissen)
- Einstellungen auf Nutzerebene gelten nur für einen Nutzer und werden nicht über die Versionskontrolle geteilt
- `@path`-Syntax zum Referenzieren externer Dateien (z.B. `@./standards/coding-style.md`), um CLAUDE.md zu modularisieren
- Das Verzeichnis `.claude/rules/` für themenbezogene Regeldateien anstelle einer monolithischen CLAUDE.md
- Berechtigungsregeln in Einstellungsdateien (`permissions.allow` / `ask` / `deny`, ausgewertet deny → ask → allow) und Claude-Code-Hooks (`PreToolUse`, `PostToolUse`) erzwingen, worum CLAUDE.md nur bitten kann

### Wichtige Fähigkeiten:
- Hierarchieprobleme diagnostizieren (ein neues Teammitglied verpasst Anweisungen, weil sie auf Nutzerebene statt auf Projektebene liegen)
- `@path` (z.B. `@./standards/testing.md`) verwenden, um Standards selektiv in die CLAUDE.md jedes Pakets aufzunehmen
- Eine große CLAUDE.md in mehrere `.claude/rules/`-Dateien aufteilen (testing.md, api-conventions.md, deployment.md)
- Zwischen CLAUDE.md (eine Präferenz), einer Berechtigungsregel (ein Verbot) und einem Hook (eine Aktion, die jedes Mal laufen muss) wählen

## 3.2 Benutzerdefinierte Slash-Commands und Skills erstellen und konfigurieren

### Wichtiges Wissen:
- **Projektbefehle** in `.claude/commands/` (über Versionskontrolle geteilt) vs. **Nutzerbefehle** in `~/.claude/commands/`
- Skills in `.claude/skills/` mit `SKILL.md`-Frontmatter: `context: fork`, `allowed-tools`, `argument-hint`
- `context: fork` führt den Skill in einem isolierten subagent-Kontext aus, sodass er die Hauptsitzung nicht belastet
- Persönliche Skill-Varianten können unter anderen Namen in `~/.claude/skills/` abgelegt werden

### Wichtige Fähigkeiten:
- Projekt-Slash-Commands in `.claude/commands/` ablegen, damit das gesamte Team sie erhält
- `context: fork` verwenden, um Skills mit umfangreicher Ausgabe zu isolieren
- `allowed-tools` verwenden, um einzuschränken, welche Tools ein Skill nutzen darf
- `argument-hint` verwenden, um Entwickler zur Eingabe erforderlicher Parameter aufzufordern

## 3.3 Pfadspezifische Regeln für das bedingte Laden von Konventionen verwenden

### Wichtiges Wissen:
- `.claude/rules/`-Dateien können YAML-Frontmatter mit `paths` enthalten, um Regeln basierend auf Glob-Mustern zu aktivieren
- Pfadbezogene Regeln werden **nur** beim Bearbeiten passender Dateien geladen, was Kontext und Tokens spart
- Glob-basierte Pfadregeln können gegenüber CLAUDE.md auf Verzeichnisebene vorzuziehen sein, wenn Konventionen über viele Verzeichnisse hinweg gelten (z.B. Tests)

### Wichtige Fähigkeiten:
- `.claude/rules/`-Dateien mit `paths: ["terraform/**/*"]` erstellen, damit sie nur beim Arbeiten an passenden Dateien geladen werden
- Glob-Muster (`**/*.test.tsx`) verwenden, um Konventionen unabhängig vom Ort nach Dateityp anzuwenden
- Pfadspezifische Regeln gegenüber CLAUDE.md auf Verzeichnisebene bevorzugen, wenn Konventionen sich über die gesamte Codebasis erstrecken

## 3.4 Entscheiden, wann der Planungsmodus vs. die direkte Ausführung verwendet wird

### Wichtiges Wissen:
- **Planungsmodus**: für komplexe Aufgaben mit umfangreichen Änderungen, mehreren tragfähigen Ansätzen und architektonischen Entscheidungen
- **Direkte Ausführung**: für einfache, gut verstandene Änderungen (z.B. das Hinzufügen einer einzelnen Validierung)
- Der Planungsmodus ermöglicht eine sichere Erkundung der Codebasis, bevor Änderungen vorgenommen werden
- Der Explore-subagent isoliert umfangreiche Erkundungsausgaben

### Wichtige Fähigkeiten:
- Den Planungsmodus für Aufgaben mit architektonischen Konsequenzen verwenden (Microservices, Migrationen mit 45+ betroffenen Dateien)
- Direkte Ausführung für Fixes mit klarem Stacktrace und einer einzelnen Datei verwenden
- Den Explore-subagent verwenden, um die Erschöpfung des Kontextfensters bei mehrstufigen Aufgaben zu verhindern
- Ansätze kombinieren: Planung für die Erkundung, dann Ausführung für die Umsetzung

## 3.5 Iterative Verfeinerung für kontinuierliche Verbesserung

### Wichtiges Wissen:
- Konkrete Eingabe-/Ausgabebeispiele sind die wirksamste Methode, um Erwartungen zu kommunizieren
- **Testgetriebene Iteration**: zuerst Tests schreiben, dann basierend auf Fehlschlägen iterieren
- Das „Interview"-Muster: Claude stellt Fragen, um nicht offensichtliche Designüberlegungen aufzudecken
- Wann alle Probleme in einer Nachricht (voneinander abhängig) vs. sequenziell (unabhängig) bereitgestellt werden sollten

### Wichtige Fähigkeiten:
- 2–3 konkrete Eingabe-/Ausgabebeispiele bereitstellen, um Transformationsanforderungen zu klären
- Testsets mit erwartetem Verhalten, Randfällen und Leistungsanforderungen vor der Implementierung erstellen
- Das Interview-Muster verwenden, um Designaspekte aufzudecken (Cache-Invalidierung, Fehlerfälle)
- Konkrete Testfälle mit Beispieleingaben und erwarteten Ausgaben für Randfälle bereitstellen

## 3.6 Claude Code in CI/CD-Pipelines integrieren

### Wichtiges Wissen:
- Das Flag `-p` (oder `--print`) für den nicht interaktiven Modus in automatisierten Pipelines
- `--output-format json` und `--json-schema` für strukturierte Ausgabe in der CI
- CLAUDE.md liefert Projektkontext (Teststandards, Review-Kriterien) für CI-ausgelöstes Claude Code
- **Isolation des Sitzungskontexts**: Dieselbe Sitzung, die Code generiert hat, ist beim Review dieses Codes weniger effektiv als eine unabhängige Instanz
- `--max-turns` und `--max-budget-usd` begrenzen unbeaufsichtigte Läufe; `--system-prompt` ersetzt den Standard-Prompt, `--append-system-prompt` ergänzt ihn
- `REVIEW.md`: Repository-Anweisungen nur für das Code-Review, gelesen aus dem Base-Branch

### Wichtige Fähigkeiten:
- Claude Code in der CI mit `-p` ausführen, um ein Hängenbleiben bei interaktiven Eingaben zu vermeiden
- `--output-format json` + `--json-schema` für strukturierte Ergebnisse verwenden (z.B. Inline-PR-Kommentare)
- Vorherige Review-Ergebnisse beim erneuten Ausführen nach neuen Commits einbeziehen (nur neue/ungelöste Probleme melden)
- Teststandards und verfügbare Fixtures in CLAUDE.md dokumentieren, um die Qualität der Testgenerierung zu verbessern
- Bestehende Testdateien in den Kontext einbeziehen, wenn neue Tests generiert werden, um Duplizierung zu vermeiden und den Stil konsistent zu halten
- CI-Läufe mit `--max-turns` und `--max-budget-usd` deckeln
- Reine Review-Regeln in `REVIEW.md` ablegen und allgemeine Konventionen in CLAUDE.md belassen

---

# Domäne 4: Prompt Engineering und strukturierte Ausgabe (20 %)

## 4.1 Prompts mit expliziten Kriterien zur Verbesserung der Genauigkeit entwerfen

### Wichtiges Wissen:
- Explizite Kriterien sind wirksamer als vage Anweisungen (z.B. „Kommentare nur markieren, wenn sie dem Code widersprechen" statt „Genauigkeit der Kommentare prüfen")
- Allgemeine Hinweise wie „seien Sie konservativer" funktionieren schlechter als konkrete kategoriale Kriterien
- Die Auswirkung von Falsch-Positiven auf das Vertrauen der Entwickler: hohe Falsch-Positiv-Raten in manchen Kategorien untergraben das Vertrauen in genaue Kategorien

### Wichtige Fähigkeiten:
- Review-Kriterien definieren: was gemeldet werden soll (Bugs, Sicherheit) vs. was ignoriert werden soll (kleinere Stilfragen)
- Kategorien mit hoher Falsch-Positiv-Rate vorübergehend deaktivieren
- Explizite Schweregradkriterien mit Codebeispielen für jede Stufe definieren

## 4.2 Few-Shot-Prompting zur Verbesserung der Ausgabekonsistenz verwenden

### Wichtiges Wissen:
- Few-Shot-Beispiele sind die wirksamste Methode, um konsistent formatierte, umsetzbare Ausgaben zu erzeugen
- Few-Shot kann den Umgang mit mehrdeutigen Fällen demonstrieren (Tool-Auswahl, Lücken in der Testabdeckung)
- Few-Shot hilft dem Modell, auf neue Muster zu verallgemeinern, statt lediglich Vorgaben zu wiederholen
- Few-Shot kann Halluzinationen bei Extraktionsaufgaben reduzieren

### Wichtige Fähigkeiten:
- 2–4 gezielte Beispiele für mehrdeutige Szenarien mit Begründung bereitstellen
- Few-Shot-Beispiele einbeziehen, die das Ausgabeformat demonstrieren (Ort, Problem, Schweregrad, vorgeschlagene Lösung)
- Beispiele bereitstellen, die akzeptable Code-Muster von echten Problemen unterscheiden
- Beispiele für die korrekte Extraktion aus Dokumenten mit unterschiedlichen Strukturen bereitstellen

## 4.3 Strukturierte Ausgabe mit `tool_use` und JSON-Schemas durchsetzen

### Wichtiges Wissen:
- `tool_use` mit JSON-Schemas ist der zuverlässigste Weg, um schema-konforme Ausgaben zu garantieren und JSON-Syntaxfehler auszuschließen
- Mit `tool_choice: "auto"` kann das Modell Text zurückgeben; mit `"any"` muss es ein Tool aufrufen; eine erzwungene Auswahl legt ein bestimmtes Tool fest
- Strenge JSON-Schemas schließen Syntaxfehler aus, verhindern aber keine semantischen Fehler (Summen stimmen nicht; Werte in falschen Feldern)
- Schema-Design: Pflicht- vs. optionale Felder; Enums mit „other" plus einem Detail-String zur Erweiterbarkeit

### Wichtige Fähigkeiten:
- Extraktions-Tools mit JSON-Schemas definieren und Daten aus `tool_use`-Ergebnissen parsen
- `tool_choice: "any"` verwenden, um strukturierte Ausgabe zu garantieren, wenn mehrere Schemas existieren
- Einen bestimmten Tool-Aufruf erzwingen: `tool_choice: {"type": "tool", "name": "extract_metadata"}`
- Felder optional/nullable machen, wenn die Quelle die Information möglicherweise nicht enthält, um das Erfinden von Werten zu vermeiden
- Enum-Werte wie `"unclear"` und `"other"` plus Detailfelder für erweiterbare Kategorisierung verwenden

## 4.4 Validierung, Wiederholungen und Feedback-Schleifen für die Extraktionsqualität implementieren

### Wichtiges Wissen:
- Wiederholung mit Fehler-Feedback: konkrete Validierungsfehler in den Wiederholungs-Prompt einbeziehen, um Korrekturen zu steuern
- Wiederholungen sind wirkungslos, wenn die Information in der Quelle schlicht fehlt
- Design der Feedback-Schleife: das Muster nachverfolgen, das einen Befund ausgelöst hat (`detected_pattern`)
- Semantische Fehler (Summen stimmen nicht überein) vs. Syntaxfehler (durch `tool_use` behoben)

### Wichtige Fähigkeiten:
- Folge-Prompts mit dem Originaldokument, einer fehlerhaften Extraktion und konkreten Validierungsfehlern erstellen
- Erkennen, wann eine Wiederholung wirkungslos ist (die benötigte Information befindet sich nur in einem externen Dokument)
- `detected_pattern`-Felder in Befunde aufnehmen, um Falsch-Positive zu analysieren
- Selbstkorrektur entwerfen, indem sowohl `calculated_total` als auch `stated_total` extrahiert werden, um Abweichungen zu erkennen

## 4.5 Effiziente Batch-Verarbeitungsstrategien entwerfen

### Wichtiges Wissen:
- Message Batches API: 50 % Einsparung, Verarbeitungsfenster von bis zu 24 Stunden, keine Latenz-SLA-Garantien
- Batch-Verarbeitung eignet sich für nicht blockierende Aufgaben (nächtliche Berichte, Audits) und nicht für blockierende Aufgaben (Prüfungen vor dem Merge)
- Die Batch API unterstützt keine mehrstufigen Tool-Aufrufe innerhalb einer einzelnen Anfrage
- `custom_id`-Felder verknüpfen Anfrage und Antwort innerhalb von Batches

### Wichtige Fähigkeiten:
- Die synchrone API für blockierende Prüfungen verwenden; die Batch API für nächtliche/wöchentliche Arbeitslasten verwenden
- Den Batch-Einreichungsrhythmus basierend auf SLA-Anforderungen planen (z.B. 4-Stunden-Fenster für eine 30-Stunden-Garantie bei 24 Stunden Verarbeitungszeit)
- Fehler behandeln, indem nur fehlgeschlagene Dokumente erneut eingereicht werden (identifiziert über `custom_id`)
- Prompts anhand einer Stichprobe iterieren, bevor eine umfangreiche Verarbeitung ausgeführt wird

## 4.6 Multi-Instanz- und Multi-Pass-Review-Architekturen entwerfen

### Wichtiges Wissen:
- Grenzen der Selbstprüfung: Das Modell behält seinen Begründungskontext bei und stellt seine eigenen Entscheidungen seltener infrage
- Unabhängige Review-Instanzen (ohne Generierungskontext) finden subtile Probleme besser
- Multi-Pass-Review: lokale Analyse pro Datei plus ein dateiübergreifender Integrationsdurchgang, um Aufmerksamkeitsverdünnung zu vermeiden

### Wichtige Fähigkeiten:
- Eine zweite, unabhängige Claude-Instanz verwenden, um Änderungen ohne Generierungskontext zu prüfen
- Reviews über mehrere Dateien in Durchgänge pro Datei plus Integrationsdurchgänge für die dateiübergreifende Datenflussanalyse aufteilen
- Verifikationsdurchgänge mit selbsteingeschätzter Konfidenz verwenden, um Reviews kalibriert weiterzuleiten

---

# Domäne 5: Kontextmanagement und Zuverlässigkeit (15 %)

## 5.1 Gesprächskontext verwalten, um kritische Informationen zu erhalten

### Wichtiges Wissen:
- Risiken der fortschreitenden Zusammenfassung: Zahlenwerte, Prozentangaben und Datumsangaben werden zu vagen Zusammenfassungen verdichtet
- Lost-in-the-Middle-Effekt: Modelle verarbeiten Anfang und Ende langer Eingaben zuverlässig, können aber Erkenntnisse aus der Mitte übersehen
- Tool-Ausgaben können sich im Kontext unverhältnismäßig zu ihrer Relevanz anhäufen (40+ Felder, wenn nur 5 benötigt werden)
- Die Wichtigkeit, den vollständigen Gesprächsverlauf bei nachfolgenden API-Anfragen zu senden
- Gleitende Fenster über den Gesprächsverlauf und abgerufene Ergebnisse: die letzten Turns vollständig behalten, ältere zusammenfassen oder verwerfen
- Auch Tool-Definitionen belegen Kontext: Name, Beschreibung und Schema jedes Tools werden mit jeder Anfrage gesendet

### Wichtige Fähigkeiten:
- Transaktionale Fakten in einen dauerhaften „Case Facts"-Block außerhalb des zusammengefassten Verlaufs extrahieren
- Umfangreiche Tool-Ausgaben auf relevante Felder kürzen
- Wichtige Erkenntnisse an den Anfang aggregierter Daten mit expliziten Abschnittsüberschriften setzen
- Von subagents verlangen, Metadaten (Datumsangaben, Quellen) in strukturierten Ausgaben einzubeziehen
- Einem Agent nur die Tools geben, die seine Aufgabe braucht, um Kontext zu sparen und die Tool-Auswahl zu verbessern

## 5.2 Wirksame Eskalationsmuster entwerfen und Mehrdeutigkeit auflösen

### Wichtiges Wissen:
- Geeignete Eskalationsauslöser: explizite Anfrage nach einem Menschen, Richtlinienlücken/-ausnahmen, fehlender Fortschritt
- Sofortige Eskalation (explizite Anfrage) vs. Lösungsversuch (innerhalb des Aufgabenbereichs des Agenten)
- Sentiment-Analyse und Selbsteinschätzungen der Modellkonfidenz sind unzuverlässige Indikatoren für die Fallkomplexität
- Mehrere Kundentreffer erfordern die Nachfrage nach zusätzlichen Identifikatoren statt heuristischem Raten

### Wichtige Fähigkeiten:
- Explizite Eskalationskriterien mit Few-Shot-Beispielen im System-Prompt
- Explizite Anfragen nach einem Menschen sofort ohne weitere Untersuchung ausführen
- Eskalieren, wenn die Richtlinie für eine bestimmte Anfrage mehrdeutig ist oder schweigt
- Bei mehreren Treffern in Tool-Ergebnissen nach zusätzlichen Identifikatoren fragen

## 5.3 Strategien zur Fehlerweitergabe in Multi-Agenten-Systemen implementieren

### Wichtiges Wissen:
- Strukturierter Fehlerkontext (Fehlertyp, Anfrage, Teilergebnisse, Alternativen) ermöglicht eine intelligentere Wiederherstellung durch den Koordinator
- Zugriffsfehler (Timeouts erfordern eine Wiederholungsentscheidung) von gültigen leeren Ergebnissen (keine Treffer) unterscheiden
- Generische Fehlerstatus („Suche nicht verfügbar") verbergen wertvollen Kontext vor dem Koordinator
- Stille Unterdrückung oder der Abbruch des gesamten Workflows bei einem einzelnen Fehler sind beides Anti-Patterns

### Wichtige Fähigkeiten:
- Strukturierten Fehlerkontext zurückgeben: Fehlertyp, was versucht wurde, Teilergebnisse, mögliche Alternativen
- Zugriffsfehler von gültigen leeren Ergebnissen unterscheiden
- Lokale Wiederherstellung in subagents für transiente Fehler durchführen; nur nicht behebbare Fehler mit Teilergebnissen weitergeben
- Abdeckung in der Synthese kennzeichnen: was gut belegt ist vs. wo Lücken bestehen

## 5.4 Kontext bei der Untersuchung großer Codebasen effizient verwalten

### Wichtiges Wissen:
- Kontextverschlechterung in langen Sitzungen: Das Modell beginnt, instabile Antworten zu produzieren und auf „typische Muster" statt auf konkrete Klassen zu verweisen
- Scratchpad-Dateien bewahren wichtige Erkenntnisse über Kontextgrenzen hinweg
- Die Delegation an subagents isoliert umfangreiche Erkundungsausgaben
- Strukturierte Zustandspersistenz ermöglicht die Wiederherstellung nach Abstürzen

### Wichtige Fähigkeiten:
- subagents für konkrete Fragen erzeugen, während die übergeordnete Koordination im Hauptagenten bleibt
- Scratchpad-Dateien verwenden, um wichtige Erkenntnisse zu speichern und später darauf zu verweisen
- Wichtige Erkenntnisse zusammenfassen, bevor subagents für die nächste Phase erzeugt werden
- `/compact` verwenden, um die Kontextnutzung bei langen Untersuchungen zu reduzieren

## 5.5 Workflows mit menschlicher Aufsicht und Konfidenzkalibrierung entwerfen

### Wichtiges Wissen:
- Aggregierte Kennzahlen (z.B. 97 % Gesamtgenauigkeit) können eine schlechte Leistung bei bestimmten Dokumenttypen oder Feldern verdecken
- Geschichtete Zufallsstichproben messen Fehlerraten bei Extraktionen mit hoher Konfidenz
- Kalibrierung der Konfidenz auf Feldebene anhand gelabelter Validierungsdatensätze
- Genauigkeit nach Dokumenttyp und Feldsegment validieren, bevor automatisiert wird

### Wichtige Fähigkeiten:
- Geschichtete Zufallsstichproben implementieren, um neue Fehlermuster zu erkennen
- Genauigkeit nach Dokumenttyp und Feld analysieren, um eine stabile Leistung zu validieren
- Konfidenzwerte auf Feldebene ausgeben und Prüfschwellenwerte anhand gelabelter Daten kalibrieren
- Extraktionen mit niedriger Konfidenz oder mehrdeutigen Quellen zur menschlichen Prüfung weiterleiten

## 5.6 Herkunft bewahren und Unsicherheit bei der Synthese aus mehreren Quellen handhaben

### Wichtiges Wissen:
- Die Attribution geht bei der Zusammenfassung verloren, wenn die Zuordnung „Aussage → Quelle" nicht bewahrt wird
- Strukturierte Zuordnungen müssen während der Aggregation erhalten bleiben
- Widersprüchliche Statistiken behandeln, indem Konflikte mit Attribution gekennzeichnet werden, statt willkürlich einen Wert auszuwählen
- Veröffentlichungs-/Erhebungsdaten einbeziehen, um zu vermeiden, dass zeitliche Unterschiede als Widersprüche fehlgedeutet werden

### Wichtige Fähigkeiten:
- Von subagents verlangen, Zuordnungen „Aussage → Quelle" auszugeben (URL, Dokumentname, Zitate)
- Berichte so strukturieren, dass gesicherte Erkenntnisse von umstrittenen getrennt werden
- Widersprüchliche Werte mit Anmerkungen bewahren und dem Koordinator zur Klärung übergeben
- Veröffentlichungsdaten für eine korrekte zeitliche Interpretation einbeziehen
- Inhalte nach Typ darstellen: Finanzdaten als Tabellen, Nachrichten als Fließtext, technische Erkenntnisse als strukturierte Listen

---

# Praktische Übungen

## Übung 1: Multi-Tool-Agent mit Eskalationslogik

**Ziel:** Eine Agent-Schleife mit Tool-Integration, strukturierter Fehlerbehandlung und Eskalation entwerfen.

**Schritte:**
1. 3–4 MCP-Tools mit detaillierten Beschreibungen definieren (zwei ähnliche Tools einbeziehen, um die Tool-Auswahl zu testen)
2. Eine Agent-Schleife implementieren, die `stop_reason` prüft (`"tool_use"` / `"end_turn"`)
3. Strukturierte Fehlerantworten hinzufügen: `errorCategory`, `isRetryable`, Beschreibung
4. Einen Interceptor-Hook implementieren, der Operationen oberhalb eines Schwellenwerts blockiert und zur Eskalation weiterleitet
5. Mit Anfragen mit mehreren Aspekten testen

**Domänen:** 1 (Agentenarchitektur), 2 (Tools und MCP), 5 (Kontext und Zuverlässigkeit)

---

## Übung 2: Claude Code für die Teamentwicklung konfigurieren

**Ziel:** CLAUDE.md, benutzerdefinierte Befehle, pfadspezifische Regeln und MCP-Server konfigurieren.

**Schritte:**
1. Eine projektbezogene CLAUDE.md mit universellen Standards erstellen
2. `.claude/rules/`-Dateien mit YAML-Frontmatter für verschiedene Codebereiche erstellen (`paths: ["src/api/**/*"]`, `paths: ["**/*.test.*"]`)
3. Einen Projekt-Skill unter `.claude/skills/` mit `context: fork` und `allowed-tools` erstellen
4. Einen MCP-Server in `.mcp.json` mit Umgebungsvariablen konfigurieren + eine persönliche Überschreibung in `~/.claude.json`
5. Planungsmodus vs. direkte Ausführung bei Aufgaben unterschiedlicher Komplexität testen

**Domänen:** 3 (Claude-Code-Konfiguration), 2 (Tools und MCP)

---

## Übung 3: Pipeline zur strukturierten Datenextraktion

**Ziel:** JSON-Schemas, `tool_use` für strukturierte Ausgabe, Validierungs-/Wiederholungsschleifen, Batch-Verarbeitung.

**Schritte:**
1. Ein Extraktions-Tool mit einem JSON-Schema definieren (erforderliche/optionale Felder, Enums mit „other“, nullable Felder)
2. Eine Validierungsschleife erstellen: bei Fehler mit dem Dokument, der falschen Extraktion und dem spezifischen Validierungsfehler wiederholen
3. Few-Shot-Beispiele für Dokumente mit unterschiedlichen Strukturen hinzufügen
4. Batch-Verarbeitung über die Message Batches API verwenden: 100 Dokumente, Fehler über `custom_id` behandeln
5. An Menschen weiterleiten: Konfidenzwerte auf Feldebene, Dokumenttyp-Analyse

**Domänen:** 4 (Prompt Engineering), 5 (Kontext und Zuverlässigkeit)

---

## Übung 4: Entwurf und Debugging einer Multi-Agent-Rechercheystem-Pipeline

**Ziel:** Subagent-Orchestrierung, Kontextweitergabe, Fehlerweitergabe, Synthese mit Quellenverfolgung.

**Schritte:**
1. Ein Koordinator mit 2+ Subagents (`allowedTools` enthält `"Agent"`, im Exam Guide `"Task"` genannt; Kontext wird explizit in Prompts übergeben)
2. Subagents parallel über mehrere `Task`-Aufrufe in einer einzigen Antwort ausführen
3. Strukturierte Subagent-Ausgabe verlangen: Aussage, Zitat, Quell-URL, Veröffentlichungsdatum
4. Ein Subagent-Timeout simulieren: strukturierten Fehlerkontext an den Koordinator zurückgeben und mit Teilergebnissen fortfahren
5. Mit widersprüchlichen Daten testen: beide Werte mit Zuordnung bewahren; bestätigte von umstrittenen Befunden trennen

**Domänen:** 1 (Agentenarchitektur), 2 (Tools und MCP), 5 (Kontext und Zuverlässigkeit)

---

# Anhang: Technologien und Konzepte

| Technologie | Wichtige Aspekte |
|---|---|
| **Claude Agent SDK** | AgentDefinition, Agent-Schleifen, `stop_reason`, Hooks (PostToolUse), Erzeugen von Subagents über Task (jetzt das Agent-Tool), `allowedTools` |
| **Model Context Protocol (MCP)** | MCP-Server, Tools, Ressourcen, `isError`, Tool-Beschreibungen, `.mcp.json`, Umgebungsvariablen |
| **Claude Code** | CLAUDE.md-Hierarchie, `.claude/rules/` mit Glob-Mustern, `.claude/commands/`, `.claude/skills/` mit SKILL.md, Planungsmodus, `/compact`, `--resume`, `fork_session`, Berechtigungsregeln, Hooks in den Einstellungen, `REVIEW.md` |
| **Claude Code CLI** | `-p` / `--print` für nicht-interaktiven Modus, `--output-format json`, `--json-schema`, `--max-turns`, `--max-budget-usd`, `--system-prompt`, `--append-system-prompt`, `--fork-session` |
| **Claude API** | `tool_use` mit JSON-Schemas, `tool_choice` ("auto"/"any"/erzwungen/"none"), `stop_reason`, `max_tokens`, System-Prompts |
| **Message Batches API** | 50 % Einsparung, bis zu 24-Stunden-Fenster, `custom_id`, kein mehrstufiges Tool-Calling |
| **JSON Schema** | Erforderlich vs. optional, nullable Felder, Enum-Typen, „other“ + Detail, Strict Mode |
| **Pydantic** | Schema-Validierung, semantische Fehler, Validierungs-/Wiederholungsschleifen |
| **Eingebaute Tools** | Read, Write, Edit, Bash, Grep, Glob — Zweck und Auswahlkriterien |
| **Few-Shot Prompting** | Gezielte Beispiele für mehrdeutige Situationen, Generalisierung auf neue Muster |
| **Prompt Chaining** | Sequenzielle Zerlegung in fokussierte Durchgänge |
| **Kontextfenster** | Token-Budgets, progressive Zusammenfassung, „Lost in the Middle“, Scratchpad-Dateien, gleitende Fenster, Größe der Tool-Definitionen |
| **Sitzungsverwaltung** | Resume, `fork_session`, benannte Sitzungen, Kontextisolation |
| **Konfidenzkalibrierung** | Bewertung auf Feldebene, Kalibrierung auf gekennzeichneten Datensätzen, geschichtete Stichproben |

---

# Themen außerhalb des Prüfungsumfangs

Die folgenden angrenzenden Themen sind **NICHT** Teil der Prüfung:

- Feinabstimmung (Fine-Tuning) von Claude-Modellen oder Training eigener Modelle
- Authentifizierung, Abrechnung oder Kontoverwaltung der Claude API
- Detaillierte Implementierung in bestimmten Programmiersprachen oder Frameworks (über das für Tool-/Schema-Konfiguration Nötige hinaus)
- Bereitstellung oder Hosting von MCP-Servern (Infrastruktur, Netzwerk, Container-Orchestrierung)
- Claudes interne Architektur, Trainingsprozess oder Modellgewichte
- Constitutional AI, RLHF oder Safety-Training-Methodiken
- Embedding-Modelle oder Implementierungsdetails von Vektordatenbanken
- Computer Use (Browser-Automatisierung, Desktop-Interaktion)
- Bildanalysefähigkeiten (Vision)
- Streaming API oder Server-Sent Events
- Rate Limiting, Kontingente oder detaillierte API-Kostenberechnungen
- OAuth, API-Key-Rotation oder Details zu Authentifizierungsprotokollen
- Cloud-anbieterspezifische Konfigurationen (AWS, GCP, Azure)
- Leistungsbenchmarks oder Modellvergleichsmetriken
- Implementierungsdetails von Prompt-Caching (über das Wissen um dessen Existenz hinaus)
- Token-Zählalgorithmen oder Tokenisierungsdetails

---

# Vorbereitungsempfehlungen

1. **Einen Agenten mit dem Claude Agent SDK bauen** — eine vollständige Agent-Schleife mit Tool-Calling, Fehlerbehandlung und Sitzungsverwaltung implementieren. Subagents und explizite Kontextweitergabe üben.

2. **Claude Code für ein echtes Projekt konfigurieren** — CLAUDE.md-Hierarchie, pfadspezifische Regeln in `.claude/rules/`, Skills mit `context: fork` und `allowed-tools` sowie MCP-Server-Integration verwenden.

3. **MCP-Tools entwerfen und testen** — Beschreibungen schreiben, die ähnliche Tools unterscheiden, strukturierte Fehler mit Kategorien und Retry-Flags zurückgeben und gegen mehrdeutige Benutzeranfragen testen.

4. **Eine Datenextraktions-Pipeline bauen** — `tool_use` mit JSON-Schemas, Validierungs-/Wiederholungsschleifen, optionalen/nullable Feldern und Batch-Verarbeitung über die Message Batches API verwenden.

5. **Prompt Engineering üben** — Few-Shot-Beispiele für mehrdeutige Szenarien, explizite Überprüfungskriterien und mehrstufige Architekturen für große Codeüberprüfungen hinzufügen.

6. **Kontextmanagement-Muster studieren** — Fakten aus umfangreichen Ausgaben extrahieren, Scratchpad-Dateien verwenden und die Entdeckung an Subagents delegieren, um Kontextgrenzen zu handhaben.

7. **Eskalation und menschliche Aufsicht (Human-in-the-Loop) verstehen** — wann eskaliert werden soll (Richtlinienlücken, expliziter Benutzerwunsch, Unfähigkeit, Fortschritte zu erzielen) und konfidenzbasierte Routing-Workflows.

8. **Eine Übungsprüfung ablegen**, bevor Sie die echte Prüfung machen. Sie verwendet dieselben Szenarien und dasselbe Format.

---

<!-- claude-guides-cta -->
> **Online üben:** kostenlose Übungsfragen und Probeprüfungen mit Zeitlimit für alle fünf Claude-Zertifizierungen auf [claude-guides.com](https://claude-guides.com/de/?utm_source=github&utm_medium=study_guide&utm_campaign=guide_de)
