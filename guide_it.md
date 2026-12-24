# Claude Certified Architect — Certificazione Foundations

## Guida allo Studio (Basata sulla Guida Ufficiale all'Esame)

<!-- claude-guides-cta -->
> **Esercitati online:** domande di pratica gratuite e simulazioni d'esame a tempo per tutte e cinque le certificazioni Claude su [claude-guides.com](https://claude-guides.com/it/?utm_source=github&utm_medium=study_guide&utm_campaign=guide_it)

---

## Introduzione

La certificazione **Claude Certified Architect — Foundations** attesta che uno specialista è in grado di prendere decisioni ponderate sui compromessi progettuali (trade-off) durante l'implementazione di soluzioni reali basate su Claude. L'esame valuta le conoscenze fondamentali di Claude Code, del Claude Agent SDK, della Claude API e del Model Context Protocol (MCP), le tecnologie principali per la realizzazione di applicazioni di produzione con Claude.

Le domande d'esame si basano su scenari realistici del settore: sviluppo di sistemi agentici per l'assistenza clienti, progettazione di pipeline di ricerca multi-agente, integrazione di Claude Code nei processi CI/CD, creazione di strumenti per aumentare la produttività degli sviluppatori ed estrazione di dati strutturati da documenti non strutturati.

---

## Candidato Ideale

Il candidato ideale è un **solution architect** che progetta e rilascia applicazioni in produzione basate su Claude. È consigliata un'esperienza pratica di almeno 6 mesi nei seguenti ambiti:

- **Claude Agent SDK** — orchestrazione multi-agente, delega a sottoagenti, integrazione di strumenti (tool), hook del ciclo di vita (lifecycle hooks)
- **Claude Code** — CLAUDE.md, server MCP, Agent Skills, modalità di pianificazione (planning mode)
- **Model Context Protocol (MCP)** — strumenti e risorse per l'integrazione con sistemi backend
- **Prompt engineering** — schemi JSON, esempi few-shot, modelli per l'estrazione dei dati
- **Finestre di contesto (context windows)** — gestione di documenti lunghi e passaggio del contesto tra più agenti
- **Pipeline CI/CD** — revisione automatizzata del codice e generazione di test
- **Gestione delle escalation e affidabilità** — gestione degli errori e approcci human-in-the-loop

---

## Formato dell'Esame

| Parametro | Valore |
| --- | --- |
| Tipo di domanda | Scelta multipla (1 risposta corretta su 4) |
| Punteggio | Scala da 100 a 1000, punteggio minimo per il superamento **720** |
| Penalità per risposta errata | Nessuna (rispondi a tutte le domande!) |
| Scenari | 4 su 6 possibili (selezionati casualmente) |

---

## Contenuto dell'Esame: 5 Domini

| Dominio | Peso |
|---|---|
| 1. Architettura e orchestrazione degli agenti | **27%** |
| 2. Progettazione di strumenti e integrazione MCP | **18%** |
| 3. Configurazione e workflow di Claude Code | **20%** |
| 4. Prompt engineering e output strutturato | **20%** |
| 5. Gestione del contesto e affidabilità | **15%** |

---

## Scenari d'Esame

### Scenario 1: Agente per l'assistenza al cliente

Viene costruito un agente per gestire resi, contestazioni di fatturazione e problemi relativi agli account utilizzando il Claude Agent SDK. L’agente utilizza strumenti MCP (`get_customer`, `lookup_order`, `process_refund`, `escalate_to_human`). L’obiettivo è raggiungere un tasso di risoluzione al primo contatto superiore all'80%, con escalation appropriata quando necessario.

### Scenario 2: Generazione di codice con Claude Code

Claude Code viene utilizzato per accelerare lo sviluppo: generazione di codice, refactoring, debug e documentazione. È necessario integrarlo con comandi personalizzati e configurazione tramite CLAUDE.md, oltre a comprendere quando utilizzare la modalità di planning.

### Scenario 3: Sistema di ricerca multi-agente

Un agente coordinatore delega attività a subagenti specializzati: ricerca web, analisi documentale, sintesi e generazione di report. Il sistema deve produrre report completi con citazioni.

### Scenario 4: Strumenti di produttività per sviluppatori

L’agente supporta gli sviluppatori nell’esplorazione di codebase sconosciute, nella generazione di codice boilerplate e nell’automazione di attività ripetitive. Vengono utilizzati strumenti integrati (Read, Write, Bash, Grep, Glob) e server MCP.

### Scenario 5: Claude Code per la Continuous Integration

Integrazione di Claude Code in una pipeline CI/CD per revisione automatica del codice, generazione di test e feedback sulle pull request. I prompt devono essere progettati per ridurre al minimo i falsi positivi.

### Scenario 6: Estrazione di Dati Strutturati

Il sistema estrae informazioni da documenti non strutturati, valida l’output tramite JSON schema e mantiene un’elevata accuratezza. Deve gestire correttamente anche i casi limite.

---

# Documentazione ufficiale

| Risorsa | URL |
| --- | --- |
| **Claude API — Messages** | <https://platform.claude.com/docs/en/api/messages> |
| **Claude API — Tool Use** | <https://platform.claude.com/docs/en/agents-and-tools/tool-use/overview> |
| **Claude API — Message Batches** | <https://platform.claude.com/docs/en/build-with-claude/batch-processing> |
| **Claude Agent SDK — Overview** | <https://code.claude.com/docs/en/agent-sdk/overview> |
| **Claude Agent SDK — Hooks** | <https://code.claude.com/docs/en/agent-sdk/hooks> |
| **Claude Agent SDK — Subagents** | <https://code.claude.com/docs/en/agent-sdk/subagents> |
| **Claude Agent SDK — Sessions** | <https://code.claude.com/docs/en/agent-sdk/sessions> |
| **Model Context Protocol (MCP)** | <https://modelcontextprotocol.io/> |
| **MCP — Tools** | <https://modelcontextprotocol.io/specification/2026-07-28/server/tools> |
| **MCP — Resources** | <https://modelcontextprotocol.io/specification/2026-07-28/server/resources> |
| **MCP — Servers** | <https://modelcontextprotocol.io/docs/learn/server-concepts> |
| **Claude Code — Documentation** | <https://code.claude.com/docs/en/overview> |
| **Claude Code — CLAUDE.md and Memory** | <https://code.claude.com/docs/en/memory> |
| **Claude Code — Skills (inclusi i comandi slash)** | <https://code.claude.com/docs/en/skills> |
| **Claude Code — Hooks** | <https://code.claude.com/docs/en/hooks> |
| **Claude Code — Sub-agents** | <https://code.claude.com/docs/en/sub-agents> |
| **Claude Code — MCP Integration** | <https://code.claude.com/docs/en/mcp> |
| **Claude Code — GitHub Actions CI/CD** | <https://code.claude.com/docs/en/github-actions> |
| **Claude Code — GitLab CI/CD** | <https://code.claude.com/docs/en/gitlab-ci-cd> |
| **Claude Code — Headless (modalità non interattiva)** | <https://code.claude.com/docs/en/headless> |
| **Prompt Engineering Guide** | <https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/overview> |
| **Extended Thinking** | <https://platform.claude.com/docs/en/build-with-claude/extended-thinking> |
| **Anthropic Cookbook (esempi di codice)** | <https://github.com/anthropics/anthropic-cookbook> |

---

# PARTE I: FONDAMENTI TEORICI

Questa parte copre tutta la teoria necessaria per superare con successo l’esame. Il materiale è organizzato per tecnologie e concetti, piuttosto che per domini d’esame: questo approccio aiuta a costruire una comprensione più profonda di ciascun argomento.

---

# Capitolo 1: Claude API — Fondamenti dell’Interazione con il Modello

> Documentazione: [Messages API](https://platform.claude.com/docs/en/api/messages) | [Prompt Engineering](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/overview)

## 1.1 Struttura delle Richieste API

La API Claude seguono un modello request–response. Ogni richiesta alla Messages API di Claude include:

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

**Campi principali:**

- `model` — selezione del modello (`claude-opus-5-6`, `claude-sonnet-5-6`, `claude-haiku-5-5`)
- `max_tokens` — numero massimo di token nella risposta
- `system` — system prompt (definisce il comportamento del modello)
- `messages` — storico della conversazione (**è necessario inviare sempre l’intera cronologia per mantenere la coerenza**)
- `tools` — definizione degli strumenti disponibili
- `tool_choice` — strategia di selezione degli strumenti

## 1.2 Ruoli dei Messaggi

L'array `messages` utilizza due ruoli conversazionali più un ruolo di istruzione:

- `user` — messaggi dell'utente, inclusi i risultati degli strumenti (inviati come blocco di contenuto `tool_result` all'interno di un messaggio con ruolo `user`, non come ruolo `tool` separato)
- `assistant` — risposte del modello (incluse quando si invia la cronologia), incluse le richieste di utilizzo degli strumenti (blocchi di contenuto `tool_use`)
- `system` — può essere impostato tramite il campo di primo livello `system` (si applica dal primo turno) oppure in linea all'interno di `messages` come `{"role": "system", ...}` (si applica da quel punto in poi, soggetto a regole di posizionamento specifiche — vedi sotto)

I risultati degli strumenti non vengono inviati come messaggio con ruolo `"tool"`. Vengono inviati come messaggio con ruolo `user` il cui contenuto include un blocco `tool_result`:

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

`system` può anche comparire direttamente come ruolo all'interno dell'array `messages`, non solo tramite il parametro di primo livello `system`. Questo serve per aggiungere istruzioni a metà conversazione senza invalidare il prefisso in cache del campo `system` di primo livello. Ha regole di posizionamento specifiche:
- Deve seguire immediatamente un turno `user` (incluso uno con blocchi `tool_result`) o un turno `assistant` che termina con l'uso di uno strumento lato server.
- Deve precedere un turno `assistant` o essere l'ultimo elemento dell'array.
- Non può trovarsi tra un blocco `tool_use` e il suo `tool_result` — farlo restituisce un errore 400.
- I messaggi `system` successivi (inclusi quelli inseriti a metà conversazione) hanno priorità su quelli precedenti e sul campo `system` di primo livello per i turni successivi.

**Punto critico:** ad ogni richiesta API è necessario inviare **l’intera cronologia della conversazione**. Il modello non mantiene stato tra le richieste: ogni chiamata è indipendente.

## 1.3 Campo `stop_reason` nella Risposta

La risposta delle API Claude include `stop_reason`, che indica il motivo per cui la generazione si è interrotta:

| Valore | Descrizione | Azione |
| --- | --- | --- |
| `"end_turn"` | Il modello ha completato la risposta | Mostrare il risultato all’utente |
| `"tool_use"` | Il modello richiede una chiamata a uno strumento | Eseguire lo strumento e restituire il risultato |
| `"max_tokens"` | Limite di token raggiunto | La risposta è troncata; può essere necessario aumentare il limite |
| `"stop_sequence"` | È stata incontrata una sequenza di stop | Gestire in base alla logica dell’applicazione |
| `"pause_turn"` | Uno strumento server di lunga durata ha messo in pausa il turno | Rimandare la risposta così com’è per lasciare che Claude continui |
| `"refusal"` | I classificatori di sicurezza hanno rifiutato la richiesta | Non ritentare con lo stesso input; controllare `stop_details` |
| `"model_context_window_exceeded"` | La finestra di contesto si è riempita | Ridurre o riassumere il contesto, poi continuare |

Per sistemi agentici, `"tool_use"` e `"end_turn"` sono i valori più importanti: governano il ciclo dell’agente.

## 1.4 System Prompt

Il System Prompt è un’istruzione speciale che definisce contesto e regole comportamentali. Le sue caratteristiche:

- Non fa parte dell’array `messages`; viene passato separatamente nel campo `system`
- Ha priorità rispetto ai messaggi dell’utente
- Viene caricato una sola volta e si applica durante tutta la conversazione
- Serve a definire ruolo, vincoli e formato dell’output

**Importante per l’esame:** la formulazione del system prompt può creare associazioni indesiderate con gli strumenti. Ad esempio, un’istruzione come “verifica sempre il cliente” può portare il modello a usare eccessivamente `get_customer`, anche quando non necessario.

## 1.5 Context Window

La context window è la quantità totale di testo (in token) che il modello può elaborare contemporaneamente. Include:

- System prompt
- Intera cronologia dei messaggi
- Definizioni degli strumenti
- Output degli strumenti

**Problemi principali della context window:**

1. **Effetto “lost-in-the-middle”**: il modello elabora meglio informazioni all’inizio e alla fine di un input lungo, ma può perdere dettagli nella parte centrale. Mitigazione: posizionare le informazioni chiave all’inizio o alla fine.

2. **Accumulazione dei risultati degli strumenti**: ogni chiamata a uno strumento aggiunge output al contesto. Se uno strumento restituisce 40 campi ma solo 5 sono rilevanti, gran parte del contesto viene sprecata.

3. **Summarization progressiva**: quando si comprime la cronologia, valori numerici, percentuali e date tendono a perdersi o diventare vaghi (“circa”, “approssimativamente”, “alcuni”).

---

# Capitolo 2: Strumenti e `tool_use`

> Documentazione: [Tool Use](https://platform.claude.com/docs/en/agents-and-tools/tool-use/overview)

## 2.1 Cos’è `tool_use`

`tool_use` è un meccanismo che consente a Claude di chiamare funzioni esterne. Il modello non esegue direttamente codice: genera una richiesta strutturata di chiamata a uno strumento; il tuo codice esegue la funzione e restituisce il risultato.

## 2.2 Definizione degli Strumenti

Ogni strumento viene definito tramite uno schema JSON:

```json
{
  "name": "get_customer",
  "description": "Trova un cliente tramite email o ID. Restituisce il profilo del cliente, inclusi nome, email, storico ordini e stato dell’account. Utilizzare questo strumento PRIMA di lookup_order per verificare l’identità del cliente. Accetta una email (formato: user@domain.com) o un customer_id numerico.",
  "input_schema": {
    "type": "object",
    "properties": {
      "email": {"type": "string", "description": "Email del cliente"},
      "customer_id": {"type": "integer", "description": "ID numerico del cliente"}
    },
    "required": []
  }
}
```

**Aspetti critici della descrizione di uno strumento:**

1. **La descrizione è il principale criterio di selezione.** Un LLM sceglie gli strumenti in base alle loro descrizioni. Descrizioni minimali (“Recupera informazioni cliente”) portano facilmente a errori quando esistono tool simili.

2. **Nella descrizione includere:**
   - Cosa fa lo strumento e cosa restituisce
   - Formati di input ed esempi di valori
   - Casi limite e vincoli
   - Quando usarlo rispetto ad alternative simili

3. **Evitare** descrizioni identiche o sovrapposte tra strumenti. Se `analyze_content` e `analyze_document` hanno descrizioni quasi uguali, il modello tenderà a confonderli.

4. **Strumenti built-in vs MCP:** gli agenti possono preferire strumenti integrati (Read, Grep) rispetto a strumenti MCP con funzionalità simili. Per evitarlo, è necessario rafforzare le descrizioni degli strumenti MCP, evidenziando vantaggi concreti, dati esclusivi o contesti non disponibili nei tool integrati.

## 2.3 Parametro `tool_choice`

`tool_choice` controlla come il modello seleziona gli strumenti:

| Valore | Comportamento | Quando usarlo |
| --- | --- | --- |
| `{"type": "auto"}` | Il modello decide se chiamare uno strumento o rispondere in testo | Default nella maggior parte dei casi |
| `{"type": "any"}` | Il modello **deve** chiamare uno strumento | Quando è necessaria un’uscita strutturata garantita |
| `{"type": "tool", "name": "extract_metadata"}` | Il modello **deve** chiamare uno strumento specifico | Quando è necessario forzare un’azione iniziale o una sequenza di esecuzione |

**Scenari importanti:**

- `tool_choice: "any"` + più strumenti di estrazione → il modello seleziona il più adatto, ma l’output rimane strutturato
- Selezione forzata → quando è necessario garantire una prima azione specifica (es. `extract_metadata` prima dell’arricchimento)
- `{"type": "none"}` → gli strumenti restano definiti ma il modello risponde in testo

> **Nota (documentazione attuale):** l’esame verifica `auto`, `any` e la selezione forzata come descritto sopra. Sui modelli più recenti (Claude Opus 5.6/5.5, Sonnet 5.6/5.5, Fable 5.2/5.1) l’API rifiuta `any` e `tool` forzato con un errore 400; lì l’output strutturato garantito si ottiene con strumenti `strict: true` o con `output_config.format`.

## 2.4 JSON Schema per Output Strutturato

L’uso di `tool_use` con JSON schema è il modo **più affidabile** per ottenere output strutturato da Claude. Con `strict: true` sullo strumento (o con gli output JSON tramite `output_config.format`) consente di:

- Garantire JSON sintatticamente valido (nessuna parentesi mancante, nessuna virgola finale errata)
- Forzare una struttura coerente (campi obbligatori sempre presenti)
- **Non garantire la correttezza semantica** (i valori possono comunque essere errati)

**Principi chiave di progettazione degli schema:**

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
      "description": "Dettagli se category = 'other' o 'unclear'"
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
      "description": "Null se l’informazione non è presente nella fonte"
    }
  },
  "additionalProperties": false,
  "required": ["category", "severity"]
}
```

**Regole di progettazione degli schema:**

1. **Required vs optional**: rendere obbligatori solo i campi sempre disponibili. Campi obbligatori possono spingere il modello a inventare valori quando l’informazione manca.
2. **Campi nullable**: usare `"type": ["string", "null"]` per informazioni potenzialmente assenti. Il modello può restituire `null` invece di inventare dati.
3. **Enum con `"other"`**: includere `"other"` + un campo descrittivo per non perdere informazioni fuori dalle categorie predefinite.
4. **Enum `"unclear"`**: per casi in cui il modello non può classificare con sicurezza; `"unclear"` è preferibile a una classificazione errata.

## 2.5 Errori Sintattici vs Semantici

| Tipo di errore | Esempio | Mitigazione |
| --- | --- | --- |
| **Sintattico** | JSON non valido, tipo di campo errato | `tool_use` con JSON schema (elimina il problema) |
| **Semantico** | Totali incoerenti, valore nel campo sbagliato, allucinazioni | Validazione esterna, retry con feedback, meccanismi di autocorrezione |

# Capitolo 3: Claude Agent SDK — Costruzione di Sistemi Agentici

> Documentazione: [Agent SDK](https://code.claude.com/docs/en/agent-sdk/overview) | [Hooks](https://code.claude.com/docs/en/agent-sdk/hooks) | [Subagents](https://code.claude.com/docs/en/agent-sdk/subagents) | [Sessions](https://code.claude.com/docs/en/agent-sdk/sessions)

## 3.1 Cos’è un Agentic Loop

L’agentic loop è il pattern centrale per l’esecuzione autonoma di task. Il modello non si limita a rispondere: esegue una sequenza di azioni:

```
1. Invia una richiesta a Claude con strumenti disponibili
2. Riceve una risposta
3. Controlla stop_reason:
   - "tool_use" -> esegue lo strumento, aggiunge il risultato alla cronologia e torna al punto 1
   - "end_turn" -> il task è completato, mostra il risultato all’utente
4. Ripete fino al completamento
```

**Approccio guidato dal modello:** Claude decide quale strumento chiamare successivamente in base al contesto e ai risultati delle chiamate precedenti. Questo differisce da approcci a logica rigida (decision tree), in cui la sequenza è predefinita.

**Anti-pattern da evitare:**

- Analizzare il testo del modello per rilevare la conclusione (“Task completato”)
- Usare un limite arbitrario di iterazioni (es. `max_iterations=5`) come condizione primaria di stop
- Considerare la presenza di testo come segnale di completamento

**Approccio corretto:** l’unico segnale affidabile di completamento è `stop_reason == "end_turn"`.

## 3.2 Configurazione `AgentDefinition`

`AgentDefinition` è l’oggetto di configurazione di un agente nello Claude Agent SDK:

```python
customer_support_agent = AgentDefinition(
    description="Gestisce richieste clienti relative a resi e problemi d’ordine",
    prompt="Sei un agente di assistenza clienti...",
    tools=["mcp__support__get_customer", "mcp__support__lookup_order",
           "mcp__support__process_refund", "mcp__support__escalate_to_human"],
)
options = ClaudeAgentOptions(agents={"customer_support": customer_support_agent})
```

**Parametri principali:**

- `description` — identificazione e descrizione dell’agente
- `prompt` — prompt di sistema con le istruzioni operative
- `tools` — elenco degli strumenti consentiti (principio del minimo privilegio)

## 3.3 Architettura Hub-and-Spoke: Coordinator e Subagent

Un’architettura multi-agente è tipicamente costruita secondo una topologia hub-and-spoke:

```
         Coordinator
        /     |      \
   Subagent1  Subagent2  Subagent3
    (search)   (analysis)   (synthesis)
```

**Il coordinator è responsabile di:**

- Decomposizione del task in sotto-attività
- Scelta dinamica dei subagent necessari
- Delega delle attività ai subagent
- Aggregazione e validazione dei risultati
- Gestione di errori e retry
- Comunicazione del risultato finale all’utente

**Principio critico: i subagent hanno contesto isolato.**

- I subagent **non** ereditano automaticamente la cronologia del coordinator
- Tutto il contesto necessario deve essere **passato esplicitamente nel prompt**
- I subagent non condividono memoria tra chiamate
- Tutta la comunicazione avviene tramite il coordinator (per osservabilità e controllo degli errori)

## 3.4 Tool `Task` per la creazione di Subagent

I subagent vengono attivati tramite il tool `Task`:

> **Nota (documentazione attuale):** Claude Code v2.1.63 ha rinominato il tool in `Agent`, e anche l’Agent SDK usa `Agent`. La guida d’esame lo chiama ancora `Task`, quindi aspettati questo nome all’esame.

```python
# allowed_tools del coordinator deve includere "Agent" ("Task" in the exam guide and before Claude Code v2.1.63)
options = ClaudeAgentOptions(
    allowed_tools=["Agent", "mcp__support__get_customer"],
    agents={"customer_support": customer_support_agent},
)
```

**Il passaggio esplicito del contesto è obbligatorio:**

```
# Errato: il subagent non ha contesto
Task: "Analizza il documento"

# Corretto: contesto completo nel prompt
Task: "Analizza il seguente documento.
Documento: [testo completo]
Risultati di ricerca precedenti: [risultati web]
Formato di output richiesto: [schema]"
```

**Esecuzione parallela:** un coordinator può invocare più `Task` in una singola risposta — i subagent vengono eseguiti in parallelo:

```
# Un’unica risposta del coordinator contiene:
Task 1: "Cerca articoli su X"
Task 2: "Analizza documento Y"
Task 3: "Cerca articoli su Z"
# Tutti eseguiti in parallelo
```

## 3.5 Hooks nell’Agent SDK

Gli hook permettono di intercettare e trasformare eventi in punti specifici del ciclo di vita dell’agente.

**PostToolUse** intercetta il risultato di uno strumento prima che venga fornito al modello:

```python
# Esempio: normalizzazione dei formati data provenienti da diversi tool MCP
async def normalize_dates(input_data, tool_use_id, context):
    # Conversione Unix timestamp -> ISO 8601
    # Conversione "Mar 5, 2025" -> "2025-03-05"
    normalized = normalize(input_data["tool_response"])
    return {"hookSpecificOutput": {"hookEventName": "PostToolUse",
                                   "updatedToolOutput": normalized}}

options = ClaudeAgentOptions(hooks={"PostToolUse": [
    HookMatcher(matcher="^mcp__", hooks=[normalize_dates])]})
```

**Hook di intercettazione delle chiamate in uscita**: blocca azioni che violano policy:

```python
# Esempio: blocco rimborsi sopra 500$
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

**Differenza chiave: hook vs istruzioni nel prompt**

| Attributo | Hooks | Istruzioni nel prompt |
| --- | --- | --- |
| Garanzia | **Deterministica** (100%) | **Probabilistica** (>90%, non garantita) |
| Quando usarli | Regole critiche, operazioni finanziarie, compliance | Preferenze generali, raccomandazioni, formattazione |
| Esempio | Bloccare rimborsi > 500$ | “Prova a risolvere prima di escalation” |

**Regola**: quando un errore ha conseguenze finanziarie, legali o di sicurezza, usare gli hook e non il prompt.

# Capitolo 4: Model Context Protocol (MCP)

> Documentazione: [MCP](https://modelcontextprotocol.io/) | [Tools](https://modelcontextprotocol.io/specification/2026-07-28/server/tools) | [Resources](https://modelcontextprotocol.io/specification/2026-07-28/server/resources) | [Servers](https://modelcontextprotocol.io/docs/learn/server-concepts)

## 4.1 Cos’è il MCP

Il Model Context Protocol (MCP) è un protocollo aperto per collegare sistemi esterni a Claude. MCP definisce tre tipologie principali di risorse:

1. **Tools** — funzioni che l’agente può chiamare per eseguire azioni (operazioni CRUD, chiamate API, esecuzione di comandi)
2. **Resources** — dati che l’agente può leggere per ottenere contesto (documentazione, schemi di database, cataloghi di contenuti)
3. **Prompts** — template di prompt predefiniti per task ricorrenti

## 4.2 MCP Servers

Un server MCP è un processo che implementa il protocollo MCP e fornisce tools e resources. Quando ci si connette a un server MCP:

- Tutti i tool vengono scoperti automaticamente
- I tool di tutti i server connessi sono disponibili simultaneamente
- Le descrizioni dei tool determinano come il modello li utilizzerà

## 4.3 Configurazione dei Server MCP

**Configurazione di progetto (`.mcp.json`)** — per l'uso in team:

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

**Punti chiave:**

- `.mcp.json` si trova nella root del progetto ed è gestito tramite versionamento
- Le variabili d’ambiente (`${GITHUB_TOKEN}`) vengono usate per i segreti — i token non vengono mai salvati nel repository
- Il server Atlassian (Jira, Confluence) non richiede token nel file: ognuno accede con OAuth tramite `/mcp`
- È disponibile per tutti i contributori del progetto

**Configurazione utente (`~/.claude.json`)** — per server personali o sperimentali:

- Archiviata nella home directory dell’utente
- Non condivisa tramite versionamento
- Adatta a test ed esperimenti personali

**Scelta dei server:**

- Per integrazioni standard (Jira, GitHub, Slack), preferire server MCP già esistenti nella community
- Costruire server personalizzati solo per workflow specifici e non standard del team

## 4.4 Flag `isError` in MCP

Quando uno strumento MCP incontra un errore, utilizza `isError: true` nella risposta. Questo segnala all’agente che la chiamata è fallita.

**Errore strutturato (corretto):**

```json
{
  "isError": true,
  "content": [
    {"type": "text", "text": "Il servizio è temporaneamente non disponibile. Timeout durante la chiamata all’API ordini. order_id=12345"}
  ],
  "structuredContent": {
    "errorCategory": "transient",
    "isRetryable": true,
    "message": "Il servizio è temporaneamente non disponibile. Timeout durante la chiamata all’API ordini.",
    "attempted_query": "order_id=12345",
    "partial_results": null
  }
}
```

**Errore generico (anti-pattern):**

```json
{
  "isError": true,
  "content": [{"type": "text", "text": "Operazione fallita"}]
}
```

Un errore generico non fornisce informazioni utili per il processo decisionale dell’agente: non è possibile capire se ritentare, modificare la query o fare escalation.

## 4.5 MCP Resources

Le Resources sono dati che un agente può richiedere per ottenere contesto senza eseguire azioni:

- Cataloghi di contenuti (es. elenco di task di progetto, navigazione gerarchica)
- Schemi di database (per comprendere la struttura dei dati)
- Documentazione (reference API, guide interne)
- Sommari di issue o task

**Vantaggio delle Resources:** l’agente non deve effettuare chiamate esplorative a strumenti per capire quali dati esistono. Una resource fornisce una “mappa” immediata del sistema.

# Capitolo 5: Claude Code — Configurazione e Workflow

> Documentazione: [Claude Code](https://code.claude.com/docs/en/overview) | [Memory / CLAUDE.md](https://code.claude.com/docs/en/memory) | [Skills](https://code.claude.com/docs/en/skills) | [MCP](https://code.claude.com/docs/en/mcp) | [Hooks](https://code.claude.com/docs/en/hooks) | [Sub-agents](https://code.claude.com/docs/en/sub-agents) | [GitHub Actions](https://code.claude.com/docs/en/github-actions) | [Headless](https://code.claude.com/docs/en/headless)

## 5.1 Gerarchia di CLAUDE.md

CLAUDE.md è il file (o insieme di file) di istruzioni per Claude Code. Esiste una gerarchia su tre livelli:

```
1. Livello utente: ~/.claude/CLAUDE.md
   - Si applica solo a quel singolo utente
   - NON viene condiviso tramite VCS
   - Preferenze personali e stile di lavoro

2. Livello progetto: .claude/CLAUDE.md oppure CLAUDE.md nella root
   - Si applica a tutti i contributori del progetto
   - Gestito tramite VCS
   - Standard di codice, standard di testing, decisioni architetturali

3. Livello directory: CLAUDE.md nelle sottodirectory
   - Si applica quando si lavora sui file di quella directory
   - Convenzioni specifiche per quella parte del codebase
```

**Errore comune:** un nuovo membro del team non riceve le istruzioni di progetto perché sono state inserite in `~/.claude/CLAUDE.md` (livello utente) invece che in `.claude/CLAUDE.md` (livello progetto).

## 5.2 Sintassi `@path` (importazione file)

CLAUDE.md può referenziare file esterni tramite `@path`, rendendo la configurazione modulare:

```markdown
# CLAUDE.md del progetto

Gli standard di codice sono descritti in @./standards/coding-style.md  
I requisiti di test sono in @./standards/testing-requirements.md  
La panoramica del progetto è in @README.md e le dipendenze in @package.json
```

**Regole per `@path`:**

- Usare `@` immediatamente prima del percorso (senza spazi)
- Sono supportati percorsi relativi e assoluti
- I percorsi relativi sono risolti rispetto al file che contiene l’import
- I file importati possono a loro volta importare altri file, fino a quattro livelli di profondità

Questo evita duplicazioni e consente a ogni package di includere solo gli standard rilevanti.

## 5.3 Directory `.claude/rules/`

`.claude/rules/` è un’alternativa al CLAUDE.md monolitico, usata per organizzare le regole per argomento:

```
.claude/rules/
  testing.md          -- convenzioni di test
  api-conventions.md  -- convenzioni API
  deployment.md       -- regole di deployment
  react-patterns.md   -- pattern React
```

**Caratteristica chiave: YAML frontmatter con `paths` per caricamento condizionale:**

```yaml
---
paths: ["src/api/**/*"]
---

Per i file API, utilizzare async/await con gestione esplicita degli errori.
Ogni endpoint deve restituire un wrapper di risposta standard.
```

```yaml
---
paths: ["**/*.test.tsx", "**/*.test.ts"]
---

I test devono usare blocchi describe/it.
Usare factory di dati invece di valori hardcoded.
Non mockare il database—utilizzare un database di test.
```

**Come funziona:**

- Una regola viene caricata **solo** quando Claude legge, scrive o modifica un file che corrisponde al pattern `paths`
- Questo riduce il contesto e il consumo di token: le regole non rilevanti non vengono caricate
- I glob pattern permettono di applicare convenzioni per tipo di file indipendentemente dalla posizione (utile per test distribuiti nel codebase)

**Quando usare `.claude/rules/` con `paths` vs CLAUDE.md a livello directory:**

- `.claude/rules/` con `paths` — quando le convenzioni si applicano a file distribuiti in più directory (test, migrazioni)
- CLAUDE.md a livello directory — quando le regole sono specifiche di una directory e non servono altrove

## 5.4 Comandi Slash Personalizzati e Skills

> **Nota:** nella versione attuale di Claude Code, i comandi personalizzati (`.claude/commands/`) sono stati unificati con le skills (`.claude/skills/`). Entrambi i formati creano comandi `/name`. La guida d’esame fa riferimento a `.claude/commands/`, che è ancora supportato.

I comandi slash sono template di prompt riutilizzabili invocati tramite `/name`:

**Formato `.claude/commands/` (legacy, ancora supportato):**

```
.claude/commands/
  review.md        -- /review -- code review standard
  test-gen.md      -- /test-gen -- generazione test
```

**Formato `.claude/skills/` (attuale):**

```
.claude/skills/
  review/SKILL.md  -- /review -- con configurazione via frontmatter
  test-gen/SKILL.md
```

**Comandi di progetto** (`.claude/commands/` o `.claude/skills/`):

- Salvati nel VCS e disponibili a tutti dopo il clone del repository
- Garantiscono workflow coerenti a livello di team

**Comandi utente** (`~/.claude/commands/` o `~/.claude/skills/`):

- Comandi personali non condivisi tramite VCS
- Utilizzati per workflow individuali

## 5.5 Skills — `.claude/skills/`

Le Skills sono comandi avanzati configurati tramite frontmatter in `SKILL.md`:

```yaml
---
context: fork
allowed-tools: ["Read", "Grep", "Glob"]
argument-hint: "Percorso della directory da analizzare"
---

Analizza la struttura del codice nella directory specificata.
Fornisci un report su dipendenze e pattern architetturali.
```

**Parametri del frontmatter:**

| **Parametro** | **Descrizione** |
| --- | --- |
| `context: fork` | Esegue la skill in un subagent isolato. L’output dettagliato non sporca la sessione principale |
| `allowed-tools` | Limita gli strumenti disponibili (sicurezza—ad esempio la skill non può eliminare file se non autorizzata) |
| `argument-hint` | Suggerimento che richiede un argomento quando la skill viene invocata senza parametri |

> **Nota (documentazione attuale):** oggi in Claude Code `allowed-tools` pre-approva gli strumenti elencati (nessuna richiesta di permesso mentre la skill è in esecuzione) e non rimuove gli altri strumenti; per bloccare degli strumenti usare `disallowed-tools` o una regola deny nelle impostazioni (5.11). `argument-hint` è il suggerimento mostrato nell’autocompletamento, ad esempio `[directory]`.

**Quando usare una skill vs CLAUDE.md:**

- **Skill** — invocazione su richiesta per task specifici (review, analisi, generazione)
- **CLAUDE.md** — standard e convenzioni sempre attivi e caricati automaticamente

**Skill personali (`~/.claude/skills/`):**

- Permettono varianti personali con nomi diversi per evitare impatti sui collaboratori

## 5.6 Planning Mode vs Esecuzione Diretta

**Planning mode:**

- Il modello si limita a esplorare e pianificare; non esegue modifiche
- Utilizza Read, Grep, Glob per analizzare il codebase
- Produce un piano di implementazione che deve essere approvato dall’utente
- Esplorazione sicura senza effetti collaterali

**Quando usare il planning mode:**

- Modifiche estese (decine di file)
- Più approcci possibili (es. microservizi: definizione dei confini)
- Decisioni architetturali (framework, struttura del progetto)
- Codebase sconosciuti (necessità di comprensione prima delle modifiche)
- Migrazioni di librerie che coinvolgono 45+ file

**Quando usare l’esecuzione diretta:**

- Fix su singolo file con stack trace chiaro
- Aggiunta di una singola validazione
- Modifiche ben definite e non ambigue

**Approccio combinato:**

1. Planning mode per investigazione e progettazione
2. Approvazione del piano da parte dell’utente
3. Esecuzione diretta per implementare il piano approvato

**Explore subagent** — subagent specializzato per l’esplorazione del codebase:

- Isola output verbose dal contesto principale
- Restituisce solo un riassunto
- Previene l’esaurimento della context window in task multi-fase

## 5.7 Comando `/compact`

`/compact` è un comando integrato per la compressione del contesto:

- Riassume la cronologia precedente per liberare la context window
- Utilizzato in sessioni lunghe quando il contesto si riempie di output verboso di strumenti
- Rischio: valori numerici esatti, date e dettagli specifici possono andare persi durante la sintesi

## 5.8 Comando `/memory`

`/memory` è un comando integrato per la gestione della memoria tra sessioni:

- Elenca i tuoi file `CLAUDE.md`, `CLAUDE.local.md` e gli altri file di memoria negli ambiti utente e progetto; selezionane uno per aprirlo nel tuo editor (un file che non esiste ancora viene creato)
- Attiva o disattiva anche la memoria automatica (auto memory) e apre le note che Claude vi ha salvato
- Ciò che salvi in questi file viene caricato automaticamente all’inizio di ogni sessione
- Utile per memorizzare convenzioni di progetto, preferenze utente, comandi frequenti e stato del lavoro corrente
- Alternativa al dover ripetere le stesse istruzioni in ogni sessione

## 5.9 Claude Code CLI per CI/CD

**Flag `-p` (o `--print`):**

```bash
claude -p "Analizza questa pull request per problemi di sicurezza"
```

- Modalità non interattiva: elabora il prompt, stampa su stdout ed esce
- Non richiede input dell’utente
- È l’unico modo corretto per eseguire Claude in pipeline CI/CD

**Output strutturato per CI:**

```bash
claude -p "Review di questa PR" --output-format json \
  --json-schema '{"type":"object","properties":{"findings":{"type":"array","items":{"type":"string"}}},"required":["findings"]}'
```

- `--output-format json` — output in formato JSON
- `--json-schema` — validazione dell’output rispetto a uno schema
- Il risultato può essere parsato per generare automaticamente commenti inline sulla PR
- Il JSON validato si trova nel campo `structured_output` del risultato

**Limiti e prompt per le esecuzioni non presidiate:**

```bash
claude -p "Review this PR" --max-turns 5 --max-budget-usd 2 \
  --append-system-prompt "Report only security and correctness issues"
```

- `--max-turns` — limita il numero di turni agentici (solo in modalità print)
- `--max-budget-usd` — interrompe l’esecuzione quando la spesa stimata raggiunge l’importo indicato (solo in modalità print)
- `--system-prompt` sostituisce l’intero system prompt predefinito; `--append-system-prompt` lo integra e mantiene le istruzioni incorporate di Claude Code, di solito la scelta più sicura in CI

**`REVIEW.md`** contiene istruzioni del repository riservate alla code review: cosa segnalare e cosa ignorare. Code Review lo legge dal branch di base, mai dalle modifiche della pull request stessa, quindi una pull request non può riscrivere le proprie regole di review. Le convenzioni generali restano in CLAUDE.md.

**Isolamento del contesto tra sessioni:** La stessa sessione di Claude che ha generato il codice è spesso meno efficace nel revisionarlo (il modello conserva il proprio contesto di ragionamento ed è meno incline a criticare le proprie decisioni). Per la review usare un’istanza indipendente.

**Prevenzione dei commenti duplicati:** Quando si riesegue la review dopo nuovi commit, includere i risultati precedenti nel contesto e istruire Claude a segnalare solo problemi nuovi o non risolti.

## 5.10 `fork_session` e Gestione delle Sessioni

**`--resume <session-name>`** riprende una sessione nominata:

```bash
claude --resume investigation-auth-bug
```

- Continua una conversazione precedente mantenendo il contesto salvato
- Utile per indagini lunghe distribuite su più sessioni
- Rischio: se i file sono cambiati rispetto alla sessione precedente, i risultati degli strumenti possono essere obsoleti

**`fork_session`** crea un ramo indipendente a partire da un contesto condiviso:

```
Analisi codebase
         |
    fork_session
    /           \
Approccio A:     Approccio B:
Redux            Context API
```

- Entrambi i fork ereditano il contesto fino al punto di diramazione
- Successivamente divergono in modo indipendente
- Utile per confrontare approcci o testare strategie alternative
- `fork_session=True` è l’opzione dell’Agent SDK; nella CLI lo stesso si ottiene con `claude --resume investigation-auth-bug --fork-session`

**Quando avviare una nuova sessione invece di riprendere una precedente:**

- I risultati degli strumenti sono potenzialmente obsoleti (file modificati)
- È passato molto tempo e il contesto è degradato
- È preferibile ripartire con un riassunto esplicito (“Ecco ciò che abbiamo trovato finora: …”) invece di continuare una sessione basata su dati non aggiornati

## 5.11 Regole dei Permessi e Hook

La collocazione di una regola dipende da quanto rigorosamente deve essere rispettata:

| Cosa serve | Dove va | Perché |
|---|---|---|
| Una preferenza (“preferisci pnpm”, “mantieni le funzioni brevi”) | CLAUDE.md | Un’indicazione che il modello segue; nulla la impone |
| Un divieto (“non leggere mai `.env`”, “niente `git push`”) | Una regola dei permessi nelle impostazioni | Claude Code la verifica prima che lo strumento venga eseguito |
| Un’azione da eseguire ogni volta (formattare dopo ogni modifica) | Un hook | Viene eseguito a ogni evento corrispondente, qualunque cosa decida il modello |

**Le regole dei permessi** si trovano in `.claude/settings.json` (condiviso con il team), `.claude/settings.local.json` (personale, non committato) o `~/.claude/settings.json` (tutti i tuoi progetti):

```json
{
  "permissions": {
    "allow": ["Bash(npm run test *)"],
    "ask": ["Bash(git push *)"],
    "deny": ["Read(./.env)", "Bash(curl *)"]
  }
}
```

- Le regole vengono valutate nell’ordine deny, poi ask, poi allow; vince la prima corrispondenza
- Una regola allow più specifica non può ritagliare un’eccezione in una regola deny ampia
- Un hook PreToolUse che risponde “allow” non aggira una regola deny corrispondente

**Gli hook**, negli stessi file di impostazioni, eseguono un comando in corrispondenza di un evento del ciclo di vita:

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

- Gli eventi sono gli stessi degli hook dell’Agent SDK (3.5): `PreToolUse`, `PostToolUse` e altri, configurati nelle impostazioni anziché nel codice
- Un hook di comando `PreToolUse` blocca una chiamata uscendo con codice 2 (il suo stderr arriva a Claude) oppure stampando un JSON con `"permissionDecision": "deny"`

---

# Capitolo 6: Prompt Engineering — Tecniche Avanzate

> Documentazione: [Prompt Engineering](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/overview) | [Anthropic Cookbook](https://github.com/anthropics/anthropic-cookbook)

## 6.1 Few-shot Prompting

Il few-shot prompting consiste nell’inserire 2–4 esempi input/output all’interno di un prompt per dimostrare il comportamento atteso.

**Perché il few-shot è più efficace delle descrizioni testuali:**

- Un’istruzione vaga come “sii più preciso” può essere interpretata in molti modi
- Un esempio elimina l’ambiguità mostrando formato e logica decisionale attesi
- Il modello generalizza il pattern a nuovi casi (non si limita a ripetere gli esempi)

**Tipologie di esempi few-shot e quando usarli:**

1. **Esempi per scenari ambigui:**

```
Richiesta: "Il mio ordine è rotto"
Azione: chiamare get_customer -> lookup_order -> verificare stato
Motivazione: “rotto” può indicare un prodotto danneggiato; servono dettagli sull’ordine

Richiesta: "Mi serve un manager"
Azione: chiamare immediatamente escalate_to_human
Motivazione: il cliente richiede esplicitamente un umano. Non tentare risoluzione autonoma
```

2. **Esempi per formattazione dell’output:**

```
Esempio di finding:
{
  "location": "src/auth/login.ts:42",
  "issue": "SQL injection nel parametro username",
  "severity": "critical",
  "suggested_fix": "Usare query parametrizzata"
}
```

3. **Esempi per distinguere codice accettabile vs problematico:**

```
// Accettabile (non segnalare):
const items = data.filter(x => x.active);

// Problema (segnalare):
const items = data.filter(x => x.active == true); // usare strict equality ===
```

4. **Esempi per estrazione da formati documentali diversi:**

```
Documento con citazioni inline:
"Come mostrato nello studio (Smith, 2023), il tasso è del 42%."
-> {"value": "42%", "source": "Smith, 2023", "type": "inline_citation"}

Documento con bibliografia:
"Il tasso è del 42%. [1]"
-> {"value": "42%", "source": "reference_1", "type": "bibliography"}
```

5. **Esempi per misurazioni informali:**

```
Testo: "circa due manciate di riso"
-> {"amount": "~100g", "original_text": "due manciate", "precision": "approximate"}

Testo: "un pizzico di sale"
-> {"amount": "~1g", "original_text": "un pizzico", "precision": "approximate"}
```

Il few-shot è particolarmente efficace per estrarre unità di misura informali e non standardizzate, troppo variabili per istruzioni puramente regole-based.

**Regole di normalizzazione nei prompt:**
Quando si usano JSON schema rigorosi per output strutturati, è utile aggiungere regole di normalizzazione nel prompt:

```
Normalizzazione:
- Date: sempre ISO 8601 (YYYY-MM-DD); "ieri" -> calcolare una data assoluta
- Valute: importo numerico + codice valuta; "cinque euro" -> {"amount": 5, "currency": "EUR"}
- Percentuali: frazione decimale; "metà" -> 0.5
```

Questo riduce gli errori semantici, in cui il JSON è sintatticamente valido ma i valori risultano incoerenti.

## 6.2 Criteri Espliciti vs Istruzioni Vaghe

**Sbagliato (vago):**

```
Controlla la correttezza dei commenti nel codice.
Sii conservativo — riporta solo problemi ad alta confidenza.
```

**Corretto (criteri espliciti):**

```
Segnala un commento come problematico SOLO se:
1. Il commento descrive un comportamento che CONTRADDICE il comportamento reale del codice
2. Il commento fa riferimento a una funzione o variabile inesistente
3. Un commento TODO/FIXME fa riferimento a un bug già risolto nel codice

NON segnalare:
- Commenti solo obsoleti a livello stilistico
- Commenti con piccole imprecisioni di formulazione
- Commenti mancanti (è una categoria separata)
```

**Definizione delle severità con esempi:**

```
CRITICAL: Fallimento runtime per l’utente
  Esempio: NullPointerException durante l’elaborazione di un pagamento

HIGH: Vulnerabilità di sicurezza
  Esempio: SQL injection, XSS, mancanza di controlli di autorizzazione

MEDIUM: Bug logico senza impatto immediato
  Esempio: ordinamento errato, off-by-one error

LOW: Qualità del codice
  Esempio: duplicazione, algoritmo non ottimale per piccoli dataset
```

## 6.3 Prompt Chaining

Il prompt chaining scompone un task complesso in una sequenza di passaggi focalizzati:

```
Step 1: Analizzare auth.ts (solo problemi locali)
       -> Output: lista di problemi in auth.ts

Step 2: Analizzare database.ts (solo problemi locali)
       -> Output: lista di problemi in database.ts

Step 3: Passaggio di integrazione (dipendenze cross-file)
       -> Output: problemi ai confini tra moduli
```

**Perché è importante:**

- Evita la **diluizione dell’attenzione**: quando il modello riceve troppi file insieme, può perdere bug in alcuni file e fornire analisi superficiali su altri
- Garantisce qualità di analisi coerente per ogni file
- Permette di separare l’analisi locale da quella delle interazioni tra file

**Quando usare prompt chaining vs decomposizione dinamica:**

- **Prompt chaining** — task prevedibili e ripetibili (code review, migrazioni di file)
- **Decomposizione dinamica** — investigazioni aperte dove i sotto-task emergono solo durante l’esecuzione

## 6.4 Pattern “Interview”

Prima di implementare una soluzione, Claude pone domande di chiarimento:

```
Claude: "Prima di implementare il caching per l’API, alcune domande:
1. Quale strategia di invalidazione della cache preferisci—TTL o event-based?
2. È accettabile avere dati stantii quando la cache non è disponibile?
3. Il caching deve essere per utente o globale?
4. Qual è il volume di dati atteso da memorizzare in cache?"
```

**Quando è utile:**

- Domini non familiari (fintech, healthcare, sistemi legali)
- Task con implicazioni non ovvie (strategie di caching, failure mode)
- Più approcci validi dove la scelta dipende dal contesto

## 6.5 Validazione e Retry con Feedback

Quando i dati estratti falliscono la validazione:

```
Step 1: Estrazione dati dal documento
Step 2: Validazione (Pydantic, JSON Schema, regole di business)
Step 3: Se c’è un errore—retry con contesto:
  - Il documento originale
  - L’estrazione precedente (errata)
  - L’errore specifico: "Field 'total' = 150, ma sum(line_items) = 145. Ricontrollare i valori."
```

**Quando il retry è efficace:**

- Errori di formato (date nel formato errato)
- Errori strutturali (campo posizionato nel punto sbagliato)
- Incoerenze aritmetiche (il modello può ricalcolare)

**Quando il retry NON è efficace:**

- L’informazione non è presente nel documento sorgente
- Il contesto necessario è esterno (dato in un altro documento non fornito)

**Pydantic come strumento di validazione:**
Pydantic è una libreria Python per la validazione basata su schema. Per l’esame, i punti chiave sono:

- **Validazione strutturale:** tipi, campi obbligatori e vincoli enum verificati nel codice dopo aver ricevuto JSON da Claude
- **Validazione semantica:** validator custom per regole di business (somma degli elementi = totale; start_date < end_date)
- **Loop validate–retry:** in caso di errore Pydantic, si costruisce un messaggio di errore e si ripete la richiesta a Claude con il contesto dell’errore
- **Generazione JSON Schema:** i modelli Pydantic possono generare JSON Schema per `tool_use`, creando una singola fonte di verità

## 6.6 Self-correction

Pattern per rilevare contraddizioni interne:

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

Il modello estrae sia il valore dichiarato sia quello calcolato—se differiscono, `conflict_detected` consente di gestire esplicitamente la discrepanza.

---

# Capitolo 7: Message Batches API

> Documentazione: [Message Batches](https://platform.claude.com/docs/en/build-with-claude/batch-processing)

## 7.1 Panoramica

La Message Batches API consente di inviare batch di richieste per elaborazione asincrona:

| Attributo | Valore |
|---|---|
| Risparmio | **50%** rispetto alle chiamate sincrone |
| Finestra di elaborazione | Fino a **24 ore** (nessuna garanzia di latenza) |
| Limite di dimensione del batch | **100.000** richieste o **256 MB** per batch, a seconda di quale soglia si raggiunge prima |
| Multi-turn tool calling | **Non supportato** (una richiesta = una risposta) |
| Correlazione | Campo `custom_id` per collegare richiesta e risposta |

I job più grandi del limite di dimensione del batch vanno suddivisi in più batch.

## 7.2 Quando usare Batch API vs API sincrona

| Task | API | Motivazione |
| --- | --- | --- |
| Controllo PR pre-merge | **Sincrona** | Lo sviluppatore è in attesa; 24 ore non accettabili |
| Report tecnico notturno | **Batch** | Il risultato serve al mattino; utile il risparmio del 50% |
| Audit di sicurezza settimanale | **Batch** | Non urgente; ottimizzazione dei costi |
| Code review interattiva | **Sincrona** | Necessaria risposta immediata |
| Elaborazione 10.000 documenti | **Batch** | Processing massivo; forte beneficio economico |

## 7.3 Utilizzo di `custom_id`

```json
{
  "custom_id": "doc-invoice-2024-001",
  "params": {
    "model": "claude-sonnet-4-6",
    "max_tokens": 1024,
    "messages": [{"role": "user", "content": "Estrai i dati da: ..."}]
  }
}
```

`custom_id` consente di:

- Collegare il risultato al documento originale
- In caso di errore, reinviare solo i documenti falliti
- Evitare di rielaborare documenti già processati con successo

## 7.4 Gestione dei fallimenti nei batch

1. Invio di un batch di 100 documenti  
2. 95 elaborati con successo; 5 falliti (context limit exceeded)  
3. Identificazione dei fallimenti tramite `custom_id`  
4. Modifica della strategia (es. suddivisione dei documenti lunghi in chunk)  
5. Reinvio solo dei 5 documenti falliti  

## 7.5 Pianificazione SLA

Se è necessario ottenere un risultato entro 30 ore e la Batch API può impiegare fino a 24 ore:

- Finestra di invio: 30 - 24 = **6 ore**
- I batch devono essere inviati non oltre 24 ore prima della scadenza
- Per invii frequenti, suddividere in finestre da 4 ore

---

# Capitolo 8: Strategie di Decomposizione dei Task

## 8.1 Pipeline Fisse (Prompt Chaining)

Ogni step è definito in anticipo:

```
Documento -> Estrazione metadata -> Estrazione dati -> Validazione -> Enrichment -> Output finale
```

**Quando usarle:**

- La struttura del task è prevedibile (le review seguono sempre lo stesso template)
- Tutti i passaggi sono noti a priori
- Serve stabilità e riproducibilità

## 8.2 Decomposizione Dinamica Adattiva

I sotto-task vengono generati in base ai risultati intermedi:

```
1. "Aggiungere test a un codebase legacy"
2. -> Prima: mappare la struttura (Glob, Grep)
3. -> Trovati: 3 moduli senza test, 2 con copertura parziale
4. -> Priorità: iniziare dal modulo pagamenti (alto rischio)
5. -> Durante il lavoro: scoperta una dipendenza da un’API esterna
6. -> Adattamento: aggiungere un mock per l’API esterna prima di scrivere i test
```

**Quando usarla:**

- Task investigativi aperti
- Quando lo scope completo non è noto a priori
- Quando ogni step dipende dai risultati del precedente

## 8.3 Multi-pass Code Review

Per pull request con 10+ file:

```
Pass 1 (per file): Analisi auth.ts -> problemi locali
Pass 1 (per file): Analisi database.ts -> problemi locali
Pass 1 (per file): Analisi routes.ts -> problemi locali
...
Pass 2 (integrazione): analisi delle relazioni tra file
  -> Problemi cross-file: tipi incoerenti, dipendenze circolari
```

**Perché un singolo pass su 14 file è problematico:**

- Diluizione dell’attenzione: analisi approfondita su alcuni file, superficiale su altri
- Incoerenza nelle valutazioni: pattern segnalati in un file ma ignorati in un altro
- Bug mancati: errori evidenti non rilevati per overload cognitivo

---

# Capitolo 9: Escalation e Human-in-the-Loop

## 9.1 Quando effettuare escalation a un umano

**Trigger di escalation (regole esplicite):**

| Situazione | Azione |
| --- | --- |
| Il cliente chiede esplicitamente “voglio un manager” | Escalation immediata; non tentare risoluzione |
| La policy non copre la richiesta | Escalation (es. price matching con competitor non previsto) |
| L’agente non riesce a progredire | Escalation dopo un numero ragionevole di tentativi |
| Operazioni finanziarie sopra una soglia | Escalation (meglio se applicata via hook, non prompt) |
| Più corrispondenze nella ricerca cliente | Richiedere ulteriori identificativi; non fare supposizioni |

**Non sono trigger affidabili:**

| Metodo non affidabile | Perché fallisce |
| --- | --- |
| Analisi del sentiment | Lo stato emotivo non correlato alla complessità del caso |
| Confidence score del modello (1–10) | Il modello può essere sicuro ma errato |
| Classificatori automatici | Overengineering e necessità di dati di training |

## 9.2 Pattern di escalation

**Escalation immediata:**

```
Cliente: "Voglio parlare con un manager"
Agente: [chiama immediatamente escalate_to_human]
NON: "Posso aiutarti con il tuo problema..."
```

**Escalation dopo tentativo di risoluzione:**

```
Cliente: "Il frigorifero si è rotto due giorni dopo l’acquisto"
Agente: [verifica ordine, propone sostituzione in garanzia]
Se il cliente non è soddisfatto -> escalation
```

**Escalation sfumata (acknowledge → soluzione → escalation su insistenza):**

```
Cliente: "È inaccettabile, sono molto insoddisfatto della qualità!"
Agente: [riconosce la frustrazione] "Capisco la tua frustrazione."
       [propone una soluzione] "Posso offrire una sostituzione o un rimborso."
Cliente: "No, voglio parlare con qualcuno!"
Agente: [il cliente insiste di nuovo -> escalation immediata]
```

Principio chiave: riconoscere l’emozione prima, proporre una soluzione concreta, ed effettuare escalation solo se il cliente ribadisce la richiesta di un umano. Non si deve escalare alla prima espressione di insoddisfazione.

**Escalation per gap di policy:**

```
Cliente: "Il competitor X costa il 30% in meno — applicate uno sconto"
Policy: copre solo aggiustamenti prezzo sul proprio sito
Agente: [escalation — la policy non copre il price matching con competitor]
```

## 9.3 Protocolli Strutturati di Handoff

In caso di escalation, l’agente deve trasferire a un umano un riepilogo strutturato:

```json  
{
  "customer_id": "CUST-12345",
  "customer_name": "Ivan Petrov",
  "issue_summary": "Richiesta di rimborso per articolo danneggiato",
  "order_id": "ORD-67890",
  "root_cause": "Articolo arrivato danneggiato; foto allegate",
  "actions_taken": [
    "Verificato cliente via get_customer",
    "Confermato ordine via lookup_order",
    "Offerta sostituzione standard — cliente insiste per rimborso"
  ],
  "refund_amount": "$89.99",
  "recommended_action": "Approva rimborso completo",
  "escalation_reason": "Cliente ha richiesto esplicitamente un manager"
}
```

L’operatore umano non ha accesso all’intera conversazione: vede esclusivamente questo riepilogo. Per questo motivo deve essere completo e auto-contenuto.

## 9.4 Calibrazione della Confidenza e Supervisione Umana

Per sistemi di estrazione dati:

1. **Confidence score a livello di campo:** il modello assegna un punteggio di confidenza per ogni campo estratto  
2. **Calibrazione:** utilizzo di set di validazione etichettati per tarare le soglie  
3. **Routing:**
   - Alta confidenza + accuratezza stabile → processamento automatico  
   - Bassa confidenza o fonti ambigue → revisione umana  

**Campionamento random stratificato:**

- Anche per estrazioni ad alta confidenza, effettuare audit periodici su campioni
- Un’accuratezza media del 97% può nascondere errori del 40% su specifici tipi di documento
- Analizzare l’accuratezza per tipo di documento e per campo, non solo in aggregato

---

# Capitolo 10: Gestione degli errori nei sistemi multi-agent

## 10.1 Categorie di errore

| Categoria | Esempi | Retryable | Azione dell’agente |
| --- | --- | --- | --- |
| **Transiente** | Timeout, 503, errori di rete | Sì | Retry con exponential backoff |
| **Validazione** | Formato input non valido, campo obbligatorio mancante | No (correggere input) | Modificare la richiesta e ritentare |
| **Business** | Violazione policy, superamento soglia | No | Spiegare all’utente e proporre alternativa |
| **Permessi** | Accesso negato | No | Escalation |

## 10.2 Anti-pattern nella gestione errori

| Anti-pattern | Problema | Approccio corretto |
| --- | --- | --- |
| Stato generico “search unavailable” | Il coordinator non sa come recuperare | Restituire tipo errore, query, risultati parziali, alternative |
| Soppressione silenziosa (empty = successo) | Il coordinator interpreta assenza come successo | Distinguere chiaramente “nessun risultato” da “errore di ricerca” |
| Abort dell’intero workflow per un singolo errore | Perdita di risultati parziali | Continuare con risultati parziali e annotare i gap |
| Retry infiniti in un subagent | Latency e spreco risorse | Retry locale limitato (1–2 tentativi), poi propagazione al coordinator |

## 10.3 Errore strutturato in un subagent

```json  
{
  "status": "partial_failure",
  "failure_type": "timeout",
  "attempted_query": "AI impact on music industry 2024",
  "partial_results": [
    {"title": "AI Music Generation Report", "url": "...", "relevance": 0.8}
  ],
  "alternative_approaches": [
    "Provare una query più specifica: 'AI music composition tools'",
    "Usare una fonte dati alternativa"
  ],
  "coverage_impact": "Non coperto: impatto AI sulla produzione musicale"
}
```

Questo permette al coordinator di decidere in modo informato:

- Ritentare con una query modificata?
- Usare i risultati parziali?
- Delegare a un altro subagent?
- Continuare ignorando la sezione e annotando il gap?

## 10.4 Annotazioni di copertura nella sintesi finale

```markdown
## Report: Impatto dell’AI nelle industrie creative

### Arte visiva (COPERTURA COMPLETA)
[research results]

### Musica (COPERTURA PARZIALE — timeout del search agent)
[partial results]
⚠️ Nota: la copertura di questa sezione è limitata a causa di un timeout del search agent.

### Letteratura (COPERTURA COMPLETA)
[research results]
```

---

# Capitolo 11: Gestione del Contesto nei Sistemi in Produzione

## 11.1 Estrazione dei fatti in un blocco separato

Invece di affidarsi alla cronologia della conversazione (che degrada durante la summarization), è necessario estrarre i fatti chiave in un blocco strutturato:

```
=== FATTI DEL CASO (aggiornati ogni volta che emerge un nuovo fatto) ===
Customer ID: CUST-12345
Order ID: ORD-67890
Data ordine: 2025-01-15
Importo ordine: $89.99
Problema: Prodotto danneggiato alla consegna
Richiesta cliente: Rimborso completo
Stato: In attesa di approvazione manager
===
```

Questo blocco deve essere incluso in ogni prompt, indipendentemente dalla compressione della history.

## 11.2 Riduzione dei risultati dei tool (trimming)

Se `lookup_order` restituisce 40+ campi ma ne servono solo 5 per il task corrente:

```python
# Hook PostToolUse: mantenere solo i campi rilevanti
async def trim_order_fields(input_data, tool_use_id, context):
    result = json.loads(input_data["tool_response"])
    keep = ("order_id", "status", "total", "items", "return_eligible")
    trimmed = {k: result[k] for k in keep}
    return {"hookSpecificOutput": {"hookEventName": "PostToolUse",
                                   "updatedToolOutput": json.dumps(trimmed)}}

options = ClaudeAgentOptions(hooks={"PostToolUse": [
    HookMatcher(matcher="mcp__orders__lookup_order", hooks=[trim_order_fields])]})
```

Questo riduce il consumo di contesto e il rumore informativo.

## 11.3 Input con consapevolezza della posizione

Posizionare le informazioni critiche tenendo conto del fenomeno “lost-in-the-middle”:

```
[RISULTATI CHIAVE — in alto]
Trovate 3 vulnerabilità critiche...

[DETTAGLIO RISULTATI — parte centrale]
=== File auth.ts ===
...
=== File database.ts ===
...

[AZIONI RICHIESTE — in fondo]
Priorità: correggere le vulnerabilità in auth.ts prima del merge.
```

## 11.4 Scratchpad Files

In indagini lunghe, l’agente può scrivere i risultati chiave in un file scratchpad:

```
# investigation-scratchpad.md
## Risultati chiave
- PaymentProcessor in src/payments/processor.ts eredita da BaseProcessor
- refund() è chiamata da 3 punti: OrderController, AdminPanel, CronJob
- L’API esterna PaymentGateway ha un rate limit di 100 req/min
- Migration #47 ha introdotto refund_reason (NOT NULL) — 2024-12-01
```

Quando il contesto si degrada (o in una nuova sessione), l’agente può consultare lo scratchpad invece di rieseguire l’intero processo di discovery.

## 11.5 Delegazione a subagent per protezione del contesto

```
Main agent: "Analizza le dipendenze del modulo payments"
  -> Subagent (Explore): legge 15 file, traccia gli import
  -> Restituisce: "Payments dipende da AuthService, OrderModel e dall’API esterna PaymentGateway"

Main agent: mantiene una sola riga nel contesto invece di 15 file
```

**Separazione dei livelli di contesto:**
Nei sistemi multi-agent, ogni subagent opera con un budget di contesto limitato: riceve solo le informazioni necessarie al task. Il coordinator agisce come livello separato di contesto: aggrega gli output dei subagent, mantiene lo stato globale e distribuisce il contesto. Questo evita il “context leakage”, dove un agente consuma la context window con informazioni non rilevanti per gli altri.

**Budget di contesto vincolato per i subagent:**

- Inviare contesto minimo: task specifico + dati necessari
- Istruire il subagent a restituire risultati strutturati, non dump di dati grezzi
- Usare l’elenco `tools` nella `AgentDefinition` del subagent (o `disallowedTools`) per limitarne gli strumenti disponibili—meno strumenti significa meno distrazioni e minore consumo di contesto

## 11.6 Persistenza strutturata dello stato (recupero da crash)

Ogni agente esporta il proprio stato in una posizione definita:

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

Il coordinator carica un manifest in fase di ripresa:

```jsonc
// agent-state/manifest.json
{
  "web-search": "completed",
  "doc-analysis": "in_progress",
  "synthesis": "not_started"
}
```

---

# Capitolo 12: Preservare la Provenienza

## 12.1 Problema della perdita di attribuzione

Quando si sintetizzano risultati provenienti da fonti multiple, il legame tra “affermazione → fonte” può andare perso:

```
Sbagliato: "Il mercato della musica AI è stimato a 3,2 miliardi di dollari." (Nessuna fonte, nessun anno.)

Corretto:
{
  "claim": "Il mercato della musica AI è stimato a 3,2 miliardi di dollari.",
  "source_url": "https://example.com/report",
  "source_name": "Global AI Music Report 2024",
  "publication_date": "2024-06-15",
  "confidence": 0.9
}
```

## 12.2 Gestione di dati in conflitto

Quando due fonti forniscono valori diversi:

```json
{
  "claim": "Quota di musica generata da AI sulle piattaforme di streaming",
  "values": [
    {
      "value": "12%",
      "source": "Spotify Annual Report 2024",
      "date": "2024-03",
      "methodology": "Classificazione automatica"
    },
    {
      "value": "8%",
      "source": "Music Industry Association Survey",
      "date": "2024-07",
      "methodology": "Survey su 500 etichette discografiche"
    }
  ],
  "conflict_detected": true,
  "possible_explanation": "Differenze di metodologia e periodo temporale"
}
```

Non scegliere arbitrariamente un singolo valore. Conservare entrambe le misurazioni con attribuzione e lasc

## 12.3 Includere le date per una corretta interpretazione

Senza le date, differenze temporali possono essere interpretate erroneamente come contraddizioni:

```
Sbagliato: "La fonte A dice 10%, la fonte B dice 15%. Contraddizione."
Corretto: "La fonte A (2023) indica 10%, la fonte B (2024) indica 15%. Probabile crescita del +5% in un anno."
```

## 12.4 Rendering in base al tipo di contenuto

Non forzare tutto in un unico formato:

- Dati finanziari → tabelle  
- Notizie e analisi → testo discorsivo  
- Risultati tecnici → liste strutturate  
- Serie temporali → ordinamento cronologico  

---

# Capitolo 13: Tool integrati di Claude Code

## 13.1 Riferimento per la selezione dei tool

| Task | Tool | Esempio |
| --- | --- | --- |
| Trovare file per nome/pattern | **Glob** | `**/*.test.tsx`, `src/components/**/*.ts` |
| Cercare dentro i file | **Grep** | Nome funzione, messaggio di errore, import |
| Leggere un file completo | **Read** | Caricare un file per analisi |
| Creare un nuovo file | **Write** | Generazione file da zero |
| Modificare un file esistente in modo preciso | **Edit** | Sostituzione di uno snippet tramite match univoco |
| Eseguire un comando shell | **Bash** | git, npm, test, build |

## 13.2 Strategia di investigazione incrementale

Non leggere tutti i file insieme. Costruire la comprensione in modo progressivo:

```
1. Grep: trovare i punti di ingresso (definizioni di funzione, export)
2. Read: leggere i file individuati
3. Grep: trovare gli utilizzi (import, chiamate)
4. Read: leggere i file consumer
5. Ripetere fino ad avere un quadro completo
```

## 13.3 Fallback: Read + Write invece di Edit

Quando `Edit` fallisce per match non univoco:

1. Read — caricare l’intero contenuto del file  
2. Modificare il contenuto in modo programmatico  
3. Write — riscrivere la versione aggiornata  

---

# PARTE II: NOTE PER DOMINIO D’ESAME

---

# Dominio 1: Architettura degli agenti e orchestrazione (27%)

## 1.1 Progettazione di agentic loop per l’esecuzione autonoma dei task

### Conoscenze chiave

- Ciclo di vita dell’agent loop: inviare una richiesta a Claude, verificare `stop_reason` (`"tool_use"` vs `"end_turn"`), eseguire i tool, reinserire i risultati per l’iterazione successiva
- I risultati dei tool vengono aggiunti alla history della conversazione, consentendo al modello di decidere l’azione successiva
- Decisione guidata dal modello (Claude seleziona il prossimo tool) vs logiche deterministiche hard-coded

### Competenze chiave

- Controllo del flusso: continuare il loop quando `stop_reason = "tool_use"` e terminare su `"end_turn"`
- Aggiunta dei risultati dei tool al contesto tra un’iterazione e la successiva
- Anti-pattern da evitare: parsing del testo dell’assistant per determinare la fine, uso di limiti arbitrari di iterazioni come meccanismo primario di stop

## 1.2 Orchestrazione di sistemi multi-agent (Coordinator–Subagent)

### Conoscenze chiave

- Architettura hub-and-spoke: il coordinator gestisce tutta la comunicazione tra agenti, l’error handling e il routing
- I subagent operano con contesto isolato: non ereditano automaticamente la history del coordinator
- Responsabilità del coordinator: decomposizione del task, delega, aggregazione dei risultati, selezione dinamica dei subagent
- Rischio di decomposizione eccessivamente frammentata da parte del coordinator

### Competenze chiave

- Suddividere la copertura di ricerca tra subagent per minimizzare duplicazioni
- Implementare loop di raffinamento iterativo (il coordinator valuta la sintesi e rialloca i task)
- Instradare tutta la comunicazione attraverso il coordinator per garantire osservabilità

## 1.3 Configurazione delle chiamate ai subagent, context passing e spawning

### Conoscenze chiave

- Il tool `Task` permette di spawnare subagent; `allowedTools` del coordinator deve includere `"Task"` (`"Agent"` nell’attuale Claude Code e nell’Agent SDK)
- Il contesto del subagent deve essere passato esplicitamente nel prompt; non esiste inheritance automatica
- Configurazione `AgentDefinition`: descrizioni, system prompt, vincoli sui tool
- Gestione sessioni tramite `fork_session` per esplorare alternative

### Competenze chiave

- Includere output completi di agent precedenti nel prompt del subagent
- Usare formati strutturati per separare dati e metadata nel context passing
- Avviare subagent in parallelo tramite più chiamate `Task` in una singola iterazione del coordinator
- Scrivere prompt del coordinator orientati a obiettivi e criteri di qualità, non a istruzioni passo-passo

## 1.4 Implementazione di workflow multi-step con enforcement e pattern di handoff

### Conoscenze chiave

- Differenza tra **enforcement programmatico** (hooks, precondizioni) e guida tramite prompt per l’ordinamento di un workflow
- Quando sono necessarie garanzie deterministiche (es. verifica identità prima di operazioni finanziarie), i prompt non sono sufficienti
- Protocolli strutturati di handoff durante l’escalation (customer ID, motivo, azione raccomandata)

### Competenze chiave

- Precondizioni programmatiche che bloccano le chiamate downstream finché gli step precedenti non sono completati (es. bloccare `process_refund` finché `get_customer` non restituisce un ID verificato)
- Scomposizione di richieste multi-aspetto del cliente in elementi separati
- Produzione di summary strutturati durante l’escalation verso un operatore umano

## 1.5 Hook dell’Agent SDK per intercettazione chiamate tool e normalizzazione dati

### Conoscenze chiave

- Pattern di hook (es. `PostToolUse`) per intercettare i risultati dei tool prima che vengano consumati dal modello
- Hook che intercettano chiamate in uscita per imporre regole di compliance (es. blocco rimborsi sopra una soglia)
- Gli hook forniscono **garanzie deterministiche**, mentre le istruzioni nei prompt forniscono **compliance probabilistica**

### Competenze chiave

- `PostToolUse` hook per normalizzare formati dati (timestamp Unix, ISO 8601, codici numerici di stato)
- Hook di intercettazione per bloccare azioni non conformi alle policy e reindirizzare verso escalation
- Uso degli hook al posto dei prompt quando le regole di business richiedono enforcement garantito

## 1.6 Strategie di decomposizione dei task per workflow complessi

### Conoscenze chiave

- **Pipeline fisse** (prompt chaining) vs **decomposizione dinamica adattiva** basata su risultati intermedi
- Prompt chaining: sequenze deterministiche (analisi file per file, poi fase di integrazione)
- Piani di investigazione adattivi che generano sotto-task in base ai risultati emersi

### Competenze chiave

- Usare prompt chaining per review multi-aspetto prevedibili; usare decomposizione dinamica per investigazioni aperte
- Suddividere code review ampie in analisi per file + passaggio finale di integrazione cross-file
- Decomporre task esplorativi: prima mappare la struttura, poi costruire un piano prioritizzato

## 1.7 Stato di sessione, resume e fork

### Conoscenze chiave

- `--resume <session-name>` per continuare sessioni nominate
- `fork_session` per creare branch indipendenti di investigazione a partire da un contesto condiviso
- Importanza di informare l’agente quando i file sono cambiati durante il resume di una sessione
- Una nuova sessione con un riepilogo strutturato può essere più affidabile rispetto al ripristino di una sessione con risultati obsoleti

### Competenze chiave

- Usare `--resume` per continuare sessioni di investigazione nominate
- Usare `fork_session` per confrontare approcci in parallelo
- Scegliere tra resume (contesto ancora valido) e nuova sessione (risultati obsoleti o degradati)

---

# Dominio 2: Progettazione degli Strumenti e Integrazione MCP (18%)

## 2.1 Progettare Interfacce di Strumenti con Descrizioni Chiare

### Conoscenze chiave

- Le descrizioni degli strumenti sono il **meccanismo principale** che un LLM utilizza per selezionare gli strumenti; descrizioni minimali portano a una selezione poco affidabile.
- L'importanza di includere formati di input, esempi di query, casi limite ed eventuali limiti di applicabilità.
- Descrizioni ambigue o sovrapposte causano instradamenti errati.
- La formulazione del prompt di sistema può creare associazioni indesiderate con determinati strumenti.

### Competenze chiave

- Scrivere descrizioni che distinguano chiaramente ogni strumento da alternative simili.
- Rinominare gli strumenti per eliminare sovrapposizioni funzionali (ad esempio, `analyze_content` → `extract_web_results`).
- Suddividere strumenti generici in strumenti specializzati con contratti di input/output ben definiti.

## 2.2 Implementare Risposte di Errore Strutturate per gli Strumenti MCP

### Conoscenze chiave

- Il flag `isError` nelle risposte degli strumenti MCP.
- La differenza tra **errori transitori** (timeout), **errori di validazione** (input non valido), **errori di business** (violazioni delle policy) ed **errori di accesso/autorizzazione**.
- Errori generici ("Operazione non riuscita") impediscono di prendere decisioni corrette sul recupero dell'errore.
- La differenza tra errori recuperabili tramite nuovo tentativo (retryable) e non recuperabili.

### Competenze chiave

- Restituire metadati strutturati come `errorCategory` (transient/validation/permission), `isRetryable` e un messaggio leggibile dall'utente.
- Utilizzare `retryable: false` per violazioni delle regole di business, accompagnandolo con spiegazioni chiare rivolte all'utente.
- Gestire il recupero locale all'interno dei sottoagenti in caso di errori transitori; propagare solo gli errori che non possono essere risolti autonomamente.
- Distinguere i problemi di accesso (che influenzano la decisione di effettuare un nuovo tentativo) dai risultati validamente vuoti (nessuna corrispondenza trovata).

## 2.3 Assegnare gli Strumenti agli Agenti e Configurare `tool_choice`

### Conoscenze chiave

- Un numero eccessivo di strumenti per agente (ad esempio 18 invece di 4–5) **riduce** l'affidabilità della selezione degli strumenti.
- Gli agenti che dispongono di strumenti al di fuori della propria specializzazione tendono a utilizzarli in modo improprio.
- Accesso limitato agli strumenti (scoped tool access): solo strumenti pertinenti al ruolo, più un insieme ristretto di utility condivise tra ruoli.
- `tool_choice`: `"auto"`, `"any"` e selezione forzata di uno strumento (`{"type": "tool", "name": "..."}`).

### Competenze chiave

- Limitare il set di strumenti di ogni sottoagente a quelli rilevanti per il suo ruolo.
- Sostituire strumenti generici con alternative più vincolate (ad esempio, `fetch_url` → `load_document`).
- Utilizzare `tool_choice: "any"` per garantire una chiamata a uno strumento invece di ottenere una risposta testuale.
- Forzare l'uso di uno strumento specifico per garantire un determinato ordine di esecuzione.

## 2.4 Integrare Server MCP in Claude Code e nei Flussi di Lavoro degli Agenti

### Conoscenze chiave

- Ambito dei server MCP: progetto (`.mcp.json`) per i team, utente (`~/.claude.json`) per esperimenti personali.
- Sostituzione delle variabili d'ambiente in `.mcp.json` (ad esempio `${GITHUB_TOKEN}`) per la gestione dei segreti e delle credenziali.
- Gli strumenti provenienti da tutti i server MCP connessi vengono rilevati al momento della connessione e sono disponibili simultaneamente.
- Le risorse MCP come "cataloghi di contenuti" (riepiloghi di attività, schemi di database) riducono la necessità di chiamate esplorative agli strumenti.

### Competenze chiave

- Configurare server MCP condivisi nel file `.mcp.json` del progetto utilizzando token basati su variabili d'ambiente.
- Mantenere i server personali o sperimentali nel file `~/.claude.json`.
- Preferire server MCP della community rispetto a server personalizzati per le integrazioni standard.

## 2.5 Selezionare e Utilizzare gli Strumenti Integrati (Read, Write, Edit, Bash, Grep, Glob)

### Conoscenze chiave

- **Grep**: ricerca all'interno del contenuto dei file (nomi di funzioni, messaggi di errore, importazioni).
- **Glob**: ricerca di file tramite pattern di nomi o estensioni.
- **Read/Write**: operazioni sull'intero file; **Edit**: modifiche mirate tramite corrispondenze di testo univoche.
- Se Edit fallisce a causa di corrispondenze non univoche, utilizzare Read + Write come alternativa.

### Competenze chiave

- Utilizzare Grep per la ricerca nei contenuti e Glob per individuare file tramite pattern.
- Costruire la comprensione del codice in modo incrementale: usare prima Grep per individuare i punti di ingresso, poi Read per seguire il flusso di esecuzione.
- Tracciare l'utilizzo delle funzioni attraverso moduli wrapper.

---

# Dominio 3: Configurazione di Claude Code e Flussi di Lavoro (20%)

## 3.1 Configurare CLAUDE.md con Gerarchia, Ambito e Organizzazione Modulare

### Conoscenze chiave

- Gerarchia di CLAUDE.md: livello utente (`~/.claude/CLAUDE.md`), livello progetto (`.claude/CLAUDE.md` oppure `CLAUDE.md` nella root del progetto) e livello directory (file `CLAUDE.md` nelle sottodirectory).
- Le impostazioni a livello utente si applicano soltanto a un singolo utente e non vengono condivise tramite il sistema di controllo versione (VCS).
- Sintassi `@path` per fare riferimento a file esterni (ad esempio `@./standards/coding-style.md`) e modularizzare il contenuto di CLAUDE.md.
- La directory `.claude/rules/` per organizzare regole specifiche per argomento invece di utilizzare un unico CLAUDE.md monolitico.
- Le regole dei permessi nei file di impostazioni (`permissions.allow` / `ask` / `deny`, valutate deny → ask → allow) e gli hook di Claude Code (`PreToolUse`, `PostToolUse`) impongono ciò che CLAUDE.md può soltanto chiedere.

### Competenze chiave

- Diagnosticare problemi di gerarchia (ad esempio, un nuovo membro del team non riceve determinate istruzioni perché sono definite a livello utente anziché a livello progetto).
- Utilizzare `@path` (ad esempio `@./standards/testing.md`) per includere selettivamente gli standard appropriati nel file CLAUDE.md di ciascun pacchetto.
- Suddividere un CLAUDE.md di grandi dimensioni in più file all'interno di `.claude/rules/` (ad esempio `testing.md`, `api-conventions.md`, `deployment.md`).
- Scegliere tra CLAUDE.md (una preferenza), una regola dei permessi (un divieto) e un hook (un'azione da eseguire ogni volta).

## 3.2 Creare e Configurare Comandi Slash Personalizzati e Skill

### Conoscenze chiave

- **Comandi di progetto** nella directory `.claude/commands/` (condivisi tramite VCS) rispetto ai **comandi utente** in `~/.claude/commands/`.
- Skill archiviate in `.claude/skills/` con frontmatter in `SKILL.md`: `context: fork`, `allowed-tools`, `argument-hint`.
- `context: fork` esegue la skill in un contesto isolato di sottoagente, evitando che influenzi o "inquini" la sessione principale.
- Varianti personali delle skill possono essere conservate in `~/.claude/skills/` con nomi differenti.

### Competenze chiave

- Salvare i comandi slash di progetto nella directory `.claude/commands/` affinché siano disponibili a tutto il team.
- Utilizzare `context: fork` per isolare skill che producono output molto verboso.
- Utilizzare `allowed-tools` per limitare gli strumenti che una skill può utilizzare.
- Utilizzare `argument-hint` per richiedere agli sviluppatori i parametri necessari.

## 3.3 Utilizzare Regole Specifiche per Percorso per il Caricamento Condizionale delle Convenzioni

### Conoscenze chiave

- I file presenti in `.claude/rules/` possono includere un frontmatter YAML con il campo `paths` per attivare regole in base a pattern glob.
- Le regole limitate a specifici percorsi vengono caricate **solo** quando si modificano file corrispondenti, riducendo il consumo di contesto e token.
- Le regole basate su pattern glob possono essere preferibili rispetto a CLAUDE.md a livello di directory quando le convenzioni si applicano a molte directory diverse (ad esempio ai test).

### Competenze chiave

- Creare file in `.claude/rules/` con `paths: ["terraform/**/*"]` per caricare le regole solo quando si lavora su file corrispondenti.
- Utilizzare pattern glob (ad esempio `**/*.test.tsx`) per applicare convenzioni in base al tipo di file indipendentemente dalla loro posizione.
- Preferire regole specifiche per percorso rispetto a CLAUDE.md a livello di directory quando le convenzioni si estendono a tutto il codebase.

## 3.4 Decidere Quando Utilizzare la Modalità di Pianificazione rispetto all'Esecuzione Diretta

### Conoscenze chiave

- **Modalità di pianificazione (Planning mode)**: adatta a compiti complessi che comportano modifiche estese, più approcci possibili e decisioni architetturali.
- **Esecuzione diretta (Direct execution)**: adatta a modifiche semplici e ben comprese (ad esempio l'aggiunta di una singola validazione).
- La modalità di pianificazione consente di esplorare in sicurezza il codebase prima di apportare modifiche.
- Il sottoagente Explore isola l'output dettagliato dell'attività di esplorazione.

### Competenze chiave

- Utilizzare la modalità di pianificazione per attività con implicazioni architetturali (microservizi, migrazioni che coinvolgono oltre 45 file).
- Utilizzare l'esecuzione diretta per correzioni supportate da uno stack trace chiaro e che coinvolgono un solo file.
- Utilizzare il sottoagente Explore per evitare l'esaurimento della finestra di contesto nelle attività suddivise in più fasi.
- Combinare i due approcci: pianificare la fase di analisi ed esplorazione, quindi eseguire l'implementazione.

## 3.5 Perfezionamento Iterativo per il Miglioramento Progressivo

### Conoscenze chiave

- Esempi concreti di input e output rappresentano il modo più efficace per comunicare le aspettative.
- **Iterazione guidata dai test (Test-driven iteration)**: scrivere prima i test e poi iterare in base agli errori e ai fallimenti riscontrati.
- Il modello dell'“intervista” (interview pattern): Claude pone domande per far emergere considerazioni progettuali non immediatamente evidenti.
- Quando presentare tutti i problemi in un unico messaggio (se interdipendenti) rispetto a presentarli in modo sequenziale (se indipendenti).

### Competenze chiave

- Fornire 2–3 esempi concreti di input/output per chiarire i requisiti di una trasformazione.
- Costruire set di test che includano comportamento atteso, casi limite e requisiti prestazionali prima dell'implementazione.
- Utilizzare il modello dell'intervista per far emergere aspetti progettuali rilevanti (invalidazione della cache, modalità di errore, ecc.).
- Fornire casi di test concreti con input di esempio e output attesi per i casi limite.

## 3.6 Integrare Claude Code nelle Pipeline CI/CD

### Conoscenze chiave

- Il flag `-p` (oppure `--print`) per l'esecuzione in modalità non interattiva all'interno di pipeline automatizzate.
- `--output-format json` e `--json-schema` per ottenere output strutturati nei processi CI.
- CLAUDE.md fornisce il contesto del progetto (standard di testing, criteri di revisione) alle esecuzioni di Claude Code avviate dalla CI.
- **Isolamento del contesto di sessione**: la stessa sessione che ha generato il codice è generalmente meno efficace nel revisionarlo rispetto a un'istanza indipendente.
- `--max-turns` e `--max-budget-usd` limitano le esecuzioni non presidiate; `--system-prompt` sostituisce il prompt predefinito, `--append-system-prompt` lo integra.
- `REVIEW.md`: istruzioni del repository riservate alla code review, lette dal branch di base.

### Competenze chiave

- Eseguire Claude Code in CI utilizzando `-p` per evitare blocchi dovuti alla richiesta di input interattivi.
- Utilizzare `--output-format json` insieme a `--json-schema` per produrre risultati strutturati (ad esempio commenti inline nelle pull request).
- Includere i risultati delle revisioni precedenti quando si riesegue l'analisi dopo nuovi commit (segnalando solo i problemi nuovi o non ancora risolti).
- Documentare in CLAUDE.md gli standard di testing e i fixture disponibili per migliorare la qualità della generazione dei test.
- Includere nel contesto i file di test esistenti quando si generano nuovi test, per evitare duplicazioni e mantenere uno stile coerente.
- Limitare le esecuzioni in CI con `--max-turns` e `--max-budget-usd`.
- Mettere le regole riservate alla review in `REVIEW.md` e lasciare le convenzioni generali in CLAUDE.md.

---

# Dominio 4: Prompt Engineering e Output Strutturato (20%)

## 4.1 Progettare Prompt con Criteri Espliciti per Migliorare l'Accuratezza

### Conoscenze chiave

- I criteri espliciti sono più efficaci delle istruzioni vaghe (ad esempio, “segnala i commenti solo quando contraddicono il codice” invece di “verifica l'accuratezza dei commenti”).
- Indicazioni generiche come “sii più conservativo” funzionano peggio rispetto a criteri concreti e categorizzati.
- L'effetto dei falsi positivi sulla fiducia degli sviluppatori: tassi elevati di falsi positivi in alcune categorie compromettono la fiducia anche nelle categorie in cui le segnalazioni sono accurate.

### Competenze chiave

- Definire criteri di revisione chiari: cosa segnalare (bug, vulnerabilità di sicurezza) e cosa ignorare (piccoli problemi di stile).
- Disattivare temporaneamente le categorie che presentano un alto tasso di falsi positivi.
- Definire criteri di gravità espliciti corredati da esempi di codice per ciascun livello.

## 4.2 Utilizzare il Few-shot Prompting per Migliorare la Coerenza dell'Output

### Conoscenze chiave

- Gli esempi few-shot rappresentano il metodo più efficace per ottenere output coerenti, formattati correttamente e immediatamente utilizzabili.
- Il few-shot può mostrare come gestire casi ambigui (selezione degli strumenti, lacune nella copertura dei test).
- Il few-shot aiuta il modello a generalizzare nuovi schemi invece di limitarsi a ripetere comportamenti predefiniti.
- Il few-shot può ridurre le allucinazioni nei compiti di estrazione delle informazioni.

### Competenze chiave

- Fornire da 2 a 4 esempi mirati per scenari ambigui, includendo anche la motivazione delle scelte effettuate.
- Includere esempi few-shot che mostrino chiaramente il formato dell'output (posizione, problema, gravità, correzione suggerita).
- Fornire esempi che distinguano pattern di codice accettabili da problemi reali.
- Fornire esempi di estrazione corretta da documenti con strutture differenti.

## 4.3 Applicare Output Strutturati con `tool_use` e Schemi JSON

### Conoscenze chiave

- L'utilizzo di `tool_use` con schemi JSON è il metodo più affidabile per garantire output conformi allo schema ed eliminare errori di sintassi JSON.
- Con `tool_choice: "auto"` il modello può restituire testo libero; con `"any"` deve necessariamente chiamare uno strumento; la selezione forzata impone l'uso di uno strumento specifico.
- Schemi JSON rigorosi eliminano gli errori sintattici, ma non quelli semantici (totali incoerenti, valori inseriti nel campo sbagliato).
- Progettazione degli schemi: campi obbligatori e facoltativi; enum con valori come `"other"` accompagnati da un campo descrittivo per garantire l'estensibilità.

### Competenze chiave

- Definire strumenti di estrazione basati su schemi JSON e analizzare i dati restituiti dai risultati di `tool_use`.
- Utilizzare `tool_choice: "any"` per garantire un output strutturato quando sono disponibili più schemi.
- Forzare la chiamata di uno strumento specifico: `tool_choice: {"type": "tool", "name": "extract_metadata"}`.
- Rendere i campi facoltativi o nullable quando la fonte potrebbe non contenere l'informazione, evitando di inventare dati mancanti.
- Utilizzare valori enum come `"unclear"` e `"other"` accompagnati da campi descrittivi per una categorizzazione estendibile.

## 4.4 Implementare Validazione, Retry e Cicli di Feedback per Migliorare la Qualità dell'Estrazione

### Conoscenze chiave

- Retry con feedback sugli errori (retry-with-error-feedback): includere nel prompt di retry errori di validazione concreti per guidare la correzione.
- I tentativi ripetuti sono inefficaci quando l'informazione richiesta semplicemente non è presente nella fonte.
- Progettazione dei cicli di feedback: tracciare il pattern che ha generato una segnalazione (`detected_pattern`).
- Errori semantici (totali non coerenti) rispetto a errori sintattici (già gestiti tramite `tool_use`).

### Competenze chiave

- Creare prompt di follow-up che includano il documento originale, un'estrazione errata e specifici errori di validazione.
- Riconoscere quando un nuovo tentativo sarà inefficace (ad esempio quando le informazioni richieste sono disponibili solo in un documento esterno).
- Includere campi `detected_pattern` nelle segnalazioni per analizzare i falsi positivi.
- Progettare meccanismi di autocorrezione estraendo sia `calculated_total` sia `stated_total` per individuare eventuali discrepanze.

## 4.5 Progettare Strategie Efficienti di Elaborazione Batch

### Conoscenze chiave

- API Message Batches: riduzione dei costi del 50%, finestra di elaborazione fino a 24 ore e assenza di garanzie SLA sulla latenza.
- L'elaborazione batch è adatta a attività non bloccanti (report notturni, audit) e non è adatta a attività bloccanti (controlli pre-merge).
- L'API Batch non supporta chiamate a strumenti multi-turn all'interno della stessa richiesta.
- I campi `custom_id` consentono di correlare richieste e risposte all'interno dei batch.

### Competenze chiave

- Utilizzare l'API sincrona per controlli bloccanti e l'API Batch per carichi di lavoro notturni o settimanali.
- Pianificare la frequenza di invio dei batch in base ai requisiti SLA (ad esempio finestre di 4 ore per garantire una copertura operativa di 30 ore con un tempo di elaborazione massimo di 24 ore).
- Gestire i fallimenti reinviando soltanto i documenti che hanno generato errori (identificati tramite `custom_id`).
- Perfezionare i prompt utilizzando un campione rappresentativo prima di avviare elaborazioni su larga scala.

## 4.6 Progettare Architetture di Revisione Multi-Istanza e Multi-Passaggio

### Conoscenze chiave

- Limiti dell'autorevisione (self-review): il modello mantiene il proprio contesto di ragionamento ed è meno incline a mettere in discussione le proprie decisioni.
- Le istanze di revisione indipendenti (prive del contesto di generazione) sono più efficaci nell'individuare problemi sottili.
- Revisione multi-passaggio (multi-pass review): analisi locale per singolo file seguita da una fase di integrazione tra file per evitare la dispersione dell'attenzione.

### Competenze chiave

- Utilizzare una seconda istanza indipendente di Claude per revisionare le modifiche senza il contesto della generazione originale.
- Suddividere le revisioni che coinvolgono più file in passaggi per singolo file, seguiti da passaggi di integrazione per analizzare i flussi di dati tra file.
- Utilizzare passaggi di verifica con autovalutazione del livello di confidenza per instradare le revisioni in modo calibrato e coerente.

---

# Dominio 5: Gestione del Contesto e Affidabilità (15%)

## 5.1 Gestire il Contesto della Conversazione per Preservare le Informazioni Critiche

### Conoscenze chiave

- Rischi della sintesi progressiva (progressive summarization): valori numerici, percentuali e date tendono a essere condensati in riepiloghi vaghi.
- Effetto "lost-in-the-middle": i modelli elaborano in modo affidabile l'inizio e la fine di input molto lunghi, ma possono trascurare informazioni presenti nella parte centrale.
- Gli output degli strumenti possono accumularsi nel contesto in modo sproporzionato rispetto alla loro rilevanza (ad esempio oltre 40 campi quando ne servono solo 5).
- L'importanza di inviare l'intera cronologia della conversazione nelle richieste API successive.
- Finestre scorrevoli sulla cronologia della conversazione e sui risultati recuperati: mantenere integri i turni più recenti, riassumere o scartare quelli più vecchi.
- Anche le definizioni degli strumenti occupano contesto: nome, descrizione e schema di ogni strumento vengono inviati a ogni richiesta.

### Competenze chiave

- Estrarre i fatti transazionali in un blocco persistente di "case facts" separato dalla cronologia sintetizzata.
- Ridurre gli output verbosi degli strumenti mantenendo solo i campi rilevanti.
- Posizionare le informazioni chiave all'inizio dei dati aggregati utilizzando intestazioni di sezione esplicite.
- Richiedere ai sottoagenti di includere metadati (date, fonti) negli output strutturati.
- Dare a un agente solo gli strumenti necessari al suo compito, per risparmiare contesto e migliorare la scelta degli strumenti.

## 5.2 Progettare Modelli di Escalation Efficaci e Risolvere le Ambiguità

### Conoscenze chiave

- Trigger appropriati per l'escalation: richiesta esplicita di un operatore umano, lacune o eccezioni nelle policy, impossibilità di progredire nella risoluzione del problema.
- Escalation immediata (richiesta esplicita di un umano) rispetto a tentativi di risoluzione autonoma (quando rientrano nell'ambito dell'agente).
- L'analisi del sentiment e le autovalutazioni del livello di confidenza del modello sono indicatori poco affidabili della complessità di un caso.
- In presenza di più corrispondenze possibili per un cliente, è necessario richiedere identificatori aggiuntivi anziché affidarsi a supposizioni euristiche.

### Competenze chiave

- Definire criteri di escalation espliciti nel prompt di sistema, corredati da esempi few-shot.
- Eseguire immediatamente le richieste esplicite di assistenza umana senza effettuare ulteriori indagini.
- Attivare l'escalation quando la policy è ambigua o non fornisce indicazioni per una richiesta specifica.
- Richiedere identificatori aggiuntivi quando i risultati degli strumenti contengono più corrispondenze.

## 5.3 Implementare Strategie di Propagazione degli Errori nei Sistemi Multiagente

### Conoscenze chiave

- Un contesto di errore strutturato (tipo di errore, query eseguita, risultati parziali, alternative possibili) consente al coordinatore di adottare strategie di recupero più intelligenti.
- È importante distinguere i problemi di accesso (ad esempio timeout che richiedono una decisione sul retry) dai risultati validamente vuoti (nessuna corrispondenza trovata).
- Stati di errore generici ("ricerca non disponibile") nascondono informazioni preziose al coordinatore.
- Sopprimere silenziosamente gli errori o interrompere l'intero workflow a causa di un singolo fallimento sono entrambi anti-pattern.

### Competenze chiave

- Restituire un contesto di errore strutturato che includa: tipo di errore, operazione tentata, risultati parziali e possibili alternative.
- Distinguere chiaramente i problemi di accesso dai risultati validamente vuoti.
- Effettuare il recupero locale nei sottoagenti per errori transitori; propagare soltanto gli errori non recuperabili insieme agli eventuali risultati parziali.
- Annotare il livello di copertura nella sintesi finale, indicando cosa è supportato da evidenze solide e dove permangono lacune informative.

## 5.4 Gestire il Contesto in Modo Efficiente Durante l'Analisi di Codebase di Grandi Dimensioni

### Conoscenze chiave

- Degrado del contesto nelle sessioni lunghe: il modello inizia a produrre risposte meno stabili e a fare riferimento a "pattern tipici" invece che a classi o componenti specifici.
- I file scratchpad consentono di preservare le scoperte e le informazioni chiave oltre i limiti del contesto disponibile.
- La delega ai sottoagenti permette di isolare l'output dettagliato delle attività di esplorazione.
- La persistenza strutturata dello stato consente il recupero del lavoro in caso di interruzioni o crash.

### Competenze chiave

- Creare sottoagenti dedicati a domande specifiche mantenendo il coordinamento generale nell'agente principale.
- Utilizzare file scratchpad per memorizzare le scoperte principali e farvi riferimento successivamente.
- Riassumere le informazioni chiave prima di avviare sottoagenti per le fasi successive dell'analisi.
- Utilizzare `/compact` per ridurre il consumo di contesto durante indagini prolungate.

## 5.5 Progettare Workflow con Supervisione Umana e Calibrazione della Confidenza

### Conoscenze chiave

- Le metriche aggregate (ad esempio il 97% di accuratezza complessiva) possono nascondere prestazioni scarse su specifici tipi di documenti o campi.
- Il campionamento casuale stratificato (stratified random sampling) consente di misurare i tassi di errore anche nelle estrazioni ad alta confidenza.
- Calibrazione della confidenza a livello di campo tramite set di validazione etichettati.
- Prima di automatizzare un processo, è necessario validarne l'accuratezza per tipologia di documento e segmento di dati.

### Competenze chiave

- Implementare il campionamento casuale stratificato per individuare nuovi pattern di errore.
- Analizzare l'accuratezza per tipologia di documento e per campo, verificando che le prestazioni rimangano stabili.
- Generare punteggi di confidenza a livello di singolo campo e calibrare le soglie di revisione utilizzando dati etichettati.
- Instradare verso revisione umana le estrazioni a bassa confidenza o provenienti da fonti ambigue.

## 5.6 Preservare la Provenienza delle Informazioni e Gestire l'Incertezza nella Sintesi da Più Fonti

### Conoscenze chiave

- L'attribuzione delle informazioni viene persa durante la sintesi se non vengono mantenute le associazioni "affermazione → fonte".
- Le associazioni strutturate tra affermazioni e fonti devono essere preservate durante l'aggregazione.
- In presenza di statistiche contrastanti, è necessario annotare il conflitto con le relative attribuzioni invece di scegliere arbitrariamente un valore.
- Includere le date di pubblicazione o raccolta dei dati evita di interpretare erroneamente differenze temporali come contraddizioni.

### Competenze chiave

- Richiedere ai sottoagenti di produrre associazioni "affermazione → fonte" (URL, nome del documento, citazioni).
- Strutturare i report separando chiaramente i risultati consolidati da quelli controversi o contestati.
- Conservare valori contrastanti con annotazioni esplicative e inoltrarli al coordinatore per la riconciliazione.
- Includere le date di pubblicazione per consentire una corretta interpretazione temporale delle informazioni.
- Presentare i contenuti in base alla loro tipologia: dati finanziari in tabelle, notizie in forma discorsiva, risultati tecnici come elenchi strutturati.

---

# Esercizi Pratici

## Esercizio 1: Agente Multi-strumento con Logica di Escalation

**Obiettivo:** Progettare un ciclo agente con integrazione degli strumenti, gestione strutturata degli errori ed escalation.

**Passaggi:**

1. Definire 3–4 strumenti MCP con descrizioni dettagliate (includere due strumenti simili per testare la selezione degli strumenti).
2. Implementare un ciclo agente che controlli `stop_reason` (`"tool_use"` / `"end_turn"`).
3. Aggiungere risposte di errore strutturate: `errorCategory`, `isRetryable`, descrizione.
4. Implementare un hook intercettore che blocchi le operazioni sopra una certa soglia e le instradi verso l'escalation.
5. Testare con richieste multi-aspetto.

**Domini:** 1 (Architettura degli agenti), 2 (Strumenti e MCP), 5 (Contesto e affidabilità)

---

## Esercizio 2: Configurare Claude Code per lo Sviluppo in Team

**Obiettivo:** Configurare CLAUDE.md, comandi personalizzati, regole specifiche per percorso e server MCP.

**Passaggi:**

1. Creare un CLAUDE.md a livello progetto con standard universali.
2. Creare file in `.claude/rules/` con frontmatter YAML per diverse aree del codice (`paths: ["src/api/**/*"]`, `paths: ["**/*.test.*"]`).
3. Creare una skill di progetto in `.claude/skills/` con `context: fork` e `allowed-tools`.
4. Configurare un server MCP in `.mcp.json` usando variabili d'ambiente e un override personale in `~/.claude.json`.
5. Testare la modalità di pianificazione rispetto all'esecuzione diretta su attività di diversa complessità.

**Domini:** 3 (Configurazione di Claude Code), 2 (Strumenti e MCP)

---

## Esercizio 3: Pipeline di Estrazione di Dati Strutturati

**Obiettivo:** Schemi JSON, `tool_use` per output strutturato, cicli di validazione/retry, elaborazione batch.

**Passaggi:**

1. Definire uno strumento di estrazione con schema JSON (campi obbligatori/facoltativi, enum con `"other"`, campi nullable).
2. Costruire un ciclo di validazione: in caso di errore, riprovare includendo il documento, l'estrazione errata e lo specifico errore di validazione.
3. Aggiungere esempi few-shot per documenti con strutture diverse.
4. Utilizzare l'elaborazione batch tramite API Message Batches: 100 documenti, gestendo i fallimenti tramite `custom_id`.
5. Instradare verso revisione umana: punteggi di confidenza a livello di campo, analisi per tipo di documento.

**Domini:** 4 (Prompt engineering), 5 (Contesto e affidabilità)

---

## Esercizio 4: Progettare e Debuggare una Pipeline di Ricerca Multiagente

**Obiettivo:** Orchestrazione dei sottoagenti, passaggio del contesto, propagazione degli errori, sintesi con tracciamento delle fonti.

**Passaggi:**

1. Un coordinatore con 2+ sottoagenti (`allowedTools` include `"Agent"`, chiamato `"Task"` nella guida d’esame; il contesto viene passato esplicitamente nei prompt).
2. Eseguire i sottoagenti in parallelo tramite più chiamate `Task` in una singola risposta.
3. Richiedere output strutturato dai sottoagenti: affermazione, citazione, URL della fonte, data di pubblicazione.
4. Simulare un timeout di un sottoagente: restituire al coordinatore un contesto di errore strutturato e continuare con risultati parziali.
5. Testare con dati conflittuali: preservare entrambi i valori con attribuzione; separare risultati confermati e risultati contestati.

**Domini:** 1 (Architettura degli agenti), 2 (Strumenti e MCP), 5 (Contesto e affidabilità)

---

# Appendice: Tecnologie e Concetti

| Tecnologia | Aspetti principali |
|---|---|
| **Claude Agent SDK** | AgentDefinition, cicli degli agenti, `stop_reason`, hook (PostToolUse), creazione di sottoagenti tramite Task (ora lo strumento Agent), `allowedTools` |
| **Model Context Protocol (MCP)** | Server MCP, strumenti, risorse, `isError`, descrizioni degli strumenti, `.mcp.json`, variabili d'ambiente |
| **Claude Code** | Gerarchia di CLAUDE.md, `.claude/rules/` con pattern glob, `.claude/commands/`, `.claude/skills/` con SKILL.md, modalità di pianificazione (*planning mode*), `/compact`, `--resume`, `fork_session`, regole dei permessi, hook nelle impostazioni, `REVIEW.md` |
| **Claude Code CLI** | `-p` / `--print` per la modalità non interattiva, `--output-format json`, `--json-schema`, `--max-turns`, `--max-budget-usd`, `--system-prompt`, `--append-system-prompt`, `--fork-session` |
| **Claude API** | `tool_use` con schemi JSON, `tool_choice` ("auto"/"any"/forzato/"none"), `stop_reason`, `max_tokens`, prompt di sistema |
| **Message Batches API** | Risparmio del 50%, finestra di elaborazione fino a 24 ore, `custom_id`, nessun supporto per chiamate multi-turno agli strumenti |
| **JSON Schema** | Campi obbligatori vs facoltativi, campi nullable, tipi enum, `"other"` + campo dettaglio, modalità strict |
| **Pydantic** | Validazione degli schemi, errori semantici, cicli di validazione/retry |
| **Strumenti integrati** | Read, Write, Edit, Bash, Grep, Glob — scopo e criteri di selezione |
| **Few-shot prompting** | Esempi mirati per situazioni ambigue, generalizzazione a nuovi pattern |
| **Prompt chaining** | Scomposizione sequenziale in passaggi focalizzati |
| **Finestra di contesto** | Budget di token, sintesi progressiva, fenomeno del "lost in the middle", file scratchpad, finestre scorrevoli, dimensione delle definizioni degli strumenti |
| **Gestione delle sessioni** | Resume, `fork_session`, sessioni nominate, isolamento del contesto |
| **Calibrazione della confidenza** | Punteggi a livello di campo, calibrazione su dataset etichettati, campionamento stratificato |

---

# Argomenti Fuori Programma

I seguenti argomenti correlati **NON** saranno presenti all'esame:

- Fine-tuning dei modelli Claude o addestramento di modelli personalizzati
- Autenticazione delle API Claude, fatturazione o gestione degli account
- Implementazioni dettagliate in linguaggi di programmazione o framework specifici (oltre quanto necessario per la configurazione di strumenti e schemi)
- Distribuzione o hosting di server MCP (infrastruttura, networking, orchestrazione di container)
- Architettura interna di Claude, processo di addestramento o pesi del modello
- Constitutional AI, RLHF o metodologie di addestramento per la sicurezza
- Modelli di embedding o dettagli implementativi di database vettoriali
- Utilizzo del computer (*computer use*: automazione del browser, interazione desktop)
- Capacità di analisi delle immagini (Vision)
- Streaming API o Server-Sent Events (SSE)
- Rate limiting, quote o calcoli dettagliati dei costi API
- OAuth, rotazione delle API key o dettagli sui protocolli di autenticazione
- Configurazioni specifiche per provider cloud (AWS, GCP, Azure)
- Benchmark prestazionali o metriche di confronto tra modelli
- Dettagli implementativi della prompt caching (oltre al sapere che esiste)
- Algoritmi di conteggio dei token o dettagli della tokenizzazione

---

# Raccomandazioni per la Preparazione

1. **Costruisci un agente con il Claude Agent SDK** — implementa un ciclo agente completo con chiamate agli strumenti, gestione degli errori e gestione delle sessioni. Esercitati con i sottoagenti e con il passaggio esplicito del contesto.

2. **Configura Claude Code per un progetto reale** — utilizza la gerarchia di CLAUDE.md, regole specifiche per percorso in `.claude/rules/`, skill con `context: fork` e `allowed-tools`, e integrazione di server MCP.

3. **Progetta e testa strumenti MCP** — scrivi descrizioni che distinguano chiaramente strumenti simili, restituisci errori strutturati con categorie e flag di retry e testa gli strumenti con richieste utente ambigue.

4. **Costruisci una pipeline di estrazione dati** — utilizza `tool_use` con schemi JSON, cicli di validazione/retry, campi opzionali/nullable e l'elaborazione batch tramite la Message Batches API.

5. **Esercitati con il prompt engineering** — aggiungi esempi few-shot per scenari ambigui, criteri di revisione espliciti e architetture multi-pass per revisioni di codice su larga scala.

6. **Studia i pattern di gestione del contesto** — estrai i fatti importanti da output verbosi, utilizza file scratchpad e delega l'attività esplorativa ai sottoagenti per gestire i limiti di contesto.

7. **Comprendi escalation e supervisione umana (*human-in-the-loop*)** — quando effettuare un'escalation (lacune nelle policy, richiesta esplicita dell’utente, impossibilità di progredire) e come progettare flussi di instradamento basati sulla confidenza.

8. **Sostieni un esame di prova** prima di affrontare quello reale. Utilizza gli stessi scenari e lo stesso formato dell'esame ufficiale.

---

<!-- claude-guides-cta -->
> **Esercitati online:** domande di pratica gratuite e simulazioni d'esame a tempo per tutte e cinque le certificazioni Claude su [claude-guides.com](https://claude-guides.com/it/?utm_source=github&utm_medium=study_guide&utm_campaign=guide_it)
