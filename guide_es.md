# Certificación Claude Certified Architect -- Foundations

## Guía de estudio (basada en la guía oficial del examen)

<!-- claude-guides-cta -->
> **Practica en línea:** preguntas de práctica gratuitas y exámenes cronometrados para las cinco certificaciones de Claude en [claude-guides.com](https://claude-guides.com/es/) · [test práctico de 60 preguntas](https://claude-guides.com/practice/?lang=es#/ccar-f-practical)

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
| Escenarios | 4 de 8 posibles (seleccionados al azar) |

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

### Escenario 7: Patrones de arquitectura de IA conversacional
Diseñas sistemas conversacionales de múltiples turnos que cubren gestión de ventana de contexto, persistencia de instrucciones a lo largo de los turnos, estrategias de memoria, diseño de herramientas para ejecución segura y manejo de entradas de usuario ambiguas o contradictorias.

### Escenario 8: Herramientas de IA agéntica *(contenido faltante — ¡ayúdanos a completarlo!)*
Este escenario ha sido reportado por candidatos del examen pero aún no está cubierto en esta guía.

---

# Documentación oficial

| Recurso | URL |
|---|---|
| **Claude API -- Messages** | https://platform.claude.com/docs/en/api/messages |
| **Claude API -- Tool Use** | https://platform.claude.com/docs/en/build-with-claude/tool-use |
| **Claude API -- Message Batches** | https://platform.claude.com/docs/en/build-with-claude/message-batches |
| **Claude Agent SDK -- Descripción general** | https://platform.claude.com/docs/en/agent-sdk/overview |
| **Claude Agent SDK -- Hooks** | https://platform.claude.com/docs/en/agent-sdk/hooks |
| **Claude Agent SDK -- Subagentes** | https://platform.claude.com/docs/en/agent-sdk/subagents |
| **Claude Agent SDK -- Sesiones** | https://platform.claude.com/docs/en/agent-sdk/sessions |
| **Model Context Protocol (MCP)** | https://modelcontextprotocol.io/ |
| **MCP -- Herramientas** | https://modelcontextprotocol.io/docs/concepts/tools |
| **MCP -- Recursos** | https://modelcontextprotocol.io/docs/concepts/resources |
| **MCP -- Servidores** | https://modelcontextprotocol.io/docs/concepts/servers |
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
- `model` -- selección del modelo (claude-opus-4-6, claude-sonnet-4-6, claude-haiku-4-5)
- `max_tokens` -- número máximo de tokens en la respuesta
- `system` -- prompt del sistema (establece el comportamiento del modelo)
- `messages` -- historial de conversación (es obligatorio pasar el historial completo para mantener la coherencia)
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

> Documentación: [Tool Use](https://platform.claude.com/docs/en/build-with-claude/tool-use)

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

## 2.4 Esquemas JSON para salida estructurada

Usar `tool_use` con esquemas JSON es la forma **más confiable** de obtener salida estructurada de Claude. Esto:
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
      "minimum": 0,
      "maximum": 1
    },
    "optional_field": {
      "type": ["string", "null"],
      "description": "Null si la información no se encuentra en la fuente"
    }
  },
  "required": ["category", "severity"]
}
```

**Reglas de diseño de esquemas:**
1. **Required vs Optional:** marca campos como required solo si la información siempre está disponible. Los campos obligatorios fuerzan al modelo a inventar valores si no están en la fuente.
2. **Campos nullables:** usa `"type": ["string", "null"]` para información que puede no estar presente. El modelo devolverá `null` en lugar de inventar.
3. **Enum con "other":** para categorización, agrega `"other"` + detail string para no perder datos fuera de categorías predefinidas.
4. **Enum "unclear":** para casos donde el modelo no puede determinar la categoría con precisión -- un "unclear" honesto es mejor que una categoría errónea.

## 2.5 Distinción entre errores sintácticos y semánticos

| Tipo de error | Ejemplo | Solución |
|---|---|---|
| **Sintáctico** | JSON inválido, tipo de campo incorrecto | tool_use con esquema JSON (lo elimina completamente) |
| **Semántico** | Los totales de las filas no coinciden, valor en campo incorrecto, fabricación | Validaciones, reintento con retroalimentación, auto-corrección |

---

# Capítulo 3: Claude Agent SDK -- construcción de sistemas de agentes

> Documentación: [Agent SDK](https://platform.claude.com/docs/en/agent-sdk/overview) | [Hooks](https://platform.claude.com/docs/en/agent-sdk/hooks) | [Subagents](https://platform.claude.com/docs/en/agent-sdk/subagents) | [Sessions](https://platform.claude.com/docs/en/agent-sdk/sessions)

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
- Establecer un límite arbitrario de iteraciones (max_iterations=5) como mecanismo de parada principal
- Verificar el contenido de texto de la respuesta como indicador de finalización

**Enfoque correcto:** la única señal confiable de finalización es `stop_reason == "end_turn"`.

## 3.2 Configuración de AgentDefinition

`AgentDefinition` es el objeto de configuración del agente en Claude Agent SDK:

```python
agent = AgentDefinition(
    name="customer_support",
    description="Procesa solicitudes de clientes sobre devoluciones y problemas de pedidos",
    system_prompt="Eres un agente de soporte al cliente...",
    allowed_tools=["get_customer", "lookup_order", "process_refund", "escalate_to_human"],
    # Para el coordinador:
    # allowed_tools=["Task", "get_customer", ...]
)
```

**Parámetros clave:**
- `name` / `description` -- identificación y descripción del agente
- `system_prompt` -- prompt del sistema con instrucciones
- `allowed_tools` -- lista de herramientas permitidas (principio de privilegios mínimos)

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

```python
# allowed_tools del coordinador debe incluir "Task"
coordinator_agent = AgentDefinition(
    allowed_tools=["Task", "get_customer"]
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
@hook("PostToolUse")
def normalize_dates(tool_result):
    # Convertir timestamp Unix -> ISO 8601
    # Convertir "Mar 5, 2025" -> "2025-03-05"
    return normalized_result
```

**Hook de intercepción de llamadas salientes** -- bloquea acciones que violen política:
```python
# Ejemplo: bloquear reembolsos mayores a $500
@hook("PreToolUse")
def enforce_refund_limit(tool_call):
    if tool_call.name == "process_refund" and tool_call.args.amount > 500:
        return redirect_to_escalation(tool_call)
```

**Distinción clave: hooks vs instrucciones en prompts**

| Característica | Hooks | Instrucciones en prompts |
|---|---|---|
| Garantía | **Determinística** (100%) | **Probabilística** (>90%, pero no 100%) |
| Cuándo usar | Reglas de negocio críticas, operaciones financieras, cumplimiento | Preferencias generales, recomendaciones, formato |
| Ejemplo | Bloquear reembolsos >$500 | "Intenta resolver el problema antes de escalar" |

**Regla:** cuando un error tiene consecuencias financieras, legales o de seguridad -- usa hooks, no prompts.

# Capítulo 4: Model Context Protocol (MCP)

> Documentación: [MCP](https://modelcontextprotocol.io/) | [Tools](https://modelcontextprotocol.io/docs/concepts/tools) | [Resources](https://modelcontextprotocol.io/docs/concepts/resources) | [Servers](https://modelcontextprotocol.io/docs/concepts/servers)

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

**Aspectos clave:**
- El archivo `.mcp.json` se almacena en la raíz del proyecto y se gestiona mediante VCS
- Las variables de entorno (`${GITHUB_TOKEN}`) se usan para secretos -- los tokens no se hacen commit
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
  "content": {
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
  "content": "Operation failed"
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
- La profundidad máxima de importes anidados es 5 niveles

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
- La regla se carga **solo** cuando Claude Code edita un archivo que coincide con el patrón `paths`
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
- Abre el archivo `CLAUDE.md` para edición, permitiendo guardar notas, preferencias y contexto
- La información se persiste entre sesiones y se carga automáticamente al iniciar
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
claude -p "Revisa este PR" --output-format json --json-schema '{"type":"object",...}'
```
- `--output-format json` -- salida en formato JSON
- `--json-schema` -- validación de salida según esquema
- El resultado se puede analizar para postear automáticamente comentarios inline en PR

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

**Cuándo iniciar una sesión nueva en lugar de reanudar:**
- Los resultados de herramientas están desactualizados (archivos cambiaron)
- Ha pasado mucho tiempo y el contexto se degradó
- Es mejor comenzar con "Aquí hay un resumen breve de lo que descubrimos: ..." que reanudar con datos antiguos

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

> Documentación: [Message Batches](https://platform.claude.com/docs/en/build-with-claude/message-batches)

## 7.1 Descripción general

La API de Message Batches permite enviar lotes de solicitudes para procesamiento asincrónico:

| Característica | Valor |
|---|---|
| Ahorro | **50%** del costo de llamadas sincrónicas |
| Ventana de procesamiento | Hasta **24 horas** (sin garantías SLA de latencia) |
| Multi-turn tool calling | **No soportado** (una solicitud = una respuesta) |
| Correlación | Campo `custom_id` para vincular solicitud y respuesta |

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
  "attempted_query": "Impacto de AI en industria musical",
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
- ¿Invitar otro subagente?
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
- Usa `allowedTools` para limitar conjunto de herramientas del subagente -- menos herramientas = menos distracciones y menos gasto de contexto

## 11.6 Preservación estructurada de estado (para recuperación de crash)

Cada agente exporta su estado a ubicación conocida:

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

El coordinador carga el manifiesto al reanudar:
```json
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
- Herramienta `Task` para generar subagentes; `allowedTools` debe incluir `"Task"` para coordinador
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
- `retriable: false` para violaciones de reglas de negocio con explicaciones comprensibles para usuario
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

### Habilidades clave:
- Diagnosticar problemas de jerarquía (nuevo miembro no obtiene instrucciones -- están en nivel usuario en lugar de proyecto)
- `@path` (p.ej., `@./standards/testing.md`) para inclusión selectiva de estándares en CLAUDE.md de cada paquete
- Dividir CLAUDE.md grandes en archivos en `.claude/rules/` (testing.md, api-conventions.md, deployment.md)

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

### Habilidades clave:
- Ejecutar Claude Code en CI con `-p` para que no se quede esperando entrada interactiva
- Usar `--output-format json` + `--json-schema` para resultados estructurados (p.ej., comentarios en línea en el PR)
- Incluir los resultados de revisiones anteriores al volver a ejecutar tras nuevos commits (reportar solo problemas nuevos o sin corregir)
- Documentar en CLAUDE.md los estándares de pruebas y los fixtures disponibles para mejorar la generación de pruebas
- Incluir los archivos de prueba existentes en el contexto al generar pruebas nuevas, para evitar duplicados y mantener el estilo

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

### Habilidades clave:
- Extraer hechos transaccionales a bloque permanente "case facts"
- Recortar salida verbosa de herramientas a campos relevantes
- Colocar hallazgos clave al inicio de datos agregados
- Requerir a subagentes incluir metadatos (fechas, fuentes)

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

# Ejemplos de preguntas de examen

## Pregunta 1 (Escenario: Agente de soporte al cliente)

**Situación:** Los datos muestran que en 12% de casos el agente omite `get_customer` y solo llama `lookup_order` por nombre, resultando en devoluciones erróneas.

**¿Cuál es el cambio más efectivo?**

- A) Agregar precondición programática que bloquee `lookup_order` hasta obtener ID de `get_customer` **[CORRECTO]**
- B) Mejorar el prompt del sistema
- C) Agregar ejemplos few-shot
- D) Implementar clasificador de enrutamiento

**Por qué A:** Lógica comercial crítica requiere garantías determinísticas, que solo enfoques programáticos pueden dar.

---

## Pregunta 2 (Escenario: Agente de soporte al cliente)

**Situación:** Agente frecuentemente llama `get_customer` en lugar de `lookup_order` para preguntas sobre pedidos. Las descripciones son mínimas y similares.

**¿Cuál es el primer paso?**

- A) Ejemplos few-shot
- B) Expandir descripciones de cada herramienta con formatos, ejemplos y límites **[CORRECTO]**
- C) Capa de enrutamiento
- D) Combinar herramientas

**Por qué B:** Descripciones son mecanismo principal de selección. Es solución de menor esfuerzo, más efectiva.

---

## Pregunta 3 (Escenario: Agente de soporte al cliente)

**Situación:** El agente resuelve solo el 55% de los casos, con un objetivo del 80%. Escala casos simples e intenta resolver por su cuenta excepciones complejas de la política.

**¿Cómo mejoras la calibración?**

- A) Añadir criterios de escalada explícitos con ejemplos few-shot **[CORRECTO]**
- B) Confianza autoevaluada (1-10) con escalada automática
- C) Un clasificador aparte entrenado con datos históricos
- D) Análisis de sentimiento

**Por qué A:** Ataca directamente la causa raíz: los límites de decisión poco claros. B no es fiable (el modelo puede equivocarse con total confianza). C es sobreingeniería. D resuelve otro problema (el estado de ánimo != la complejidad).

---

## Pregunta 4 (Escenario: Generación de código con Claude Code)

**Situación:** Necesitas un comando `/review` personalizado para la revisión de código estándar que esté disponible para todo el equipo al clonar el repositorio.

**¿Dónde debes crear el archivo del comando?**

- A) `.claude/commands/` en el repositorio del proyecto **[CORRECTO]**
- B) `~/.claude/commands/`
- C) El `CLAUDE.md` raíz
- D) `.claude/config.json`

**Por qué A:** Los comandos de proyecto guardados en `.claude/commands/` están bajo control de versiones y quedan disponibles automáticamente para todos. B es para comandos personales. C es para instrucciones, no para definir comandos. D no existe.

---

## Pregunta 5 (Escenario: Generación de código con Claude Code)

**Situación:** Necesitas reestructurar un monolito en microservicios (decenas de archivos, decisiones sobre los límites de los servicios).

**¿Qué enfoque debes usar?**

- A) Modo de planificación: explorar la base de código, entender las dependencias y diseñar un enfoque **[CORRECTO]**
- B) Ejecución directa de forma incremental
- C) Ejecución directa con instrucciones detalladas desde el principio
- D) Ejecución directa y pasar a planificación cuando se complique

**Por qué A:** El modo de planificación está pensado para cambios grandes, varios enfoques posibles y decisiones arquitectónicas. B arriesga un retrabajo costoso. C supone que ya conoces la estructura. D es reactivo.

---

## Pregunta 6 (Escenario: Generación de código con Claude Code)

**Situación:** Una base de código tiene convenciones distintas según el área (React, API, base de datos). Las pruebas están junto al código. Quieres que las convenciones se apliquen automáticamente.

**¿Qué enfoque debes usar?**

- A) Archivos `.claude/rules/` con frontmatter YAML y patrones glob **[CORRECTO]**
- B) Poner todo en el CLAUDE.md raíz
- C) Skills en `.claude/skills/`
- D) Un CLAUDE.md en cada directorio

**Por qué A:** `.claude/rules/` con patrones glob (p.ej., `**/*.test.tsx`) permite aplicar convenciones automáticamente según la ruta del archivo, ideal para pruebas repartidas por toda la base de código. B depende de que el modelo lo deduzca. C es manual, bajo demanda. D funciona mal cuando los archivos relevantes están en muchos directorios.

---

## Pregunta 7 (Escenario: Sistema de investigación multiagente)

**Situación:** El sistema investiga "el impacto de la IA en las industrias creativas", pero los informes solo cubren las artes visuales. El coordinador descompuso el tema en: "IA en el arte digital", "IA en el diseño gráfico", "IA en la fotografía".

**¿Cuál es la causa?**

- A) El agente de síntesis no detecta los huecos
- B) El coordinador descompuso la tarea de forma demasiado estrecha **[CORRECTO]**
- C) El agente de búsqueda web no busca con suficiente profundidad
- D) El agente de análisis de documentos filtra las fuentes no visuales

**Por qué B:** Los registros muestran que el coordinador descompuso "industrias creativas" solo en subtemas visuales y dejó fuera por completo la música, la literatura y el cine. Los subagentes hicieron bien su trabajo: el problema está en lo que se les asignó.

---

## Pregunta 8 (Escenario: Sistema de investigación multiagente)

**Situación:** Un subagente de búsqueda web agota el tiempo de espera mientras investiga un tema complejo. Tienes que diseñar cómo se devuelve la información del error al coordinador.

**¿Qué enfoque de propagación de errores permite mejor una recuperación inteligente?**

- A) Devolver al coordinador un contexto de error estructurado: tipo de fallo, consulta, resultados parciales y alternativas **[CORRECTO]**
- B) Implementar reintentos automáticos con backoff exponencial dentro del subagente y luego devolver un estado genérico "búsqueda no disponible"
- C) Capturar el timeout dentro del subagente y devolver un conjunto de resultados vacío marcado como éxito
- D) Propagar la excepción de timeout a un manejador de nivel superior que termine todo el flujo de trabajo

**Por qué A:** El contexto de error estructurado da al coordinador lo que necesita para decidir si reintentar con una consulta modificada, probar otro enfoque o continuar con resultados parciales. B oculta el contexto tras un estado genérico. C disfraza el fallo de éxito. D aborta todo el flujo sin necesidad.

---

## Pregunta 9 (Escenario: Sistema de investigación multiagente)

**Situación:** El agente de síntesis a menudo necesita verificar afirmaciones concretas al combinar resultados. Ahora, cuando hace falta verificar algo, el agente de síntesis devuelve el control al coordinador, que llama al agente de búsqueda web y vuelve a ejecutar la síntesis con los nuevos resultados. Esto añade 2-3 viajes de ida y vuelta por tarea y aumenta la latencia un 40%. Tu análisis muestra que el 85% de estas comprobaciones son verificaciones simples de datos (fechas, nombres, estadísticas) y el 15% requiere una investigación más profunda.

**¿Cómo reduces la sobrecarga manteniendo la fiabilidad?**

- A) Dar al agente de síntesis una herramienta limitada `verify_fact` para las comprobaciones simples y seguir enviando las verificaciones complejas a través del coordinador **[CORRECTO]**
- B) Acumular todas las necesidades de verificación en un lote y devolverlas al coordinador al final
- C) Dar al agente de síntesis acceso completo a todas las herramientas de búsqueda web
- D) Guardar en caché de forma proactiva contexto adicional alrededor de cada fuente

**Por qué A:** Aplica el principio de mínimo privilegio: el agente de síntesis recibe exactamente lo que necesita para el 85% de los casos habituales (verificaciones simples) y se mantiene la ruta a través del coordinador para las investigaciones complejas. B introduce dependencias que bloquean (los pasos posteriores de la síntesis pueden depender de datos verificados antes). C rompe la separación de responsabilidades. D se basa en una caché especulativa que no puede prever las necesidades de forma fiable.

---

## Pregunta 10 (Escenario: Claude Code para CI)

**Situación:** Un pipeline ejecuta `claude "Analyze this pull request for security issues"`, pero se queda colgado esperando entrada interactiva.

**¿Cuál es el enfoque correcto?**

- A) Usar la bandera `-p`: `claude -p "Analyze this pull request for security issues"` **[CORRECTO]**
- B) Establecer `CLAUDE_HEADLESS=true`
- C) Redirigir stdin desde `/dev/null`
- D) Usar `--batch`

**Por qué A:** `-p` (o `--print`) es la forma documentada de ejecutar Claude Code en modo no interactivo. Procesa el prompt, escribe en stdout y termina. Las demás opciones son funciones que no existen o trucos de Unix.

---

## Pregunta 11 (Escenario: Claude Code para CI)

**Situación:** El equipo quiere reducir el coste de la API del análisis automatizado. Ahora Claude atiende dos flujos en tiempo real: (1) una verificación previa al merge que bloquea y debe terminar antes de que los desarrolladores puedan fusionar un PR, y (2) un informe de deuda técnica que se genera por la noche para revisarlo por la mañana. Un responsable propone pasar ambos a la Message Batches API para ahorrar un 50%.

**¿Cómo debes evaluar esta propuesta?**

- A) Usar el procesamiento por lotes solo para los informes de deuda técnica y mantener las llamadas en tiempo real para las verificaciones previas al merge **[CORRECTO]**
- B) Pasar ambos flujos al procesamiento por lotes y consultar periódicamente si han terminado
- C) Mantener las llamadas en tiempo real para ambos, para evitar problemas de orden en los resultados de los lotes
- D) Pasar ambos al procesamiento por lotes, con vuelta al tiempo real si un lote tarda demasiado

**Por qué A:** La Message Batches API ahorra un 50%, pero el procesamiento puede tardar hasta 24 horas sin SLA de latencia garantizado. Eso la hace inadecuada para verificaciones previas al merge que bloquean a desarrolladores que esperan, pero ideal para cargas nocturnas por lotes como los informes de deuda técnica.

---

## Pregunta 12 (Escenario: Revisión de código de varios archivos)

**Situación:** Un pull request modifica 14 archivos de un módulo de seguimiento de inventario. Una revisión de una sola pasada de todos los archivos da resultados inconsistentes: comentarios detallados en unos archivos y superficiales en otros, bugs evidentes que se pasan por alto y observaciones contradictorias (un patrón se marca como problemático en un archivo pero se aprueba en código idéntico de otro).

**¿Cómo debes reestructurar la revisión?**

- A) Dividirla en pasadas enfocadas: analizar cada archivo por separado en busca de problemas locales y luego hacer una pasada de integración aparte para los flujos de datos entre archivos **[CORRECTO]**
- B) Exigir a los desarrolladores que dividan los PR grandes en envíos de 3-4 archivos
- C) Cambiar a un modelo de nivel superior con una ventana de contexto mayor para revisar los 14 archivos de una sola pasada
- D) Hacer tres pasadas independientes de revisión del PR completo y reportar solo los problemas encontrados en al menos dos

**Por qué A:** Las pasadas enfocadas atacan directamente la causa raíz: la dilución de la atención al procesar muchos archivos a la vez. El análisis por archivo garantiza una profundidad uniforme, y una pasada de integración aparte detecta los problemas entre archivos. B traslada la carga a los desarrolladores sin mejorar el sistema. C parte de un error: un contexto mayor no mejora la calidad de la atención. D suprime bugs reales al exigir consenso entre detecciones inconsistentes.

---

# Prueba práctica

> 60 preguntas en 4 escenarios. El formato y la dificultad corresponden al examen real.
> 
> También puedes practicar estas preguntas en un archivo HTML con formato de examen: [Test Práctico (ES)](https://claude-guides.com/practice/?lang=es#/ccar-f-practical)

## Escenario: Sistema de investigación multiagente

---

## Pregunta 1 (Escenario: Sistema de investigación multiagente)

**Situación:** Un agente de análisis de documentos descubre que dos fuentes creíbles contienen estadísticas directamente contradictorias para una métrica clave: un informe gubernamental indica un crecimiento del 40%, mientras que un análisis del sector indica un 12%. Ambas fuentes parecen creíbles, y la discrepancia podría afectar de forma sustancial las conclusiones de la investigación. ¿Cómo debería manejar esta situación el agente de análisis de documentos de la forma más eficaz?

**¿Qué enfoque es más eficaz?**

- A) Aplicar heurísticas de credibilidad para elegir el número más probablemente correcto, terminar el análisis con ese valor y añadir una nota a pie de página que mencione la discrepancia.
- B) Incluir ambos números en el resultado del análisis sin marcarlos como contradictorios, dejando que el agente de síntesis decida cuál usar según un contexto más amplio.
- C) Detener el análisis y escalar de inmediato al coordinador, pidiéndole que decida qué fuente es más autorizada antes de continuar.
- D) Completar el análisis con ambos números, anotar explícitamente el conflicto con la atribución de cada fuente, y dejar que el coordinador decida cómo reconciliar los datos antes de pasarlos a síntesis. **[CORRECTO]**

**Por qué D:** Este enfoque preserva la separación de responsabilidades: el agente de análisis completa su trabajo principal sin bloquearse, conserva ambos valores contradictorios con una atribución clara, y traspasa correctamente la reconciliación al coordinador, que cuenta con un contexto más amplio.

---

## Pregunta 2 (Escenario: Sistema de investigación multiagente)

**Situación:** Los agentes de búsqueda web y de análisis de documentos han completado sus tareas y devuelto los resultados al coordinador. ¿Cuál es el siguiente paso para crear un informe de investigación integrado?

**¿Cuál es el siguiente paso más adecuado?**

- A) Cada agente envía sus resultados directamente al agente de redacción de informes, sin pasar por el coordinador.
- B) El agente de análisis de documentos solicita los resultados de la búsqueda web y los combina internamente.
- C) El coordinador pasa ambos conjuntos de resultados al agente de síntesis para una integración unificada. **[CORRECTO]**
- D) El coordinador concatena las salidas sin procesar de ambos agentes y las devuelve como resultado final.

**Por qué C:** En una arquitectura de coordinador-subagente, el coordinador reenvía ambos conjuntos de resultados al agente de síntesis para una integración centralizada, preservando el control y garantizando una combinación de alta calidad.

---

## Pregunta 3 (Escenario: Sistema de investigación multiagente)

**Situación:** Un subagente de análisis de documentos falla con frecuencia al procesar archivos PDF: algunos tienen secciones corruptas que provocan excepciones de parseo, otros están protegidos con contraseña, y en ocasiones la librería de parseo se cuelga con archivos grandes. Actualmente, cualquier excepción termina de inmediato el subagente y devuelve un error al coordinador, que debe decidir si reintenta, omite el archivo o hace fallar toda la tarea. Esto provoca una intervención excesiva del coordinador en el manejo de errores rutinarios. ¿Qué mejora arquitectónica es más eficaz?

**¿Qué mejora es más eficaz?**

- A) Crear un agente dedicado al manejo de errores que supervise todos los fallos mediante una cola compartida y decida las acciones de recuperación, enviando comandos de reinicio directamente a los subagentes.
- B) Configurar el subagente para que siempre devuelva resultados parciales con estado de éxito, incorporando los detalles del error en los metadatos; el coordinador trata todas las respuestas como exitosas.
- C) Hacer que el coordinador valide todos los documentos antes de enviarlos al subagente, rechazando aquellos que puedan causar fallos.
- D) Implementar recuperación local en el subagente para fallos transitorios y escalar al coordinador solo los errores que no pueda resolver, incluyendo los pasos intentados y los resultados parciales. **[CORRECTO]**

**Por qué D:** Maneja los errores en el nivel más bajo capaz de resolverlos. La recuperación local reduce la carga de trabajo del coordinador, a la vez que sigue escalando los problemas realmente irrecuperables con el contexto completo y el progreso parcial.

---

## Pregunta 4 (Escenario: Sistema de investigación multiagente)

**Situación:** Después de ejecutar el sistema sobre “el impacto de la IA en las industrias creativas”, se observa que todos los subagentes se completan con éxito: el agente de búsqueda web encuentra artículos relevantes, el agente de análisis de documentos los resume correctamente, y el agente de síntesis produce un texto coherente. Sin embargo, los informes finales cubren únicamente las artes visuales y omiten por completo la música, la literatura y el cine. En los logs del coordinador se observa que descompuso el tema en tres subtareas: “IA en el arte digital”, “IA en el diseño gráfico” e “IA en la fotografía”. ¿Cuál es la causa raíz más probable?

**¿Cuál es la causa raíz más probable?**

- A) El agente de síntesis carece de instrucciones para detectar vacíos de cobertura.
- B) El agente de análisis de documentos filtra las fuentes no visuales debido a criterios de relevancia demasiado estrictos.
- C) La descomposición de tareas del coordinador es demasiado limitada y asigna a los subagentes un trabajo que no cubre todas las áreas relevantes. **[CORRECTO]**
- D) Las consultas del agente de búsqueda web son insuficientes y deberían ampliarse para cubrir más sectores.

**Por qué C:** El coordinador descompuso un tema amplio únicamente en subtareas de arte visual, omitiendo por completo la música, la literatura y el cine. Dado que los subagentes ejecutaron correctamente sus asignaciones, la descomposición limitada es la causa raíz evidente.

---

## Pregunta 5 (Escenario: Sistema de investigación multiagente)

**Situación:** El subagente de búsqueda web devuelve resultados solo para 3 de las 5 categorías de fuentes solicitadas (los sitios de la competencia y los informes del sector se obtienen correctamente, pero los archivos de noticias y los feeds de redes sociales sufren timeout). El subagente de análisis de documentos procesa con éxito todos los documentos proporcionados. El subagente de síntesis debe producir un resumen a partir de entradas previas de calidad desigual. ¿Qué estrategia de propagación de errores es más eficaz?

**¿Qué estrategia de propagación de errores es más eficaz?**

- A) Continuar la síntesis usando únicamente las fuentes exitosas y producir un resultado sin mencionar qué datos no estuvieron disponibles.
- B) El subagente de síntesis devuelve un error al coordinador, lo que provoca un retry completo o el fallo de la tarea debido a datos incompletos.
- C) El subagente de síntesis le pide al coordinador que reintente con un timeout más largo las fuentes que dieron timeout, antes de comenzar la síntesis.
- D) Estructurar el resultado de la síntesis con anotaciones de cobertura que indiquen qué conclusiones están bien respaldadas y dónde existen vacíos debido a fuentes no disponibles. **[CORRECTO]**

**Por qué D:** Las anotaciones de cobertura implementan una degradación controlada con transparencia, preservando el valor del trabajo completado y a la vez propagando la incertidumbre para permitir decisiones informadas sobre el nivel de confianza.

---

## Pregunta 6 (Escenario: Sistema de investigación multiagente)

**Situación:** El subagente de análisis de documentos encuentra un archivo PDF corrupto que no puede parsear. Al diseñar el manejo de errores del sistema, ¿cuál es la forma más eficaz de manejar este fallo?

**¿Qué enfoque es más eficaz?**

- A) Devolver un error con contexto al agente coordinador, permitiéndole decidir cómo proceder. **[CORRECTO]**
- B) Omitir en silencio el documento corrupto y continuar procesando los archivos restantes para no interrumpir el workflow.
- C) Reintentar automáticamente el parseo del documento tres veces con backoff exponencial antes de reportar un fallo.
- D) Lanzar una excepción que termine todo el workflow de investigación.

**Por qué A:** Devolver un error con contexto al coordinador es el enfoque más eficaz porque le permite tomar una decisión informada (omitir el archivo, probar un método de parseo alternativo o notificar al usuario) manteniendo a la vez visibilidad sobre el fallo.

---

## Pregunta 7 (Escenario: Sistema de investigación multiagente)

**Situación:** Los logs de producción muestran un patrón persistente: solicitudes como “analiza el informe trimestral subido” se enrutan al agente de búsqueda web el 45% de las veces en lugar de al agente de análisis de documentos. Al revisar las definiciones de las herramientas, se descubre que el agente de búsqueda web tiene una herramienta `analyze_content` descrita como “analiza contenido y extrae información clave”, mientras que el agente de análisis de documentos tiene una herramienta `analyze_document` descrita como “analiza documentos y extrae información clave”. ¿Cómo debería corregirse el problema de enrutamiento incorrecto?

**¿Cómo debería corregirse el problema de enrutamiento incorrecto?**

- A) Añadir un clasificador previo al enrutamiento que detecte si el usuario se refiere a archivos subidos o a contenido web antes de que el coordinador decida la delegación.
- B) Renombrar la herramienta de búsqueda web a `extract_web_results` y actualizar su descripción a “procesa y devuelve información obtenida de búsquedas web y URLs”. **[CORRECTO]**
- C) Añadir ejemplos few-shot al prompt del coordinador que muestren el enrutamiento correcto: “El usuario sube un informe trimestral → agente de análisis de documentos” y “El usuario pregunta sobre una página web → agente de búsqueda web”.
- D) Ampliar la descripción de la herramienta de análisis de documentos con ejemplos de uso como “Usar para PDFs, documentos de Word y hojas de cálculo subidos”, dejando la herramienta de búsqueda web sin cambios.

**Por qué B:** Renombrar la herramienta de búsqueda web a `extract_web_results` y actualizar su descripción para que haga referencia explícita a la búsqueda web y las URLs elimina directamente la causa raíz al suprimir la superposición semántica entre los nombres y descripciones de ambas herramientas. Esto hace que el propósito de cada herramienta sea inequívoco, permitiendo que el coordinador distinga de forma confiable entre análisis de documentos y búsqueda web.

---

## Pregunta 8 (Escenario: Sistema de investigación multiagente)

**Situación:** Un colega propone que el agente de análisis de documentos envíe sus resultados directamente al agente de síntesis, sin pasar por el coordinador. ¿Cuál es la principal ventaja de mantener al coordinador como el eje central de toda la comunicación entre subagentes?

**¿Cuál es la principal ventaja de mantener al coordinador como el eje central?**

- A) El coordinador puede observar todas las interacciones, manejar los errores de forma uniforme y decidir qué información debe recibir cada subagente. **[CORRECTO]**
- B) El coordinador agrupa múltiples solicitudes a los subagentes, reduciendo el total de llamadas a la API y la latencia general.
- C) Enrutar a través del coordinador habilita una lógica de retry automático que las llamadas directas entre agentes no pueden soportar.
- D) Los subagentes usan memoria aislada, y la comunicación directa requeriría una serialización compleja que solo el coordinador puede realizar.

**Por qué A:** El patrón de coordinador proporciona visibilidad centralizada sobre todas las interacciones, un manejo uniforme de errores en todo el sistema y un control granular sobre qué información recibe cada subagente; estas son las principales ventajas de una topología de comunicación en forma de estrella.

---

## Pregunta 9 (Escenario: Sistema de investigación multiagente)

**Situación:** El subagente de búsqueda web sufre un timeout mientras investiga un tema complejo. Es necesario diseñar cómo se devuelve al coordinador la información sobre este fallo. ¿Qué enfoque de propagación de errores permite mejor una recuperación inteligente?

**¿Qué enfoque de propagación de errores permite mejor una recuperación inteligente?**

- A) Devolver al coordinador un contexto de error estructurado que incluya el tipo de fallo, la consulta ejecutada, cualquier resultado parcial y posibles enfoques alternativos. **[CORRECTO]**
- B) Capturar el timeout dentro del subagente y devolver un conjunto de resultados vacío marcado como exitoso.
- C) Implementar retries automáticos con backoff exponencial dentro del subagente, devolviendo únicamente un estado genérico de “búsqueda no disponible” tras agotar los retries.
- D) Propagar la excepción de timeout directamente al manejador de nivel superior, terminando todo el workflow de investigación.

**Por qué A:** Devolver un contexto de error estructurado (que incluya el tipo de fallo, la consulta ejecutada, los resultados parciales y los enfoques alternativos) le da al coordinador todo lo necesario para tomar decisiones de recuperación inteligentes (por ejemplo, reintentar con una consulta modificada o continuar con los resultados parciales). Esto preserva el máximo contexto para una toma de decisiones informada a nivel de coordinación.

---

## Pregunta 10 (Escenario: Sistema de investigación multiagente)

**Situación:** En el diseño del sistema, se le otorgó al agente de análisis de documentos acceso a una herramienta de propósito general, `fetch_url`, para que pudiera descargar documentos por URL. Los logs de producción muestran que este agente ahora descarga con frecuencia páginas de resultados de motores de búsqueda para realizar búsquedas web improvisadas —un comportamiento que debería enrutarse a través del agente de búsqueda web—, lo que provoca resultados inconsistentes. ¿Qué corrección es más eficaz?

**¿Qué corrección es más eficaz?**

- A) Reemplazar `fetch_url` por una herramienta `load_document` que valide que las URLs apunten a formatos de documento. **[CORRECTO]**
- B) Eliminar `fetch_url` del agente de análisis de documentos y enrutar toda obtención de URLs a través del coordinador hacia el agente de búsqueda web.
- C) Implementar un filtro que bloquee las llamadas de `fetch_url` a dominios conocidos de motores de búsqueda, permitiendo el resto de las URLs.
- D) Añadir instrucciones al prompt del agente de análisis de documentos indicando que `fetch_url` solo debe usarse para descargar URLs de documentos, no para buscar.

**Por qué A:** Reemplazar una herramienta de propósito general por una herramienta específica para documentos que valide las URLs contra formatos de documento corrige la causa raíz al restringir la capacidad a nivel de interfaz. Esto sigue el principio de privilegio mínimo, haciendo que el comportamiento de búsqueda no deseado sea imposible, en lugar de simplemente desalentado.

---

## Pregunta 11 (Escenario: Sistema de investigación multiagente)

**Situación:** Mientras investigas un tema amplio, observas que el agente de búsqueda web y el agente de análisis de documentos investigan los mismos subtemas, lo que genera una duplicación considerable en sus resultados. El uso de tokens casi se duplica sin un aumento proporcional en la amplitud o la profundidad de la investigación. ¿Cuál es la forma más eficaz de abordar esto?

**¿Cuál es la forma más eficaz de abordar esto?**

- A) Dejar que ambos agentes terminen en paralelo y que luego el coordinador elimine los resultados duplicados antes de pasarlos al agente de síntesis.
- B) El coordinador divide explícitamente el espacio de investigación antes de delegar, y asigna a cada agente subtemas o tipos de fuente distintos. **[CORRECTO]**
- C) Implementar un mecanismo de estado compartido en el que los agentes registren su área de enfoque actual para que otros agentes puedan evitar duplicaciones de forma dinámica durante la ejecución.
- D) Cambiar a una ejecución secuencial en la que el análisis de documentos se ejecute solo después de que finalice la búsqueda web, usando los resultados de la búsqueda web como contexto para evitar duplicaciones.

**Por qué B:** Que el coordinador divida explícitamente el espacio de investigación antes de delegar es lo más eficaz porque ataca la causa raíz —límites de tarea poco claros— antes de que empiece cualquier trabajo. Esto preserva el paralelismo y, a la vez, evita el esfuerzo duplicado y el desperdicio de tokens.

---

## Pregunta 12 (Escenario: Sistema de investigación multiagente)

**Situación:** Durante la investigación, el subagente de búsqueda web consulta tres categorías de fuentes con resultados distintos: las bases de datos académicas devuelven 15 artículos relevantes, los informes de la industria devuelven “0 resultados” y las bases de datos de patentes devuelven “Connection timeout”. Al diseñar la propagación de errores hacia el coordinador, ¿qué enfoque permite tomar las mejores decisiones de recuperación?

**¿Qué enfoque permite tomar las mejores decisiones de recuperación?**

- A) Agregar los resultados en una única métrica de porcentaje de éxito (por ejemplo, “67% de cobertura de fuentes”) con logs detallados disponibles a pedido.
- B) Reportar tanto el “Connection timeout” como los “0 resultados” como fallos que requieren intervención del coordinador.
- C) Reintentar internamente los fallos transitorios y reportar solo los errores persistentes.
- D) Distinguir los fallos de acceso (timeout), que requieren una decisión de retry, de los resultados vacíos válidos (“0 resultados”), que representan consultas exitosas. **[CORRECTO]**

**Por qué D:** Un timeout (fallo de acceso) y “0 resultados” (resultado vacío válido) son resultados semánticamente distintos que requieren respuestas diferentes. Distinguirlos le permite al coordinador reintentar la base de datos de patentes y, a la vez, aceptar los “0 resultados” de los informes de la industria como un hallazgo válido e informativo.

---

## Pregunta 13 (Escenario: Sistema de investigación multiagente)

**Situación:** El monitoreo en producción muestra una calidad de síntesis inconsistente. Cuando los resultados agregados suman cerca de 75K tokens, el agente de síntesis cita de forma confiable la información de los primeros 15K tokens (titulares y fragmentos de la búsqueda web) y de los últimos 10K tokens (conclusiones del análisis de documentos), pero suele pasar por alto hallazgos críticos en los 50K tokens intermedios, incluso cuando responden directamente la pregunta de investigación. ¿Cómo deberías reestructurar la entrada agregada?

**¿Cómo deberías reestructurar la entrada agregada?**

- A) Resumir todos los resultados de los subagentes a menos de 20K tokens antes de la agregación, para mantener el contenido dentro del rango de procesamiento confiable del modelo.
- B) Transmitir los resultados de los subagentes al agente de síntesis de forma incremental, procesando primero por completo los resultados de la búsqueda web y luego agregando los resultados del análisis de documentos.
- C) Colocar un resumen de hallazgos clave al inicio de la entrada agregada y organizar los resultados detallados con encabezados de sección explícitos para facilitar la navegación. **[CORRECTO]**
- D) Implementar una rotación que alterne cuál resultado de subagente aparece primero entre tareas de investigación, para garantizar que ambas fuentes reciban la misma posición prioritaria a lo largo del tiempo.

**Por qué C:** Colocar un resumen de hallazgos clave al inicio aprovecha los efectos de primacía para que la información crítica quede en la posición que se procesa de forma más confiable. Agregar encabezados de sección explícitos a lo largo del texto ayuda al modelo a navegar y prestar atención al contenido intermedio, lo que mitiga directamente el fenómeno de “perdido en el medio”.

---

## Pregunta 14 (Escenario: Sistema de investigación multiagente)

**Situación:** En pruebas, la salida combinada del agente de búsqueda web (85K tokens, incluido el contenido de las páginas) y del agente de análisis de documentos (70K tokens, incluidas las cadenas de razonamiento) suma 155K tokens, pero el agente de síntesis rinde mejor con entradas de menos de 50K tokens. ¿Cuál es la solución más eficaz?

**¿Cuál es la solución más eficaz?**

- A) Modificar los agentes previos para que devuelvan datos estructurados (hechos clave, citas, scores de relevancia) en lugar de contenido y razonamiento extensos. **[CORRECTO]**
- B) Agregar un agente intermedio de resumen que condense los hallazgos antes de pasarlos a la síntesis.
- C) Hacer que el agente de síntesis procese los hallazgos en batches secuenciales, manteniendo el estado entre llamadas.
- D) Almacenar los hallazgos en una base de datos vectorial y darle al agente de síntesis herramientas de búsqueda para consultarla durante su trabajo.

**Por qué A:** Modificar los agentes previos para que devuelvan datos estructurados ataca la causa raíz al reducir el volumen de tokens desde el origen, preservando a la vez la información esencial. Evita pasar contenido extenso de las páginas y trazas de razonamiento que inflan los tokens sin mejorar el paso de síntesis.

---

## Pregunta 15 (Escenario: Sistema de investigación multiagente)

**Situación:** En pruebas, observas que el agente de síntesis a menudo necesita verificar afirmaciones específicas mientras combina resultados. Actualmente, cuando se necesita verificación, el agente de síntesis devuelve el control al coordinador, que llama al agente de búsqueda web y luego vuelve a invocar la síntesis con los resultados. Esto agrega de 2 a 3 loops adicionales por tarea y aumenta la latencia en un 40%. Tu evaluación muestra que el 85% de estas verificaciones son comprobaciones de hechos simples (fechas, nombres, estadísticas) y el 15% requiere una investigación más profunda. ¿Qué enfoque reduce de forma más eficaz la sobrecarga sin comprometer la confiabilidad del sistema?

**¿Qué enfoque es más eficaz?**

- A) Darle al agente de síntesis acceso a todas las herramientas de búsqueda web para que pueda gestionar directamente cualquier necesidad de verificación sin loops con el coordinador.
- B) Hacer que el agente de síntesis acumule todas las necesidades de verificación y las devuelva como un batch al coordinador al final, que luego las envía todas juntas al agente de búsqueda web.
- C) Hacer que el agente de búsqueda web guarde en caché de forma proactiva contexto adicional sobre cada fuente durante la investigación inicial, anticipando que la síntesis necesitará verificación.
- D) Darle al agente de síntesis una herramienta `verify_fact` de alcance limitado para comprobaciones simples, y enrutar las verificaciones complejas a través del coordinador hacia el agente de búsqueda web. **[CORRECTO]**

**Por qué D:** Una herramienta de verificación de hechos de alcance limitado le permite al agente de síntesis gestionar directamente el 85% de las comprobaciones simples, eliminando la mayoría de los loops, mientras preserva la vía de delegación al coordinador para el 15% de verificaciones complejas. Esto aplica el principio de privilegio mínimo y, a la vez, reduce significativamente la latencia.

---

## Escenario: Claude Code en integración continua

---

## Pregunta 16 (Escenario: Claude Code en integración continua)

**Situación:** El pipeline de CI ejecuta la CLI de Claude Code (en modo `--print`) usando CLAUDE.md para dar contexto del proyecto en la revisión de código, y en general los desarrolladores consideran que las revisiones son sustanciales. Sin embargo, reportan que integrar los hallazgos al workflow es difícil: Claude produce párrafos narrativos que hay que copiar manualmente en los comentarios del PR. El equipo quiere publicar automáticamente cada hallazgo como un comentario en línea independiente en el PR, en el lugar correspondiente del código, lo que requiere datos estructurados con ruta del archivo, número de línea, nivel de severidad y solución sugerida. ¿Qué enfoque es más eficaz?

**¿Qué enfoque es más eficaz?**

- A) Agregar una sección “Formato de salida para revisión” a CLAUDE.md con ejemplos de hallazgos estructurados para que Claude aprenda el formato esperado a partir del contexto del proyecto.
- B) Usar los flags de la CLI `--output-format json` y `--json-schema` para exigir hallazgos estructurados, y luego parsear la salida para publicar comentarios en línea mediante la API de GitHub. **[CORRECTO]**
- C) Incluir instrucciones de formato explícitas en el prompt de revisión que exijan que cada hallazgo siga una plantilla parseable como `[FILE:ruta] [LINE:n] [SEVERITY:nivel] ...`.
- D) Mantener el formato narrativo de revisión, pero agregar un paso de resumen que use Claude para generar un resumen estructurado en JSON de los hallazgos.

**Por qué B:** Usar `--output-format json` junto con `--json-schema` exige una salida estructurada a nivel de la CLI, lo que garantiza un JSON bien formado con los campos requeridos (ruta del archivo, número de línea, severidad, solución sugerida) que se puede parsear de forma confiable y publicar como comentarios en línea del PR mediante la API de GitHub. Esto aprovecha las capacidades integradas de la CLI diseñadas específicamente para la salida estructurada.

---

## Pregunta 17 (Escenario: Claude Code en integración continua)

**Situación:** Tu equipo usa Claude Code para generar sugerencias de código, pero notas un patrón: los problemas no evidentes —optimizaciones de rendimiento que rompen casos extremos, limpiezas que cambian el comportamiento de forma inesperada— solo se detectan cuando otro miembro del equipo revisa el PR. El razonamiento de Claude durante la generación muestra que consideró estos casos, pero concluyó que su enfoque era correcto. ¿Qué enfoque aborda directamente la causa raíz de esta limitación de autorrevisión?

**¿Qué enfoque aborda directamente la causa raíz?**

- A) Ejecutar una segunda instancia independiente de Claude Code para revisar los cambios sin acceso al razonamiento del agente generador. **[CORRECTO]**
- B) Habilitar el razonamiento extendido en la etapa de generación para permitir una deliberación más exhaustiva antes de producir sugerencias.
- C) Agregar instrucciones explícitas de autorrevisión al prompt de generación pidiéndole a Claude que critique sus propias sugerencias antes de finalizar la salida.
- D) Incluir archivos de test completos y documentación en el contexto del prompt para que Claude comprenda mejor el comportamiento esperado durante la generación.

**Por qué A:** Una segunda instancia independiente de Claude Code sin acceso al razonamiento del agente generador aborda directamente la causa raíz al evitar el sesgo de confirmación. Esta perspectiva de “ojos frescos” refleja la revisión entre pares humana, en la que otro revisor detecta problemas que el autor original racionalizó.

---

## Pregunta 18 (Escenario: Claude Code en integración continua)

**Situación:** Tu componente de revisión de código es iterativo: Claude analiza el archivo modificado y luego puede solicitar archivos relacionados (imports, clases base, tests) mediante llamadas a herramientas para comprender el contexto antes de dar el feedback final. Tu aplicación define una herramienta que le permite a Claude solicitar el contenido de archivos; Claude llama a la herramienta, obtiene los resultados y continúa el análisis. Estás evaluando el procesamiento batch para reducir el costo de la API. ¿Cuál es la principal limitación técnica al considerar el procesamiento batch para este workflow?

**¿Cuál es la principal limitación técnica?**

- A) El procesamiento batch no incluye identificadores de correlación para vincular las salidas con las solicitudes de entrada correspondientes.
- B) El modelo asíncrono no puede ejecutar herramientas a mitad de una solicitud ni devolver resultados para que Claude continúe el análisis. **[CORRECTO]**
- C) La Batch API no admite definiciones de herramientas en los parámetros de la solicitud.
- D) La latencia del procesamiento batch, de hasta 24 horas, es demasiado lenta para el feedback de pull requests, aunque el workflow funcionaría de otro modo.

**Por qué B:** Un modelo asíncrono fire-and-forget de la Batch API no tiene ningún mecanismo para interceptar una llamada a herramienta durante una solicitud, ejecutar la herramienta y devolver los resultados para que Claude continúe el análisis. Esto es fundamentalmente incompatible con los workflows iterativos de uso de herramientas, que requieren múltiples rondas de solicitud y respuesta de herramientas dentro de una misma interacción lógica.

---

## Pregunta 19 (Escenario: Claude Code en integración continua)

**Situación:** Tu sistema de CI/CD ejecuta tres análisis basados en Claude: (1) verificaciones de estilo rápidas en cada PR que bloquean el merge hasta que finalizan, (2) auditorías de seguridad integrales semanales de todo el codebase, y (3) generación nocturna de casos de test para los módulos modificados recientemente. La Message Batches API ofrece un ahorro del 50%, pero el procesamiento puede tardar hasta 24 horas. Quieres optimizar el costo de la API manteniendo una experiencia de desarrollo aceptable. ¿Qué combinación asigna correctamente cada tarea a un enfoque de API?

**¿Qué combinación es correcta?**

- A) Usar la Message Batches API para las tres tareas y maximizar el ahorro del 50%, configurando el pipeline para hacer polling de la finalización de los batches.
- B) Usar llamadas síncronas para las verificaciones de estilo del PR; usar la Message Batches API para las auditorías de seguridad semanales y la generación nocturna de tests. **[CORRECTO]**
- C) Usar llamadas síncronas para las tres tareas para mantener tiempos de respuesta consistentes, apoyándose en el prompt caching para reducir costos en todas las cargas de trabajo.
- D) Usar llamadas síncronas para las verificaciones de estilo del PR y la generación nocturna de tests; usar la Message Batches API solo para las auditorías de seguridad semanales.

**Por qué B:** Las verificaciones de estilo del PR bloquean a los desarrolladores y requieren respuestas inmediatas mediante llamadas síncronas, mientras que las auditorías de seguridad semanales y la generación nocturna de tests son tareas programadas con plazos flexibles que pueden tolerar una ventana batch de hasta 24 horas, capturando así el ahorro del 50% en ambos casos.

---

## Pregunta 20 (Escenario: Claude Code en integración continua)

**Situación:** Tus revisiones automatizadas detectan problemas reales, pero los desarrolladores reportan que el feedback no es accionable. Los hallazgos incluyen frases como “lógica de enrutamiento de tickets compleja” o “posible puntero nulo” sin especificar exactamente qué cambiar. Cuando agregas instrucciones detalladas como “incluir siempre sugerencias concretas de corrección”, el modelo sigue produciendo salidas inconsistentes: a veces detalladas, a veces vagas. ¿Qué técnica de prompting produce de forma más confiable un feedback consistentemente accionable?

**¿Qué técnica de prompting es la más confiable?**

- A) Refinar aún más las instrucciones con requisitos más explícitos para cada parte del formato de feedback (ubicación, problema, severidad, solución propuesta).
- B) Ampliar la ventana de contexto para incluir más del codebase circundante, de modo que el modelo tenga suficiente información para proponer soluciones concretas.
- C) Implementar un enfoque de dos pasadas en el que un prompt identifica los problemas y un segundo genera las soluciones, permitiendo la especialización.
- D) Agregar de 3 a 4 ejemplos few-shot que muestren el formato exacto requerido: problema identificado, ubicación en el código, sugerencia concreta de corrección. **[CORRECTO]**

**Por qué D:** Los ejemplos few-shot son la técnica más eficaz para lograr un formato de salida consistente cuando las instrucciones por sí solas producen resultados variables. Proporcionar de 3 a 4 ejemplos que muestren la estructura deseada exacta (problema, ubicación, corrección concreta) le da al modelo un patrón concreto para seguir, lo cual es más confiable que instrucciones abstractas.

---

## Pregunta 21 (Escenario: Claude Code en integración continua)

**Situación:** Tu pipeline de CI incluye dos modos de revisión de código basados en Claude: un hook previo al merge commit que bloquea el merge del PR hasta que termina, y un “análisis profundo” que se ejecuta durante la noche, hace polling de la finalización del batch y publica sugerencias detalladas en el PR. Quieres reducir el costo de la API usando la Message Batches API, que ofrece un ahorro del 50% pero requiere polling y puede tardar hasta 24 horas. ¿Qué modo debería usar procesamiento batch?

**¿Qué modo debería usar procesamiento batch?**

- A) Solo el hook previo al merge commit.
- B) Solo el análisis profundo. **[CORRECTO]**
- C) Ambos modos.
- D) Ninguno de los dos modos.

**Por qué B:** El análisis profundo es un candidato ideal para el procesamiento batch porque ya se ejecuta durante la noche, tolera el retraso y usa un modelo de polling antes de publicar resultados, lo que coincide con la arquitectura asíncrona y basada en polling de la Message Batches API, capturando además un ahorro del 50%.

---

## Pregunta 22 (Escenario: Claude Code en integración continua)

**Situación:** Tu revisión automatizada analiza comentarios y docstrings. El prompt actual le indica a Claude que “verifique que los comentarios sean precisos y estén actualizados”. Los hallazgos suelen marcar patrones aceptables (marcadores TODO, descripciones simples) mientras pasan por alto comentarios que describen un comportamiento que el código ya no implementa. ¿Qué cambio aborda la causa raíz de este análisis inconsistente?

**¿Qué cambio aborda la causa raíz?**

- A) Incluir datos de `git blame` para que Claude pueda identificar comentarios anteriores a cambios recientes en el código.
- B) Agregar ejemplos few-shot de comentarios engañosos para ayudar al modelo a reconocer patrones similares en el codebase.
- C) Filtrar los patrones de comentarios TODO, FIXME y descriptivos antes del análisis para reducir el ruido.
- D) Especificar criterios explícitos: marcar un comentario solo cuando el comportamiento que afirma contradice el comportamiento real del código. **[CORRECTO]**

**Por qué D:** Los criterios explícitos —marcar un comentario solo cuando el comportamiento que afirma contradice el comportamiento real del código— abordan directamente la causa raíz al reemplazar una instrucción vaga por una definición precisa de qué constituye un problema. Esto reduce los falsos positivos en patrones aceptables y las omisiones de comentarios verdaderamente engañosos.

---

## Pregunta 23 (Escenario: Claude Code en integración continua)

**Situación:** Tu sistema automatizado de revisión de código muestra calificaciones de severidad inconsistentes: problemas similares, como riesgos de puntero nulo, se califican como “críticos” en algunos PR pero solo como “medios” en otros. Las encuestas a desarrolladores muestran una desconfianza creciente: muchos empiezan a descartar los hallazgos sin leerlos porque “la mitad están mal”. Las categorías con alta tasa de falsos positivos erosionan la confianza en las categorías precisas. ¿Qué enfoque restablece mejor la confianza de los desarrolladores?

**¿Qué enfoque restablece mejor la confianza de los desarrolladores?**

- A) Deshabilitar temporalmente las categorías con alta tasa de falsos positivos (estilo, nomenclatura, documentación) y mantener solo las categorías de alta precisión mientras se mejoran los prompts. **[CORRECTO]**
- B) Mantener todas las categorías habilitadas, pero mostrar scores de confianza en cada hallazgo para que los desarrolladores decidan qué investigar.
- C) Mantener todas las categorías habilitadas y agregar ejemplos few-shot para mejorar la precisión de cada categoría en las próximas semanas.
- D) Aplicar una reducción uniforme de la exigencia en todas las categorías para bajar la tasa general de falsos positivos.

**Por qué A:** Deshabilitar temporalmente las categorías con alta tasa de falsos positivos detiene de inmediato la erosión de la confianza al eliminar los hallazgos ruidosos que hacen que los desarrolladores descarten todo, mientras preserva el valor de las categorías de alta precisión, como seguridad y corrección. Además, genera espacio para mejorar los prompts de las categorías problemáticas antes de volver a habilitarlas.

---

## Pregunta 24 (Escenario: Claude Code en integración continua)

**Situación:** Tu revisión automatizada genera sugerencias de casos de test para cada PR. Al revisar un PR que agrega seguimiento de finalización de cursos, Claude sugiere 10 casos de test, pero el feedback de los desarrolladores muestra que 6 duplican escenarios ya cubiertos por la suite de tests existente. ¿Qué cambio reduce con mayor eficacia las sugerencias duplicadas?

**¿Qué cambio es más eficaz?**

- A) Incluir el archivo de tests existente en el contexto para que Claude pueda determinar qué escenarios ya están cubiertos. **[CORRECTO]**
- B) Reducir la cantidad de sugerencias solicitadas de 10 a 5, asumiendo que Claude prioriza primero los casos más valiosos.
- C) Agregar instrucciones que indiquen a Claude enfocarse exclusivamente en casos límite y condiciones de error en lugar de en los caminos exitosos.
- D) Implementar un posprocesamiento que filtre las sugerencias cuyas descripciones coincidan con nombres de tests existentes mediante superposición de palabras clave.

**Por qué A:** Incluir el archivo de tests existente resuelve la causa raíz de la duplicación: Claude solo puede evitar sugerir escenarios ya cubiertos si sabe qué tests ya existen. Esto le da a Claude la información necesaria para proponer tests genuinamente nuevos y valiosos.

---

## Pregunta 25 (Escenario: Claude Code en integración continua)

**Situación:** Después de que una revisión automatizada inicial identifica 12 hallazgos, un desarrollador hace push de nuevos commits para resolver los problemas. Al volver a ejecutar la revisión se producen 8 hallazgos, pero los desarrolladores reportan que 5 duplican comentarios anteriores sobre código que ya se corrigió en los nuevos commits. ¿Cuál es la forma más eficaz de eliminar este feedback redundante sin perder exhaustividad?

**¿Cuál es la forma más eficaz de eliminar el feedback redundante?**

- A) Ejecutar la revisión solo cuando se crea el PR y en su estado final previo al merge, omitiendo los commits intermedios.
- B) Agregar un filtro de posprocesamiento que elimine los hallazgos que coincidan con los anteriores por ruta de archivo y descripción del problema antes de publicar los comentarios.
- C) Restringir el alcance de la revisión a los archivos modificados en el último push, excluyendo los archivos de commits anteriores.
- D) Incluir los hallazgos de revisiones anteriores en el contexto e indicarle a Claude que reporte solo problemas nuevos o aún sin resolver. **[CORRECTO]**

**Por qué D:** Incluir los hallazgos de revisiones anteriores en el contexto permite que Claude distinga los problemas nuevos de los que ya se resolvieron en los commits recientes. Esto preserva la exhaustividad de la revisión mientras usa el razonamiento de Claude para evitar feedback redundante sobre código ya corregido.

---

## Pregunta 26 (Escenario: Claude Code en integración continua)

**Situación:** El script de tu pipeline ejecuta `claude "Analyze this pull request for security issues"`, pero el job se queda colgado indefinidamente. Los logs muestran que Claude Code está esperando una entrada interactiva. ¿Cuál es el enfoque correcto para ejecutar Claude Code en un pipeline automatizado?

**¿Cuál es el enfoque correcto?**

- A) Agregar un flag `--batch`: `claude --batch "Analyze this pull request for security issues"`.
- B) Agregar el flag `-p`: `claude -p "Analyze this pull request for security issues"`. **[CORRECTO]**
- C) Redirigir stdin desde `/dev/null`: `claude "Analyze this pull request for security issues" < /dev/null`.
- D) Configurar la variable de entorno `CLAUDE_HEADLESS=true` antes de ejecutar el comando.

**Por qué B:** El flag `-p` (o `--print`) es la forma documentada de ejecutar Claude Code de manera no interactiva. Procesa el prompt, imprime el resultado en stdout y termina sin esperar entrada del usuario, lo cual es ideal para pipelines de CI/CD.

---

## Pregunta 27 (Escenario: Claude Code en integración continua)

**Situación:** Un PR modifica 14 archivos en un módulo de seguimiento de inventario. Una revisión de una sola pasada que analiza todos los archivos juntos produce resultados inconsistentes: feedback detallado en algunos archivos pero comentarios superficiales en otros, bugs evidentes que se pasan por alto y feedback contradictorio (un patrón se marca en un archivo, pero el mismo código se aprueba en otro archivo del mismo PR). ¿Cómo deberías reestructurar la revisión?

**¿Cómo deberías reestructurar la revisión?**

- A) Ejecutar tres pasadas de revisión completas e independientes sobre todo el PR, y marcar solo los problemas que aparecen en al menos dos de las tres ejecuciones.
- B) Dividir en pasadas enfocadas: revisar cada archivo individualmente para detectar problemas locales y luego ejecutar una pasada separada orientada a la integración para examinar los flujos de datos entre archivos. **[CORRECTO]**
- C) Exigir a los desarrolladores que dividan los PR grandes en envíos más pequeños de 3 a 4 archivos antes de ejecutar la revisión automatizada.
- D) Cambiar a un modelo más grande con una ventana de contexto mayor para que pueda prestar suficiente atención a los 14 archivos en una sola pasada.

**Por qué B:** Las pasadas enfocadas por archivo abordan la causa raíz —la dilución de la atención— al garantizar una profundidad consistente y una detección confiable de problemas locales. Una pasada separada orientada a la integración cubre luego los aspectos entre archivos, como las interacciones de dependencias y flujo de datos.

---

## Pregunta 28 (Escenario: Claude Code en integración continua)

**Situación:** Tu revisión automatizada de código genera un promedio de 15 hallazgos por PR, y los desarrolladores reportan una tasa de falsos positivos del 40%. El cuello de botella es el tiempo de investigación: los desarrolladores deben abrir cada hallazgo para leer el razonamiento de Claude antes de decidir si lo corrigen o lo descartan. Tu CLAUDE.md ya contiene reglas exhaustivas sobre patrones aceptables, y los stakeholders rechazaron cualquier enfoque que filtre hallazgos antes de que los desarrolladores los vean. ¿Qué cambio aborda mejor el tiempo de investigación?

**¿Qué cambio aborda mejor el tiempo de investigación?**

- A) Exigir que Claude incluya su razonamiento y una estimación de confianza directamente en cada hallazgo. **[CORRECTO]**
- B) Agregar un posprocesador que analice los patrones de los hallazgos y suprima automáticamente aquellos que coincidan con firmas históricas de falsos positivos.
- C) Categorizar los hallazgos como “problemas bloqueantes” frente a “sugerencias”, con distintos requisitos de revisión según el nivel.
- D) Configurar Claude para que muestre solo los hallazgos de alta confianza, filtrando las señales inciertas antes de que los desarrolladores las vean.

**Por qué A:** Incluir el razonamiento y la confianza directamente en cada hallazgo reduce el tiempo de investigación porque permite a los desarrolladores priorizar rápidamente sin abrir cada hallazgo. Esto cumple con la restricción de “no filtrar” porque todos los hallazgos siguen siendo visibles, a la vez que acelera la toma de decisiones de los desarrolladores.

---

## Pregunta 29 (Escenario: Claude Code en integración continua)

**Situación:** El análisis de tu revisión automatizada de código muestra grandes diferencias en las tasas de falsos positivos según la categoría del hallazgo: los hallazgos de seguridad/corrección tienen un 8% de falsos positivos, los de rendimiento un 18%, los de estilo/nomenclatura un 52% y los de documentación un 48%. Las encuestas a desarrolladores muestran una desconfianza creciente: muchos empiezan a descartar los hallazgos sin leerlos porque “la mitad están mal”. Las categorías con alta tasa de falsos positivos erosionan la confianza en las categorías precisas. ¿Qué enfoque restablece mejor la confianza de los desarrolladores?

**¿Qué enfoque restablece mejor la confianza de los desarrolladores?**

- A) Deshabilitar temporalmente las categorías con alta tasa de falsos positivos (estilo, nomenclatura, documentación) y mantener solo las categorías de alta precisión mientras se mejoran los prompts. **[CORRECTO]**
- B) Mantener todas las categorías habilitadas, pero mostrar scores de confianza en cada hallazgo para que los desarrolladores decidan qué investigar.
- C) Mantener todas las categorías habilitadas y agregar ejemplos few-shot para mejorar la precisión de cada categoría en las próximas semanas.
- D) Aplicar una reducción uniforme de la exigencia en todas las categorías para bajar la tasa general de falsos positivos.

**Por qué A:** Deshabilitar temporalmente las categorías con alta tasa de falsos positivos detiene de inmediato la erosión de la confianza al eliminar los hallazgos ruidosos que hacen que los desarrolladores descarten todo, mientras preserva el valor de las categorías de alta precisión, como seguridad y corrección. Además, genera espacio para mejorar los prompts de las categorías problemáticas antes de volver a habilitarlas.

---

## Pregunta 30 (Escenario: Claude Code en integración continua)

**Situación:** Tu equipo quiere reducir los costos de API para el análisis automatizado. Actualmente, las llamadas síncronas a Claude cubren dos workflows: (1) una verificación bloqueante previa al merge que debe completarse antes de que los desarrolladores puedan hacer merge, y (2) un informe de deuda técnica generado durante la noche para revisarlo a la mañana siguiente. Tu manager propone migrar ambos a la Message Batches API para ahorrar un 50%. ¿Cómo deberías evaluar esta propuesta?

**¿Cómo deberías evaluar esta propuesta?**

- A) Migrar ambos al procesamiento batch, con fallback a llamadas síncronas si los batches tardan demasiado.
- B) Migrar ambos workflows al procesamiento batch con polling de estado para verificar la finalización.
- C) Usar el procesamiento batch solo para los informes de deuda técnica; mantener las llamadas síncronas para las verificaciones previas al merge. **[CORRECTO]**
- D) Mantener llamadas síncronas para ambos workflows para evitar problemas con el orden de los resultados del batch.

**Por qué C:** El procesamiento de la Message Batches API puede tardar hasta 24 horas sin un SLA de latencia, lo cual es aceptable para los informes de deuda técnica nocturnos, pero inaceptable para las verificaciones bloqueantes previas al merge, donde los desarrolladores esperan. Esto asigna a cada workflow la API adecuada según sus requisitos de latencia.

---

## Escenario: Generación de código con Claude Code

---

## Pregunta 31 (Escenario: Generación de código con Claude Code)

**Situación:** Le pediste a Claude Code que implementara una función que transforma las respuestas de la API a un formato interno normalizado. Después de dos iteraciones, la estructura de salida todavía no coincide con lo esperado: algunos campos están anidados de forma distinta y los timestamps tienen un formato incorrecto. Describiste los requisitos en prosa, pero Claude los interpreta de manera diferente cada vez.

**¿Qué enfoque es más eficaz para la siguiente iteración?**

- A) Escribir un esquema JSON que describa la estructura de salida esperada y validar contra él la salida de Claude después de cada iteración.
- B) Proporcionar 2 o 3 ejemplos concretos de entrada-salida que muestren la transformación esperada para respuestas representativas de la API. **[CORRECTO]**
- C) Reescribir los requisitos con mayor precisión técnica, especificando los mapeos exactos de campos, las reglas de anidamiento y las cadenas de formato de los timestamps.
- D) Pedirle a Claude que explique su comprensión actual de los requisitos para identificar en qué punto divergen las interpretaciones.

**Por qué B:** Los ejemplos concretos de entrada-salida eliminan la ambigüedad inherente a las descripciones en prosa, al mostrarle a Claude los resultados exactos de la transformación esperada. Esto ataca directamente la causa raíz —la mala interpretación de los requisitos textuales— al proporcionar patrones inequívocos para el anidamiento de campos y el formato de los timestamps.

---

## Pregunta 32 (Escenario: Generación de código con Claude Code)

**Situación:** Necesitas agregar Slack como un nuevo canal de notificaciones. El codebase existente tiene patrones claros y establecidos para los canales de email, SMS y push. Sin embargo, la API de Slack ofrece enfoques de integración fundamentalmente distintos: webhooks entrantes (simples, unidireccionales), tokens de bot (permiten confirmación de entrega y control programático) o Slack Apps (eventos bidireccionales, requiere aprobación del workspace). Tu tarea dice “agregar soporte para Slack” sin especificar el método de integración ni exigir funciones avanzadas como el seguimiento de entrega.

**¿Cómo deberías abordar esta tarea?**

- A) Empezar en modo de ejecución directa usando webhooks entrantes para igualar el patrón de notificación unidireccional existente.
- B) Cambiar a modo de planificación para explorar las opciones de integración y sus implicaciones arquitectónicas, y luego presentar una recomendación antes de implementar. **[CORRECTO]**
- C) Empezar en modo de ejecución directa creando el andamiaje de una clase de canal de Slack usando los patrones existentes, postergando la decisión sobre el método de integración.
- D) Empezar en modo de ejecución directa usando un enfoque con token de bot para asegurar que la confirmación de entrega sea posible.

**Por qué B:** La integración con Slack tiene múltiples enfoques válidos con implicaciones arquitectónicas significativamente distintas, y los requisitos son ambiguos. El modo de planificación te permite evaluar los tradeoffs entre webhooks, tokens de bot y Slack Apps, y acordar un enfoque antes de implementar.

---

## Pregunta 33 (Escenario: Generación de código con Claude Code)

**Situación:** Tu archivo CLAUDE.md creció hasta superar las 400 líneas, con estándares de codificación, convenciones de testing, un checklist detallado de revisión de PRs, instrucciones de deploy y procedimientos de migración de base de datos. Quieres que Claude siga siempre los estándares de codificación y las convenciones de testing, pero que aplique la guía de revisión de PRs, deploy y migraciones solo cuando esté realizando esas tareas.

**¿Qué enfoque de reestructuración es más eficaz?**

- A) Mover toda la guía a archivos de Skills separados, organizados por tipo de workflow, dejando en CLAUDE.md solo una breve descripción del proyecto.
- B) Mantener todo en CLAUDE.md pero usar la sintaxis `@import` para organizarlo en archivos separados mantenidos por categoría.
- C) Dividir CLAUDE.md en archivos bajo `.claude/rules/` con patrones glob ligados a rutas, para que cada regla se cargue solo para los tipos de archivo correspondientes.
- D) Mantener los estándares universales en CLAUDE.md y crear Skills para la guía específica de cada workflow (revisión de PRs, deploy, migraciones) con palabras clave de activación. **[CORRECTO]**

**Por qué D:** El contenido de CLAUDE.md se carga en cada sesión, lo que garantiza que los estándares de codificación y las convenciones de testing siempre se apliquen, mientras que las Skills se invocan bajo demanda cuando Claude detecta las palabras clave de activación, lo cual es ideal para la guía específica de cada workflow, como la revisión de PRs, el deploy y las migraciones.

---

## Pregunta 34 (Escenario: Generación de código con Claude Code)

**Situación:** Te encargaron reestructurar la aplicación monolítica de tu equipo en microservicios. Esto implica cambios en decenas de archivos y requiere decisiones sobre los límites de los servicios y las dependencias entre módulos.

**¿Qué enfoque deberías elegir?**

- A) Cambiar a modo de planificación para explorar el codebase, entender las dependencias y diseñar el enfoque de implementación antes de hacer cambios. **[CORRECTO]**
- B) Empezar en modo de ejecución directa y cambiar a planificación solo si aparece complejidad inesperada durante la implementación.
- C) Empezar en modo de ejecución directa y hacer cambios incrementales, dejando que la implementación revele los límites naturales de los servicios.
- D) Usar ejecución directa con instrucciones detalladas de antemano que especifiquen la estructura de cada servicio.

**Por qué A:** El modo de planificación es la estrategia correcta para una reestructuración arquitectónica compleja como dividir un monolito: permite una exploración segura y decisiones informadas sobre los límites antes de comprometerse con cambios potencialmente costosos en muchos archivos.

---

## Pregunta 35 (Escenario: Generación de código con Claude Code)

**Situación:** Tu equipo creó una Skill `/analyze-codebase` que realiza un análisis profundo del código: escaneo de dependencias, conteo de cobertura de tests y métricas de calidad de código. Después de ejecutar el comando, los miembros del equipo reportan que Claude responde con más lentitud en la sesión y pierde el contexto de la tarea original.

**¿Cómo lo solucionas de manera más eficaz sin perder las capacidades completas de análisis?**

- A) Agregar `context: fork` en el frontmatter de la Skill para ejecutar el análisis en un contexto de subagente aislado. **[CORRECTO]**
- B) Agregar `model: haiku` en el frontmatter para usar un modelo más rápido y económico para el análisis.
- C) Dividir la Skill en tres Skills más pequeñas, cada una produciendo menos salida.
- D) Agregar instrucciones a la Skill para comprimir todos los resultados en un resumen breve antes de mostrarlos.

**Por qué A:** `context: fork` ejecuta el análisis en un contexto de subagente aislado, de modo que la salida extensa no contamina la ventana de contexto de la sesión principal y Claude no pierde de vista la tarea original. Esto preserva la capacidad completa de análisis y, a la vez, mantiene ágil la sesión principal.

---

## Pregunta 36 (Escenario: Generación de código con Claude Code)

**Situación:** Tu equipo usa una Skill `/commit` en `.claude/skills/commit/SKILL.md`. Un desarrollador quiere personalizarla para su workflow personal (un formato distinto de mensaje de commit, verificaciones adicionales) sin afectar a sus compañeros de equipo.

**¿Qué recomiendas?**

- A) Crear una versión personal bajo `~/.claude/skills/` con un nombre distinto, por ejemplo, `/my-commit`.
- B) Agregar lógica condicional basada en el nombre de usuario en el frontmatter de la Skill del proyecto.
- C) Crear una versión personal en `~/.claude/skills/commit/SKILL.md` con el mismo nombre. **[CORRECTO]**
- D) Configurar `override: true` en el frontmatter de la Skill personal para priorizarla sobre la versión del proyecto.

**Por qué C:** La resolución de Skills depende de la ubicación: el nivel empresa tiene prioridad sobre el personal, y el personal sobre el de proyecto. Por eso una Skill personal en `~/.claude/skills/commit/SKILL.md` opaca la `.claude/skills/commit/SKILL.md` del equipo solo para ese desarrollador: nada cambia en el repositorio, así que los compañeros siguen ejecutando la versión del proyecto y `/commit` se comporta igual para todos los demás. A funciona mecánicamente, pero es la recomendación más débil: el `/commit` del proyecto sigue activo junto a `/my-commit`, y dos Skills con campos `description` casi idénticos vuelven impredecible la selección automática de Skills por parte de Claude, además de romper la memoria muscular y la documentación del equipo que indica ejecutar `/commit`. B falla porque el frontmatter de una Skill no ofrece lógica condicional ni acceso al nombre de usuario, y además implicaría editar el archivo compartido del proyecto, algo que el escenario descarta. D falla porque el campo `override` no existe: la prioridad proviene de la ubicación, no de una declaración.

---

## Pregunta 37 (Escenario: Generación de código con Claude Code)

**Situación:** Tu equipo lleva meses usando Claude Code. Recientemente, tres desarrolladores reportan que Claude sigue la indicación “incluir siempre un manejo de errores exhaustivo”, pero un cuarto desarrollador que se acaba de sumar dice que Claude no la sigue. Los cuatro trabajan en el mismo repositorio y tienen el código actualizado.

**¿Cuál es la causa más probable y su solución?**

- A) La indicación está en los archivos `~/.claude/CLAUDE.md` a nivel de usuario de los desarrolladores originales, no en el `.claude/CLAUDE.md` del proyecto. Mover la instrucción al archivo a nivel de proyecto para que todos los miembros del equipo la reciban. **[CORRECTO]**
- B) El `~/.claude/CLAUDE.md` del nuevo desarrollador contiene instrucciones conflictivas que anulan la configuración del proyecto; debería eliminar la sección conflictiva.
- C) Claude Code aprende preferencias por usuario con el tiempo; el nuevo desarrollador debe repetir el requisito hasta que Claude lo “recuerde”.
- D) Claude Code guarda en caché el CLAUDE.md después de la primera lectura; los desarrolladores originales usan versiones en caché. Todos deberían limpiar la caché de Claude Code.

**Por qué A:** Si la indicación se agregó solo en las configuraciones a nivel de usuario de los desarrolladores originales y no en el `.claude/CLAUDE.md` a nivel de proyecto, los nuevos miembros del equipo no la recibirán. Moverla a la configuración a nivel de proyecto garantiza que todos los miembros del equipo, actuales y futuros, la reciban automáticamente.

---

## Pregunta 38 (Escenario: Generación de código con Claude Code)

**Situación:** Descubres que incluir 2 o 3 ejemplos completos de implementación de endpoints como contexto mejora significativamente la consistencia al generar nuevos endpoints de la API. Sin embargo, ese contexto solo es útil al crear endpoints nuevos, no al depurar, revisar código u otras tareas en el directorio de la API.

**¿Qué enfoque de configuración es más eficaz?**

- A) Agregar los ejemplos de endpoints y la documentación de patrones al CLAUDE.md del proyecto para que estén siempre disponibles.
- B) Referenciar manualmente los ejemplos de endpoints en cada solicitud de generación, copiando código dentro del prompt.
- C) Configurar reglas específicas por ruta en `.claude/rules/api/` que incluyan los ejemplos de endpoints y se activen al trabajar en el directorio de la API.
- D) Crear una Skill que referencie los ejemplos de endpoints y contenga instrucciones para seguir el patrón, invocada bajo demanda mediante un slash command. **[CORRECTO]**

**Por qué D:** Una Skill invocada bajo demanda carga el contexto de los ejemplos solo al generar nuevos endpoints, no durante tareas no relacionadas como la depuración o la revisión. Esto mantiene limpio el contexto principal y, a la vez, preserva una generación de alta calidad cuando se necesita.

---

## Pregunta 39 (Escenario: Generación de código con Claude Code)

**Situación:** Tu equipo creó una Skill `/migration` que genera archivos de migración de base de datos. Recibe el nombre de la migración a través de `$ARGUMENTS`. En producción observas tres problemas: (1) los desarrolladores a menudo ejecutan la Skill sin argumentos, lo que genera archivos con nombres deficientes; (2) la Skill a veces usa detalles del esquema de la base de datos provenientes de conversaciones previas no relacionadas; y (3) un desarrollador ejecutó accidentalmente una limpieza destructiva de tests porque la Skill tenía acceso amplio a herramientas.

**¿Qué enfoque de configuración soluciona los tres problemas?**

- A) Usar parámetros posicionales `$1` y `$2` en lugar de `$ARGUMENTS` para exigir entradas específicas, incluir referencias explícitas a archivos de esquema mediante la sintaxis `@` para controlar el contexto, y agregar una descripción en el frontmatter que advierta sobre operaciones destructivas.
- B) Agregar `argument-hint` en el frontmatter para solicitar los parámetros requeridos, usar `context: fork` para aislar la ejecución, y restringir `allowed-tools` a operaciones de escritura de archivos. **[CORRECTO]**
- C) Dividir en las Skills `/migration-create` y `/migration-apply`, agregar instrucciones de validación para solicitar el nombre de la migración si falta, y usar alcances distintos de `allowed-tools` para cada una.
- D) Agregar instrucciones de validación en el SKILL.md de la Skill para asegurar que `$ARGUMENTS` sea un nombre válido, agregar indicaciones para ignorar el contexto de conversaciones previas, y listar las operaciones prohibidas que hay que evitar.

**Por qué B:** Esto usa tres funciones de configuración separadas para abordar cada problema: `argument-hint` mejora el ingreso de argumentos y reduce los casos de argumentos faltantes, `context: fork` evita la filtración de contexto de conversaciones previas, y `allowed-tools` limita la Skill a operaciones seguras de escritura de archivos, evitando acciones destructivas.

---

## Pregunta 40 (Escenario: Generación de código con Claude Code)

**Situación:** Tu codebase tiene zonas con convenciones de codificación distintas: los componentes de React usan estilo funcional con hooks, los handlers de la API usan async/await con un manejo de errores específico, y los modelos de base de datos siguen el patrón repository. Los archivos de test están distribuidos por todo el codebase, junto al código que prueban (por ejemplo, `Button.test.tsx` junto a `Button.tsx`), y quieres que todos los tests sigan las mismas convenciones sin importar su ubicación.

**¿Cuál es la forma con mejor soporte para garantizar que Claude aplique automáticamente las convenciones correctas al generar código?**

- A) Poner todas las convenciones en el CLAUDE.md raíz bajo encabezados para cada área, y confiar en que Claude infiera qué sección aplica.
- B) Crear Skills en `.claude/skills/` para cada tipo de código, incorporando las convenciones en cada SKILL.md.
- C) Colocar un archivo CLAUDE.md separado en cada subdirectorio, con las convenciones de esa área.
- D) Crear archivos de reglas bajo `.claude/rules/` con frontmatter YAML que especifique patrones glob, para aplicar las convenciones de forma condicional según la ruta del archivo. **[CORRECTO]**

**Por qué D:** Los archivos de `.claude/rules/` con frontmatter YAML y patrones glob (por ejemplo, `**/*.test.tsx`, `src/api/**/*.ts`) permiten aplicar convenciones de forma determinística y basada en rutas, sin importar la estructura de directorios. Este es el enfoque con mejor soporte para patrones transversales como archivos de test distribuidos.

---

## Pregunta 41 (Escenario: Generación de código con Claude Code)

**Situación:** Quieres crear un slash command personalizado `/review` que ejecute el checklist estándar de revisión de código de tu equipo. Debe estar disponible para cada desarrollador cuando clone o actualice el repositorio.

**¿Dónde deberías crear el archivo del comando?**

- A) En `~/.claude/commands/`, en el directorio home de cada desarrollador.
- B) En el repositorio del proyecto, bajo `.claude/commands/`. **[CORRECTO]**
- C) En `.claude/config.json`, como un arreglo de comandos.
- D) En el CLAUDE.md raíz del proyecto.

**Por qué B:** Colocar los slash commands personalizados bajo `.claude/commands/` dentro del repositorio del proyecto garantiza que queden bajo control de versiones y disponibles automáticamente para cada desarrollador que clone o actualice el repo. Esta es la ubicación prevista para los slash commands personalizados a nivel de proyecto en Claude Code.

---

## Pregunta 42 (Escenario: Generación de código con Claude Code)

**Situación:** El CLAUDE.md de tu equipo creció hasta superar las 500 líneas, mezclando convenciones de TypeScript, guías de testing, patrones de API y procedimientos de deploy. A los desarrolladores les cuesta ubicar y actualizar las secciones correctas.

**¿Qué enfoque admite Claude Code para organizar las instrucciones a nivel de proyecto en módulos temáticos enfocados?**

- A) Definir un `.claude/config.yaml` que mapee patrones de archivos a secciones específicas dentro de CLAUDE.md.
- B) Crear archivos Markdown separados en `.claude/rules/`, cada uno dedicado a un tema (por ejemplo, `testing.md`, `api-conventions.md`). **[CORRECTO]**
- C) Dividir las instrucciones en archivos README.md dentro de los subdirectorios relevantes, que Claude carga automáticamente como instrucciones.
- D) Crear múltiples archivos llamados CLAUDE.md en distintos niveles del árbol de directorios, cada uno sobrescribiendo las instrucciones del nivel superior.

**Por qué B:** Claude Code admite un directorio `.claude/rules/` donde puedes crear archivos Markdown separados con guías temáticas (por ejemplo, `testing.md`, `api-conventions.md`), lo que permite a los equipos organizar conjuntos grandes de instrucciones en módulos enfocados y mantenibles.

---

## Pregunta 43 (Escenario: Generación de código con Claude Code)

**Situación:** Creas una Skill personalizada `/explore-alternatives` que tu equipo usa para hacer brainstorming y evaluar enfoques de implementación antes de elegir uno. Los desarrolladores reportan que, después de ejecutar la Skill, las respuestas posteriores de Claude quedan influenciadas por la discusión de alternativas —a veces haciendo referencia a enfoques rechazados o conservando contexto de exploración que interfiere con la implementación real.

**¿Cómo deberías configurar esta Skill de la manera más eficaz?**

- A) Usar el prefijo `!` en la Skill para ejecutar la lógica de exploración como un subproceso de bash.
- B) Agregar `context: fork` en el frontmatter de la Skill. **[CORRECTO]**
- C) Dividirla en dos Skills —`/explore-start` y `/explore-end`— para marcar los límites en los que se debe descartar el contexto de exploración.
- D) Crear la Skill en `~/.claude/skills/` en lugar de `.claude/skills/`.

**Por qué B:** `context: fork` ejecuta la Skill en un contexto de subagente aislado, de modo que las discusiones de exploración no contaminen el historial de la conversación principal. Esto evita que los enfoques rechazados y el contexto de brainstorming influyan en el trabajo de implementación posterior.

---

## Pregunta 44 (Escenario: Generación de código con Claude Code)

**Situación:** Tu equipo quiere agregar un servidor MCP de GitHub para buscar PRs y verificar el estado de CI desde Claude Code. Cada uno de los seis desarrolladores tiene su propio token de acceso personal de GitHub. Quieres tooling consistente en todo el equipo sin commitear credenciales al control de versiones.

**¿Qué enfoque de configuración es más eficaz?**

- A) Que cada desarrollador agregue el servidor en el scope de usuario mediante `claude mcp add --scope user`.
- B) Crear un wrapper de servidor MCP que lea los tokens desde un archivo `.env` y haga de proxy para las llamadas a la API de GitHub, y luego agregar el wrapper al `.mcp.json` del proyecto.
- C) Agregar el servidor al `.mcp.json` del proyecto usando sustitución de variables de entorno (`${GITHUB_TOKEN}`) para la autenticación, y documentar la variable de entorno requerida en el README del proyecto. **[CORRECTO]**
- D) Configurar el servidor en scope de proyecto con un token placeholder, y luego indicarles a los desarrolladores que lo sobrescriban en su configuración local.

**Por qué C:** Un `.mcp.json` de proyecto con sustitución de variables de entorno es el enfoque idiomático: brinda una única fuente de verdad, bajo control de versiones, para la configuración de MCP, mientras permite que cada desarrollador provea sus credenciales mediante variables de entorno. Documentar la variable facilita el onboarding sin commitear secretos.

---

## Pregunta 45 (Escenario: Generación de código con Claude Code)

**Situación:** Estás agregando wrappers de manejo de errores alrededor de llamadas a APIs externas en un codebase de 120 archivos. El trabajo tiene tres fases: (1) descubrir todos los call sites y sus patrones, (2) diseñar colaborativamente el enfoque de manejo de errores, y (3) implementar los wrappers de forma consistente. En la Fase 1, Claude genera una salida extensa que lista cientos de call sites con contexto, llenando rápidamente la ventana de contexto antes de que termine el descubrimiento.

**¿Qué enfoque es más eficaz para completar la tarea manteniendo la consistencia de la implementación?**

- A) Usar un subagente Explore para la Fase 1, de modo que aísle la salida extensa del descubrimiento y devuelva un resumen, y luego continuar las Fases 2 y 3 en la conversación principal. **[CORRECTO]**
- B) Hacer todas las fases en la conversación principal, usando `/compact` periódicamente para reducir el uso de contexto a medida que se avanza por los archivos.
- C) Cambiar a modo headless con `--continue`, pasando resúmenes explícitos de contexto entre llamadas batch para mantener la continuidad.
- D) Definir el patrón de manejo de errores en CLAUDE.md, y luego procesar los archivos en batches a lo largo de múltiples sesiones, confiando en el archivo de memoria compartida para mantener la consistencia.

**Por qué A:** Un subagente Explore aísla la salida extensa del descubrimiento en un contexto separado y devuelve solo un resumen conciso a la conversación principal. Esto preserva la ventana de contexto principal para las fases de diseño colaborativo e implementación consistente, donde el contexto retenido tiene más valor.

---

## Escenario: Agente de atención al cliente

---

## Pregunta 46 (Escenario: Agente de atención al cliente)

**Situación:** Durante las pruebas, notas que el agente a menudo llama a `get_customer` cuando los usuarios preguntan sobre el estado de un pedido, aunque `lookup_order` sería más apropiado. ¿Qué deberías revisar primero para abordar este problema?

**¿Qué deberías revisar primero?**

- A) Implementar un clasificador de preprocesamiento que detecte solicitudes relacionadas con pedidos y las enrute directamente a `lookup_order`.
- B) Reducir la cantidad de herramientas disponibles para el agente, para simplificar la elección.
- C) Agregar ejemplos few-shot al system prompt que cubran todos los patrones posibles de solicitudes de pedidos, para mejorar la selección de herramientas.
- D) Revisar las descripciones de las herramientas para asegurarse de que diferencien claramente el propósito de cada una. **[CORRECTO]**

**Por qué D:** Las descripciones de las herramientas son el insumo principal que el modelo usa para decidir cuál llamar. Cuando un agente elige consistentemente la herramienta equivocada, el primer paso de diagnóstico es verificar que las descripciones separen con claridad el propósito y los límites de uso de cada herramienta.

---

## Pregunta 47 (Escenario: Agente de atención al cliente)

**Situación:** Tu agente maneja solicitudes de un solo problema con 94% de precisión (por ejemplo, “necesito un reembolso para el pedido #1234”). Pero cuando los clientes incluyen varios problemas en un mismo mensaje (por ejemplo, “necesito un reembolso para el pedido #1234 y también quiero actualizar la dirección de envío del pedido #5678”), la precisión en la selección de herramientas cae al 58%. El agente suele resolver solo uno de los problemas o mezcla parámetros entre las solicitudes. ¿Qué enfoque mejora de manera más eficaz la confiabilidad en solicitudes con múltiples problemas?

**¿Qué enfoque es más eficaz?**

- A) Implementar una capa de preprocesamiento que use una llamada al modelo separada para descomponer los mensajes con múltiples problemas en solicitudes individuales, manejar cada una de forma independiente y combinar los resultados.
- B) Combinar herramientas relacionadas en menos herramientas universales.
- C) Agregar ejemplos few-shot al prompt que demuestren el razonamiento correcto y la secuenciación de herramientas para solicitudes con múltiples problemas. **[CORRECTO]**
- D) Implementar validación de respuestas que detecte respuestas incompletas y vuelva a instruir automáticamente al agente para que resuelva los problemas omitidos.

**Por qué C:** Los ejemplos few-shot que demuestran el razonamiento correcto y la secuenciación de herramientas para solicitudes con múltiples problemas son lo más eficaz, porque el agente ya funciona bien con problemas individuales; lo que necesita es orientación sobre el patrón para descomponer y enrutar múltiples problemas manteniendo los parámetros separados.

---

## Pregunta 48 (Escenario: Agente de atención al cliente)

**Situación:** Los logs de producción muestran que, para solicitudes simples como “reembolso para el pedido #1234”, tu agente resuelve el problema en 3 o 4 llamadas a herramientas con un 91% de éxito. Pero para solicitudes complejas como “me cobraron dos veces, mi descuento no se aplicó y quiero cancelar”, el agente promedia más de 12 llamadas a herramientas con solo un 54% de éxito —a menudo investigando los problemas de forma secuencial y obteniendo datos redundantes del cliente para cada uno. ¿Qué cambio mejora de manera más eficaz el manejo de solicitudes complejas?

**¿Qué cambio es más eficaz?**

- A) Agregar puntos de verificación explícitos entre etapas, exigiendo que el agente registre el progreso después de resolver cada problema antes de pasar al siguiente.
- B) Reducir la cantidad de herramientas combinando `get_customer`, `lookup_order` y las herramientas relacionadas con facturación en una sola herramienta `investigate_issue`.
- C) Descomponer la solicitud en problemas separados, investigar cada uno en paralelo usando el contexto compartido del cliente, y luego sintetizar una resolución final. **[CORRECTO]**
- D) Agregar ejemplos few-shot al system prompt que demuestren secuencias ideales de llamadas a herramientas para diversos escenarios de facturación con múltiples aristas.

**Por qué C:** Descomponer en problemas separados e investigar en paralelo con contexto compartido del cliente resuelve los dos problemas clave: elimina la recuperación redundante de datos al reutilizar el contexto compartido entre problemas, y reduce el total de loops de llamadas a herramientas al paralelizar la investigación antes de sintetizar una única resolución.

---

## Pregunta 49 (Escenario: Agente de atención al cliente)

**Situación:** Tu agente logra un 55% de resolución en el primer contacto, muy por debajo de la meta del 80%. Los logs muestran que escala casos simples (reemplazos estándar por productos dañados con prueba fotográfica) mientras intenta manejar de forma autónoma situaciones complejas que requieren excepciones de política. ¿Cuál es la manera más eficaz de mejorar la calibración de la escalación?

**¿Cuál es la manera más eficaz de mejorar la calibración de la escalación?**

- A) Exigir que el agente autoevalúe su confianza en una escala del 1 al 10 antes de cada respuesta, y enrutar automáticamente a humanos cuando la confianza caiga por debajo de un umbral.
- B) Desplegar un modelo clasificador separado, entrenado con tickets históricos, para predecir qué solicitudes necesitan escalación antes de que el agente principal empiece a procesarlas.
- C) Agregar criterios explícitos de escalación al system prompt, con ejemplos few-shot que muestren cuándo escalar frente a cuándo resolver de forma autónoma. **[CORRECTO]**
- D) Implementar análisis de sentimiento para determinar el nivel de frustración del cliente y escalar automáticamente al superar un umbral de sentimiento negativo.

**Por qué C:** Los criterios explícitos de escalación con ejemplos few-shot abordan directamente la causa raíz: límites de decisión poco claros entre casos simples y complejos. Es la primera intervención más proporcional y eficaz, que le enseña al agente cuándo escalar y cuándo resolver de forma autónoma sin infraestructura adicional.

---

## Pregunta 50 (Escenario: Agente de atención al cliente)

**Situación:** Después de llamar a `get_customer` y `lookup_order`, el agente cuenta con todos los datos disponibles del sistema, pero aun así enfrenta incertidumbre. ¿Qué situación justifica más llamar a `escalate_to_human`?

**¿Qué situación está más justificada para la escalación?**

- A) Un cliente quiere cancelar un pedido que se envió ayer y llega mañana. El agente debería escalar porque el cliente podría cambiar de opinión después de recibir el paquete.
- B) Un cliente afirma que no recibió un pedido, pero el rastreo muestra que fue entregado y firmado en su dirección hace tres días. El agente debería escalar porque presentar evidencia contradictoria podría dañar la relación con el cliente.
- C) Un cliente solicita igualar el precio de un competidor. Tus políticas permiten ajustes de precio por bajas de precio en tu propio sitio dentro de los 14 días, pero no dicen nada sobre precios de la competencia. El agente debería escalar para que se interprete la política. **[CORRECTO]**
- D) El mensaje de un cliente contiene tanto una pregunta de facturación como una devolución de producto. El agente debería escalar para que un humano coordine ambos problemas en una sola interacción.

**Por qué C:** Este es un vacío real de política: las reglas de la empresa cubren las bajas de precio en el propio sitio, pero no contemplan igualar precios de la competencia. El agente no debe inventar política y debería escalar para que un humano determine cómo interpretar o extender las reglas existentes.

---

## Pregunta 51 (Escenario: Agente de atención al cliente)

**Situación:** Los logs de producción muestran que en el 12% de los casos tu agente omite `get_customer` y llama a `lookup_order` directamente usando solo el nombre proporcionado por el cliente, lo que a veces provoca cuentas mal identificadas y reembolsos incorrectos. ¿Qué cambio resuelve más eficazmente este problema de confiabilidad?

**¿Qué cambio es más eficaz?**

- A) Agregar ejemplos few-shot que muestren que el agente siempre llama primero a `get_customer`, incluso cuando los clientes proporcionan voluntariamente detalles del pedido.
- B) Implementar un clasificador de enrutamiento que analice cada solicitud y habilite solo un subconjunto de herramientas apropiado para ese tipo de solicitud.
- C) Agregar una precondición programática que bloquee `lookup_order` y `process_refund` hasta que `get_customer` devuelva un identificador de cliente verificado. **[CORRECTO]**
- D) Reforzar el system prompt indicando que la verificación del cliente mediante `get_customer` es obligatoria antes de cualquier operación con pedidos.

**Por qué C:** Una precondición programática ofrece una garantía determinista de que se respeta la secuencia requerida. Es el enfoque más eficaz porque elimina la posibilidad de omitir la verificación, sin importar el comportamiento del LLM.

---

## Pregunta 52 (Escenario: Agente de atención al cliente)

**Situación:** Las métricas de producción muestran que, al resolver disputas de facturación complejas o devoluciones de múltiples pedidos, los scores de satisfacción del cliente son un 15% más bajos que en los casos simples, incluso cuando la resolución es técnicamente correcta. El análisis de causa raíz muestra que el agente ofrece soluciones precisas pero explica el razonamiento de forma inconsistente: a veces omite detalles relevantes de política, otras veces omite información de plazos o próximos pasos. Los vacíos de contexto específicos varían caso por caso. Quieres mejorar la calidad de las soluciones sin agregar supervisión humana. ¿Qué enfoque es más eficaz?

**¿Qué enfoque es más eficaz?**

- A) Agregar una etapa de autocrítica en la que el agente evalúe la completitud de un borrador de respuesta, asegurándose de que resuelva el problema del cliente, incluya el contexto relevante y anticipe preguntas de seguimiento. **[CORRECTO]**
- B) Agregar una etapa de confirmación en la que el agente pregunte “¿Esto resuelve por completo tu problema?” antes de cerrar el caso, permitiendo que los clientes soliciten información adicional si la necesitan.
- C) Actualizar el modelo de Haiku a Sonnet para los casos complejos, enrutando según una métrica de complejidad definida.
- D) Implementar ejemplos few-shot en el system prompt que muestren explicaciones completas para cinco tipos comunes de casos complejos, demostrando cómo incluir contexto de política, plazos y próximos pasos.

**Por qué A:** Una etapa de autocrítica (el patrón evaluador-optimizador) aborda directamente la inconsistencia en la completitud de las explicaciones al obligar al agente a evaluar su propio borrador contra criterios concretos —como el contexto de política, los plazos y los próximos pasos— antes de presentarlo. Esto detecta vacíos específicos de cada caso sin necesidad de supervisión humana.

---

## Pregunta 53 (Escenario: Agente de atención al cliente)

**Situación:** Las métricas de producción muestran que tu agente promedia más de 4 loops de API por resolución. El análisis revela que Claude a menudo solicita `get_customer` y `lookup_order` en turnos secuenciales separados, incluso cuando ambos se necesitan desde el inicio. ¿Cuál es la forma más eficaz de reducir la cantidad de loops?

**¿Cuál es la forma más eficaz de reducir los loops?**

- A) Implementar ejecución especulativa que llame automáticamente a las herramientas que probablemente se necesiten, en paralelo con cualquier herramienta solicitada, y devuelva todos los resultados sin importar lo que se haya pedido.
- B) Aumentar `max_tokens` para darle a Claude más margen para planificar y combinar de forma natural las solicitudes de herramientas.
- C) Crear herramientas compuestas como `get_customer_with_orders` que agrupen combinaciones de búsqueda comunes en una sola llamada.
- D) Indicarle a Claude en el prompt que agrupe las solicitudes de herramientas en un solo turno y devuelva todos los resultados juntos antes de la siguiente llamada a la API. **[CORRECTO]**

**Por qué D:** Indicarle a Claude que agrupe las solicitudes de herramientas relacionadas en un solo turno aprovecha su capacidad nativa de solicitar varias herramientas a la vez. Esto corrige directamente el patrón de llamadas secuenciales con un cambio arquitectónico mínimo.

---

## Pregunta 54 (Escenario: Agente de atención al cliente)

**Situación:** Los logs de producción muestran un patrón: los clientes hacen referencia a montos específicos (por ejemplo, “el descuento del 15% que mencioné”), pero el agente responde con valores incorrectos. La investigación revela que esos detalles se mencionaron hace más de 20 turnos y quedaron condensados en resúmenes vagos como “se conversó sobre precios promocionales”. ¿Qué corrección es más eficaz?

**¿Qué corrección es más eficaz?**

- A) Aumentar el umbral de resumen del 70% al 85% para que las conversaciones tengan más margen antes de que se active el resumen.
- B) Almacenar el historial completo de la conversación en un almacenamiento externo e implementar recuperación cuando el agente detecte referencias como “como mencioné”.
- C) Extraer los datos transaccionales (montos, fechas, números de pedido) en un bloque persistente de “datos del caso” incluido en cada prompt, por fuera del historial resumido. **[CORRECTO]**
- D) Revisar el prompt de resumen para que preserve explícitamente y de forma literal todos los números, porcentajes, fechas y expectativas expresadas por el cliente.

**Por qué C:** El resumen pierde inherentemente detalles precisos. Extraer los datos transaccionales en un bloque estructurado de “datos del caso” por fuera del historial resumido preserva la información crítica, de modo que esté disponible de forma confiable en cada prompt sin importar cuántos turnos se hayan resumido.

---

## Pregunta 55 (Escenario: Agente de atención al cliente)

**Situación:** Tu herramienta `get_customer` devuelve todas las coincidencias al buscar por nombre. Actualmente, cuando hay varios resultados, Claude elige al cliente con el pedido más reciente, pero los datos de producción muestran que esto selecciona la cuenta incorrecta el 15% de las veces en coincidencias ambiguas. ¿Cómo deberías abordar esto?

**¿Cómo deberías abordar esto?**

- A) Implementar un sistema de scoring de confianza que actúe de forma autónoma por encima del 85% de confianza y solicite aclaración por debajo del umbral.
- B) Indicarle a Claude que solicite un identificador adicional (correo electrónico, teléfono o número de pedido) cuando `get_customer` devuelva varias coincidencias, antes de realizar cualquier acción específica del cliente. **[CORRECTO]**
- C) Modificar `get_customer` para que devuelva una sola coincidencia, la más probable, según un algoritmo de clasificación, eliminando la ambigüedad.
- D) Agregar ejemplos few-shot al prompt que demuestren el razonamiento correcto y la secuencia de herramientas adecuada para coincidencias ambiguas.

**Por qué B:** Pedirle al usuario un identificador adicional es la forma más confiable de resolver la ambigüedad, porque el usuario tiene conocimiento definitivo de su propia identidad. Un turno conversacional extra es un precio bajo a cambio de eliminar una tasa de error del 15% causada por elegir la cuenta incorrecta.

---

## Pregunta 56 (Escenario: Agente de atención al cliente)

**Situación:** Los logs de producción muestran un patrón consistente: cuando los clientes incluyen la palabra “cuenta” en su mensaje (por ejemplo, “quiero revisar mi cuenta por un pedido que hice ayer”), el agente llama primero a `get_customer` el 78% de las veces. Cuando los clientes formulan solicitudes similares sin la palabra “cuenta” (por ejemplo, “quiero revisar un pedido que hice ayer”), llama primero a `lookup_order` el 93% de las veces. Las descripciones de las herramientas son claras e inequívocas. ¿Cuál es la causa raíz más probable de esta discrepancia?

**¿Cuál es la causa raíz más probable?**

- A) El system prompt contiene instrucciones sensibles a palabras clave que orientan el comportamiento según términos como “cuenta”, generando patrones de selección de herramientas no deseados. **[CORRECTO]**
- B) El entrenamiento base del modelo crea asociaciones entre la terminología de “cuenta” y las operaciones relacionadas con clientes, que anulan las descripciones de las herramientas.
- C) El modelo necesita más datos de entrenamiento sobre mensajes con múltiples conceptos y debería ajustarse (fine-tuning) con ejemplos que contengan terminología tanto de cuenta como de pedido.
- D) Las descripciones de las herramientas necesitan ejemplos negativos adicionales que especifiquen cuándo NO usar cada herramienta, para prevenir esta confusión inducida por palabras clave.

**Por qué A:** El patrón sistemático impulsado por palabras clave (78% frente a 93%) indica fuertemente que existe lógica de enrutamiento explícita en el system prompt que reacciona a la palabra “cuenta” y orienta al agente hacia las herramientas relacionadas con clientes. Dado que las descripciones de las herramientas ya son claras, la discrepancia apunta a instrucciones a nivel de prompt que generan una orientación de comportamiento no deseada.

---

## Pregunta 57 (Escenario: Agente de atención al cliente)

**Situación:** Los logs de producción muestran que el agente suele llamar a `get_customer` cuando los usuarios preguntan sobre pedidos (por ejemplo, “revisa mi pedido #12345”) en lugar de llamar a `lookup_order`. Ambas herramientas tienen descripciones mínimas (“Obtiene información del cliente” / “Obtiene detalles del pedido”) y aceptan formatos de identificador de aspecto similar. ¿Cuál es el primer paso más eficaz para mejorar la confiabilidad de la selección de herramientas?

**¿Cuál es el primer paso más eficaz?**

- A) Implementar una capa de enrutamiento que analice la entrada del usuario antes de cada turno y preseleccione la herramienta correcta según las palabras clave y los patrones de ID detectados.
- B) Combinar ambas herramientas en una sola `lookup_entity` que acepte cualquier identificador y decida internamente qué backend consultar.
- C) Agregar ejemplos few-shot al system prompt que demuestren patrones correctos de selección de herramientas, con 5 a 8 ejemplos que enruten las consultas relacionadas con pedidos hacia `lookup_order`.
- D) Ampliar la descripción de cada herramienta para incluir formatos de entrada, consultas de ejemplo, casos límite y límites que expliquen cuándo usarla frente a herramientas similares. **[CORRECTO]**

**Por qué D:** Ampliar las descripciones de las herramientas con formatos de entrada, consultas de ejemplo, casos límite y límites claros corrige directamente la causa raíz: descripciones mínimas que no le dan al LLM suficiente información para distinguir herramientas similares. Es un primer paso de bajo esfuerzo y alto impacto que mejora el mecanismo principal que el LLM usa para seleccionar herramientas.

---

## Pregunta 58 (Escenario: Agente de atención al cliente)

**Situación:** Estás implementando el loop del agente para tu agente de soporte. Después de cada llamada a la API de Claude, debes decidir si continuar el loop (ejecutar las herramientas solicitadas y volver a llamar a Claude) o detenerlo (presentar la respuesta final al cliente). ¿Qué determina esta decisión?

**¿Qué determina esta decisión?**

- A) Revisar el campo `stop_reason` en la respuesta de Claude: continuar si es `tool_use` y detenerse si es `end_turn`. **[CORRECTO]**
- B) Analizar el texto de Claude en busca de frases como “ya terminé” o “¿puedo ayudarte con algo más?”: las señales en lenguaje natural indican que la tarea se completó.
- C) Establecer un número máximo de iteraciones (por ejemplo, 10 llamadas) y detenerse al alcanzarlo, sin importar si Claude indica que se necesita más trabajo.
- D) Verificar si la respuesta contiene contenido de texto del asistente: si Claude generó texto explicativo, el loop debería terminar.

**Por qué A:** `stop_reason` es la señal estructurada y explícita de Claude para controlar el loop: `tool_use` indica que Claude quiere ejecutar una herramienta y recibir los resultados, mientras que `end_turn` indica que Claude completó su respuesta y el loop debe terminar.

---

## Pregunta 59 (Escenario: Agente de atención al cliente)

**Situación:** Los logs de producción muestran que el agente interpreta mal las salidas de tus herramientas MCP: timestamps Unix de `get_customer`, fechas ISO 8601 de `lookup_order` y códigos de estado numéricos (1=pendiente, 2=enviado). Algunas herramientas son servidores MCP de terceros que no puedes modificar. ¿Qué enfoque de normalización de formato de datos es más fácil de mantener?

**¿Qué enfoque es más fácil de mantener?**

- A) Usar un hook PostToolUse para interceptar las salidas de las herramientas y aplicar transformaciones de formato antes de que el agente las procese. **[CORRECTO]**
- B) Modificar las herramientas que controlas para que devuelvan formatos legibles por humanos y crear wrappers para las herramientas de terceros.
- C) Crear una herramienta `normalize_data` que el agente llame después de cada recuperación de datos para transformar los valores.
- D) Agregar documentación detallada de formato al system prompt explicando las convenciones de datos de cada herramienta.

**Por qué A:** Un hook PostToolUse ofrece un punto centralizado y determinista para interceptar y normalizar todas las salidas de las herramientas —incluidos los datos de servidores MCP de terceros— antes de que el agente las procese. Es más fácil de mantener porque las transformaciones viven en código y se aplican de manera uniforme, en lugar de depender de la interpretación del LLM.

---

## Pregunta 60 (Escenario: Agente de atención al cliente)

**Situación:** Los logs de producción muestran que el agente a veces elige `get_customer` cuando `lookup_order` sería más apropiado, especialmente en consultas ambiguas como “necesito ayuda con mi compra reciente”. Decides agregar ejemplos few-shot al system prompt para mejorar la selección de herramientas. ¿Qué enfoque aborda el problema de forma más eficaz?

**¿Qué enfoque es más eficaz?**

- A) Agregar en cada descripción de herramienta indicaciones explícitas de “usar cuando” y “no usar cuando” que cubran los casos ambiguos.
- B) Agregar ejemplos agrupados por herramienta: primero todos los escenarios de `get_customer` y luego todos los de `lookup_order`.
- C) Agregar de 4 a 6 ejemplos enfocados en escenarios ambiguos, cada uno con la justificación de por qué se eligió una herramienta sobre otras alternativas plausibles. **[CORRECTO]**
- D) Agregar de 10 a 15 ejemplos de solicitudes claras y no ambiguas que demuestren la elección correcta de herramienta para escenarios típicos de cada una.

**Por qué C:** Enfocar los ejemplos few-shot en los escenarios ambiguos específicos donde ocurren los errores, con una justificación explícita de por qué una herramienta es preferible a las alternativas, le enseña al modelo el proceso de decisión comparativa necesario para los casos límite. Esto es más eficaz que ejemplos genéricos o reglas declarativas.

---

## Pregunta 61 (Escenario: Patrones de arquitectura de IA conversacional)

**Situación:** Tu herramienta `remove_team_member` usa un parámetro `dry_run: boolean` para previsualizar impactos antes de ejecutar. El monitoreo de producción muestra que el agente omite el paso de previsualización y llama directamente con `dry_run=false`. Necesitas garantizar que cada eliminación esté precedida por una previsualización que el usuario confirme explícitamente.

**¿Cuál es el enfoque más confiable?**

- A) Agregar validación en el servidor que permita `dry_run=false` solo cuando una llamada con `dry_run=true` con parámetros idénticos ocurrió en los últimos 60 segundos.
- B) Anotar la herramienta como que requiere confirmación y configurar la capa de orquestación para solicitar aprobación del usuario antes de reenviar llamadas a herramientas anotadas.
- C) Agregar instrucciones detalladas y ejemplos few-shot en la descripción de la herramienta exigiendo que el agente siempre llame primero con `dry_run=true` y espere la confirmación del usuario.
- D) Reemplazar con dos herramientas: `preview_remove_member` devuelve detalles del impacto y un token de confirmación de uso único; `execute_remove_member` requiere ese token, vinculando la ejecución a la previsualización. **[CORRECTA]**

**Por qué D:** El enfoque de vinculación por token hace arquitectónicamente imposible ejecutar sin una previsualización previa. La herramienta de ejecución literalmente requiere un token que solo la herramienta de previsualización puede generar. Es el único enfoque que aplica la restricción a nivel de código, no dependiendo del cumplimiento de instrucciones por el LLM (C), heurísticas de tiempo (A) o infraestructura de orquestación (B).

---

## Pregunta 62 (Escenario: Patrones de arquitectura de IA conversacional)

**Situación:** El monitoreo de producción muestra que tu herramienta `search_catalog` falla el 12% del tiempo: el 8% son tiempos de espera de red que tienen éxito al reintentarse, y el 4% son errores de sintaxis de consulta que nunca tienen éxito. Actualmente ambos tipos de error se devuelven de forma idéntica, causando reintentos desperdiciados.

**¿Cómo deberías modificar el manejo de errores de la herramienta?**

- A) Agregar ejemplos few-shot al prompt del sistema demostrando cómo distinguir errores de red de errores de sintaxis.
- B) Aplicar lógica de reintento con retroceso exponencial uniformemente a todos los errores.
- C) Implementar reintento automático con retroceso para tiempos de espera de red dentro de la herramienta; devolver errores de sintaxis inmediatamente con detalles de validación de parámetros. **[CORRECTA]**
- D) Devolver todos los errores con un indicador booleano `retryable` y detalles del tipo de error.

**Por qué C:** Manejar reintentos a nivel de la herramienta para errores transitorios es la abstracción correcta—la herramienta tiene conocimiento definitivo del tipo de error y puede implementar lógica de reintento determinista sin depender del agente para interpretar un indicador (D) o seguir instrucciones del prompt (A). El retroceso uniforme (B) desperdicia tiempo en errores de sintaxis que nunca tendrán éxito.

---

## Pregunta 63 (Escenario: Patrones de arquitectura de IA conversacional)

**Situación:** En varios turnos discutiendo estrategia de inversión, un usuario declaró "Tengo una tolerancia al riesgo muy baja" y luego "Quiero maximizar mis retornos." Ahora pregunta: "¿En qué debería invertir?"

**¿Qué enfoque garantiza mejor que la recomendación se alinee con la prioridad real del usuario?**

- A) Sacar a la luz la contradicción y pedir al usuario que aclare qué importa más. **[CORRECTA]**
- B) Proporcionar recomendaciones separadas para ambos escenarios.
- C) Proceder con la preferencia declarada más recientemente.
- D) Recomendar una cartera equilibrada sin abordar el conflicto.

**Por qué A:** Cuando las preferencias del usuario se contradicen directamente, sacar a la luz el conflicto y pedir aclaración es la única forma de garantizar que la recomendación se alinee con la verdadera intención del usuario. Maximizar retornos y tolerancia al riesgo baja son objetivos fundamentalmente incompatibles que requieren una decisión humana.

---

## Pregunta 64 (Escenario: Patrones de arquitectura de IA conversacional)

**Situación:** Los usuarios refinan preferencias de playlist a lo largo de múltiples turnos. Dos mensajes después de que un usuario dijo "Me encanta el jazz," Claude pregunta "¿Qué géneros disfrutas?"

**¿Cuál es la causa más probable?**

- A) Claude requiere una conexión a base de datos vectorial para mantener memoria de conversación.
- B) La ventana de contexto del modelo ha sido excedida.
- C) La API de Claude requiere un parámetro `session_id`.
- D) Tu aplicación no está incluyendo mensajes anteriores en el array `messages`. **[CORRECTA]**

**Por qué D:** Claude no tiene memoria del lado del servidor—cada llamada a la API es sin estado. Sin incluir el historial completo de conversación en el array `messages` de cada solicitud, Claude no tiene conocimiento de turnos anteriores. Las bases de datos vectoriales (A) y `session_id` (C) no son parte de la arquitectura de Claude; el desbordamiento de ventana de contexto (B) es imposible para intercambios de dos mensajes.

---

## Pregunta 65 (Escenario: Patrones de arquitectura de IA conversacional)

**Situación:** Después de una sesión de cocina de 40 minutos, la conversación alcanza 78,000 tokens. El historial incluye alergias, escalado de recetas, términos de cocina aclarados y discusión general. Debes reducir tokens preservando información importante.

**¿Qué enfoque equilibra mejor la preservación con la reducción de tokens?**

- A) Resumir todo el historial de conversación.
- B) Conservar solo los 20,000 tokens más recientes.
- C) Extraer datos estructurados críticos (alergias, cantidades, preferencias), resumir la discusión general y mantener los intercambios recientes literalmente. **[CORRECTA]**
- D) Almacenar la conversación completa externamente y recuperar partes relevantes mediante búsqueda semántica.

**Por qué C:** El enfoque híbrido preserva la información de mayor valor al menor costo. Los hechos críticos como alergias y cantidades de recetas se extraen en un bloque estructurado compacto (previniendo la pérdida de precisión que ocurre durante la resumición), la discusión general se resume, y los intercambios recientes se mantienen literalmente para la coherencia conversacional. Las opciones A y B arriesgan perder información dietética crítica; D es excesiva para una sola sesión de cocina.

---

## Pregunta 66 (Escenario: Patrones de arquitectura de IA conversacional)

**Situación:** Los usuarios reportan que durante conversaciones extendidas el asistente pierde el rastro de temas y preferencias anteriores. Tu implementación actual conserva solo los últimos 25 pares de mensajes.

**¿Cuál es la solución más efectiva?**

- A) Enfoque híbrido: resumir mensajes más antiguos mientras se mantienen los recientes literalmente. **[CORRECTA]**
- B) Búsqueda de similitud vectorial sobre el historial completo de conversación.
- C) Aumentar la ventana a 50 pares de mensajes.
- D) Resumir mensajes eliminados en cada turno y anteponer el resumen acumulado.

**Por qué A:** El enfoque híbrido aborda ambas dimensiones del problema: retener contexto reciente exacto (crítico para la coherencia conversacional) mientras se mantiene una representación comprimida de preferencias anteriores. Aumentar la ventana (C) simplemente retrasa el mismo problema. La búsqueda vectorial (B) puede perder contexto importante que no es semánticamente similar a la consulta actual.

---

## Pregunta 67 (Escenario: Patrones de arquitectura de IA conversacional)

**Situación:** Los usuarios reportan que la latencia aumenta y los costos suben cuando las conversaciones superan los 50 turnos.

**¿Cuál es la causa principal?**

- A) Todo el historial de conversación se incluye con cada solicitud a la API. **[CORRECTA]**
- B) El modelo genera respuestas progresivamente más largas.
- C) Las operaciones de base de datos se ralentizan a medida que crece el historial.
- D) El modelo construye un perfil de usuario interno que requiere más procesamiento.

**Por qué A:** La API de Claude es completamente sin estado—cada solicitud debe incluir el historial completo de conversación en el array `messages`. A medida que las conversaciones crecen, cada solicitud lleva más tokens, lo que aumenta directamente tanto la latencia de procesamiento como el costo. El modelo no mantiene ningún estado interno entre llamadas (D es falso).

---

## Pregunta 68 (Escenario: Patrones de arquitectura de IA conversacional)

**Situación:** Después de tres meses de sesiones semanales, el historial de conversación crece a 85,000 tokens. Cuando un usuario pregunta "¿Qué concluimos sobre el tema del aislamiento?", el asistente da respuestas genéricas en lugar de referenciar discusiones anteriores.

**¿Cuál es el enfoque más efectivo?**

- A) Truncamiento de ventana deslizante.
- B) Resumición progresiva capturando conclusiones clave.
- C) Embeddings semánticos con recuperación de intercambios relevantes. **[CORRECTA]**
- D) Agregar etiquetas XML estructuradas marcando conclusiones de discusión.

**Por qué C:** La búsqueda semántica sobre el historial de conversación es el único enfoque que escala a tres meses de discusión mientras puede sacar a la luz intercambios relevantes específicos a demanda. El truncamiento deslizante (A) descartaría la mayoría del historial. La resumición progresiva (B) comprime las discusiones en abstracciones que pierden las conclusiones específicas que los usuarios buscan.

---

## Pregunta 69 (Escenario: Patrones de arquitectura de IA conversacional)

**Situación:** Durante las pruebas de QA, Claude sigue las pautas del prompt del sistema durante los primeros 10–15 turnos, pero las respuestas posteriores se desvían. La conversación sigue dentro de los límites de tokens.

**¿Cuál es la mejor solución?**

- A) Mover las pautas de comportamiento al primer mensaje del usuario.
- B) Iniciar una nueva conversación después de 20 turnos.
- C) Insertar mensajes de rol de usuario reforzando las pautas en puntos de interrupción de la conversación. **[CORRECTA]**
- D) Usar validación post-respuesta para regenerar respuestas no conformes.

**Por qué C:** La inyección periódica de recordatorios de comportamiento combate directamente la deriva de instrucciones reestableciendo restricciones a intervalos regulares a medida que se acumula el historial. Mover las pautas al primer mensaje del usuario (A) reduce su autoridad. La validación post-respuesta (D) es correctiva en lugar de preventiva y añade latencia significativa.

---

## Pregunta 70 (Escenario: Patrones de arquitectura de IA conversacional)

**Situación:** Tu tutor de IA tiene un prompt del sistema de 2,800 tokens que define metodología de enseñanza y reglas de adaptación. Después de 12 turnos, el asistente comienza a ignorar los niveles de competencia.

**¿Cuál es la corrección más efectiva?**

- A) Inyectar recordatorios cada 4–5 turnos.
- B) Reemplazar reglas verbosas con ejemplos few-shot que demuestren adaptación por nivel de competencia. **[CORRECTA]**
- C) Colocar las reglas críticas al final del prompt del sistema.
- D) Evaluar respuestas y regenerar si el nivel de dificultad no coincide.

**Por qué B:** Un prompt del sistema de 2,800 tokens con reglas declarativas es vulnerable a la deriva porque las reglas abstractas requieren que el modelo razone sobre ellas en cada turno. Reemplazar reglas verbosas con ejemplos few-shot concretos que demuestran la adaptación correcta por nivel de competencia da al modelo patrones de comportamiento claros para seguir—esto se cumple más confiablemente a lo largo de muchos turnos que las instrucciones abstractas.

---

## Pregunta 71 (Escenario: Patrones de arquitectura de IA conversacional)

**Situación:** Tu asistente debe mantener un tono entusiasta, explicar su razonamiento y hacer preguntas aclaratorias. ¿Dónde deben definirse estas pautas de comportamiento?

**¿Dónde deben definirse estas pautas de comportamiento?**

- A) Antepuestas a cada mensaje del usuario.
- B) En el prompt del sistema. **[CORRECTA]**
- C) En el primer mensaje del asistente.
- D) En variables de entorno.

**Por qué B:** El prompt del sistema está específicamente diseñado para restricciones y pautas de comportamiento persistentes que aplican a lo largo de toda la conversación. Anteponer a cada mensaje del usuario (A) es sobrecarga redundante. El primer mensaje del asistente (C) es poco confiable porque el modelo puede desviarse de sus propias declaraciones anteriores. Las variables de entorno (D) no tienen efecto en el comportamiento del modelo.

---

## Pregunta 72 (Escenario: Patrones de arquitectura de IA conversacional)

**Situación:** Los usuarios reportan aperturas de respuesta repetitivas como "¡Claro!" y "¡Con gusto te ayudo!"

**¿Cuál es el enfoque más efectivo?**

- A) Anteponer un mensaje de asistente parcial con una apertura de respuesta directa. **[CORRECTA]**
- B) Reducir la configuración de temperatura.
- C) Post-procesar respuestas para eliminar saludos.
- D) Agregar instrucciones al prompt del sistema para evitar esas frases.

**Por qué A:** Prellenar la respuesta del asistente con el inicio de una respuesta directa previene los patrones de saludo a nivel de generación—el modelo continúa desde el prellenado en lugar de generar nuevas frases de apertura. Las instrucciones del prompt del sistema (D) pueden ayudar pero son menos confiables. El post-procesamiento (C) es una solución frágil. La temperatura (B) controla la aleatoriedad, no patrones de frases específicos.

---

## Pregunta 73 (Escenario: Patrones de arquitectura de IA conversacional)

**Situación:** Un webhook notifica a tu sistema que el paquete de un usuario ha sido enviado mientras el usuario está chateando activamente. Quieres que el asistente incorpore esto naturalmente en la siguiente respuesta.

**¿Cuál es el mejor enfoque?**

- A) Agregar el estado de envío al prompt del sistema.
- B) Enviar un mensaje sintético de usuario inmediato.
- C) Forzar al asistente a llamar a una herramienta de estado en cada turno.
- D) Anteponer la actualización de estado como prefijo al siguiente mensaje del usuario. **[CORRECTA]**

**Por qué D:** Prefijar la actualización de estado al siguiente mensaje del usuario inyecta contexto en tiempo real en un límite de conversación natural sin interrumpir el flujo. Modificar el prompt del sistema (A) requiere reconstruir la sesión. Un mensaje sintético de usuario (B) puede romper el flujo natural del diálogo. Forzar una llamada de herramienta en cada turno (C) es costoso cuando los eventos son raros.

---

## Pregunta 74 (Escenario: Patrones de arquitectura de IA conversacional)

**Situación:** Los usuarios frecuentemente envían solicitudes como "Reserva un lugar para la fiesta." El asistente hace 4+ preguntas aclaratorias, causando un 35% de abandono.

**¿Qué enfoque mejora mejor el equilibrio?**

- A) Proceder con valores predeterminados ocultos.
- B) Hacer todas las preguntas aclaratorias en un mensaje compuesto.
- C) Declarar suposiciones explícitamente y proceder invitando correcciones. **[CORRECTA]**
- D) Usar un formulario de admisión estructurado.

**Por qué C:** Declarar suposiciones explícitamente y proceder le da al usuario una respuesta inmediata y útil mientras preserva su capacidad de corregir suposiciones incorrectas. Los valores predeterminados ocultos (A) dejan al usuario sin saber qué se asumió. Una lista de preguntas compuesta (B) sigue demandando esfuerzo inicial del usuario. Un formulario estructurado (D) agrega más fricción, no menos.

---

## Pregunta 75 (Escenario: Patrones de arquitectura de IA conversacional)

**Situación:** Tu asistente usa un prompt del sistema con persona de contratista. Los turnos iniciales siguen las reglas, pero para el turno 7 el asistente da consejos genéricos. La longitud de conversación es solo 2,500 tokens.

**¿Cuál es la causa más probable?**

- A) Los prompts del sistema solo establecen el comportamiento inicial.
- B) La atención del modelo se debilita a medida que se acumulan los turnos.
- C) Las respuestas acumuladas del asistente diluyen la influencia del prompt del sistema. **[CORRECTA]**
- D) El prompt del sistema solo se envía una vez.

**Por qué C:** A medida que las respuestas del asistente se acumulan en el historial de conversación, la proporción de texto que refleja las restricciones de comportamiento del prompt del sistema disminuye en relación al cuerpo creciente de contenido generado por el asistente. El modelo cada vez más sigue el patrón de sus propias salidas anteriores en lugar de las instrucciones del prompt del sistema, compounding la deriva incluso en longitudes de token cortas.

---

## Pregunta 76 (Escenario: Patrones de arquitectura de IA conversacional)

**Situación:** Los usuarios hacen solicitudes vagas como "¿Puedes ayudar con el informe?" El asistente responde preguntando múltiples preguntas (¿qué informe? ¿qué ayuda? ¿cuál es el plazo?), causando un 40% de abandono.

**¿Cuál es la mejor solución?**

- A) Hacer suposiciones razonables, declararlas explícitamente y ofrecer ajustes. **[CORRECTA]**
- B) Clasificar la ambigüedad con un modelo más pequeño antes de responder.
- C) Usar interpretaciones predefinidas sin declarar suposiciones.
- D) Limitar al asistente a una pregunta aclaratoria por turno.

**Por qué A:** Proceder con suposiciones declaradas razonables elimina el intercambio de ida y vuelta por completo mientras mantiene al usuario informado y en control. Las interpretaciones silenciosas predefinidas (C) confunden a los usuarios cuando la respuesta no coincide con su intención. Un límite de una pregunta (D) sigue requiriendo turnos de ida y vuelta. Un modelo de clasificación más pequeño (B) agrega latencia y complejidad de infraestructura sin resolver el problema central de UX.

---

# Ejercicios prácticos

## Ejercicio 1: Revisión de agentes y selección de herramientas

**Objetivo:** Agentive loops, `stop_reason`, selección de herramientas basada en descripción.

**Escenario:** Agente de soporte al cliente que maneja retornos y disputas de facturas usando herramientas: `get_customer`, `lookup_order`, `process_refund`, `escalate_to_human`.

**Tareas:**
1. Implementar ciclo agente básico: detectar `stop_reason`, ejecutar herramientas, añadir resultados
2. Problema: modelo elige `escalate_to_human` inmediatamente en lugar de `get_customer` primero. Mejorar descripciones de herramientas.
3. Simular fallo de herramienta (timeout en `lookup_order`), manejar gracefully
4. Probar con escenarios: cliente solicita devolución vs cliente pide hablar con gerente

**Dominios:** 1 (Arquitectura de agentes), 2 (Diseño de herramientas)

---

## Ejercicio 2: Configuración de proyecto para Claude Code

**Objetivo:** CLAUDE.md, reglas con `paths`, skills, MCP.

**Tareas:**
1. Crear jerarquía CLAUDE.md: convenciones del proyecto que se aplican a todos
2. `.claude/rules/` con rules específicas: uno para API files, uno para tests (con glob patterns)
3. Crear skill `/review` que use `context: fork` para análisis de código
4. Configurar MCP en `.mcp.json` con variables de entorno para GitHub y Jira
5. Validar que diferentes usuarios del proyecto obtienen la misma configuración pero pueda tener personalizaciones en `~/.claude/`

**Dominios:** 3 (Configuración Claude Code), 2 (Integración MCP)

---

## Ejercicio 3: Pipeline de extracción estructurada de datos

**Objetivo:** JSON-schemas, tool_use para salida estructurada, ciclos validación/reintento, Message Batches.

**Tareas:**
1. Definir herramienta de extracción con JSON-schema (required/optional, enums con "other", nullable)
2. Implementar ciclo validación: upon error -- reintentar con documento, extracción errónea, error específico
3. Escribir ejemplos few-shot para documentos con diferentes estructuras
4. Procesamiento batch: 100 documentos, manejo de fallos por `custom_id`
5. Routing a humano: confidence scores por campo, análisis por tipo de documento

**Dominios:** 4 (Ingeniería de prompts), 5 (Contexto y confiabilidad)

---

## Ejercicio 4: Pipeline multiagente con síntesis

**Objetivo:** Orquestación de agentes, propagación de errores, provenance, síntesis.

**Tareas:**
1. Coordinador con 2+ subagentes: búsqueda web, análisis de documentos
2. Contexto explícito en prompts de subagentes
3. Salida estructurada de subagentes: claim, source URL, fecha, confianza
4. Simular timeout: coordinador recibe partial results, continúa
5. Conflicto de datos: dos fuentes con valores diferentes -- preservar ambos con atribución
6. Síntesis final con anotaciones de cobertura (secciones COMPLETAMENTE CUBIERTAS vs PARCIALMENTE)

**Dominios:** 1 (Arquitectura de agentes), 2 (Herramientas MCP), 5 (Contexto y confiabilidad)

---

# Apéndice: Tecnologías y conceptos

| Tecnología | Aspectos clave |
|---|---|
| **Claude Agent SDK** | AgentDefinition, ciclos agentes, `stop_reason`, hooks (PostToolUse), generación de subagentes mediante Task, `allowedTools` |
| **Model Context Protocol (MCP)** | Servidores MCP, herramientas, recursos, `isError`, descripciones de herramientas, `.mcp.json`, variables de entorno |
| **Claude Code** | Jerarquía CLAUDE.md, `.claude/rules/` con glob-patterns, `.claude/commands/`, `.claude/skills/` con SKILL.md, modo planificación, `/compact`, `--resume`, `fork_session` |
| **Claude Code CLI** | `-p` / `--print` para modo no interactivo, `--output-format json`, `--json-schema` |
| **Claude API** | `tool_use` con JSON-schemas, `tool_choice` ("auto"/"any"/fuerza), `stop_reason`, `max_tokens`, prompts del sistema |
| **Message Batches API** | Ahorro del 50%, ventana hasta 24 horas, `custom_id`, sin tool calling multi-turn |
| **JSON Schema** | Required vs optional, campos nullable, tipos enum, `"other"` + detail, modo estricto |
| **Pydantic** | Validación de estructura, validadores personalizados, auto-generación de schema, ciclos validación/reintento |
| **Few-shot prompting** | 2-4 ejemplos, casos ambiguos, formatos de salida, criterios de severidad |
| **Provenance** | Conservar afirmación -> fuente, manejar conflictos, incluir fechas |
| **Escalada** | Desencadenantes confiables, transmisiones estructuradas, confidence scores por campo |
| **Manejo de errores** | Categorías de errores, errores estructurados, partial failures, anotaciones de cobertura |

---

# Temas fuera del alcance

Los siguientes temas **NO** aparecerán en el examen:

- Fine-tuning o entrenamiento de modelos personalizados
- Autenticación, facturación o gestión de cuenta
- Despliegue de servidores MCP
- Arquitectura interna de Claude
- Constitutional AI o RLHF
- Streaming API o rate limiting
- Configuraciones de nube específicas

---

# Recomendaciones para preparación

1. **Crea un agente con Claude Agent SDK** -- ciclo completo con llamadas herramientas y manejo errores
2. **Configura Claude Code para proyecto real** -- CLAUDE.md jerárquico con rules path-specific
3. **Diseña herramientas MCP** -- descripciones claras, errores estructurados
4. **Construye pipeline extracción datos** -- JSON-schemas, validación/reintento, batch processing
5. **Practica ingeniería prompts** -- few-shot ejemplos, criterios explícitos
6. **Estudia gestión contexto** -- scratchpad files, delegación subagentes
7. **Entiende escalada y human-in-the-loop** -- criterios, procesos
8. **Haz examen de prueba** antes del real

---

**Fin de la Guía de Estudio**

Esta guía proporciona una base sólida para el examen Claude Certified Architect -- Foundations. Revisa los dominios, practica con los ejercicios y asegúrate de entender los antipatrones además de los patrones correctos.

¡Buena suerte en tu examen!

---

<!-- claude-guides-cta -->
> **Practica en línea:** preguntas de práctica gratuitas y exámenes cronometrados para las cinco certificaciones de Claude en [claude-guides.com](https://claude-guides.com/es/) · [test práctico de 60 preguntas](https://claude-guides.com/practice/?lang=es#/ccar-f-practical)
