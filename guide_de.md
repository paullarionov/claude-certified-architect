# Claude Certified Architect — Foundations-Zertifizierung

## Studienleitfaden (basierend auf dem offiziellen Exam Guide)

<!-- claude-guides-cta -->
> **Online üben:** kostenlose Übungsfragen und Probeprüfungen mit Zeitlimit für alle fünf Claude-Zertifizierungen auf [claude-guides.com](https://claude-guides.com/de/) · [Praxistest mit 60 Fragen](https://claude-guides.com/practice/?lang=de#/ccar-f-practical)

---

## Einführung

Die Zertifizierung **Claude Certified Architect — Foundations** bestätigt, dass eine Fachperson fundierte Kompromissentscheidungen bei der Implementierung realer, auf Claude basierender Lösungen treffen kann. Die Prüfung testet grundlegendes Wissen zu Claude Code, dem Claude Agent SDK, der Claude API und dem Model Context Protocol (MCP) – den Kerntechnologien für den Aufbau produktiver Anwendungen mit Claude.

Die Prüfungsfragen basieren auf realistischen Praxisszenarien: dem Aufbau agentischer Systeme für den Kundensupport, dem Design von Multi-Agent-Rechercheverfahren (Pipelines), der Integration von Claude Code in CI/CD, der Entwicklung von Produktivitätswerkzeugen für Entwickler sowie der Extraktion strukturierter Daten aus unstrukturierten Dokumenten.

---

## Zielgruppe

Die ideale Zielgruppe sind Solution Architects, die produktive Anwendungen mit Claude entwerfen und ausliefern. Empfohlen werden mindestens 6 Monate praktische Erfahrung mit:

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
| Szenarien | 4 von 8 möglichen (zufällig ausgewählt) |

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

### Szenario 7: Architekturmuster für konversationelle KI
Du entwirfst mehrstufige (Multi-Turn) Konversationssysteme, die Folgendes abdecken: Verwaltung des Kontextfensters, Beibehaltung von Anweisungen über mehrere Turns hinweg, Speicherstrategien, Tool-Design für eine sichere Ausführung sowie den Umgang mit mehrdeutigen oder widersprüchlichen Nutzereingaben.

### Szenario 8: Agentische KI-Tools *(Inhalt fehlt noch — hilf mit, ihn zu ergänzen!)*
Dieses Szenario wurde von Prüfungskandidaten gemeldet, ist in diesem Leitfaden aber noch nicht abgedeckt.

---

# Offizielle Dokumentation

| Ressource | URL |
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
- `model` — Modellauswahl (`claude-opus-4-6`, `claude-sonnet-4-6`, `claude-haiku-4-5`)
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

> Dokumentation: [Tool Use](https://platform.claude.com/docs/en/build-with-claude/tool-use)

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

## 2.4 JSON-Schemas für strukturierte Ausgabe

Die Verwendung von `tool_use` mit JSON-Schemas ist der **zuverlässigste** Weg, strukturierte Ausgaben von Claude zu erhalten. Dabei gilt:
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

> Dokumentation: [Agent SDK](https://platform.claude.com/docs/en/agent-sdk/overview) | [Hooks](https://platform.claude.com/docs/en/agent-sdk/hooks) | [Subagents](https://platform.claude.com/docs/en/agent-sdk/subagents) | [Sessions](https://platform.claude.com/docs/en/agent-sdk/sessions)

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
agent = AgentDefinition(
    name="customer_support",
    description="Handles customer requests for returns and order issues",
    system_prompt="You are a customer support agent...",
    allowed_tools=["get_customer", "lookup_order", "process_refund", "escalate_to_human"],
    # For a coordinator:
    # allowed_tools=["Task", "get_customer", ...]
)
```

**Wichtige Parameter:**
- `name` / `description` — Identifikation und Beschreibung des Agents
- `system_prompt` — System-Prompt mit Anweisungen
- `allowed_tools` — Liste der erlaubten Tools (Prinzip der geringsten Rechte)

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

```python
# The coordinator's allowedTools must include "Task"
coordinator_agent = AgentDefinition(
    allowed_tools=["Task", "get_customer"]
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
@hook("PostToolUse")
def normalize_dates(tool_result):
    # Convert Unix timestamp -> ISO 8601
    # Convert "Mar 5, 2025" -> "2025-03-05"
    return normalized_result
```

**Der Hook zum Abfangen ausgehender Aufrufe** blockiert Aktionen, die gegen Richtlinien verstoßen:

```python
# Example: block refunds above $500
@hook("PreToolUse")
def enforce_refund_limit(tool_call):
    if tool_call.name == "process_refund" and tool_call.args.amount > 500:
        return redirect_to_escalation(tool_call)
```

**Wesentlicher Unterschied: Hooks vs. Prompt-Anweisungen**

| Attribut | Hooks | Prompt-Anweisungen |
|---|---|---|
| Garantie | **Deterministisch** (100 %) | **Probabilistisch** (>90 %, nicht 100 %) |
| Wann verwenden | Kritische Geschäftsregeln, Finanztransaktionen, Compliance | Allgemeine Präferenzen, Empfehlungen, Formatierung |
| Beispiel | Rückerstattungen > 500 $ blockieren | „Versuche zunächst, das Problem selbst zu lösen, bevor du eskalierst" |

**Regel:** Wenn ein Fehler finanzielle, rechtliche oder sicherheitsrelevante Konsequenzen hat — verwende Hooks, keine Prompts.

# Kapitel 4: Model Context Protocol (MCP)

> Dokumentation: [MCP](https://modelcontextprotocol.io/) | [Tools](https://modelcontextprotocol.io/docs/concepts/tools) | [Resources](https://modelcontextprotocol.io/docs/concepts/resources) | [Servers](https://modelcontextprotocol.io/docs/concepts/servers)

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

**Wichtige Punkte:**
- `.mcp.json` liegt im Projekt-Root und wird versioniert
- Umgebungsvariablen (`${GITHUB_TOKEN}`) werden für Secrets verwendet — die Tokens selbst werden nicht committet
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
  "content": {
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
  "content": "Operation failed"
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
- Die maximale Verschachtelungstiefe für Importe beträgt 5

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
- Eine Regel wird **nur** geladen, wenn Claude Code eine Datei bearbeitet, die dem `paths`-Muster entspricht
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
- Öffnet die Datei `CLAUDE.md` zur Bearbeitung, sodass Notizen, Präferenzen und Kontext gespeichert werden können
- Informationen bleiben über Sitzungen hinweg erhalten und werden beim Start automatisch geladen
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
claude -p "Review this PR" --output-format json --json-schema '{"type":"object",...}'
```

- `--output-format json` — Ausgabe in JSON
- `--json-schema` — Ausgabe gegen ein Schema validieren
- Das Ergebnis kann geparst werden, um automatisch Inline-Kommentare im PR zu posten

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

**Wann eine neue Sitzung statt einer Fortsetzung gestartet werden sollte:**
- Tool-Ergebnisse sind veraltet (Dateien haben sich geändert)
- Es ist viel Zeit vergangen und der Kontext hat an Qualität verloren
- Ein Neustart mit "Hier ist eine kurze Zusammenfassung dessen, was wir gefunden haben: …" ist besser als eine Fortsetzung mit alten Tool-Daten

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

> Dokumentation: [Message Batches](https://platform.claude.com/docs/en/build-with-claude/message-batches)

## 7.1 Überblick

Die Message Batches API erlaubt es, Batches von Anfragen zur asynchronen Verarbeitung einzureichen:

| Attribut | Wert |
|---|---|
| Ersparnis | **50 %** im Vergleich zu synchronen Aufrufen |
| Verarbeitungsfenster | Bis zu **24 Stunden** (keine Latenz-SLA-Garantie) |
| Mehrstufiger Tool-Aufruf (Multi-Turn) | **Nicht unterstützt** (eine Anfrage = eine Antwort) |
| Korrelation | Feld `custom_id` zur Verknüpfung von Anfrage und Antwort |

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
- `allowedTools` verwenden, um das Tool-Set des subagent zu begrenzen — weniger Tools bedeuten weniger Ablenkung und geringere Kontextkosten

## 11.6 Strukturierte Zustandspersistenz (für die Wiederherstellung nach Abstürzen)

Jeder Agent exportiert seinen Zustand an einen bekannten Ort:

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

Der Koordinator lädt beim Fortsetzen ein Manifest:

```json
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
- Das `Task`-Tool erzeugt subagents; `allowedTools` des Koordinators muss `"Task"` enthalten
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

### Wichtige Fähigkeiten:
- Hierarchieprobleme diagnostizieren (ein neues Teammitglied verpasst Anweisungen, weil sie auf Nutzerebene statt auf Projektebene liegen)
- `@path` (z.B. `@./standards/testing.md`) verwenden, um Standards selektiv in die CLAUDE.md jedes Pakets aufzunehmen
- Eine große CLAUDE.md in mehrere `.claude/rules/`-Dateien aufteilen (testing.md, api-conventions.md, deployment.md)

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

### Wichtige Fähigkeiten:
- Claude Code in der CI mit `-p` ausführen, um ein Hängenbleiben bei interaktiven Eingaben zu vermeiden
- `--output-format json` + `--json-schema` für strukturierte Ergebnisse verwenden (z.B. Inline-PR-Kommentare)
- Vorherige Review-Ergebnisse beim erneuten Ausführen nach neuen Commits einbeziehen (nur neue/ungelöste Probleme melden)
- Teststandards und verfügbare Fixtures in CLAUDE.md dokumentieren, um die Qualität der Testgenerierung zu verbessern
- Bestehende Testdateien in den Kontext einbeziehen, wenn neue Tests generiert werden, um Duplizierung zu vermeiden und den Stil konsistent zu halten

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

### Wichtige Fähigkeiten:
- Transaktionale Fakten in einen dauerhaften „Case Facts"-Block außerhalb des zusammengefassten Verlaufs extrahieren
- Umfangreiche Tool-Ausgaben auf relevante Felder kürzen
- Wichtige Erkenntnisse an den Anfang aggregierter Daten mit expliziten Abschnittsüberschriften setzen
- Von subagents verlangen, Metadaten (Datumsangaben, Quellen) in strukturierten Ausgaben einzubeziehen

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

# Beispielhafte Prüfungsfragen mit Erklärungen

## Frage 1 (Szenario: Kundensupport-Agent)

**Situation:** Daten zeigen, dass der Agent in 12 % der Fälle `get_customer` überspringt und `lookup_order` nur mit dem Namen des Kunden aufruft, was zu falschen Rückerstattungen führt.

**Welche Änderung ist am wirksamsten?**

- A) Eine programmatische Vorbedingung hinzufügen, die `lookup_order` und `process_refund` blockiert, bis eine ID von `get_customer` bezogen wurde **[CORRECT]**
- B) Den System-Prompt verbessern
- C) Few-Shot-Beispiele hinzufügen
- D) Einen Routing-Klassifikator implementieren

**Warum A:** Wenn kritische Geschäftslogik eine bestimmte Tool-Reihenfolge erfordert, bietet Software **deterministische Garantien**, die promptbasierte Ansätze (B, C) nicht liefern können. D adressiert Verfügbarkeit, nicht die Tool-Reihenfolge.

---

## Frage 2 (Szenario: Kundensupport-Agent)

**Situation:** Der Agent ruft bei bestellungsbezogenen Fragen häufig `get_customer` statt `lookup_order` auf. Die Tool-Beschreibungen sind minimal und ähnlich.

**Was ist der erste Schritt?**

- A) Few-Shot-Beispiele
- B) Die Beschreibung jedes Tools um Eingabeformate, Beispiele und Grenzen erweitern **[CORRECT]**
- C) Eine Routing-Schicht hinzufügen
- D) Die Tools zusammenführen

**Warum B:** Tool-Beschreibungen sind der primäre Auswahlmechanismus des Modells. Dies ist die Korrektur mit dem geringsten Aufwand und der größten Wirkung. A fügt Tokens hinzu, ohne die Grundursache zu beheben. C ist Overengineering. D erfordert mehr Aufwand, als gerechtfertigt ist.

---

## Frage 3 (Szenario: Kundensupport-Agent)

**Situation:** Der Agent löst nur 55 % der Anliegen bei einem Ziel von 80 %. Er eskaliert einfache Fälle und versucht, komplexe Richtlinien-Ausnahmen eigenständig zu behandeln.

**Wie verbessern Sie die Kalibrierung?**

- A) Explizite Eskalationskriterien mit Few-Shot-Beispielen hinzufügen **[CORRECT]**
- B) Selbstbewertetes Konfidenzniveau (1–10) mit automatischer Eskalation
- C) Ein separater, auf historischen Daten trainierter Klassifikator
- D) Sentiment-Analyse

**Warum A:** Dies adressiert direkt die Grundursache — unklare Entscheidungsgrenzen. B ist unzuverlässig (das Modell kann selbstbewusst falsch liegen). C ist Overengineering. D löst ein anderes Problem (Stimmung != Komplexität).

---

## Frage 4 (Szenario: Codegenerierung mit Claude Code)

**Situation:** Sie benötigen einen benutzerdefinierten `/review`-Befehl für die Standard-Codeüberprüfung, der dem gesamten Team beim Klonen des Repositorys zur Verfügung steht.

**Wo sollten Sie die Befehlsdatei erstellen?**

- A) `.claude/commands/` im Projekt-Repository **[CORRECT]**
- B) `~/.claude/commands/`
- C) Root-`CLAUDE.md`
- D) `.claude/config.json`

**Warum A:** Projektbefehle, die in `.claude/commands/` gespeichert sind, werden versioniert und stehen automatisch allen zur Verfügung. B ist für persönliche Befehle. C ist für Anweisungen, nicht für Befehlsdefinitionen. D existiert nicht.

---

## Frage 5 (Szenario: Codegenerierung mit Claude Code)

**Situation:** Sie müssen einen Monolithen in Microservices umstrukturieren (Dutzende Dateien, Entscheidungen über Servicegrenzen).

**Welchen Ansatz sollten Sie verwenden?**

- A) Planungsmodus: die Codebasis erkunden, Abhängigkeiten verstehen, einen Ansatz entwerfen **[CORRECT]**
- B) Direkte Ausführung, inkrementell
- C) Direkte Ausführung mit detaillierten Vorab-Anweisungen
- D) Direkte Ausführung und Wechsel zum Planungsmodus, wenn es schwierig wird

**Warum A:** Der Planungsmodus ist für große Änderungen, mehrere mögliche Ansätze und architektonische Entscheidungen konzipiert. B riskiert teure Nacharbeit. C setzt voraus, dass die Struktur bereits bekannt ist. D ist reaktiv.

---

## Frage 6 (Szenario: Codegenerierung mit Claude Code)

**Situation:** Eine Codebasis hat unterschiedliche Konventionen in verschiedenen Bereichen (React, API, Datenbank). Tests liegen direkt neben dem Code. Sie möchten, dass Konventionen automatisch angewendet werden.

**Welchen Ansatz sollten Sie verwenden?**

- A) `.claude/rules/`-Dateien mit YAML-Frontmatter und Glob-Mustern **[CORRECT]**
- B) Alles in die Root-CLAUDE.md packen
- C) Skills in `.claude/skills/`
- D) CLAUDE.md in jedem Verzeichnis

**Warum A:** `.claude/rules/` mit Glob-Mustern (z. B. `**/*.test.tsx`) ermöglicht die automatische Anwendung von Konventionen basierend auf Dateipfaden — ideal für über die Codebasis verteilte Tests. B verlässt sich auf die Schlussfolgerung des Modells. C ist manuell/bei Bedarf. D funktioniert nicht gut, wenn relevante Dateien in vielen Verzeichnissen liegen.

---

## Frage 7 (Szenario: Multi-Agent-Recherchesystem)

**Situation:** Das System recherchiert „Auswirkungen von KI auf die Kreativbranche“, aber die Berichte decken nur bildende Kunst ab. Der Koordinator hat das Thema zerlegt in: „KI in der digitalen Kunst“, „KI im Grafikdesign“, „KI in der Fotografie“.

**Was ist die Ursache?**

- A) Der Synthese-Agent erkennt keine Lücken
- B) Der Koordinator hat die Aufgabe zu eng zerlegt **[CORRECT]**
- C) Der Web-Recherche-Agent sucht nicht gründlich genug
- D) Der Dokumentenanalyse-Agent filtert nicht-visuelle Quellen heraus

**Warum B:** Die Logs zeigen, dass der Koordinator „Kreativbranche“ nur in visuelle Unterthemen zerlegt hat und Musik, Literatur und Film vollständig ausgelassen hat. Die Subagents haben korrekt gearbeitet — das Problem liegt in dem, was ihnen zugewiesen wurde.

---

## Frage 8 (Szenario: Multi-Agent-Recherchesystem)

**Situation:** Ein Web-Recherche-Subagent läuft bei der Recherche eines komplexen Themas in ein Timeout. Sie müssen festlegen, wie Fehlerinformationen an den Koordinator zurückgegeben werden.

**Welcher Ansatz zur Fehlerweitergabe ermöglicht die beste intelligente Wiederherstellung?**

- A) Strukturierten Fehlerkontext an den Koordinator zurückgeben: Fehlertyp, Anfrage, Teilergebnisse und Alternativen **[CORRECT]**
- B) Automatische Wiederholungsversuche mit exponentiellem Backoff innerhalb des Subagents implementieren, dann einen generischen Status „Suche nicht verfügbar“ zurückgeben
- C) Das Timeout innerhalb des Subagents abfangen und eine leere Ergebnismenge zurückgeben, die als Erfolg markiert ist
- D) Die Timeout-Exception an einen übergeordneten Handler weiterleiten, der den gesamten Workflow beendet

**Warum A:** Strukturierter Fehlerkontext gibt dem Koordinator das, was er braucht, um zu entscheiden, ob mit einer geänderten Anfrage wiederholt, ein alternativer Ansatz versucht oder mit Teilergebnissen fortgefahren werden soll. B verbirgt Kontext hinter einem generischen Status. C tarnt einen Fehler als Erfolg. D bricht den gesamten Workflow unnötig ab.

---

## Frage 9 (Szenario: Multi-Agent-Recherchesystem)

**Situation:** Der Synthese-Agent muss beim Zusammenführen von Ergebnissen häufig bestimmte Aussagen verifizieren. Aktuell gibt der Synthese-Agent bei Verifikationsbedarf die Kontrolle an den Koordinator zurück, der den Web-Recherche-Agenten aufruft und die Synthese anschließend mit den neuen Ergebnissen erneut ausführt. Das fügt pro Aufgabe 2–3 zusätzliche Umläufe hinzu und erhöht die Latenz um 40 %. Ihre Analyse zeigt, dass 85 % dieser Prüfungen einfache Faktenchecks sind (Daten, Namen, Statistiken), während 15 % tiefergehende Recherche erfordern.

**Wie reduzieren Sie den Overhead bei gleichbleibender Zuverlässigkeit?**

- A) Dem Synthese-Agenten ein eingeschränktes `verify_fact`-Tool für einfache Prüfungen geben und komplexe Verifikationen weiterhin über den Koordinator leiten **[CORRECT]**
- B) Alle Verifikationsbedürfnisse sammeln und am Ende gebündelt an den Koordinator zurückgeben
- C) Dem Synthese-Agenten vollen Zugriff auf alle Web-Recherche-Tools geben
- D) Proaktiv zusätzlichen Kontext um jede Quelle herum zwischenspeichern

**Warum A:** Dies wendet das Prinzip der geringsten Rechte an: Der Synthese-Agent erhält genau das, was er für den 85-%-Standardfall (einfache Faktenchecks) benötigt, während der koordinatorvermittelte Pfad für komplexe Recherchen erhalten bleibt. B führt blockierende Abhängigkeiten ein (spätere Syntheseschritte können von zuvor verifizierten Fakten abhängen). C verletzt die Trennung von Verantwortlichkeiten. D verlässt sich auf spekulatives Caching, das den Bedarf nicht zuverlässig vorhersagen kann.

---

## Frage 10 (Szenario: Claude Code für CI)

**Situation:** Eine Pipeline führt `claude "Analyze this pull request for security issues"` aus, hängt aber beim Warten auf interaktive Eingabe.

**Was ist der richtige Ansatz?**

- A) Das `-p`-Flag verwenden: `claude -p "Analyze this pull request for security issues"` **[CORRECT]**
- B) `CLAUDE_HEADLESS=true` setzen
- C) stdin von `/dev/null` umleiten
- D) `--batch` verwenden

**Warum A:** `-p` (oder `--print`) ist die dokumentierte Methode, um Claude Code im nicht-interaktiven Modus auszuführen. Es verarbeitet den Prompt, gibt das Ergebnis auf stdout aus und beendet sich. Die anderen Optionen sind entweder nicht existente Funktionen oder Unix-Workarounds.

---

## Frage 11 (Szenario: Claude Code für CI)

**Situation:** Das Team möchte die API-Kosten für automatisierte Analysen senken. Claude bedient aktuell zwei Workflows in Echtzeit: (1) eine blockierende Pre-Merge-Prüfung, die abgeschlossen sein muss, bevor Entwickler einen PR mergen können, und (2) einen über Nacht erstellten Tech-Debt-Bericht für die morgendliche Durchsicht. Ein Manager schlägt vor, beide auf die Message Batches API umzustellen, um 50 % zu sparen.

**Wie sollten Sie diesen Vorschlag bewerten?**

- A) Batch-Verarbeitung nur für Tech-Debt-Berichte verwenden; Echtzeitaufrufe für Pre-Merge-Prüfungen beibehalten **[CORRECT]**
- B) Beide Workflows auf Batch-Verarbeitung umstellen und auf Fertigstellung pollen
- C) Für beide Echtzeitaufrufe beibehalten, um Reihenfolgeprobleme bei Batch-Ergebnissen zu vermeiden
- D) Beide auf Batch-Verarbeitung umstellen mit Fallback auf Echtzeit, falls ein Batch zu lange dauert

**Warum A:** Die Message Batches API spart 50 %, aber die Verarbeitungszeit kann bis zu 24 Stunden betragen, ohne garantiertes Latenz-SLA. Das macht sie ungeeignet für blockierende Pre-Merge-Prüfungen, bei denen Entwickler warten, aber ideal für nächtliche Batch-Workloads wie Tech-Debt-Berichte.

---

## Frage 12 (Szenario: Codeüberprüfung über mehrere Dateien)

**Situation:** Ein Pull Request ändert 14 Dateien in einem Modul zur Bestandsverfolgung. Eine Einzeldurchgangs-Überprüfung aller Dateien liefert inkonsistente Ergebnisse: detaillierte Kommentare für manche Dateien, oberflächliche für andere, übersehene offensichtliche Bugs und widersprüchliches Feedback (ein Muster wird in einer Datei als problematisch markiert, in identischem Code einer anderen Datei jedoch genehmigt).

**Wie sollten Sie die Überprüfung umstrukturieren?**

- A) In fokussierte Durchgänge aufteilen: jede Datei einzeln auf lokale Probleme analysieren, dann einen separaten Integrationsdurchgang für dateiübergreifende Datenflüsse ausführen **[CORRECT]**
- B) Entwickler verpflichten, große PRs in Einreichungen von 3–4 Dateien aufzuteilen
- C) Zu einem leistungsfähigeren Modell mit größerem Kontextfenster wechseln, um alle 14 Dateien in einem Durchgang zu überprüfen
- D) Drei unabhängige vollständige PR-Überprüfungsdurchgänge ausführen und nur Probleme melden, die in mindestens zwei Durchgängen gefunden wurden

**Warum A:** Fokussierte Durchgänge adressieren direkt die Grundursache — Aufmerksamkeitsverdünnung bei der gleichzeitigen Verarbeitung vieler Dateien. Die Analyse pro Datei sorgt für konsistente Tiefe, und ein separater Integrationsdurchgang erfasst dateiübergreifende Probleme. B verlagert die Last auf die Entwickler, ohne das System zu verbessern. C ist ein Irrglaube: ein größeres Kontextfenster behebt nicht die Qualität der Aufmerksamkeit. D unterdrückt echte Bugs, indem es Konsens über inkonsistente Erkennungen hinweg verlangt.

---

# Übungstest

> 60 Fragen zu 4 Szenarien. Format und Schwierigkeitsgrad entsprechen der echten Prüfung.
> 
> Alternativ können Sie diese Fragen in einer prüfungsähnlichen HTML-Datei üben: [Practical Test (EN)](https://claude-guides.com/practice/?lang=de#/ccar-f-practical)

## Szenario: Multi-Agent-Recherchesystem

---

## Frage 1 (Szenario: Multi-Agent-Recherchesystem)

**Situation:** Ein Dokumentenanalyse-Agent stellt fest, dass zwei glaubwürdige Quellen sich direkt widersprechende Statistiken für eine Schlüsselkennzahl enthalten: Ein Regierungsbericht gibt 40 % Wachstum an, während eine Branchenanalyse 12 % angibt. Beide Quellen wirken glaubwürdig, und die Diskrepanz könnte die Forschungsergebnisse maßgeblich beeinflussen. Wie sollte der Dokumentenanalyse-Agent mit dieser Situation am effektivsten umgehen?

**Welcher Ansatz ist am effektivsten?**

- A) Glaubwürdigkeitsheuristiken anwenden, um die wahrscheinlich richtige Zahl auszuwählen, die Analyse mit diesem Wert abschließen und eine Fußnote mit Hinweis auf die Diskrepanz hinzufügen.
- B) Beide Zahlen in die Analyseausgabe aufnehmen, ohne sie als widersprüchlich zu kennzeichnen, und den Synthese-Agenten anhand des breiteren Kontexts entscheiden lassen, welche zu verwenden ist.
- C) Die Analyse stoppen und sofort an den Koordinator eskalieren mit der Bitte, zu entscheiden, welche Quelle maßgeblicher ist, bevor fortgefahren wird.
- D) Die Analyse mit beiden Zahlen abschließen, den Konflikt explizit mit Quellenangabe kennzeichnen und den Koordinator entscheiden lassen, wie die Daten in Einklang gebracht werden, bevor sie an die Synthese weitergegeben werden. **[CORRECT]**

**Warum D:** Dieser Ansatz bewahrt die Trennung von Verantwortlichkeiten: Der Analyse-Agent schließt seine Kernarbeit ab, ohne zu blockieren, bewahrt beide widersprüchlichen Werte mit klarer Zuordnung und gibt die Klärung korrekt an den Koordinator weiter, der über einen breiteren Kontext verfügt.

---

## Frage 2 (Szenario: Multi-Agent-Recherchesystem)

**Situation:** Der Web-Recherche- und der Dokumentenanalyse-Agent haben ihre Aufgaben abgeschlossen und Ergebnisse an den Koordinator zurückgegeben. Was ist der nächste Schritt zur Erstellung eines integrierten Forschungsberichts?

**Welcher nächste Schritt ist am angemessensten?**

- A) Jeder Agent sendet seine Ergebnisse direkt an den berichtserstellenden Agenten, unter Umgehung des Koordinators.
- B) Der Dokumentenanalyse-Agent fordert Web-Recherche-Ergebnisse an und führt sie intern zusammen.
- C) Der Koordinator übergibt beide Ergebnismengen an den Synthese-Agenten für eine einheitliche Integration. **[CORRECT]**
- D) Der Koordinator verkettet die Rohausgaben beider Agenten und gibt sie als Endergebnis zurück.

**Warum C:** In einer Koordinator-Subagent-Architektur leitet der Koordinator beide Ergebnismengen an den Synthese-Agenten zur zentralisierten Integration weiter, wodurch Kontrolle bewahrt und eine hochwertige Zusammenführung sichergestellt wird.

---

## Frage 3 (Szenario: Multi-Agent-Recherchesystem)

**Situation:** Ein Dokumentenanalyse-Subagent schlägt häufig bei der Verarbeitung von PDF-Dateien fehl: Manche haben beschädigte Abschnitte, die Parsing-Exceptions auslösen, andere sind passwortgeschützt, und manchmal hängt sich die Parsing-Bibliothek bei großen Dateien auf. Aktuell beendet jede Exception sofort den Subagent und gibt einen Fehler an den Koordinator zurück, der entscheiden muss, ob wiederholt, übersprungen oder die gesamte Aufgabe als fehlgeschlagen markiert wird. Dies führt zu einer übermäßigen Einbindung des Koordinators in die routinemäßige Fehlerbehandlung. Welche architektonische Verbesserung ist am wirksamsten?

**Welche Verbesserung ist am wirksamsten?**

- A) Einen dedizierten Fehlerbehandlungs-Agenten erstellen, der alle Fehler über eine gemeinsame Warteschlange überwacht und Wiederherstellungsmaßnahmen entscheidet, wobei Neustartbefehle direkt an Subagents gesendet werden.
- B) Den Subagent so konfigurieren, dass er immer Teilergebnisse mit Erfolgsstatus zurückgibt und Fehlerdetails in Metadaten einbettet; der Koordinator behandelt alle Antworten als erfolgreich.
- C) Den Koordinator alle Dokumente validieren lassen, bevor sie an den Subagent gesendet werden, und Dokumente ablehnen, die Fehler verursachen könnten.
- D) Lokale Wiederherstellung im Subagent für transiente Fehler implementieren und nur Fehler, die er nicht lösen kann, an den Koordinator eskalieren, einschließlich versuchter Schritte und Teilergebnisse. **[CORRECT]**

**Warum D:** Fehler auf der niedrigsten Ebene behandeln, die zur Lösung fähig ist. Lokale Wiederherstellung reduziert die Arbeitslast des Koordinators, während wirklich nicht behebbare Probleme weiterhin mit vollständigem Kontext und Teilfortschritt eskaliert werden.

---

## Frage 4 (Szenario: Multi-Agent-Recherchesystem)

**Situation:** Nach der Ausführung des Systems zu „Auswirkungen von KI auf die Kreativbranche“ stellen Sie fest, dass jeder Subagent erfolgreich abschließt: Der Web-Recherche-Agent findet relevante Artikel, der Dokumentenanalyse-Agent fasst sie korrekt zusammen, und der Synthese-Agent erstellt kohärenten Text. Die Endberichte decken jedoch nur bildende Kunst ab und lassen Musik, Literatur und Film vollständig aus. In den Koordinator-Logs sehen Sie, dass er das Thema in drei Teilaufgaben zerlegt hat: „KI in der digitalen Kunst“, „KI im Grafikdesign“ und „KI in der Fotografie“. Was ist die wahrscheinlichste Grundursache?

**Was ist die wahrscheinlichste Grundursache?**

- A) Dem Synthese-Agenten fehlen Anweisungen, um Abdeckungslücken zu erkennen.
- B) Der Dokumentenanalyse-Agent filtert nicht-visuelle Quellen aufgrund zu strenger Relevanzkriterien heraus.
- C) Die Aufgabenzerlegung des Koordinators ist zu eng und weist den Subagents Arbeit zu, die nicht alle relevanten Bereiche abdeckt. **[CORRECT]**
- D) Die Anfragen des Web-Recherche-Agenten sind unzureichend und sollten erweitert werden, um mehr Bereiche abzudecken.

**Warum C:** Der Koordinator hat ein breites Thema nur in Teilaufgaben zur bildenden Kunst zerlegt und dabei Musik, Literatur und Film vollständig ausgelassen. Da die Subagents ihre Aufgaben korrekt ausgeführt haben, ist die zu enge Zerlegung die offensichtliche Grundursache.

---

## Frage 5 (Szenario: Multi-Agent-Recherchesystem)

**Situation:** Der Web-Recherche-Subagent liefert Ergebnisse für nur 3 von 5 angeforderten Quellkategorien (Wettbewerber-Websites und Branchenberichte gelingen, aber Nachrichtenarchive und Social-Media-Feeds laufen in ein Timeout). Der Dokumentenanalyse-Subagent verarbeitet alle bereitgestellten Dokumente erfolgreich. Der Synthese-Subagent muss aus Eingaben gemischter Qualität eine Zusammenfassung erstellen. Welche Strategie zur Fehlerweitergabe ist am wirksamsten?

**Welche Strategie zur Fehlerweitergabe ist am wirksamsten?**

- A) Die Synthese mit nur den erfolgreichen Quellen fortsetzen und eine Ausgabe erstellen, ohne zu erwähnen, welche Daten nicht verfügbar waren.
- B) Der Synthese-Subagent gibt einen Fehler an den Koordinator zurück, was aufgrund unvollständiger Daten eine vollständige Wiederholung oder ein Fehlschlagen der Aufgabe auslöst.
- C) Der Synthese-Subagent bittet den Koordinator, Quellen mit Timeout mit einem längeren Timeout erneut zu versuchen, bevor die Synthese beginnt.
- D) Die Syntheseausgabe mit Abdeckungsannotationen strukturieren, die angeben, welche Schlussfolgerungen gut belegt sind und wo aufgrund nicht verfügbarer Quellen Lücken bestehen. **[CORRECT]**

**Warum D:** Abdeckungsannotationen implementieren eine transparente, graduelle Degradation, bewahren den Wert der abgeschlossenen Arbeit und geben gleichzeitig Unsicherheit weiter, um fundierte Entscheidungen über die Verlässlichkeit zu ermöglichen.

---

## Frage 6 (Szenario: Multi-Agent-Recherchesystem)

**Situation:** Der Dokumentenanalyse-Subagent stößt auf eine beschädigte PDF-Datei, die er nicht parsen kann. Was ist beim Entwurf der Fehlerbehandlung des Systems der wirksamste Umgang mit diesem Fehler?

**Welcher Ansatz ist am wirksamsten?**

- A) Einen Fehler mit Kontext an den Koordinator-Agenten zurückgeben, damit dieser über das weitere Vorgehen entscheiden kann. **[CORRECT]**
- B) Das beschädigte Dokument stillschweigend überspringen und die Verarbeitung der übrigen Dateien fortsetzen, um den Workflow nicht zu unterbrechen.
- C) Das Parsen des Dokuments automatisch dreimal mit exponentiellem Backoff wiederholen, bevor ein Fehler gemeldet wird.
- D) Eine Exception auslösen, die den gesamten Forschungsworkflow beendet.

**Warum A:** Einen Fehler mit Kontext an den Koordinator zurückzugeben ist der wirksamste Ansatz, da er dem Koordinator eine fundierte Entscheidung ermöglicht — die Datei überspringen, eine alternative Parsing-Methode versuchen oder den Benutzer benachrichtigen — während die Sichtbarkeit des Fehlers erhalten bleibt.

---

## Frage 7 (Szenario: Multi-Agent-Recherchesystem)

**Situation:** Produktions-Logs zeigen ein anhaltendes Muster: Anfragen wie „analysiere den hochgeladenen Quartalsbericht“ werden in 45 % der Fälle an den Web-Recherche-Agenten statt an den Dokumentenanalyse-Agenten geleitet. Bei der Durchsicht der Tool-Definitionen stellen Sie fest, dass der Web-Recherche-Agent ein Tool `analyze_content` mit der Beschreibung „analysiert Inhalte und extrahiert wichtige Informationen“ hat, während der Dokumentenanalyse-Agent ein Tool `analyze_document` mit der Beschreibung „analysiert Dokumente und extrahiert wichtige Informationen“ hat. Wie sollten Sie das Fehlleitungsproblem beheben?

**Wie sollten Sie das Fehlleitungsproblem beheben?**

- A) Einen Vor-Routing-Klassifikator hinzufügen, der erkennt, ob sich der Benutzer auf hochgeladene Dateien oder Webinhalte bezieht, bevor der Koordinator über die Delegation entscheidet.
- B) Das Web-Recherche-Tool in `extract_web_results` umbenennen und die Beschreibung aktualisieren zu „verarbeitet und liefert Informationen, die über Websuche und URLs abgerufen wurden“. **[CORRECT]**
- C) Few-Shot-Beispiele zum Koordinator-Prompt hinzufügen, die korrektes Routing zeigen: „Benutzer lädt Quartalsbericht hoch → Dokumentenanalyse-Agent“ und „Benutzer fragt nach einer Webseite → Web-Recherche-Agent“.
- D) Die Beschreibung des Dokumentenanalyse-Tools um Anwendungsbeispiele wie „Verwenden für hochgeladene PDFs, Word-Dokumente und Tabellenkalkulationen“ erweitern, das Web-Recherche-Tool unverändert lassen.

**Warum B:** Die Umbenennung des Web-Recherche-Tools zu `extract_web_results` und die Aktualisierung seiner Beschreibung mit explizitem Bezug auf Websuche und URLs beseitigt die Grundursache, indem die semantische Überschneidung zwischen den beiden Tool-Namen und -Beschreibungen entfernt wird. Dadurch wird der Zweck jedes Tools eindeutig, sodass der Koordinator zuverlässig zwischen Dokumentenanalyse und Websuche unterscheiden kann.

---

## Frage 8 (Szenario: Multi-Agent-Recherchesystem)

**Situation:** Ein Kollege schlägt vor, dass der Dokumentenanalyse-Agent seine Ergebnisse direkt an den Synthese-Agenten senden sollte, unter Umgehung des Koordinators. Was ist der Hauptvorteil, den Koordinator als zentralen Knotenpunkt für die gesamte Kommunikation zwischen Subagents beizubehalten?

**Was ist der Hauptvorteil, den Koordinator als zentralen Knotenpunkt beizubehalten?**

- A) Der Koordinator kann alle Interaktionen beobachten, Fehler einheitlich behandeln und entscheiden, welche Informationen jeder Subagent erhalten soll. **[CORRECT]**
- B) Der Koordinator bündelt mehrere Anfragen an Subagents, wodurch die Gesamtzahl der API-Aufrufe und die Gesamtlatenz reduziert werden.
- C) Das Routing über den Koordinator ermöglicht automatische Wiederholungslogik, die direkte Aufrufe zwischen Agents nicht unterstützen können.
- D) Subagents verwenden isolierten Speicher, und direkte Kommunikation würde eine komplexe Serialisierung erfordern, die nur der Koordinator durchführen kann.

**Warum A:** Das Koordinator-Muster bietet zentralisierte Sichtbarkeit auf alle Interaktionen, einheitliche Fehlerbehandlung im gesamten System und feingranulare Kontrolle darüber, welche Informationen jeder Subagent erhält — dies sind die primären Vorteile einer sternförmigen Kommunikationstopologie.

---

## Frage 9 (Szenario: Multi-Agent-Recherchesystem)

**Situation:** Der Web-Recherche-Subagent läuft bei der Recherche eines komplexen Themas in ein Timeout. Sie müssen festlegen, wie Informationen über diesen Fehler an den Koordinator zurückgegeben werden. Welcher Ansatz zur Fehlerweitergabe ermöglicht die beste intelligente Wiederherstellung?

**Welcher Ansatz zur Fehlerweitergabe ermöglicht die beste intelligente Wiederherstellung?**

- A) Strukturierten Fehlerkontext an den Koordinator zurückgeben, einschließlich Fehlertyp, ausgeführter Anfrage, etwaiger Teilergebnisse und möglicher alternativer Ansätze. **[CORRECT]**
- B) Das Timeout innerhalb des Subagents abfangen und eine leere Ergebnismenge zurückgeben, die als erfolgreich markiert ist.
- C) Automatische Wiederholungsversuche mit exponentiellem Backoff innerhalb des Subagents implementieren und erst nach Erschöpfen der Versuche einen generischen Status „Suche nicht verfügbar“ zurückgeben.
- D) Die Timeout-Exception direkt an den übergeordneten Handler weiterleiten und den gesamten Forschungsworkflow beenden.

**Warum A:** Die Rückgabe von strukturiertem Fehlerkontext — einschließlich Fehlertyp, ausgeführter Anfrage, Teilergebnissen und alternativer Ansätze — gibt dem Koordinator alles, was für intelligente Wiederherstellungsentscheidungen nötig ist (z. B. Wiederholung mit geänderter Anfrage oder Fortsetzung mit Teilergebnissen). Es bewahrt den maximalen Kontext für fundierte Entscheidungen auf Koordinationsebene.

---

## Frage 10 (Szenario: Multi-Agent-Recherchesystem)

**Situation:** In Ihrem Systementwurf haben Sie dem Dokumentenanalyse-Agenten Zugriff auf ein allgemeines Tool `fetch_url` gegeben, damit er Dokumente per URL herunterladen kann. Produktions-Logs zeigen, dass dieser Agent nun häufig Suchmaschinen-Ergebnisseiten herunterlädt, um Ad-hoc-Websuchen durchzuführen — ein Verhalten, das eigentlich über den Web-Recherche-Agenten laufen sollte —, was zu inkonsistenten Ergebnissen führt. Welche Korrektur ist am wirksamsten?

**Welche Korrektur ist am wirksamsten?**

- A) `fetch_url` durch ein Tool `load_document` ersetzen, das validiert, dass URLs auf Dokumentformate verweisen. **[CORRECT]**
- B) `fetch_url` aus dem Dokumentenanalyse-Agenten entfernen und alle URL-Abrufe über den Koordinator an den Web-Recherche-Agenten leiten.
- C) Eine Filterung implementieren, die `fetch_url`-Aufrufe an bekannte Suchmaschinen-Domains blockiert, andere URLs jedoch zulässt.
- D) Dem Prompt des Dokumentenanalyse-Agenten Anweisungen hinzufügen, dass `fetch_url` nur zum Herunterladen von Dokument-URLs verwendet werden soll, nicht zur Suche.

**Warum A:** Das Ersetzen eines allgemeinen Tools durch ein dokumentspezifisches Tool, das URLs gegen Dokumentformate validiert, behebt die Grundursache, indem die Fähigkeit auf Schnittstellenebene eingeschränkt wird. Dies folgt dem Prinzip der geringsten Rechte und macht unerwünschtes Suchverhalten unmöglich statt lediglich unerwünscht.

---

## Frage 11 (Szenario: Multi-Agent-Recherchesystem)

**Situation:** Bei der Recherche eines breiten Themas stellen Sie fest, dass der Web-Recherche-Agent und der Dokumentenanalyse-Agent dieselben Unterthemen untersuchen, was zu erheblichen Duplikaten in ihren Ausgaben führt. Der Token-Verbrauch verdoppelt sich nahezu, ohne dass Breite oder Tiefe der Recherche proportional zunehmen. Was ist der wirksamste Weg, dies zu beheben?

**Was ist der wirksamste Weg, dies zu beheben?**

- A) Beide Agenten parallel fertigstellen lassen, dann den Koordinator überlappende Ergebnisse deduplizieren lassen, bevor sie an den Synthese-Agenten weitergegeben werden.
- B) Der Koordinator unterteilt den Recherchebereich vor der Delegation explizit und weist jedem Agenten eigene Unterthemen oder Quellentypen zu. **[CORRECT]**
- C) Einen gemeinsamen Zustandsmechanismus implementieren, bei dem Agenten ihren aktuellen Fokusbereich protokollieren, damit andere Agenten Duplikate während der Ausführung dynamisch vermeiden können.
- D) Zu sequenzieller Ausführung wechseln, bei der die Dokumentenanalyse erst nach Abschluss der Websuche läuft und Web-Recherche-Ergebnisse als Kontext zur Vermeidung von Duplikaten nutzt.

**Warum B:** Den Recherchebereich vor der Delegation explizit durch den Koordinator zu unterteilen ist am wirksamsten, da es die Grundursache — unklare Aufgabengrenzen — behebt, bevor überhaupt Arbeit beginnt. Es bewahrt die Parallelität und verhindert gleichzeitig doppelten Aufwand und verschwendete Tokens.

---

## Frage 12 (Szenario: Multi-Agent-Recherchesystem)

**Situation:** Während der Recherche fragt der Web-Recherche-Subagent drei Quellkategorien mit unterschiedlichen Ergebnissen ab: akademische Datenbanken liefern 15 relevante Artikel, Branchenberichte liefern „0 Ergebnisse“, und Patentdatenbanken liefern „Verbindungs-Timeout“. Welcher Ansatz zur Fehlerweitergabe an den Koordinator ermöglicht beim Entwurf die besten Wiederherstellungsentscheidungen?

**Welcher Ansatz ermöglicht die besten Wiederherstellungsentscheidungen?**

- A) Die Ergebnisse zu einer einzigen Erfolgsprozent-Kennzahl aggregieren (z. B. „67 % Quellenabdeckung“) mit detaillierten Logs bei Bedarf.
- B) Sowohl „Timeout“ als auch „0 Ergebnisse“ als Fehler melden, die ein Eingreifen des Koordinators erfordern.
- C) Transiente Fehler intern wiederholen und nur anhaltende Fehler melden.
- D) Zugriffsfehler (Timeout), die eine Wiederholungsentscheidung erfordern, von gültigen leeren Ergebnissen („0 Ergebnisse“), die erfolgreiche Anfragen darstellen, unterscheiden. **[CORRECT]**

**Warum D:** Ein Timeout (Zugriffsfehler) und „0 Ergebnisse“ (gültiges leeres Ergebnis) sind semantisch unterschiedliche Ergebnisse, die unterschiedliche Reaktionen erfordern. Die Unterscheidung ermöglicht es dem Koordinator, die Patentdatenbank erneut zu versuchen, während die „0 Ergebnisse“ der Branchenberichte als gültiger, informativer Befund akzeptiert werden.

---

## Frage 13 (Szenario: Multi-Agent-Recherchesystem)

**Situation:** Das Produktions-Monitoring zeigt inkonsistente Synthesequalität. Bei aggregierten Ergebnissen von ~75.000 Tokens zitiert der Synthese-Agent zuverlässig Informationen aus den ersten 15.000 Tokens (Schlagzeilen/Ausschnitte der Websuche) und den letzten 10.000 Tokens (Schlussfolgerungen der Dokumentenanalyse), übersieht aber häufig wichtige Erkenntnisse in den mittleren 50.000 Tokens — selbst wenn diese die Forschungsfrage direkt beantworten. Wie sollten Sie die aggregierte Eingabe umstrukturieren?

**Wie sollten Sie die aggregierte Eingabe umstrukturieren?**

- A) Alle Subagent-Ausgaben vor der Aggregation auf unter 20.000 Tokens zusammenfassen, um den Inhalt im zuverlässigen Verarbeitungsbereich des Modells zu halten.
- B) Subagent-Ergebnisse dem Synthese-Agenten schrittweise streamen, zuerst die Websuche-Ergebnisse vollständig verarbeiten, dann die Dokumentenanalyse-Ergebnisse hinzufügen.
- C) Eine Zusammenfassung der wichtigsten Erkenntnisse an den Anfang der aggregierten Eingabe stellen und detaillierte Ergebnisse mit expliziten Abschnittsüberschriften zur einfacheren Navigation organisieren. **[CORRECT]**
- D) Eine Rotation implementieren, die abwechselnd festlegt, welche Subagent-Ergebnisse über die Rechercheaufgaben hinweg zuerst erscheinen, damit beide Quellen im Zeitverlauf gleichermaßen an oberster Position stehen.

**Warum C:** Eine Zusammenfassung der wichtigsten Erkenntnisse an den Anfang zu stellen nutzt Primacy-Effekte, sodass kritische Informationen an der zuverlässigsten verarbeiteten Position stehen. Explizite Abschnittsüberschriften helfen dem Modell zusätzlich, Inhalte in der Mitte zu navigieren und zu beachten, was das „Lost-in-the-middle“-Phänomen direkt abmildert.

---

## Frage 14 (Szenario: Multi-Agent-Recherchesystem)

**Situation:** Im Test summiert sich die kombinierte Ausgabe des Web-Recherche-Agenten (85.000 Tokens inklusive Seiteninhalt) und des Dokumentenanalyse-Agenten (70.000 Tokens inklusive Gedankengänge) auf 155.000 Tokens, aber der Synthese-Agent arbeitet am besten mit Eingaben unter 50.000 Tokens. Welche Lösung ist am wirksamsten?

**Welche Lösung ist am wirksamsten?**

- A) Die vorgelagerten Agenten so anpassen, dass sie strukturierte Daten (Kernfakten, Zitate, Relevanzbewertungen) statt ausführlicher Inhalte und Begründungen zurückgeben. **[CORRECT]**
- B) Einen zwischengeschalteten Zusammenfassungs-Agenten hinzufügen, der Erkenntnisse verdichtet, bevor sie an die Synthese weitergegeben werden.
- C) Den Synthese-Agenten die Erkenntnisse in sequenziellen Batches verarbeiten lassen, mit Zustandserhalt zwischen den Aufrufen.
- D) Erkenntnisse in einer Vektordatenbank speichern und dem Synthese-Agenten Such-Tools geben, um während seiner Arbeit Abfragen durchzuführen.

**Warum A:** Die Anpassung der vorgelagerten Agenten zur Rückgabe strukturierter Daten behebt die Grundursache, indem das Token-Volumen bereits an der Quelle reduziert wird, während wesentliche Informationen erhalten bleiben. Es vermeidet die Weitergabe umfangreicher Seiteninhalte und Begründungsspuren, die Tokens aufblähen, ohne den Syntheseschritt zu verbessern.

---

## Frage 15 (Szenario: Multi-Agent-Recherchesystem)

**Situation:** Im Test stellen Sie fest, dass der Synthese-Agent beim Zusammenführen von Ergebnissen häufig bestimmte Aussagen verifizieren muss. Aktuell gibt der Synthese-Agent bei Verifikationsbedarf die Kontrolle an den Koordinator zurück, der den Web-Recherche-Agenten aufruft und die Synthese anschließend mit den Ergebnissen erneut anstößt. Das fügt pro Aufgabe 2–3 zusätzliche Schleifen hinzu und erhöht die Latenz um 40 %. Ihre Analyse zeigt, dass 85 % dieser Verifikationen einfache Faktenchecks sind (Daten, Namen, Statistiken) und 15 % tiefere Recherche erfordern. Welcher Ansatz reduziert den Overhead am wirksamsten bei gleichbleibender Systemzuverlässigkeit?

**Welcher Ansatz ist am wirksamsten?**

- A) Dem Synthese-Agenten Zugriff auf alle Web-Recherche-Tools geben, damit er jeden Verifikationsbedarf direkt ohne Koordinator-Schleifen behandeln kann.
- B) Den Synthese-Agenten alle Verifikationsbedürfnisse sammeln und am Ende gebündelt an den Koordinator zurückgeben lassen, der sie dann alle auf einmal an den Web-Recherche-Agenten sendet.
- C) Den Web-Recherche-Agenten proaktiv zusätzlichen Kontext um jede Quelle während der Erstrecherche zwischenspeichern lassen, in Erwartung eines späteren Verifikationsbedarfs der Synthese.
- D) Dem Synthese-Agenten ein `verify_fact`-Tool mit eingeschränktem Umfang für einfache Prüfungen geben, während komplexe Verifikationen weiterhin über den Koordinator an den Web-Recherche-Agenten geleitet werden. **[CORRECT]**

**Warum D:** Ein Faktenverifikations-Tool mit eingeschränktem Umfang ermöglicht es dem Synthese-Agenten, 85 % der einfachen Prüfungen direkt zu behandeln, wodurch die meisten Schleifen entfallen, während der Delegationspfad über den Koordinator für die 15 % komplexen Verifikationen erhalten bleibt. Dies wendet das Prinzip der geringsten Rechte an und reduziert gleichzeitig die Latenz erheblich.

---

## Szenario: Claude Code für Continuous Integration

---

## Frage 16 (Szenario: Claude Code für Continuous Integration)

**Situation:** Ihre CI-Pipeline führt die Claude Code CLI (im `--print`-Modus) aus und verwendet CLAUDE.md, um Projektkontext für die Codeüberprüfung bereitzustellen; Entwickler empfinden die Überprüfungen generell als inhaltlich fundiert. Sie berichten jedoch, dass die Integration der Befunde in den Workflow schwierig ist — Claude gibt erzählende Absätze aus, die manuell in PR-Kommentare kopiert werden müssen. Das Team möchte jeden Befund automatisch als separaten Inline-PR-Kommentar an der relevanten Stelle im Code posten, was strukturierte Daten mit Dateipfad, Zeilennummer, Schweregrad und Korrekturvorschlag erfordert. Welcher Ansatz ist am wirksamsten?

**Welcher Ansatz ist am wirksamsten?**

- A) Einen Abschnitt „Output Format for Review“ zu CLAUDE.md mit Beispielen strukturierter Befunde hinzufügen, damit Claude das erwartete Format aus dem Projektkontext lernt.
- B) Die CLI-Flags `--output-format json` und `--json-schema` verwenden, um strukturierte Befunde zu erzwingen, und die Ausgabe dann parsen, um Inline-Kommentare über die GitHub-API zu posten. **[CORRECT]**
- C) Explizite Formatierungsanweisungen in den Überprüfungs-Prompt aufnehmen, die verlangen, dass jeder Befund einer parsbaren Vorlage wie `[FILE:path] [LINE:n] [SEVERITY:level] ...` folgt.
- D) Das erzählende Überprüfungsformat beibehalten, aber einen Zusammenfassungsschritt hinzufügen, der Claude eine strukturierte JSON-Zusammenfassung der Befunde erstellen lässt.

**Warum B:** Die Verwendung von `--output-format json` mit `--json-schema` erzwingt strukturierte Ausgabe auf CLI-Ebene und garantiert wohlgeformtes JSON mit den erforderlichen Feldern (Dateipfad, Zeilennummer, Schweregrad, Korrekturvorschlag), das zuverlässig geparst und als Inline-PR-Kommentare über die GitHub-API gepostet werden kann. Es nutzt integrierte CLI-Funktionen, die speziell für strukturierte Ausgabe konzipiert sind.

---

## Frage 17 (Szenario: Claude Code für Continuous Integration)

**Situation:** Ihr Team verwendet Claude Code zur Generierung von Codevorschlägen, aber Sie bemerken ein Muster: nicht offensichtliche Probleme — Performance-Optimierungen, die Grenzfälle brechen, Bereinigungen, die unerwartet das Verhalten ändern — werden nur erkannt, wenn ein anderes Teammitglied den PR überprüft. Claudes Begründung während der Generierung zeigt, dass diese Fälle berücksichtigt wurden, aber der Ansatz als korrekt eingeschätzt wurde. Welcher Ansatz adressiert direkt die Grundursache dieser Selbstprüfungs-Einschränkung?

**Welcher Ansatz adressiert direkt die Grundursache?**

- A) Eine zweite, unabhängige Instanz von Claude Code ausführen, um die Änderungen ohne Zugriff auf die Begründung des Generators zu überprüfen. **[CORRECT]**
- B) Den erweiterten Denkmodus für die Generierungsphase aktivieren, um eine gründlichere Abwägung vor der Erstellung von Vorschlägen zu ermöglichen.
- C) Explizite Selbstüberprüfungsanweisungen zum Generierungs-Prompt hinzufügen, die Claude auffordern, eigene Vorschläge vor der Fertigstellung zu kritisieren.
- D) Vollständige Testdateien und Dokumentation in den Prompt-Kontext aufnehmen, damit Claude das erwartete Verhalten während der Generierung besser versteht.

**Warum A:** Eine zweite, unabhängige Claude-Code-Instanz ohne Zugriff auf die Begründung des Generators adressiert die Grundursache direkt, indem Bestätigungsverzerrung vermieden wird. Diese „frische Perspektive“ spiegelt das menschliche Peer-Review wider, bei dem ein anderer Prüfer Probleme erkennt, die der Autor rationalisiert hat.

---

## Frage 18 (Szenario: Claude Code für Continuous Integration)

**Situation:** Ihre Codeüberprüfungskomponente ist iterativ: Claude analysiert die geänderte Datei und fordert dann möglicherweise verwandte Dateien (Imports, Basisklassen, Tests) über Tool-Aufrufe an, um den Kontext zu verstehen, bevor abschließendes Feedback gegeben wird. Ihre Anwendung definiert ein Tool, das Claude erlaubt, Dateiinhalte anzufordern; Claude ruft das Tool auf, erhält Ergebnisse und setzt die Analyse fort. Sie evaluieren Batch-Verarbeitung, um API-Kosten zu senken. Was ist die primäre technische Einschränkung bei der Betrachtung von Batch-Verarbeitung für diesen Workflow?

**Was ist die primäre technische Einschränkung?**

- A) Die Batch-Verarbeitung enthält keine Korrelations-IDs, um Ausgaben auf Eingabeanfragen zurückzuführen.
- B) Das asynchrone Modell kann während einer Anfrage keine Tools ausführen und Ergebnisse zurückgeben, damit Claude die Analyse fortsetzen kann. **[CORRECT]**
- C) Die Batch API unterstützt keine Tool-Definitionen in Anfrageparametern.
- D) Die Batch-Verarbeitungslatenz von bis zu 24 Stunden ist für Pull-Request-Feedback zu langsam, obwohl der Workflow ansonsten funktionieren würde.

**Warum B:** Ein „Fire-and-forget“-asynchrones Batch-API-Modell hat keinen Mechanismus, um während einer Anfrage einen Tool-Aufruf abzufangen, das Tool auszuführen und Ergebnisse zurückzugeben, damit Claude die Analyse fortsetzen kann. Dies ist grundsätzlich unvereinbar mit iterativen Tool-Aufruf-Workflows, die mehrere Tool-Anfrage-/Antwortrunden innerhalb einer einzigen logischen Interaktion erfordern.

---

## Frage 19 (Szenario: Claude Code für Continuous Integration)

**Situation:** Ihr CI/CD-System führt drei Claude-basierte Analysen aus: (1) schnelle Stilprüfungen bei jedem PR, die das Mergen bis zum Abschluss blockieren, (2) umfassende wöchentliche Sicherheitsaudits der gesamten Codebasis und (3) nächtliche Testfallgenerierung für kürzlich geänderte Module. Die Message Batches API bietet 50 % Einsparung, aber die Verarbeitung kann bis zu 24 Stunden dauern. Sie möchten die API-Kosten optimieren und gleichzeitig eine akzeptable Entwicklererfahrung beibehalten. Welche Kombination ordnet jede Aufgabe korrekt einem API-Ansatz zu?

**Welche Kombination ist korrekt?**

- A) Die Message Batches API für alle drei Aufgaben verwenden, um die 50%ige Einsparung zu maximieren, und die Pipeline so konfigurieren, dass sie auf den Batch-Abschluss pollt.
- B) Synchrone Aufrufe für PR-Stilprüfungen verwenden; die Message Batches API für wöchentliche Sicherheitsaudits und nächtliche Testgenerierung verwenden. **[CORRECT]**
- C) Synchrone Aufrufe für alle drei Aufgaben verwenden, um konsistente Antwortzeiten zu gewährleisten, und sich auf Prompt-Caching verlassen, um Kosten über die Workloads hinweg zu senken.
- D) Synchrone Aufrufe für PR-Stilprüfungen und nächtliche Testgenerierung verwenden; die Message Batches API nur für wöchentliche Sicherheitsaudits verwenden.

**Warum B:** PR-Stilprüfungen blockieren Entwickler und erfordern sofortige Antworten über synchrone Aufrufe, während wöchentliche Sicherheitsaudits und nächtliche Testgenerierung planbare Aufgaben mit flexiblen Fristen sind, die ein bis zu 24-stündiges Batch-Fenster tolerieren können — was für beide die 50%ige Einsparung ermöglicht.

---

## Frage 20 (Szenario: Claude Code für Continuous Integration)

**Situation:** Ihre automatisierten Überprüfungen finden echte Probleme, aber Entwickler berichten, dass das Feedback nicht umsetzbar ist. Befunde enthalten Formulierungen wie „komplexe Ticket-Routing-Logik“ oder „potenzieller Nullzeiger“, ohne genau anzugeben, was geändert werden soll. Wenn Sie detaillierte Anweisungen wie „immer konkrete Korrekturvorschläge einschließen“ hinzufügen, produziert das Modell weiterhin inkonsistente Ausgaben — manchmal detailliert, manchmal vage. Welche Prompting-Technik liefert am zuverlässigsten konsistent umsetzbares Feedback?

**Welche Prompting-Technik ist am zuverlässigsten?**

- A) Die Anweisungen mit expliziteren Anforderungen für jeden Teil des Feedback-Formats (Ort, Problem, Schweregrad, vorgeschlagene Korrektur) weiter verfeinern.
- B) Das Kontextfenster erweitern, um mehr umgebende Codebasis einzuschließen, damit das Modell genug Informationen hat, um konkrete Korrekturen vorzuschlagen.
- C) Einen zweistufigen Ansatz implementieren, bei dem ein Prompt Probleme identifiziert und ein zweiter Korrekturen generiert, was Spezialisierung ermöglicht.
- D) 3–4 Few-Shot-Beispiele hinzufügen, die das exakt geforderte Format zeigen: identifiziertes Problem, Position im Code, konkreter Korrekturvorschlag. **[CORRECT]**

**Warum D:** Few-Shot-Beispiele sind die wirksamste Technik, um ein konsistentes Ausgabeformat zu erreichen, wenn Anweisungen allein zu variablen Ergebnissen führen. Die Bereitstellung von 3–4 Beispielen, die die exakt gewünschte Struktur zeigen (Problem, Ort, konkrete Korrektur), gibt dem Modell ein konkretes Muster zum Nachvollziehen, was zuverlässiger ist als abstrakte Anweisungen.

---

## Frage 21 (Szenario: Claude Code für Continuous Integration)

**Situation:** Ihre CI-Pipeline umfasst zwei Claude-basierte Codeüberprüfungsmodi: einen Pre-Merge-Commit-Hook, der das PR-Merging bis zum Abschluss blockiert, und eine „Tiefenanalyse“, die über Nacht läuft, auf Batch-Abschluss pollt und detaillierte Vorschläge im PR postet. Sie möchten die API-Kosten mit der Message Batches API senken, die 50 % Einsparung bietet, aber Polling erfordert und bis zu 24 Stunden dauern kann. Welcher Modus sollte Batch-Verarbeitung verwenden?

**Welcher Modus sollte Batch-Verarbeitung verwenden?**

- A) Nur der Pre-Merge-Commit-Hook.
- B) Nur die Tiefenanalyse. **[CORRECT]**
- C) Beide Modi.
- D) Keiner der beiden Modi.

**Warum B:** Die Tiefenanalyse ist ein idealer Kandidat für Batch-Verarbeitung, da sie bereits über Nacht läuft, Verzögerungen toleriert und vor der Veröffentlichung von Ergebnissen ein Polling-Modell verwendet — was der asynchronen, pollingbasierten Architektur der Message Batches API entspricht und gleichzeitig die 50%ige Einsparung ermöglicht.

---

## Frage 22 (Szenario: Claude Code für Continuous Integration)

**Situation:** Ihre automatisierte Überprüfung analysiert Kommentare und Docstrings. Der aktuelle Prompt weist Claude an, „zu prüfen, ob Kommentare korrekt und aktuell sind“. Befunde markieren häufig akzeptable Muster (TODO-Markierungen, einfache Beschreibungen), übersehen aber Kommentare, die Verhalten beschreiben, das der Code nicht mehr implementiert. Welche Änderung adressiert die Grundursache dieser inkonsistenten Analyse?

**Welche Änderung adressiert die Grundursache?**

- A) `git blame`-Daten einbeziehen, damit Claude Kommentare identifizieren kann, die älter als kürzliche Codeänderungen sind.
- B) Few-Shot-Beispiele irreführender Kommentare hinzufügen, damit das Modell ähnliche Muster in der Codebasis erkennt.
- C) TODO-, FIXME- und beschreibende Kommentarmuster vor der Analyse herausfiltern, um Rauschen zu reduzieren.
- D) Explizite Kriterien festlegen: Kommentare nur markieren, wenn das behauptete Verhalten dem tatsächlichen Verhalten des Codes widerspricht. **[CORRECT]**

**Warum D:** Explizite Kriterien — Kommentare nur markieren, wenn das behauptete Verhalten dem tatsächlichen Codeverhalten widerspricht — adressieren die Grundursache direkt, indem eine vage Anweisung durch eine präzise Definition dessen ersetzt wird, was ein Problem darstellt. Dies reduziert falsch-positive Ergebnisse bei akzeptablen Mustern und übersehene wirklich irreführende Kommentare.

---

## Frage 23 (Szenario: Claude Code für Continuous Integration)

**Situation:** Ihr automatisiertes Codeüberprüfungssystem zeigt inkonsistente Schweregradbewertungen — ähnliche Probleme wie Nullzeiger-Risiken werden in manchen PRs als „kritisch“, in anderen nur als „mittel“ eingestuft. Entwicklerumfragen zeigen wachsendes Misstrauen — viele beginnen, Befunde ohne Lesen zu verwerfen, weil „die Hälfte falsch ist“. Kategorien mit hoher Falsch-Positiv-Rate untergraben das Vertrauen in genaue Kategorien. Welcher Ansatz stellt das Vertrauen der Entwickler am besten wieder her, während das System verbessert wird?

**Welcher Ansatz stellt das Vertrauen der Entwickler am besten wieder her?**

- A) Kategorien mit hoher Falsch-Positiv-Rate (Stil, Namensgebung, Dokumentation) vorübergehend deaktivieren und nur Kategorien mit hoher Präzision beibehalten, während die Prompts verbessert werden. **[CORRECT]**
- B) Alle Kategorien aktiviert lassen, aber Konfidenzwerte bei jedem Befund anzeigen, damit Entwickler entscheiden können, was sie untersuchen.
- C) Alle Kategorien aktiviert lassen und in den nächsten Wochen Few-Shot-Beispiele hinzufügen, um die Genauigkeit jeder Kategorie zu verbessern.
- D) Eine einheitliche Reduzierung der Strenge über alle Kategorien anwenden, um die Gesamt-Falsch-Positiv-Rate zu senken.

**Warum A:** Das vorübergehende Deaktivieren von Kategorien mit hoher Falsch-Positiv-Rate stoppt sofort die Vertrauenserosion, indem störende Befunde entfernt werden, die Entwickler dazu bringen, alles zu verwerfen, während der Wert hochpräziser Kategorien wie Sicherheit und Korrektheit erhalten bleibt. Es schafft zudem Raum, die Prompts für problematische Kategorien zu verbessern, bevor sie wieder aktiviert werden.

---

## Frage 24 (Szenario: Claude Code für Continuous Integration)

**Situation:** Ihre automatisierte Überprüfung generiert Testfallvorschläge für jeden PR. Bei der Überprüfung eines PR, der Kursabschluss-Tracking hinzufügt, schlägt Claude 10 Testfälle vor, aber Entwicklerfeedback zeigt, dass 6 Szenarien duplizieren, die bereits von der bestehenden Testsuite abgedeckt sind. Welche Änderung reduziert doppelte Vorschläge am wirksamsten?

**Welche Änderung ist am wirksamsten?**

- A) Die bestehende Testdatei in den Kontext einbeziehen, damit Claude bestimmen kann, welche Szenarien bereits abgedeckt sind. **[CORRECT]**
- B) Die angeforderte Anzahl an Vorschlägen von 10 auf 5 reduzieren, in der Annahme, dass Claude die wertvollsten Fälle zuerst priorisiert.
- C) Anweisungen hinzufügen, die Claude anweisen, sich ausschließlich auf Grenzfälle und Fehlerbedingungen zu konzentrieren statt auf Erfolgspfade.
- D) Eine Nachbearbeitung implementieren, die Vorschläge filtert, deren Beschreibungen über Keyword-Überschneidung mit bestehenden Testnamen übereinstimmen.

**Warum A:** Das Einbeziehen der bestehenden Testdatei behebt die Grundursache der Duplizierung: Claude kann bereits abgedeckte Szenarien nur dann vermeiden vorzuschlagen, wenn bekannt ist, welche Tests bereits existieren. Dies gibt Claude die nötigen Informationen, um wirklich neue, wertvolle Tests vorzuschlagen.

---

## Frage 25 (Szenario: Claude Code für Continuous Integration)

**Situation:** Nachdem eine erste automatisierte Überprüfung 12 Befunde identifiziert hat, pusht ein Entwickler neue Commits, um die Probleme zu beheben. Die erneute Überprüfung ergibt 8 Befunde, aber Entwickler berichten, dass 5 vorherige Kommentare zu Code duplizieren, der in den neuen Commits bereits behoben wurde. Was ist der wirksamste Weg, dieses redundante Feedback zu eliminieren, ohne die Gründlichkeit zu beeinträchtigen?

**Was ist der wirksamste Weg, redundantes Feedback zu eliminieren?**

- A) Die Überprüfung nur ausführen, wenn der PR erstellt wird und im finalen Pre-Merge-Zustand ist, Zwischen-Commits überspringen.
- B) Einen Nachbearbeitungsfilter hinzufügen, der Befunde entfernt, die mit vorherigen anhand von Dateipfaden und Problembeschreibungen übereinstimmen, bevor Kommentare gepostet werden.
- C) Den Überprüfungsumfang auf im letzten Push geänderte Dateien beschränken und Dateien aus früheren Commits ausschließen.
- D) Vorherige Überprüfungsbefunde in den Kontext einbeziehen und Claude anweisen, nur neue oder weiterhin ungelöste Probleme zu melden. **[CORRECT]**

**Warum D:** Das Einbeziehen vorheriger Überprüfungsbefunde in den Kontext ermöglicht es Claude, neue Probleme von solchen zu unterscheiden, die bereits in kürzlichen Commits behoben wurden. Dies bewahrt die Gründlichkeit der Überprüfung und nutzt gleichzeitig Claudes Urteilsvermögen, um redundantes Feedback zu bereits behobenem Code zu vermeiden.

---

## Frage 26 (Szenario: Claude Code für Continuous Integration)

**Situation:** Ihr Pipeline-Skript führt `claude "Analyze this pull request for security issues"` aus, aber der Job hängt unendlich. Logs zeigen, dass Claude Code auf interaktive Eingabe wartet. Was ist der richtige Ansatz, um Claude Code in einer automatisierten Pipeline auszuführen?

**Was ist der richtige Ansatz?**

- A) Ein `--batch`-Flag hinzufügen: `claude --batch "Analyze this pull request for security issues"`.
- B) Das `-p`-Flag hinzufügen: `claude -p "Analyze this pull request for security issues"`. **[CORRECT]**
- C) stdin von `/dev/null` umleiten: `claude "Analyze this pull request for security issues" < /dev/null`.
- D) Die Umgebungsvariable `CLAUDE_HEADLESS=true` vor der Ausführung des Befehls setzen.

**Warum B:** Das `-p`-Flag (oder `--print`) ist die dokumentierte Methode, um Claude Code nicht-interaktiv auszuführen. Es verarbeitet den Prompt, gibt das Ergebnis auf stdout aus und beendet sich, ohne auf Benutzereingaben zu warten — ideal für CI/CD-Pipelines.

---

## Frage 27 (Szenario: Claude Code für Continuous Integration)

**Situation:** Ein Pull Request ändert 14 Dateien in einem Modul zur Bestandsverfolgung. Eine Einzeldurchgangs-Überprüfung, die alle Dateien gemeinsam analysiert, liefert inkonsistente Ergebnisse: detailliertes Feedback zu manchen Dateien, aber oberflächliche Kommentare zu anderen, übersehene offensichtliche Bugs und widersprüchliches Feedback (ein Muster wird in einer Datei markiert, identischer Code in einer anderen Datei desselben PR jedoch genehmigt). Wie sollten Sie die Überprüfung umstrukturieren?

**Wie sollten Sie die Überprüfung umstrukturieren?**

- A) Drei unabhängige vollständige PR-Überprüfungsdurchgänge ausführen und nur Probleme markieren, die in mindestens zwei der drei Durchgänge auftreten.
- B) In fokussierte Durchgänge aufteilen: jede Datei einzeln auf lokale Probleme überprüfen, dann einen separaten integrationsorientierten Durchgang ausführen, um dateiübergreifende Datenflüsse zu untersuchen. **[CORRECT]**
- C) Entwickler verpflichten, große PRs vor der automatisierten Überprüfung in kleinere Einreichungen von 3–4 Dateien aufzuteilen.
- D) Zu einem größeren Modell mit größerem Kontextfenster wechseln, damit es allen 14 Dateien in einem Durchgang ausreichend Aufmerksamkeit widmen kann.

**Warum B:** Fokussierte Durchgänge pro Datei adressieren die Grundursache — Aufmerksamkeitsverdünnung — indem sie konsistente Tiefe und zuverlässige lokale Problemerkennung sicherstellen. Ein separater integrationsorientierter Durchgang deckt dann dateiübergreifende Belange wie Abhängigkeits- und Datenfluss-Interaktionen ab.

---

## Frage 28 (Szenario: Claude Code für Continuous Integration)

**Situation:** Ihre automatisierte Codeüberprüfung liefert durchschnittlich 15 Befunde pro Pull Request, und Entwickler berichten von einer 40%igen Falsch-Positiv-Rate. Der Engpass ist die Untersuchungszeit: Entwickler müssen jeden Befund anklicken, um Claudes Begründung zu lesen, bevor sie entscheiden, ob sie ihn beheben oder verwerfen. Ihre CLAUDE.md enthält bereits umfassende Regeln für akzeptable Muster, und Stakeholder haben jeden Ansatz abgelehnt, der Befunde filtert, bevor Entwickler sie sehen. Welche Änderung adressiert die Untersuchungszeit am besten?

**Welche Änderung adressiert die Untersuchungszeit am besten?**

- A) Claude verpflichten, seine Begründung und eine Konfidenzschätzung direkt in jeden Befund aufzunehmen. **[CORRECT]**
- B) Einen Nachbearbeitungsprozessor hinzufügen, der Befundmuster analysiert und automatisch solche unterdrückt, die historischen Falsch-Positiv-Signaturen entsprechen.
- C) Befunde als „blockierende Probleme“ vs. „Vorschläge“ kategorisieren, mit unterschiedlichen Überprüfungsanforderungen je nach Stufe.
- D) Claude so konfigurieren, dass nur Befunde mit hoher Konfidenz angezeigt werden, wobei unsichere Markierungen herausgefiltert werden, bevor Entwickler sie sehen.

**Warum A:** Das Einbeziehen von Begründung und Konfidenz direkt in jeden Befund reduziert die Untersuchungszeit, da Entwickler schnell triagieren können, ohne jeden Befund zu öffnen. Es erfüllt die „keine Filterung“-Einschränkung, da alle Befunde sichtbar bleiben, während die Entscheidungsfindung der Entwickler beschleunigt wird.

---

## Frage 29 (Szenario: Claude Code für Continuous Integration)

**Situation:** Die Analyse Ihrer automatisierten Codeüberprüfung zeigt große Unterschiede bei den Falsch-Positiv-Raten je Befundkategorie: Sicherheits-/Korrektheitsbefunde haben 8 % Falsch-Positive, Performance-Befunde 18 %, Stil-/Namensbefunde 52 % und Dokumentationsbefunde 48 %. Entwicklerumfragen zeigen wachsendes Misstrauen — viele beginnen, Befunde ohne Lesen zu verwerfen, weil „die Hälfte falsch ist“. Kategorien mit hoher Falsch-Positiv-Rate untergraben das Vertrauen in genaue Kategorien. Welcher Ansatz stellt das Vertrauen der Entwickler am besten wieder her, während das System verbessert wird?

**Welcher Ansatz stellt das Vertrauen der Entwickler am besten wieder her?**

- A) Kategorien mit hoher Falsch-Positiv-Rate (Stil, Namensgebung, Dokumentation) vorübergehend deaktivieren und nur Kategorien mit hoher Präzision beibehalten, während die Prompts verbessert werden. **[CORRECT]**
- B) Alle Kategorien aktiviert lassen, aber Konfidenzwerte bei jedem Befund anzeigen, damit Entwickler entscheiden können, was sie untersuchen.
- C) Alle Kategorien aktiviert lassen und in den nächsten Wochen Few-Shot-Beispiele hinzufügen, um die Genauigkeit jeder Kategorie zu verbessern.
- D) Eine einheitliche Reduzierung der Strenge über alle Kategorien anwenden, um die Gesamt-Falsch-Positiv-Rate zu senken.

**Warum A:** Das vorübergehende Deaktivieren von Kategorien mit hoher Falsch-Positiv-Rate stoppt sofort die Vertrauenserosion, indem störende Befunde entfernt werden, die Entwickler dazu bringen, alles zu verwerfen, während der Wert hochpräziser Kategorien wie Sicherheit und Korrektheit erhalten bleibt. Es schafft zudem Raum, die Prompts für problematische Kategorien zu verbessern, bevor sie wieder aktiviert werden.

---

## Frage 30 (Szenario: Claude Code für Continuous Integration)

**Situation:** Ihr Team möchte die API-Kosten für automatisierte Analysen senken. Aktuell unterstützen synchrone Claude-Aufrufe zwei Workflows: (1) eine blockierende Pre-Merge-Prüfung, die abgeschlossen sein muss, bevor Entwickler mergen können, und (2) einen über Nacht erstellten Bericht zu technischen Schulden für die Durchsicht am nächsten Morgen. Ihr Manager schlägt vor, beide auf die Message Batches API umzustellen, um 50 % zu sparen. Wie sollten Sie diesen Vorschlag bewerten?

**Wie sollten Sie diesen Vorschlag bewerten?**

- A) Beide auf Batch-Verarbeitung umstellen mit Fallback auf synchrone Aufrufe, falls Batches zu lange dauern.
- B) Beide Workflows auf Batch-Verarbeitung mit Statusabfrage umstellen, um den Abschluss zu überprüfen.
- C) Batch-Verarbeitung nur für Berichte zu technischen Schulden verwenden; synchrone Aufrufe für Pre-Merge-Prüfungen beibehalten. **[CORRECT]**
- D) Synchrone Aufrufe für beide Workflows beibehalten, um Probleme mit der Reihenfolge der Batch-Ergebnisse zu vermeiden.

**Warum C:** Die Verarbeitung der Message Batches API kann bis zu 24 Stunden dauern, ohne Latenz-SLA, was für nächtliche Berichte zu technischen Schulden akzeptabel, aber für blockierende Pre-Merge-Prüfungen, bei denen Entwickler warten, inakzeptabel ist. Dies ordnet jeden Workflow der richtigen API basierend auf den Latenzanforderungen zu.

---

## Szenario: Codegenerierung mit Claude Code

---

## Frage 31 (Szenario: Codegenerierung mit Claude Code)

**Situation:** Sie haben Claude Code gebeten, eine Funktion zu implementieren, die API-Antworten in ein internes normalisiertes Format umwandelt. Nach zwei Iterationen entspricht die Ausgabestruktur immer noch nicht den Erwartungen — manche Felder sind unterschiedlich verschachtelt, und Zeitstempel sind falsch formatiert. Sie haben die Anforderungen in Prosa beschrieben, aber Claude interpretiert sie jedes Mal anders.

**Welcher Ansatz ist für die nächste Iteration am wirksamsten?**

- A) Ein JSON-Schema schreiben, das die erwartete Ausgabestruktur beschreibt, und Claudes Ausgabe nach jeder Iteration dagegen validieren.
- B) 2–3 konkrete Eingabe-Ausgabe-Beispiele bereitstellen, die die erwartete Transformation für repräsentative API-Antworten zeigen. **[CORRECT]**
- C) Die Anforderungen mit höherer technischer Präzision neu formulieren und exakte Feldzuordnungen, Verschachtelungsregeln und Zeitstempel-Formatstrings angeben.
- D) Claude bitten, sein aktuelles Verständnis der Anforderungen zu erklären, um herauszufinden, wo Interpretationen voneinander abweichen.

**Warum B:** Konkrete Eingabe-Ausgabe-Beispiele beseitigen die Prosa-Beschreibungen innewohnende Mehrdeutigkeit, indem sie Claude die exakten erwarteten Transformationsergebnisse zeigen. Dies adressiert direkt die Grundursache — die Fehlinterpretation textueller Anforderungen —, indem eindeutige Muster für Feldverschachtelung und Zeitstempelformatierung bereitgestellt werden.

---

## Frage 32 (Szenario: Codegenerierung mit Claude Code)

**Situation:** Sie müssen Slack als neuen Benachrichtigungskanal hinzufügen. Die bestehende Codebasis hat klare, etablierte Muster für E-Mail-, SMS- und Push-Kanäle. Slacks API bietet jedoch grundlegend unterschiedliche Integrationsansätze — Incoming Webhooks (einfach, einseitig), Bot-Tokens (unterstützen Zustellbestätigung und programmatische Steuerung) oder Slack Apps (zweiseitige Events, erfordert Workspace-Genehmigung). Ihre Aufgabe lautet „Slack-Unterstützung hinzufügen“, ohne die Integrationsmethode festzulegen oder erweiterte Funktionen wie Zustellverfolgung zu verlangen.

**Wie sollten Sie diese Aufgabe angehen?**

- A) Im direkten Ausführungsmodus mit Incoming Webhooks beginnen, um dem bestehenden einseitigen Benachrichtigungsmuster zu entsprechen.
- B) Zum Planungsmodus wechseln, um Integrationsoptionen und architektonische Auswirkungen zu erkunden, dann vor der Implementierung eine Empfehlung vorlegen. **[CORRECT]**
- C) Im direkten Ausführungsmodus beginnen, indem eine Slack-Kanalklasse anhand bestehender Muster erstellt wird, wobei die Entscheidung über die Integrationsmethode aufgeschoben wird.
- D) Im direkten Ausführungsmodus mit einem Bot-Token-Ansatz beginnen, um sicherzustellen, dass Zustellbestätigung möglich ist.

**Warum B:** Die Slack-Integration hat mehrere valide Ansätze mit erheblich unterschiedlichen architektonischen Auswirkungen, und die Anforderungen sind mehrdeutig. Der Planungsmodus ermöglicht es, Abwägungen zwischen Webhooks, Bot-Tokens und Slack Apps zu bewerten und sich vor der Implementierung auf einen Ansatz zu einigen.

---

## Frage 33 (Szenario: Codegenerierung mit Claude Code)

**Situation:** Ihre CLAUDE.md-Datei ist auf über 400 Zeilen angewachsen und enthält Coding-Standards, Testkonventionen, eine detaillierte PR-Überprüfungs-Checkliste, Deployment-Anweisungen und Datenbankmigrationsverfahren. Sie möchten, dass Claude Coding-Standards und Testkonventionen stets befolgt, PR-Überprüfungs-, Deploy- und Migrationsrichtlinien jedoch nur bei diesen Aufgaben anwendet.

**Welcher Umstrukturierungsansatz ist am wirksamsten?**

- A) Alle Richtlinien in separate Skills-Dateien nach Workflow-Typ verschieben, sodass nur eine kurze Projektbeschreibung in CLAUDE.md verbleibt.
- B) Alles in CLAUDE.md belassen, aber `@import`-Syntax verwenden, um es nach Kategorie in separat gepflegte Dateien zu organisieren.
- C) CLAUDE.md in Dateien unter `.claude/rules/` mit pfadgebundenen Glob-Mustern aufteilen, sodass jede Regel nur für die relevanten Dateitypen geladen wird.
- D) Universelle Standards in CLAUDE.md belassen und Skills für workflow-spezifische Richtlinien (PR-Überprüfung, Deploy, Migrationen) mit Trigger-Schlüsselwörtern erstellen. **[CORRECT]**

**Warum D:** CLAUDE.md-Inhalte werden in jeder Sitzung geladen, wodurch sichergestellt wird, dass Coding-Standards und Testkonventionen stets gelten, während Skills bei Bedarf aufgerufen werden, wenn Claude Trigger-Schlüsselwörter erkennt — ideal für workflow-spezifische Richtlinien wie PR-Überprüfung, Deployment und Migrationen.

---

## Frage 34 (Szenario: Codegenerierung mit Claude Code)

**Situation:** Sie haben die Aufgabe, die monolithische Anwendung Ihres Teams in Microservices umzustrukturieren. Dies betrifft Änderungen an Dutzenden Dateien und erfordert Entscheidungen über Servicegrenzen und Modulabhängigkeiten.

**Welchen Ansatz sollten Sie wählen?**

- A) Zum Planungsmodus wechseln, um die Codebasis zu erkunden, Abhängigkeiten zu verstehen und den Implementierungsansatz vor Änderungen zu entwerfen. **[CORRECT]**
- B) Im direkten Ausführungsmodus beginnen und erst nach unerwarteter Komplexität während der Implementierung zum Planungsmodus wechseln.
- C) Im direkten Ausführungsmodus beginnen und inkrementelle Änderungen vornehmen, wobei die Implementierung natürliche Servicegrenzen aufzeigt.
- D) Direkte Ausführung mit detaillierten Vorab-Anweisungen verwenden, die jede Servicestruktur festlegen.

**Warum A:** Der Planungsmodus ist die richtige Strategie für komplexe architektonische Umstrukturierungen wie die Aufteilung eines Monolithen: Er ermöglicht sichere Erkundung und fundierte Entscheidungen über Grenzen, bevor potenziell teure Änderungen an vielen Dateien vorgenommen werden.

---

## Frage 35 (Szenario: Codegenerierung mit Claude Code)

**Situation:** Ihr Team hat einen Skill `/analyze-codebase` erstellt, der eine tiefgehende Codeanalyse durchführt — Abhängigkeits-Scanning, Testabdeckungszahlen und Codequalitätsmetriken. Nach dem Ausführen des Befehls berichten Teammitglieder, dass Claude in der Sitzung weniger reaktionsschnell wird und den Kontext der ursprünglichen Aufgabe verliert.

**Wie beheben Sie dies am wirksamsten, ohne die volle Analysefähigkeit zu verlieren?**

- A) `context: fork` im Skill-Frontmatter hinzufügen, um die Analyse in einem isolierten Subagent-Kontext auszuführen. **[CORRECT]**
- B) `model: haiku` im Frontmatter hinzufügen, um ein schnelleres, günstigeres Modell für die Analyse zu verwenden.
- C) Den Skill in drei kleinere Skills aufteilen, die jeweils weniger Ausgabe erzeugen.
- D) Anweisungen zum Skill hinzufügen, alle Ergebnisse vor der Anzeige zu einer kurzen Zusammenfassung zu komprimieren.

**Warum A:** `context: fork` führt die Analyse in einem isolierten Subagent-Kontext aus, sodass die umfangreiche Ausgabe nicht das Kontextfenster der Hauptsitzung verschmutzt und Claude den Überblick über die ursprüngliche Aufgabe nicht verliert. Es bewahrt die volle Analysefähigkeit und hält gleichzeitig die Hauptsitzung reaktionsschnell.

---

## Frage 36 (Szenario: Codegenerierung mit Claude Code)

**Situation:** Ihr Team verwendet einen Skill `/commit` in `.claude/skills/commit/SKILL.md`. Ein Entwickler möchte ihn für den persönlichen Workflow anpassen (anderes Commit-Nachrichtenformat, zusätzliche Prüfungen), ohne Teamkollegen zu beeinträchtigen.

**Was empfehlen Sie?**

- A) Eine persönliche Version unter `~/.claude/skills/` mit einem anderen Namen erstellen, z. B. `/my-commit`.
- B) Bedingte Logik basierend auf dem Benutzernamen im Projekt-Skill-Frontmatter hinzufügen.
- C) Eine persönliche Version unter `~/.claude/skills/commit/SKILL.md` mit demselben Namen erstellen. **[CORRECT]**
- D) `override: true` im persönlichen Skill-Frontmatter setzen, um ihn gegenüber der Projektversion zu priorisieren.

**Warum C:** Die Auflösung von Skills richtet sich nach dem Speicherort: Enterprise überschreibt persönlich, persönlich überschreibt Projekt. Ein persönlicher Skill unter `~/.claude/skills/commit/SKILL.md` überschattet daher den `.claude/skills/commit/SKILL.md` des Teams nur für diesen Entwickler. Im Repository ändert sich nichts, Teamkollegen nutzen weiter die Projektversion, und `/commit` verhält sich für alle anderen gleich. A funktioniert technisch, ist aber die schwächere Empfehlung: Das Projekt-`/commit` bleibt neben `/my-commit` aktiv, und zwei Skills mit fast identischen `description`-Feldern machen Claudes automatische Skill-Auswahl unvorhersehbar. Außerdem passt es nicht mehr zur Gewohnheit und zur Teamdokumentation, die `/commit` vorgeben. B scheitert, weil das Skill-Frontmatter keine Bedingungen oder Benutzernamen-Logik kennt und die gemeinsame Projektdatei geändert werden müsste, was das Szenario ausschließt. D scheitert, weil es kein Feld `override` gibt: Der Vorrang ergibt sich aus dem Speicherort, nicht aus einer Deklaration.

---

## Frage 37 (Szenario: Codegenerierung mit Claude Code)

**Situation:** Ihr Team nutzt Claude Code seit Monaten. Kürzlich berichten drei Entwickler, dass Claude der Richtlinie „immer umfassende Fehlerbehandlung einschließen“ folgt, aber ein vierter, gerade beigetretener Entwickler sagt, dass Claude dies nicht befolgt. Alle vier arbeiten im selben Repo und haben aktuellen Code.

**Was ist die wahrscheinlichste Ursache und Lösung?**

- A) Die Richtlinie befindet sich in den benutzerbezogenen `~/.claude/CLAUDE.md`-Dateien der ursprünglichen Entwickler, nicht in der Projekt-`.claude/CLAUDE.md`. Die Anweisung in die Projektebene-Datei verschieben, damit alle Teammitglieder sie erhalten. **[CORRECT]**
- B) Die `~/.claude/CLAUDE.md` des neuen Entwicklers enthält widersprüchliche Anweisungen, die Projekteinstellungen überschreiben; der widersprüchliche Abschnitt sollte gelöscht werden.
- C) Claude Code lernt im Laufe der Zeit benutzerspezifische Präferenzen; der neue Entwickler muss die Anforderung wiederholen, bis Claude sie sich „merkt“.
- D) Claude Code cacht CLAUDE.md nach dem ersten Lesen; die ursprünglichen Entwickler verwenden zwischengespeicherte Versionen. Alle sollten den Claude-Code-Cache leeren.

**Warum A:** Wenn die Richtlinie nur zu den benutzerbezogenen Konfigurationen der ursprünglichen Entwickler und nicht zur projektbezogenen `.claude/CLAUDE.md` hinzugefügt wurde, erhalten neue Teammitglieder sie nicht. Das Verschieben in die Projektebene-Konfiguration stellt sicher, dass alle aktuellen und zukünftigen Teammitglieder die Richtlinie automatisch erhalten.

---

## Frage 38 (Szenario: Codegenerierung mit Claude Code)

**Situation:** Sie stellen fest, dass die Einbeziehung von 2–3 vollständigen Endpunkt-Implementierungsbeispielen als Kontext die Konsistenz bei der Generierung neuer API-Endpunkte erheblich verbessert. Dieser Kontext ist jedoch nur beim Erstellen neuer Endpunkte nützlich — nicht beim Debuggen, bei der Codeüberprüfung oder anderer Arbeit im API-Verzeichnis.

**Welcher Konfigurationsansatz ist am wirksamsten?**

- A) Endpunktbeispiele und Musterdokumentation zur Projekt-CLAUDE.md hinzufügen, damit sie stets verfügbar sind.
- B) Endpunktbeispiele bei jeder Generierungsanfrage manuell referenzieren, indem Code in den Prompt kopiert wird.
- C) Pfadspezifische Regeln in `.claude/rules/api/` konfigurieren, die Endpunktbeispiele enthalten und aktiviert werden, wenn im API-Verzeichnis gearbeitet wird.
- D) Einen Skill erstellen, der die Endpunktbeispiele referenziert und musterorientierte Anweisungen enthält, bei Bedarf über einen Slash-Command aufgerufen. **[CORRECT]**

**Warum D:** Ein bei Bedarf aufgerufener Skill lädt den Beispielkontext nur bei der Generierung neuer Endpunkte, nicht bei unabhängigen Aufgaben wie Debugging oder Überprüfung. Dies hält den Hauptkontext sauber und bewahrt gleichzeitig hochwertige Generierung, wenn sie benötigt wird.

---

## Frage 39 (Szenario: Codegenerierung mit Claude Code)

**Situation:** Ihr Team hat einen Skill `/migration` erstellt, der Datenbankmigrationsdateien generiert. Er nimmt den Migrationsnamen über `$ARGUMENTS` entgegen. In der Produktion beobachten Sie drei Probleme: (1) Entwickler führen den Skill häufig ohne Argumente aus, was zu schlecht benannten Dateien führt, (2) der Skill verwendet manchmal Datenbankschemadetails aus nicht zusammenhängenden früheren Konversationen, und (3) ein Entwickler hat versehentlich eine destruktive Test-Bereinigung ausgeführt, als der Skill breiten Tool-Zugriff hatte.

**Welcher Konfigurationsansatz behebt alle drei Probleme?**

- A) Positionsparameter `$1` und `$2` statt `$ARGUMENTS` verwenden, um bestimmte Eingaben zu erzwingen, explizite Schema-Dateiverweise über `@`-Syntax für Kontextkontrolle einbeziehen und eine Frontmatter-Beschreibung mit Warnung vor destruktiven Operationen hinzufügen.
- B) `argument-hint` im Frontmatter hinzufügen, um erforderliche Parameter anzufordern, `context: fork` verwenden, um die Ausführung zu isolieren, und `allowed-tools` auf Dateischreiboperationen beschränken. **[CORRECT]**
- C) In die Skills `/migration-create` und `/migration-apply` aufteilen, Validierungsanweisungen hinzufügen, um bei Fehlen den Migrationsnamen anzufordern, und für jeden unterschiedliche `allowed-tools`-Bereiche verwenden.
- D) Validierungsanweisungen in der Skill-SKILL.md hinzufügen, um sicherzustellen, dass `$ARGUMENTS` ein gültiger Name ist, Prompts hinzufügen, um vorherigen Konversationskontext zu ignorieren, und verbotene Operationen auflisten, die zu vermeiden sind.

**Warum B:** Dies nutzt drei separate Konfigurationsfunktionen, um jedes Problem zu adressieren: `argument-hint` verbessert die Argumenteingabe und reduziert fehlende Argumente, `context: fork` verhindert Kontextlecks aus früheren Konversationen, und `allowed-tools` beschränkt den Skill auf sichere Dateischreiboperationen und verhindert destruktive Aktionen.

---

## Frage 40 (Szenario: Codegenerierung mit Claude Code)

**Situation:** Ihre Codebasis enthält Bereiche mit unterschiedlichen Coding-Konventionen: React-Komponenten verwenden funktionalen Stil mit Hooks, API-Handler verwenden async/await mit spezifischer Fehlerbehandlung, und Datenbankmodelle folgen dem Repository-Muster. Testdateien sind über die Codebasis verteilt, direkt neben dem getesteten Code (z. B. `Button.test.tsx` neben `Button.tsx`), und Sie möchten, dass alle Tests unabhängig vom Ort denselben Konventionen folgen.

**Was ist der am besten unterstützte Weg, um sicherzustellen, dass Claude bei der Codegenerierung automatisch die richtigen Konventionen anwendet?**

- A) Alle Konventionen in die Root-CLAUDE.md unter Überschriften für jeden Bereich packen und darauf vertrauen, dass Claude ableitet, welcher Abschnitt gilt.
- B) Skills in `.claude/skills/` für jeden Codetyp erstellen, wobei Konventionen in jeder SKILL.md eingebettet sind.
- C) Eine separate CLAUDE.md-Datei in jedem Unterverzeichnis mit Konventionen für diesen Bereich platzieren.
- D) Regeldateien unter `.claude/rules/` mit YAML-Frontmatter erstellen, das Glob-Muster festlegt, um Konventionen basierend auf Dateipfaden bedingt anzuwenden. **[CORRECT]**

**Warum D:** `.claude/rules/`-Dateien mit YAML-Frontmatter und Glob-Mustern (z. B. `**/*.test.tsx`, `src/api/**/*.ts`) ermöglichen eine deterministische, pfadbasierte Anwendung von Konventionen unabhängig von der Verzeichnisstruktur. Dies ist der am besten unterstützte Ansatz für übergreifende Muster wie verteilte Testdateien.

---

## Frage 41 (Szenario: Codegenerierung mit Claude Code)

**Situation:** Sie möchten einen benutzerdefinierten Slash-Command `/review` erstellen, der die Standard-Codeüberprüfungs-Checkliste Ihres Teams ausführt. Er soll jedem Entwickler zur Verfügung stehen, wenn er das Repository klont oder aktualisiert.

**Wo sollten Sie die Befehlsdatei erstellen?**

- A) In `~/.claude/commands/` im Home-Verzeichnis jedes Entwicklers.
- B) Im Projekt-Repository unter `.claude/commands/`. **[CORRECT]**
- C) In `.claude/config.json` als Array von Befehlen.
- D) In der Root-Projekt-CLAUDE.md.

**Warum B:** Das Platzieren benutzerdefinierter Slash-Commands unter `.claude/commands/` innerhalb des Projekt-Repositorys stellt sicher, dass sie versioniert und automatisch für jeden Entwickler verfügbar sind, der das Repo klont oder aktualisiert. Dies ist der vorgesehene Ort für benutzerdefinierte Befehle auf Projektebene in Claude Code.

---

## Frage 42 (Szenario: Codegenerierung mit Claude Code)

**Situation:** Die CLAUDE.md Ihres Teams ist auf über 500 Zeilen angewachsen und vermischt TypeScript-Konventionen, Testrichtlinien, API-Muster und Deployment-Verfahren. Entwickler finden es schwierig, die richtigen Abschnitte zu finden und zu aktualisieren.

**Welchen Ansatz unterstützt Claude Code, um projektbezogene Anweisungen in fokussierte thematische Module zu organisieren?**

- A) Eine `.claude/config.yaml` definieren, die Dateimuster bestimmten Abschnitten innerhalb von CLAUDE.md zuordnet.
- B) Separate Markdown-Dateien in `.claude/rules/` erstellen, die jeweils ein Thema abdecken (z. B. `testing.md`, `api-conventions.md`). **[CORRECT]**
- C) Anweisungen in README.md-Dateien in relevanten Unterverzeichnissen aufteilen, die Claude automatisch als Anweisungen lädt.
- D) Mehrere Dateien namens CLAUDE.md auf verschiedenen Ebenen des Verzeichnisbaums erstellen, die jeweils übergeordnete Anweisungen überschreiben.

**Warum B:** Claude Code unterstützt ein `.claude/rules/`-Verzeichnis, in dem separate Markdown-Dateien für thematische Richtlinien erstellt werden können (z. B. `testing.md`, `api-conventions.md`), sodass Teams große Anweisungssätze in fokussierte, wartbare Module organisieren können.

---

## Frage 43 (Szenario: Codegenerierung mit Claude Code)

**Situation:** Sie erstellen einen benutzerdefinierten Skill `/explore-alternatives`, den Ihr Team nutzt, um Implementierungsansätze zu brainstormen und zu bewerten, bevor einer ausgewählt wird. Entwickler berichten, dass nach dem Ausführen des Skills nachfolgende Claude-Antworten von der Alternativendiskussion beeinflusst werden — manchmal mit Bezug auf verworfene Ansätze oder mit Beibehaltung von Erkundungskontext, der die eigentliche Implementierung stört.

**Wie sollten Sie diesen Skill am wirksamsten konfigurieren?**

- A) Das `!`-Präfix im Skill verwenden, um die Erkundungslogik als Bash-Subprozess auszuführen.
- B) `context: fork` im Skill-Frontmatter hinzufügen. **[CORRECT]**
- C) In zwei Skills aufteilen — `/explore-start` und `/explore-end` —, um Grenzen zu markieren, an denen der Erkundungskontext verworfen werden soll.
- D) Den Skill in `~/.claude/skills/` statt in `.claude/skills/` erstellen.

**Warum B:** `context: fork` führt den Skill in einem isolierten Subagent-Kontext aus, sodass Erkundungsdiskussionen nicht die Hauptkonversationshistorie verschmutzen. Dies verhindert, dass verworfene Ansätze und Brainstorming-Kontext die nachfolgende Implementierungsarbeit beeinflussen.

---

## Frage 44 (Szenario: Codegenerierung mit Claude Code)

**Situation:** Ihr Team möchte einen GitHub-MCP-Server hinzufügen, um PRs zu durchsuchen und den CI-Status über Claude Code zu prüfen. Jeder der sechs Entwickler hat ein eigenes persönliches GitHub-Zugriffstoken. Sie möchten konsistentes Tooling im Team, ohne Zugangsdaten in die Versionskontrolle einzuchecken.

**Welcher Konfigurationsansatz ist am wirksamsten?**

- A) Jeden Entwickler den Server im Benutzerbereich über `claude mcp add --scope user` hinzufügen lassen.
- B) Einen MCP-Server-Wrapper erstellen, der Tokens aus einer `.env`-Datei liest und GitHub-API-Aufrufe weiterleitet, dann den Wrapper zur Projekt-`.mcp.json` hinzufügen.
- C) Den Server zur Projekt-`.mcp.json` hinzufügen und Umgebungsvariablen-Substitution (`${GITHUB_TOKEN}`) für die Authentifizierung verwenden, die erforderliche Umgebungsvariable im Projekt-README dokumentieren. **[CORRECT]**
- D) Den Server im Projektbereich mit einem Platzhalter-Token konfigurieren und Entwicklern sagen, ihn in ihrer lokalen Konfiguration zu überschreiben.

**Warum C:** Eine Projekt-`.mcp.json` mit Umgebungsvariablen-Substitution ist idiomatisch: Sie bietet eine einzige, versionierte Quelle der Wahrheit für die MCP-Konfiguration, während jeder Entwickler Zugangsdaten über Umgebungsvariablen bereitstellt. Die Dokumentation der Variable erleichtert das Onboarding, ohne Geheimnisse einzuchecken.

---

## Frage 45 (Szenario: Codegenerierung mit Claude Code)

**Situation:** Sie fügen Fehlerbehandlungs-Wrapper um externe API-Aufrufe in einer Codebasis mit 120 Dateien hinzu. Die Arbeit hat drei Phasen: (1) alle Aufrufstellen und Muster entdecken, (2) gemeinsam den Fehlerbehandlungsansatz entwerfen und (3) Wrapper konsistent implementieren. In Phase 1 generiert Claude umfangreiche Ausgaben mit Hunderten von Aufrufstellen samt Kontext, wodurch das Kontextfenster schnell gefüllt wird, bevor die Entdeckung abgeschlossen ist.

**Welcher Ansatz ist am wirksamsten, um die Aufgabe abzuschließen und dabei Implementierungskonsistenz zu wahren?**

- A) Einen Explore-Subagent für Phase 1 verwenden, um die umfangreiche Entdeckungsausgabe zu isolieren und eine Zusammenfassung zurückzugeben, dann die Phasen 2–3 in der Hauptkonversation fortsetzen. **[CORRECT]**
- B) Alle Phasen in der Hauptkonversation durchführen und dabei periodisch `/compact` verwenden, um die Kontextnutzung beim Durcharbeiten der Dateien zu reduzieren.
- C) Zum Headless-Modus mit `--continue` wechseln und explizite Kontextzusammenfassungen zwischen Batch-Aufrufen übergeben, um Kontinuität zu wahren.
- D) Das Fehlerbehandlungsmuster in CLAUDE.md definieren, dann Dateien in Batches über mehrere Sitzungen verarbeiten und sich auf die gemeinsame Memory-Datei für Konsistenz verlassen.

**Warum A:** Ein Explore-Subagent isoliert die umfangreiche Entdeckungsausgabe in einem separaten Kontext und gibt nur eine prägnante Zusammenfassung an die Hauptkonversation zurück. Dies bewahrt das Hauptkontextfenster für die Phasen der gemeinsamen Gestaltung und konsistenten Implementierung, in denen erhaltener Kontext am wertvollsten ist.

---

## Szenario: Kundensupport-Agent

---

## Frage 46 (Szenario: Kundensupport-Agent)

**Situation:** Beim Testen stellen Sie fest, dass der Agent häufig `get_customer` aufruft, wenn Benutzer nach dem Bestellstatus fragen, obwohl `lookup_order` angemessener wäre. Was sollten Sie zuerst prüfen, um dieses Problem zu beheben?

**Was sollten Sie zuerst prüfen?**

- A) Einen Vorverarbeitungs-Klassifikator implementieren, um bestellungsbezogene Anfragen zu erkennen und direkt an `lookup_order` zu leiten.
- B) Die Anzahl der dem Agenten zur Verfügung stehenden Tools reduzieren, um die Auswahl zu vereinfachen.
- C) Few-Shot-Beispiele zum System-Prompt hinzufügen, die alle möglichen Bestellanfragemuster abdecken, um die Tool-Auswahl zu verbessern.
- D) Die Tool-Beschreibungen prüfen, um sicherzustellen, dass sie den Zweck jedes Tools klar unterscheiden. **[CORRECT]**

**Warum D:** Tool-Beschreibungen sind die primäre Grundlage, anhand derer das Modell entscheidet, welches Tool aufgerufen wird. Wenn ein Agent konsequent das falsche Tool wählt, besteht der erste Diagnoseschritt darin zu prüfen, ob die Tool-Beschreibungen den Zweck und die Nutzungsgrenzen jedes Tools klar trennen.

---

## Frage 47 (Szenario: Kundensupport-Agent)

**Situation:** Ihr Agent behandelt Anfragen mit einem einzelnen Anliegen mit 94 % Genauigkeit (z. B. „Ich brauche eine Rückerstattung für Bestellung #1234“). Wenn Kunden jedoch mehrere Anliegen in einer Nachricht angeben (z. B. „Ich brauche eine Rückerstattung für Bestellung #1234 und möchte außerdem die Versandadresse für Bestellung #5678 aktualisieren“), sinkt die Genauigkeit der Tool-Auswahl auf 58 %. Der Agent löst meist nur ein Anliegen oder vermischt Parameter zwischen Anfragen. Welcher Ansatz verbessert die Zuverlässigkeit bei Anfragen mit mehreren Anliegen am wirksamsten?

**Welcher Ansatz ist am wirksamsten?**

- A) Eine Vorverarbeitungsschicht implementieren, die einen separaten Modellaufruf verwendet, um Nachrichten mit mehreren Anliegen in separate Anfragen zu zerlegen, jede unabhängig zu behandeln und die Ergebnisse zusammenzuführen.
- B) Verwandte Tools zu weniger universellen Tools zusammenfassen.
- C) Few-Shot-Beispiele zum Prompt hinzufügen, die korrektes Vorgehen und korrekte Tool-Reihenfolge für Anfragen mit mehreren Anliegen demonstrieren. **[CORRECT]**
- D) Eine Antwortvalidierung implementieren, die unvollständige Antworten erkennt und den Agenten automatisch erneut auffordert, übersehene Anliegen zu lösen.

**Warum C:** Few-Shot-Beispiele, die korrektes Vorgehen und korrekte Tool-Reihenfolge für Anfragen mit mehreren Anliegen demonstrieren, sind am wirksamsten, da der Agent bei einzelnen Anliegen bereits gut abschneidet — was fehlt, ist Anleitung für das Muster der Zerlegung und Weiterleitung mehrerer Anliegen bei getrennt gehaltenen Parametern.

---

## Frage 48 (Szenario: Kundensupport-Agent)

**Situation:** Produktions-Logs zeigen, dass Ihr Agent bei einfachen Anfragen wie „Rückerstattung für Bestellung #1234“ das Anliegen in 3–4 Tool-Aufrufen mit 91 % Erfolg löst. Bei komplexen Anfragen wie „Ich wurde doppelt belastet, mein Rabatt wurde nicht angewendet, und ich möchte stornieren“ benötigt der Agent im Schnitt 12+ Tool-Aufrufe bei nur 54 % Erfolg — häufig werden Probleme sequenziell untersucht und für jedes redundante Kundendaten abgerufen. Welche Änderung verbessert die Behandlung komplexer Anfragen am wirksamsten?

**Welche Änderung ist am wirksamsten?**

- A) Explizite Verifikationspunkte zwischen den Phasen hinzufügen, die den Agenten verpflichten, nach der Lösung jedes Anliegens den Fortschritt zu protokollieren, bevor zum nächsten übergegangen wird.
- B) Die Anzahl der Tools reduzieren, indem `get_customer`, `lookup_order` und abrechnungsbezogene Tools zu einem einzigen `investigate_issue`-Tool zusammengefasst werden.
- C) Die Anfrage in separate Anliegen zerlegen, dann jedes parallel mit gemeinsamem Kundenkontext untersuchen, bevor eine endgültige Lösung synthetisiert wird. **[CORRECT]**
- D) Few-Shot-Beispiele zum System-Prompt hinzufügen, die ideale Tool-Aufruf-Sequenzen für verschiedene vielschichtige Abrechnungsszenarien demonstrieren.

**Warum C:** Die Zerlegung in separate Anliegen und die parallele Untersuchung mit gemeinsamem Kundenkontext behebt beide Hauptprobleme: Sie eliminiert redundanten Datenabruf durch Wiederverwendung gemeinsamen Kontexts über Anliegen hinweg und reduziert die Gesamtzahl der Tool-Aufruf-Schleifen durch parallele Untersuchung vor der Synthese einer einzigen Lösung.

---

## Frage 49 (Szenario: Kundensupport-Agent)

**Situation:** Ihr Agent erreicht eine Erstkontaktlösungsquote von 55 %, deutlich unter dem Ziel von 80 %. Logs zeigen, dass er einfache Fälle eskaliert (Standardersatz für beschädigte Waren mit Fotobeleg), während er versucht, komplexe Situationen, die Richtlinienausnahmen erfordern, eigenständig zu behandeln. Was ist der wirksamste Weg, die Eskalationskalibrierung zu verbessern?

**Was ist der wirksamste Weg, die Eskalationskalibrierung zu verbessern?**

- A) Den Agenten verpflichten, vor jeder Antwort die Konfidenz auf einer Skala von 1–10 selbst zu bewerten und automatisch an Menschen weiterzuleiten, wenn die Konfidenz unter einen Schwellenwert fällt.

- B) Ein separates Klassifikatormodell einsetzen, das auf historischen Tickets trainiert wurde, um vorherzusagen, welche Anfragen eine Eskalation benötigen, bevor der Hauptagent mit der Bearbeitung beginnt.
- C) Explizite Eskalationskriterien mit Few-Shot-Beispielen zum System-Prompt hinzufügen, die zeigen, wann eskaliert und wann eigenständig gelöst werden soll. **[CORRECT]**
- D) Sentiment-Analyse implementieren, um den Frustrationsgrad des Kunden zu bestimmen und automatisch jenseits eines negativen Stimmungsschwellenwerts zu eskalieren.

**Warum C:** Explizite Eskalationskriterien mit Few-Shot-Beispielen adressieren direkt die Grundursache — unklare Entscheidungsgrenzen zwischen einfachen und komplexen Fällen. Es ist der proportionalste, wirksamste erste Eingriff, der dem Agenten beibringt, wann eskaliert und wann eigenständig gelöst werden soll, ohne zusätzliche Infrastruktur.

---

## Frage 50 (Szenario: Kundensupport-Agent)

**Situation:** Nach dem Aufruf von `get_customer` und `lookup_order` verfügt der Agent über alle verfügbaren Systemdaten, steht aber weiterhin vor Unsicherheit. Welche Situation ist der am besten gerechtfertigte Auslöser für den Aufruf von `escalate_to_human`?

**Welche Situation ist am ehesten für eine Eskalation gerechtfertigt?**

- A) Ein Kunde möchte eine Bestellung stornieren, die gestern versandt wurde und morgen ankommt. Der Agent sollte eskalieren, da der Kunde nach Erhalt des Pakets seine Meinung ändern könnte.
- B) Ein Kunde behauptet, eine Bestellung nicht erhalten zu haben, aber die Sendungsverfolgung zeigt, dass sie vor drei Tagen an seiner Adresse zugestellt und unterschrieben wurde. Der Agent sollte eskalieren, da die Vorlage widersprüchlicher Beweise die Kundenbeziehung schädigen könnte.
- C) Ein Kunde verlangt eine Preisanpassung an einen Mitbewerber. Ihre Richtlinien erlauben Preisanpassungen bei Preissenkungen auf der eigenen Website innerhalb von 14 Tagen, sagen aber nichts zu Mitbewerberpreisen. Der Agent sollte zur Richtlinieninterpretation eskalieren. **[CORRECT]**
- D) Eine Kundennachricht enthält sowohl eine Abrechnungsfrage als auch eine Produktrückgabe. Der Agent sollte eskalieren, damit ein Mensch beide Anliegen in einer Interaktion koordinieren kann.

**Warum C:** Dies ist eine echte Richtlinienlücke: Die Unternehmensregeln decken Preissenkungen auf der eigenen Website ab, behandeln aber keine Preisanpassung an Mitbewerber. Der Agent darf keine Richtlinie erfinden und sollte für menschliches Urteilsvermögen eskalieren, wie bestehende Regeln zu interpretieren oder zu erweitern sind.

---

## Frage 51 (Szenario: Kundensupport-Agent)

**Situation:** Produktions-Logs zeigen, dass Ihr Agent in 12 % der Fälle `get_customer` überspringt und `lookup_order` direkt nur mit dem vom Kunden angegebenen Namen aufruft, was manchmal zu falsch identifizierten Konten und falschen Rückerstattungen führt. Welche Änderung behebt dieses Zuverlässigkeitsproblem am wirksamsten?

**Welche Änderung ist am wirksamsten?**

- A) Few-Shot-Beispiele hinzufügen, die zeigen, dass der Agent immer zuerst `get_customer` aufruft, selbst wenn Kunden freiwillig Bestelldetails angeben.
- B) Einen Routing-Klassifikator implementieren, der jede Anfrage analysiert und nur eine für diesen Anfragetyp passende Teilmenge von Tools aktiviert.
- C) Eine programmatische Vorbedingung hinzufügen, die `lookup_order` und `process_refund` blockiert, bis `get_customer` eine verifizierte Kunden-ID zurückgibt. **[CORRECT]**
- D) Den System-Prompt verstärken, dass die Kundenverifikation über `get_customer` vor jeder Bestelloperation zwingend erforderlich ist.

**Warum C:** Eine programmatische Vorbedingung bietet eine deterministische Garantie, dass die erforderliche Reihenfolge eingehalten wird. Es ist der wirksamste Ansatz, da er die Möglichkeit, die Verifikation zu überspringen, unabhängig vom LLM-Verhalten ausschließt.

---

## Frage 52 (Szenario: Kundensupport-Agent)

**Situation:** Produktionsmetriken zeigen, dass bei der Lösung komplexer Abrechnungsstreitigkeiten oder Mehrfachbestellungs-Rücksendungen die Kundenzufriedenheitswerte 15 % niedriger sind als bei einfachen Fällen — selbst wenn die Lösung technisch korrekt ist. Die Ursachenanalyse zeigt, dass der Agent korrekte Lösungen liefert, aber die Begründung inkonsistent erklärt: manchmal werden relevante Richtliniendetails ausgelassen, manchmal fehlen Zeitplaninformationen oder nächste Schritte. Die spezifischen Kontextlücken variieren von Fall zu Fall. Sie möchten die Lösungsqualität verbessern, ohne menschliche Aufsicht hinzuzufügen. Welcher Ansatz ist am wirksamsten?

**Welcher Ansatz ist am wirksamsten?**

- A) Eine Selbstkritik-Stufe hinzufügen, in der der Agent einen Antwortentwurf auf Vollständigkeit bewertet — sicherstellend, dass das Anliegen des Kunden gelöst wird, relevanter Kontext enthalten ist und Folgefragen antizipiert werden. **[CORRECT]**
- B) Eine Bestätigungsstufe hinzufügen, in der der Agent vor dem Abschluss fragt „Löst dies Ihr Anliegen vollständig?“, sodass Kunden bei Bedarf zusätzliche Informationen anfordern können.
- C) Das Modell von Haiku auf Sonnet für komplexe Fälle hochstufen, basierend auf einer definierten Komplexitätskennzahl.
- D) Few-Shot-Beispiele im System-Prompt implementieren, die vollständige Erklärungen für fünf häufige komplexe Falltypen zeigen und demonstrieren, wie Richtlinienkontext, Zeitpläne und nächste Schritte einzubeziehen sind.

**Warum A:** Eine Selbstkritik-Stufe (das Evaluator-Optimizer-Muster) adressiert direkt inkonsistente Vollständigkeit der Erklärungen, indem der Agent gezwungen wird, seinen eigenen Entwurf gegen konkrete Kriterien — wie Richtlinienkontext, Zeitpläne und nächste Schritte — zu bewerten, bevor er ihn präsentiert. Dies erfasst fallspezifische Lücken ohne menschliche Aufsicht.

---

## Frage 53 (Szenario: Kundensupport-Agent)

**Situation:** Produktionsmetriken zeigen, dass Ihr Agent im Durchschnitt 4+ API-Schleifen pro Lösung benötigt. Die Analyse zeigt, dass Claude häufig `get_customer` und `lookup_order` in separaten aufeinanderfolgenden Zügen anfordert, selbst wenn beide von Anfang an benötigt werden. Was ist der wirksamste Weg, die Anzahl der Schleifen zu reduzieren?

**Was ist der wirksamste Weg, Schleifen zu reduzieren?**

- A) Spekulative Ausführung implementieren, die automatisch wahrscheinlich benötigte Tools parallel zu jedem angeforderten Tool aufruft und alle Ergebnisse unabhängig von der ursprünglichen Anfrage zurückgibt.
- B) `max_tokens` erhöhen, um Claude mehr Raum zum Planen und zur natürlichen Kombination von Tool-Anfragen zu geben.
- C) Zusammengesetzte Tools wie `get_customer_with_orders` erstellen, die gängige Abfragekombinationen in einzelnen Aufrufen bündeln.
- D) Claude im Prompt anweisen, Tool-Anfragen in einem Zug zu bündeln und alle Ergebnisse zusammen zurückzugeben, bevor der nächste API-Aufruf erfolgt. **[CORRECT]**

**Warum D:** Claude im Prompt anzuweisen, verwandte Tool-Anfragen in einem einzigen Zug zu bündeln, nutzt seine native Fähigkeit, mehrere Tools gleichzeitig anzufordern. Dies behebt das sequenzielle Aufrufmuster direkt mit minimaler architektonischer Änderung.

---

## Frage 54 (Szenario: Kundensupport-Agent)

**Situation:** Produktions-Logs zeigen ein Muster: Kunden beziehen sich auf bestimmte Beträge (z. B. „der 15%-Rabatt, den ich erwähnt habe“), aber der Agent antwortet mit falschen Werten. Die Untersuchung zeigt, dass diese Details vor 20+ Zügen erwähnt und zu vagen Zusammenfassungen wie „Aktionspreise wurden besprochen“ verdichtet wurden. Welche Korrektur ist am wirksamsten?

**Welche Korrektur ist am wirksamsten?**

- A) Den Zusammenfassungsschwellenwert von 70 % auf 85 % erhöhen, damit Konversationen mehr Spielraum haben, bevor die Zusammenfassung ausgelöst wird.
- B) Die vollständige Konversationshistorie extern speichern und Abruf implementieren, wenn der Agent Verweise wie „wie ich erwähnt habe“ erkennt.
- C) Transaktionale Fakten (Beträge, Daten, Bestellnummern) in einen persistenten „Fall-Fakten“-Block extrahieren, der in jedem Prompt außerhalb der zusammengefassten Historie enthalten ist. **[CORRECT]**
- D) Den Zusammenfassungs-Prompt überarbeiten, um explizit alle Zahlen, Prozentsätze, Daten und vom Kunden geäußerten Erwartungen wörtlich zu bewahren.

**Warum C:** Zusammenfassung führt inhärent zum Verlust präziser Details. Die Extraktion transaktionaler Fakten in einen strukturierten „Fall-Fakten“-Block außerhalb der zusammengefassten Historie bewahrt kritische Informationen, sodass sie in jedem Prompt zuverlässig verfügbar sind, unabhängig davon, wie viele Züge zusammengefasst wurden.

---

## Frage 55 (Szenario: Kundensupport-Agent)

**Situation:** Ihr `get_customer`-Tool gibt bei der Suche nach Namen alle Übereinstimmungen zurück. Aktuell wählt Claude bei mehreren Ergebnissen den Kunden mit der jüngsten Bestellung, aber Produktionsdaten zeigen, dass dies bei mehrdeutigen Übereinstimmungen in 15 % der Fälle das falsche Konto auswählt. Wie sollten Sie dies angehen?

**Wie sollten Sie dies angehen?**

- A) Ein Konfidenzbewertungssystem implementieren, das oberhalb von 85 % Konfidenz eigenständig handelt und unterhalb des Schwellenwerts um Klärung bittet.
- B) Claude anweisen, bei mehreren Übereinstimmungen von `get_customer` einen zusätzlichen Identifikator (E-Mail, Telefon oder Bestellnummer) anzufordern, bevor eine kundenspezifische Aktion durchgeführt wird. **[CORRECT]**
- C) `get_customer` so ändern, dass basierend auf einem Ranking-Algorithmus nur die wahrscheinlichste Übereinstimmung zurückgegeben wird, wodurch Mehrdeutigkeit eliminiert wird.
- D) Few-Shot-Beispiele zum Prompt hinzufügen, die korrektes Vorgehen und korrekte Tool-Reihenfolge für mehrdeutige Übereinstimmungen demonstrieren.

**Warum B:** Den Benutzer nach einem zusätzlichen Identifikator zu fragen, ist der zuverlässigste Weg, Mehrdeutigkeit aufzulösen, da der Benutzer definitives Wissen über seine Identität hat. Ein zusätzlicher Konversationszug ist ein geringer Preis, um eine Fehlerrate von 15 % durch die Auswahl des falschen Kontos zu eliminieren.

---

## Frage 56 (Szenario: Kundensupport-Agent)

**Situation:** Produktions-Logs zeigen ein konsistentes Muster: Wenn Kunden das Wort „Konto“ in ihrer Nachricht verwenden (z. B. „Ich möchte mein Konto für eine gestern getätigte Bestellung prüfen“), ruft der Agent in 78 % der Fälle zuerst `get_customer` auf. Bei ähnlichen Formulierungen ohne „Konto“ (z. B. „Ich möchte eine gestern getätigte Bestellung prüfen“) ruft er in 93 % der Fälle zuerst `lookup_order` auf. Die Tool-Beschreibungen sind klar und eindeutig. Was ist die wahrscheinlichste Grundursache dieser Diskrepanz?

**Was ist die wahrscheinlichste Grundursache?**

- A) Der System-Prompt enthält schlüsselwortsensitive Anweisungen, die das Verhalten basierend auf Begriffen wie „Konto“ steuern und unbeabsichtigte Tool-Auswahlmuster erzeugen. **[CORRECT]**
- B) Das Basistraining des Modells erzeugt Assoziationen zwischen „Konto“-Terminologie und kundenbezogenen Operationen, die Tool-Beschreibungen überschreiben.
- C) Das Modell benötigt mehr Trainingsdaten zu Nachrichten mit mehreren Konzepten und sollte auf Beispiele mit sowohl Konto- als auch Bestellterminologie feinabgestimmt werden.
- D) Tool-Beschreibungen benötigen zusätzliche Negativbeispiele, die angeben, wann jedes Tool NICHT verwendet werden soll, um diese schlüsselwortbedingte Verwirrung zu verhindern.

**Warum A:** Das systematische schlüsselwortgesteuerte Muster (78 % vs. 93 %) deutet stark auf explizite Routing-Logik im System-Prompt hin, die auf das Wort „Konto“ reagiert und den Agenten zu kundenbezogenen Tools lenkt. Da die Tool-Beschreibungen bereits klar sind, weist die Diskrepanz auf Anweisungen auf Prompt-Ebene hin, die unbeabsichtigte Verhaltenssteuerung erzeugen.

---

## Frage 57 (Szenario: Kundensupport-Agent)

**Situation:** Produktions-Logs zeigen, dass der Agent häufig `get_customer` aufruft, wenn Benutzer nach Bestellungen fragen (z. B. „prüfe meine Bestellung #12345“), statt `lookup_order` aufzurufen. Beide Tools haben minimale Beschreibungen („Ruft Kundeninformationen ab“ / „Ruft Bestelldetails ab“) und akzeptieren ähnlich aussehende Identifikatorformate. Was ist der wirksamste erste Schritt, um die Zuverlässigkeit der Tool-Auswahl zu verbessern?

**Was ist der wirksamste erste Schritt?**

- A) Eine Routing-Schicht implementieren, die die Benutzereingabe vor jedem Zug analysiert und das richtige Tool basierend auf erkannten Schlüsselwörtern und ID-Mustern vorauswählt.
- B) Beide Tools zu einem einzigen `lookup_entity` zusammenfassen, das jeden Identifikator akzeptiert und intern entscheidet, welches Backend abgefragt wird.
- C) Few-Shot-Beispiele zum System-Prompt hinzufügen, die korrekte Tool-Auswahlmuster demonstrieren, mit 5–8 Beispielen, die bestellungsbezogene Anfragen an `lookup_order` leiten.
- D) Die Beschreibung jedes Tools um Eingabeformate, Beispielanfragen, Grenzfälle und Abgrenzungen erweitern, die erklären, wann es im Vergleich zu ähnlichen Tools zu verwenden ist. **[CORRECT]**

**Warum D:** Die Erweiterung der Tool-Beschreibungen um Eingabeformate, Beispielanfragen, Grenzfälle und klare Abgrenzungen behebt direkt die Grundursache — minimale Beschreibungen, die dem LLM nicht genug Informationen geben, um ähnliche Tools zu unterscheiden. Es ist ein erster Schritt mit geringem Aufwand und großer Wirkung, der den primären Mechanismus verbessert, den das LLM zur Tool-Auswahl nutzt.

---

## Frage 58 (Szenario: Kundensupport-Agent)

**Situation:** Sie implementieren die Agent-Schleife für Ihren Support-Agenten. Nach jedem Claude-API-Aufruf müssen Sie entscheiden, ob die Schleife fortgesetzt wird (angeforderte Tools ausführen und Claude erneut aufrufen) oder gestoppt wird (die endgültige Antwort dem Kunden präsentieren). Was bestimmt diese Entscheidung?

**Was bestimmt diese Entscheidung?**

- A) Das Feld `stop_reason` in Claudes Antwort prüfen — fortsetzen, wenn es `tool_use` ist, und stoppen, wenn es `end_turn` ist. **[CORRECT]**
- B) Claudes Text nach Formulierungen wie „Ich bin fertig“ oder „Kann ich sonst noch helfen?“ durchsuchen — natürlichsprachliche Signale zeigen den Abschluss der Aufgabe an.
- C) Eine maximale Iterationsanzahl festlegen (z. B. 10 Aufrufe) und stoppen, wenn diese erreicht ist, unabhängig davon, ob Claude weitere Arbeit anzeigt.
- D) Prüfen, ob die Antwort Assistenten-Textinhalt enthält — wenn Claude erklärenden Text generiert hat, sollte die Schleife enden.

**Warum A:** `stop_reason` ist Claudes explizites strukturiertes Signal für die Schleifensteuerung: `tool_use` zeigt an, dass Claude ein Tool ausführen und Ergebnisse zurückerhalten möchte, während `end_turn` anzeigt, dass Claude seine Antwort abgeschlossen hat und die Schleife enden sollte.

---

## Frage 59 (Szenario: Kundensupport-Agent)

**Situation:** Produktions-Logs zeigen, dass der Agent Ausgaben Ihrer MCP-Tools falsch interpretiert: Unix-Zeitstempel von `get_customer`, ISO-8601-Daten von `lookup_order` und numerische Statuscodes (1=ausstehend, 2=versandt). Manche Tools sind MCP-Server von Drittanbietern, die Sie nicht ändern können. Welcher Ansatz zur Normalisierung von Datenformaten ist am besten wartbar?

**Welcher Ansatz ist am besten wartbar?**

- A) Einen PostToolUse-Hook verwenden, um Tool-Ausgaben abzufangen und Formatierungstransformationen anzuwenden, bevor der Agent sie verarbeitet. **[CORRECT]**
- B) Tools, die Sie kontrollieren, so ändern, dass sie menschenlesbare Formate zurückgeben, und Wrapper für Tools von Drittanbietern erstellen.
- C) Ein `normalize_data`-Tool erstellen, das der Agent nach jedem Datenabruf aufruft, um Werte zu transformieren.
- D) Detaillierte Formatdokumentation zum System-Prompt hinzufügen, die die Datenkonventionen jedes Tools erklärt.

**Warum A:** Ein PostToolUse-Hook bietet einen zentralisierten, deterministischen Punkt, um alle Tool-Ausgaben — einschließlich Daten von MCP-Servern Dritter — abzufangen und zu normalisieren, bevor der Agent sie verarbeitet. Er ist besser wartbar, da die Transformationen im Code liegen und einheitlich angewendet werden, statt sich auf die Interpretation des LLM zu verlassen.

---

## Frage 60 (Szenario: Kundensupport-Agent)

**Situation:** Produktions-Logs zeigen, dass der Agent manchmal `get_customer` wählt, wenn `lookup_order` angemessener wäre, besonders bei mehrdeutigen Anfragen wie „Ich brauche Hilfe mit meinem letzten Kauf“. Sie entscheiden, Few-Shot-Beispiele zum System-Prompt hinzuzufügen, um die Tool-Auswahl zu verbessern. Welcher Ansatz adressiert das Problem am wirksamsten?

**Welcher Ansatz ist am wirksamsten?**

- A) Explizite Hinweise „verwenden, wenn“ und „nicht verwenden, wenn“ in jeder Tool-Beschreibung für mehrdeutige Fälle hinzufügen.
- B) Beispiele nach Tool gruppiert hinzufügen — alle `get_customer`-Szenarien zusammen, dann alle `lookup_order`-Szenarien.
- C) 4–6 Beispiele gezielt für mehrdeutige Szenarien hinzufügen, jeweils mit Begründung, warum ein Tool gegenüber plausiblen Alternativen gewählt wurde. **[CORRECT]**
- D) 10–15 Beispiele klarer, eindeutiger Anfragen hinzufügen, die für jedes Tool die korrekte Tool-Wahl bei typischen Szenarien demonstrieren.

**Warum C:** Few-Shot-Beispiele gezielt auf die spezifischen mehrdeutigen Szenarien auszurichten, in denen Fehler auftreten, mit expliziter Begründung, warum ein Tool gegenüber Alternativen vorzuziehen ist, vermittelt dem Modell den vergleichenden Entscheidungsprozess, der für Grenzfälle benötigt wird. Dies ist wirksamer als generische Beispiele oder deklarative Regeln.

---

## Frage 61 (Szenario: Architekturmuster für konversationelle KI)

**Situation:** Ihr Tool `remove_team_member` verwendet einen Parameter `dry_run: boolean`, um Auswirkungen vor der Ausführung zu prüfen. Das Produktions-Monitoring zeigt, dass der Agent den Vorschauschritt umgeht, indem er direkt mit `dry_run=false` aufruft. Sie müssen sicherstellen, dass jeder Entfernung eine Vorschau vorausgeht, die der Benutzer explizit bestätigt.

**Was ist der zuverlässigste Ansatz?**

- A) Serverseitige Validierung hinzufügen, die `dry_run=false` nur zulässt, wenn innerhalb der letzten 60 Sekunden ein `dry_run=true`-Aufruf mit identischen Parametern erfolgt ist.
- B) Das Tool als bestätigungspflichtig kennzeichnen und die Orchestrierungsschicht so konfigurieren, dass sie den Benutzer um Genehmigung bittet, bevor Aufrufe an gekennzeichnete Tools weitergeleitet werden.
- C) Detaillierte Anweisungen und Few-Shot-Beispiele zur Tool-Beschreibung hinzufügen, die den Agenten verpflichten, immer zuerst mit `dry_run=true` aufzurufen und auf Benutzerbestätigung zu warten, bevor erneut aufgerufen wird.
- D) Durch zwei Tools ersetzen: `preview_remove_member` gibt Auswirkungsdetails und ein einmalig verwendbares Bestätigungstoken zurück; `execute_remove_member` erfordert dieses Token, wodurch die Ausführung an die Vorschau gebunden wird. **[CORRECT]**

**Warum D:** Der Zwei-Tool-Ansatz mit Token-Bindung macht es architektonisch unmöglich, ohne vorherige Vorschau auszuführen — das Ausführungstool erfordert buchstäblich ein Token, das nur das Vorschau-Tool erzeugen kann. Dies ist der einzige Ansatz, der die Einschränkung auf Code-Ebene erzwingt, statt sich auf die Befolgung von Anweisungen durch das LLM (C), Zeit-Heuristiken (A) oder Orchestrierungsinfrastruktur (B) zu verlassen.

---

## Frage 62 (Szenario: Architekturmuster für konversationelle KI)

**Situation:** Das Produktions-Monitoring zeigt, dass Ihr Tool `search_catalog` in 12 % der Fälle fehlschlägt: 8 % sind Netzwerk-Timeouts, die bei einer Wiederholung erfolgreich sind, und 4 % sind Abfragesyntaxfehler, die unabhängig von Wiederholungen nie erfolgreich sind. Aktuell werden beide Fehlertypen identisch zurückgegeben, was zu verschwendeten Wiederholungsversuchen führt.

**Wie sollten Sie die Fehlerbehandlung des Tools ändern?**

- A) Few-Shot-Beispiele zu Ihrem System-Prompt hinzufügen, die zeigen, wie Netzwerkfehler von Syntaxfehlern zu unterscheiden sind.
- B) Exponentielle Backoff-Wiederholungslogik einheitlich auf alle Fehler anwenden.
- C) Automatische Wiederholung mit Backoff für Netzwerk-Timeouts innerhalb des Tools implementieren; Syntaxfehler sofort mit Parametervalidierungsdetails zurückgeben. **[CORRECT]**
- D) Alle Fehler mit einem booleschen `retryable`-Flag und Fehlertypdetails zurückgeben.

**Warum C:** Wiederholungen auf Tool-Ebene für transiente Fehler zu behandeln, ist die richtige Abstraktionsgrenze — das Tool hat definitives Wissen über den Fehlertyp und kann deterministische Wiederholungslogik implementieren, ohne sich darauf zu verlassen, dass der Agent ein Flag interpretiert (D) oder Anweisungen auf Prompt-Ebene befolgt (A). Einheitliches Backoff (B) verschwendet Zeit bei Syntaxfehlern, die nie erfolgreich sein werden.

---

## Frage 63 (Szenario: Architekturmuster für konversationelle KI)

**Situation:** Über mehrere Züge einer Diskussion zur Anlagestrategie äußerte ein Benutzer „Ich habe eine sehr niedrige Risikobereitschaft“ und später „Ich möchte meine Rendite maximieren“. Nun fragt er: „Worin sollte ich investieren?“

**Welcher Ansatz stellt am besten sicher, dass die Empfehlung der tatsächlichen Priorität des Benutzers entspricht?**

- A) Den Widerspruch aufzeigen und den Benutzer bitten zu klären, was wichtiger ist. **[CORRECT]**
- B) Separate Empfehlungen für beide Szenarien bereitstellen.
- C) Mit der zuletzt geäußerten Präferenz fortfahren.
- D) Ein ausgewogenes Portfolio empfehlen, ohne den Konflikt anzusprechen.

**Warum A:** Wenn sich Benutzerpräferenzen direkt widersprechen, ist das Aufzeigen des Konflikts und die Bitte um Klärung der einzige Weg, um sicherzustellen, dass die Empfehlung der tatsächlichen Absicht des Benutzers entspricht. Jeder andere Ansatz beinhaltet eine Annahme, die falsch sein könnte — maximale Rendite und niedrige Risikobereitschaft sind grundsätzlich unvereinbare Ziele, die eine menschliche Entscheidung erfordern.

---

## Frage 64 (Szenario: Architekturmuster für konversationelle KI)

**Situation:** Benutzer verfeinern Playlist-Präferenzen über mehrere Konversationszüge. Zwei Nachrichten, nachdem ein Benutzer „Ich liebe Jazz“ gesagt hat, fragt Claude: „Welche Genres mögen Sie?“

**Was ist die wahrscheinlichste Ursache?**

- A) Claude benötigt eine Vektordatenbankverbindung, um das Konversationsgedächtnis aufrechtzuerhalten.
- B) Das Kontextfenster des Modells wurde überschritten.
- C) Die Claude API erfordert einen Parameter `session_id`.
- D) Ihre Anwendung bezieht vorherige Nachrichten nicht in das Array `messages` ein. **[CORRECT]**

**Warum D:** Claude hat kein serverseitiges Gedächtnis — jeder API-Aufruf ist zustandslos. Ohne Einbeziehung der vollständigen Konversationshistorie im `messages`-Array jeder Anfrage hat Claude kein Wissen über vorherige Züge. Vektordatenbanken (A) und `session_id` (C) sind nicht Teil von Claudes Architektur; ein Überlauf des Kontextfensters (B) ist bei einem Austausch von zwei Nachrichten unmöglich.

---

## Frage 65 (Szenario: Architekturmuster für konversationelle KI)

**Situation:** Nach einer 40-minütigen Kochsitzung erreicht die Konversation 78.000 Tokens. Die Historie umfasst Allergien, Rezeptskalierung, geklärte Kochbegriffe und allgemeine Diskussion. Sie müssen Tokens reduzieren und dabei wichtige Informationen bewahren.

**Welcher Ansatz balanciert Bewahrung und Token-Reduzierung am besten?**

- A) Die gesamte Konversationshistorie zusammenfassen.
- B) Nur die letzten 20.000 Tokens behalten.
- C) Kritische strukturierte Daten (Allergien, Mengen, Präferenzen) extrahieren, allgemeine Diskussion zusammenfassen und aktuelle Austausche wörtlich behalten. **[CORRECT]**
- D) Die vollständige Konversation extern speichern und relevante Teile über semantische Suche abrufen.

**Warum C:** Der hybride Ansatz bewahrt die wertvollsten Informationen bei den geringsten Kosten. Kritische Fakten wie Allergien und Rezeptmengen werden in einen kompakten strukturierten Block extrahiert (was den bei Zusammenfassungen auftretenden Präzisionsverlust verhindert), allgemeine Diskussion wird zusammengefasst, und aktuelle Austausche werden für konversationelle Kohärenz wörtlich beibehalten. Optionen A und B riskieren den Verlust kritischer Ernährungsinformationen; D ist architektonische Übertreibung für eine einzelne Kochsitzung.

---

## Frage 66 (Szenario: Architekturmuster für konversationelle KI)

**Situation:** Benutzer berichten, dass der Assistent bei längeren Konversationen frühere Themen und Präferenzen aus den Augen verliert. Ihre aktuelle Implementierung behält nur die letzten 25 Nachrichtenpaare.

**Was ist die wirksamste Lösung?**

- A) Hybrider Ansatz: ältere Nachrichten zusammenfassen, während aktuelle wörtlich behalten werden. **[CORRECT]**
- B) Vektor-Ähnlichkeitssuche über die gesamte Konversationshistorie.
- C) Das Fenster auf 50 Nachrichtenpaare erhöhen.
- D) Verworfene Nachrichten in jedem Zug zusammenfassen und die laufende Zusammenfassung voranstellen.

**Warum A:** Der hybride Ansatz adressiert beide Dimensionen des Problems: Er bewahrt exakten aktuellen Kontext (kritisch für konversationelle Kohärenz), während eine komprimierte Darstellung früherer Präferenzen erhalten bleibt (was einen vollständigen Verlust beim Verwerfen von Paaren verhindert). Die Erhöhung des Fensters (C) verzögert lediglich dasselbe Problem. Vektorsuche (B) kann wichtigen Kontext übersehen, der der aktuellen Anfrage semantisch nicht ähnlich ist. Vollständige Zusammenfassung pro Zug (D) fügt Overhead hinzu und akkumuliert Zusammenfassungsfehler.

---

## Frage 67 (Szenario: Architekturmuster für konversationelle KI)

**Situation:** Benutzer berichten, dass Latenz und Kosten steigen, wenn Konversationen 50 Züge überschreiten.

**Was ist die Hauptursache?**

- A) Die gesamte Konversationshistorie wird bei jeder API-Anfrage einbezogen. **[CORRECT]**
- B) Das Modell erzeugt zunehmend längere Antworten.
- C) Datenbankoperationen verlangsamen sich, wenn die Historie wächst.
- D) Das Modell baut ein internes Benutzerprofil auf, das mehr Verarbeitung erfordert.

**Warum A:** Claudes API ist vollständig zustandslos — jede Anfrage muss die vollständige Konversationshistorie im `messages`-Array enthalten. Mit wachsenden Konversationen trägt jede Anfrage mehr Tokens, was direkt sowohl Verarbeitungslatenz als auch Kosten erhöht. Das Modell hält keinen internen Zustand zwischen Aufrufen (D ist falsch), und die Antwortlänge ist nicht inhärent an die Konversationslänge gebunden (B).

---

## Frage 68 (Szenario: Architekturmuster für konversationelle KI)

**Situation:** Nach drei Monaten wöchentlicher Sitzungen wächst die Konversationshistorie auf 85.000 Tokens. Wenn ein Benutzer fragt „Was haben wir über das Thema Isolation geschlussfolgert?“, gibt der Assistent generische Antworten, statt auf vorherige Diskussionen zu verweisen.

**Was ist der wirksamste Ansatz?**

- A) Rolling-Window-Kürzung.
- B) Progressive Zusammenfassung, die wichtige Schlussfolgerungen erfasst.
- C) Semantische Embeddings mit Abruf relevanter Austausche. **[CORRECT]**
- D) Strukturierte XML-Tags hinzufügen, die Diskussionsschlussfolgerungen markieren.

**Warum C:** Semantische Suche über die Konversationshistorie ist der einzige Ansatz, der auf drei Monate Diskussion skaliert und dabei in der Lage ist, spezifische relevante Austausche bei Bedarf aufzuzeigen. Rolling Window (A) würde den Großteil der Historie verwerfen. Progressive Zusammenfassung (B) komprimiert Diskussionen zu Abstraktionen, die die spezifischen Schlussfolgerungen verlieren, nach denen Benutzer fragen. XML-Tags (D) erfordern die Umstrukturierung aller vergangenen Inhalte und lösen das Abrufproblem in diesem Umfang nicht.

---

## Frage 69 (Szenario: Architekturmuster für konversationelle KI)

**Situation:** Während des QA-Tests befolgt Claude die System-Prompt-Richtlinien für die ersten 10–15 Züge, aber spätere Antworten weichen ab. Die Konversation liegt weiterhin innerhalb der Token-Grenzen.

**Was ist die beste Lösung?**

- A) Verhaltensrichtlinien in die erste Benutzernachricht verschieben.
- B) Nach 20 Zügen eine neue Konversation starten.
- C) Benutzer-Nachrichten einfügen, die Richtlinien an Konversations-Haltepunkten bekräftigen. **[CORRECT]**
- D) Nachträgliche Antwortvalidierung verwenden, um nicht konforme Antworten neu zu generieren.

**Warum C:** Die periodische Einspeisung von Verhaltenserinnerungen wirkt direkt der Anweisungsdrift entgegen, indem Einschränkungen in regelmäßigen Abständen erneut etabliert werden, während die Konversationshistorie wächst. Das Verschieben von Richtlinien in die erste Benutzernachricht (A) verringert deren Autorität. Das Starten einer neuen Konversation (B) zerstört den Kontext. Nachträgliche Antwortvalidierung (D) ist korrektiv statt präventiv und fügt erhebliche Latenz hinzu.

---

## Frage 70 (Szenario: Architekturmuster für konversationelle KI)

**Situation:** Ihr KI-Tutor hat einen 2.800-Token-System-Prompt, der Lehrmethodik und Anpassungsregeln definiert. Nach 12 Zügen beginnt der Assistent, Kompetenzstufen zu ignorieren.

**Was ist die wirksamste Korrektur?**

- A) Alle 4–5 Züge Erinnerungen einfügen.
- B) Ausführliche Regeln durch Few-Shot-Beispiele ersetzen, die Anpassung an das Kompetenzniveau demonstrieren. **[CORRECT]**
- C) Kritische Regeln an das Ende des System-Prompts stellen.
- D) Antworten bewerten und bei Abweichung des Schwierigkeitsgrads neu generieren.

**Warum B:** Ein 2.800-Token-System-Prompt mit deklarativen Regeln ist anfällig für Drift, da abstrakte Regeln erfordern, dass das Modell bei jedem Zug über sie nachdenkt. Das Ersetzen ausführlicher Regeln durch konkrete Few-Shot-Beispiele, die korrekte Anpassung an das Kompetenzniveau demonstrieren, gibt dem Modell klare Verhaltensmuster zum Nachvollziehen — dies wird über viele Züge hinweg zuverlässiger befolgt als abstrakte Anweisungen. Erinnerungseinspeisung (A) hilft, adressiert aber Symptome; Platzierung am Ende (C) hilft anfangs, aber nicht bei zugbasierter Drift; Neugenerierung (D) ist teuer und korrektiv.

---

## Frage 71 (Szenario: Architekturmuster für konversationelle KI)

**Situation:** Ihr Assistent muss einen enthusiastischen Ton beibehalten, seine Begründung erklären und klärende Fragen stellen. Wo sollten diese Verhaltensrichtlinien definiert werden?

**Wo sollten diese Verhaltensrichtlinien definiert werden?**

- A) Jeder Benutzernachricht vorangestellt.
- B) Im System-Prompt. **[CORRECT]**
- C) In der ersten Assistentennachricht.
- D) In Umgebungsvariablen.

**Warum B:** Der System-Prompt ist speziell für persistente Verhaltenseinschränkungen und Richtlinien konzipiert, die während der gesamten Konversation gelten. Das Voranstellen bei jeder Benutzernachricht (A) ist redundanter Overhead. Die erste Assistentennachricht (C) ist unzuverlässig, da das Modell von seinen eigenen vorherigen Aussagen abweichen kann. Umgebungsvariablen (D) haben keinen Einfluss auf das Modellverhalten.

---

## Frage 72 (Szenario: Architekturmuster für konversationelle KI)

**Situation:** Benutzer berichten von sich wiederholenden Antworteinleitungen wie „Gerne!“ und „Ich helfe Ihnen gerne!“

**Was ist der wirksamste Ansatz?**

- A) Eine teilweise Assistentennachricht mit einer direkten Antworteinleitung anhängen. **[CORRECT]**
- B) Die Temperature-Einstellung senken.
- C) Antworten nachbearbeiten, um Begrüßungen zu entfernen.
- D) Anweisungen zum System-Prompt hinzufügen, diese Formulierungen zu vermeiden.

**Warum A:** Das Vorbefüllen der Assistentenantwort mit dem Beginn einer direkten Antwort verhindert Begrüßungsmuster auf Generierungsebene — das Modell setzt die Vorbefüllung fort, statt neue Einleitungsformulierungen zu generieren. Anweisungen im System-Prompt (D) können helfen, sind aber weniger zuverlässig, da das Modell dennoch Varianten produzieren kann. Nachbearbeitung (C) ist ein fragiler Workaround. Temperature (B) steuert Zufälligkeit, nicht spezifische Formulierungsmuster.

---

## Frage 73 (Szenario: Architekturmuster für konversationelle KI)

**Situation:** Ein Webhook benachrichtigt Ihr System, dass das Paket eines Benutzers versandt wurde, während der Benutzer aktiv chattet. Sie möchten, dass der Assistent dies natürlich in die nächste Antwort einbezieht.

**Was ist der beste Ansatz?**

- A) Den Versandstatus zum System-Prompt hinzufügen.
- B) Eine sofortige synthetische Benutzernachricht senden.
- C) Den Assistenten zwingen, bei jedem Zug ein Status-Tool aufzurufen.
- D) Das Status-Update als Präfix an die nächste Benutzernachricht anhängen. **[CORRECT]**

**Warum D:** Das Voranstellen des Status-Updates an die nächste Benutzernachricht injiziert Echtzeitkontext an einer natürlichen Konversationsgrenze, ohne den Fluss zu stören. Das Ändern des System-Prompts (A) erfordert einen Neuaufbau der Sitzung oder ist architektonisch umständlich. Eine synthetische Benutzernachricht (B) kann den natürlichen Dialogfluss unterbrechen und die Zuordnung verwirren. Ein erzwungener Tool-Aufruf bei jedem Zug (C) ist verschwenderisch, wenn Ereignisse selten sind.

---

## Frage 74 (Szenario: Architekturmuster für konversationelle KI)

**Situation:** Benutzer senden häufig Anfragen wie „Buche einen Veranstaltungsort für die Party“. Der Assistent stellt 4+ klärende Fragen, was zu 35 % Abbruch führt.

**Welcher Ansatz verbessert den Kompromiss am besten?**

- A) Mit versteckten Standardannahmen fortfahren.
- B) Alle klärenden Fragen in einer zusammengesetzten Nachricht stellen.
- C) Annahmen explizit angeben und fortfahren, während Korrekturen eingeladen werden. **[CORRECT]**
- D) Ein strukturiertes Aufnahmeformular verwenden.

**Warum C:** Annahmen explizit anzugeben und fortzufahren, gibt dem Benutzer eine sofortige, nützliche Antwort, während seine Fähigkeit erhalten bleibt, falsche Annahmen zu korrigieren. Versteckte Standardannahmen (A) lassen den Benutzer im Unklaren darüber, was angenommen wurde. Eine zusammengesetzte Fragenliste (B) erfordert weiterhin Vorabaufwand vom Benutzer. Ein strukturiertes Formular (D) fügt mehr Reibung hinzu, nicht weniger — was dem Ziel der Abbruchreduzierung widerspricht.

---

## Frage 75 (Szenario: Architekturmuster für konversationelle KI)

**Situation:** Ihr Assistent verwendet einen System-Prompt mit Auftragnehmer-Persona. Frühe Züge befolgen die Regeln, aber ab Zug 7 gibt der Assistent generische Ratschläge. Die Konversationslänge beträgt nur 2.500 Tokens.

**Was ist die wahrscheinlichste Ursache?**

- A) System-Prompts etablieren nur das anfängliche Verhalten.
- B) Die Modellaufmerksamkeit schwächt sich mit zunehmenden Zügen ab.
- C) Akkumulierte Assistentenantworten verdünnen den Einfluss des System-Prompts. **[CORRECT]**
- D) Der System-Prompt wird nur einmal gesendet.

**Warum C:** Während sich Assistentenantworten in der Konversationshistorie ansammeln, nimmt der Anteil des Textes, der die Verhaltenseinschränkungen des System-Prompts widerspiegelt, im Verhältnis zum wachsenden Bestand assistentengenerierter Inhalte ab. Das Modell mustert zunehmend nach seinen eigenen vorherigen Ausgaben statt nach dem System-Prompt, was Drift selbst bei kurzen Token-Längen verstärkt. Der System-Prompt wird bei jedem API-Aufruf einbezogen (D ist als eigenständige Erklärung falsch), und Aufmerksamkeitsabbau des Modells (B) tritt bei 2.500 Tokens nicht auf.

---

## Frage 76 (Szenario: Architekturmuster für konversationelle KI)

**Situation:** Benutzer stellen vage Anfragen wie „Kannst du mir mit dem Bericht helfen?“ Der Assistent antwortet mit mehreren Fragen (welcher Bericht? welche Hilfe? Frist?), was zu 40 % Abbruch führt.

**Was ist die beste Lösung?**

- A) Angemessene Annahmen treffen, sie explizit angeben und eine Anpassung anbieten. **[CORRECT]**
- B) Mehrdeutigkeit vor der Antwort mit einem kleineren Modell klassifizieren.
- C) Vordefinierte Interpretationen verwenden, ohne Annahmen anzugeben.
- D) Den Assistenten auf eine klärende Frage pro Zug beschränken.

**Warum A:** Mit angemessenen, explizit angegebenen Annahmen fortzufahren, eliminiert das Hin und Her vollständig, während der Benutzer informiert und in Kontrolle bleibt. Vordefinierte stille Interpretationen (C) verwirren Benutzer, wenn die Antwort nicht ihrer Absicht entspricht. Eine Ein-Fragen-Begrenzung (D) erfordert weiterhin Züge des Hin und Her. Ein kleineres Klassifikationsmodell (B) fügt Latenz und Infrastrukturkomplexität hinzu, ohne das Kern-UX-Problem zu lösen.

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
1. Ein Koordinator mit 2+ Subagents (`allowedTools` enthält `"Task"`, Kontext wird explizit in Prompts übergeben)
2. Subagents parallel über mehrere `Task`-Aufrufe in einer einzigen Antwort ausführen
3. Strukturierte Subagent-Ausgabe verlangen: Aussage, Zitat, Quell-URL, Veröffentlichungsdatum
4. Ein Subagent-Timeout simulieren: strukturierten Fehlerkontext an den Koordinator zurückgeben und mit Teilergebnissen fortfahren
5. Mit widersprüchlichen Daten testen: beide Werte mit Zuordnung bewahren; bestätigte von umstrittenen Befunden trennen

**Domänen:** 1 (Agentenarchitektur), 2 (Tools und MCP), 5 (Kontext und Zuverlässigkeit)

---

# Anhang: Technologien und Konzepte

| Technologie | Wichtige Aspekte |
|---|---|
| **Claude Agent SDK** | AgentDefinition, Agent-Schleifen, `stop_reason`, Hooks (PostToolUse), Erzeugen von Subagents über Task, `allowedTools` |
| **Model Context Protocol (MCP)** | MCP-Server, Tools, Ressourcen, `isError`, Tool-Beschreibungen, `.mcp.json`, Umgebungsvariablen |
| **Claude Code** | CLAUDE.md-Hierarchie, `.claude/rules/` mit Glob-Mustern, `.claude/commands/`, `.claude/skills/` mit SKILL.md, Planungsmodus, `/compact`, `--resume`, `fork_session` |
| **Claude Code CLI** | `-p` / `--print` für nicht-interaktiven Modus, `--output-format json`, `--json-schema` |
| **Claude API** | `tool_use` mit JSON-Schemas, `tool_choice` ("auto"/"any"/erzwungen), `stop_reason`, `max_tokens`, System-Prompts |
| **Message Batches API** | 50 % Einsparung, bis zu 24-Stunden-Fenster, `custom_id`, kein mehrstufiges Tool-Calling |
| **JSON Schema** | Erforderlich vs. optional, nullable Felder, Enum-Typen, „other“ + Detail, Strict Mode |
| **Pydantic** | Schema-Validierung, semantische Fehler, Validierungs-/Wiederholungsschleifen |
| **Eingebaute Tools** | Read, Write, Edit, Bash, Grep, Glob — Zweck und Auswahlkriterien |
| **Few-Shot Prompting** | Gezielte Beispiele für mehrdeutige Situationen, Generalisierung auf neue Muster |
| **Prompt Chaining** | Sequenzielle Zerlegung in fokussierte Durchgänge |
| **Kontextfenster** | Token-Budgets, progressive Zusammenfassung, „Lost in the Middle“, Scratchpad-Dateien |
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
> **Online üben:** kostenlose Übungsfragen und Probeprüfungen mit Zeitlimit für alle fünf Claude-Zertifizierungen auf [claude-guides.com](https://claude-guides.com/de/) · [Praxistest mit 60 Fragen](https://claude-guides.com/practice/?lang=de#/ccar-f-practical)
