# Certificação Claude Certified Architect — Foundations

## Guia de Estudos (Baseado no Guia Oficial do Exame)

<!-- claude-guides-cta -->
> **Pratique online:** questões gratuitas e simulados cronometrados para as cinco certificações Claude em [claude-guides.com](https://claude-guides.com/pt-br/?utm_source=github&utm_medium=study_guide&utm_campaign=guide_pt-br)

---

## Introdução

A certificação **Claude Certified Architect — Foundations** confirma que um especialista é capaz de tomar decisões fundamentadas de arquitetura (*trade-offs*) ao implementar soluções reais baseadas no Claude. O exame avalia conhecimentos fundamentais sobre o Claude Code, o Claude Agent SDK, a API do Claude e o Model Context Protocol (MCP) — as tecnologias centrais para a criação de aplicações em produção com o Claude.

As questões do exame são baseadas em cenários reais da indústria: construção de sistemas agênticos para suporte ao cliente, design de pipelines de pesquisa multi-agente, integração do Claude Code em CI/CD, criação de ferramentas de produtividade para desenvolvedores e extração de dados estruturados a partir de documentos não estruturados.

---

## Candidato-Alvo

O candidato ideal é um **arquiteto de soluções** (*solution architect*) que projeta e coloca em produção aplicações com o Claude. Você deve ter pelo menos 6 meses de experiência prática com:

- **Claude Agent SDK** — orquestração multi-agente, delegação para subagentes, integração de ferramentas (*tools*), *lifecycle hooks*
- **Claude Code** — CLAUDE.md, servidores MCP, Agent Skills, modo de planejamento (*planning mode*)
- **Model Context Protocol (MCP)** — ferramentas e recursos (*resources*) para integração de backend
- **Engenharia de prompts** — esquemas JSON, exemplos *few-shot*, templates de extração de dados
- **Janelas de contexto** — trabalho com documentos longos, passagem de contexto entre múltiplos agentes
- **Pipelines de CI/CD** — revisão automatizada de código, geração de testes
- **Escalação e confiabilidade** — tratamento de erros, intervenção humana (*human-in-the-loop*)

---

## Formato do Exame

| Parâmetro | Valor |
|---|---|
| Tipo de questão | Múltipla escolha (1 correta entre 4 opções) |
| Pontuação | Escala de 100 a 1000, nota de corte **720** |
| Penalidade por erro | Nenhuma (responda a todas as questões!) |
| Cenários | 4 de 6 possíveis (selecionados aleatoriamente) |

---

## Conteúdo do Exame: 5 Domínios

| Domínio | Peso |
|---|---|
| 1. Arquitetura e orquestração de agentes | **27%** |
| 2. Design de ferramentas e integração com MCP | **18%** |
| 3. Configuração e fluxos de trabalho do Claude Code | **20%** |
| 4. Engenharia de prompts e saída estruturada | **20%** |
| 5. Gerenciamento de contexto e confiabilidade | **15%** |

---

## Cenários do Exame

### Cenário 1: Agente de Suporte ao Cliente
Você constrói um agente para lidar com devoluções, disputas de cobrança e problemas de conta usando o Claude Agent SDK. O agente utiliza ferramentas MCP (`get_customer`, `lookup_order`, `process_refund`, `escalate_to_human`). O objetivo é atingir mais de 80% de resolução no primeiro contato com escalação adequada.

### Cenário 2: Geração de Código com o Claude Code
Você utiliza o Claude Code para acelerar o desenvolvimento: geração de código, refatoração, depuração, documentação. Você precisa integrá-lo com comandos *slash* customizados e configurações no CLAUDE.md, além de entender quando usar o modo de planejamento.

### Cenário 3: Sistema de Pesquisa Multi-Agente
Um agente coordenador delega tarefas para subagentes especializados: pesquisa web, análise de documentos, síntese e geração de relatórios. O sistema deve produzir relatórios completos com citações de fontes.

### Cenário 4: Ferramentas de Produtividade para Desenvolvedores
O agente ajuda engenheiros a explorar bases de código desconhecidas, gerar código *boilerplate* e automatizar tarefas rotineiras. Ferramentas nativas (Read, Write, Bash, Grep, Glob) e servidores MCP são utilizados.

### Cenário 5: Claude Code para Integração Contínua (CI/CD)
Integre o Claude Code em um pipeline de CI/CD para revisões automatizadas de código, geração de testes e feedback em *pull requests*. Prompts devem ser projetados para minimizar falsos positivos.

### Cenário 6: Extração de Dados Estruturados
O sistema extrai informações de documentos não estruturados, valida saídas com esquemas JSON e mantém alta precisão. Deve tratar corretamente casos de borda (*edge cases*).

---

# Documentação Oficial

| Recurso | URL |
|---|---|
| **Claude API — Messages** | https://platform.claude.com/docs/en/api/messages |
| **Claude API — Tool Use** | https://platform.claude.com/docs/en/agents-and-tools/tool-use/overview |
| **Claude API — Message Batches** | https://platform.claude.com/docs/en/build-with-claude/batch-processing |
| **Claude Agent SDK — Visão Geral** | https://code.claude.com/docs/en/agent-sdk/overview |
| **Claude Agent SDK — Hooks** | https://code.claude.com/docs/en/agent-sdk/hooks |
| **Claude Agent SDK — Subagentes** | https://code.claude.com/docs/en/agent-sdk/subagents |
| **Claude Agent SDK — Sessões** | https://code.claude.com/docs/en/agent-sdk/sessions |
| **Model Context Protocol (MCP)** | https://modelcontextprotocol.io/ |
| **MCP — Ferramentas (Tools)** | https://modelcontextprotocol.io/specification/2026-07-28/server/tools |
| **MCP — Recursos (Resources)** | https://modelcontextprotocol.io/specification/2026-07-28/server/resources |
| **MCP — Servidores (Servers)** | https://modelcontextprotocol.io/docs/learn/server-concepts |
| **Claude Code — Documentação** | https://code.claude.com/docs/en/overview |
| **Claude Code — CLAUDE.md e Memória** | https://code.claude.com/docs/en/memory |
| **Claude Code — Skills (incl. comandos slash)** | https://code.claude.com/docs/en/skills |
| **Claude Code — Hooks** | https://code.claude.com/docs/en/hooks |
| **Claude Code — Sub-agentes** | https://code.claude.com/docs/en/sub-agents |
| **Claude Code — Integração com MCP** | https://code.claude.com/docs/en/mcp |
| **Claude Code — GitHub Actions CI/CD** | https://code.claude.com/docs/en/github-actions |
| **Claude Code — GitLab CI/CD** | https://code.claude.com/docs/en/gitlab-ci-cd |
| **Claude Code — Headless (modo não interativo)** | https://code.claude.com/docs/en/headless |
| **Guia de Engenharia de Prompts** | https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/overview |
| **Pensamento Estendido (Extended Thinking)** | https://platform.claude.com/docs/en/build-with-claude/extended-thinking |
| **Anthropic Cookbook (exemplos de código)** | https://github.com/anthropics/anthropic-cookbook |

---

# PARTE I: FUNDAMENTOS TEÓRICOS

Esta parte cobre toda a teoria necessária para passar no exame com sucesso. O material é organizado por tecnologias e conceitos em vez de domínios de exame — isso ajuda a construir uma compreensão mais profunda de cada tópico.

---

# Capítulo 1: API do Claude — Fundamentos da Interação com o Modelo

> Documentação: [Messages API](https://platform.claude.com/docs/en/api/messages) | [Prompt Engineering](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/overview)

## 1.1 Estrutura de Requisição da API

A API do Claude segue um modelo de requisição-resposta. Cada requisição para a Messages API do Claude inclui:

```json
{
  "model": "claude-sonnet-4-6",
  "max_tokens": 1024,
  "system": "Você é um assistente prestativo.",
  "messages": [
    {"role": "user", "content": "Olá!"},
    {"role": "assistant", "content": "Olá! Como posso ajudar?"},
    {"role": "user", "content": "Como você está?"}
  ],
  "tools": [...],
  "tool_choice": {"type": "auto"}
}
```

**Campos principais:**
- `model` — seleção do modelo (`claude-opus-5-6`, `claude-sonnet-5-6`, `claude-haiku-5-5`)
- `max_tokens` — número máximo de tokens na resposta
- `system` — o prompt do sistema (define o comportamento do modelo)
- `messages` — histórico da conversa (**você deve enviar o histórico completo** para manter a coerência)
- `tools` — definições das ferramentas disponíveis
- `tool_choice` — estratégia de seleção de ferramentas

## 1.2 Papéis de Mensagem (Roles)

O array `messages` utiliza dois papéis conversacionais mais um papel instrucional:
- `user` — mensagens do usuário, incluindo resultados de ferramentas (enviados como um bloco de conteúdo `tool_result` dentro de uma mensagem com papel `user`, e não como um papel `tool` separado)
- `assistant` — respostas do modelo (incluídas ao enviar o histórico), incluindo requisições de uso de ferramentas (blocos de conteúdo `tool_use`)
- `system` — pode ser definido via campo de nível superior `system` (aplica-se a partir do primeiro turno) ou *inline* em `messages` como `{"role": "system", ...}` (aplica-se a partir daquele ponto em diante, sujeito a regras de posicionamento — veja abaixo)

Resultados de ferramentas não são enviados sob o papel `"tool"`. Eles são enviados em uma mensagem de papel `user` cujo conteúdo inclui um bloco `tool_result`:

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

O papel `system` também pode aparecer diretamente no array `messages`, e não apenas pelo parâmetro `system` no nível superior. Isso serve para adicionar instruções no meio da conversa sem invalidar o prefixo em cache do campo `system` superior. Há regras de posicionamento específicas:
- Deve seguir imediatamente um turno de `user` (incluindo turnos com blocos `tool_result`) ou um turno de `assistant` que termina em uso de ferramenta no servidor.
- Deve anteceder um turno de `assistant` ou encerrar o array.
- Não pode ficar entre um bloco `tool_use` e seu respectivo `tool_result` — fazer isso retorna um erro 400.
- Mensagens `system` posteriores (mesmo no meio da conversa) têm precedência sobre mensagens anteriores e sobre o campo `system` superior para os turnos seguintes.

**Criticamente importante:** em toda requisição à API, você deve enviar o **histórico completo da conversa**. O modelo não persiste estado entre requisições — cada chamada é independente.

## 1.3 O Campo `stop_reason` na Resposta

A resposta da API do Claude inclui o campo `stop_reason`, que indica o motivo pelo qual o modelo parou de gerar texto:

| Valor | Descrição | Ação |
|---|---|---|
| `"end_turn"` | O modelo finalizou sua resposta | Exibe o resultado ao usuário |
| `"tool_use"` | O modelo deseja chamar uma ferramenta | Executa a ferramenta e retorna o resultado |
| `"max_tokens"` | Limite de tokens atingido | A resposta foi truncada; pode ser necessário aumentar o limite |
| `"stop_sequence"` | Uma sequência de parada foi encontrada | Trata de acordo com a lógica da sua aplicação |
| `"pause_turn"` | Uma ferramenta de servidor de longa duração pausou o turno | Reenvia a resposta como está para o Claude continuar |
| `"refusal"` | Os classificadores de segurança recusaram a requisição | Não repete a mesma entrada; verifica `stop_details` |
| `"model_context_window_exceeded"` | A janela de contexto ficou cheia | Corta ou resume o contexto e então continua |

Para sistemas agênticos, `"tool_use"` e `"end_turn"` são os mais importantes — eles controlam o loop do agente.

## 1.4 System Prompt (Prompt do Sistema)

O prompt do sistema é uma instrução especial que define o contexto e as regras comportamentais. Ele:
- Não faz parte do array `messages`; é passado separadamente no campo `system`
- Tem prioridade sobre as mensagens do usuário
- É carregado uma vez e aplica-se a toda a conversa
- É usado para definir papéis, restrições e formatos de saída

**Importante para o exame:** a redação do system prompt pode criar associações não intencionais com ferramentas. Por exemplo, uma instrução como "sempre verifique o cliente" pode fazer com que o modelo use excessivamente `get_customer`, mesmo quando desnecessário.

## 1.5 Janela de Contexto (Context Window)

A janela de contexto é a quantidade total de texto (em tokens) que o modelo pode processar de uma só vez. Ela inclui:
- O system prompt
- O histórico completo de mensagens
- As definições de ferramentas
- Os resultados de chamadas de ferramentas

**Principais problemas de janela de contexto:**

1. **Efeito "Lost in the Middle" (Perdido no Meio):** os modelos processam de forma confiável as informações no início e no final de uma entrada longa, mas podem perder detalhes no meio. Mitigação: coloque as informações cruciais perto do início ou do fim.

2. **Acúmulo de resultados de ferramentas:** cada chamada de ferramenta adiciona dados ao contexto. Se uma ferramenta retorna 40+ campos, mas apenas 5 importam, a maior parte do contexto é desperdiçada.

3. **Sumarização progressiva:** ao comprimir o histórico, valores numéricos, porcentagens e datas frequentemente se perdem ou se tornam vagos ("cerca de", "aproximadamente", "alguns").

---

# Capítulo 2: Ferramentas e `tool_use`

> Documentação: [Tool Use](https://platform.claude.com/docs/en/agents-and-tools/tool-use/overview)

## 2.1 O que é `tool_use`

`tool_use` é um mecanismo que permite ao Claude chamar funções externas. O modelo não executa código diretamente — ele gera uma requisição estruturada de chamada de ferramenta; seu código a executa e retorna o resultado.

## 2.2 Definição de Ferramenta

Cada ferramenta é definida usando um esquema JSON (JSON schema):

```json
{
  "name": "get_customer",
  "description": "Localiza um cliente por email ou ID. Retorna o perfil do cliente, incluindo nome, email, histórico de pedidos e status da conta. Use esta ferramenta ANTES de lookup_order para verificar a identidade do cliente. Aceita um email (formato: usuario@dominio.com) ou um customer_id numérico.",
  "input_schema": {
    "type": "object",
    "properties": {
      "email": {"type": "string", "description": "Email do cliente"},
      "customer_id": {"type": "integer", "description": "ID numérico do cliente"}
    },
    "required": []
  }
}
```

**Aspectos criticamente importantes da descrição de uma ferramenta:**

1. **A descrição é o mecanismo primário de seleção.** Um LLM escolhe ferramentas com base em suas descrições. Descrições mínimas ("Recupera informações do cliente") levam a erros quando há ferramentas sobrepostas.

2. **Inclua na descrição:**
   - O que a ferramenta faz e o que ela retorna
   - Formatos de entrada e valores de exemplo
   - Casos de borda e restrições
   - Quando usar esta ferramenta em relação a alternativas semelhantes

3. **Evite** descrições idênticas ou sobrepostas entre ferramentas. Se `analyze_content` e `analyze_document` possuem descrições quase idênticas, o modelo irá confundi-las.

4. **Ferramentas nativas (*built-in*) vs ferramentas MCP:** os agentes podem preferir ferramentas nativas (Read, Grep) em vez de ferramentas MCP com funcionalidade similar. Para evitar isso, fortaleça as descrições das ferramentas MCP — destaque vantagens concretas, dados únicos ou contexto que as ferramentas nativas não conseguem fornecer.

## 2.3 O Parâmetro `tool_choice`

O `tool_choice` controla como o modelo seleciona as ferramentas:

| Valor | Comportamento | Quando usar |
|---|---|---|
| `{"type": "auto"}` | O modelo decide se chama uma ferramenta ou responde em texto | Padrão para a maioria dos casos |
| `{"type": "any"}` | O modelo **deve** chamar alguma ferramenta | Quando você precisa garantir uma saída estruturada |
| `{"type": "tool", "name": "extract_metadata"}` | O modelo **deve** chamar uma ferramenta específica | Quando você precisa forçar um primeiro passo / ordem de execução |

**Cenários importantes:**
- `tool_choice: "any"` + múltiplas ferramentas de extração → o modelo escolhe a melhor, mas você garante uma saída estruturada.
- Seleção forçada → quando você precisa garantir uma ação inicial específica (ex: `extract_metadata` antes do enriquecimento).
- `{"type": "none"}` → as ferramentas continuam definidas, mas o modelo responde em texto.

> **Nota (documentação atual):** o exame cobra `auto`, `any` e a seleção forçada como descrito acima. Nos modelos mais novos (Claude Opus 5.6/5.5, Sonnet 5.6/5.5, Fable 5.2/5.1) a API rejeita `any` e o `tool` forçado com erro 400; neles, a saída estruturada garantida vem de ferramentas com `strict: true` ou de `output_config.format`.

## 2.4 Esquemas JSON para Saída Estruturada

Usar `tool_use` com esquemas JSON é a maneira **mais confiável** de obter saída estruturada do Claude. Com `strict: true` na ferramenta (ou saídas JSON via `output_config.format`), isso:
- Garante JSON sintaticamente válido (sem chaves faltando, sem vírgulas sobrando)
- Impõe a estrutura exigida (campos obrigatórios presentes)
- **Não** garante correção semântica (os valores ainda podem estar incorretos)

**Design de esquema — princípios chave:**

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
      "description": "Detalhes se category = 'other' ou 'unclear'"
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
      "description": "Null se a informação não foi encontrada na fonte"
    }
  },
  "additionalProperties": false,
  "required": ["category", "severity"]
}
```

**Regras de design de esquema:**
1. **Obrigatório vs Opcional:** marque campos como obrigatórios (`required`) apenas se a informação estiver sempre disponível. Campos obrigatórios forçam o modelo a inventar valores quando os dados estão ausentes.
2. **Campos anuláveis (*nullable*):** use `"type": ["string", "null"]` para informações que possam estar ausentes. O modelo pode retornar `null` em vez de alucinar.
3. **Enums com `"other"`:** adicione `"other"` + uma string de detalhamento para evitar a perda de dados fora de suas categorias pré-definidas.
4. **Enum `"unclear"`:** para casos onde o modelo não consegue escolher com certeza uma categoria — um `"unclear"` honesto é melhor que uma categoria errada.

## 2.5 Erros Sintáticos vs Erros Semânticos

| Tipo de erro | Exemplo | Mitigação |
|---|---|---|
| **Sintático** | JSON inválido, tipo de campo errado | `tool_use` com esquema JSON (elimina totalmente) |
| **Semântico** | Totais não batem, valor no campo errado, alucinação | Validações programáticas, retentativa com feedback, autocorreção |

---

# Capítulo 3: Claude Agent SDK — Construindo Sistemas Agênticos

> Documentação: [Agent SDK](https://code.claude.com/docs/en/agent-sdk/overview) | [Hooks](https://code.claude.com/docs/en/agent-sdk/hooks) | [Subagents](https://code.claude.com/docs/en/agent-sdk/subagents) | [Sessions](https://code.claude.com/docs/en/agent-sdk/sessions)

## 3.1 O que é um Loop Agêntico (Agentic Loop)

O loop agêntico é o padrão central para execução autônoma de tarefas. O modelo não apenas responde — ele realiza uma sequência de ações:

```
1. Envia uma requisição ao Claude com as ferramentas disponíveis
2. Recebe a resposta
3. Verifica o stop_reason:
   - "tool_use" -> executa a ferramenta, anexa o resultado ao histórico, volta ao passo 1
   - "end_turn" -> a tarefa está concluída, exibe o resultado ao usuário
4. Repete até a conclusão
```

**Abordagem dirigida pelo modelo:** o Claude decide qual ferramenta chamar a seguir com base no contexto e nos resultados anteriores. Isso difere de árvores de decisão codificadas rigidamente, onde a sequência de ações é fixa.

**Anti-padrões (evite):**
- Analisar o texto do assistente para detectar conclusão ("Tarefa concluída")
- Usar um limite arbitrário de iterações (ex: `max_iterations=5`) como condição primária de parada
- Verificar se o assistente produziu conteúdo textual como sinal de conclusão

**Abordagem correta:** o único sinal de conclusão confiável é `stop_reason == "end_turn"`.

## 3.2 Configuração com `AgentDefinition`

`AgentDefinition` é o objeto de configuração de agentes no Claude Agent SDK:

```python
customer_support_agent = AgentDefinition(
    description="Lida com requisições de clientes sobre devoluções e problemas em pedidos",
    prompt="Você é um agente de suporte ao cliente...",
    tools=["mcp__support__get_customer", "mcp__support__lookup_order",
           "mcp__support__process_refund", "mcp__support__escalate_to_human"],
)
options = ClaudeAgentOptions(agents={"customer_support": customer_support_agent})
```

**Parâmetros chave:**
- `description` — identificação e descrição do agente
- `prompt` — prompt do sistema com instruções
- `tools` — lista de ferramentas permitidas (princípio do menor privilégio)

## 3.3 Hub-and-Spoke: Coordenador e Subagentes

Uma arquitetura multi-agente é tipicamente construída como uma topologia *hub-and-spoke*:

```
          Coordenador
        /      |      \
   Subagente1 Subagente2 Subagente3
   (pesquisa)  (análise)   (síntese)
```

**O coordenador é responsável por:**
- Decompor a tarefa em subtarefas
- Decidir quais subagentes são necessários (seleção dinâmica)
- Delegar trabalho aos subagentes
- Agregar e validar os resultados
- Tratar erros e re-tentativas
- Comunicar os resultados ao usuário

**Princípio crítico: subagentes têm contexto isolado.**
- Subagentes **não** herdam automaticamente o histórico de conversa do coordenador
- Todo o contexto necessário deve ser **explicitamente passado** no prompt do subagente
- Subagentes não compartilham memória entre chamadas
- Toda comunicação flui através do coordenador (para observabilidade e controle de erros)

## 3.4 A Ferramenta `Task` para Criar Subagentes

Subagentes são disparados via ferramenta `Task`:

> **Nota (documentação atual):** o Claude Code v2.1.63 renomeou a ferramenta para `Agent`, e o Agent SDK também usa `Agent`. O guia do exame ainda a chama de `Task`, então espere esse nome no exame.

```python
# O allowedTools do coordenador deve incluir "Agent" ("Task" in the exam guide and before Claude Code v2.1.63)
options = ClaudeAgentOptions(
    allowed_tools=["Agent", "mcp__support__get_customer"],
    agents={"customer_support": customer_support_agent},
)
```

**A passagem explícita de contexto é obrigatória:**

```
# Ruim: o subagente não tem contexto
Task: "Analise o documento"

# Bom: contexto completo no prompt
Task: "Analise o seguinte documento.
Documento: [texto completo do documento]
Resultados de pesquisa anteriores: [resultados de busca web]
Requisitos de formato de saída: [esquema]"
```

**Disparo em paralelo:** um coordenador pode chamar múltiplas `Task`s em uma única resposta — os subagentes executam em paralelo:

```
# Uma resposta do coordenador contém:
Task 1: "Pesquise artigos sobre X"
Task 2: "Analise o documento Y"
Task 3: "Pesquise artigos sobre Z"
# Todas as três executam concorrentemente
```

## 3.5 Hooks no Agent SDK

Hooks permitem a interceptação e transformação em pontos específicos do ciclo de vida do agente.

**PostToolUse** intercepta o resultado de uma ferramenta antes que ele seja entregue ao modelo:

```python
# Exemplo: normalizar formatos de data vindos de diferentes ferramentas MCP
async def normalize_dates(input_data, tool_use_id, context):
    # Converte timestamp Unix -> ISO 8601
    # Converte "5 de Março de 2025" -> "2025-03-05"
    normalized = normalize(input_data["tool_response"])
    return {"hookSpecificOutput": {"hookEventName": "PostToolUse",
                                   "updatedToolOutput": normalized}}

options = ClaudeAgentOptions(hooks={"PostToolUse": [
    HookMatcher(matcher="^mcp__", hooks=[normalize_dates])]})
```

**Hook de interceptação de chamadas de saída** bloqueia ações que violam políticas:

```python
# Exemplo: bloquear reembolsos acima de R$ 500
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

**Diferença chave: hooks vs instruções de prompt**

| Atributo | Hooks | Instruções de Prompt |
|---|---|---|
| Garantia | **Determinístico** (100%) | **Probabilístico** (>90%, não 100%) |
| Quando usar | Regras de negócio críticas, operações financeiras, conformidade | Preferências gerais, recomendações, formatação |
| Exemplo | Bloquear reembolsos > R$ 500 | "Tente resolver antes de escalar" |

**Regra:** quando a falha traz consequências financeiras, legais ou de segurança — use hooks, e não prompts.

---

# Capítulo 4: Model Context Protocol (MCP)

> Documentação: [MCP](https://modelcontextprotocol.io/) | [Tools](https://modelcontextprotocol.io/specification/2026-07-28/server/tools) | [Resources](https://modelcontextprotocol.io/specification/2026-07-28/server/resources) | [Servers](https://modelcontextprotocol.io/docs/learn/server-concepts)

## 4.1 O que é MCP

O Model Context Protocol (MCP) é um protocolo aberto para conectar sistemas externos ao Claude. O MCP define três tipos primários de recursos:

1. **Ferramentas (Tools)** — funções que o agente pode chamar para realizar ações (operações CRUD, chamadas de API, execução de comandos)
2. **Recursos (Resources)** — dados que o agente pode ler para obter contexto (documentação, esquemas de banco de dados, catálogos de conteúdo)
3. **Prompts** — templates de prompt pré-definidos para tarefas comuns

## 4.2 Servidores MCP

Um servidor MCP é um processo que implementa o protocolo MCP e fornece ferramentas/recursos. Quando você se conecta a um servidor MCP:
- Todas as ferramentas são descobertas automaticamente
- Ferramentas de todos os servidores conectados ficam disponíveis simultaneamente
- As descrições das ferramentas determinam como o modelo as utilizará

## 4.3 Configurando Servidores MCP

**Configuração do projeto (`.mcp.json`)** — para uso da equipe:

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

**Pontos chave:**
- O arquivo `.mcp.json` é armazenado na raiz do projeto e mantido no controle de versão (VCS)
- Variáveis de ambiente (`${GITHUB_TOKEN}`) são usadas para segredos — os tokens em si não são commitados
- O servidor da Atlassian (Jira, Confluence) não precisa de token no arquivo: cada pessoa entra com OAuth via `/mcp`
- Disponível para todos os contribuidores do projeto

**Configuração do usuário (`~/.claude.json`)** — para servidores pessoais/experimentais:
- Armazenado no diretório *home* do usuário
- Não é compartilhado via controle de versão
- Adequado para experimentos individuais e testes

**Escolhendo servidores:**
- Para integrações padrão (Jira, GitHub, Slack), prefira servidores MCP comunitários existentes
- Crie servidores próprios apenas para fluxos de trabalho únicos da sua equipe

## 4.4 A Flag `isError` no MCP

Quando uma ferramenta MCP encontra um erro, ela utiliza `isError: true` na resposta. Isso sinaliza ao agente que a chamada falhou.

**Erro estruturado (bom):**

```json
{
  "isError": true,
  "content": [
    {"type": "text", "text": "O serviço está temporariamente indisponível. Timeout ao chamar a API de pedidos. order_id=12345"}
  ],
  "structuredContent": {
    "errorCategory": "transient",
    "isRetryable": true,
    "message": "O serviço está temporariamente indisponível. Timeout ao chamar a API de pedidos.",
    "attempted_query": "order_id=12345",
    "partial_results": null
  }
}
```

**Erro genérico (anti-padrão):**

```json
{
  "isError": true,
  "content": [{"type": "text", "text": "Falha na operação"}]
}
```

Um erro genérico não dá informações ao agente para tomar decisões — ele deve tentar novamente, alterar a busca ou escalar?

## 4.5 Recursos MCP (Resources)

Recursos são dados que um agente pode solicitar para obter contexto sem realizar ações ativas:

- Catálogos de conteúdo (ex: lista de todas as tarefas do projeto, navegação hierárquica)
- Esquemas de banco de dados (compreensão da estrutura de dados)
- Documentação (referências de API, guias internos)
- Resumos de problemas/tarefas

**Vantagem dos recursos:** o agente não precisa fazer chamadas exploratórias de ferramentas para entender quais dados existem. Um recurso fornece um "mapa" imediato.

---

# Capítulo 5: Claude Code — Configuração e Fluxos de Trabalho

> Documentação: [Claude Code](https://code.claude.com/docs/en/overview) | [Memory / CLAUDE.md](https://code.claude.com/docs/en/memory) | [Skills](https://code.claude.com/docs/en/skills) | [MCP](https://code.claude.com/docs/en/mcp) | [Hooks](https://code.claude.com/docs/en/hooks) | [Sub-agents](https://code.claude.com/docs/en/sub-agents) | [GitHub Actions](https://code.claude.com/docs/en/github-actions) | [Headless](https://code.claude.com/docs/en/headless)

## 5.1 A Hierarquia do CLAUDE.md

O CLAUDE.md é o arquivo de instruções do Claude Code. Existe uma hierarquia de três níveis:

```
1. Nível de Usuário: ~/.claude/CLAUDE.md
   - Aplica-se apenas àquele usuário
   - NÃO é compartilhado via VCS
   - Preferências pessoais e estilo de trabalho

2. Nível de Projeto: .claude/CLAUDE.md ou CLAUDE.md na raiz
   - Aplica-se a todos os contribuidores do projeto
   - Gerenciado via VCS
   - Padrões de código, requisitos de testes, decisões de arquitetura

3. Nível de Diretório: CLAUDE.md em subdiretórios
   - Aplica-se ao trabalhar com arquivos daquele diretório
   - Convenções específicas para aquela parte da base de código
```

**Erro comum:** um novo membro da equipe não recebe as instruções do projeto porque elas foram colocadas em `~/.claude/CLAUDE.md` (nível de usuário) em vez de `.claude/CLAUDE.md` (nível de projeto).

## 5.2 Sintaxe `@path` (Importação de Arquivos)

O CLAUDE.md pode referenciar arquivos externos usando `@path`, tornando a configuração modular:

```markdown
# CLAUDE.md do Projeto

Os padrões de código estão descritos em @./standards/coding-style.md
Os requisitos de testes estão em @./standards/testing-requirements.md
A visão geral do projeto está em @README.md e as dependências em @package.json
```

**Regras para `@path`:**
- Use `@` imediatamente antes do caminho do arquivo (sem espaço)
- Caminhos relativos e absolutos são suportados
- Caminhos relativos são resolvidos a partir do arquivo que contém a importação
- Arquivos importados podem importar outros arquivos, até quatro níveis de profundidade

Isso evita duplicação e permite que cada pacote inclua apenas padrões relevantes.

## 5.3 O Diretório `.claude/rules/`

O diretório `.claude/rules/` é uma alternativa ao CLAUDE.md monolítico, usado para organizar regras por tópico:

```
.claude/rules/
  testing.md          -- convenções de testes
  api-conventions.md  -- convenções de API
  deployment.md       -- regras de implantação
  react-patterns.md   -- padrões React
```

**Recurso chave: Frontmatter YAML com `paths` para carregamento condicional:**

```yaml
---
paths: ["src/api/**/*"]
---

Para arquivos de API, use async/await com tratamento explícito de erros.
Cada endpoint deve retornar um wrapper padrão de resposta.
```

```yaml
---
paths: ["**/*.test.tsx", "**/*.test.ts"]
---

Os testes devem usar blocos describe/it.
Use data factories em vez de valores hardcoded.
Não faça mock do banco de dados — use um banco de testes.
```

**Como funciona:**
- Uma regra é carregada **apenas** quando o Claude lê, escreve ou edita um arquivo correspondente ao padrão `paths`
- Isso economiza contexto e tokens — regras irrelevantes não são carregadas
- Padrões glob permitem aplicar convenções por tipo de arquivo independentemente da localização (ideal para testes espalhados pela base de código)

**Quando usar `.claude/rules/` com `paths` vs CLAUDE.md em nível de diretório:**
- `.claude/rules/` com `paths` — quando convenções se aplicam a arquivos espalhados por muitos diretórios (testes, migrações)
- CLAUDE.md em nível de diretório — quando convenções estão presas a um diretório específico e não são necessárias em outros lugares

## 5.4 Comandos Slash Customizados e Skills

> **Nota:** na versão atual do Claude Code, comandos customizados (`.claude/commands/`) foram unificados com skills (`.claude/skills/`). Ambos criam comandos `/nome`. O guia oficial do exame referencia `.claude/commands/` — esse formato continua sendo suportado.

Comandos *slash* são templates de prompt reutilizáveis invocados via `/nome`:

**Formato `.claude/commands/` (legado, suportado):**

```
.claude/commands/
  review.md        -- /review -- revisão padrão de código
  test-gen.md      -- /test-gen -- geração de testes
```

**Formato `.claude/skills/` (atual):**

```
.claude/skills/
  review/SKILL.md  -- /review -- com configuração no frontmatter
  test-gen/SKILL.md
```

**Comandos do projeto** (`.claude/commands/` ou `.claude/skills/`):
- Armazenados no VCS e disponíveis para todos ao clonar o repositório
- Garantem fluxos de trabalho consistentes na equipe

**Comandos do usuário** (`~/.claude/commands/` ou `~/.claude/skills/`):
- Comandos pessoais não compartilhados via VCS
- Para fluxos individuais

## 5.5 Skills — `.claude/skills/`

Skills são comandos avançados configurados via frontmatter no SKILL.md:

```yaml
---
context: fork
allowed-tools: ["Read", "Grep", "Glob"]
argument-hint: "Caminho para o diretório a ser analisado"
---

Analise a estrutura de código no diretório especificado.
Gere um relatório sobre dependências e padrões arquiteturais.
```

**Parâmetros do frontmatter:**

| Parâmetro | Descrição |
|---|---|
| `context: fork` | Executa a skill em um subagente isolado. Saídas detalhadas não poluem a sessão principal |
| `allowed-tools` | Restringe quais ferramentas estão disponíveis (segurança — ex: a skill não pode deletar arquivos se não permitido) |
| `argument-hint` | Dica que solicita um argumento ao invocar sem parâmetros |

> **Nota (documentação atual):** no Claude Code atual, `allowed-tools` pré-aprova as ferramentas listadas (sem pedido de permissão enquanto a skill roda) e não remove as demais ferramentas; para bloquear ferramentas, use `disallowed-tools` ou uma regra deny nas configurações (5.11). `argument-hint` é a dica exibida no autocompletar, ex: `[directory]`.

**Quando usar uma Skill vs CLAUDE.md:**
- **Skill** — invocação sob demanda para uma tarefa específica (revisão, análise, geração)
- **CLAUDE.md** — padrões e convenções gerais sempre carregados

**Skills pessoais (`~/.claude/skills/`):**
- Crie variantes pessoais sob nomes diferentes para não afetar colegas de equipe

## 5.6 Modo de Planejamento vs Execução Direta

**Modo de planejamento (*Planning mode*):**
- O modelo apenas investiga e planeja; não faz alterações no código
- Usa Read, Grep, Glob para explorar a base de código
- Produz um plano de implementação que o usuário aprova
- Exploração segura sem efeitos colaterais

**Quando usar o modo de planejamento:**
- Grandes alterações (dezenas de arquivos)
- Múltiplas abordagens plausíveis (microsserviços: como definir fronteiras?)
- Decisões arquiteturais (qual framework? qual estrutura?)
- Base de código desconhecida (você precisa entender antes de alterar)
- Migrações de bibliotecas afetando 45+ arquivos

**Quando usar execução direta:**
- Correções em arquivo único com um stack trace claro
- Adição de uma validação pontual
- Alterações bem compreendidas e inequívocas

**Abordagem combinada:**
1. Modo de planejamento para investigação e design
2. Usuário aprova o plano
3. Execução direta para implementar o plano aprovado

**Subagente Explore** — subagente especializado para explorar a base de código:
- Isola a saída detalhada do contexto principal
- Retorna apenas um resumo
- Evita o esgotamento da janela de contexto em tarefas de múltiplas fases

## 5.7 O Comando `/compact`

`/compact` é um comando nativo para compressão de contexto:
- Sumariza o histórico anterior para liberar a janela de contexto
- Usado em longas sessões de investigação quando o contexto enche com saídas detalhadas de ferramentas
- Risco: valores numéricos exatos, datas e detalhes específicos podem ser perdidos durante a sumarização

## 5.8 O Comando `/memory`

`/memory` é um comando nativo para gerenciamento de memória entre sessões:
- Lista seus arquivos `CLAUDE.md`, `CLAUDE.local.md` e outros arquivos de memória nos escopos de usuário e de projeto; selecione um para abri-lo no seu editor (um arquivo que ainda não existe é criado)
- Também liga ou desliga a memória automática (auto memory) e abre as notas que o Claude salvou lá
- O que você salva nesses arquivos é carregado automaticamente no início de cada sessão
- Útil para armazenar convenções de projeto, preferências do usuário, comandos frequentes e contexto de trabalho atual
- Alternativa a re-explicar as mesmas instruções a cada sessão

## 5.9 CLI do Claude Code para CI/CD

**A flag `-p` (ou `--print`):**

```bash
claude -p "Analise este pull request em busca de problemas de segurança"
```

- Modo não interativo: processa o prompt, imprime no stdout e encerra
- Não aguarda por entradas do usuário
- A única forma correta de rodar o Claude em pipelines de CI/CD

**Saída estruturada para CI:**

```bash
claude -p "Revise este PR" --output-format json \
  --json-schema '{"type":"object","properties":{"findings":{"type":"array","items":{"type":"string"}}},"required":["findings"]}'
```

- `--output-format json` — saída em formato JSON
- `--json-schema` — valida a saída contra um esquema
- O resultado pode ser analisado para publicar automaticamente comentários *inline* no PR
- O JSON validado fica no campo `structured_output` do resultado

**Limites e prompts para execuções sem supervisão:**

```bash
claude -p "Review this PR" --max-turns 5 --max-budget-usd 2 \
  --append-system-prompt "Report only security and correctness issues"
```

- `--max-turns` — limita o número de turnos agênticos (apenas no modo print)
- `--max-budget-usd` — interrompe a execução quando o gasto estimado atinge o valor (apenas no modo print)
- `--system-prompt` substitui todo o system prompt padrão; `--append-system-prompt` acrescenta a ele e mantém as instruções embutidas do Claude Code, geralmente a escolha mais segura em CI

**`REVIEW.md`** guarda instruções do repositório apenas para revisão de código: o que apontar e o que ignorar. O Code Review o lê a partir do branch base, nunca das mudanças do próprio pull request, de modo que um pull request não consegue reescrever suas próprias regras de revisão. Convenções gerais continuam no CLAUDE.md.

**Isolamento de contexto de sessão:**
A mesma sessão do Claude que gerou o código é frequentemente menos eficaz em revisá-lo (o modelo retém o contexto do seu raciocínio e é menos inclinado a desafiar as próprias decisões). Use uma instância independente para revisão.

**Prevenção de comentários duplicados:**
Ao re-revisar após novos commits, inclua os resultados da revisão anterior no contexto e instrua o Claude a relatar apenas problemas novos ou não resolvidos.

## 5.10 `fork_session` e Gerenciamento de Sessão

**`--resume <nome-da-sessao>`** retoma uma sessão nomeada:

```bash
claude --resume investigacao-bug-auth
```

- Continua uma conversa anterior com o contexto salvo
- Útil para investigações longas divididas em várias sessões
- Risco: se os arquivos mudaram desde a sessão anterior, os resultados das ferramentas podem estar desatualizados

**`fork_session`** cria uma ramificação independente a partir do contexto compartilhado:

```
Investigação da base de código
              |
         fork_session
        /            \
Abordagem A:      Abordagem B:
   Redux          Context API
```

- Ambos os forks herdam o contexto até o ponto de ramificação
- Depois disso, eles divergem independentemente
- Útil para comparar abordagens ou testar estratégias
- `fork_session=True` é a opção do Agent SDK; na CLI, o equivalente é `claude --resume investigacao-bug-auth --fork-session`

**Quando iniciar uma nova sessão em vez de retomar:**
- Resultados de ferramentas estão obsoletos (arquivos mudaram)
- Muito tempo se passou e o contexto se degradou
- É melhor recomeçar com "Aqui está um breve resumo do que encontramos: ..." do que retomar com dados antigos de ferramentas

## 5.11 Regras de Permissão e Hooks

O lugar de uma regra depende de quão rigorosamente ela precisa ser cumprida:

| O que você precisa | Onde fica | Por quê |
|---|---|---|
| Uma preferência ("prefira pnpm", "mantenha funções pequenas") | CLAUDE.md | Orientação que o modelo segue; nada a impõe |
| Uma proibição ("nunca leia `.env`", "nada de `git push`") | Uma regra de permissão nas configurações | O Claude Code a verifica antes de a ferramenta rodar |
| Uma ação que deve rodar sempre (formatar após cada edição) | Um hook | Roda em todo evento correspondente, independentemente do que o modelo decidir |

**Regras de permissão** ficam em `.claude/settings.json` (compartilhado com a equipe), `.claude/settings.local.json` (pessoal, não commitado) ou `~/.claude/settings.json` (todos os seus projetos):

```json
{
  "permissions": {
    "allow": ["Bash(npm run test *)"],
    "ask": ["Bash(git push *)"],
    "deny": ["Read(./.env)", "Bash(curl *)"]
  }
}
```

- As regras são avaliadas na ordem deny, depois ask, depois allow; a primeira correspondência vence
- Uma regra allow mais específica não consegue abrir uma exceção em uma regra deny ampla
- Um hook PreToolUse que responde "allow" não contorna uma regra deny correspondente

**Hooks** nos mesmos arquivos de configuração executam um comando em um evento do ciclo de vida:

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

- Os eventos são os mesmos dos hooks do Agent SDK (3.5): `PreToolUse`, `PostToolUse` e outros, definidos nas configurações em vez de no código
- Um hook de comando `PreToolUse` bloqueia uma chamada saindo com código 2 (seu stderr vai para o Claude) ou imprimindo JSON com `"permissionDecision": "deny"`

---

# Capítulo 6: Engenharia de Prompts — Técnicas Avançadas

> Documentação: [Prompt Engineering](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/overview) | [Anthropic Cookbook](https://github.com/anthropics/anthropic-cookbook)

## 6.1 Prompting Few-shot

Prompting *few-shot* é a inclusão de 2 a 4 exemplos de entrada/saída em um prompt para demonstrar o comportamento esperado.

**Por que few-shot é mais eficaz do que descrições textuais:**
- Uma instrução vaga como "seja mais preciso" pode ser interpretada de muitas formas
- Um exemplo mostra sem ambiguidade o formato esperado e a lógica de decisão
- O modelo generaliza o padrão para novos casos (não apenas repete os exemplos)

**Tipos de exemplos few-shot e quando usá-los:**

1. **Exemplos para cenários ambíguos:**

```
Solicitação: "Meu pedido veio com defeito"
Ação: Chamar get_customer -> lookup_order -> verificar status.
Justificativa: "defeito" significa um item danificado; você precisa dos detalhes do pedido.

Solicitação: "Fale com um gerente"
Ação: Chamar imediatamente escalate_to_human.
Justificativa: O cliente solicita explicitamente um humano. Não tente resolver autonomamente.
```

2. **Exemplos para formatação de saída:**

```
Exemplo de apontamento:
{
  "location": "src/auth/login.ts:42",
  "issue": "Injeção de SQL no parâmetro username",
  "severity": "critical",
  "suggested_fix": "Use uma query parametrizada"
}
```

3. **Exemplos para separar código aceitável de código problemático:**

```
// Aceitável (não apontar):
const items = data.filter(x => x.active);

// Problema (apontar):
const items = data.filter(x => x.active == true); // Use igualdade estrita ===
```

4. **Exemplos para extração de diferentes formatos de documento:**

```
Documento com citações inline:
"Como mostrado no estudo (Smith, 2023), a taxa é de 42%."
-> {"value": "42%", "source": "Smith, 2023", "type": "inline_citation"}

Documento com referências bibliográficas:
"A taxa é de 42%. [1]"
-> {"value": "42%", "source": "reference_1", "type": "bibliography"}
```

5. **Exemplos para medições informais:**

```
Texto: "cerca de dois punhados de arroz"
-> {"amount": "~100g", "original_text": "dois punhados", "precision": "approximate"}

Texto: "uma pitada de sal"
-> {"amount": "~1g", "original_text": "uma pitada", "precision": "approximate"}
```

Few-shot é especialmente eficaz para extrair unidades de medida informais e não padronizadas que são diversas demais para instruções puramente baseadas em regras.

**Regras de normalização de formato em prompts:**
Ao usar esquemas JSON estritos para saída estruturada, adicione regras de normalização no prompt:

```
Normalização:
- Datas: sempre ISO 8601 (AAAA-MM-DD); "ontem" -> calcular uma data absoluta
- Moeda: valor numérico + código da moeda; "cinco contos" -> {"amount": 5, "currency": "BRL"}
- Porcentagens: fração decimal; "metade" -> 0.5
```

Isso previne erros semânticos onde o JSON é sintaticamente válido, mas os valores são inconsistentes.

## 6.2 Critérios Explícitos vs Instruções Vagas

**Ruim (vago):**

```
Verifique a precisão dos comentários do código.
Seja conservador — relata apenas descobertas de alta confiança.
```

**Bom (critérios explícitos):**

```
Aponte um comentário como problemático APENAS se:
1. O comentário descreve um comportamento que CONTRADIZ o comportamento real do código
2. O comentário referencia uma função ou variável inexistente
3. Um comentário TODO/FIXME refere-se a um bug que já foi corrigido no código

NÃO aponte:
- Comentários que estão apenas estilisticamente desatualizados
- Comentários com pequenas imprecisões de redação
- Comentários ausentes (essa é uma categoria separada)
```

**Defina critérios de severidade com exemplos:**

```
CRITICAL: Falha em tempo de execução para os usuários
  Exemplo: NullPointerException ao processar um pagamento

HIGH: Vulnerabilidade de segurança
  Exemplo: SQL injection, XSS, falta de checagens de autorização

MEDIUM: Bug de lógica sem impacto imediato
  Exemplo: Ordenação errada, erro off-by-one

LOW: Qualidade de código
  Exemplo: Duplicação, algoritmo subótimo para dados pequenos
```

## 6.3 Encadeamento de Prompts (Prompt Chaining)

O encadeamento de prompts divide uma tarefa complexa em uma sequência de passos focados:

```
Passo 1: Analisar auth.ts (apenas problemas locais)
        -> Saída: lista de problemas em auth.ts

Passo 2: Analisar database.ts (apenas problemas locais)
        -> Saída: lista de problemas em database.ts

Passo 3: Passo de integração (dependências entre arquivos)
        -> Saída: problemas nas fronteiras dos módulos
```

**Por que isso importa:**
- Evita a **diluição da atenção** — quando o modelo recebe muitos arquivos de uma vez, ele pode perder bugs em alguns arquivos enquanto fornece comentários superficiais em outros
- Garante qualidade de análise consistente por arquivo
- Permite análise separada das interações entre arquivos

**Quando usar encadeamento de prompts vs decomposição dinâmica:**
- **Encadeamento de prompts** — tarefas previsíveis e repetíveis (revisão de código, migração de arquivos)
- **Decomposição dinâmica** — investigações abertas onde as subtarefas se tornam claras apenas durante a execução

## 6.4 O Padrão "Entrevista" (Interview Pattern)

Antes de implementar uma solução, o Claude faz perguntas de esclarecimento:

```
Claude: "Antes de implementar o cache para a API, algumas perguntas:
1. Qual estratégia de invalidação de cache você prefere — TTL ou baseada em eventos?
2. Dados desatualizados (stale) são aceitáveis quando o cache está indisponível?
3. O cache deve ser por usuário ou global?
4. Qual é o volume de dados esperado para o cache?"
```

**Quando isso é útil:**
- Domínio desconhecido (fintech, saúde, sistemas jurídicos)
- Tarefas com implicações não óbvias (estratégias de cache, modos de falha)
- Múltiplas abordagens viáveis onde a melhor escolha depende do contexto

## 6.5 Validação e Retentativa com Feedback (Retry-with-Feedback)

Quando os dados extraídos falham na validação:

```
Passo 1: Extrair dados do documento
Passo 2: Validar (Pydantic, JSON Schema, regras de negócio)
Passo 3: Se houver erro — tentar novamente com contexto:
  - O documento original
  - A extração anterior (incorreta)
  - O erro específico: "Campo 'total' = 150, mas a soma dos itens = 145. Re-verifique os valores."
```

**Quando a retentativa será eficaz:**
- Erros de formato (data no formato errado)
- Erros estruturais (um campo colocado no local errado)
- Inconsistências aritméticas (o modelo pode re-verificar)

**Quando a retentativa NÃO ajudará:**
- A informação está ausente no documento de origem
- O contexto necessário é externo (os dados estão em outro documento não fornecido)

**Pydantic como ferramenta de validação:**
Pydantic é uma biblioteca Python para validação de dados baseada em esquemas. Para o exame, os pontos chave são:
- **Validação estrutural:** tipos, obrigatoriedade, restrições de enum checadas no código após receber o JSON do Claude
- **Validação semântica:** validadores customizados aplicam regras de negócio (soma dos itens igual ao total; data_inicio < data_fim)
- **Loops de validação-retentativa:** na falha de validação do Pydantic, construa uma mensagem de erro e peça novamente ao Claude fornecendo o contexto do erro
- **Geração de JSON Schema:** modelos Pydantic podem gerar JSON Schema para `tool_use`, fornecendo uma única fonte de verdade

## 6.6 Autocorreção (Self-correction)

Um padrão para detectar contradições internas:

```json
{
  "stated_total": "R$ 150,00",
  "calculated_total": "R$ 145,00",
  "conflict_detected": true,
  "line_items": [
    {"name": "Item A", "price": 75.00},
    {"name": "Item B", "price": 70.00}
  ]
}
```

O modelo extrai tanto o valor declarado quanto o valor calculado — se divergirem, `conflict_detected` permite que você trate a discrepância.

---

# Capítulo 7: API de Message Batches (Lotes de Mensagens)

> Documentação: [Message Batches](https://platform.claude.com/docs/en/build-with-claude/batch-processing)

## 7.1 Visão Geral

A API de Message Batches permite enviar lotes de requisições para processamento assíncrono:

| Atributo | Valor |
|---|---|
| Economia | **50%** em relação às chamadas síncronas |
| Janela de processamento | Até **24 horas** (sem garantia de SLA de latência) |
| Limite de tamanho do lote | **100.000** requisições ou **256 MB** por lote, o que for atingido primeiro |
| Chamadas de ferramentas multi-turnos | **Não suportado** (uma requisição = uma resposta) |
| Correlação | Campo `custom_id` para vincular requisição e resposta |

Trabalhos maiores que o limite de tamanho do lote precisam ser divididos em vários lotes.

## 7.2 Quando usar a Batch API vs API Síncrona

| Tarefa | API | Por que |
|---|---|---|
| Checagem de PR pré-merge | **Síncrona** | O desenvolvedor está esperando; 24 horas é inaceitável |
| Relatório noturno de débito técnico | **Batch** | O resultado é necessário pela manhã; 50% de economia |
| Auditoria semanal de segurança | **Batch** | Não urgente; 50% de economia |
| Revisão de código interativa | **Síncrona** | Resposta imediata necessária |
| Processamento de 10.000 documentos | **Batch** | Processamento em lote; economia significativa |

## 7.3 Usando `custom_id`

```json
{
  "custom_id": "doc-invoice-2024-001",
  "params": {
    "model": "claude-sonnet-4-6",
    "max_tokens": 1024,
    "messages": [{"role": "user", "content": "Extraia dados de: ..."}]
  }
}
```

O `custom_id` permite:
- Vincular o resultado ao documento original
- Em caso de falha, re-enviar apenas os documentos que falharam
- Evitar o reprocessamento de documentos bem-sucedidos

## 7.4 Tratamento de Falhas em Batches

1. Envie um lote de 100 documentos
2. 95 são bem-sucedidos; 5 falham (limite de contexto excedido)
3. Identifique as falhas pelo `custom_id`
4. Modifique a estratégia (ex: divida documentos longos em partes)
5. Re-envie apenas os 5 documentos que falharam

## 7.5 Planejamento de SLA

Se você precisa de um resultado em 30 horas e a Batch API pode levar até 24 horas:
- Janela de envio: 30 - 24 = **6 horas**
- Os lotes devem ser enviados no máximo 24 horas antes do prazo final
- Para envios frequentes, divida em janelas de 4 horas

---

# Capítulo 8: Estratégias de Decomposição de Tarefas

## 8.1 Pipelines Fixos (Encadeamento de Prompts)

Cada passo é definido com antecedência:

```
Documento -> Extração de metadados -> Extração de dados -> Validação -> Enriquecimento -> Saída final
```

**Quando usar:**
- A estrutura da tarefa é previsível (revisões sempre seguem o mesmo template)
- Todos os passos são conhecidos de início
- Você precisa de estabilidade e reprodutibilidade

## 8.2 Decomposição Dinâmica Adaptativa

As subtarefas são geradas com base em resultados intermediários:

```
1. "Adicione testes para uma base de código legada"
2. -> Primeiro: mapear a estrutura (Glob, Grep)
3. -> Encontrado: 3 módulos sem testes, 2 com cobertura parcial
4. -> Priorizar: começar pelo módulo de pagamentos (alto risco)
5. -> Durante o trabalho: descoberta dependência de uma API externa
6. -> Adaptar: criar um mock para a API externa antes de escrever os testes
```

**Quando usar:**
- Tarefas investigativas abertas
- Quando o escopo completo é desconhecido no início
- Quando cada passo depende dos resultados do passo anterior

## 8.3 Revisão de Código Multi-Passos (Multi-pass)

Para *pull requests* com 10+ arquivos:

```
Passo 1 (por arquivo): Analisar auth.ts -> listar problemas locais
Passo 1 (por arquivo): Analisar database.ts -> listar problemas locais
Passo 1 (por arquivo): Analisar routes.ts -> listar problemas locais
...
Passo 2 (integração): Analisar relacionamentos entre arquivos
  -> Problemas entre arquivos: tipos inconsistentes, dependências circulares
```

**Por que uma única passagem sobre 14 arquivos é ruim:**
- Diluição da atenção: análise profunda em alguns arquivos, superficial em outros
- Comentários inconsistentes: um padrão é apontado em um arquivo mas aprovado em outro
- Bugs ignorados: erros óbvios são ignorados por sobrecarga cognitiva

---

# Capítulo 9: Escalação e Human-in-the-Loop

## 9.1 Quando Escalar para um Humano

**Gatilhos de escalação (regras claras):**

| Situação | Ação |
|---|---|
| O cliente pede explicitamente "fale com um gerente" | Escalar imediatamente; não tente resolver |
| A política da empresa não cobre a solicitação | Escalar (ex: cobrir preço do concorrente quando a política é omissa) |
| O agente não consegue progredir | Escalar após um número razoável de tentativas |
| Operação financeira acima de um limite | Escalar (preferencialmente via hook, não por prompt) |
| Múltiplas correspondências ao buscar um cliente | Pedir identificadores adicionais; não adivinhar |

**O que NÃO é um gatilho confiável:**

| Método não confiável | Por que falha |
|---|---|
| Análise de sentimento | O humor do cliente não correlaciona com a complexidade do caso |
| Confiança auto-avaliada do modelo (1–10) | O modelo pode estar confiantemente errado; má calibração |
| Um classificador automático | Complexidade excessiva; pode exigir dados de treino inexistentes |

## 9.2 Padrões de Escalação

**Escalação imediata:**

```
Cliente: "Quero falar com um gerente"
Agente: [chama imediatamente escalate_to_human]
NÃO: "Eu posso ajudar com seu problema, me diga..."
```

**Escalação após tentativa de resolução:**

```
Cliente: "Minha geladeira quebrou dois dias após a compra"
Agente: [verifica o pedido, oferece troca na garantia]
Se o cliente não ficar satisfeito -> escalar
```

**Escalação diferenciada (reconhecer → resolver → escalar na reiteração):**

```
Cliente: "Isso é um absurdo, estou muito chateado com a qualidade!"
Agente: [reconhece a frustração] "Entendo perfeitamente sua frustração."
        [oferece solução] "Posso oferecer uma substituição ou o reembolso."
Cliente: "Não, eu quero falar com alguém!"
Agente: [cliente insiste novamente -> escalação imediata]
```

Princípio chave: reconheça a emoção primeiro, proponha uma solução concreta e apenas escale se o cliente reiterar o desejo de falar com um humano. Não escale no primeiro sinal de insatisfação (isso não é o mesmo que pedir um gerente).

**Escalação por lacuna na política:**

```
Cliente: "O concorrente X vende isso 30% mais barato — me dê um desconto"
Política: cobre ajustes de preço apenas no próprio site
Agente: [escala — a política não cobre preços de concorrentes]
```

## 9.3 Protocolos de Transição Estruturada (Handoff)

Ao escalar, o agente deve passar um resumo estruturado para o atendente humano:

```json
{
  "customer_id": "CUST-12345",
  "customer_name": "Ivan Petrov",
  "issue_summary": "Solicitação de reembolso por item danificado",
  "order_id": "ORD-67890",
  "root_cause": "Item chegou danificado; fotos anexadas",
  "actions_taken": [
    "Cliente verificado via get_customer",
    "Pedido confirmado via lookup_order",
    "Oferecida substituição padrão — cliente insiste em reembolso"
  ],
  "refund_amount": "R$ 89,99",
  "recommended_action": "Aprovar reembolso total",
  "escalation_reason": "Cliente solicitou falar com o gerente"
}
```

O operador humano não tem acesso a toda a transcrição da conversa — ele vê apenas este resumo. Portanto, ele deve ser completo e autossuficiente.

## 9.4 Calibração de Confiança e Supervisão Humana

Para sistemas de extração de dados:

1. **Pontuações de confiança em nível de campo:** o modelo gera uma pontuação de confiança para cada campo extraído
2. **Calibração:** use conjuntos de validação rotulados para ajustar os limiares (*thresholds*)
3. **Roteamento:**
   - Alta confiança + precisão estável -> processamento automatizado
   - Baixa confiança ou fontes ambíguas -> revisão humana

**Amostragem aleatória estratificada (*Stratified random sampling*):**
- Mesmo para extrações de alta confiança, audite regularmente uma amostra
- Uma precisão agregada de 97% pode esconder 40% de erros em um tipo específico de documento
- Analise a precisão por tipo de documento e por campo, não apenas no geral

---

# Capítulo 10: Tratamento de Erros em Sistemas Multi-Agente

## 10.1 Categorias de Erro

| Categoria | Exemplos | Passível de retentativa | Ação do agente |
|---|---|---|---|
| **Transitório** | Timeout, 503, falha de rede | Sim | Tentar novamente com backoff exponencial |
| **Validação** | Formato de entrada inválido, campo obrigatório ausente | Não (corrigir entrada) | Modificar a requisição e tentar novamente |
| **Negócio** | Violação de política, limite excedido | Não | Explicar ao usuário; propor alternativa |
| **Permissão** | Acesso negado | Não | Escalar |

## 10.2 Anti-padrões no Tratamento de Erros

| Anti-padrão | Problema | Abordagem correta |
|---|---|---|
| Status genérico "busca indisponível" | O coordenador não consegue decidir como recuperar | Retornar tipo de erro, query, resultados parciais, alternativas |
| Supressão silenciosa (resultado vazio = sucesso) | O coordenador acha que não houve resultados, quando foi uma falha | Distinguir "sem resultados" de "falha na busca" |
| Abortar todo o fluxo em uma única falha | Perdem-se todos os resultados parciais | Continuar com resultados parciais; anotar as lacunas |
| Retentativas infinitas dentro do subagente | Latência e recursos desperdiçados | Recuperação local (1–2 retentativas), depois propagar ao coordenador |

## 10.3 Erro Estruturado de Subagente

```json
{
  "status": "partial_failure",
  "failure_type": "timeout",
  "attempted_query": "Impacto da IA na indústria da música 2024",
  "partial_results": [
    {"title": "Relatório sobre Geração de Música por IA", "url": "...", "relevance": 0.8}
  ],
  "alternative_approaches": [
    "Tentar uma busca mais específica: 'ferramentas de composição musical com IA'",
    "Usar uma fonte de dados alternativa"
  ],
  "coverage_impact": "Não coberto: impacto da IA na produção musical"
}
```

Isso fornece ao coordenador as informações necessárias para decidir:
- Tentar novamente com uma busca modificada?
- Usar os resultados parciais?
- Delegar a um subagente diferente?
- Continuar sem esta seção e anotar a lacuna?

## 10.4 Anotações de Cobertura na Síntese Final

```markdown
## Relatório: Impacto da IA nas Indústrias Criativas

### Arte Visual (COBERTURA COMPLETA)
[resultados da pesquisa]

### Música (COBERTURA PARCIAL — timeout no agente de busca)
[resultados parciais]
⚠️ Nota: a cobertura desta seção é limitada devido a um timeout no agente de busca.

### Literatura (COBERTURA COMPLETA)
[resultados da pesquisa]
```

---

# Capítulo 11: Gerenciamento de Contexto em Sistemas de Produção

## 11.1 Extrair Fatos para um Bloco Separado

Em vez de confiar no histórico da conversa (que se degrada durante a sumarização), extraia fatos chave para um bloco estruturado:

```
=== FATOS DO CASO (atualizado sempre que surge um novo fato) ===
ID do Cliente: CUST-12345
ID do Pedido: ORD-67890
Data do Pedido: 2025-01-15
Valor do Pedido: R$ 89,99
Problema: Item danificado na entrega
Solicitação do Cliente: Reembolso total
Status: Aguardando aprovação do gerente
===
```

Inclua este bloco em todo prompt, independentemente de como o histórico seja sumarizado.

## 11.2 Filtragem de Resultados de Ferramentas (*Trimming*)

Se `lookup_order` retorna 40+ campos, mas você só precisa de 5 para a tarefa atual:

```python
# Hook PostToolUse: mantém apenas campos relevantes
async def trim_order_fields(input_data, tool_use_id, context):
    result = json.loads(input_data["tool_response"])
    keep = ("order_id", "status", "total", "items", "return_eligible")
    trimmed = {k: result[k] for k in keep}
    return {"hookSpecificOutput": {"hookEventName": "PostToolUse",
                                   "updatedToolOutput": json.dumps(trimmed)}}

options = ClaudeAgentOptions(hooks={"PostToolUse": [
    HookMatcher(matcher="mcp__orders__lookup_order", hooks=[trim_order_fields])]})
```

Isso economiza contexto e reduz ruídos.

## 11.3 Entrada Consciente da Posição (*Position-aware*)

Posicione informações críticas tendo em mente o efeito *lost-in-the-middle*:

```
[PRINCIPAIS DESCOBERTAS — no topo]
Encontradas 3 vulnerabilidades críticas...

[RESULTADOS DETALHADOS — no meio]
=== Arquivo auth.ts ===
...
=== Arquivo database.ts ===
...

[AÇÕES RECOMENDADAS — no final]
Prioridade: corrigir vulnerabilidades em auth.ts antes do merge.
```

## 11.4 Arquivos de Rascunho (*Scratchpad Files*)

Em investigações longas, o agente pode escrever descobertas principais em um arquivo de rascunho:

```markdown
# investigacao-rascunho.md
## Principais descobertas
- PaymentProcessor em src/payments/processor.ts herda de BaseProcessor
- refund() é chamado em 3 lugares: OrderController, AdminPanel, CronJob
- API externa PaymentGateway possui rate limit de 100 req/min
- Migração #47 adicionou refund_reason (NOT NULL) — 01/12/2024
```

Quando o contexto se degradar (ou em uma nova sessão), o agente pode consultar o rascunho em vez de refazer a descoberta.

## 11.5 Delegar a Subagentes para Proteger o Contexto

```
Agente principal: "Investigue as dependências do módulo de pagamentos"
  -> Subagente (Explore): lê 15 arquivos, rastreia importações
  -> Retorna: "Pagamentos depende de AuthService, OrderModel e da API externa PaymentGateway"

Agente principal: mantém uma linha no contexto em vez de 15 arquivos
```

**Camada de contexto separada:**
Em sistemas multi-agente, cada subagente opera dentro de um orçamento de contexto limitado — ele recebe apenas as informações exigidas para sua tarefa. O coordenador atua como uma camada de contexto separada: ele agrega saídas de subagentes, armazena o estado global e aloca o contexto. Isso evita o "vazamento de contexto", onde um agente consome a janela com informações irrelevantes para os outros.

**Orçamentos de contexto restritos para subagentes:**
- Envie contexto mínimo: uma tarefa específica + dados necessários
- Instrua o subagente a retornar resultados estruturados, e não despejos de dados brutos
- Use a lista `tools` na `AgentDefinition` do subagente (ou `disallowedTools`) para limitar o conjunto de ferramentas dele — menos ferramentas significa menos distrações e menor custo de contexto

## 11.6 Persistência de Estado Estruturado (para recuperação de falhas)

Cada agente exporta seu estado para um local conhecido:

```jsonc
// agent-state/web-search-agent.json
{
  "status": "completed",
  "queries_executed": ["IA música 2024", "composição musical IA"],
  "results_count": 12,
  "key_findings": [...],
  "coverage": ["composição musical", "produção musical"],
  "gaps": ["distribuição musical", "licenciamento de música"]
}
```

O coordenador carrega um manifesto ao retomar a execução:

```jsonc
// agent-state/manifest.json
{
  "web-search": "completed",
  "doc-analysis": "in_progress",
  "synthesis": "not_started"
}
```

---

# Capítulo 12: Preservando a Proveniência dos Dados

## 12.1 O Problema da Perda de Atribuição

Ao sumarizar resultados de múltiplas fontes, a ligação "afirmação → fonte" pode se perder:

```
Ruim: "O mercado de música por IA é estimado em US$ 3,2 bi." (Sem fonte, sem ano.)

Bom:
{
  "claim": "O mercado de música por IA é estimado em US$ 3,2 bi.",
  "source_url": "https://example.com/report",
  "source_name": "Global AI Music Report 2024",
  "publication_date": "2024-06-15",
  "confidence": 0.9
}
```

## 12.2 Tratamento de Dados Conflitantes

Quando duas fontes fornecem valores diferentes:

```json
{
  "claim": "Participação de música gerada por IA em plataformas de streaming",
  "values": [
    {
      "value": "12%",
      "source": "Relatório Anual Spotify 2024",
      "date": "2024-03",
      "methodology": "Classificação automatizada"
    },
    {
      "value": "8%",
      "source": "Pesquisa da Associação da Indústria da Música",
      "date": "2024-07",
      "methodology": "Pesquisa com 500 gravadoras"
    }
  ],
  "conflict_detected": true,
  "possible_explanation": "Diferença na metodologia e no período analisado"
}
```

Não escolha um valor arbitrariamente. Preserve ambos com atribuição e deixe o coordenador decidir.

## 12.3 Incluir Datas para Interpretação Correta

Sem datas, diferenças temporais podem ser mal interpretadas como contradições:

```
Ruim: "Fonte A diz 10%, fonte B diz 15%. Contradição."
Bom: "Fonte A (2023) diz 10%, fonte B (2024) diz 15%. Crescimento provável de +5% em um ano."
```

## 12.4 Renderizar por Tipo de Conteúdo

Não force tudo em um único formato:
- Dados financeiros -> tabelas
- Notícias e análises -> texto corrido (*prose*)
- Descobertas técnicas -> listas estruturadas
- Séries temporais -> ordem cronológica

---

# Capítulo 13: Ferramentas Nativas (*Built-in*) do Claude Code

## 13.1 Referência de Seleção de Ferramentas

| Tarefa | Ferramenta | Exemplo |
|---|---|---|
| Localizar arquivos por nome/padrão | **Glob** | `**/*.test.tsx`, `src/components/**/*.ts` |
| Buscar dentro dos arquivos | **Grep** | Nome de função, mensagem de erro, import |
| Ler um arquivo por completo | **Read** | Carregar um arquivo para análise |
| Escrever um arquivo novo | **Write** | Criar um arquivo do zero |
| Editar um arquivo existente com precisão | **Edit** | Substituir um trecho específico via correspondência única de texto |
| Executar um comando shell | **Bash** | git, npm, rodar testes, build |

## 13.2 Estratégia de Investigação Incremental

Não leia todos os arquivos de uma só vez. Construa o entendimento incrementalmente:

```
1. Grep: encontrar pontos de entrada (definição de função, export)
2. Read: ler os arquivos encontrados
3. Grep: encontrar usos (imports, chamadas)
4. Read: ler arquivos consumidores
5. Repita até ter um panorama completo
```

## 13.3 Fallback: Read + Write em vez de Edit

Quando o Edit falha devido a correspondências de texto não únicas:
1. Read — carrega o conteúdo completo do arquivo
2. Modifica o conteúdo programaticamente
3. Write — escreve a versão atualizada

---

# PARTE II: NOTAS DOS DOMÍNIOS DO EXAME

---

# Domínio 1: Arquitetura e Orquestração de Agentes (27%)

## 1.1 Projetando Loops Agênticos para Execução Autônoma de Tarefas

### Conhecimento chave:
- Ciclo de vida do loop do agente: enviar requisição ao Claude, verificar `stop_reason` (`"tool_use"` vs `"end_turn"`), executar ferramentas, retornar resultados para a próxima iteração
- Resultados de ferramentas são anexados ao histórico de conversa para que o modelo decida a próxima ação
- Tomada de decisão dirigida pelo modelo (o Claude escolhe a próxima ferramenta) vs árvores de decisão codificadas rigidamente

### Habilidades chave:
- Controle de fluxo: continuar o loop quando `stop_reason = "tool_use"` e parar em `"end_turn"`
- Anexar resultados de ferramentas ao contexto entre iterações
- Anti-padrões a evitar: analisar texto do assistente para detecção de conclusão, usar limites arbitrários de iteração como mecanismo primário de parada

## 1.2 Orquestrando Sistemas Multi-agente (Coordenador–Subagente)

### Conhecimento chave:
- Arquitetura *hub-and-spoke*: o coordenador detém toda a comunicação entre agentes, tratamento de erros e roteamento
- Subagentes operam com contexto isolado — não herdam automaticamente o histórico do coordenador
- Responsabilidades do coordenador: decomposição de tarefas, delegação, agregação de resultados, seleção dinâmica de subagentes
- Risco de decomposição excessivamente estreita pelo coordenador

### Habilidades chave:
- Dividir a cobertura da pesquisa entre subagentes para minimizar duplicações
- Implementar loops de refinamento iterativo (o coordenador avalia a síntese e redireciona tarefas)
- Rotear toda a comunicação através do coordenador para garantia de observabilidade

## 1.3 Configurando Chamadas de Subagentes, Passagem de Contexto e Disparo

### Conhecimento chave:
- A ferramenta `Task` spawna subagentes; o `allowedTools` do coordenador deve incluir `"Task"` (`"Agent"` no Claude Code atual e no Agent SDK)
- O contexto do subagente deve ser incluído explicitamente no prompt; subagentes não herdam o contexto pai
- Configuração de `AgentDefinition`: descrições, system prompts, restrições de ferramentas
- Gerenciamento de sessão via `fork_session` para explorar alternativas

### Habilidades chave:
- Incluir saídas completas de agentes anteriores no prompt do subagente
- Usar formatos estruturados para separar dados de metadados ao passar contexto
- Disparar subagentes em paralelo via múltiplas chamadas `Task` em um único turno do coordenador
- Escrever prompts de coordenador focados em metas e critérios de qualidade, e não em instruções passo a passo

## 1.4 Implementando Fluxos de Trabalho Multi-passos com Regras de Aplicação e Padrões de Handoff

### Conhecimento chave:
- A diferença entre **aplicação programática** (hooks, pré-condições) e **orientação por prompt** para ordenação de fluxos
- Quando você precisa de garantias determinísticas (ex: verificação de identidade antes de operações financeiras), prompts isolados são insuficientes
- Protocolos de handoff estruturados durante escalação (ID do cliente, motivo, ação recomendada)

### Habilidades chave:
- Pré-condições programáticas que bloqueiam chamadas subsequentes até que os passos anteriores estejam concluídos (ex: bloquear `process_refund` até que `get_customer` retorne um ID verificado)
- Decompor solicitações de clientes com múltiplos aspectos em itens separados
- Produzir resumos estruturados ao escalar para um atendente humano

## 1.5 Hooks do Agent SDK para Interceptação de Chamadas e Normalização de Dados

### Conhecimento chave:
- Padrões de hook (ex: `PostToolUse`) para interceptar resultados de ferramentas antes que o modelo os consuma
- Hooks que interceptam chamadas de saída para aplicar regras de conformidade (ex: bloquear reembolsos acima de um limite)
- Hooks fornecem **garantias determinísticas** vs instruções de prompt que fornecem **conformidade probabilística**

### Habilidades chave:
- Hooks `PostToolUse` para normalização de formatos de dados (timestamps Unix, ISO 8601, códigos numéricos de status)
- Hooks de interceptação para bloquear ações que violam políticas com redirecionamento para escalação
- Escolher hooks em vez de prompts quando as regras de negócio exigem conformidade garantida

## 1.6 Estratégias de Decomposição de Tarefas para Fluxos Complexos

### Conhecimento chave:
- **Pipelines fixos** (encadeamento de prompts) vs **decomposição dinâmica adaptativa** baseada em resultados intermediários
- Encadeamento de prompts: passos sequenciais (analisar cada arquivo separadamente, depois executar um passo de integração)
- Planos de investigação adaptativos que geram subtarefas baseadas no que foi descoberto

### Habilidades chave:
- Usar encadeamento de prompts para revisões previsíveis de múltiplos aspectos; usar decomposição dinâmica para investigações abertas
- Dividir grandes revisões de código em análises por arquivo mais uma passagem de integração entre arquivos
- Decompor tarefas abertas: mapear a estrutura primeiro, depois criar um plano priorizado

## 1.7 Estado de Sessão, Retomada e Forking

### Conhecimento chave:
- `--resume <nome-da-sessao>` para continuar sessões nomeadas
- `fork_session` para criar ramificações de investigação independentes a partir de um contexto compartilhado
- A importância de informar o agente sobre alterações em arquivos ao retomar sessões
- Uma nova sessão com um resumo estruturado pode ser mais confiável do que retomar com resultados obsoletos

### Habilidades chave:
- Usar `--resume` para continuar sessões de investigação nomeadas
- Usar `fork_session` para comparar abordagens em paralelo
- Escolher entre retomar (contexto ainda atual) vs iniciar nova sessão (resultados obsoletos)

---

# Domínio 2: Design de Ferramentas e Integração com MCP (18%)

## 2.1 Projetando Interfaces de Ferramentas com Descrições Claras

### Conhecimento chave:
- Descrições de ferramentas são o **mecanismo primário** que um LLM usa para selecionar ferramentas; descrições mínimas levam a seleções não confiáveis
- A importância de incluir formatos de entrada, exemplos de busca, casos de borda e limites de aplicabilidade
- Descrições ambíguas ou sobrepostas causam roteamento incorreto
- A redação do system prompt pode criar associações não intencionais com ferramentas

### Habilidades chave:
- Escrever descrições que diferenciem claramente cada ferramenta de alternativas semelhantes
- Renomear ferramentas para eliminar sobreposição funcional (ex: `analyze_content` -> `extract_web_results`)
- Dividir ferramentas de propósito geral em ferramentas personalizadas com contratos claros de entrada/saída

## 2.2 Implementando Respostas de Erro Estruturadas para Ferramentas MCP

### Conhecimento chave:
- A flag `isError` em respostas de ferramentas MCP
- A diferença entre **erros transitórios** (timeouts), **erros de validação** (entrada ruim), **erros de negócio** (violação de política) e **erros de acesso/permissão**
- Erros genéricos ("Falha na operação") impedem decisões corretas de recuperação
- A diferença entre erros passíveis e não passíveis de retentativa

### Habilidades chave:
- Retornar metadados estruturados como `errorCategory` (transient/validation/permission), `isRetryable` e uma mensagem legível por humanos
- Usar `retryable: false` para violações de regras de negócio com explicações claras para o usuário
- Fazer recuperação local dentro de subagentes para falhas transitórias; propagar apenas erros que eles não conseguem resolver
- Distinguir falhas de acesso (decisão de retentativa) de resultados vazios válidos (sem correspondências)

## 2.3 Alocando Ferramentas entre Agentes e Configurando `tool_choice`

### Conhecimento chave:
- Muitas ferramentas por agente (ex: 18 em vez de 4–5) **reduz** a confiabilidade da seleção de ferramentas
- Agentes com ferramentas fora de sua especialização tendem a usá-las incorretamente
- Acesso a ferramentas delimitado: apenas ferramentas relevantes ao papel mais um conjunto limitado de utilitários transversais
- `tool_choice`: `"auto"`, `"any"` e seleção forçada (`{"type": "tool", "name": "..."}`)

### Habilidades chave:
- Restringir o conjunto de ferramentas de cada subagente ao que é relevante para seu papel
- Substituir ferramentas gerais por alternativas restritas (ex: `fetch_url` -> `load_document`)
- Usar `tool_choice: "any"` para garantir uma chamada de ferramenta em vez de uma resposta em texto
- Forçar uma chamada de ferramenta específica para garantir a ordem de execução

## 2.4 Integrando Servidores MCP no Claude Code e nos Fluxos de Trabalho do Agente

### Conhecimento chave:
- Escopo do servidor MCP: projeto (`.mcp.json`) para equipes vs usuário (`~/.claude.json`) para experimentos
- Substituição de variáveis de ambiente no `.mcp.json` (ex: `${GITHUB_TOKEN}`) para gerenciamento de segredos
- Ferramentas de todos os servidores MCP conectados são descobertas na conexão e ficam disponíveis simultaneamente
- Recursos MCP como "catálogos de conteúdo" (resumos de tarefas, esquemas de banco de dados) para reduzir chamadas exploratórias de ferramentas

### Habilidades chave:
- Configurar servidores MCP compartilhados no `.mcp.json` do projeto com tokens baseados em variáveis de ambiente
- Manter servidores pessoais/experimentais em `~/.claude.json`
- Dar preferência a servidores MCP da comunidade em vez de servidores customizados para integrações padrão

## 2.5 Selecionando e Aplicando Ferramentas Nativas (Read, Write, Edit, Bash, Grep, Glob)

### Conhecimento chave:
- **Grep**: busca dentro do conteúdo dos arquivos (nomes de funções, mensagens de erro, importações)
- **Glob**: localiza arquivos por padrões de nome/extensão
- **Read/Write**: operações em arquivos completos; **Edit**: alterações precisas via correspondências únicas de texto
- Se o Edit falhar devido a correspondências não únicas, faça fallback para Read + Write

### Habilidades chave:
- Usar Grep para busca de conteúdo e Glob para descoberta de arquivos por padrões
- Construir o entendimento incrementalmente: Grep em pontos de entrada, depois Read para rastrear fluxos
- Rastrear o uso de funções através de módulos wrappers

---

# Domínio 3: Configuração e Fluxos de Trabalho do Claude Code (20%)

## 3.1 Configurando o CLAUDE.md com Hierarquia, Escopo e Organização Modular

### Conhecimento chave:
- Hierarquia do CLAUDE.md: usuário (`~/.claude/CLAUDE.md`), projeto (`.claude/CLAUDE.md` ou `CLAUDE.md` na raiz) e nível de diretório (CLAUDE.md em subdiretórios)
- Configurações em nível de usuário aplicam-se apenas a um usuário e não são compartilhadas via VCS
- Sintaxe `@path` para referenciar arquivos externos (ex: `@./standards/coding-style.md`) para modularizar o CLAUDE.md
- O diretório `.claude/rules/` para arquivos de regras focados em tópicos em vez de um CLAUDE.md monolítico
- Regras de permissão em arquivos de configuração (`permissions.allow` / `ask` / `deny`, avaliadas deny → ask → allow) e hooks do Claude Code (`PreToolUse`, `PostToolUse`) impõem o que o CLAUDE.md só pode pedir

### Habilidades chave:
- Diagnosticar problemas de hierarquia (um novo membro da equipe perde instruções porque estão em nível de usuário em vez de nível de projeto)
- Usar `@path` (ex: `@./standards/testing.md`) para incluir seletivamente padrões no CLAUDE.md de cada pacote
- Dividir um CLAUDE.md grande em múltiplos arquivos em `.claude/rules/` (testing.md, api-conventions.md, deployment.md)
- Escolher entre CLAUDE.md (uma preferência), uma regra de permissão (uma proibição) e um hook (uma ação que deve rodar sempre)

## 3.2 Criando e Configurando Comandos Slash Customizados e Skills

### Conhecimento chave:
- **Comandos de projeto** em `.claude/commands/` (compartilhados via VCS) vs **comandos de usuário** em `~/.claude/commands/`
- Skills em `.claude/skills/` com frontmatter em `SKILL.md`: `context: fork`, `allowed-tools`, `argument-hint`
- `context: fork` executa a skill em um contexto de subagente isolado para não poluir a sessão principal
- Variantes pessoais de skills podem residir em `~/.claude/skills/` sob nomes diferentes

### Habilidades chave:
- Armazenar comandos slash de projeto em `.claude/commands/` para que toda a equipe os receba
- Usar `context: fork` para isolar skills com saída detalhada
- Usar `allowed-tools` para restringir quais ferramentas uma skill pode usar
- Usar `argument-hint` para solicitar parâmetros obrigatórios aos desenvolvedores

## 3.3 Usando Regras Específicas por Caminho para Carregamento Condicional de Convenções

### Conhecimento chave:
- Arquivos em `.claude/rules/` podem incluir no frontmatter YAML o campo `paths` para ativar regras com base em padrões glob
- Regras delimitadas por caminho carregam **apenas** ao editar arquivos correspondentes, economizando contexto e tokens
- Regras de caminho baseadas em glob podem ser preferíveis ao CLAUDE.md em nível de diretório quando convenções se aplicam a muitos diretórios (ex: testes)

### Habilidades chave:
- Criar arquivos em `.claude/rules/` com `paths: ["terraform/**/*"]` para carregar apenas ao trabalhar em arquivos correspondentes
- Usar padrões glob (`**/*.test.tsx`) para aplicar convenções por tipo de arquivo independentemente da localização
- Preferir regras específicas por caminho ao CLAUDE.md em nível de diretório quando convenções abrangem toda a base de código

## 3.4 Decidindo Quando Usar o Modo de Planejamento vs Execução Direta

### Conhecimento chave:
- **Modo de planejamento**: para tarefas complexas com grandes alterações, múltiplas abordagens viáveis e decisões arquiteturais
- **Execução direta**: para alterações simples e bem compreendidas (ex: adicionar uma única validação)
- O modo de planejamento permite a exploração segura da base de código antes de fazer alterações
- O subagente Explore isola a saída de descoberta detalhada

### Habilidades chave:
- Usar o modo de planejamento para tarefas com consequências arquiteturais (microsserviços, migrações tocando 45+ arquivos)
- Usar execução direta para correções com um stack trace claro em um único arquivo
- Usar o subagente Explore para evitar o esgotamento da janela de contexto em tarefas de múltiplas fases
- Combinar abordagens: planejar para descoberta, depois executar para implementação

## 3.5 Refinamento Iterativo para Melhoria Progressiva

### Conhecimento chave:
- Exemplos concretos de entrada/saída são a forma mais eficaz de comunicar expectativas
- **Iteração guiada por testes**: escreva os testes primeiro, depois itere com base nas falhas
- O padrão "entrevista": o Claude faz perguntas para trazer à tona considerações de design não óbvias
- Quando fornecer todos os problemas em uma única mensagem (interdependentes) vs sequencialmente (independentes)

### Habilidades chave:
- Fornecer 2 a 3 exemplos concretos de entrada/saída para esclarecer requisitos de transformação
- Construir conjuntos de testes com comportamento esperado, casos de borda e requisitos de desempenho antes da implementação
- Usar o padrão entrevista para trazer à tona aspectos de design (invalidação de cache, modos de falha)
- Fornecer casos de teste concretos com entradas de amostra e saídas esperadas para casos de borda

## 3.6 Integrando o Claude Code em Pipelines de CI/CD

### Conhecimento chave:
- A flag `-p` (ou `--print`) para modo não interativo em pipelines automatizados
- `--output-format json` e `--json-schema` para saídas estruturadas em CI
- O CLAUDE.md fornece contexto do projeto (padrões de testes, critérios de revisão) para o Claude Code disparado em CI
- **Isolamento de contexto de sessão**: a mesma sessão que gerou o código é menos eficaz em revisá-lo do que uma instância independente
- `--max-turns` e `--max-budget-usd` limitam execuções sem supervisão; `--system-prompt` substitui o prompt padrão, `--append-system-prompt` acrescenta a ele
- `REVIEW.md`: instruções do repositório apenas para revisão de código, lidas do branch base

### Habilidades chave:
- Rodar o Claude Code em CI com `-p` para evitar travamentos por entrada interativa
- Usar `--output-format json` + `--json-schema` para resultados estruturados (ex: comentários *inline* em PRs)
- Incluir resultados de revisões anteriores ao re-executar após novos commits (relatar apenas problemas novos/não corrigidos)
- Documentar padrões de testes e *fixtures* disponíveis no CLAUDE.md para melhorar a qualidade da geração de testes
- Incluir arquivos de teste existentes no contexto ao gerar novos testes para evitar duplicação e manter o estilo consistente
- Limitar execuções de CI com `--max-turns` e `--max-budget-usd`
- Colocar regras exclusivas de revisão no `REVIEW.md` e manter as convenções gerais no CLAUDE.md

---

# Domínio 4: Engenharia de Prompts e Saída Estruturada (20%)

## 4.1 Projetando Prompts com Critérios Explícitos para Aumentar a Precisão

### Conhecimento chave:
- Critérios explícitos são mais eficazes do que instruções vagas (ex: "aponte comentários apenas quando contradizem o código" vs "verifique a precisão dos comentários")
- Orientações genéricas como "seja mais conservador" funcionam pior do que critérios categóricos concretos
- O efeito de falsos positivos na confiança dos desenvolvedores: altas taxas de falsos positivos em algumas categorias minam a confiança em categorias precisas

### Habilidades chave:
- Definir critérios de revisão: o que relatar (bugs, segurança) vs o que ignorar (estilo menor)
- Desativar temporariamente categorias com altas taxas de falsos positivos
- Definir critérios explícitos de severidade com exemplos de código para cada nível

## 4.2 Usando Prompting Few-shot para Melhorar a Consistência da Saída

### Conhecimento chave:
- Exemplos few-shot são o método mais eficaz para produzir saídas consistentemente formatadas e acionáveis
- Few-shot pode demonstrar o tratamento de casos ambíguos (seleção de ferramentas, lacunas na cobertura de testes)
- Few-shot ajuda o modelo a generalizar para novos padrões em vez de apenas repetir padrões padrão
- Few-shot pode reduzir alucinações em tarefas de extração

### Habilidades chave:
- Fornecer de 2 a 4 exemplos direcionados para cenários ambíguos com justificativa
- Incluir exemplos few-shot que demonstrem o formato de saída (localização, problema, severidade, correção sugerida)
- Fornecer exemplos que diferenciem padrões de código aceitáveis de problemas reais
- Fornecer exemplos de extração correta a partir de documentos com estruturas diferentes

## 4.3 Impondo Saída Estruturada com `tool_use` e Esquemas JSON

### Conhecimento chave:
- `tool_use` com Esquemas JSON é a maneira mais confiável de garantir uma saída em conformidade com o esquema e eliminar erros de sintaxe JSON
- Com `tool_choice: "auto"` o modelo pode retornar texto; com `"any"` ele deve chamar uma ferramenta; a seleção forçada escolhe uma ferramenta específica
- Esquemas JSON estritos eliminam erros sintáticos, mas não evitam erros semânticos (totais não batem; valores nos campos errados)
- Design de esquema: campos obrigatórios vs opcional; enums com "other" mais uma string de detalhamento para extensibilidade

### Habilidades chave:
- Definir ferramentas de extração com esquemas JSON e analisar dados dos resultados de `tool_use`
- Usar `tool_choice: "any"` para garantir saída estruturada quando existem múltiplos esquemas
- Forçar uma chamada de ferramenta específica: `tool_choice: {"type": "tool", "name": "extract_metadata"}`
- Tornar campos opcionais/anuláveis quando a fonte pode não conter a informação, evitando a fabricação de valores
- Usar valores de enum como `"unclear"` e `"other"` mais campos de detalhamento para categorização extensível

## 4.4 Implementando Validação, Retentativas e Loops de Feedback para Qualidade de Extração

### Conhecimento chave:
- Retentativa com feedback de erro: inclua erros de validação concretos no prompt de retentativa para guiar as correções
- Retentativas são ineficazes quando a informação está simplesmente ausente na fonte
- Design de loop de feedback: rastreie o padrão que disparou o achado (`detected_pattern`)
- Erros semânticos (totais não batem) vs erros sintáticos (resolvidos por `tool_use`)

### Habilidades chave:
- Prompts de acompanhamento com o documento original, uma extração incorreta e erros específicos de validação
- Identificar quando a retentativa será ineficaz (a informação exigida está apenas em um documento externo)
- Incluir campos `detected_pattern` em achados para analisar falsos positivos
- Projetar autocorreção extraindo tanto o `calculated_total` quanto o `stated_total` para detectar divergências

## 4.5 Projetando Estratégias Eficientes de Processamento em Lote (Batch)

### Conhecimento chave:
- API de Message Batches: 50% de economia, janela de processamento de até 24 horas, sem garantias de SLA de latência
- Processamento em lote é adequado para tarefas não bloqueantes (relatórios noturnos, auditorias) e inadequado para tarefas bloqueantes (checagens pré-merge)
- A Batch API não suporta chamadas de ferramentas multi-turnos dentro de uma única requisição
- Campos `custom_id` correlacionam requisições/respostas dentro dos lotes

### Habilidades chave:
- Usar API síncrona para checagens bloqueantes; usar Batch API para cargas de trabalho noturnas/semanais
- Planejar a frequência de envio de lotes com base nas necessidades de SLA (ex: janelas de 4 horas para uma garantia de 30 horas com processamento de 24 horas)
- Tratar falhas re-enviando apenas os documentos que falharam (identificados por `custom_id`)
- Iterar em prompts usando uma amostra antes de rodar o processamento em larga escala

## 4.6 Projetando Arquiteturas de Revisão Multi-instância e Multi-passos

### Conhecimento chave:
- Limitações de autorevisão: o modelo retém o contexto do seu raciocínio e é menos provável que desafie suas próprias decisões
- Instâncias de revisão independentes (sem o contexto de geração) são melhores para encontrar problemas sutis
- Revisão multi-passos: análise local por arquivo mais um passo de integração entre arquivos para evitar a diluição da atenção

### Habilidades chave:
- Usar uma segunda instância independente do Claude para revisar alterações sem o contexto de geração
- Dividir revisões multi-arquivos em passagens por arquivo mais passagens de integração para análise de fluxo de dados entre arquivos
- Usar passos de verificação com confiança auto-avaliada para rotear revisões de forma calibrada

---

# Domínio 5: Gerenciamento de Contexto e Confiabilidade (15%)

## 5.1 Gerenciando o Contexto da Conversa para Preservar Informações Críticas

### Conhecimento chave:
- Riscos de sumarização progressiva: valores numéricos, porcentagens e datas são condensados em resumos vagos
- Efeito *lost-in-the-middle*: modelos processam de forma confiável o início e o fim de entradas longas, mas podem perder achados no meio
- Saídas de ferramentas podem se acumular no contexto desproporcionalmente à relevância (40+ campos quando 5 são necessários)
- A importância de enviar o histórico completo da conversa nas requisições subsequentes à API
- Janelas deslizantes sobre o histórico da conversa e os resultados recuperados: manter os turnos mais recentes completos, resumir ou descartar os mais antigos
- Definições de ferramentas também ocupam contexto: o nome, a descrição e o esquema de cada ferramenta são enviados em toda requisição

### Habilidades chave:
- Extrair fatos transacionais para um bloco persistente de "fatos do caso" fora do histórico sumarizado
- Filtrar saídas detalhadas de ferramentas para manter apenas campos relevantes
- Colocar descobertas principais no início dos dados agregados com cabeçalhos de seção explícitos
- Exigir que subagentes incluam metadados (datas, fontes) nas saídas estruturadas
- Dar a um agente apenas as ferramentas de que sua tarefa precisa, para economizar contexto e melhorar a seleção de ferramentas

## 5.2 Projetando Padrões Eficazes de Escalação e Resolvendo Ambiguidades

### Conhecimento chave:
- Gatilhos de escalação adequados: solicitação explícita por um humano, lacunas/exceções em políticas, incapacidade de progredir
- Escalação imediata (solicitação explícita) vs tentativa de resolução (dentro do escopo do agente)
- Análise de sentimento e auto-avaliação de confiança do modelo são indicadores não confiáveis para a complexidade do caso
- Múltiplas correspondências de clientes exigem a solicitação de identificadores adicionais, e não adivinhação heurística

### Habilidades chave:
- Critérios explícitos de escalação com exemplos few-shot no system prompt
- Executar solicitações explícitas por um humano imediatamente sem investigações adicionais
- Escalar quando a política for ambígua ou omissa para uma solicitação específica
- Pedir identificadores adicionais quando os resultados de ferramentas contiverem múltiplas correspondências

## 5.3 Implementando Estratégias de Propagação de Erro em Sistemas Multi-agente

### Conhecimento chave:
- Contexto de erro estruturado (tipo de falha, busca realizada, resultados parciais, alternativas) permite uma recuperação mais inteligente pelo coordenador
- Distinguir falhas de acesso (timeouts exigem decisão de retentativa) de resultados vazios válidos (sem correspondências)
- Status de erro genéricos ("busca indisponível") escondem contexto valioso do coordenador
- Supressão silenciosa ou abortar todo o fluxo em uma única falha são ambos anti-padrões

### Habilidades chave:
- Retornar contexto de erro estruturado: tipo de falha, o que foi tentado, resultados parciais, alternativas possíveis
- Distinguir falhas de acesso de resultados vazios válidos
- Executar recuperação local em subagentes para falhas transitórias; propagar apenas erros não recuperáveis com resultados parciais
- Anotar a cobertura na síntese: o que é bem fundamentado vs onde permanecem lacunas

## 5.4 Gerenciando o Contexto de Forma Eficiente ao Investigar Grandes Bases de Código

### Conhecimento chave:
- Degradação de contexto em sessões longas: o modelo começa a produzir respostas instáveis e a se referir a "padrões típicos" em vez de classes específicas
- Arquivos de rascunho (*scratchpad*) preservam descobertas chave através das fronteiras de contexto
- Delegar a subagentes isola a saída de descoberta detalhada
- Persistência de estado estruturado permite a recuperação contra falhas (*crashes*)

### Habilidades chave:
- Disparar subagentes para questões específicas enquanto mantém a coordenação de alto nível no agente principal
- Usar arquivos de rascunho para armazenar descobertas principais e referenciá-las posteriormente
- Sumarizar descobertas principais antes de disparar subagentes da próxima fase
- Usar `/compact` para reduzir o uso de contexto durante investigações longas

## 5.5 Projetando Fluxos com Supervisão Humana e Calibração de Confiança

### Conhecimento chave:
- Métricas agregadas (ex: 97% de precisão geral) podem mascarar desempenho ruim em tipos específicos de documentos ou campos
- Amostragem aleatória estratificada mede taxas de erro em extrações de alta confiança
- Calibração de confiança em nível de campo usando conjuntos de validação rotulados
- Validar a precisão por tipo de documento e segmento de campo antes de automatizar

### Habilidades chave:
- Implementar amostragem aleatória estratificada para detectar novos padrões de erro
- Analisar a precisão por tipo de documento e campo para validar desempenho estável
- Gerar pontuações de confiança em nível de campo e calibrar limiares de revisão usando dados rotulados
- Rotear extrações de baixa confiança ou fontes ambíguas para revisão humana

## 5.6 Preservando a Proveniência e Tratando a Incerteza em Sínteses de Múltiplas Fontes

### Conhecimento chave:
- A atribuição é perdida durante a sumarização se os mapeamentos "afirmação → fonte" não forem preservados
- Mapeamentos estruturados devem ser preservados durante a agregação
- Tratar estatísticas conflitantes anotando os conflitos com atribuição em vez de escolher arbitrariamente um valor
- Incluir datas de publicação/coleta para evitar mal-entender diferenças temporais como contradições

### Habilidades chave:
- Exigir que subagentes gerem mapeamentos "afirmação → fonte" (URL, nome do documento, citações)
- Estruturar relatórios para separar descobertas consolidadas daquelas sob disputa
- Preservar valores conflitantes com anotações e passá-los ao coordenador para reconciliação
- Incluir datas de publicação para interpretação temporal correta
- Renderizar conteúdo por tipo: dados financeiros como tabelas, notícias como texto corrido, descobertas técnicas como listas estruturadas

---

# Exercícios Práticos

## Exercício 1: Agente Multi-ferramentas com Lógica de Escalação

**Objetivo:** Projetar um loop de agente com integração de ferramentas, tratamento de erros estruturado e escalação.

**Passos:**
1. Definir 3–4 ferramentas MCP com descrições detalhadas (inclua duas ferramentas semelhantes para testar a seleção de ferramentas)
2. Implementar um loop de agente verificando `stop_reason` (`"tool_use"` / `"end_turn"`)
3. Adicionar respostas de erro estruturadas: `errorCategory`, `isRetryable`, descrição
4. Implementar um hook interceptador que bloqueie operações acima de um limite e redirecione para escalação
5. Testar com solicitações de múltiplos aspectos

**Domínios:** 1 (Arquitetura de agentes), 2 (Ferramentas e MCP), 5 (Contexto e confiabilidade)

---

## Exercício 2: Configurando o Claude Code para Desenvolvimento em Equipe

**Objetivo:** Configurar CLAUDE.md, comandos customizados, regras específicas por caminho e servidores MCP.

**Passos:**
1. Criar um CLAUDE.md em nível de projeto com padrões universais
2. Criar arquivos em `.claude/rules/` com frontmatter YAML para diferentes áreas de código (`paths: ["src/api/**/*"]`, `paths: ["**/*.test.*"]`)
3. Criar uma skill de projeto em `.claude/skills/` com `context: fork` e `allowed-tools`
4. Configurar um servidor MCP no `.mcp.json` com variáveis de ambiente + um override pessoal em `~/.claude.json`
5. Testar o modo de planejamento vs execução direta em tarefas de diferentes complexidades

**Domínios:** 3 (Configuração do Claude Code), 2 (Ferramentas e MCP)

---

## Exercício 3: Pipeline de Extração de Dados Estruturados

**Objetivo:** Esquemas JSON, `tool_use` para saída estruturada, loops de validação/retentativa, processamento em lote.

**Passos:**
1. Definir uma ferramenta de extração com um esquema JSON (campos obrigatórios/opcionais, enums com "other", campos anuláveis)
2. Construir um loop de validação: ao ocorrer erro, tentar novamente com o documento, a extração incorreta e o erro de validação específico
3. Adicionar exemplos few-shot para documentos com estruturas diferentes
4. Usar processamento em lote via Message Batches API: 100 documentos, tratar falhas via `custom_id`
5. Roteamento para humanos: pontuações de confiança em nível de campo, análise por tipo de documento

**Domínios:** 4 (Engenharia de prompts), 5 (Contexto e confiabilidade)

---

## Exercício 4: Projetando e Depurando um Pipeline de Pesquisa Multi-agente

**Objetivo:** Orquestração de subagentes, passagem de contexto, propagação de erro, síntese com rastreamento de fontes.

**Passos:**
1. Um coordenador com 2+ subagentes (`allowedTools` inclui `"Agent"`, chamado `"Task"` no guia do exame; o contexto é passado explicitamente em prompts)
2. Rodar subagentes em paralelo via múltiplas chamadas `Task` em uma única resposta
3. Exigir saída estruturada de subagentes: afirmação, citação, URL da fonte, data de publicação
4. Simular um timeout de subagente: retornar contexto de erro estruturado ao coordenador e continuar com resultados parciais
5. Testar com dados conflitantes: preservar ambos os valores com atribuição; separar achados confirmados vs disputados

**Domínios:** 1 (Arquitetura de agentes), 2 (Ferramentas e MCP), 5 (Contexto e confiabilidade)

---

# Apêndice: Tecnologias e Conceitos

| Tecnologia | Aspectos chave |
|---|---|
| **Claude Agent SDK** | AgentDefinition, loops de agentes, `stop_reason`, hooks (PostToolUse), disparo de subagentes via Task (agora a ferramenta Agent), `allowedTools` |
| **Model Context Protocol (MCP)** | Servidores MCP, ferramentas, recursos, `isError`, descrições de ferramentas, `.mcp.json`, variáveis de ambiente |
| **Claude Code** | Hierarquia CLAUDE.md, `.claude/rules/` com padrões glob, `.claude/commands/`, `.claude/skills/` com SKILL.md, modo de planejamento, `/compact`, `--resume`, `fork_session`, regras de permissão, hooks nas configurações, `REVIEW.md` |
| **Claude Code CLI** | `-p` / `--print` para modo não interativo, `--output-format json`, `--json-schema`, `--max-turns`, `--max-budget-usd`, `--system-prompt`, `--append-system-prompt`, `--fork-session` |
| **Claude API** | `tool_use` com esquemas JSON, `tool_choice` ("auto"/"any"/forçada/"none"), `stop_reason`, `max_tokens`, system prompts |
| **Message Batches API** | 50% de economia, janela de até 24h, `custom_id`, sem chamadas de ferramentas multi-turnos |
| **Esquema JSON (JSON Schema)** | Obrigatório vs opcional, campos anuláveis, tipos enum, "other" + detalhe, modo estrito |
| **Pydantic** | Validação de esquema, erros semânticos, loops de validação/retentativa |
| **Ferramentas Nativas (*Built-in*)** | Read, Write, Edit, Bash, Grep, Glob — propósito e critérios de seleção |
| **Prompting Few-shot** | Exemplos direcionados para situações ambíguas, generalização para novos padrões |
| **Encadeamento de Prompts** | Decomposição sequencial em passagens focadas |
| **Janela de Contexto** | Orçamentos de tokens, sumarização progressiva, "lost in the middle", arquivos de rascunho (*scratchpad*), janelas deslizantes, tamanho das definições de ferramentas |
| **Gerenciamento de Sessão** | Resume, `fork_session`, sessões nomeadas, isolamento de contexto |
| **Calibração de Confiança** | Pontuação em nível de campo, calibração em conjuntos rotulados, amostragem estratificada |

---

# Tópicos Fora do Escopo

Os seguintes tópicos correlatos **NÃO** serão cobrados no exame:

- Ajuste fino (*Fine-tuning*) de modelos Claude ou treinamento de modelos customizados
- Autenticação na API do Claude, faturamento ou gerenciamento de conta
- Implementação detalhada em linguagens de programação ou frameworks específicos (além do necessário para configuração de ferramentas/esquemas)
- Implantação ou hospedagem de servidores MCP (infraestrutura, redes, orquestração de contêineres)
- Arquitetura interna do Claude, processo de treinamento ou pesos do modelo
- IA Constitucional (*Constitutional AI*), RLHF ou metodologias de treinamento de segurança
- Modelos de embedding ou detalhes de implementação de bancos de dados vetoriais
- Uso de computador (*Computer use* — automação de navegador, interação com desktop)
- Capacidades de análise de imagem (Visão)
- API de streaming ou eventos enviados pelo servidor (*server-sent events*)
- Limites de taxa (*rate limiting*), cotas ou cálculos detalhados de custos de API
- OAuth, rotação de chaves de API ou detalhes de protocolos de autenticação
- Configurações específicas de provedores de nuvem (AWS, GCP, Azure)
- Benchmarks de desempenho ou métricas de comparação de modelos
- Detalhes de implementação de cache de prompt (além de saber que ele existe)
- Contagem detalhada de tokens ou algoritmos de tokenização

---

# Recomendações de Preparação

1. **Construa um agente com o Claude Agent SDK** — implemente um loop agêntico completo com chamadas de ferramentas, tratamento de erros e gerenciamento de sessão. Pratique subagentes e a passagem explícita de contexto.

2. **Configure o Claude Code para um projeto real** — use a hierarquia de CLAUDE.md, regras específicas por caminho em `.claude/rules/`, skills com `context: fork` e `allowed-tools`, e integração com servidores MCP.

3. **Projete e teste ferramentas MCP** — escreva descrições que diferenciem ferramentas semelhantes, retorne erros estruturados com categorias e flags de retentativa, e teste com solicitações ambíguas de usuários.

4. **Construa um pipeline de extração de dados** — use `tool_use` com esquemas JSON, loops de validação/retentativa, campos opcionais/anuláveis e processamento em lote via Message Batches API.

5. **Pratique engenharia de prompt** — adicione exemplos few-shot para cenários ambíguos, critérios de revisão explícitos e arquiteturas de múltiplas passagens para revisões de código grandes.

6. **Estude padrões de gerenciamento de contexto** — extraia fatos de saídas verbosas, use arquivos de rascunho (*scratchpad*) e delegue a exploração a subagentes para lidar com os limites de contexto.

7. **Entenda escalação e human-in-the-loop** — quando escalar (lacunas na política, pedido explícito do usuário, incapacidade de avançar) e fluxos de roteamento baseados em confiança.

8. **Faça um simulado** antes do exame real. Ele usa os mesmos cenários e formato.

---

<!-- claude-guides-cta -->
> **Pratique online:** questões gratuitas e simulados cronometrados para as cinco certificações Claude em [claude-guides.com](https://claude-guides.com/pt-br/?utm_source=github&utm_medium=study_guide&utm_campaign=guide_pt-br)
