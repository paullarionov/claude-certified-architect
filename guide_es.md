# Certificación Claude Certified Architect -- Foundations

## Guía de estudio (basada en la guía oficial del examen)

<!-- claude-guides-cta -->
> **Practica en línea:** preguntas de práctica gratuitas y exámenes cronometrados para las cinco certificaciones de Claude en [claude-guides.com](https://claude-guides.com/es/?utm_source=github&utm_medium=study_guide&utm_campaign=guide_es)

---

## Introducción

La certificación **Claude Certified Architect -- Foundations** confirma que el profesional puede tomar decisiones bien fundamentadas sobre compensaciones al implementar soluciones reales basadas en Claude. El examen prueba conocimientos básicos sobre Claude Code, Claude Agent SDK, Claude API y Model Context Protocol (MCP) -- las tecnologías clave para crear aplicaciones de producción con Claude.

Las preguntas del examen se basan en escenarios realistas de la práctica: construcción de sistemas de agentes para soporte al cliente, diseño de pipelines de investigación multiagente, integración de Claude Code en CI/CD, creación de herramientas de productividad para desarrolladores y extracción de datos estructurados de documentos no estructurados.

---

## Candidato objetivo

El candidato ideal es un **arquitecto de soluciones (solution architect)** que diseña e implementa aplicaciones de producción con Claude. Se requiere experiencia de al menos 6 meses con las siguientes tecnologías:

- **Claude Agent SDK** -- orquestación multiagente, delegación a subagentes, integración de herramientas, hooks de ciclo de vida
- **Claude Code** -- CLAUDE.md, servidores MCP, Agent Skills, modo de planificación
- **Model Context Protocol (MCP)** -- herramientas, recursos para integración con backend
- **Ingeniería de prompts** -- esquemas JSON, ejemplos few-shot, plantillas de extracción de datos
- **Ventanas de contexto** -- trabajo con documentos largos, transferencias multiagente
- **Pipelines CI/CD** -- revisión automática de código, generación de pruebas
- **Escalado y confiabilidad** -- manejo de errores, human-in-the-loop

---

## Formato del examen

| Parámetro | Valor |
|---|---|
| Tipo de preguntas | Opción múltiple (1 correcta de 4) |
| Puntuación | Escala 100-1000, puntuación de aprobación **720** |
| Penalización por adivinanza | No (¡responde todas las preguntas!) |
| Escenarios | 4 de 6 posibles (seleccionados al azar) |

---

## Contenido del examen: 5 dominios

| Dominio | Peso |
|---|---|
| 1. Arquitectura de agentes y orquestación | **27%** |
| 2. Diseño de herramientas e integración MCP | **18%** |
| 3. Configuración y flujos de trabajo de Claude Code | **20%** |
| 4. Ingeniería de prompts y salida estructurada | **20%** |
| 5. Gestión de contexto y confiabilidad | **15%** |

---

## Escenarios del examen

### Escenario 1: Agente de soporte al cliente
Creas un agente para procesar devoluciones, disputas de facturas y problemas de cuenta usando Claude Agent SDK. El agente utiliza herramientas MCP (`get_customer`, `lookup_order`, `process_refund`, `escalate_to_human`). Objetivo: resolución de 80%+ en el primer contacto con escalada adecuada.

### Escenario 2: Generación de código con Claude Code
Utilizas Claude Code para acelerar el desarrollo: generación de código, refactorización, depuración, documentación. Necesitas integrarlo con comandos slash personalizados, configuraciones CLAUDE.md y entender cuándo usar el modo de planificación.

### Escenario 3: Sistema de investigación multiagente
Un agente coordinador delega tareas a subagentes especializados: búsqueda en internet, análisis de documentos, síntesis y generación de reportes. El sistema debe generar reportes completos con citas.

### Escenario 4: Herramientas de productividad para desarrolladores
El agente ayuda a los ingenieros a explorar bases de código desconocidas, generar código boilerplate y automatizar tareas rutinarias. Se utilizan herramientas integradas (Read, Write, Bash, Grep, Glob) y servidores MCP.

### Escenario 5: Claude Code para integración continua
Integración de Claude Code en pipelines CI/CD para revisión automática de código, generación de pruebas y retroalimentación en pull requests. Necesitas diseñar prompts con mínimos falsos positivos.

### Escenario 6: Extracción de datos estructurados
El sistema extrae información de documentos no estructurados, valida el resultado usando esquemas JSON y mantiene alta precisión. Debe manejar correctamente casos límite.

---

# Documentación oficial

| Recurso | URL |
|---|---|
| **Claude API -- Messages** | https://platform.claude.com/docs/en/api/messages |
| **Claude API -- Tool Use** | https://platform.claude.com/docs/en/agents-and-tools/tool-use/overview |
| **Claude API -- Message Batches** | https://platform.claude.com/docs/en/build-with-claude/batch-processing |
| **Claude Agent SDK -- Descripción general** | https://code.claude.com/docs/en/agent-sdk/overview |
| **Claude Agent SDK -- Hooks** | https://code.claude.com/docs/en/agent-sdk/hooks |
| **Claude Agent SDK -- Subagentes** | https://code.claude.com/docs/en/agent-sdk/subagents |
| **Claude Agent SDK -- Sesiones** | https://code.claude.com/docs/en/agent-sdk/sessions |
| **Model Context Protocol (MCP)** | https://modelcontextprotocol.io/ |
| **MCP -- Herramientas** | https://modelcontextprotocol.io/specification/2026-07-28/server/tools |
| **MCP -- Recursos** | https://modelcontextprotocol.io/specification/2026-07-28/server/resources |
| **MCP -- Servidores** | https://modelcontextprotocol.io/docs/learn/server-concepts |
| **Claude Code -- Documentación** | https://code.claude.com/docs/en/overview |
| **Claude Code -- CLAUDE.md y memoria** | https://code.claude.com/docs/en/memory |
| **Claude Code -- Skills (incluyendo comandos slash)** | https://code.claude.com/docs/en/skills |
| **Claude Code -- Hooks** | https://code.claude.com/docs/en/hooks |
| **Claude Code -- Subagentes** | https://code.claude.com/docs/en/sub-agents |
| **Claude Code -- Integración MCP** | https://code.claude.com/docs/en/mcp |
| **Claude Code -- GitHub Actions CI/CD** | https://code.claude.com/docs/en/github-actions |
| **Claude Code -- GitLab CI/CD** | https://code.claude.com/docs/en/gitlab-ci-cd |
| **Claude Code -- Modo sin interfaz (no interactivo)** | https://code.claude.com/docs/en/headless |
| **Guía de ingeniería de prompts** | https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/overview |
| **Extended Thinking** | https://platform.claude.com/docs/en/build-with-claude/extended-thinking |
| **Anthropic Cookbook (ejemplos de código)** | https://github.com/anthropics/anthropic-cookbook |

---

# PARTE I: BASE TEÓRICA

En esta sección se explica toda la teoría necesaria para aprobar el examen. El material está organizado por tecnologías y conceptos, no por dominios del examen -- esto permite una comprensión más profunda de cada tema.

---

# Capítulo 1: Claude API -- fundamentos de interacción con el modelo

> Documentación: [Messages API](https://platform.claude.com/docs/en/api/messages) | [Ingeniería de prompts](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/overview)

## 1.1 Estructura de una solicitud API

Claude API funciona en el principio "solicitud-respuesta". Cada solicitud a Claude Messages API contiene:

```json
{
  "model": "claude-sonnet-4-6",
  "max_tokens": 1024,
  "system": "Eres un asistente útil.",
  "messages": [
    {"role": "user", "content": "¡Hola!"},
    {"role": "assistant", "content": "¡Hola!"},
    {"role": "user", "content": "¿Cómo estás?"}
  ],
  "tools": [...],
  "tool_choice": {"type": "auto"}
}
```

**Campos clave:**
- `model` -- selección del modelo (`claude-opus-5-6`, `claude-sonnet-5-6`, `claude-haiku-5-5`)
- `max_tokens` -- número máximo de tokens en la respuesta
- `system` -- prompt del sistema (establece el comportamiento del modelo)
- `messages` -- historial de conversación (**es obligatorio pasar el historial completo** para mantener la coherencia)
- `tools` -- definiciones de herramientas disponibles
- `tool_choice` -- estrategia de selección de herramientas

## 1.2 Roles de los mensajes

El array `messages` utiliza dos roles conversacionales más un rol instructivo:
- `user` -- mensajes del usuario, incluidos los resultados de herramientas (se envían como un bloque de contenido `tool_result` dentro de un mensaje con rol `user`, no como un rol `tool` independiente)
- `assistant` -- respuestas del modelo (se incluyen al pasar el historial), incluidas las solicitudes de uso de herramientas (bloques de contenido `tool_use`)
- `system` -- se puede establecer mediante el campo de nivel superior `system` (se aplica desde el primer turno) o de forma intercalada en `messages` como `{"role": "system", ...}` (se aplica a partir de ese punto, sujeto a reglas de colocación específicas; ver más abajo)

Los resultados de herramientas no se envían como un mensaje con rol `"tool"`. Se envían como un mensaje con rol `user` cuyo contenido incluye un bloque de contenido `tool_result`:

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

`system` también puede aparecer directamente como rol dentro del array `messages`, no solo mediante el parámetro `system` de nivel superior. Esto está pensado para añadir instrucciones a mitad de la conversación sin invalidar el prefijo cacheado del campo `system` de nivel superior. Tiene reglas de colocación específicas:
- Debe seguir inmediatamente a un turno `user` (incluido uno con bloques `tool_result`) o a un turno `assistant` que termine con uso de una herramienta del servidor.
- Debe preceder a un turno `assistant` o ser el último elemento del array.
- No puede situarse entre un bloque `tool_use` y su `tool_result`; hacerlo devuelve un error 400.
- Los mensajes `system` posteriores (incluidos los intercalados a mitad de conversación) tienen prioridad sobre los anteriores y sobre el campo `system` de nivel superior para los turnos siguientes.

**Crítico:** en cada solicitud a la API, debes pasar el **historial completo de conversación**. El modelo no mantiene estado entre solicitudes -- cada llamada es independiente.

## 1.3 El campo stop_reason en la respuesta

La respuesta de Claude API contiene un campo `stop_reason` que determina por qué el modelo dejó de generar:

| Valor | Descripción | Acción |
|---|---|---|
| `"end_turn"` | El modelo completó su respuesta | Mostrar resultado al usuario |
| `"tool_use"` | El modelo quiere llamar una herramienta | Ejecutar la herramienta, devolver el resultado |
| `"max_tokens"` | Se alcanzó el límite de tokens | La respuesta está truncada, puede ser necesario aumentar el límite |
| `"stop_sequence"` | Se encontró una secuencia de parada | Procesar según la lógica |
| `"pause_turn"` | Una herramienta de servidor de larga duración pausó el turno | Devolver la respuesta tal cual para que Claude continúe |
| `"refusal"` | Los clasificadores de seguridad rechazaron la solicitud | No reintentar la misma entrada; revisar `stop_details` |
| `"model_context_window_exceeded"` | La ventana de contexto se llenó | Recortar o resumir el contexto y luego continuar |

Para los sistemas de agentes, los más importantes son `"tool_use"` y `"end_turn"` -- controlan el ciclo del agente.

## 1.4 Prompt del sistema (system prompt)

El prompt del sistema es un mensaje especial que establece el contexto y las reglas de comportamiento del modelo. Tiene estas características:
- No es parte del array `messages`, sino que se transmite en el campo `system`
- Tiene prioridad sobre los mensajes del usuario
- Se carga una vez y actúa durante toda la conversación
- Se utiliza para establecer el rol, limitaciones, formato de salida

**Importante para el examen:** las formulaciones en el prompt del sistema pueden crear asociaciones no intencionadas con las herramientas. Por ejemplo, la instrucción "siempre verifica el cliente" puede hacer que el modelo llame a `get_customer` demasiado frecuentemente, incluso cuando no es necesario.

## 1.5 Ventana de contexto

La ventana de contexto es el volumen total de texto (en tokens) que el modelo puede procesar simultáneamente. Incluye:
- El prompt del sistema
- Todo el historial de mensajes
- Definiciones de herramientas
- Resultados de llamadas a herramientas

**Problemas clave de la ventana de contexto:**

1. **Efecto "pérdida en el medio" (lost-in-the-middle):** los modelos procesan confiablemente la información al principio y al final de una entrada larga, pero pueden perder datos del medio. Solución -- coloca la información clave al principio o al final.

2. **Acumulación de resultados de herramientas:** cada llamada a una herramienta agrega su resultado al contexto. Si una herramienta devuelve 40+ campos pero solo 5 son relevantes -- se desperdicia el 87% del contexto.

3. **Sumarización progresiva:** al condensar el historial, se pierden valores numéricos exactos, porcentajes y fechas, convirtiéndose en expresiones vagas como "aproximadamente", "alrededor de", "algunos".

---

# Capítulo 2: Herramientas (Tools) y tool_use

> Documentación: [Tool Use](https://platform.claude.com/docs/en/agents-and-tools/tool-use/overview)

## 2.1 ¿Qué es tool_use?

`tool_use` es un mecanismo que permite a Claude llamar funciones externas. El modelo no ejecuta código directamente -- genera una solicitud estructurada para llamar una herramienta, y tu código la ejecuta y devuelve el resultado.

## 2.2 Definición de una herramienta

Cada herramienta se define mediante un esquema JSON:

```json
{
  "name": "get_customer",
  "description": "Busca un cliente por email o ID. Devuelve el perfil del cliente, incluyendo nombre, email, historial de pedidos y estado de cuenta. Usa esta herramienta ANTES de lookup_order para verificar la identidad del cliente. Acepta email (formato: user@domain.com) o customer_id numérico.",
  "input_schema": {
    "type": "object",
    "properties": {
      "email": {"type": "string", "description": "Email del cliente"},
      "customer_id": {"type": "integer", "description": "ID numérico del cliente"}
    },
    "required": []
  }
}
```

**Aspectos críticos de la descripción de la herramienta:**

1. **La descripción es el mecanismo principal de selección.** El LLM elige la herramienta según su descripción. Descripciones mínimas ("Retrieves customer information") llevan a selecciones erróneas entre herramientas similares.

2. **Incluye en la descripción:**
   - Qué exactamente hace la herramienta y qué devuelve
   - Formatos de entrada y ejemplos de valores
   - Casos límite y limitaciones
   - Cuándo usar esta herramienta vs alternativas similares

3. **Evita:** descripciones idénticas o superpuestas para diferentes herramientas. Si `analyze_content` y `analyze_document` tienen descripciones casi idénticas -- el modelo se confundirá.

4. **Preferencia de herramientas integradas sobre MCP:** Los agentes pueden preferir herramientas integradas (Read, Grep) en lugar de herramientas MCP con funcionalidad similar. Para evitar esto, refuerza las descripciones de herramientas MCP -- especifica ventajas concretas, datos únicos o contexto que las herramientas integradas no proporcionan.

## 2.3 Parámetro tool_choice

`tool_choice` controla cómo el modelo selecciona herramientas:

| Valor | Comportamiento | Cuándo usar |
|---|---|---|
| `{"type": "auto"}` | El modelo decide: llamar una herramienta o responder con texto | Por defecto, para la mayoría de casos |
| `{"type": "any"}` | El modelo **debe** llamar alguna herramienta | Cuando necesitas salida estructurada garantizada |
| `{"type": "tool", "name": "extract_metadata"}` | El modelo **debe** llamar una herramienta específica | Para forzar un orden de ejecución |

**Escenarios importantes:**
- `tool_choice: "any"` + varias herramientas de extracción -- el modelo selecciona la apropiada, pero garantiza devolver datos estructurados
- Selección forzada -- cuando necesitas asegurar un primer paso específico (por ejemplo, primero `extract_metadata`, luego enriquecimiento)
- `{"type": "none"}` -- las herramientas siguen definidas, pero el modelo responde con texto

> **Nota (documentación actual):** el examen evalúa `auto`, `any` y la selección forzada tal como se describe arriba. En los modelos más nuevos (Claude Opus 5.6/5.5, Sonnet 5.6/5.5, Fable 5.2/5.1) la API rechaza `any` y `tool` forzado con un error 400; ahí la salida estructurada garantizada se obtiene con herramientas `strict: true` o con `output_config.format`.

## 2.4 Esquemas JSON para salida estructurada

Usar `tool_use` con esquemas JSON es la forma **más confiable** de obtener salida estructurada de Claude. Con `strict: true` en la herramienta (o con JSON outputs mediante `output_config.format`), esto:
- Garantiza la corrección sintáctica del JSON (sin llaves sin cerrar, comas adicionales)
- Asegura conformidad con la estructura (campos requeridos presentes)
- **NO garantiza** corrección semántica (los valores pueden ser incorrectos)

**Diseño de esquema -- principios clave:**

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
      "description": "Detalles si category = 'other' u 'unclear'"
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
      "description": "Null si la información no se encuentra en la fuente"
    }
  },
  "additionalProperties": false,
  "required": ["category", "severity"]
}
```

**Reglas de diseño de esquemas:**
1. **Required vs Optional:** marca campos como required solo si la información siempre está disponible. Los campos obligatorios fuerzan al modelo a inventar valores si no están en la fuente.
2. **Campos nullables:** usa `"type": ["string", "null"]` para información que puede no estar presente. El modelo devolverá `null` en lugar de inventar.
3. **Enum con `"other"`:** para categorización, agrega `"other"` + detail string para no perder datos fuera de categorías predefinidas.
4. **Enum `"unclear"`:** para casos donde el modelo no puede determinar la categoría con precisión -- un `"unclear"` honesto es mejor que una categoría errónea.

## 2.5 Distinción entre errores sintácticos y semánticos

| Tipo de error | Ejemplo | Solución |
|---|---|---|
| **Sintáctico** | JSON inválido, tipo de campo incorrecto | `tool_use` con esquema JSON (lo elimina completamente) |
| **Semántico** | Los totales de las filas no coinciden, valor en campo incorrecto, fabricación | Validaciones, reintento con retroalimentación, auto-corrección |

---

# Capítulo 3: Claude Agent SDK -- construcción de sistemas de agentes

> Documentación: [Agent SDK](https://code.claude.com/docs/en/agent-sdk/overview) | [Hooks](https://code.claude.com/docs/en/agent-sdk/hooks) | [Subagents](https://code.claude.com/docs/en/agent-sdk/subagents) | [Sessions](https://code.claude.com/docs/en/agent-sdk/sessions)

## 3.1 ¿Qué es el ciclo de agente (Agentic Loop)?

El ciclo de agente es el patrón principal para ejecutar tareas de forma autónoma. El modelo no solo responde a una pregunta, sino que ejecuta una secuencia de acciones:

```
1. Enviar solicitud a Claude con herramientas
2. Obtener respuesta
3. Verificar stop_reason:
   - "tool_use" -> ejecutar herramienta, agregar resultado al historial, ir al paso 1
   - "end_turn" -> tarea completada, mostrar resultado al usuario
4. Repetir hasta finalización
```

**Este es un enfoque impulsado por el modelo (model-driven):** Claude decide qué herramienta llamar a continuación basándose en el contexto y los resultados de acciones anteriores. Esto lo diferencia de los árboles de decisión predefinidos, donde la secuencia de acciones es rígida.

**Antipatrones (qué evitar):**
- Analizar el texto del asistente para determinar finalización ("Tarea completada" en el texto de respuesta)
- Establecer un límite arbitrario de iteraciones (por ejemplo, `max_iterations=5`) como mecanismo de parada principal
- Verificar el contenido de texto de la respuesta como indicador de finalización

**Enfoque correcto:** la única señal confiable de finalización es `stop_reason == "end_turn"`.

## 3.2 Configuración de AgentDefinition

`AgentDefinition` es el objeto de configuración del agente en Claude Agent SDK:

```python
customer_support_agent = AgentDefinition(
    description="Procesa solicitudes de clientes sobre devoluciones y problemas de pedidos",
    prompt="Eres un agente de soporte al cliente...",
    tools=["mcp__support__get_customer", "mcp__support__lookup_order",
           "mcp__support__process_refund", "mcp__support__escalate_to_human"],
)
options = ClaudeAgentOptions(agents={"customer_support": customer_support_agent})
```

**Parámetros clave:**
- `description` -- identificación y descripción del agente
- `prompt` -- prompt del sistema con instrucciones
- `tools` -- lista de herramientas permitidas (principio de privilegios mínimos)

## 3.3 Hub-and-spoke: coordinador y subagentes

La arquitectura multiagente se construye con el principio "hub-and-spoke" (topología en estrella):

```
         Coordinador
        /     |      \
  Subagente1  Subagente2  Subagente3
  (búsqueda) (análisis)    (síntesis)
```

**El coordinador es responsable de:**
- Descomposición de la tarea en subtareas
- Decidir qué subagentes se necesitan (selección dinámica, no siempre todo el pipeline)
- Delegar tareas a subagentes
- Agregar y validar resultados
- Manejo de errores y reintentos
- Comunicación de resultados al usuario

**Principio crítico: los subagentes tienen contexto aislado.**
- Los subagentes **NO heredan** automáticamente el historial de conversación del coordinador
- Todo el contexto debe ser **pasado explícitamente** en el prompt del subagente
- Los subagentes no comparten memoria entre llamadas
- Toda comunicación pasa por el coordinador (para observabilidad y control de errores)

## 3.4 Herramienta Task para generar subagentes

Los subagentes se generan a través de la herramienta `Task`:

> **Nota (documentación actual):** Claude Code v2.1.63 renombró la herramienta a `Agent`, y el Agent SDK también usa `Agent`. La guía de examen todavía la llama `Task`, así que espera ese nombre en el examen.

```python
# allowed_tools del coordinador debe incluir "Agent" ("Task" in the exam guide and before Claude Code v2.1.63)
options = ClaudeAgentOptions(
    allowed_tools=["Agent", "mcp__support__get_customer"],
    agents={"customer_support": customer_support_agent},
)
```

**Pasar contexto explícitamente es obligatorio:**
```
# Malo: el subagente no conoce el contexto
Task: "Analiza el documento"

# Bueno: contexto completo en el prompt
Task: "Analiza el siguiente documento.
Documento: [texto completo del documento]
Resultados de búsqueda anterior: [resultados de búsqueda web]
Requisitos de formato de salida: [esquema]"
```

**Generación paralela:** el coordinador puede llamar a varios `Task` en una respuesta -- los subagentes se iniciarán en paralelo:

```
# Una respuesta del coordinador contiene:
Task 1: "Buscar artículos sobre tema X"
Task 2: "Analizar documento Y"
Task 3: "Buscar artículos sobre tema Z"
# Los tres se iniciarán simultáneamente
```

## 3.5 Hooks (Ganchos) en Agent SDK

Los hooks son un mecanismo para interceptar y transformar en puntos específicos del ciclo de vida del agente.

**PostToolUse** -- intercepta el resultado de la herramienta antes de pasarlo al modelo:
```python
# Ejemplo: normalizar formatos de fecha de diferentes herramientas MCP
async def normalize_dates(input_data, tool_use_id, context):
    # Convertir timestamp Unix -> ISO 8601
    # Convertir "Mar 5, 2025" -> "2025-03-05"
    normalized = normalize(input_data["tool_response"])
    return {"hookSpecificOutput": {"hookEventName": "PostToolUse",
                                   "updatedToolOutput": normalized}}

options = ClaudeAgentOptions(hooks={"PostToolUse": [
    HookMatcher(matcher="^mcp__", hooks=[normalize_dates])]})
```

**Hook de intercepción de llamadas salientes** -- bloquea acciones que violen política:
```python
# Ejemplo: bloquear reembolsos mayores a $500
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

**Distinción clave: hooks vs instrucciones en prompts**

| Característica | Hooks | Instrucciones en prompts |
|---|---|---|
| Garantía | **Determinística** (100%) | **Probabilística** (>90%, pero no 100%) |
| Cuándo usar | Reglas de negocio críticas, operaciones financieras, cumplimiento | Preferencias generales, recomendaciones, formato |
| Ejemplo | Bloquear reembolsos >$500 | "Intenta resolver el problema antes de escalar" |

**Regla:** cuando un error tiene consecuencias financieras, legales o de seguridad -- usa hooks, no prompts.

# Capítulo 4: Model Context Protocol (MCP)

> Documentación: [MCP](https://modelcontextprotocol.io/) | [Tools](https://modelcontextprotocol.io/specification/2026-07-28/server/tools) | [Resources](https://modelcontextprotocol.io/specification/2026-07-28/server/resources) | [Servers](https://modelcontextprotocol.io/docs/learn/server-concepts)

## 4.1 ¿Qué es MCP?

Model Context Protocol (MCP) es un protocolo abierto para conectar sistemas externos a Claude. MCP define tres tipos principales de recursos:

1. **Tools (herramientas)** -- funciones que el agente puede llamar para ejecutar acciones (operaciones CRUD, llamadas a API, ejecución de comandos)
2. **Resources (recursos)** -- datos a los que el agente puede acceder para obtener contexto (documentación, esquemas de BD, catálogos de contenido)
3. **Prompts (prompts)** -- plantillas de prompts predefinidas para tareas típicas

## 4.2 Servidores MCP

Un servidor MCP es un proceso que implementa el protocolo MCP y proporciona herramientas/recursos. Al conectarse a un servidor MCP:
- Todas las herramientas se descubren automáticamente
- Las herramientas de todos los servidores conectados están disponibles simultáneamente
- Las descripciones de herramientas determinan cómo el modelo las usará

## 4.3 Configuración de servidores MCP

**Configuración de proyecto (`.mcp.json`)** -- para uso en equipo:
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

**Aspectos clave:**
- El archivo `.mcp.json` se almacena en la raíz del proyecto y se gestiona mediante VCS
- Las variables de entorno (`${GITHUB_TOKEN}`) se usan para secretos -- los tokens no se hacen commit
- El servidor de Atlassian (Jira, Confluence) no necesita token en el archivo: cada persona inicia sesión con OAuth mediante `/mcp`
- Disponible para todos los miembros del equipo

**Configuración de usuario (`~/.claude.json`)** -- para servidores personales/experimentales:
- Se almacena en el directorio de inicio del usuario
- No se transmite mediante VCS
- Adecuado para experimentos personales y pruebas

**Selección de servidores:**
- Para integraciones estándar (Jira, GitHub, Slack) -- prefiere servidores MCP comunitarios existentes
- Servidores propios -- solo para flujos de trabajo únicos específicos del equipo

## 4.4 Bandera isError en MCP

Cuando hay un error en una herramienta MCP, se usa la bandera `isError: true` en la respuesta. Esto señala al agente que la llamada falló.

**Error estructurado (correcto):**
```json
{
  "isError": true,
  "content": [
    {"type": "text", "text": "El servicio no está disponible temporalmente. Tiempo de espera al llamar a la API de pedidos. order_id=12345"}
  ],
  "structuredContent": {
    "errorCategory": "transient",
    "isRetryable": true,
    "message": "El servicio no está disponible temporalmente. Tiempo de espera al llamar a la API de pedidos.",
    "attempted_query": "order_id=12345",
    "partial_results": null
  }
}
```

**Error genérico (antipatrón):**
```json
{
  "isError": true,
  "content": [{"type": "text", "text": "Operation failed"}]
}
```

Un error genérico no proporciona información al agente para tomar una decisión -- ¿reintentar? ¿cambiar la solicitud? ¿escalar?

## 4.5 Recursos MCP (Resources)

Los recursos son datos que el agente puede solicitar para obtener contexto sin ejecutar acciones:

- Catálogos de contenido (lista de todas las tareas en el proyecto, navegación de jerarquía)
- Esquemas de bases de datos (comprensión de la estructura de datos)
- Documentación (referencia de API, guías internas)
- Resúmenes de problemas/tareas

**Ventaja de los recursos:** el agente no necesita hacer llamadas de herramienta exploratoria para entender los datos disponibles. El recurso proporciona un "mapa" inmediatamente.

---

# Capítulo 5: Claude Code -- configuración y flujos de trabajo

> Documentación: [Claude Code](https://code.claude.com/docs/en/overview) | [Memory / CLAUDE.md](https://code.claude.com/docs/en/memory) | [Skills](https://code.claude.com/docs/en/skills) | [MCP](https://code.claude.com/docs/en/mcp) | [Hooks](https://code.claude.com/docs/en/hooks) | [Sub-agents](https://code.claude.com/docs/en/sub-agents) | [GitHub Actions](https://code.claude.com/docs/en/github-actions) | [Headless](https://code.claude.com/docs/en/headless)

## 5.1 Jerarquía de CLAUDE.md

CLAUDE.md es archivo(s) con instrucciones para Claude Code. Existe una jerarquía con tres niveles:

```
1. Usuario: ~/.claude/CLAUDE.md
   - Se aplica solo a este usuario
   - NO se transmite mediante VCS
   - Preferencias personales, estilo de trabajo

2. Proyecto: .claude/CLAUDE.md o CLAUDE.md en la raíz
   - Se aplica a todos los miembros del equipo
   - Gestionado mediante VCS
   - Estándares de codificación, pruebas, decisiones arquitectónicas

3. Directorio: CLAUDE.md en subdirectorios
   - Se aplica al trabajar con archivos en este directorio
   - Convenciones específicas para esta parte de la base de código
```

**Error típico:** un nuevo miembro del equipo no recibe instrucciones de proyecto porque fueron colocadas en `~/.claude/CLAUDE.md` (nivel de usuario) en lugar de `.claude/CLAUDE.md` (nivel de proyecto).

## 5.2 Sintaxis @path (importación de archivos)

CLAUDE.md puede referenciar archivos externos usando la sintaxis `@path`, haciendo la configuración modular:

```markdown
# CLAUDE.md del proyecto

Los estándares de codificación se describen en @./standards/coding-style.md
Los requisitos de pruebas están en @./standards/testing-requirements.md
La descripción del proyecto está en @README.md y las dependencias en @package.json
```

**Reglas de sintaxis `@path`:**
- Usa `@` directamente antes de la ruta del archivo (sin espacio)
- Se soportan rutas relativas y absolutas
- Las rutas relativas se resuelven relativas al archivo que las contiene
- Los archivos importados pueden importar a su vez otros archivos, hasta cuatro niveles de profundidad

Esto evita duplicación y permite que cada paquete incluya solo estándares relevantes.

## 5.3 Directorio .claude/rules/

`.claude/rules/` es una alternativa a un CLAUDE.md monolítico para organizar reglas por tema:

```
.claude/rules/
  testing.md          -- convenciones de pruebas
  api-conventions.md  -- convenciones de API
  deployment.md       -- reglas de despliegue
  react-patterns.md   -- patrones de React
```

**Característica clave: frontmatter YAML con campo `paths` para carga condicional:**

```yaml
---
paths: ["src/api/**/*"]
---

Para archivos de API usa async/await con manejo explícito de errores.
Cada endpoint debe devolver un envoltorio de respuesta estándar.
```

```yaml
---
paths: ["**/*.test.tsx", "**/*.test.ts"]
---

Las pruebas deben usar bloques describe/it.
Usa fabricas de datos en lugar de valores hardcodeados.
No simules la base de datos -- usa BD de prueba.
```

**Cómo funciona:**
- La regla se carga **solo** cuando Claude lee, escribe o edita un archivo que coincide con el patrón `paths`
- Esto ahorra contexto y tokens -- reglas irrelevantes no se cargan
- Los patrones glob permiten aplicar convenciones a archivos dispersos en múltiples directorios -- ideal para pruebas dispersas en toda la base de código

**Cuándo usar `.claude/rules/` con paths vs CLAUDE.md a nivel de directorio:**
- `.claude/rules/` con paths -- cuando las convenciones se aplican a archivos dispersos en muchos directorios (pruebas, migraciones)
- CLAUDE.md a nivel de directorio -- cuando las convenciones están vinculadas a un directorio específico y no se necesitan fuera de él

## 5.4 Comandos slash personalizados y Skills

> **Nota:** en la versión actual de Claude Code, los comandos personalizados (`.claude/commands/`) están combinados con las habilidades (`.claude/skills/`). Ambos formatos crean comandos invocables mediante `/nombre`. La guía de examen se refiere a `.claude/commands/` -- este formato sigue siendo compatible.

Los comandos slash son plantillas de prompts reutilizables, invocadas mediante `/nombre`:

**Formato mediante `.claude/commands/` (heredado, compatible):**
```
.claude/commands/
  review.md        -- /review -- revisión de código estándar
  test-gen.md      -- /test-gen -- generación de pruebas
```

**Formato mediante `.claude/skills/` (actual):**
```
.claude/skills/
  review/SKILL.md  -- /review -- con configuración de frontmatter
  test-gen/SKILL.md
```

**Comandos de proyecto** (`.claude/commands/` o `.claude/skills/`):
- Se almacenan en VCS, disponibles para todos al clonar el repositorio
- Aseguran uniformidad en los flujos de trabajo del equipo

**Comandos de usuario** (`~/.claude/commands/` o `~/.claude/skills/`):
- Comandos personales, no transmitidos mediante VCS
- Para flujos de trabajo individuales

## 5.5 Habilidades (Skills) -- .claude/skills/

Las habilidades son comandos extendidos con configuración mediante frontmatter SKILL.md:

```yaml
---
context: fork
allowed-tools: ["Read", "Grep", "Glob"]
argument-hint: "Ruta del directorio para analizar"
---

Analiza la estructura del código en el directorio especificado.
Genera un informe sobre dependencias y patrones arquitectónicos.
```

**Parámetros de frontmatter:**

| Parámetro | Descripción |
|---|---|
| `context: fork` | Ejecuta la habilidad en un subagente aislado. La salida verbosa no contamina la sesión principal |
| `allowed-tools` | Restringe las herramientas disponibles (seguridad -- la habilidad no puede eliminar archivos a menos que se permita) |
| `argument-hint` | Sugerencia que solicita un parámetro al llamar sin argumentos |

> **Nota (documentación actual):** en Claude Code hoy `allowed-tools` preaprueba las herramientas listadas (sin solicitud de permiso mientras se ejecuta la habilidad) y no elimina las demás; para bloquear herramientas, usa `disallowed-tools` o una regla deny en la configuración (5.11). `argument-hint` es la sugerencia que se muestra en el autocompletado, p.ej. `[directory]`.

**Cuándo usar habilidad vs CLAUDE.md:**
- **Habilidad** -- invocación bajo demanda para una tarea específica (revisión, análisis, generación)
- **CLAUDE.md** -- estándares y convenciones universales siempre cargados

**Habilidades personales (`~/.claude/skills/`):**
- Crea variantes personales con nombres diferentes para no afectar a colegas

## 5.6 Modo de planificación (Plan Mode) vs ejecución directa

**Modo de planificación:**
- El modelo **solo** investiga y planifica, sin hacer cambios
- Usa Read, Grep, Glob para explorar la base de código
- Resultado -- plan de implementación aprobado por el usuario
- Exploración segura sin efectos secundarios

**Cuándo usar modo de planificación:**
- Cambios a gran escala (decenas de archivos)
- Múltiples enfoques válidos (microservicios: ¿cómo dividir los límites?)
- Decisiones arquitectónicas (¿qué framework? ¿qué estructura?)
- Base de código desconocida (necesita entender antes de cambiar)
- Migraciones de bibliotecas afectando 45+ archivos

**Cuándo usar ejecución directa:**
- Correcciones de archivo único con stack trace claro
- Agregar una validación
- Cambios bien comprendidos y no ambiguos

**Enfoque combinado:**
1. Modo de planificación para exploración y diseño
2. Aprobación del plan por el usuario
3. Ejecución directa para implementar el plan aprobado

**Subagente Explore** -- subagente especializado para explorar la base de código:
- Aísla la salida verbosa del contexto principal
- Devuelve solo un resumen
- Previene el agotamiento de la ventana de contexto en tareas multifase

## 5.7 Comando /compact

`/compact` es un comando integrado para comprimir contexto:
- Sumariza el historial anterior, liberando la ventana de contexto
- Se usa en sesiones de investigación largas, cuando el contexto se llena de salida verbosa de herramientas
- Riesgo: se pierden valores numéricos exactos, fechas y detalles específicos durante la sumarización

## 5.8 Comando /memory

`/memory` es un comando integrado para gestionar memoria entre sesiones:
- Lista tus archivos `CLAUDE.md`, `CLAUDE.local.md` y otros archivos de memoria en los ámbitos de usuario y de proyecto; selecciona uno para abrirlo en tu editor (si el archivo aún no existe, se crea)
- También activa o desactiva la memoria automática (auto memory) y abre las notas que Claude guardó allí
- Lo que guardas en estos archivos se carga automáticamente al inicio de cada sesión
- Útil para almacenar: convenciones de proyecto, preferencias del usuario, comandos usados frecuentemente, contexto del trabajo actual
- Alternativa a repetir las mismas instrucciones en cada sesión

## 5.9 Claude Code CLI para CI/CD

**Bandera `-p` (o `--print`):**
```bash
claude -p "Analiza esta solicitud de extracción para problemas de seguridad"
```
- Modo no interactivo: procesa el prompt, emite a stdout, se detiene
- Sin esperar entrada del usuario
- **La única forma correcta** de ejecutar en pipelines de CI/CD

**Salida estructurada para CI:**
```bash
claude -p "Revisa este PR" --output-format json \
  --json-schema '{"type":"object","properties":{"findings":{"type":"array","items":{"type":"string"}}},"required":["findings"]}'
```
- `--output-format json` -- salida en formato JSON
- `--json-schema` -- validación de salida según esquema
- El resultado se puede analizar para postear automáticamente comentarios inline en PR
- El JSON validado está en el campo `structured_output` del resultado

**Límites y prompts para ejecuciones desatendidas:**
```bash
claude -p "Review this PR" --max-turns 5 --max-budget-usd 2 \
  --append-system-prompt "Report only security and correctness issues"
```
- `--max-turns` -- limita el número de turnos agénticos (solo en modo print)
- `--max-budget-usd` -- detiene la ejecución cuando el gasto estimado alcanza el importe indicado (solo en modo print)
- `--system-prompt` reemplaza todo el system prompt por defecto; `--append-system-prompt` añade texto y conserva las instrucciones integradas de Claude Code, normalmente la opción más segura en CI

**`REVIEW.md`** contiene instrucciones del repositorio solo para la revisión de código: qué señalar y qué omitir. Code Review lo lee desde la rama base, nunca desde los cambios del propio pull request, así que un pull request no puede reescribir sus propias reglas de revisión. Las convenciones generales se quedan en CLAUDE.md.

**Aislamiento de contexto de sesión:**
La misma sesión de Claude que **generó** código es menos efectiva para **revisarlo** (el modelo retiene el contexto de razonamiento y es menos propenso a cuestionarse a sí mismo). Usa una **instancia independiente** para revisión.

**Prevención de comentarios duplicados:**
Cuando hagas revisión posterior después de nuevos commits -- incluye los resultados de revisión anterior en el contexto e instruye a Claude para reportar solo problemas **nuevos o no arreglados**.

## 5.10 fork_session y gestión de sesiones

**`--resume <session-name>`** -- retomar sesión nombrada:
```bash
claude --resume investigation-auth-bug
```
- Continúa la conversación anterior con contexto guardado
- Útil para investigaciones largas en múltiples sesiones
- Riesgo: si los archivos cambiaron desde la sesión anterior, los resultados de herramientas pueden estar desactalizados

**`fork_session`** -- crear una rama independiente desde una base común:
```
Exploración de base de código
         |
    fork_session
    /           \
Enfoque A:      Enfoque B:
Redux          Context API
```

- Ambas ramas heredan el contexto hasta el punto de bifurcación
- Luego se desarrollan independientemente
- Útil para comparar enfoques o probar estrategias
- `fork_session=True` es la opción del Agent SDK; en la CLI lo mismo se hace con `claude --resume investigation-auth-bug --fork-session`

**Cuándo iniciar una sesión nueva en lugar de reanudar:**
- Los resultados de herramientas están desactualizados (archivos cambiaron)
- Ha pasado mucho tiempo y el contexto se degradó
- Es mejor comenzar con "Aquí hay un resumen breve de lo que descubrimos: ..." que reanudar con datos antiguos

## 5.11 Reglas de permisos y hooks

Dónde va una regla depende de con qué rigor debe cumplirse:

| Qué necesitas | Dónde va | Por qué |
|---|---|---|
| Una preferencia ("prefiere pnpm", "mantén las funciones pequeñas") | CLAUDE.md | Una guía que el modelo sigue; nada la impone |
| Una prohibición ("nunca leas `.env`", "nada de `git push`") | Una regla de permisos en la configuración | Claude Code la comprueba antes de que se ejecute la herramienta |
| Una acción que debe ejecutarse siempre (formatear tras cada edición) | Un hook | Se ejecuta en cada evento que coincide, decida lo que decida el modelo |

**Las reglas de permisos** están en `.claude/settings.json` (compartido con el equipo), `.claude/settings.local.json` (personal, no se sube al repositorio) o `~/.claude/settings.json` (todos tus proyectos):
```json
{
  "permissions": {
    "allow": ["Bash(npm run test *)"],
    "ask": ["Bash(git push *)"],
    "deny": ["Read(./.env)", "Bash(curl *)"]
  }
}
```
- Las reglas se evalúan en el orden deny, luego ask, luego allow; gana la primera coincidencia
- Una regla allow más estrecha no puede abrir una excepción en una regla deny amplia
- Un hook PreToolUse que responde "allow" no se salta una regla deny que coincide

**Los hooks**, en los mismos archivos de configuración, ejecutan un comando en un evento del ciclo de vida:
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
- Los eventos son los mismos que los hooks del Agent SDK (3.5): `PreToolUse`, `PostToolUse` y otros, configurados en settings en lugar de en código
- Un hook de comando `PreToolUse` bloquea una llamada saliendo con código 2 (su stderr llega a Claude) o imprimiendo JSON con `"permissionDecision": "deny"`

---

# Capítulo 6: Ingeniería de Prompts -- técnicas avanzadas

> Documentación: [Prompt Engineering](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/overview) | [Anthropic Cookbook](https://github.com/anthropics/anthropic-cookbook)

## 6.1 Prompting de pocos ejemplos (Few-shot)

Few-shot prompting es incluir 2-4 ejemplos de entrada/salida en el prompt para demostrar el comportamiento esperado.

**Por qué few-shot es más efectivo que descripciones de texto:**
- Una descripción de texto "sé más preciso" se interpreta de diferentes maneras
- Un ejemplo muestra inequívocamente el formato esperado y la lógica de decisión
- El modelo generaliza el patrón a nuevos casos (no solo repite ejemplos)

**Tipos de ejemplos few-shot y su aplicación:**

1. **Ejemplos para escenarios ambiguos:**
```
Solicitud: "Mi pedido está roto"
Acción: Llamar get_customer -> lookup_order -> verificar estado.
Justificación: "roto" podría significar artículo dañado. Necesita verificar detalles del pedido.

Solicitud: "Dame un gerente"
Acción: Llamar inmediatamente escalate_to_human.
Justificación: El cliente solicita explícitamente una persona. No intentar resolver solo.
```

2. **Ejemplos para formato de salida:**
```
Ejemplo de hallazgo:
{
  "location": "src/auth/login.ts:42",
  "issue": "SQL injection en parámetro username",
  "severity": "critical",
  "suggested_fix": "Usar consulta parametrizada"
}
```

3. **Ejemplos para distinguir código aceptable de problemático:**
```
// Aceptable (no marcar):
const items = data.filter(x => x.active);

// Problema (marcar):
const items = data.filter(x => x.active == true); // Usa comparación estricta ===
```

4. **Ejemplos para extraer de diferentes formatos de documentos:**
```
Documento con citas inline:
"Como se muestra en la investigación (Smith, 2023), el nivel es 42%."
-> {"value": "42%", "source": "Smith, 2023", "type": "inline_citation"}

Documento con bibliografía:
"El nivel es 42%. [1]"
-> {"value": "42%", "source": "reference_1", "type": "bibliography"}
```

5. **Ejemplos para medidas informales:**
```
Texto: "aproximadamente dos puñados de arroz"
-> {"amount": "~100g", "original_text": "dos puñados", "precision": "approximate"}

Texto: "una pizca de sal"
-> {"amount": "~1g", "original_text": "pizca", "precision": "approximate"}
```
Few-shot es particularmente efectivo para extraer unidades informales y no estándar, donde las reglas de texto no pueden cubrir toda la diversidad de expresiones.

**Reglas de normalización de formato en prompts:**
Cuando uses esquemas JSON estrictos para salida estructurada, agrega reglas de normalización en el prompt:
```
Normalización:
- Fechas: siempre ISO 8601 (YYYY-MM-DD), "ayer" -> calcular fecha absoluta
- Moneda: valor numérico + código de moneda, "cinco dólares" -> {"amount": 5, "currency": "USD"}
- Porcentajes: decimal, "media" -> 0.5
```
Esto previene errores semánticos cuando el JSON es sintácticamente válido pero los valores son inconsistentes.

## 6.2 Criterios explícitos vs instrucciones vagas

**Malo (vago):**
```
Verifica los comentarios del código en busca de precisión.
Sé conservador, reporta solo hallazgos de alta confianza.
```

**Bueno (criterios explícitos):**
```
Marca un comentario como problemático SOLO si:
1. El comentario describe comportamiento que CONTRADICE el comportamiento real del código
2. El comentario hace referencia a una función o variable que no existe
3. El comentario TODO/FIXME es para un bug que ya está arreglado en el código

NO marques:
- Comentarios que están solo obsoletos estilísticamente
- Comentarios con imprecisiones menores en el lenguaje
- Ausencia de comentarios (esa es otra categoría)
```

**Definición de criterios de severidad con ejemplos:**
```
CRITICAL: Bloqueo en tiempo de ejecución para usuarios
  Ejemplo: NullPointerException al procesar pago

HIGH: Vulnerabilidad de seguridad
  Ejemplo: SQL injection, XSS, falta de verificación de permisos

MEDIUM: Error lógico sin efecto inmediato
  Ejemplo: Clasificación incorrecta, error off-by-one

LOW: Calidad del código
  Ejemplo: Duplicación, algoritmo subóptimo para datos pequeños
```

## 6.3 Prompt Chaining (Encadenamiento de Prompts)

Prompt chaining es dividir una tarea compleja en pasos secuenciales y enfocados:

```
Paso 1: Analizar archivo auth.ts (solo problemas locales)
       -> Resultado: lista de problemas en auth.ts

Paso 2: Analizar archivo database.ts (solo problemas locales)
       -> Resultado: lista de problemas en database.ts

Paso 3: Pasada de integración (dependencias entre archivos)
       -> Resultado: problemas en las interfaces de módulos
```

**Por qué es necesario:**
- Evita **diluir la atención** -- cuando el modelo recibe demasiados archivos simultáneamente, puede pasar por alto bugs en algunos archivos mientras hace comentarios superficiales en otros
- Asegura **calidad consistente** del análisis para cada archivo
- Permite analizar **separadamente** interacciones entre archivos

**Cuándo usar prompt chaining vs descomposición dinámica:**
- **Prompt chaining** -- para tareas predecibles y repetitivas (revisión de código, migración de archivos)
- **Descomposición dinámica** -- para exploración abierta, donde subtareas se clarifican durante el proceso

## 6.4 Patrón "entrevista"

Antes de implementar una solución, Claude hace preguntas aclaratorias al desarrollador:

```
Claude: "Antes de implementar almacenamiento en caché para la API, tengo algunas preguntas:
1. ¿Qué estrategia de invalidación de caché prefieres -- TTL o basada en eventos?
2. ¿Es aceptable datos desactualizados si el caché no está disponible?
3. ¿Necesitamos caché a nivel de usuario individual o global?
4. ¿Cuál es el volumen de datos esperado para almacenar en caché?"
```

**Cuándo es útil:**
- Dominio desconocido (fintech, medicina, sistemas legales)
- Tarea con implicaciones no obvias (estrategias de caché, modos de fallo)
- Múltiples enfoques válidos, cuya elección depende del contexto

## 6.5 Validación y retry-with-feedback

Cuando datos extraídos fallan validación:

```
Paso 1: Extraer datos del documento
Paso 2: Validar (Pydantic, JSON Schema, reglas de negocio)
Paso 3: Si error -- solicitar nuevamente con contexto:
  - Documento original
  - Extracción anterior (errónea)
  - Error específico: "Campo 'total' = 150, pero suma de line_items = 145. Verifica los valores."
```

**Cuándo el reintento será efectivo:**
- Errores de formato (fecha en formato incorrecto)
- Errores de estructura (campo colocado incorrectamente)
- Discrepancias aritméticas (modelo puede reverificar)

**Cuándo el reintento NO ayudará:**
- Información ausente en la fuente (no en documento -- reintento no lo agregará)
- Contexto externo (datos en otro documento, no pasado al modelo)

**Pydantic como herramienta de validación:**
Pydantic es una biblioteca de Python para validación de datos basada en esquemas. En el contexto del examen, lo importante es:
- **Validación de estructura:** Pydantic verifica tipos de campos, obligatoriedad, valores permitidos (enum) a nivel de código después de recibir JSON de Claude
- **Validación semántica:** Validadores personalizados verifican lógica de negocio (suma de elementos = total, fecha inicio < fecha fin)
- **Ciclos de validación/reintento:** Al error de validación de Pydantic -- formamos mensaje de error y enviamos a Claude solicitud de reintento con contexto del error
- **Generación de esquemas JSON:** Los modelos de Pydantic pueden generar automáticamente JSON Schema para el parámetro `tool_use`, proporcionando una única fuente de verdad para el esquema

## 6.6 Autocorrección (Self-correction)

Patrón para detectar contradicciones internas:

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

El modelo extrae **tanto** el valor indicado **como** el calculado -- si divergen, la bandera `conflict_detected` permite manejar la divergencia.

---

# Capítulo 7: API de Message Batches

> Documentación: [Message Batches](https://platform.claude.com/docs/en/build-with-claude/batch-processing)

## 7.1 Descripción general

La API de Message Batches permite enviar lotes de solicitudes para procesamiento asincrónico:

| Característica | Valor |
|---|---|
| Ahorro | **50%** del costo de llamadas sincrónicas |
| Ventana de procesamiento | Hasta **24 horas** (sin garantías SLA de latencia) |
| Límite de tamaño del lote | **100,000** solicitudes o **256 MB** por lote, lo que se alcance primero |
| Multi-turn tool calling | **No soportado** (una solicitud = una respuesta) |
| Correlación | Campo `custom_id` para vincular solicitud y respuesta |

Los trabajos que superan el límite de tamaño del lote deben dividirse en varios lotes.

## 7.2 Cuándo usar Batch API vs API sincrónica

| Tarea | API | Razón |
|---|---|---|
| Verificación pre-merge de PR | **Sincrónica** | El desarrollador espera resultado; 24 horas inaceptable |
| Reporte nocturno de deuda técnica | **Batch** | Resultado necesario por la mañana; ahorro del 50% |
| Auditoría de seguridad semanal | **Batch** | Sin prisa; ahorro del 50% |
| Revisión de código interactiva | **Sincrónica** | Necesita respuesta inmediata |
| Procesar 10,000 documentos | **Batch** | Procesamiento masivo; ahorro significativo |

## 7.3 Trabajar con custom_id

```json
{
  "custom_id": "doc-invoice-2024-001",
  "params": {
    "model": "claude-sonnet-4-6",
    "max_tokens": 1024,
    "messages": [{"role": "user", "content": "Extrae datos de: ..."}]
  }
}
```

`custom_id` permite:
- Vincular resultado con documento original
- Si falla -- reenviar **solo** documentos fallidos
- No reprocesar documentos exitosos

## 7.4 Manejo de fallos en lotes

1. Enviar lote de 100 documentos
2. 95 procesan exitosamente, 5 fallan (context limit exceeded)
3. Identificar los fallidos por `custom_id`
4. Modificar (dividir documentos largos en fragmentos)
5. Reenviar solo los 5 fallidos

## 7.5 Cálculo de SLA

Si necesitas resultado en 30 horas y Batch API procesa hasta 24 horas:
- Ventana de envío: 30 - 24 = **6 horas**
- Los lotes deben enviarse no más de 24 horas antes de la fecha límite
- Para envíos frecuentes -- dividir en ventanas de 4 horas

---

# Capítulo 8: Estrategias de descomposición de tareas

## 8.1 Pipelines fijos (Prompt Chaining)

Cada paso se define de antemano:
```
Documento -> Extracción de metadatos -> Extracción de datos -> Validación -> Enriquecimiento -> Salida final
```

**Cuándo usar:**
- Estructura predecible de tarea (revisión siempre por la misma plantilla)
- Todos los pasos conocidos de antemano
- Se necesita estabilidad y reproducibilidad

## 8.2 Descomposición adaptativa dinámica

Las subtareas se generan basándose en resultados intermedios:
```
1. "Agrega pruebas para la base de código heredada"
2. -> Primero: mapeo de estructura (Glob, Grep)
3. -> Descubierto: 3 módulos sin pruebas, 2 con cobertura parcial
4. -> Priorización: comenzar con módulo de pagos (alto riesgo)
5. -> Durante el proceso: descubierta dependencia de API externo
6. -> Adaptación: agregar mock para API externo antes de escribir pruebas
```

**Cuándo usar:**
- Tareas exploratorias abiertas
- Cuando el volumen completo de trabajo es desconocido de antemano
- Cuando cada paso depende de resultados del anterior

## 8.3 Revisión de código multi-pasada

Para pull requests con 10+ archivos:

```
Pasada 1 (por archivo): Analizar auth.ts -> lista de problemas locales
Pasada 1 (por archivo): Analizar database.ts -> lista de problemas locales
Pasada 1 (por archivo): Analizar routes.ts -> lista de problemas locales
...
Pasada 2 (integración): Analizar vínculos entre archivos
  -> Problemas entre archivos: tipos inconsistentes, dependencias cíclicas
```

**Por qué una pasada para 14 archivos es malo:**
- Dilución de atención: análisis detallado de algunos archivos, superficial de otros
- Comentarios contradictorios: patrón marcado como problema en un archivo, aprobado en otro
- Bugs perdidos: errores obvios pasados por alto debido a sobrecarga cognitiva

---

# Capítulo 9: Escalada y Human-in-the-Loop

## 9.1 Cuándo escalar a un humano

**Desencadenantes de escalada (reglas claras):**

| Situación | Acción |
|---|---|
| El cliente solicita explícitamente "dame un gerente" | Escalada inmediata, sin intentar resolver |
| La política no cubre la solicitud del cliente | Escalada (p.ej., comparación de precios con competencia, política no menciona esto) |
| El agente no puede hacer progreso | Escalada después de número razonable de intentos |
| Operación financiera por encima del umbral | Escalada (mejor vía hook que vía prompt) |
| Múltiples coincidencias al buscar cliente | Solicitar IDs adicionales, no adivinar |

**Qué NO es desencadenante confiable:**

| Método no confiable | Por qué no funciona |
|---|---|
| Análisis de sentimiento | El sentimiento del cliente no se correlaciona con complejidad del caso |
| Autoevaluación de confianza del modelo (1-10) | El modelo ya está mal calibrado; tiene falsa confianza en decisiones incorrectas |
| Clasificador automático | Demasiado complejo; requiere datos de entrenamiento que tal vez no existan |

## 9.2 Patrones de escalada

**Escalada inmediata:**
```
Cliente: "Quiero hablar con un gerente"
Agente: [llama inmediatamente escalate_to_human]
NO: "Puedo ayudarte con tu pregunta, déjame..."
```

**Escalada con intento de solución:**
```
Cliente: "Mi refrigerador se rompió 2 días después de la compra"
Agente: [verifica pedido, ofrece reemplazo por garantía]
Si cliente no está satisfecho con solución -> escalada
```

**Escalada matizada (reconocer → resolver → escalar en reiteración):**
```
Cliente: "¡Esto es escandaloso, estoy muy insatisfecho!"
Agente: [reconoce decepción] "Entiendo tu decepción."
       [ofrece solución] "Puedo ofrecer reemplazo o devolución."
Cliente: "No, ¡quiero hablar con alguien!"
Agente: [cliente reitera -> escalada inmediata]
```
Principio clave: primero reconoce emoción del cliente, luego ofrece solución específica, solo con reiteración -- escala. No escales con la primera expresión de descontento (eso no es lo mismo que solicitar gerente).

**Escalada por brecha en política:**
```
Cliente: "Competidor X vende este producto 30% más barato, dame descuento"
Política: solo describe ajustes de precio para el propio sitio
Agente: [escala -- política no cubre comparación de precios con competencia]
```

## 9.3 Protocolos estructurados de traspaso (Handoff)

Al escalar, el agente debe pasar al humano un resumen estructurado:

```json
{
  "customer_id": "CUST-12345",
  "customer_name": "Juan Pérez",
  "issue_summary": "Solicitud de devolución por producto dañado",
  "order_id": "ORD-67890",
  "root_cause": "Producto llegó dañado, fotos adjuntas",
  "actions_taken": [
    "Cliente verificado vía get_customer",
    "Pedido confirmado vía lookup_order",
    "Se ofreció reemplazo estándar -- cliente insiste en devolución"
  ],
  "refund_amount": "$89.99",
  "recommended_action": "Aprobar devolución completa",
  "escalation_reason": "Cliente solicitó hablar con gerente"
}
```

El operador humano **no tiene acceso al transcrito de conversación** -- solo ve este resumen. Por lo tanto, debe ser completo y autosuficiente.

## 9.4 Calibración de confianza y control humano

Para sistemas de extracción de datos:

1. **Puntuaciones de confianza a nivel de campo:** el modelo emite puntuación de confianza para cada campo extraído
2. **Calibración:** usar conjuntos de validación etiquetados para ajustar umbrales
3. **Enrutamiento:**
   - Confianza alta + precisión estable -> procesamiento automático
   - Confianza baja o fuente ambigua -> revisión humana

**Muestreo estratificado aleatorio:**
- Incluso para extracciones de alta confianza, verificar regularmente una muestra
- Precisión agregada del 97% puede ocultar 40% de errores en cierto tipo de documentos
- Analiza precisión por tipo de documento y por campo, no solo en conjunto

---

# Capítulo 10: Manejo de errores en sistemas multiagente

## 10.1 Categorías de errores

| Categoría | Ejemplos | ¿Reintentar? | Acción del agente |
|---|---|---|---|
| **Transient** | Timeout, 503, fallo de red | Sí | Reintentar con backoff exponencial |
| **Validation** | Formato de entrada inválido, campo obligatorio faltante | No (necesita corregir entrada) | Cambiar solicitud y reintentar |
| **Business** | Violación de política, límite excedido | No | Explicar al usuario, ofrecer alternativa |
| **Permission** | Sin permisos de acceso | No | Escalar |

## 10.2 Antipatrones de manejo de errores

| Antipatrón | Problema | Enfoque correcto |
|---|---|---|
| Estado genérico "búsqueda no disponible" | Coordinador no puede decidir cómo recuperarse | Devolver tipo de error, solicitud, resultados parciales, alternativas |
| Supresión silenciosa (resultado vacío = éxito) | Coordinador piensa que no hay coincidencias, cuando realmente hubo fallo | Distinguir explícitamente "sin resultados" de "fallo en búsqueda" |
| Terminar todo el proceso con un fallo | Pérdida de todos los resultados parciales | Continuar con resultados parciales, anotar brechas |
| Reintentos infinitos dentro de subagente | Retraso y desperdicio de recursos | Recuperación local (1-2 reintentos), luego propagar al coordinador |

## 10.3 Error estructurado de subagente

```json
{
  "status": "partial_failure",
  "failure_type": "timeout",
  "attempted_query": "Impacto de AI en industria musical 2024",
  "partial_results": [
    {"title": "AI Music Generation Report", "url": "...", "relevance": 0.8}
  ],
  "alternative_approaches": [
    "Intentar consulta más específica: 'Herramientas de composición de música con AI'",
    "Usar fuente de datos alternativa"
  ],
  "coverage_impact": "Sin cobertura: impacto de AI en producción musical"
}
```

El coordinador obtiene toda la información para decidir:
- ¿Reintentar con solicitud modificada?
- ¿Usar resultados parciales?
- ¿Delegar en otro subagente?
- ¿Continuar sin esta sección y anotar brecha?

## 10.4 Anotaciones de cobertura en síntesis final

```markdown
## Reporte: Impacto de AI en industrias creativas

### Artes visuales (COBERTURA COMPLETA)
[resultados de investigación]

### Música (COBERTURA PARCIAL -- timeout en búsqueda)
[resultados parciales]
⚠️ Nota: la cobertura de esta sección está limitada debido a timeout del agente de búsqueda.

### Literatura (COBERTURA COMPLETA)
[resultados de investigación]
```

---

# Capítulo 11: Gestión de contexto en sistemas de producción

## 11.1 Extracción de hechos en bloque separado

En lugar de confiar en el historial de conversación (que se degrada al resumir), extrae hechos clave en un bloque estructurado:

```
=== CASE FACTS (actualizado con cada nuevo hecho) ===
Customer ID: CUST-12345
Order ID: ORD-67890
Order Date: 2025-01-15
Order Amount: $89.99
Issue: Producto dañado en entrega
Customer Request: Devolución completa
Status: Pendiente de aprobación de gerente
===
```

Este bloque se incluye en **cada** prompt, independientemente de la sumarización del historial.

## 11.2 Recorte de resultados de herramientas

Si `lookup_order` devuelve 40+ campos pero solo necesitas 5 para la tarea actual:

```python
# Hook PostToolUse: mantener solo campos relevantes
async def trim_order_fields(input_data, tool_use_id, context):
    result = json.loads(input_data["tool_response"])
    keep = ("order_id", "status", "total", "items", "return_eligible")
    trimmed = {k: result[k] for k in keep}
    return {"hookSpecificOutput": {"hookEventName": "PostToolUse",
                                   "updatedToolOutput": json.dumps(trimmed)}}

options = ClaudeAgentOptions(hooks={"PostToolUse": [
    HookMatcher(matcher="mcp__orders__lookup_order", hooks=[trim_order_fields])]})
```

Esto ahorra ventana de contexto y reduce ruido.

## 11.3 Entrada consciente de posición

Coloca información crítica considerando el efecto "lost-in-the-middle":

```
[HALLAZGOS CLAVE -- al inicio]
Se descubrieron 3 vulnerabilidades críticas...

[RESULTADOS DETALLADOS -- en el medio]
=== Archivo auth.ts ===
...
=== Archivo database.ts ===
...

[INSTRUCCIONES DE ACCIÓN -- al final]
Prioridad: arregla vulnerabilidades en auth.ts antes de merge.
```

## 11.4 Archivos Scratchpad

Durante investigación larga de base de código, el agente puede escribir hallazgos clave en archivo scratchpad:

```
# investigation-scratchpad.md
## Hallazgos clave
- Clase PaymentProcessor en src/payments/processor.ts hereda de BaseProcessor
- Método refund() llamado desde 3 lugares: OrderController, AdminPanel, CronJob
- API externo PaymentGateway tiene límite de tasa de 100 req/min
- Migración #47 agregó campo refund_reason (NOT NULL) -- 2024-12-01
```

Al degradarse el contexto (o en sesión nueva), el agente referencia scratchpad en lugar de reinvestigar.

## 11.5 Delegación a subagentes para proteger contexto

```
Agente principal: "Investiga dependencias del módulo de pagos"
  -> Subagente (Explore): lee 15 archivos, rastrea importes
  -> Devuelve: "Módulo de pagos depende de AuthService, OrderModel, y API externo PaymentGateway"

Agente principal: guarda 1 línea en lugar de 15 archivos en contexto
```

**Capa de contexto separada:**
En sistemas multiagente, cada subagente trabaja con presupuesto de contexto limitado -- recibe solo información necesaria para su tarea. El coordinador actúa como capa de contexto separada: agrega resultados de subagentes, mantiene estado global, distribuye contexto. Esto previene "fuga de contexto" donde un agente consume la ventana con información irrelevante para otros.

**Presupuestos de contexto limitados para subagentes:**
- Pasa al subagente contexto mínimo: tarea específica + datos necesarios
- Instruye al subagente devolver solo resultado estructurado, no datos crudos
- Usa la lista `tools` en el `AgentDefinition` del subagente (o `disallowedTools`) para limitar su conjunto de herramientas -- menos herramientas = menos distracciones y menos gasto de contexto

## 11.6 Preservación estructurada de estado (para recuperación de crash)

Cada agente exporta su estado a ubicación conocida:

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

El coordinador carga el manifiesto al reanudar:
```jsonc
// agent-state/manifest.json
{
  "web-search": "completed",
  "doc-analysis": "in_progress",
  "synthesis": "not_started"
}
```

---

# Capítulo 12: Preservación de origen de información (Provenance)

## 12.1 Problema de pérdida de atribución

Al sumarizar resultados de múltiples fuentes, se pierde conexión "afirmación -> fuente":

```
❌ Malo: "El mercado de AI en música se valúa en $3.2B."
   (¿De dónde viene este número? ¿De qué fuente? ¿Para qué año?)

✅ Bien:
{
  "claim": "El mercado de AI en música se valúa en $3.2B.",
  "source_url": "https://example.com/report",
  "source_name": "Reporte Global de Música con AI 2024",
  "publication_date": "2024-06-15",
  "confidence": 0.9
}
```

## 12.2 Manejo de datos en conflicto

Cuando dos fuentes dan números diferentes:

```json
{
  "claim": "Porcentaje de música generada por AI en plataformas de streaming",
  "values": [
    {
      "value": "12%",
      "source": "Reporte Anual Spotify 2024",
      "date": "2024-03",
      "methodology": "Clasificación automática"
    },
    {
      "value": "8%",
      "source": "Encuesta Asociación Industria Musical",
      "date": "2024-07",
      "methodology": "Encuesta de 500 sellos"
    }
  ],
  "conflict_detected": true,
  "possible_explanation": "Diferencia en metodología y período de tiempo"
}
```

**NO** selecciones arbitrariamente un valor. Preserva ambos con atribución y deja que el coordinador decida.

## 12.3 Inclusión de fechas para interpretación correcta

Sin fechas, diferencias temporales se interpretan como contradicciones:

```
❌ "Fuente A dice 10%, fuente B dice 15%. Contradicción."
✅ "Fuente A (2023) dice 10%, fuente B (2024) dice 15%. Probable crecimiento del 5% por año."
```

## 12.4 Renderizado por tipo de contenido

No conviertas todo a formato único:
- **Datos financieros** -> tablas
- **Noticias y análisis** -> prosa
- **Hallazgos técnicos** -> listas estructuradas
- **Series de tiempo** -> orden cronológico

---

# Capítulo 13: Herramientas integradas de Claude Code

## 13.1 Guía de referencia para selección de herramientas

| Tarea | Herramienta | Ejemplo |
|---|---|---|
| Encontrar archivos por nombre/patrón | **Glob** | `**/*.test.tsx`, `src/components/**/*.ts` |
| Encontrar contenido en archivos | **Grep** | Nombre de función, mensaje de error, import |
| Leer archivo completo | **Read** | Cargar archivo para análisis |
| Escribir archivo nuevo | **Write** | Crear archivo nuevo desde cero |
| Edición puntual de archivo existente | **Edit** | Reemplazar fragmento específico por texto único |
| Ejecutar comando shell | **Bash** | git, npm, ejecutar pruebas, construir |

## 13.2 Estrategia de exploración incremental

No leas todos los archivos a la vez. Construye la comprensión incrementalmente:

```
1. Grep: encontrar puntos de entrada (definición de función, export)
2. Read: leer archivos encontrados
3. Grep: encontrar usos (import, llamadas)
4. Read: leer archivos consumidores
5. Repetir hasta construir comprensión completa
```

## 13.3 Fallback: Read + Write en lugar de Edit

Cuando Edit falla por texto no único:
1. **Read** -- cargar contenido completo del archivo
2. Modificar contenido programáticamente
3. **Write** -- escribir versión actualizada

---

# PARTE II: RESUMEN POR DOMINIOS DEL EXAMEN

---

# Dominio 1: Arquitectura de agentes y orquestación (27%)

## 1.1 Diseño de ciclos de agentes para ejecución autónoma de tareas

### Conocimientos clave:
- **Ciclo de vida del ciclo de agente**: enviar solicitud a Claude, verificar `stop_reason` (`"tool_use"` vs `"end_turn"`), ejecutar herramientas, devolver resultados para próxima iteración
- Los resultados de herramientas se agregan al historial de conversación para que el modelo razone sobre la próxima acción
- **Toma de decisiones del modelo** (Claude decide qué herramienta llamar) vs árboles de decisión predefinidos

### Habilidades clave:
- Implementar control de flujo: ciclo continúa en `stop_reason = "tool_use"` y finaliza en `"end_turn"`
- Agregar resultados de herramientas al contexto entre iteraciones
- **Antipatrones a evitar**: analizar texto del asistente para determinar finalización, establecer límites arbitrarios de iteraciones como mecanismo de parada principal

## 1.2 Orquestación de sistemas multiagente (coordinador-subagente)

### Conocimientos clave:
- **Arquitectura hub-and-spoke**: coordinador gestiona toda comunicación interagente, manejo de errores y enrutamiento de información
- Los subagentes trabajan con **contexto aislado** -- NO heredan automáticamente historial de conversación del coordinador
- Rol del coordinador: descomposición de tareas, delegación, agregación de resultados, selección dinámica de subagentes
- Riesgo de descomposición excesivamente granular de tareas por coordinador

### Habilidades clave:
- Dividir cobertura de investigación entre subagentes para minimizar duplicación
- Implementar ciclos iterativos de refinamiento (coordinador evalúa síntesis, redirige tareas)
- Enrutar toda comunicación a través del coordinador para observabilidad

## 1.3 Configuración de invocación de subagentes, transferencia de contexto y generación

### Conocimientos clave:
- Herramienta `Task` para generar subagentes; `allowedTools` debe incluir `"Task"` para coordinador (`"Agent"` en el Claude Code actual y en el Agent SDK)
- El contexto del subagente **debe pasarse explícitamente** en el prompt -- los subagentes no heredan contexto padre
- Configuración `AgentDefinition`: descripciones, prompts del sistema, restricciones de herramientas
- Gestión de sesiones mediante `fork_session` para explorar enfoques alternativos

### Habilidades clave:
- Incluir resultados completos de agentes anteriores en prompt del subagente
- Usar formatos estructurados para separar datos y metadatos al transferir contexto
- Generar subagentes paralelos mediante múltiples llamadas `Task` en una respuesta del coordinador
- Diseñar prompts del coordinador con objetivos y criterios de calidad, no instrucciones paso a paso

## 1.4 Implementación de flujos de trabajo multisaltos con patrones de aplicación y transferencia

### Conocimientos clave:
- Diferencia entre **aplicación programática** (hooks, precondiciones) y **orientación de prompts** para ordenar flujos de trabajo
- Cuando se necesita garantía determinística (verificar identidad antes de operaciones financieras) -- los prompts solos no son suficientes
- Protocolos estructurados de transferencia en escalada (ID cliente, razón, acción recomendada)

### Habilidades clave:
- Precondiciones programáticas que bloquean llamadas descendentes hasta finalizar pasos anteriores (bloquear `process_refund` hasta que `get_customer` devuelva ID)
- Descomponer solicitudes multiaspecto de clientes en elementos separados
- Formar resúmenes estructurados al escalar a humano

## 1.5 Hooks de Agent SDK para interceptar llamadas de herramientas y normalizar datos

### Conocimientos clave:
- Patrones de hooks (p.ej., `PostToolUse`) para interceptar resultados de herramientas antes del procesamiento del modelo
- Hooks para interceptar llamadas salientes y aplicar reglas de conformidad (bloquear reembolsos por encima del umbral)
- Los hooks proporcionan **garantías determinísticas** vs instrucciones de prompts dan **conformidad probabilística**

### Habilidades clave:
- Hooks `PostToolUse` para normalizar formatos de datos (timestamps Unix, ISO 8601, códigos de estado numéricos)
- Hooks de intercepción para bloquear acciones que violen política con redirección a escalada
- Elegir hooks sobre prompts cuando reglas de negocio requieren conformidad garantizada

## 1.6 Estrategias de descomposición de tareas para flujos de trabajo complejos

### Conocimientos clave:
- **Pipelines fijos** (prompt chaining) vs **descomposición adaptativa dinámica** basada en resultados intermedios
- Prompt chaining: pasos secuenciales (analizar cada archivo por separado, luego pase de integración)
- Planes de investigación adaptativos que generan subtareas basadas en hallazgos

### Habilidades clave:
- Prompt chaining para revisiones multisalto predecibles, descomposición dinámica para investigaciones abiertas
- Dividir revisiones grandes de código en análisis por-archivo + pase de integración entre archivos separado
- Descomponer tareas abiertas: primero mapeo de estructura, luego plan priorizado

## 1.7 Gestión de estado de sesión, reanudación y forking

### Conocimientos clave:
- `--resume <session-name>` para continuar sesiones nombradas
- `fork_session` para crear ramas independientes de investigación desde base común
- Importancia de informar al agente sobre cambios de archivo al reanudar sesiones
- Nueva sesión con resumen estructurado más confiable que reanudar con resultados desactualizados

### Habilidades clave:
- Usar `--resume` para continuar sesiones de investigación nombradas
- `fork_session` para comparar enfoques en paralelo
- Elegir entre reanudar (contexto aún actual) y nueva sesión (resultados desactualizados)

---

# Dominio 2: Diseño de herramientas e integración MCP (18%)

## 2.1 Diseño de interfaces de herramientas con descripciones claras

### Conocimientos clave:
- Las descripciones de herramientas son el **mecanismo principal** por el cual LLM elige herramienta; descripciones mínimas llevan a selección poco confiable
- Importancia de incluir formatos de entrada, ejemplos de consultas, casos límite y límites de aplicabilidad
- Descripciones ambiguas o superpuestas causan enrutamiento erróneo
- Las formulaciones en el prompt del sistema pueden crear asociaciones no intencionadas con herramientas

### Habilidades clave:
- Escribir descripciones que distingan claramente cada herramienta de alternativas similares
- Renombrar herramientas para eliminar superposición funcional (p.ej., `analyze_content` -> `extract_web_results`)
- Dividir herramientas generales en especializadas con contratos específicos de entrada/salida

## 2.2 Implementación de respuestas de error estructuradas para herramientas MCP

### Conocimientos clave:
- Bandera `isError` en MCP para comunicar errores al agente
- Distinción entre **errores transitorios** (timeouts), **errores de validación** (entrada inválida), **errores de negocio** (violación de política) y **errores de acceso**
- Respuestas de error genéricas ("Operation failed") no permiten al agente tomar decisiones correctas de recuperación
- Distinción entre errores repetibles y no repetibles

### Habilidades clave:
- Devolver metadatos estructurados: `errorCategory` (transient/validation/permission), `isRetryable`, descripción
- `retryable: false` para violaciones de reglas de negocio con explicaciones comprensibles para usuario
- Recuperación local en subagentes para fallos transitorios, propagación solo de errores no resolubles
- Distinguir fallos de acceso (necesita reintento) de resultados válidos vacíos (sin coincidencias)

## 2.3 Distribución de herramientas entre agentes y configuración de tool_choice

### Conocimientos clave:
- Demasiadas herramientas para un agente (18 en lugar de 4-5) **reduce confiabilidad** de selección
- Agentes con herramientas fuera de su especialización tienden a usarlas incorrectamente
- Acceso de herramientas limitado: solo herramientas para su rol + limitadas entre roles para necesidades comunes
- `tool_choice`: `"auto"`, `"any"`, selección forzada (`{"type": "tool", "name": "..."}`)

### Habilidades clave:
- Limitar conjunto de herramientas de cada subagente a las relevantes para su rol
- Reemplazar herramientas generales por alternativas limitadas (p.ej., `fetch_url` -> `load_document`)
- `tool_choice: "any"` para garantizar invocación de herramienta en lugar de respuesta de texto
- Selección forzada de herramienta específica para asegurar orden de ejecución

## 2.4 Integración de servidores MCP en Claude Code y flujos de trabajo de agentes

### Conocimientos clave:
- **Alcance de servidores MCP**: proyecto (`.mcp.json`) para equipo vs usuario (`~/.claude.json`) para experimentos
- Sustitución de variables de entorno en `.mcp.json` (p.ej., `${GITHUB_TOKEN}`) para gestión de secretos
- Las herramientas de todos los servidores MCP conectados se descubren al conectar y están disponibles simultáneamente
- Recursos MCP como catálogos de contenido (resúmenes de tareas, esquemas de BD) para reducir llamadas exploratorias

### Habilidades clave:
- Configurar servidores MCP comunes en `.mcp.json` del proyecto con variables de entorno para tokens
- Servidores personales/experimentales en `~/.claude.json`
- Preferir servidores MCP comunitarios existentes sobre propios para integraciones estándar

## 2.5 Selección y aplicación de herramientas integradas (Read, Write, Edit, Bash, Grep, Glob)

### Conocimientos clave:
- **Grep** -- búsqueda de contenido de archivos (nombres de funciones, mensajes de error, imports)
- **Glob** -- búsqueda de archivos por patrones de nombres y extensiones
- **Read/Write** -- operaciones de archivo completo; **Edit** -- cambios puntuales con coincidencia de texto único
- Cuando Edit falla por coincidencia no única -- Read + Write como alternativa

### Habilidades clave:
- Grep para búsqueda por contenido en base de código, Glob para encontrar archivos por patrones
- Construir comprensión incrementalmente: Grep para buscar puntos de entrada, luego Read para rastrear flujos
- Rastrear uso de funciones a través de módulos envolventes

---

# Dominio 3: Configuración y flujos de trabajo de Claude Code (20%)

## 3.1 Configuración de CLAUDE.md con jerarquía, alcance y organización modular

### Conocimientos clave:
- **Jerarquía de CLAUDE.md**: usuario (`~/.claude/CLAUDE.md`), proyecto (`.claude/CLAUDE.md` o raíz `CLAUDE.md`), directorio (archivos `CLAUDE.md` en subdirectorios)
- Las configuraciones de usuario se aplican solo a este usuario y no se transmiten vía VCS
- Sintaxis `@path` para referencias a archivos externos (p.ej., `@./standards/coding-style.md`), modularidad de CLAUDE.md
- Directorio `.claude/rules/` para archivos de reglas temáticas en lugar de CLAUDE.md monolítico
- Las reglas de permisos en los archivos de configuración (`permissions.allow` / `ask` / `deny`, evaluadas deny -> ask -> allow) y los hooks de Claude Code (`PreToolUse`, `PostToolUse`) imponen lo que CLAUDE.md solo puede pedir

### Habilidades clave:
- Diagnosticar problemas de jerarquía (nuevo miembro no obtiene instrucciones -- están en nivel usuario en lugar de proyecto)
- `@path` (p.ej., `@./standards/testing.md`) para inclusión selectiva de estándares en CLAUDE.md de cada paquete
- Dividir CLAUDE.md grandes en archivos en `.claude/rules/` (testing.md, api-conventions.md, deployment.md)
- Elegir entre CLAUDE.md (una preferencia), una regla de permisos (una prohibición) y un hook (una acción que debe ejecutarse siempre)

## 3.2 Creación y configuración de comandos slash personalizados y habilidades

### Conocimientos clave:
- **Comandos de proyecto** en `.claude/commands/` (vía VCS) vs **personales** en `~/.claude/commands/`
- Habilidades en `.claude/skills/` con archivos `SKILL.md` con frontmatter: `context: fork`, `allowed-tools`, `argument-hint`
- `context: fork` ejecuta habilidad en subagente aislado, sin contaminar sesión principal
- Variantes personales de habilidades en `~/.claude/skills/` con nombres diferentes

### Habilidades clave:
- Comandos slash de proyecto en `.claude/commands/` para accesibilidad de todo el equipo
- `context: fork` para aislar habilidades con salida verbosa
- `allowed-tools` para restringir acceso a herramientas al ejecutar habilidad
- `argument-hint` para solicitar parámetros al desarrollador

## 3.3 Aplicación de reglas específicas de ruta para carga condicional de convenciones

### Conocimientos clave:
- Archivos `.claude/rules/` con campo `paths` de frontmatter YAML para activación condicional de reglas por patrones glob
- Reglas de ruta específicas se cargan **solo al editar archivos que coinciden**, ahorrando contexto y tokens
- Ventaja de patrones glob sobre CLAUDE.md a nivel de directorio para convenciones que abarcan múltiples catálogos (p.ej., archivos de prueba)

### Habilidades clave:
- Crear archivos `.claude/rules/` con `paths: ["terraform/**/*"]` para carga solo al trabajar con archivos coincidentes
- Patrones glob (`**/*.test.tsx`) para aplicar convenciones por tipo de archivo independientemente de ubicación
- Elegir reglas específicas de ruta sobre CLAUDE.md de directorio cuando convenciones abarcan archivos en toda la base de código

## 3.4 Cuándo usar el modo de planificación vs la ejecución directa

### Conocimientos clave:
- **Modo de planificación**: para tareas complejas con cambios grandes, varios enfoques viables y decisiones arquitectónicas
- **Ejecución directa**: para cambios simples y bien entendidos (p.ej., añadir una sola validación)
- El modo de planificación permite explorar la base de código de forma segura antes de hacer cambios
- El subagente Explore aísla la salida verbosa de la exploración

### Habilidades clave:
- Usar el modo de planificación para tareas con consecuencias arquitectónicas (microservicios, migraciones que tocan 45+ archivos)
- Usar la ejecución directa para correcciones con un stack trace claro y un solo archivo
- Usar el subagente Explore para no agotar la ventana de contexto en tareas de varias fases
- Combinar enfoques: planificar para la exploración y ejecutar para la implementación

## 3.5 Refinamiento iterativo para la mejora progresiva

### Conocimientos clave:
- Los ejemplos concretos de entrada/salida son la forma más eficaz de comunicar expectativas
- **Iteración guiada por pruebas**: escribir primero las pruebas e iterar según los fallos
- Patrón "entrevista": Claude hace preguntas para descubrir consideraciones de diseño no evidentes
- Cuándo dar todos los problemas en un solo mensaje (interdependientes) vs uno tras otro (independientes)

### Habilidades clave:
- Dar 2-3 ejemplos concretos de entrada/salida para aclarar los requisitos de transformación
- Preparar conjuntos de pruebas con el comportamiento esperado, casos límite y requisitos de rendimiento antes de implementar
- Usar el patrón "entrevista" para descubrir aspectos de diseño (invalidación de caché, modos de fallo)
- Dar casos de prueba concretos con entradas de ejemplo y salidas esperadas para los casos límite

## 3.6 Integración de Claude Code en pipelines de CI/CD

### Conocimientos clave:
- La bandera `-p` (o `--print`) para el modo no interactivo en pipelines automatizados
- `--output-format json` y `--json-schema` para salida estructurada en CI
- CLAUDE.md aporta el contexto del proyecto (estándares de pruebas, criterios de revisión) a Claude Code lanzado desde CI
- **Aislamiento del contexto de sesión**: la misma sesión que generó el código lo revisa peor que una instancia independiente
- `--max-turns` y `--max-budget-usd` acotan las ejecuciones desatendidas; `--system-prompt` reemplaza el prompt por defecto, `--append-system-prompt` le añade texto
- `REVIEW.md`: instrucciones del repositorio solo para la revisión de código, leídas desde la rama base

### Habilidades clave:
- Ejecutar Claude Code en CI con `-p` para que no se quede esperando entrada interactiva
- Usar `--output-format json` + `--json-schema` para resultados estructurados (p.ej., comentarios en línea en el PR)
- Incluir los resultados de revisiones anteriores al volver a ejecutar tras nuevos commits (reportar solo problemas nuevos o sin corregir)
- Documentar en CLAUDE.md los estándares de pruebas y los fixtures disponibles para mejorar la generación de pruebas
- Incluir los archivos de prueba existentes en el contexto al generar pruebas nuevas, para evitar duplicados y mantener el estilo
- Limitar las ejecuciones en CI con `--max-turns` y `--max-budget-usd`
- Poner las reglas exclusivas de revisión en `REVIEW.md` y dejar las convenciones generales en CLAUDE.md

---

# Dominio 4: Ingeniería de prompts y salida estructurada (20%)

## 4.1 Diseño de prompts con criterios explícitos para precisión mejorada

### Conocimientos clave:
- Los criterios explícitos importan más que instrucciones vagas (p.ej., "marcar comentarios solo con discrepancia respecto código" vs "verificar precisión de comentarios")
- Las instrucciones genéricas tipo "sé más conservador" funcionan peor que criterios categoriales específicos
- Impacto de falsos positivos en confianza de desarrolladores: alta tasa de falsos positivos en algunas categorías socava confianza en categorías precisas

### Habilidades clave:
- Criterios específicos de revisión: qué problemas reportar (bugs, seguridad) vs saltar (estilo menor)
- Deshabilitar temporalmente categorías con alta tasa de falsos positivos
- Definir criterios explícitos de severidad con ejemplos de código para cada nivel

## 4.2 Uso de few-shot prompting para mejorar la consistencia de la salida

### Conocimientos clave:
- Los ejemplos few-shot son el método más eficaz para obtener una salida con formato consistente y accionable
- Los ejemplos few-shot pueden mostrar cómo tratar casos ambiguos (selección de herramientas, huecos en la cobertura de pruebas)
- Los ejemplos few-shot ayudan al modelo a generalizar a patrones nuevos en lugar de repetir lo habitual
- Los ejemplos few-shot pueden reducir las alucinaciones en tareas de extracción

### Habilidades clave:
- Dar 2-4 ejemplos específicos para escenarios ambiguos, con su razonamiento
- Incluir ejemplos few-shot que muestren el formato de salida (ubicación, problema, severidad, corrección sugerida)
- Dar ejemplos que distingan patrones de código aceptables de problemas reales
- Dar ejemplos de extracción correcta de documentos con estructuras diferentes

## 4.3 Salida estructurada garantizada con `tool_use` y esquemas JSON

### Conocimientos clave:
- `tool_use` con esquemas JSON es la forma más fiable de garantizar una salida conforme al esquema y eliminar errores de sintaxis JSON
- Con `tool_choice: "auto"` el modelo puede devolver texto; con `"any"` debe llamar a una herramienta; la selección forzada elige una herramienta concreta
- Los esquemas JSON estrictos eliminan los errores de sintaxis pero no evitan los semánticos (los totales no cuadran; valores en campos equivocados)
- Diseño del esquema: campos obligatorios vs opcionales; enums con "other" más un campo de detalle para poder ampliarlos

### Habilidades clave:
- Definir herramientas de extracción con esquemas JSON y leer los datos de los resultados de `tool_use`
- Usar `tool_choice: "any"` para garantizar salida estructurada cuando hay varios esquemas
- Forzar la llamada a una herramienta concreta: `tool_choice: {"type": "tool", "name": "extract_metadata"}`
- Hacer opcionales/nullable los campos que pueden no estar en la fuente, para no inventar valores
- Usar valores de enum como `"unclear"` y `"other"` más campos de detalle para una categorización ampliable

## 4.4 Validación, reintentos y ciclos de retroalimentación para la calidad de extracción

### Conocimientos clave:
- Retry-with-error-feedback: incluir los errores de validación concretos en el prompt de reintento para guiar la corrección
- Los reintentos no sirven cuando la información simplemente no está en la fuente
- Diseño del ciclo de retroalimentación: registrar el patrón que provocó un hallazgo (`detected_pattern`)
- Errores semánticos (los totales no cuadran) vs errores de sintaxis (los resuelve `tool_use`)

### Habilidades clave:
- Prompts de seguimiento con el documento original, la extracción incorrecta y los errores de validación concretos
- Detectar cuándo un reintento no servirá (la información necesaria solo está en un documento externo)
- Incluir campos `detected_pattern` en los hallazgos para analizar los falsos positivos
- Diseñar la autocorrección extrayendo a la vez `calculated_total` y `stated_total` para detectar discrepancias

## 4.5 Diseño de estrategias eficientes de procesamiento por lotes

### Conocimientos clave:
- Message Batches API: ahorro del 50%, ventana de procesamiento de hasta 24 horas, sin garantías SLA de latencia
- El procesamiento por lotes sirve para tareas que no bloquean (informes nocturnos, auditorías) y no para las que bloquean (verificaciones previas al merge)
- Batch API no admite llamadas a herramientas multi-turn dentro de una sola solicitud
- Los campos `custom_id` vinculan solicitud y respuesta dentro de un lote

### Habilidades clave:
- Usar la API sincrónica para verificaciones que bloquean y Batch API para cargas nocturnas o semanales
- Planificar la frecuencia de envío de lotes según el SLA (p.ej., ventanas de 4 horas para una garantía de 30 horas con 24 horas de procesamiento)
- Manejar los fallos reenviando solo los documentos fallidos (identificados por `custom_id`)
- Iterar sobre los prompts con una muestra antes del procesamiento a gran escala

## 4.6 Diseño de arquitecturas de revisión multi-instancia y multi-pasada

### Conocimientos clave:
- Límites de la autorrevisión: el modelo conserva su contexto de razonamiento y es menos probable que cuestione sus propias decisiones
- Las instancias de revisión independientes (sin el contexto de generación) encuentran mejor los problemas sutiles
- Revisión multi-pasada: análisis local por archivo más una pasada de integración entre archivos para evitar la dilución de la atención

### Habilidades clave:
- Usar una segunda instancia independiente de Claude para revisar los cambios sin el contexto de generación
- Dividir las revisiones de varios archivos en pasadas por archivo más pasadas de integración para analizar el flujo de datos entre archivos
- Usar pasadas de verificación con confianza autoevaluada para enrutar las revisiones de forma calibrada

---

# Dominio 5: Gestión de contexto y confiabilidad (15%)

## 5.1 Gestión de contexto para preservar información crítica

### Conocimientos clave:
- **Riesgos de sumarización progresiva**: condensación de valores numéricos, porcentajes, fechas en resúmenes vagos
- Efecto **"lost-in-the-middle"**: los modelos procesan inicio y final confiablemente, pero pueden perder hallazgos del medio
- Los resultados de herramientas se acumulan en contexto desproporcionalmente a relevancia
- Importancia transmitir historial completo en solicitudes API subsecuentes
- Ventanas deslizantes sobre el historial de la conversación y los resultados recuperados: conservar completos los turnos más recientes, resumir o descartar los antiguos
- Las definiciones de herramientas también ocupan contexto: el nombre, la descripción y el esquema de cada herramienta se envían con cada solicitud

### Habilidades clave:
- Extraer hechos transaccionales a bloque permanente "case facts"
- Recortar salida verbosa de herramientas a campos relevantes
- Colocar hallazgos clave al inicio de datos agregados
- Requerir a subagentes incluir metadatos (fechas, fuentes)
- Dar a un agente solo las herramientas que su tarea necesita, para ahorrar contexto y mejorar la selección de herramientas

## 5.2 Diseño de patrones de escalada eficaces y resolución de ambigüedades

### Conocimientos clave:
- Desencadenantes de escalada adecuados: petición explícita de un humano, huecos o excepciones en la política, imposibilidad de avanzar
- Escalada inmediata (petición explícita) vs intento de resolver (dentro del alcance del agente)
- El análisis de sentimiento y la confianza autoevaluada del modelo no son indicadores fiables de la complejidad del caso
- Varias coincidencias de cliente exigen pedir identificadores adicionales, no adivinar con heurísticas

### Habilidades clave:
- Criterios de escalada explícitos con ejemplos few-shot en el prompt del sistema
- Atender de inmediato la petición explícita de un humano, sin investigar más
- Escalar cuando la política es ambigua o no dice nada sobre la solicitud concreta
- Pedir identificadores adicionales cuando los resultados de herramientas contienen varias coincidencias

## 5.3 Estrategias de propagación de errores en sistemas multiagente

### Conocimientos clave:
- El contexto de error estructurado (tipo de fallo, consulta, resultados parciales, alternativas) permite al coordinador recuperarse mejor
- Distinguir fallos de acceso (un timeout exige decidir si reintentar) de resultados vacíos válidos (sin coincidencias)
- Los estados de error genéricos ("búsqueda no disponible") ocultan al coordinador un contexto valioso
- Suprimir el error en silencio o abortar todo el flujo por un solo fallo son ambos antipatrones

### Habilidades clave:
- Devolver contexto de error estructurado: tipo de fallo, qué se intentó, resultados parciales, posibles alternativas
- Distinguir fallos de acceso de resultados vacíos válidos
- Recuperarse localmente en los subagentes ante fallos transitorios; propagar solo los errores irrecuperables, con los resultados parciales
- Anotar la cobertura en la síntesis: qué está bien respaldado y dónde quedan huecos

## 5.4 Gestión eficiente del contexto al investigar bases de código grandes

### Conocimientos clave:
- Degradación del contexto en sesiones largas: el modelo empieza a dar respuestas inestables y a hablar de "patrones típicos" en lugar de clases concretas
- Los archivos scratchpad conservan los hallazgos clave más allá de los límites del contexto
- Delegar en subagentes aísla la salida verbosa de la exploración
- La preservación estructurada del estado permite recuperarse de caídas

### Habilidades clave:
- Lanzar subagentes para preguntas concretas y mantener la coordinación general en el agente principal
- Usar archivos scratchpad para guardar los hallazgos clave y consultarlos después
- Resumir los hallazgos clave antes de lanzar los subagentes de la siguiente fase
- Usar `/compact` para reducir el uso de contexto en investigaciones largas

## 5.5 Flujos de trabajo con supervisión humana y calibración de confianza

### Conocimientos clave:
- Las métricas agregadas (p.ej., 97% de precisión global) pueden ocultar un mal rendimiento en tipos de documento o campos concretos
- El muestreo aleatorio estratificado mide la tasa de errores en las extracciones de alta confianza
- Calibración de la confianza por campo con conjuntos de validación etiquetados
- Validar la precisión por tipo de documento y por campo antes de automatizar

### Habilidades clave:
- Aplicar muestreo aleatorio estratificado para detectar nuevos patrones de error
- Analizar la precisión por tipo de documento y por campo para confirmar un rendimiento estable
- Devolver puntuaciones de confianza por campo y calibrar los umbrales de revisión con datos etiquetados
- Enviar a revisión humana las extracciones de baja confianza o de fuentes ambiguas

## 5.6 Preservación del origen (provenance) y manejo de la incertidumbre en la síntesis de varias fuentes

### Conocimientos clave:
- La atribución se pierde al resumir si no se conservan las correspondencias "afirmación -> fuente"
- Las correspondencias estructuradas deben conservarse durante la agregación
- Ante estadísticas en conflicto, anotar el conflicto con su atribución en lugar de elegir un valor arbitrariamente
- Incluir fechas de publicación o recopilación para no confundir diferencias temporales con contradicciones

### Habilidades clave:
- Exigir a los subagentes correspondencias "afirmación -> fuente" (URL, nombre del documento, citas)
- Estructurar los informes separando los hallazgos estables de los discutidos
- Conservar los valores en conflicto con anotaciones y pasarlos al coordinador para conciliarlos
- Incluir fechas de publicación para interpretar correctamente el tiempo
- Presentar el contenido según su tipo: datos financieros en tablas, noticias en prosa, hallazgos técnicos en listas estructuradas

---

# Ejercicios prácticos

## Ejercicio 1: Agente con varias herramientas y lógica de escalada

**Objetivo:** Diseñar un ciclo de agente con integración de herramientas, manejo estructurado de errores y escalada.

**Pasos:**
1. Define 3–4 herramientas MCP con descripciones detalladas (incluye dos herramientas parecidas para probar la selección de herramientas)
2. Implementa un ciclo de agente que verifique `stop_reason` (`"tool_use"` / `"end_turn"`)
3. Añade respuestas de error estructuradas: `errorCategory`, `isRetryable`, descripción
4. Implementa un hook interceptor que bloquee las operaciones por encima de un umbral y las dirija a la escalada
5. Prueba con solicitudes de varios aspectos

**Dominios:** 1 (Arquitectura de agentes), 2 (Herramientas y MCP), 5 (Contexto y confiabilidad)

---

## Ejercicio 2: Configuración de Claude Code para el desarrollo en equipo

**Objetivo:** Configurar CLAUDE.md, comandos personalizados, reglas por ruta y servidores MCP.

**Pasos:**
1. Crea un CLAUDE.md a nivel de proyecto con estándares universales
2. Crea archivos en `.claude/rules/` con frontmatter YAML para distintas áreas del código (`paths: ["src/api/**/*"]`, `paths: ["**/*.test.*"]`)
3. Crea un skill de proyecto en `.claude/skills/` con `context: fork` y `allowed-tools`
4. Configura un servidor MCP en `.mcp.json` con variables de entorno + una configuración personal en `~/.claude.json`
5. Prueba el modo de planificación frente a la ejecución directa en tareas de distinta complejidad

**Dominios:** 3 (Configuración de Claude Code), 2 (Herramientas y MCP)

---

## Ejercicio 3: Pipeline de extracción estructurada de datos

**Objetivo:** Esquemas JSON, `tool_use` para salida estructurada, ciclos de validación/reintento, procesamiento por lotes.

**Pasos:**
1. Define una herramienta de extracción con un esquema JSON (campos required/optional, enums con `"other"`, campos nullable)
2. Construye un ciclo de validación: ante un error, reintenta con el documento, la extracción incorrecta y el error de validación concreto
3. Añade ejemplos few-shot para documentos con estructuras diferentes
4. Usa procesamiento por lotes mediante la Message Batches API: 100 documentos, manejo de fallos mediante `custom_id`
5. Deriva a humanos: puntuaciones de confianza por campo, análisis por tipo de documento

**Dominios:** 4 (Ingeniería de prompts), 5 (Contexto y confiabilidad)

---

## Ejercicio 4: Diseño y depuración de un pipeline de investigación multiagente

**Objetivo:** Orquestación de subagentes, paso de contexto, propagación de errores, síntesis con seguimiento de fuentes.

**Pasos:**
1. Un coordinador con 2+ subagentes (`allowedTools` incluye `"Agent"`, llamado `"Task"` en la guía de examen; el contexto se pasa explícitamente en los prompts)
2. Ejecuta subagentes en paralelo mediante varias llamadas a `Task` en una sola respuesta
3. Exige salida estructurada de los subagentes: afirmación, cita, URL de la fuente, fecha de publicación
4. Simula un timeout de un subagente: devuelve al coordinador un contexto de error estructurado y continúa con resultados parciales
5. Prueba con datos en conflicto: conserva ambos valores con atribución; separa los hallazgos confirmados de los discutidos

**Dominios:** 1 (Arquitectura de agentes), 2 (Herramientas y MCP), 5 (Contexto y confiabilidad)

---

# Apéndice: Tecnologías y conceptos

| Tecnología | Aspectos clave |
|---|---|
| **Claude Agent SDK** | AgentDefinition, ciclos de agente, `stop_reason`, hooks (PostToolUse), generación de subagentes mediante Task (ahora la herramienta Agent), `allowedTools` |
| **Model Context Protocol (MCP)** | Servidores MCP, herramientas, recursos, `isError`, descripciones de herramientas, `.mcp.json`, variables de entorno |
| **Claude Code** | Jerarquía CLAUDE.md, `.claude/rules/` con glob-patterns, `.claude/commands/`, `.claude/skills/` con SKILL.md, modo planificación, `/compact`, `--resume`, `fork_session`, reglas de permisos, hooks en la configuración, `REVIEW.md` |
| **Claude Code CLI** | `-p` / `--print` para modo no interactivo, `--output-format json`, `--json-schema`, `--max-turns`, `--max-budget-usd`, `--system-prompt`, `--append-system-prompt`, `--fork-session` |
| **Claude API** | `tool_use` con JSON-schemas, `tool_choice` ("auto"/"any"/forzado/"none"), `stop_reason`, `max_tokens`, prompts del sistema |
| **Message Batches API** | Ahorro del 50%, ventana de hasta 24 horas, `custom_id`, sin tool calling multi-turn |
| **JSON Schema** | Required vs optional, campos nullable, tipos enum, `"other"` + detail, modo estricto |
| **Pydantic** | Validación de esquemas, errores semánticos, ciclos de validación/reintento |
| **Herramientas integradas** | Read, Write, Edit, Bash, Grep, Glob: propósito y criterios de selección |
| **Few-shot prompting** | Ejemplos dirigidos para situaciones ambiguas, generalización a patrones nuevos |
| **Prompt chaining** | Descomposición secuencial en pasadas enfocadas |
| **Ventana de contexto** | Presupuestos de tokens, resumen progresivo, "lost in the middle", archivos scratchpad, ventanas deslizantes, tamaño de las definiciones de herramientas |
| **Gestión de sesiones** | Resume, `fork_session`, sesiones con nombre, aislamiento de contexto |
| **Calibración de confianza** | Puntuación por campo, calibración con conjuntos etiquetados, muestreo estratificado |

---

# Temas fuera del alcance

Los siguientes temas adyacentes **NO** aparecerán en el examen:

- Fine-tuning de modelos Claude o entrenamiento de modelos personalizados
- Autenticación, facturación o gestión de cuenta de la Claude API
- Implementación detallada en lenguajes de programación o frameworks específicos (más allá de lo necesario para configurar herramientas y esquemas)
- Despliegue o alojamiento de servidores MCP (infraestructura, redes, orquestación de contenedores)
- Arquitectura interna de Claude, proceso de entrenamiento o pesos del modelo
- Constitutional AI, RLHF o metodologías de entrenamiento de seguridad
- Modelos de embeddings o detalles de implementación de bases de datos vectoriales
- Computer use (automatización del navegador, interacción con el escritorio)
- Capacidades de análisis de imágenes (Vision)
- Streaming API o server-sent events
- Rate limiting, cuotas o cálculos detallados de costos de la API
- OAuth, rotación de claves de API o detalles de protocolos de autenticación
- Configuraciones específicas de proveedores de nube (AWS, GCP, Azure)
- Benchmarks de rendimiento o métricas de comparación de modelos
- Detalles de implementación del prompt caching (más allá de saber que existe)
- Algoritmos de conteo de tokens o detalles de la tokenización

---

# Recomendaciones para preparación

1. **Crea un agente con Claude Agent SDK** -- implementa un ciclo de agente completo con llamadas a herramientas, manejo de errores y gestión de sesiones. Practica con subagentes y con el paso explícito de contexto.

2. **Configura Claude Code para un proyecto real** -- usa la jerarquía de CLAUDE.md, reglas por ruta en `.claude/rules/`, skills con `context: fork` y `allowed-tools`, e integración de servidores MCP.

3. **Diseña y prueba herramientas MCP** -- escribe descripciones que diferencien herramientas parecidas, devuelve errores estructurados con categorías y flags de reintento, y prueba con solicitudes ambiguas de usuarios.

4. **Construye un pipeline de extracción de datos** -- usa `tool_use` con esquemas JSON, ciclos de validación/reintento, campos optional/nullable y procesamiento por lotes mediante la Message Batches API.

5. **Practica la ingeniería de prompts** -- añade ejemplos few-shot para escenarios ambiguos, criterios de revisión explícitos y arquitecturas de varias pasadas para revisiones de código grandes.

6. **Estudia los patrones de gestión de contexto** -- extrae hechos de salidas verbosas, usa archivos scratchpad y delega la exploración en subagentes para manejar los límites de contexto.

7. **Entiende la escalada y human-in-the-loop** -- cuándo escalar (vacíos en la política, solicitud explícita del usuario, imposibilidad de avanzar) y flujos de derivación basados en la confianza.

8. **Haz un examen de práctica** antes del real. Usa los mismos escenarios y formato.

---

<!-- claude-guides-cta -->
> **Practica en línea:** preguntas de práctica gratuitas y exámenes cronometrados para las cinco certificaciones de Claude en [claude-guides.com](https://claude-guides.com/es/?utm_source=github&utm_medium=study_guide&utm_campaign=guide_es)
