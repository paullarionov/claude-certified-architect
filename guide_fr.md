# Certification Claude Certified Architect — Foundations

## Guide d'étude (basé sur le guide officiel de l'examen)

<!-- claude-guides-cta -->
> **Entraînez-vous en ligne :** questions d'entraînement gratuites et examens blancs chronométrés pour les cinq certifications Claude sur [claude-guides.com](https://claude-guides.com/fr/?utm_source=github&utm_medium=study_guide&utm_campaign=guide_fr)

---

## Introduction

La certification **Claude Certified Architect — Foundations** atteste qu'un spécialiste sait prendre des décisions de compromis pertinentes lors de la mise en œuvre de solutions concrètes basées sur Claude. L'examen évalue les connaissances fondamentales de Claude Code, du Claude Agent SDK, de la Claude API et du Model Context Protocol (MCP) — les technologies clés pour construire des applications de production avec Claude.

Les questions de l'examen reposent sur des scénarios industriels réalistes : construction de systèmes agentiques pour le support client, conception de pipelines de recherche multi-agents, intégration de Claude Code dans la CI/CD, création d'outils de productivité pour les développeurs et extraction de données structurées à partir de documents non structurés.

---

## Candidat cible

Le candidat idéal est un **architecte de solutions** qui conçoit et livre des applications de production avec Claude. Vous devez avoir au moins 6 mois d'expérience pratique avec :

- **Claude Agent SDK** — orchestration multi-agents, délégation à des sous-agents, intégration d'outils, hooks de cycle de vie
- **Claude Code** — CLAUDE.md, serveurs MCP, Agent Skills, mode planification
- **Model Context Protocol (MCP)** — outils et ressources pour l'intégration backend
- **Ingénierie de prompts** — schémas JSON, exemples few-shot, modèles d'extraction de données
- **Fenêtres de contexte** — travail avec de longs documents, passage de contexte entre plusieurs agents
- **Pipelines CI/CD** — revue de code automatisée, génération de tests
- **Escalade et fiabilité** — gestion des erreurs, intervention humaine (human-in-the-loop)

---

## Format de l'examen

| Paramètre | Valeur |
|---|---|
| Type de question | Choix multiple (1 bonne réponse sur 4) |
| Notation | Échelle de 100 à 1000, note de réussite **720** |
| Pénalité pour les suppositions | Aucune (répondez à toutes les questions !) |
| Scénarios | 4 sur 6 possibles (sélection aléatoire) |

---

## Contenu de l'examen : 5 domaines

| Domaine | Pondération |
|---|---|
| 1. Architecture et orchestration d'agents | **27 %** |
| 2. Conception d'outils et intégration MCP | **18 %** |
| 3. Configuration et workflows de Claude Code | **20 %** |
| 4. Ingénierie de prompts et sortie structurée | **20 %** |
| 5. Gestion du contexte et fiabilité | **15 %** |

---

## Scénarios de l'examen

### Scénario 1 : Agent de support client
Vous construisez un agent pour gérer les retours, les litiges de facturation et les problèmes de compte à l'aide du Claude Agent SDK. L'agent utilise des outils MCP (`get_customer`, `lookup_order`, `process_refund`, `escalate_to_human`). L'objectif est une résolution au premier contact de plus de 80 % avec une escalade appropriée.

### Scénario 2 : Génération de code avec Claude Code
Vous utilisez Claude Code pour accélérer le développement : génération de code, refactorisation, débogage, documentation. Vous devez l'intégrer avec des commandes slash personnalisées et la configuration CLAUDE.md, et comprendre quand utiliser le mode planification.

### Scénario 3 : Système de recherche multi-agents
Un agent coordinateur délègue des tâches à des sous-agents spécialisés : recherche web, analyse de documents, synthèse et génération de rapports. Le système doit produire des rapports complets avec citations.

### Scénario 4 : Outils de productivité pour développeurs
L'agent aide les ingénieurs à explorer des bases de code inconnues, à générer du code passe-partout (boilerplate) et à automatiser les tâches routinières. Des outils intégrés (Read, Write, Bash, Grep, Glob) et des serveurs MCP sont utilisés.

### Scénario 5 : Claude Code pour l'intégration continue
Intégrer Claude Code dans un pipeline CI/CD pour des revues de code automatisées, la génération de tests et le retour sur les pull requests. Les prompts doivent être conçus pour minimiser les faux positifs.

### Scénario 6 : Extraction de données structurées
Le système extrait des informations de documents non structurés, valide la sortie avec des schémas JSON et maintient une grande précision. Il doit gérer correctement les cas limites.

---

# Documentation officielle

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
| **Claude Code — Headless (mode non interactif)** | https://code.claude.com/docs/en/headless |
| **Prompt Engineering Guide** | https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/overview |
| **Extended Thinking** | https://platform.claude.com/docs/en/build-with-claude/extended-thinking |
| **Anthropic Cookbook (exemples de code)** | https://github.com/anthropics/anthropic-cookbook |

---

# PARTIE I : FONDEMENTS THÉORIQUES

Cette partie couvre toute la théorie nécessaire pour réussir l'examen. Le matériel est organisé par technologies et concepts plutôt que par domaines d'examen — cela vous aide à construire une compréhension plus profonde de chaque sujet.

---

# Chapitre 1 : Claude API — Fondamentaux de l'interaction avec le modèle

> Documentation : [Messages API](https://platform.claude.com/docs/en/api/messages) | [Prompt Engineering](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/overview)

## 1.1 Structure d'une requête API

La Claude API suit un modèle requête–réponse. Chaque requête à la Claude Messages API comprend :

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

**Champs clés :**
- `model` — sélection du modèle (`claude-opus-5-6`, `claude-sonnet-5-6`, `claude-haiku-5-5`)
- `max_tokens` — nombre maximal de tokens dans la réponse
- `system` — le prompt système (définit le comportement du modèle)
- `messages` — historique de la conversation (**vous devez envoyer l'historique complet** pour maintenir la cohérence)
- `tools` — définitions des outils disponibles
- `tool_choice` — stratégie de sélection des outils

## 1.2 Rôles des messages

Le tableau `messages` utilise deux rôles conversationnels ainsi qu'un rôle d'instruction :
- `user` — messages de l'utilisateur, y compris les résultats d'outils (envoyés sous forme de bloc de contenu `tool_result` au sein d'un message de rôle `user`, et non comme un rôle `tool` distinct)
- `assistant` — réponses du modèle (incluses lors de l'envoi de l'historique), y compris les demandes d'utilisation d'outils (blocs de contenu `tool_use`)
- `system` — peut être défini via le champ `system` de premier niveau (s'applique dès le premier tour) ou de façon intercalée dans `messages` sous la forme `{"role": "system", ...}` (s'applique à partir de ce point, sous réserve de règles de placement précises — voir ci-dessous)

Les résultats d'outils ne sont pas envoyés comme un message de rôle `"tool"`. Ils sont envoyés comme un message de rôle `user` dont le contenu inclut un bloc de contenu `tool_result` :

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

`system` peut aussi apparaître directement comme rôle dans le tableau `messages`, pas seulement via le paramètre `system` de premier niveau. Cela permet d'ajouter des instructions en cours de conversation sans invalider le préfixe mis en cache du champ `system` de premier niveau. Ce mécanisme obéit à des règles de placement précises :
- Il doit immédiatement suivre un tour `user` (y compris un tour contenant des blocs `tool_result`) ou un tour `assistant` se terminant par une utilisation d'outil côté serveur.
- Il doit précéder un tour `assistant` ou terminer le tableau.
- Il ne peut pas se situer entre un bloc `tool_use` et son `tool_result` — cela renvoie une erreur 400.
- Les messages `system` ultérieurs (y compris ceux intercalés en cours de conversation) priment sur les précédents et sur le champ `system` de premier niveau pour les tours suivants.

**Crucialement important :** à chaque requête API, vous devez envoyer **l'historique complet de la conversation**. Le modèle ne conserve pas d'état entre les requêtes — chaque appel est indépendant.

## 1.3 Le champ `stop_reason` dans la réponse

La réponse de la Claude API inclut `stop_reason`, qui indique pourquoi le modèle a cessé de générer :

| Valeur | Description | Action |
|---|---|---|
| `"end_turn"` | Le modèle a terminé sa réponse | Afficher le résultat à l'utilisateur |
| `"tool_use"` | Le modèle veut appeler un outil | Exécuter l'outil et renvoyer le résultat |
| `"max_tokens"` | Limite de tokens atteinte | La réponse est tronquée ; vous devrez peut-être augmenter la limite |
| `"stop_sequence"` | Une séquence d'arrêt a été rencontrée | Gérer selon la logique de votre application |
| `"pause_turn"` | Un outil serveur de longue durée a mis le tour en pause | Renvoyer la réponse telle quelle pour que Claude continue |
| `"refusal"` | Les classificateurs de sécurité ont refusé la requête | Ne pas relancer la même entrée ; vérifier `stop_details` |
| `"model_context_window_exceeded"` | La fenêtre de contexte est pleine | Réduire ou résumer le contexte, puis continuer |

Pour les systèmes agentiques, `"tool_use"` et `"end_turn"` sont les plus importants — ils contrôlent la boucle de l'agent.

## 1.4 Prompt système

Le prompt système est une instruction spéciale qui définit le contexte et les règles de comportement. Il :
- Ne fait pas partie du tableau `messages` ; il est transmis séparément dans le champ `system`
- A la priorité sur les messages de l'utilisateur
- Est chargé une fois et s'applique tout au long de la conversation
- Sert à définir le rôle, les contraintes et le format de sortie

**Important pour l'examen :** la formulation du prompt système peut créer des associations involontaires avec les outils. Par exemple, une instruction comme « toujours vérifier le client » peut amener le modèle à surutiliser `get_customer`, même lorsque c'est inutile.

## 1.5 Fenêtre de contexte

La fenêtre de contexte est la quantité totale de texte (en tokens) que le modèle peut traiter en une fois. Elle comprend :
- Le prompt système
- L'historique complet des messages
- Les définitions d'outils
- Les résultats d'outils

**Problèmes clés de la fenêtre de contexte :**

1. **Effet « perdu au milieu » (lost-in-the-middle) :** les modèles traitent de manière fiable les informations au début et à la fin d'une longue entrée, mais peuvent manquer des détails au milieu. Atténuation : placez les informations clés près du début ou de la fin.

2. **Accumulation des résultats d'outils :** chaque appel d'outil ajoute une sortie au contexte. Si un outil renvoie plus de 40 champs mais que seulement 5 importent, alors la majeure partie du contexte est gaspillée.

3. **Résumé progressif :** lors de la compression de l'historique, les valeurs numériques, les pourcentages et les dates sont souvent perdus et deviennent vagues (« environ », « à peu près », « quelques »).

---

# Chapitre 2 : Outils et `tool_use`

> Documentation : [Tool Use](https://platform.claude.com/docs/en/agents-and-tools/tool-use/overview)

## 2.1 Qu'est-ce que `tool_use`

`tool_use` est un mécanisme qui permet à Claude d'appeler des fonctions externes. Le modèle n'exécute pas le code directement — il génère une requête structurée d'appel d'outil ; votre code l'exécute et renvoie le résultat.

## 2.2 Définition d'un outil

Chaque outil est défini à l'aide d'un schéma JSON :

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

**Aspects crucialement importants d'une description d'outil :**

1. **La description est le principal mécanisme de sélection.** Un LLM choisit les outils en fonction de leurs descriptions. Des descriptions minimales (« Récupère les informations client ») entraînent des erreurs lorsque les outils se chevauchent.

2. **Incluez dans la description :**
   - Ce que l'outil fait et renvoie
   - Les formats d'entrée et des exemples de valeurs
   - Les cas limites et les contraintes
   - Quand utiliser cet outil par rapport à des alternatives similaires

3. **Évitez** les descriptions identiques ou qui se chevauchent entre les outils. Si `analyze_content` et `analyze_document` ont des descriptions presque identiques, le modèle les confondra.

4. **Outils intégrés vs outils MCP :** les agents peuvent préférer les outils intégrés (Read, Grep) aux outils MCP de fonctionnalité similaire. Pour éviter cela, renforcez les descriptions des outils MCP — mettez en avant des avantages concrets, des données uniques ou un contexte que les outils intégrés ne peuvent pas fournir.

## 2.3 Le paramètre `tool_choice`

`tool_choice` contrôle la façon dont le modèle sélectionne les outils :

| Valeur | Comportement | Quand l'utiliser |
|---|---|---|
| `{"type": "auto"}` | Le modèle décide d'appeler un outil ou de répondre en texte | Par défaut dans la plupart des cas |
| `{"type": "any"}` | Le modèle **doit** appeler un outil quelconque | Lorsque vous avez besoin d'une sortie structurée garantie |
| `{"type": "tool", "name": "extract_metadata"}` | Le modèle **doit** appeler un outil précis | Lorsque vous avez besoin d'une première étape forcée / d'un ordre d'exécution |

**Scénarios importants :**
- `tool_choice: "any"` + plusieurs outils d'extraction → le modèle choisit le meilleur, mais vous obtenez tout de même une sortie structurée
- Sélection forcée → lorsque vous devez garantir une première action précise (p. ex. `extract_metadata` avant l'enrichissement)
- `{"type": "none"}` → les outils restent définis mais le modèle répond en texte

> **Remarque (documentation actuelle) :** l'examen teste `auto`, `any` et la sélection forcée comme ci-dessus. Sur les modèles les plus récents (Claude Opus 5.6/5.5, Sonnet 5.6/5.5, Fable 5.2/5.1), l'API rejette `any` et `tool` forcé avec une erreur 400 ; on y obtient une sortie structurée garantie avec des outils `strict: true` ou avec `output_config.format`.

## 2.4 Schémas JSON pour la sortie structurée

Utiliser `tool_use` avec des schémas JSON est le moyen **le plus fiable** d'obtenir une sortie structurée de Claude. Avec `strict: true` sur l'outil (ou les sorties JSON via `output_config.format`), cela :
- Garantit un JSON syntaxiquement valide (pas d'accolades manquantes, pas de virgules superflues)
- Impose la structure requise (les champs requis sont présents)
- Ne garantit **pas** l'exactitude sémantique (les valeurs peuvent quand même être erronées)

**Conception de schéma — principes clés :**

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

**Règles de conception de schéma :**
1. **Requis vs optionnel :** marquez les champs comme requis uniquement si l'information est toujours disponible. Les champs requis poussent le modèle à inventer des valeurs lorsque les données manquent.
2. **Champs nullable :** utilisez `"type": ["string", "null"]` pour les informations qui peuvent être absentes. Le modèle peut renvoyer `null` au lieu d'halluciner.
3. **Enums avec `"other"` :** ajoutez `"other"` + une chaîne de détail pour éviter de perdre des données en dehors de vos catégories prédéfinies.
4. **Enum `"unclear"` :** pour les cas où le modèle ne peut pas choisir une catégorie avec confiance — un `"unclear"` honnête vaut mieux qu'une catégorie erronée.

## 2.5 Erreurs syntaxiques vs sémantiques

| Type d'erreur | Exemple | Atténuation |
|---|---|---|
| **Syntaxique** | JSON invalide, mauvais type de champ | `tool_use` avec un schéma JSON (élimine) |
| **Sémantique** | Les totaux ne correspondent pas, valeur dans le mauvais champ, hallucination | Contrôles de validation, nouvelle tentative avec feedback, auto-correction |

---

# Chapitre 3 : Claude Agent SDK — Construire des systèmes agentiques

> Documentation : [Agent SDK](https://code.claude.com/docs/en/agent-sdk/overview) | [Hooks](https://code.claude.com/docs/en/agent-sdk/hooks) | [Subagents](https://code.claude.com/docs/en/agent-sdk/subagents) | [Sessions](https://code.claude.com/docs/en/agent-sdk/sessions)

## 3.1 Qu'est-ce qu'une boucle agentique

La boucle agentique est le motif central de l'exécution autonome de tâches. Le modèle ne se contente pas de répondre — il réalise une séquence d'actions :

```
1. Envoyer une requête à Claude avec des outils
2. Recevoir une réponse
3. Vérifier stop_reason :
   - "tool_use" -> exécuter l'outil, ajouter le résultat à l'historique, revenir à l'étape 1
   - "end_turn" -> la tâche est terminée, afficher le résultat à l'utilisateur
4. Répéter jusqu'à l'achèvement
```

**C'est une approche pilotée par le modèle :** Claude décide quel outil appeler ensuite en fonction du contexte et des résultats d'outils précédents. Cela diffère des arbres de décision codés en dur où la séquence d'actions est fixe.

**Anti-modèles (à éviter) :**
- Analyser le texte de l'assistant pour détecter l'achèvement (« Tâche terminée »)
- Utiliser une limite d'itérations arbitraire (p. ex. `max_iterations=5`) comme condition d'arrêt principale
- Vérifier si l'assistant a produit du contenu textuel comme signal d'achèvement

**Approche correcte :** le seul signal d'achèvement fiable est `stop_reason == "end_turn"`.

## 3.2 Configuration d'`AgentDefinition`

`AgentDefinition` est l'objet de configuration de l'agent dans le Claude Agent SDK :

```python
customer_support_agent = AgentDefinition(
    description="Handles customer requests for returns and order issues",
    prompt="You are a customer support agent...",
    tools=["mcp__support__get_customer", "mcp__support__lookup_order",
           "mcp__support__process_refund", "mcp__support__escalate_to_human"],
)
options = ClaudeAgentOptions(agents={"customer_support": customer_support_agent})
```

**Paramètres clés :**
- `description` — identification et description de l'agent
- `prompt` — prompt système avec instructions
- `tools` — liste des outils autorisés (principe du moindre privilège)

## 3.3 Hub-and-spoke : coordinateur et sous-agents

Une architecture multi-agents est généralement construite selon une topologie en étoile (hub-and-spoke) :

```
         Coordinateur
        /     |      \
   Sous-agent1  Sous-agent2  Sous-agent3
    (recherche)   (analyse)   (synthèse)
```

**Le coordinateur est responsable de :**
- Décomposer la tâche en sous-tâches
- Décider quels sous-agents sont nécessaires (sélection dynamique)
- Déléguer le travail aux sous-agents
- Agréger et valider les résultats
- Gérer les erreurs et les nouvelles tentatives
- Communiquer les résultats à l'utilisateur

**Principe critique : les sous-agents ont un contexte isolé.**
- Les sous-agents n'héritent **pas** automatiquement de l'historique de conversation du coordinateur
- Tout le contexte requis doit être **transmis explicitement** dans le prompt du sous-agent
- Les sous-agents ne partagent pas de mémoire entre les appels
- Toute communication passe par le coordinateur (pour l'observabilité et le contrôle des erreurs)

## 3.4 L'outil `Task` pour engendrer des sous-agents

Les sous-agents sont engendrés via l'outil `Task` :

> **Remarque (documentation actuelle) :** Claude Code v2.1.63 a renommé l'outil en `Agent`, et l'Agent SDK utilise aussi `Agent`. Le guide de l'examen l'appelle toujours `Task` : attendez-vous donc à ce nom à l'examen.

```python
# The coordinator's allowedTools must include "Agent" ("Task" in the exam guide and before Claude Code v2.1.63)
options = ClaudeAgentOptions(
    allowed_tools=["Agent", "mcp__support__get_customer"],
    agents={"customer_support": customer_support_agent},
)
```

**Le passage explicite du contexte est obligatoire :**

```
# Bad: the subagent has no context
Task: "Analyze the document"

# Good: full context in the prompt
Task: "Analyze the following document.
Document: [full document text]
Prior search results: [web search results]
Output format requirements: [schema]"
```

**Engendrement parallèle :** un coordinateur peut appeler plusieurs `Task` dans une seule réponse — les sous-agents s'exécutent en parallèle :

```
# One coordinator response contains:
Task 1: "Search for articles about X"
Task 2: "Analyze document Y"
Task 3: "Search for articles about Z"
# All three run concurrently
```

## 3.5 Les hooks dans l'Agent SDK

Les hooks permettent l'interception et la transformation à des points précis du cycle de vie de l'agent.

**PostToolUse** intercepte un résultat d'outil avant qu'il ne soit fourni au modèle :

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

**Le hook d'interception des appels sortants** bloque les actions qui violent une politique :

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

**Différence clé : hooks vs instructions de prompt**

| Attribut | Hooks | Instructions de prompt |
|---|---|---|
| Garantie | **Déterministe** (100 %) | **Probabiliste** (>90 %, pas 100 %) |
| Quand l'utiliser | Règles métier critiques, opérations financières, conformité | Préférences générales, recommandations, formatage |
| Exemple | Bloquer les remboursements > 500 $ | « Essaie de résoudre avant d'escalader » |

**Règle :** lorsqu'un échec a des conséquences financières, légales ou de sécurité — utilisez des hooks, pas des prompts.

# Chapitre 4 : Model Context Protocol (MCP)

> Documentation : [MCP](https://modelcontextprotocol.io/) | [Tools](https://modelcontextprotocol.io/specification/2026-07-28/server/tools) | [Resources](https://modelcontextprotocol.io/specification/2026-07-28/server/resources) | [Servers](https://modelcontextprotocol.io/docs/learn/server-concepts)

## 4.1 Qu'est-ce que MCP

Le Model Context Protocol (MCP) est un protocole ouvert pour connecter des systèmes externes à Claude. MCP définit trois types principaux de ressources :

1. **Tools (outils)** — fonctions que l'agent peut appeler pour effectuer des actions (opérations CRUD, appels d'API, exécution de commandes)
2. **Resources (ressources)** — données que l'agent peut lire pour le contexte (documentation, schémas de base de données, catalogues de contenu)
3. **Prompts** — modèles de prompts prédéfinis pour les tâches courantes

## 4.2 Serveurs MCP

Un serveur MCP est un processus qui implémente le protocole MCP et fournit des outils/ressources. Lorsque vous vous connectez à un serveur MCP :
- Tous les outils sont découverts automatiquement
- Les outils de tous les serveurs connectés sont disponibles à la fois
- Les descriptions des outils déterminent comment le modèle les utilisera

## 4.3 Configuration des serveurs MCP

**Configuration de projet (`.mcp.json`)** — pour une utilisation en équipe :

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

**Points clés :**
- `.mcp.json` est stocké à la racine du projet et géré dans le contrôle de version
- Les variables d'environnement (`${GITHUB_TOKEN}`) sont utilisées pour les secrets — les tokens eux-mêmes ne sont pas commités
- Le serveur Atlassian (Jira, Confluence) n'a besoin d'aucun token dans le fichier : chacun se connecte via OAuth avec `/mcp`
- Disponible pour tous les contributeurs du projet

**Configuration utilisateur (`~/.claude.json`)** — pour les serveurs personnels/expérimentaux :
- Stockée dans le répertoire personnel de l'utilisateur
- Non partagée via le contrôle de version
- Adaptée aux expériences personnelles et aux tests

**Choisir les serveurs :**
- Pour les intégrations standard (Jira, GitHub, Slack), préférez les serveurs MCP communautaires existants
- Ne construisez vos propres serveurs que pour des workflows uniques, spécifiques à votre équipe

## 4.4 Le drapeau `isError` dans MCP

Lorsqu'un outil MCP rencontre une erreur, il utilise `isError: true` dans la réponse. Cela signale à l'agent que l'appel a échoué.

**Erreur structurée (bonne pratique) :**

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

**Erreur générique (anti-modèle) :**

```json
{
  "isError": true,
  "content": [{"type": "text", "text": "Operation failed"}]
}
```

Une erreur générique ne donne à l'agent aucune information pour la prise de décision — doit-il réessayer, modifier la requête ou escalader ?

## 4.5 Ressources MCP

Les ressources sont des données qu'un agent peut demander pour obtenir du contexte sans entreprendre d'actions :

- Catalogues de contenu (p. ex. une liste de toutes les tâches du projet, navigation hiérarchique)
- Schémas de base de données (compréhension de la structure des données)
- Documentation (références d'API, guides internes)
- Résumés de tickets/tâches

**Avantage des ressources :** l'agent n'a pas besoin d'appels d'outils exploratoires pour comprendre quelles données existent. Une ressource fournit immédiatement une « carte ».

---

# Chapitre 5 : Claude Code — Configuration et workflows

> Documentation : [Claude Code](https://code.claude.com/docs/en/overview) | [Memory / CLAUDE.md](https://code.claude.com/docs/en/memory) | [Skills](https://code.claude.com/docs/en/skills) | [MCP](https://code.claude.com/docs/en/mcp) | [Hooks](https://code.claude.com/docs/en/hooks) | [Sub-agents](https://code.claude.com/docs/en/sub-agents) | [GitHub Actions](https://code.claude.com/docs/en/github-actions) | [Headless](https://code.claude.com/docs/en/headless)

## 5.1 La hiérarchie CLAUDE.md

CLAUDE.md est le ou les fichiers d'instructions pour Claude Code. Il existe une hiérarchie à trois niveaux :

```
1. Niveau utilisateur : ~/.claude/CLAUDE.md
   - Ne s'applique qu'à cet utilisateur
   - PAS partagé via le VCS
   - Préférences personnelles et style de travail

2. Niveau projet : .claude/CLAUDE.md ou un CLAUDE.md racine
   - S'applique à tous les contributeurs du projet
   - Géré via le VCS
   - Normes de codage, normes de test, décisions architecturales

3. Niveau répertoire : CLAUDE.md dans les sous-répertoires
   - S'applique lors du travail sur les fichiers de ce répertoire
   - Conventions propres à cette partie de la base de code
```

**Erreur courante :** un nouveau membre de l'équipe ne reçoit pas les instructions du projet parce qu'elles ont été placées dans `~/.claude/CLAUDE.md` (niveau utilisateur) au lieu de `.claude/CLAUDE.md` (niveau projet).

## 5.2 Syntaxe `@path` (imports de fichiers)

CLAUDE.md peut référencer des fichiers externes à l'aide de `@path`, rendant la configuration modulaire :

```markdown
# Project CLAUDE.md

Coding standards are described in @./standards/coding-style.md
Test requirements are in @./standards/testing-requirements.md
Project overview is in @README.md and dependencies are in @package.json
```

**Règles pour `@path` :**
- Utilisez `@` immédiatement avant le chemin du fichier (sans espace)
- Les chemins relatifs et absolus sont pris en charge
- Les chemins relatifs sont résolus par rapport au fichier qui contient l'import
- Les fichiers importés peuvent eux-mêmes importer d'autres fichiers, jusqu'à quatre niveaux de profondeur

Cela évite la duplication et permet à chaque package d'inclure uniquement les normes pertinentes.

## 5.3 Le répertoire `.claude/rules/`

`.claude/rules/` est une alternative à un CLAUDE.md monolithique, utilisée pour organiser les règles par thème :

```
.claude/rules/
  testing.md          -- conventions de test
  api-conventions.md  -- conventions d'API
  deployment.md       -- règles de déploiement
  react-patterns.md   -- patterns React
```

**Fonctionnalité clé : frontmatter YAML avec `paths` pour le chargement conditionnel :**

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

**Comment cela fonctionne :**
- Une règle est chargée **uniquement** lorsque Claude lit, écrit ou édite un fichier correspondant au motif `paths`
- Cela économise du contexte et des tokens — les règles non pertinentes ne sont pas chargées
- Les motifs glob permettent d'appliquer des conventions par type de fichier, quel que soit leur emplacement (idéal pour les tests dispersés dans la base de code)

**Quand utiliser `.claude/rules/` avec `paths` vs CLAUDE.md au niveau répertoire :**
- `.claude/rules/` avec `paths` — lorsque les conventions s'appliquent à des fichiers répartis dans de nombreux répertoires (tests, migrations)
- CLAUDE.md au niveau répertoire — lorsque les conventions sont liées à un répertoire précis et ne sont pas nécessaires ailleurs

## 5.4 Commandes slash personnalisées et Skills

> **Remarque :** dans la version actuelle de Claude Code, les commandes personnalisées (`.claude/commands/`) sont unifiées avec les skills (`.claude/skills/`). Les deux formats créent des commandes `/name`. Le guide de l'examen fait référence à `.claude/commands/` — ce format est toujours pris en charge.

Les commandes slash sont des modèles de prompts réutilisables invoqués via `/name` :

**Format `.claude/commands/` (hérité, pris en charge) :**

```
.claude/commands/
  review.md        -- /review -- revue de code standard
  test-gen.md      -- /test-gen -- génération de tests
```

**Format `.claude/skills/` (actuel) :**

```
.claude/skills/
  review/SKILL.md  -- /review -- avec configuration frontmatter
  test-gen/SKILL.md
```

**Commandes de projet** (`.claude/commands/` ou `.claude/skills/`) :
- Stockées dans le VCS et disponibles pour tous lors du clonage du dépôt
- Garantissent des workflows cohérents au sein de l'équipe

**Commandes utilisateur** (`~/.claude/commands/` ou `~/.claude/skills/`) :
- Commandes personnelles non partagées via le VCS
- Pour les workflows individuels

## 5.5 Skills — `.claude/skills/`

Les skills sont des commandes avancées configurées via le frontmatter de SKILL.md :

```yaml
---
context: fork
allowed-tools: ["Read", "Grep", "Glob"]
argument-hint: "Path to the directory to analyze"
---

Analyze the code structure in the specified directory.
Output a report on dependencies and architectural patterns.
```

**Paramètres du frontmatter :**

| Paramètre | Description |
|---|---|
| `context: fork` | Exécute le skill dans un sous-agent isolé. La sortie verbeuse ne pollue pas la session principale |
| `allowed-tools` | Restreint les outils disponibles (sécurité — p. ex. le skill ne peut pas supprimer de fichiers s'il n'y est pas autorisé) |
| `argument-hint` | Indice qui demande un argument lorsqu'il est invoqué sans paramètres |

> **Remarque (documentation actuelle) :** dans Claude Code aujourd'hui, `allowed-tools` pré-approuve les outils listés (aucune demande d'autorisation pendant l'exécution du skill) et ne retire pas les autres outils ; pour bloquer des outils, utilisez `disallowed-tools` ou une règle deny dans les paramètres (5.11). `argument-hint` est l'indice affiché dans l'autocomplétion, p. ex. `[directory]`.

**Quand utiliser un skill vs CLAUDE.md :**
- **Skill** — invocation à la demande pour une tâche précise (revue, analyse, génération)
- **CLAUDE.md** — normes et conventions générales toujours chargées

**Skills personnels (`~/.claude/skills/`) :**
- Créez des variantes personnelles sous des noms différents pour ne pas affecter vos coéquipiers

## 5.6 Mode planification vs exécution directe

**Mode planification :**
- Le modèle investigue et planifie uniquement ; il ne fait pas de modifications
- Utilise Read, Grep, Glob pour explorer la base de code
- Produit un plan d'implémentation que l'utilisateur approuve
- Exploration sûre, sans effets de bord

**Quand utiliser le mode planification :**
- Changements importants (des dizaines de fichiers)
- Plusieurs approches plausibles (microservices : comment définir les frontières ?)
- Décisions architecturales (quel framework ? quelle structure ?)
- Base de code inconnue (vous devez comprendre avant de modifier)
- Migrations de bibliothèques affectant plus de 45 fichiers

**Quand utiliser l'exécution directe :**
- Corrections sur un seul fichier avec une trace de pile claire
- Ajout d'un seul contrôle de validation
- Changements bien compris et sans ambiguïté

**Approche combinée :**
1. Mode planification pour l'investigation et la conception
2. L'utilisateur approuve le plan
3. Exécution directe pour implémenter le plan approuvé

**Sous-agent Explore** — un sous-agent spécialisé pour explorer la base de code :
- Isole la sortie verbeuse du contexte principal
- Ne renvoie qu'un résumé
- Évite l'épuisement de la fenêtre de contexte dans les tâches multi-phases

## 5.7 La commande `/compact`

`/compact` est une commande intégrée pour compresser le contexte :
- Résume l'historique antérieur pour libérer la fenêtre de contexte
- Utilisée dans les longues sessions d'investigation lorsque le contexte se remplit de sorties d'outils verbeuses
- Risque : les valeurs numériques exactes, les dates et les détails spécifiques peuvent être perdus lors du résumé

## 5.8 La commande `/memory`

`/memory` est une commande intégrée pour gérer la mémoire entre les sessions :
- Liste vos fichiers `CLAUDE.md`, `CLAUDE.local.md` et les autres fichiers de mémoire des portées utilisateur et projet ; sélectionnez-en un pour l'ouvrir dans votre éditeur (un fichier qui n'existe pas encore est créé)
- Active ou désactive aussi la mémoire automatique (auto memory) et ouvre les notes que Claude y a enregistrées
- Ce que vous enregistrez dans ces fichiers est chargé automatiquement au début de chaque session
- Utile pour stocker les conventions du projet, les préférences de l'utilisateur, les commandes fréquemment utilisées et le contexte de travail actuel
- Alternative au fait de réexpliquer les mêmes instructions à chaque session

## 5.9 Claude Code CLI pour la CI/CD

**Le drapeau `-p` (ou `--print`) :**

```bash
claude -p "Analyze this pull request for security issues"
```

- Mode non interactif : traite le prompt, l'affiche sur stdout, puis quitte
- N'attend pas d'entrée de l'utilisateur
- La seule façon correcte d'exécuter Claude dans les pipelines CI/CD

**Sortie structurée pour la CI :**

```bash
claude -p "Review this PR" --output-format json \
  --json-schema '{"type":"object","properties":{"findings":{"type":"array","items":{"type":"string"}}},"required":["findings"]}'
```

- `--output-format json` — sortie en JSON
- `--json-schema` — valide la sortie par rapport à un schéma
- Le résultat peut être analysé pour publier automatiquement des commentaires inline sur la PR
- Le JSON validé se trouve dans le champ `structured_output` du résultat

**Limites et prompts pour les exécutions sans surveillance :**

```bash
claude -p "Review this PR" --max-turns 5 --max-budget-usd 2 \
  --append-system-prompt "Report only security and correctness issues"
```

- `--max-turns` — plafonne le nombre de tours agentiques (mode print uniquement)
- `--max-budget-usd` — arrête l'exécution dès que la dépense estimée atteint le montant (mode print uniquement)
- `--system-prompt` remplace tout le prompt système par défaut ; `--append-system-prompt` s'y ajoute et conserve les instructions intégrées de Claude Code, généralement le choix le plus sûr en CI

**`REVIEW.md`** contient les instructions du dépôt réservées à la revue de code : ce qu'il faut signaler et ce qu'il faut ignorer. Code Review le lit depuis la branche de base, jamais depuis les modifications de la pull request elle-même, de sorte qu'une pull request ne peut pas réécrire ses propres règles de revue. Les conventions générales restent dans CLAUDE.md.

**Isolation du contexte de session :**
La même session Claude qui a généré le code est souvent moins efficace pour le réviser (le modèle conserve son contexte de raisonnement et est moins enclin à remettre en question ses propres décisions). Utilisez une instance indépendante pour la revue.

**Éviter les commentaires en double :**
Lors d'une nouvelle revue après de nouveaux commits, incluez les résultats de revue antérieurs dans le contexte et demandez à Claude de ne signaler que les problèmes nouveaux ou non résolus.

## 5.10 `fork_session` et gestion des sessions

**`--resume <session-name>`** reprend une session nommée :

```bash
claude --resume investigation-auth-bug
```

- Poursuit une conversation antérieure avec le contexte sauvegardé
- Utile pour les longues investigations sur plusieurs sessions
- Risque : si des fichiers ont changé depuis la session précédente, les résultats d'outils peuvent être obsolètes

**`fork_session`** crée une branche indépendante à partir d'un contexte partagé :

```
Investigation de la base de code
         |
    fork_session
    /           \
Approche A :      Approche B :
Redux            Context API
```

- Les deux forks héritent du contexte jusqu'au point de branchement
- Ensuite, ils divergent indépendamment
- Utile pour comparer des approches ou tester des stratégies
- `fork_session=True` est l'option de l'Agent SDK ; dans la CLI, l'équivalent est `claude --resume investigation-auth-bug --fork-session`

**Quand démarrer une nouvelle session au lieu de reprendre :**
- Les résultats d'outils sont obsolètes (les fichiers ont changé)
- Beaucoup de temps s'est écoulé et le contexte s'est dégradé
- Il vaut mieux redémarrer avec « Voici un bref résumé de ce que nous avons trouvé : ... » que de reprendre avec d'anciennes données d'outils

## 5.11 Règles d'autorisation et hooks

L'endroit où placer une règle dépend du degré de rigueur avec lequel elle doit s'appliquer :

| Ce dont vous avez besoin | Où la placer | Pourquoi |
|---|---|---|
| Une préférence (« préférer pnpm », « garder les fonctions courtes ») | CLAUDE.md | Une consigne que le modèle suit ; rien ne l'impose |
| Une interdiction (« ne jamais lire `.env` », « pas de `git push` ») | Une règle d'autorisation dans les paramètres | Claude Code la vérifie avant l'exécution de l'outil |
| Une action qui doit s'exécuter à chaque fois (formater après chaque modification) | Un hook | S'exécute à chaque événement correspondant, quoi que décide le modèle |

**Les règles d'autorisation** se trouvent dans `.claude/settings.json` (partagé avec l'équipe), `.claude/settings.local.json` (personnel, non commité) ou `~/.claude/settings.json` (tous vos projets) :

```json
{
  "permissions": {
    "allow": ["Bash(npm run test *)"],
    "ask": ["Bash(git push *)"],
    "deny": ["Read(./.env)", "Bash(curl *)"]
  }
}
```

- Les règles sont évaluées dans l'ordre deny, puis ask, puis allow ; la première correspondance l'emporte
- Une règle allow plus étroite ne peut pas créer d'exception à une règle deny large
- Un hook PreToolUse qui répond « allow » ne contourne pas une règle deny correspondante

**Les hooks**, dans les mêmes fichiers de paramètres, exécutent une commande lors d'un événement du cycle de vie :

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

- Les événements sont les mêmes que pour les hooks de l'Agent SDK (3.5) : `PreToolUse`, `PostToolUse` et d'autres, configurés dans les paramètres plutôt que dans le code
- Un hook de commande `PreToolUse` bloque un appel en se terminant avec le code 2 (son stderr est transmis à Claude) ou en affichant un JSON avec `"permissionDecision": "deny"`

---

# Chapitre 6 : Ingénierie de prompts — Techniques avancées

> Documentation : [Prompt Engineering](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/overview) | [Anthropic Cookbook](https://github.com/anthropics/anthropic-cookbook)

## 6.1 Prompting few-shot

Le prompting few-shot consiste à inclure 2 à 4 exemples entrée/sortie dans un prompt pour démontrer le comportement attendu.

**Pourquoi le few-shot est plus efficace que les descriptions textuelles :**
- Une instruction vague comme « sois plus précis » peut être interprétée de nombreuses façons
- Un exemple montre sans ambiguïté le format attendu et la logique de décision
- Le modèle généralise le motif à de nouveaux cas (il ne se contente pas de répéter les exemples)

**Types d'exemples few-shot et quand les utiliser :**

1. **Exemples pour les scénarios ambigus :**

```
Request: "My order is broken"
Action: Call get_customer -> lookup_order -> check status.
Rationale: "broken" may mean a damaged item; you need order details.

Request: "Get me a manager"
Action: Immediately call escalate_to_human.
Rationale: The customer explicitly requests a human. Do not attempt to solve autonomously.
```

2. **Exemples pour le formatage de la sortie :**

```
Finding example:
{
  "location": "src/auth/login.ts:42",
  "issue": "SQL injection in the username parameter",
  "severity": "critical",
  "suggested_fix": "Use a parameterized query"
}
```

3. **Exemples pour distinguer le code acceptable du code problématique :**

```
// Acceptable (do not flag):
const items = data.filter(x => x.active);

// Problem (flag):
const items = data.filter(x => x.active == true); // Use strict equality ===
```

4. **Exemples d'extraction à partir de différents formats de documents :**

```
Document with inline citations:
"As shown in the study (Smith, 2023), the rate is 42%."
-> {"value": "42%", "source": "Smith, 2023", "type": "inline_citation"}

Document with bibliography references:
"The rate is 42%. [1]"
-> {"value": "42%", "source": "reference_1", "type": "bibliography"}
```

5. **Exemples pour les mesures informelles :**

```
Text: "about two handfuls of rice"
-> {"amount": "~100g", "original_text": "two handfuls", "precision": "approximate"}

Text: "a pinch of salt"
-> {"amount": "~1g", "original_text": "a pinch", "precision": "approximate"}
```

Le few-shot est particulièrement efficace pour extraire des unités de mesure informelles et non standard, trop variées pour des instructions purement basées sur des règles.

**Règles de normalisation de format dans les prompts :**
Lorsque vous utilisez des schémas JSON stricts pour une sortie structurée, ajoutez des règles de normalisation dans le prompt :

```
Normalization:
- Dates: always ISO 8601 (YYYY-MM-DD); "yesterday" -> compute an absolute date
- Currency: numeric amount + currency code; "five bucks" -> {"amount": 5, "currency": "USD"}
- Percentages: decimal fraction; "half" -> 0.5
```

Cela évite les erreurs sémantiques où le JSON est syntaxiquement valide mais les valeurs sont incohérentes.

## 6.2 Critères explicites vs instructions vagues

**Mauvais (vague) :**

```
Check code comments for accuracy.
Be conservative—report only high-confidence findings.
```

**Bon (critères explicites) :**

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

**Définissez des critères de gravité avec des exemples :**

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

## 6.3 Chaînage de prompts (prompt chaining)

Le chaînage de prompts décompose une tâche complexe en une séquence d'étapes ciblées :

```
Step 1: Analyze auth.ts (local issues only)
       -> Output: list of issues in auth.ts

Step 2: Analyze database.ts (local issues only)
       -> Output: list of issues in database.ts

Step 3: Integration pass (cross-file dependencies)
       -> Output: issues at module boundaries
```

**Pourquoi c'est important :**
- Évite la **dilution de l'attention** — lorsque le modèle reçoit trop de fichiers à la fois, il peut manquer des bugs dans certains fichiers tout en fournissant des commentaires superficiels sur d'autres
- Garantit une qualité d'analyse cohérente par fichier
- Permet d'analyser séparément les interactions entre fichiers

**Quand utiliser le chaînage de prompts vs la décomposition dynamique :**
- **Chaînage de prompts** — tâches prévisibles et reproductibles (revue de code, migrations de fichiers)
- **Décomposition dynamique** — investigations ouvertes où les sous-tâches ne deviennent claires que pendant l'exécution

## 6.4 Le modèle « entretien » (Interview)

Avant d'implémenter une solution, Claude pose des questions de clarification :

```
Claude: "Before implementing caching for the API, a few questions:
1. Which cache invalidation strategy do you prefer—TTL or event-based?
2. Is stale data acceptable when the cache is unavailable?
3. Should caching be per-user or global?
4. What is the expected data volume to cache?"
```

**Quand c'est utile :**
- Domaine inconnu (fintech, santé, systèmes juridiques)
- Tâches aux implications non évidentes (stratégies de cache, modes de défaillance)
- Plusieurs approches viables où le meilleur choix dépend du contexte

## 6.5 Validation et nouvelle tentative avec feedback (retry-with-feedback)

Lorsque des données extraites échouent à la validation :

```
Step 1: Extract data from the document
Step 2: Validate (Pydantic, JSON Schema, business rules)
Step 3: If there's an error—retry with context:
  - The original document
  - The previous (incorrect) extraction
  - The specific error: "Field 'total' = 150, but sum(line_items) = 145. Re-check values."
```

**Quand la nouvelle tentative sera efficace :**
- Erreurs de format (date dans le mauvais format)
- Erreurs de structure (un champ placé au mauvais endroit)
- Incohérences arithmétiques (le modèle peut revérifier)

**Quand la nouvelle tentative N'AIDERA PAS :**
- L'information est absente du document source
- Le contexte requis est externe (les données sont dans un autre document non fourni)

**Pydantic comme outil de validation :**
Pydantic est une bibliothèque Python pour la validation de données basée sur un schéma. Pour l'examen, les points clés sont :
- **Validation structurelle :** types, obligation, contraintes d'enum vérifiés dans le code après réception du JSON de Claude
- **Validation sémantique :** des validateurs personnalisés imposent la logique métier (la somme des éléments est égale au total ; start_date < end_date)
- **Boucles validation–retry :** en cas d'échec de validation Pydantic, construisez un message d'erreur et re-promptez Claude avec le contexte de l'erreur
- **Génération de JSON Schema :** les modèles Pydantic peuvent générer un JSON Schema pour `tool_use`, fournissant une source unique de vérité

## 6.6 Auto-correction

Un motif pour détecter les contradictions internes :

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

Le modèle extrait à la fois la valeur déclarée et une valeur calculée — si elles diffèrent, `conflict_detected` vous permet de gérer l'écart.

---

# Chapitre 7 : Message Batches API

> Documentation : [Message Batches](https://platform.claude.com/docs/en/build-with-claude/batch-processing)

## 7.1 Vue d'ensemble

La Message Batches API vous permet de soumettre des lots de requêtes pour un traitement asynchrone :

| Attribut | Valeur |
|---|---|
| Économies | **50 %** par rapport aux appels synchrones |
| Fenêtre de traitement | Jusqu'à **24 heures** (aucune garantie de SLA de latence) |
| Taille maximale d'un lot | **100 000** requêtes ou **256 Mo** par lot, selon la limite atteinte en premier |
| Appels d'outils multi-tours | **Non pris en charge** (une requête = une réponse) |
| Corrélation | Champ `custom_id` pour relier requête et réponse |

Les tâches qui dépassent la taille maximale d'un lot doivent être réparties sur plusieurs lots.

## 7.2 Quand utiliser la Batch API vs l'API synchrone

| Tâche | API | Pourquoi |
|---|---|---|
| Vérification de PR avant fusion | **Synchrone** | Le développeur attend ; 24 heures sont inacceptables |
| Rapport de dette technique de nuit | **Batch** | Le résultat est nécessaire le matin ; 50 % d'économies |
| Audit de sécurité hebdomadaire | **Batch** | Non urgent ; 50 % d'économies |
| Revue de code interactive | **Synchrone** | Réponse immédiate requise |
| Traitement de 10 000 documents | **Batch** | Traitement en masse ; les économies sont importantes |

## 7.3 Utilisation de `custom_id`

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

`custom_id` vous permet de :
- Relier le résultat au document d'origine
- En cas d'échec, ne re-soumettre que les documents échoués
- Éviter de retraiter les documents réussis

## 7.4 Gestion des échecs dans les lots

1. Soumettre un lot de 100 documents
2. 95 réussissent ; 5 échouent (limite de contexte dépassée)
3. Identifier les échecs par `custom_id`
4. Modifier la stratégie (p. ex. découper les longs documents en morceaux)
5. Re-soumettre uniquement les 5 documents échoués

## 7.5 Planification du SLA

Si vous avez besoin d'un résultat dans 30 heures et que la Batch API peut prendre jusqu'à 24 heures :
- Fenêtre de soumission : 30 - 24 = **6 heures**
- Les lots doivent être soumis au plus tard 24 heures avant l'échéance
- Pour des soumissions fréquentes, découpez en fenêtres de 4 heures

---

# Chapitre 8 : Stratégies de décomposition des tâches

## 8.1 Pipelines fixes (chaînage de prompts)

Chaque étape est définie à l'avance :

```
Document -> Metadata extraction -> Data extraction -> Validation -> Enrichment -> Final output
```

**Quand l'utiliser :**
- La structure de la tâche est prévisible (les revues suivent toujours le même modèle)
- Toutes les étapes sont connues d'avance
- Vous avez besoin de stabilité et de reproductibilité

## 8.2 Décomposition adaptative dynamique

Les sous-tâches sont générées en fonction des résultats intermédiaires :

```
1. "Add tests for a legacy codebase"
2. -> First: map the structure (Glob, Grep)
3. -> Found: 3 modules with no tests, 2 with partial coverage
4. -> Prioritize: start with the payments module (high risk)
5. -> During work: discovered a dependency on an external API
6. -> Adapt: add a mock for the external API before writing tests
```

**Quand l'utiliser :**
- Tâches d'investigation ouvertes
- Lorsque la portée complète est inconnue d'avance
- Lorsque chaque étape dépend des résultats de la précédente

## 8.3 Revue de code multi-passes

Pour les pull requests de plus de 10 fichiers :

```
Pass 1 (per-file): Analyze auth.ts -> list local issues
Pass 1 (per-file): Analyze database.ts -> list local issues
Pass 1 (per-file): Analyze routes.ts -> list local issues
...
Pass 2 (integration): Analyze relationships between files
  -> Cross-file issues: inconsistent types, circular dependencies
```

**Pourquoi une seule passe sur 14 fichiers est mauvaise :**
- Dilution de l'attention : analyse approfondie pour certains fichiers, superficielle pour d'autres
- Commentaires incohérents : un motif est signalé dans un fichier mais approuvé dans un autre
- Bugs manqués : des erreurs évidentes sont ignorées en raison de la surcharge cognitive

---

# Chapitre 9 : Escalade et intervention humaine (Human-in-the-Loop)

## 9.1 Quand escalader vers un humain

**Déclencheurs d'escalade (règles claires) :**

| Situation | Action |
|---|---|
| Le client demande explicitement « passez-moi un responsable » | Escalader immédiatement ; ne pas tenter de résoudre |
| La politique ne couvre pas la demande | Escalader (p. ex. alignement sur le prix d'un concurrent lorsque la politique est muette) |
| L'agent ne peut pas progresser | Escalader après un nombre raisonnable de tentatives |
| Opération financière au-dessus d'un seuil | Escalader (de préférence imposé via un hook, pas un prompt) |
| Plusieurs correspondances lors de la recherche d'un client | Demander des identifiants supplémentaires ; ne pas deviner |

**Ce qui N'EST PAS un déclencheur fiable :**

| Méthode non fiable | Pourquoi elle échoue |
|---|---|
| Analyse de sentiment | L'humeur du client ne corrèle pas avec la complexité du cas |
| Confiance auto-évaluée par le modèle (1–10) | Le modèle peut se tromper avec assurance ; le calibrage est médiocre |
| Un classificateur automatique | Sur-ingénierie ; peut nécessiter des données d'entraînement que vous n'avez pas |

## 9.2 Modèles d'escalade

**Escalade immédiate :**

```
Customer: "I want to speak to a manager"
Agent: [immediately calls escalate_to_human]
NOT: "I can help with your issue, let me..."
```

**Escalade après une tentative de résolution :**

```
Customer: "My refrigerator broke two days after purchase"
Agent: [checks the order, offers a warranty replacement]
If the customer is not satisfied -> escalate
```

**Escalade nuancée (reconnaître → résoudre → escalader si réitération) :**

```
Customer: "This is outrageous, I'm very unhappy with the quality!"
Agent: [acknowledges frustration] "I understand your frustration."
       [offers resolution] "I can offer a replacement or a refund."
Customer: "No, I want to talk to someone!"
Agent: [customer insists again -> immediate escalation]
```

Principe clé : reconnaissez d'abord l'émotion, puis proposez une solution concrète, et n'escaladez que si le client réitère son souhait de parler à un humain. N'escaladez pas à la première expression d'insatisfaction (ce n'est pas la même chose que demander un responsable).

**Escalade pour une lacune de politique :**

```
Customer: "Competitor X has this item 30% cheaper—give me a discount"
Policy: covers price adjustments only on your own site
Agent: [escalates — policy does not cover competitor price matching]
```

## 9.3 Protocoles de transfert structurés (handoff)

Lors de l'escalade, l'agent doit transmettre un résumé structuré à un humain :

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

L'opérateur humain n'a pas accès à la transcription complète de la conversation — il ne voit que ce résumé. Il doit donc être complet et autonome.

## 9.4 Calibrage de la confiance et supervision humaine

Pour les systèmes d'extraction de données :

1. **Scores de confiance au niveau du champ :** le modèle produit un score de confiance par champ extrait
2. **Calibrage :** utilisez des ensembles de validation étiquetés pour ajuster les seuils
3. **Routage :**
   - Confiance élevée + précision stable -> traitement automatisé
   - Confiance faible ou sources ambiguës -> revue humaine

**Échantillonnage aléatoire stratifié :**
- Même pour les extractions à confiance élevée, auditez régulièrement un échantillon
- Une précision globale de 97 % peut masquer 40 % d'erreurs pour un type de document particulier
- Analysez la précision par type de document et par champ, pas seulement globalement

---

# Chapitre 10 : Gestion des erreurs dans les systèmes multi-agents

## 10.1 Catégories d'erreurs

| Catégorie | Exemples | Réessayable | Action de l'agent |
|---|---|---|---|
| **Transitoire** | Timeout, 503, panne réseau | Oui | Réessayer avec backoff exponentiel |
| **Validation** | Format d'entrée invalide, champ requis manquant | Non (corriger l'entrée) | Modifier la requête et réessayer |
| **Métier** | Violation de politique, seuil dépassé | Non | Expliquer à l'utilisateur ; proposer une alternative |
| **Permission** | Accès refusé | Non | Escalader |

## 10.2 Anti-modèles de gestion des erreurs

| Anti-modèle | Problème | Approche correcte |
|---|---|---|
| Statut générique « recherche indisponible » | Le coordinateur ne peut pas décider comment récupérer | Renvoyer le type d'erreur, la requête, les résultats partiels, les alternatives |
| Suppression silencieuse (résultat vide = succès) | Le coordinateur pense qu'il n'y avait pas de correspondance, mais c'était un échec | Distinguer « aucun résultat » de « échec de recherche » |
| Abandonner tout le workflow sur un seul échec | Vous perdez tous les résultats partiels | Continuer avec les résultats partiels ; annoter les lacunes |
| Nouvelles tentatives infinies dans un sous-agent | Latence et gaspillage de ressources | Récupération locale (1–2 tentatives), puis propager au coordinateur |

## 10.3 Une erreur structurée de sous-agent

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

Cela fournit au coordinateur les informations nécessaires pour décider :
- Réessayer avec une requête modifiée ?
- Utiliser les résultats partiels ?
- Déléguer à un autre sous-agent ?
- Continuer sans cette section et annoter la lacune ?

## 10.4 Annotations de couverture dans la synthèse finale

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

# Chapitre 11 : Gestion du contexte dans les systèmes de production

## 11.1 Extraire les faits dans un bloc séparé

Au lieu de vous fier à l'historique de la conversation (qui se dégrade lors du résumé), extrayez les faits clés dans un bloc structuré :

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

Incluez ce bloc dans chaque prompt, indépendamment de la façon dont l'historique est résumé.

## 11.2 Réduction des résultats d'outils

Si `lookup_order` renvoie plus de 40 champs mais que vous n'en avez besoin que de 5 pour la tâche en cours :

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

Cela préserve le contexte et réduit le bruit.

## 11.3 Entrée tenant compte de la position

Placez les informations critiques en tenant compte de l'effet « perdu au milieu » :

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

## 11.4 Fichiers bloc-notes (scratchpad)

Dans les longues investigations, l'agent peut écrire les conclusions clés dans un fichier bloc-notes :

```
# investigation-scratchpad.md
## Key findings
- PaymentProcessor in src/payments/processor.ts inherits from BaseProcessor
- refund() is called from 3 places: OrderController, AdminPanel, CronJob
- External PaymentGateway API has a rate limit of 100 req/min
- Migration #47 added refund_reason (NOT NULL) — 2024-12-01
```

Lorsque le contexte se dégrade (ou dans une nouvelle session), l'agent peut consulter le bloc-notes au lieu de relancer la découverte.

## 11.5 Déléguer aux sous-agents pour protéger le contexte

```
Main agent: "Investigate dependencies of the payments module"
  -> Subagent (Explore): reads 15 files, traces imports
  -> Returns: "Payments depends on AuthService, OrderModel, and the external PaymentGateway API"

Main agent: keeps one line in context instead of 15 files
```

**Couche de contexte séparée :**
Dans les systèmes multi-agents, chaque sous-agent opère dans un budget de contexte limité — il ne reçoit que les informations nécessaires à sa tâche. Le coordinateur agit comme une couche de contexte distincte : il agrège les sorties des sous-agents, stocke l'état global et alloue le contexte. Cela évite la « fuite de contexte », où un agent consomme la fenêtre avec des informations non pertinentes pour les autres.

**Budgets de contexte contraints pour les sous-agents :**
- Envoyez un contexte minimal : une tâche précise + les données nécessaires
- Demandez au sous-agent de renvoyer des résultats structurés, pas des décharges de données brutes
- Utilisez la liste `tools` de l'`AgentDefinition` du sous-agent (ou `disallowedTools`) pour limiter son ensemble d'outils — moins d'outils signifie moins de distractions et un coût de contexte plus faible

## 11.6 Persistance d'état structurée (pour la reprise après panne)

Chaque agent exporte son état vers un emplacement connu :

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

Le coordinateur charge un manifeste lors de la reprise :

```jsonc
// agent-state/manifest.json
{
  "web-search": "completed",
  "doc-analysis": "in_progress",
  "synthesis": "not_started"
}
```

---

# Chapitre 12 : Préserver la provenance

## 12.1 Le problème de la perte d'attribution

Lors du résumé de résultats provenant de plusieurs sources, le lien « affirmation → source » peut être perdu :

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

## 12.2 Gestion des données contradictoires

Lorsque deux sources fournissent des valeurs différentes :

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

Ne choisissez pas arbitrairement une valeur. Préservez les deux avec leur attribution et laissez le coordinateur décider.

## 12.3 Inclure les dates pour une interprétation correcte

Sans dates, les différences temporelles peuvent être interprétées à tort comme des contradictions :

```
Bad: "Source A says 10%, source B says 15%. Contradiction."
Good: "Source A (2023) says 10%, source B (2024) says 15%. Likely +5% growth over a year."
```

## 12.4 Rendu par type de contenu

Ne forcez pas tout dans un seul format :
- Données financières -> tableaux
- Actualités et analyses -> prose
- Conclusions techniques -> listes structurées
- Séries temporelles -> ordre chronologique

---

# Chapitre 13 : Outils intégrés de Claude Code

## 13.1 Référence de sélection d'outils

| Tâche | Outil | Exemple |
|---|---|---|
| Trouver des fichiers par nom/motif | **Glob** | `**/*.test.tsx`, `src/components/**/*.ts` |
| Rechercher dans les fichiers | **Grep** | Nom de fonction, message d'erreur, import |
| Lire un fichier en entier | **Read** | Charger un fichier pour analyse |
| Écrire un nouveau fichier | **Write** | Créer un fichier de zéro |
| Éditer précisément un fichier existant | **Edit** | Remplacer un extrait précis via une correspondance de texte unique |
| Exécuter une commande shell | **Bash** | git, npm, exécuter des tests, build |

## 13.2 Stratégie d'investigation incrémentale

Ne lisez pas tous les fichiers à la fois. Construisez votre compréhension de manière incrémentale :

```
1. Grep: find entry points (function definition, export)
2. Read: read the found files
3. Grep: find usages (import, calls)
4. Read: read consumer files
5. Repeat until you have a complete picture
```

## 13.3 Repli : Read + Write au lieu d'Edit

Lorsque Edit échoue en raison d'une correspondance de texte non unique :
1. Read — charger le contenu complet du fichier
2. Modifier le contenu par programmation
3. Write — écrire la version mise à jour

---

# PARTIE II : NOTES SUR LES DOMAINES DE L'EXAMEN

---

# Domaine 1 : Architecture et orchestration d'agents (27 %)

## 1.1 Concevoir des boucles agentiques pour l'exécution autonome de tâches

### Connaissances clés :
- Cycle de vie de la boucle d'agent : envoyer une requête à Claude, vérifier `stop_reason` (`"tool_use"` vs `"end_turn"`), exécuter les outils, renvoyer les résultats pour l'itération suivante
- Les résultats d'outils sont ajoutés à l'historique de la conversation pour que le modèle puisse décider de l'action suivante
- Prise de décision pilotée par le modèle (Claude choisit l'outil suivant) vs arbres de décision codés en dur

### Compétences clés :
- Contrôle de flux : poursuivre la boucle lorsque `stop_reason = "tool_use"` et s'arrêter sur `"end_turn"`
- Ajout des résultats d'outils au contexte entre les itérations
- Anti-modèles à éviter : analyser le texte de l'assistant pour détecter l'achèvement, utiliser des limites d'itérations arbitraires comme mécanisme d'arrêt principal

## 1.2 Orchestrer des systèmes multi-agents (coordinateur–sous-agent)

### Connaissances clés :
- Architecture en étoile (hub-and-spoke) : le coordinateur possède toute la communication inter-agents, la gestion des erreurs et le routage
- Les sous-agents opèrent avec un contexte isolé — ils n'héritent pas automatiquement de l'historique du coordinateur
- Responsabilités du coordinateur : décomposition des tâches, délégation, agrégation des résultats, sélection dynamique des sous-agents
- Risque d'une décomposition trop étroite par le coordinateur

### Compétences clés :
- Répartir la couverture de recherche entre les sous-agents pour minimiser la duplication
- Implémenter des boucles de raffinement itératif (le coordinateur évalue la synthèse et redistribue les tâches)
- Faire passer toute la communication par le coordinateur pour l'observabilité

## 1.3 Configurer les appels de sous-agents, le passage de contexte et l'engendrement

### Connaissances clés :
- L'outil `Task` engendre des sous-agents ; les `allowedTools` du coordinateur doivent inclure `"Task"` (`"Agent"` dans le Claude Code actuel et l'Agent SDK)
- Le contexte du sous-agent doit être inclus explicitement dans le prompt ; les sous-agents n'héritent pas du contexte parent
- Configuration d'`AgentDefinition` : descriptions, prompts système, contraintes d'outils
- Gestion des sessions via `fork_session` pour explorer des alternatives

### Compétences clés :
- Inclure les sorties complètes des agents précédents dans le prompt du sous-agent
- Utiliser des formats structurés pour séparer les données des métadonnées lors du passage du contexte
- Engendrer des sous-agents parallèles via plusieurs appels `Task` dans un seul tour du coordinateur
- Rédiger les prompts du coordinateur en termes d'objectifs et de critères de qualité plutôt que d'instructions étape par étape

## 1.4 Implémenter des workflows multi-étapes avec des modèles d'application (enforcement) et de transfert (handoff)

### Connaissances clés :
- La différence entre **l'application programmatique** (hooks, préconditions) et **le guidage par prompt** pour ordonner un workflow
- Lorsque vous avez besoin de garanties déterministes (p. ex. vérification d'identité avant des opérations financières), les prompts seuls sont insuffisants
- Protocoles de transfert structurés lors de l'escalade (ID client, motif, action recommandée)

### Compétences clés :
- Préconditions programmatiques qui bloquent les appels en aval jusqu'à ce que les étapes antérieures soient terminées (p. ex. bloquer `process_refund` jusqu'à ce que `get_customer` renvoie un ID vérifié)
- Décomposer les demandes clients multi-aspects en éléments distincts
- Produire des résumés structurés lors de l'escalade vers un humain

## 1.5 Hooks de l'Agent SDK pour intercepter les appels d'outils et normaliser les données

### Connaissances clés :
- Modèles de hooks (p. ex. `PostToolUse`) pour intercepter les résultats d'outils avant que le modèle ne les consomme
- Hooks qui interceptent les appels sortants pour appliquer des règles de conformité (p. ex. bloquer les remboursements au-dessus d'un seuil)
- Les hooks fournissent des **garanties déterministes** vs les instructions de prompt qui fournissent une **conformité probabiliste**

### Compétences clés :
- Hooks `PostToolUse` pour normaliser les formats de données (timestamps Unix, ISO 8601, codes de statut numériques)
- Hooks d'interception pour bloquer les actions violant une politique avec redirection vers l'escalade
- Choisir des hooks plutôt que des prompts lorsque les règles métier exigent une conformité garantie

## 1.6 Stratégies de décomposition des tâches pour les workflows complexes

### Connaissances clés :
- **Pipelines fixes** (chaînage de prompts) vs **décomposition adaptative dynamique** basée sur les résultats intermédiaires
- Chaînage de prompts : étapes séquentielles (analyser chaque fichier séparément, puis effectuer une passe d'intégration)
- Plans d'investigation adaptatifs qui génèrent des sous-tâches en fonction de ce qui a été découvert

### Compétences clés :
- Utiliser le chaînage de prompts pour les revues multi-aspects prévisibles ; utiliser la décomposition dynamique pour les investigations ouvertes
- Découper les grandes revues de code en analyse par fichier plus une passe d'intégration inter-fichiers séparée
- Décomposer les tâches ouvertes : d'abord cartographier la structure, puis construire un plan priorisé

## 1.7 État de session, reprise et fork

### Connaissances clés :
- `--resume <session-name>` pour poursuivre des sessions nommées
- `fork_session` pour créer des branches d'investigation indépendantes à partir d'un contexte partagé
- L'importance d'informer l'agent des changements de fichiers lors de la reprise de sessions
- Une nouvelle session avec un résumé structuré peut être plus fiable que la reprise avec des résultats obsolètes

### Compétences clés :
- Utiliser `--resume` pour poursuivre des sessions d'investigation nommées
- Utiliser `fork_session` pour comparer des approches en parallèle
- Choisir entre reprendre (contexte toujours à jour) ou démarrer une nouvelle session (résultats obsolètes)

---

# Domaine 2 : Conception d'outils et intégration MCP (18 %)

## 2.1 Concevoir des interfaces d'outils avec des descriptions claires

### Connaissances clés :
- Les descriptions d'outils sont le **mécanisme principal** qu'un LLM utilise pour sélectionner les outils ; des descriptions minimales conduisent à une sélection peu fiable
- L'importance d'inclure les formats d'entrée, des exemples de requêtes, les cas limites et les limites d'applicabilité
- Des descriptions ambiguës ou qui se chevauchent provoquent un mauvais routage
- La formulation du prompt système peut créer des associations involontaires avec les outils

### Compétences clés :
- Rédiger des descriptions qui distinguent clairement chaque outil d'alternatives similaires
- Renommer les outils pour éliminer le chevauchement fonctionnel (p. ex. `analyze_content` -> `extract_web_results`)
- Diviser les outils polyvalents en outils spécialisés avec des contrats d'entrée/sortie clairs

## 2.2 Implémenter des réponses d'erreur structurées pour les outils MCP

### Connaissances clés :
- Le drapeau `isError` dans les réponses des outils MCP
- La différence entre **erreurs transitoires** (timeouts), **erreurs de validation** (mauvaise entrée), **erreurs métier** (violations de politique) et **erreurs d'accès/permission**
- Les erreurs génériques (« Operation failed ») empêchent les bonnes décisions de récupération
- La différence entre erreurs réessayables et non réessayables

### Compétences clés :
- Renvoyer des métadonnées structurées telles que `errorCategory` (transient/validation/permission), `isRetryable` et un message lisible par un humain
- Utiliser `retryable: false` pour les violations de règles métier avec des explications claires destinées à l'utilisateur
- Effectuer une récupération locale dans les sous-agents pour les échecs transitoires ; ne propager que les erreurs qu'ils ne peuvent pas résoudre
- Distinguer les échecs d'accès (décision de réessai) des résultats vides valides (aucune correspondance)

## 2.3 Allouer les outils entre les agents et configurer `tool_choice`

### Connaissances clés :
- Trop d'outils par agent (p. ex. 18 au lieu de 4–5) **réduit** la fiabilité de la sélection d'outils
- Les agents disposant d'outils en dehors de leur spécialisation ont tendance à mal les utiliser
- Accès aux outils limité au périmètre : uniquement les outils pertinents pour le rôle plus un ensemble limité d'utilitaires inter-rôles
- `tool_choice` : `"auto"`, `"any"` et sélection forcée d'outil (`{"type": "tool", "name": "..."}`)

### Compétences clés :
- Restreindre l'ensemble d'outils de chaque sous-agent à ce qui est pertinent pour son rôle
- Remplacer les outils généraux par des alternatives contraintes (p. ex. `fetch_url` -> `load_document`)
- Utiliser `tool_choice: "any"` pour garantir un appel d'outil au lieu d'une réponse en texte
- Forcer un outil précis pour garantir l'ordre d'exécution

## 2.4 Intégrer les serveurs MCP dans Claude Code et les workflows d'agents

### Connaissances clés :
- Portée des serveurs MCP : projet (`.mcp.json`) pour les équipes vs utilisateur (`~/.claude.json`) pour les expériences
- Substitution de variables d'environnement dans `.mcp.json` (p. ex. `${GITHUB_TOKEN}`) pour la gestion des secrets
- Les outils de tous les serveurs MCP connectés sont découverts à la connexion et disponibles simultanément
- Les ressources MCP comme « catalogues de contenu » (résumés de tâches, schémas de base de données) pour réduire les appels d'outils exploratoires

### Compétences clés :
- Configurer les serveurs MCP partagés dans le `.mcp.json` du projet avec des tokens basés sur des variables d'environnement
- Garder les serveurs personnels/expérimentaux dans `~/.claude.json`
- Préférer les serveurs MCP communautaires aux serveurs personnalisés pour les intégrations standard

## 2.5 Sélectionner et appliquer les outils intégrés (Read, Write, Edit, Bash, Grep, Glob)

### Connaissances clés :
- **Grep** : rechercher dans le contenu des fichiers (noms de fonctions, messages d'erreur, imports)
- **Glob** : trouver des fichiers par motifs de nom/extension
- **Read/Write** : opérations sur fichier entier ; **Edit** : changements précis via des correspondances de texte uniques
- Si Edit échoue en raison de correspondances non uniques, se replier sur Read + Write

### Compétences clés :
- Utiliser Grep pour la recherche de contenu et Glob pour la découverte de fichiers par motifs
- Construire la compréhension de manière incrémentale : Grep les points d'entrée, puis Read pour tracer les flux
- Tracer l'utilisation des fonctions à travers les modules wrappers

---

# Domaine 3 : Configuration et workflows de Claude Code (20 %)

## 3.1 Configurer CLAUDE.md avec hiérarchie, portée et organisation modulaire

### Connaissances clés :
- Hiérarchie de CLAUDE.md : utilisateur (`~/.claude/CLAUDE.md`), projet (`.claude/CLAUDE.md` ou `CLAUDE.md` racine) et niveau répertoire (CLAUDE.md dans les sous-répertoires)
- Les paramètres au niveau utilisateur ne s'appliquent qu'à un seul utilisateur et ne sont pas partagés via le VCS
- Syntaxe `@path` pour référencer des fichiers externes (p. ex. `@./standards/coding-style.md`) afin de modulariser CLAUDE.md
- Le répertoire `.claude/rules/` pour des fichiers de règles ciblés par thème au lieu d'un CLAUDE.md monolithique
- Les règles d'autorisation dans les fichiers de paramètres (`permissions.allow` / `ask` / `deny`, évaluées deny → ask → allow) et les hooks de Claude Code (`PreToolUse`, `PostToolUse`) imposent ce que CLAUDE.md ne peut que demander

### Compétences clés :
- Diagnostiquer les problèmes de hiérarchie (un nouveau membre de l'équipe manque les instructions parce qu'elles sont au niveau utilisateur au lieu du niveau projet)
- Utiliser `@path` (p. ex. `@./standards/testing.md`) pour inclure sélectivement des normes dans le CLAUDE.md de chaque package
- Diviser un grand CLAUDE.md en plusieurs fichiers `.claude/rules/` (testing.md, api-conventions.md, deployment.md)
- Choisir entre CLAUDE.md (une préférence), une règle d'autorisation (une interdiction) et un hook (une action qui doit s'exécuter à chaque fois)

## 3.2 Créer et configurer des commandes slash personnalisées et des Skills

### Connaissances clés :
- **Commandes de projet** dans `.claude/commands/` (partagées via le VCS) vs **commandes utilisateur** dans `~/.claude/commands/`
- Skills dans `.claude/skills/` avec frontmatter `SKILL.md` : `context: fork`, `allowed-tools`, `argument-hint`
- `context: fork` exécute le skill dans un contexte de sous-agent isolé afin qu'il ne pollue pas la session principale
- Les variantes personnelles de skills peuvent vivre dans `~/.claude/skills/` sous des noms différents

### Compétences clés :
- Stocker les commandes slash de projet dans `.claude/commands/` pour que toute l'équipe en bénéficie
- Utiliser `context: fork` pour isoler les skills à sortie verbeuse
- Utiliser `allowed-tools` pour restreindre les outils qu'un skill peut utiliser
- Utiliser `argument-hint` pour inviter les développeurs à fournir les paramètres requis

## 3.3 Utiliser des règles spécifiques au chemin pour le chargement conditionnel de conventions

### Connaissances clés :
- Les fichiers `.claude/rules/` peuvent inclure un frontmatter YAML `paths` pour activer les règles selon des motifs glob
- Les règles à portée de chemin se chargent **uniquement** lors de l'édition de fichiers correspondants, économisant contexte et tokens
- Les règles à base de glob peuvent être préférables au CLAUDE.md de niveau répertoire lorsque les conventions s'appliquent à de nombreux répertoires (p. ex. les tests)

### Compétences clés :
- Créer des fichiers `.claude/rules/` avec `paths: ["terraform/**/*"]` pour ne charger que lors du travail sur les fichiers correspondants
- Utiliser des motifs glob (`**/*.test.tsx`) pour appliquer les conventions par type de fichier, quel que soit l'emplacement
- Préférer les règles spécifiques au chemin au CLAUDE.md de niveau répertoire lorsque les conventions s'étendent à toute la base de code

## 3.4 Décider quand utiliser le mode planification vs l'exécution directe

### Connaissances clés :
- **Mode planification** : pour les tâches complexes avec des changements importants, plusieurs approches viables et des décisions architecturales
- **Exécution directe** : pour les changements simples et bien compris (p. ex. ajouter une seule validation)
- Le mode planification permet une exploration sûre de la base de code avant d'apporter des modifications
- Le sous-agent Explore isole la sortie verbeuse de découverte

### Compétences clés :
- Utiliser le mode planification pour les tâches aux conséquences architecturales (microservices, migrations touchant plus de 45 fichiers)
- Utiliser l'exécution directe pour les corrections avec une trace de pile claire et un seul fichier
- Utiliser le sous-agent Explore pour éviter l'épuisement de la fenêtre de contexte dans les tâches multi-phases
- Combiner les approches : planifier pour la découverte, puis exécuter pour l'implémentation

## 3.5 Raffinement itératif pour une amélioration progressive

### Connaissances clés :
- Des exemples concrets entrée/sortie sont le moyen le plus efficace de communiquer les attentes
- **Itération guidée par les tests** : écrire les tests d'abord, puis itérer en fonction des échecs
- Le modèle « entretien » : Claude pose des questions pour faire émerger des considérations de conception non évidentes
- Quand fournir tous les problèmes en un seul message (interdépendants) vs séquentiellement (indépendants)

### Compétences clés :
- Fournir 2 à 3 exemples concrets entrée/sortie pour clarifier les exigences de transformation
- Construire des ensembles de tests avec comportement attendu, cas limites et exigences de performance avant l'implémentation
- Utiliser le modèle d'entretien pour faire émerger les aspects de conception (invalidation de cache, modes de défaillance)
- Fournir des cas de test concrets avec des entrées d'exemple et des sorties attendues pour les cas limites

## 3.6 Intégrer Claude Code dans les pipelines CI/CD

### Connaissances clés :
- Le drapeau `-p` (ou `--print`) pour le mode non interactif dans les pipelines automatisés
- `--output-format json` et `--json-schema` pour une sortie structurée en CI
- CLAUDE.md fournit le contexte du projet (normes de test, critères de revue) pour Claude Code déclenché en CI
- **Isolation du contexte de session** : la même session qui a généré le code est moins efficace pour le réviser qu'une instance indépendante
- `--max-turns` et `--max-budget-usd` encadrent les exécutions sans surveillance ; `--system-prompt` remplace le prompt par défaut, `--append-system-prompt` s'y ajoute
- `REVIEW.md` : instructions du dépôt réservées à la revue de code, lues depuis la branche de base

### Compétences clés :
- Exécuter Claude Code en CI avec `-p` pour éviter de bloquer sur une entrée interactive
- Utiliser `--output-format json` + `--json-schema` pour des résultats structurés (p. ex. commentaires inline sur la PR)
- Inclure les résultats de revue antérieurs lors d'une nouvelle exécution après de nouveaux commits (ne signaler que les problèmes nouveaux/non corrigés)
- Documenter les normes de test et les fixtures disponibles dans CLAUDE.md pour améliorer la qualité de la génération de tests
- Inclure les fichiers de test existants dans le contexte lors de la génération de nouveaux tests pour éviter la duplication et garder un style cohérent
- Plafonner les exécutions CI avec `--max-turns` et `--max-budget-usd`
- Placer les règles propres à la revue dans `REVIEW.md` et garder les conventions générales dans CLAUDE.md

---

# Domaine 4 : Ingénierie de prompts et sortie structurée (20 %)

## 4.1 Concevoir des prompts avec des critères explicites pour améliorer la précision

### Connaissances clés :
- Les critères explicites sont plus efficaces que les instructions vagues (p. ex. « signaler les commentaires uniquement lorsqu'ils contredisent le code » vs « vérifier l'exactitude des commentaires »)
- Un guidage générique comme « sois plus conservateur » fonctionne moins bien que des critères catégoriels concrets
- L'effet des faux positifs sur la confiance des développeurs : des taux de faux positifs élevés dans certaines catégories sapent la confiance dans les catégories précises

### Compétences clés :
- Définir des critères de revue : ce qu'il faut signaler (bugs, sécurité) vs ce qu'il faut ignorer (style mineur)
- Désactiver temporairement les catégories à taux de faux positifs élevés
- Définir des critères de gravité explicites avec des exemples de code pour chaque niveau

## 4.2 Utiliser le prompting few-shot pour améliorer la cohérence de la sortie

### Connaissances clés :
- Les exemples few-shot sont la méthode la plus efficace pour produire une sortie cohérente, bien formatée et exploitable
- Le few-shot peut démontrer la gestion des cas ambigus (sélection d'outil, lacunes dans la couverture de test)
- Le few-shot aide le modèle à généraliser à de nouveaux motifs plutôt que de simplement répéter les valeurs par défaut
- Le few-shot peut réduire les hallucinations dans les tâches d'extraction

### Compétences clés :
- Fournir 2 à 4 exemples ciblés pour les scénarios ambigus avec une justification
- Inclure des exemples few-shot qui démontrent le format de sortie (emplacement, problème, gravité, correction suggérée)
- Fournir des exemples qui distinguent les motifs de code acceptables des vrais problèmes
- Fournir des exemples d'extraction correcte à partir de documents de structures différentes

## 4.3 Imposer une sortie structurée avec `tool_use` et des schémas JSON

### Connaissances clés :
- `tool_use` avec des schémas JSON est le moyen le plus fiable de garantir une sortie conforme au schéma et d'éliminer les erreurs de syntaxe JSON
- Avec `tool_choice: "auto"` le modèle peut renvoyer du texte ; avec `"any"` il doit appeler un outil ; la sélection forcée choisit un outil précis
- Les schémas JSON stricts éliminent les erreurs de syntaxe mais n'empêchent pas les erreurs sémantiques (les totaux ne correspondent pas ; valeurs dans les mauvais champs)
- Conception de schéma : champs requis vs optionnels ; enums avec « other » plus une chaîne de détail pour l'extensibilité

### Compétences clés :
- Définir des outils d'extraction avec des schémas JSON et analyser les données depuis les résultats `tool_use`
- Utiliser `tool_choice: "any"` pour garantir une sortie structurée lorsque plusieurs schémas existent
- Forcer un appel d'outil précis : `tool_choice: {"type": "tool", "name": "extract_metadata"}`
- Rendre les champs optionnels/nullable lorsque la source peut ne pas contenir d'information, afin d'éviter d'inventer des valeurs
- Utiliser des valeurs d'enum comme `"unclear"` et `"other"` plus des champs de détail pour une catégorisation extensible

## 4.4 Implémenter validation, nouvelles tentatives et boucles de feedback pour la qualité de l'extraction

### Connaissances clés :
- Nouvelle tentative avec feedback d'erreur : inclure des erreurs de validation concrètes dans le prompt de réessai pour guider les corrections
- Les nouvelles tentatives sont inefficaces lorsque l'information est tout simplement absente de la source
- Conception de la boucle de feedback : suivre le motif qui a déclenché une détection (`detected_pattern`)
- Erreurs sémantiques (les totaux ne se réconcilient pas) vs erreurs de syntaxe (traitées par `tool_use`)

### Compétences clés :
- Prompts de suivi avec le document original, une extraction incorrecte et des erreurs de validation précises
- Identifier quand une nouvelle tentative sera inefficace (l'info requise est uniquement dans un document externe)
- Inclure des champs `detected_pattern` dans les détections pour analyser les faux positifs
- Concevoir l'auto-correction en extrayant à la fois `calculated_total` et `stated_total` pour détecter les écarts

## 4.5 Concevoir des stratégies de traitement par lots efficaces

### Connaissances clés :
- Message Batches API : 50 % d'économies, fenêtre de traitement jusqu'à 24 heures, aucune garantie de SLA de latence
- Le traitement par lots convient aux tâches non bloquantes (rapports de nuit, audits) et non aux tâches bloquantes (vérifications avant fusion)
- La Batch API ne prend pas en charge les appels d'outils multi-tours au sein d'une seule requête
- Les champs `custom_id` corrèlent requête/réponse au sein des lots

### Compétences clés :
- Utiliser l'API synchrone pour les vérifications bloquantes ; utiliser la Batch API pour les charges de travail de nuit/hebdomadaires
- Planifier la cadence de soumission des lots selon les besoins de SLA (p. ex. fenêtres de 4 heures pour une garantie de 30 heures avec un traitement de 24 heures)
- Gérer les échecs en ne re-soumettant que les documents échoués (identifiés par `custom_id`)
- Itérer sur les prompts à l'aide d'un échantillon avant d'exécuter un traitement à grande échelle

## 4.6 Concevoir des architectures de revue multi-instances et multi-passes

### Connaissances clés :
- Limites de l'auto-revue : le modèle conserve son contexte de raisonnement et est moins enclin à remettre en question ses propres décisions
- Les instances de revue indépendantes (sans contexte de génération) détectent mieux les problèmes subtils
- Revue multi-passes : analyse locale par fichier plus une passe d'intégration inter-fichiers pour éviter la dilution de l'attention

### Compétences clés :
- Utiliser une deuxième instance Claude indépendante pour réviser les changements sans contexte de génération
- Diviser les revues multi-fichiers en passes par fichier plus des passes d'intégration pour l'analyse des flux de données inter-fichiers
- Utiliser des passes de vérification avec confiance auto-évaluée pour router les revues de manière calibrée

---

# Domaine 5 : Gestion du contexte et fiabilité (15 %)

## 5.1 Gérer le contexte de conversation pour préserver les informations critiques

### Connaissances clés :
- Risques du résumé progressif : les valeurs numériques, les pourcentages et les dates sont condensés en résumés vagues
- Effet « perdu au milieu » : les modèles traitent de manière fiable le début et la fin des longues entrées, mais peuvent manquer des conclusions du milieu
- Les sorties d'outils peuvent s'accumuler dans le contexte de manière disproportionnée par rapport à leur pertinence (plus de 40 champs alors que 5 sont nécessaires)
- L'importance d'envoyer l'historique complet de la conversation dans les requêtes API ultérieures
- Fenêtres glissantes sur l'historique de la conversation et les résultats récupérés : garder les derniers tours en entier, résumer ou supprimer les plus anciens
- Les définitions d'outils occupent aussi du contexte : le nom, la description et le schéma de chaque outil sont envoyés avec chaque requête

### Compétences clés :
- Extraire les faits transactionnels dans un bloc persistant « case facts » en dehors de l'historique résumé
- Réduire les sorties d'outils verbeuses aux champs pertinents
- Placer les conclusions clés au début des données agrégées avec des en-têtes de section explicites
- Exiger des sous-agents qu'ils incluent des métadonnées (dates, sources) dans les sorties structurées
- Ne donner à un agent que les outils dont sa tâche a besoin, pour économiser du contexte et améliorer la sélection des outils

## 5.2 Concevoir des modèles d'escalade efficaces et résoudre l'ambiguïté

### Connaissances clés :
- Déclencheurs d'escalade appropriés : demande explicite d'un humain, lacunes/exceptions de politique, incapacité à progresser
- Escalade immédiate (demande explicite) vs tentative de résolution (dans le périmètre de l'agent)
- L'analyse de sentiment et les auto-évaluations de confiance du modèle sont des indicateurs peu fiables de la complexité d'un cas
- Plusieurs correspondances client nécessitent de demander des identifiants supplémentaires, pas une supposition heuristique

### Compétences clés :
- Critères d'escalade explicites avec exemples few-shot dans le prompt système
- Exécuter immédiatement les demandes explicites d'un humain sans investigation supplémentaire
- Escalader lorsque la politique est ambiguë ou muette pour une demande précise
- Demander des identifiants supplémentaires lorsque les résultats d'outils contiennent plusieurs correspondances

## 5.3 Implémenter des stratégies de propagation d'erreurs dans les systèmes multi-agents

### Connaissances clés :
- Un contexte d'erreur structuré (type d'échec, requête, résultats partiels, alternatives) permet une récupération plus intelligente par le coordinateur
- Distinguer les échecs d'accès (les timeouts nécessitent une décision de réessai) des résultats vides valides (aucune correspondance)
- Les statuts d'erreur génériques (« recherche indisponible ») cachent un contexte précieux au coordinateur
- La suppression silencieuse ou l'abandon de tout le workflow sur un seul échec sont tous deux des anti-modèles

### Compétences clés :
- Renvoyer un contexte d'erreur structuré : type d'échec, ce qui a été tenté, résultats partiels, alternatives possibles
- Distinguer les échecs d'accès des résultats vides valides
- Effectuer une récupération locale dans les sous-agents pour les échecs transitoires ; ne propager que les erreurs non récupérables avec les résultats partiels
- Annoter la couverture dans la synthèse : ce qui est bien étayé vs là où subsistent des lacunes

## 5.4 Gérer efficacement le contexte lors de l'investigation de grandes bases de code

### Connaissances clés :
- Dégradation du contexte dans les longues sessions : le modèle commence à produire des réponses instables et à se référer à des « motifs typiques » au lieu de classes spécifiques
- Les fichiers bloc-notes préservent les conclusions clés au-delà des frontières de contexte
- La délégation aux sous-agents isole la sortie verbeuse de découverte
- La persistance d'état structurée permet la reprise après panne

### Compétences clés :
- Engendrer des sous-agents pour des questions précises tout en gardant la coordination de haut niveau dans l'agent principal
- Utiliser des fichiers bloc-notes pour stocker les conclusions clés et les référencer plus tard
- Résumer les conclusions clés avant d'engendrer les sous-agents de la phase suivante
- Utiliser `/compact` pour réduire l'utilisation du contexte lors des longues investigations

## 5.5 Concevoir des workflows avec supervision humaine et calibrage de la confiance

### Connaissances clés :
- Les métriques agrégées (p. ex. 97 % de précision globale) peuvent masquer de mauvaises performances sur des types de documents ou des champs spécifiques
- L'échantillonnage aléatoire stratifié mesure les taux d'erreur dans les extractions à confiance élevée
- Calibrage de la confiance au niveau du champ à l'aide d'ensembles de validation étiquetés
- Valider la précision par type de document et par segment de champ avant d'automatiser

### Compétences clés :
- Implémenter un échantillonnage aléatoire stratifié pour détecter de nouveaux motifs d'erreur
- Analyser la précision par type de document et par champ pour valider une performance stable
- Produire des scores de confiance au niveau du champ et calibrer les seuils de revue à l'aide de données étiquetées
- Router les extractions à faible confiance ou à source ambiguë vers une revue humaine

## 5.6 Préserver la provenance et gérer l'incertitude dans la synthèse multi-sources

### Connaissances clés :
- L'attribution est perdue lors du résumé si l'on ne préserve pas les correspondances « affirmation → source »
- Les correspondances structurées doivent être préservées lors de l'agrégation
- Gérer les statistiques contradictoires en annotant les conflits avec leur attribution plutôt qu'en choisissant arbitrairement une valeur
- Inclure les dates de publication/collecte pour éviter de lire à tort les différences temporelles comme des contradictions

### Compétences clés :
- Exiger des sous-agents qu'ils produisent des correspondances « affirmation → source » (URL, nom du document, citations)
- Structurer les rapports pour séparer les conclusions stables des conclusions contestées
- Préserver les valeurs contradictoires avec des annotations et les transmettre au coordinateur pour réconciliation
- Inclure les dates de publication pour une interprétation temporelle correcte
- Rendre le contenu par type : données financières en tableaux, actualités en prose, conclusions techniques en listes structurées

---

# Exercices pratiques

## Exercice 1 : Agent multi-outils avec logique d'escalade

**Objectif :** Concevoir une boucle d'agent avec intégration d'outils, gestion d'erreurs structurée et escalade.

**Étapes :**
1. Définir 3 à 4 outils MCP avec des descriptions détaillées (inclure deux outils similaires pour tester la sélection d'outils)
2. Implémenter une boucle d'agent vérifiant `stop_reason` (`"tool_use"` / `"end_turn"`)
3. Ajouter des réponses d'erreur structurées : `errorCategory`, `isRetryable`, description
4. Implémenter un hook d'interception qui bloque les opérations au-dessus d'un seuil et route vers l'escalade
5. Tester avec des demandes à multiples facettes

**Domaines :** 1 (Architecture d'agents), 2 (Outils et MCP), 5 (Contexte et fiabilité)

---

## Exercice 2 : Configurer Claude Code pour le développement en équipe

**Objectif :** Configurer CLAUDE.md, des commandes personnalisées, des règles spécifiques au chemin et des serveurs MCP.

**Étapes :**
1. Créer un CLAUDE.md de niveau projet avec des normes universelles
2. Créer des fichiers `.claude/rules/` avec frontmatter YAML pour différentes zones de code (`paths: ["src/api/**/*"]`, `paths: ["**/*.test.*"]`)
3. Créer un skill de projet sous `.claude/skills/` avec `context: fork` et `allowed-tools`
4. Configurer un serveur MCP dans `.mcp.json` avec des variables d'environnement + une surcharge personnelle dans `~/.claude.json`
5. Tester le mode planification vs l'exécution directe sur des tâches de complexité différente

**Domaines :** 3 (Configuration de Claude Code), 2 (Outils et MCP)

---

## Exercice 3 : Pipeline d'extraction de données structurées

**Objectif :** Schémas JSON, `tool_use` pour la sortie structurée, boucles de validation/nouvelle tentative, traitement par lots.

**Étapes :**
1. Définir un outil d'extraction avec un schéma JSON (champs requis/optionnels, enums avec « other », champs nullable)
2. Construire une boucle de validation : en cas d'erreur, réessayer avec le document, l'extraction incorrecte et l'erreur de validation précise
3. Ajouter des exemples few-shot pour des documents de structures différentes
4. Utiliser le traitement par lots via la Message Batches API : 100 documents, gérer les échecs via `custom_id`
5. Router vers les humains : scores de confiance au niveau du champ, analyse par type de document

**Domaines :** 4 (Ingénierie de prompts), 5 (Contexte et fiabilité)

---

## Exercice 4 : Concevoir et déboguer un pipeline de recherche multi-agents

**Objectif :** Orchestration de sous-agents, passage de contexte, propagation d'erreurs, synthèse avec suivi des sources.

**Étapes :**
1. Un coordinateur avec 2+ sous-agents (`allowedTools` inclut `"Agent"`, appelé `"Task"` dans le guide de l'examen ; le contexte est passé explicitement dans les prompts)
2. Exécuter les sous-agents en parallèle via plusieurs appels `Task` dans une seule réponse
3. Exiger une sortie de sous-agent structurée : affirmation, citation, URL de la source, date de publication
4. Simuler un timeout de sous-agent : renvoyer un contexte d'erreur structuré au coordinateur et continuer avec des résultats partiels
5. Tester avec des données contradictoires : préserver les deux valeurs avec attribution ; séparer les conclusions confirmées des conclusions contestées

**Domaines :** 1 (Architecture d'agents), 2 (Outils et MCP), 5 (Contexte et fiabilité)

---

# Annexe : Technologies et concepts

| Technologie | Aspects clés |
|---|---|
| **Claude Agent SDK** | AgentDefinition, boucles d'agent, `stop_reason`, hooks (PostToolUse), engendrement de sous-agents via Task (désormais l'outil Agent), `allowedTools` |
| **Model Context Protocol (MCP)** | Serveurs MCP, outils, ressources, `isError`, descriptions d'outils, `.mcp.json`, variables d'environnement |
| **Claude Code** | Hiérarchie CLAUDE.md, `.claude/rules/` avec motifs glob, `.claude/commands/`, `.claude/skills/` avec SKILL.md, mode planification, `/compact`, `--resume`, `fork_session`, règles d'autorisation, hooks dans les paramètres, `REVIEW.md` |
| **Claude Code CLI** | `-p` / `--print` pour le mode non interactif, `--output-format json`, `--json-schema`, `--max-turns`, `--max-budget-usd`, `--system-prompt`, `--append-system-prompt`, `--fork-session` |
| **Claude API** | `tool_use` avec schémas JSON, `tool_choice` ("auto"/"any"/forcé/"none"), `stop_reason`, `max_tokens`, prompts système |
| **Message Batches API** | 50 % d'économies, fenêtre jusqu'à 24 heures, `custom_id`, pas d'appels d'outils multi-tours |
| **JSON Schema** | Requis vs optionnel, champs nullable, types enum, "other" + détail, mode strict |
| **Pydantic** | Validation de schéma, erreurs sémantiques, boucles validation/nouvelle tentative |
| **Outils intégrés** | Read, Write, Edit, Bash, Grep, Glob — objectif et critères de sélection |
| **Prompting few-shot** | Exemples ciblés pour situations ambiguës, généralisation à de nouveaux motifs |
| **Chaînage de prompts** | Décomposition séquentielle en passes ciblées |
| **Fenêtre de contexte** | Budgets de tokens, résumé progressif, « perdu au milieu », fichiers bloc-notes, fenêtres glissantes, taille des définitions d'outils |
| **Gestion des sessions** | Reprise, `fork_session`, sessions nommées, isolation du contexte |
| **Calibrage de la confiance** | Scoring au niveau du champ, calibrage sur ensembles étiquetés, échantillonnage stratifié |

---

# Sujets hors périmètre

Les sujets adjacents suivants ne seront **PAS** à l'examen :

- Fine-tuning des modèles Claude ou entraînement de modèles personnalisés
- Authentification, facturation ou gestion de compte de la Claude API
- Implémentation détaillée dans des langages de programmation ou frameworks spécifiques (au-delà de ce qui est nécessaire pour la configuration d'outils/schémas)
- Déploiement ou hébergement de serveurs MCP (infrastructure, réseau, orchestration de conteneurs)
- Architecture interne de Claude, processus d'entraînement ou poids du modèle
- Constitutional AI, RLHF ou méthodologies d'entraînement à la sécurité
- Modèles d'embedding ou détails d'implémentation de bases de données vectorielles
- Computer use (automatisation du navigateur, interaction avec le bureau)
- Capacités d'analyse d'images (Vision)
- API de streaming ou server-sent events
- Limitation de débit (rate limiting), quotas ou calculs détaillés de coût d'API
- OAuth, rotation de clés d'API ou détails de protocole d'authentification
- Configurations spécifiques aux fournisseurs cloud (AWS, GCP, Azure)
- Benchmarks de performance ou métriques de comparaison de modèles
- Détails d'implémentation de la mise en cache de prompts (au-delà de savoir qu'elle existe)
- Algorithmes de comptage de tokens ou spécificités de la tokenisation

---

# Recommandations de préparation

1. **Construire un agent avec le Claude Agent SDK** — implémenter une boucle d'agent complète avec appel d'outils, gestion d'erreurs et gestion des sessions. Pratiquer les sous-agents et le passage explicite de contexte.

2. **Configurer Claude Code pour un vrai projet** — utiliser la hiérarchie CLAUDE.md, les règles spécifiques au chemin dans `.claude/rules/`, les skills avec `context: fork` et `allowed-tools`, et l'intégration de serveurs MCP.

3. **Concevoir et tester des outils MCP** — rédiger des descriptions qui différencient les outils similaires, renvoyer des erreurs structurées avec catégories et drapeaux de nouvelle tentative, et tester face à des demandes utilisateur ambiguës.

4. **Construire un pipeline d'extraction de données** — utiliser `tool_use` avec des schémas JSON, des boucles de validation/nouvelle tentative, des champs optionnels/nullable et le traitement par lots via la Message Batches API.

5. **Pratiquer l'ingénierie de prompts** — ajouter des exemples few-shot pour les scénarios ambigus, des critères de revue explicites et des architectures multi-passes pour les grandes revues de code.

6. **Étudier les modèles de gestion du contexte** — extraire les faits des sorties verbeuses, utiliser des fichiers bloc-notes et déléguer la découverte aux sous-agents pour gérer les limites de contexte.

7. **Comprendre l'escalade et l'intervention humaine** — quand escalader (lacunes de politique, demande explicite de l'utilisateur, incapacité à progresser) et les workflows de routage basés sur la confiance.

8. **Passer un examen blanc** avant le vrai. Il utilise les mêmes scénarios et le même format.

---

<!-- claude-guides-cta -->
> **Entraînez-vous en ligne :** questions d'entraînement gratuites et examens blancs chronométrés pour les cinq certifications Claude sur [claude-guides.com](https://claude-guides.com/fr/?utm_source=github&utm_medium=study_guide&utm_campaign=guide_fr)
