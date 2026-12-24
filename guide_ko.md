# Claude Certified Architect — Foundations Certification

## 학습 가이드(공식 시험 가이드 기반)

<!-- claude-guides-cta -->
> **온라인으로 연습하기:** Claude 인증 시험 5종 모두를 위한 무료 연습 문제와 시간 제한 모의고사: [claude-guides.com](https://claude-guides.com/ko/?utm_source=github&utm_medium=study_guide&utm_campaign=guide_ko)

---

## 소개

**Claude Certified Architect — Foundations** 인증은 실무에서 Claude 기반 솔루션을 설계하고 구현할 때 필요한 trade-off를 판단할 수 있는지 평가합니다. 시험 범위는 Claude Code, Claude Agent SDK, Claude API, Model Context Protocol(MCP)처럼 Claude로 프로덕션 애플리케이션을 만들 때 자주 쓰는 핵심 기술입니다.

시험 문제는 고객 지원 Agentic 시스템 구축, multi-agent research pipeline 설계, Claude Code의 CI/CD 통합, 개발자 생산성 tool 생성, 비정형 문서에서 structured data extraction 등 실제 업무 시나리오를 기반으로 합니다.

---

## 대상 응시자

권장 응시자는 Claude 기반 프로덕션 애플리케이션을 설계하고 출시해 본 **솔루션 아키텍트**입니다. 아래 영역에서 최소 6개월 이상 실무 경험이 있으면 가장 적합합니다.

- **Claude Agent SDK** — multi-agent orchestration, subagent 위임, tool 통합, 수명 주기 hook
- **Claude Code** — CLAUDE.md, MCP 서버, Agent Skills, 계획 모드
- **Model Context Protocol(MCP)** — backend 통합을 위한 tool과 resource
- **Prompt Engineering** — JSON schema, few-shot 예시, 데이터 extraction template
- **context window** — 긴 문서 처리, multi-agent context 전달
- **CI/CD pipeline** — 자동 코드 리뷰, 테스트 생성
- **escalation과 안정성** — 오류 처리, human-in-the-loop

---

## 시험 형식

| 항목 | 값 |
|---|---|
| 문제 유형 | 객관식(4개 중 정답 1개) |
| 채점 | 100-1000점 척도, 합격 점수 **720점** |
| 오답 감점 | 없음(모든 문제에 답하세요!) |
| 시나리오 | 가능한 6개 중 4개(무작위 선택) |

---

## 시험 내용: 5개 도메인

| 도메인 | 비중 |
|---|---|
| 1. Agent architecture와 orchestration | **27%** |
| 2. tool 설계와 MCP 통합 | **18%** |
| 3. Claude Code 구성과 workflow | **20%** |
| 4. Prompt Engineering과 structured output | **20%** |
| 5. context 관리와 안정성 | **15%** |

---

## 시험 시나리오

### 시나리오 1: 고객 지원 Agent
Claude Agent SDK를 사용해 반품, 청구 분쟁, 계정 문제를 처리하는 Agent를 구축합니다. Agent는 MCP tool(`get_customer`, `lookup_order`, `process_refund`, `escalate_to_human`)를 사용합니다. 목표는 적절한 escalation과 함께 80% 이상의 첫 문의 해결률을 달성하는 것입니다.

### 시나리오 2: Claude Code를 사용한 코드 생성
Claude Code를 사용해 코드 생성, 리팩터링, 디버깅, 문서화를 가속합니다. 이를 사용자 지정 슬래시 명령과 CLAUDE.md 구성에 통합하고, 언제 계획 모드를 사용해야 하는지 이해해야 합니다.

### 시나리오 3: Multi-Agent Research System
Coordinator Agent가 웹 research, 문서 분석, 종합, 보고서 생성에 특화된 subagent에게 작업을 위임합니다. 시스템은 citation이 포함된 완전한 보고서를 생성해야 합니다.

### 시나리오 4: 개발자 생산성 tool
Agent가 엔지니어가 낯선 코드베이스를 탐색하고, boilerplate 코드를 생성하며, 반복 작업을 자동화하도록 돕습니다. built-in tool(Read, Write, Bash, Grep, Glob)와 MCP 서버를 사용합니다.

### 시나리오 5: 지속적 통합을 위한 Claude Code
자동 코드 리뷰, 테스트 생성, 풀 리퀘스트 피드백을 위해 Claude Code를 CI/CD pipeline에 통합합니다. prompt는 false positive를 최소화하도록 설계해야 합니다.

### 시나리오 6: structured data extraction
시스템이 비정형 문서에서 정보를 extraction하고, JSON schema로 출력을 validation하며, 높은 accuracy를 유지합니다. 엣지 케이스를 올바르게 처리해야 합니다.

---

# 공식 문서

| resource | URL |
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

# PART I: 이론 기초

이 파트에서는 시험에 필요한 이론을 기술과 개념 중심으로 정리합니다. 시험 도메인 순서 그대로 나열하기보다, 실제로 이해해야 할 주제별로 묶어 두었습니다. 이렇게 보면 각 개념이 어디에 쓰이는지 더 쉽게 연결할 수 있습니다.

---

# 1장: Claude API — 모델 상호작용의 기초

> 문서: [Messages API](https://platform.claude.com/docs/en/api/messages) | [Prompt Engineering](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/overview)

## 1.1 API 요청 구조

Claude API는 요청을 보내고 응답을 받는 방식으로 동작합니다. Messages API 요청의 기본 구성은 다음과 같습니다.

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

**핵심 필드:**
- `model` — 모델 선택(`claude-opus-5-6`, `claude-sonnet-5-6`, `claude-haiku-5-5`)
- `max_tokens` — 응답의 최대 token 수
- `system` — system prompt(모델 동작 정의)
- `messages` — 대화 기록(일관성을 유지하려면 **전체 기록을 보내야 함**)
- `tools` — 사용 가능한 tool 정의
- `tool_choice` — tool 선택 전략

## 1.2 메시지 역할

`messages` 배열에는 두 가지 대화 역할과 한 가지 지시 역할이 있습니다.
- `user` — 사용자 메시지. tool 결과도 포함됩니다(별도의 `tool` 역할이 아니라 `user` 역할 메시지 안의 `tool_result` 콘텐츠 블록으로 전송됨)
- `assistant` — 모델 응답(기록을 보낼 때 포함), tool 사용 요청(`tool_use` 콘텐츠 블록)도 포함됨
- `system` — 최상위 `system` 필드로 설정하거나(첫 번째 turn부터 적용), `messages` 안에 `{"role": "system", ...}`로 인라인 삽입할 수 있습니다(그 시점부터 적용되며, 아래의 배치 규칙을 따릅니다)

tool 결과는 `"tool"` 역할 메시지로 전송되지 않습니다. `user` 역할 메시지로 전송되며, 그 content에 `tool_result` 콘텐츠 블록이 포함됩니다.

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

`system`은 최상위 `system` 파라미터뿐 아니라 `messages` 배열 안에 역할로 직접 나타날 수도 있습니다. 이는 최상위 `system` 필드의 캐시된 prefix를 무효화하지 않으면서 대화 중간에 지시를 추가하기 위한 것입니다. 여기에는 다음과 같은 배치 규칙이 있습니다.
- `user` turn(`tool_result` 블록이 있는 turn 포함) 또는 서버 tool 사용으로 끝나는 `assistant` turn 바로 뒤에 와야 합니다.
- `assistant` turn 앞에 오거나 배열의 마지막 항목이어야 합니다.
- `tool_use` 블록과 그에 대응하는 `tool_result` 사이에 위치할 수 없습니다 — 그렇게 하면 400 오류가 반환됩니다.
- 이후에 오는 `system` 메시지(대화 중간에 삽입된 것 포함)는 이전 메시지 및 이후 turn에 대한 최상위 `system` 필드보다 우선합니다.

**중요:** API를 호출할 때마다 **전체 대화 기록**을 함께 보내야 합니다. Claude는 요청 사이의 상태를 서버에 저장하지 않으므로, 각 호출은 독립적으로 처리됩니다.

## 1.3 응답의 `stop_reason` 필드

Claude API 응답에는 모델이 왜 응답 생성을 멈췄는지 알려 주는 `stop_reason`이 포함됩니다.

| 값 | 설명 | 조치 |
|---|---|---|
| `"end_turn"` | 모델이 응답을 완료함 | 결과를 사용자에게 표시 |
| `"tool_use"` | 모델이 tool 호출을 원함 | tool을 실행하고 결과 반환 |
| `"max_tokens"` | token 한도 도달 | 응답이 잘렸으므로 한도를 늘려야 할 수 있음 |
| `"stop_sequence"` | 중지 시퀀스를 만남 | 애플리케이션 로직에 따라 처리 |
| `"pause_turn"` | 오래 실행되는 서버 tool이 turn을 일시 중지함 | 응답을 그대로 다시 보내 Claude가 계속하게 함 |
| `"refusal"` | 안전 분류기가 요청을 거부함 | 같은 입력으로 재시도하지 말고 `stop_details` 확인 |
| `"model_context_window_exceeded"` | context window가 가득 참 | context를 줄이거나 summary한 뒤 계속 |

Agentic 시스템에서는 특히 `"tool_use"`와 `"end_turn"`이 중요합니다. Agent 루프를 계속 돌릴지, 최종 응답으로 종료할지를 이 값으로 판단합니다.

## 1.4 system prompt

system prompt는 모델에게 역할, 제약, 동작 방식을 알려 주는 상위 지시사항입니다. 특징은 다음과 같습니다.
- `messages` 배열의 일부가 아니며 `system` 필드에 별도로 전달됨
- 사용자 메시지보다 우선순위가 높음
- 한 번 로드되어 대화 전체에 적용됨
- 역할, 제약, 출력 형식을 정의하는 데 사용됨

**시험에서 중요한 점:** system prompt의 표현이 특정 tool 사용을 과하게 유도할 수 있습니다. 예를 들어 "항상 고객을 확인하라"라고 쓰면, 실제로 필요하지 않은 상황에서도 모델이 `get_customer`를 호출할 가능성이 높아집니다.

## 1.5 context window

context window는 모델이 한 번에 볼 수 있는 전체 입력 크기입니다. token 기준으로 계산되며, 여기에 포함되는 항목은 다음과 같습니다.
- system prompt
- 전체 메시지 기록
- tool 정의
- tool 결과

**주요 context window 문제:**

1. **중간 손실 효과:** 긴 입력에서는 시작과 끝의 정보가 비교적 잘 반영되지만, 중간에 있는 세부사항은 놓칠 수 있습니다. 중요한 정보는 입력의 앞이나 뒤쪽에 모아 두는 편이 좋습니다.

2. **tool 결과 누적:** tool을 호출할 때마다 결과가 context에 추가됩니다. 예를 들어 tool이 40개 필드를 반환하지만 실제로 필요한 필드가 5개뿐이라면, 나머지는 context를 낭비하게 됩니다.

3. **점진적 summary:** 대화 기록을 압축하다 보면 숫자, 백분율, 날짜 같은 정확한 값이 빠지거나 "대략", "거의", "몇 개"처럼 흐려질 수 있습니다.

---

# 2장: tool과 `tool_use`

> 문서: [Tool Use](https://platform.claude.com/docs/en/agents-and-tools/tool-use/overview)

## 2.1 `tool_use`란 무엇인가

`tool_use`는 Claude가 외부 함수를 호출하도록 요청하는 메커니즘입니다. 모델이 직접 코드를 실행하는 것은 아닙니다. Claude는 구조화된 tool 호출 요청을 만들고, 애플리케이션 코드가 그 요청을 실행한 뒤 결과를 다시 Claude에 전달합니다.

## 2.2 tool 정의

각 tool은 JSON schema를 사용해 정의됩니다.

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

**tool 설명에서 중요한 점:**

1. **tool 선택은 대부분 설명에 좌우됩니다.** LLM은 tool 설명을 읽고 어떤 tool을 쓸지 고릅니다. "고객 정보를 검색함"처럼 짧은 설명만 있으면, 비슷한 tool이 있을 때 쉽게 혼동합니다.

2. **설명에 포함할 내용:**
   - tool이 수행하는 일과 반환하는 내용
   - 입력 형식과 예시 값
   - 엣지 케이스와 제약
   - 이 tool을 유사한 대안 대신 사용해야 하는 시점

3. tool 간 설명이 같거나 많이 겹치지 않게 하세요. `analyze_content`와 `analyze_document`의 설명이 거의 같으면 모델은 둘을 구분하기 어렵습니다.

4. **built-in tool vs MCP tool:** Agent는 비슷한 기능이라면 MCP tool보다 built-in tool(Read, Grep)을 먼저 고를 수 있습니다. MCP tool을 쓰게 하려면 built-in tool로는 얻을 수 없는 고유 데이터, 추가 context, 구체적인 장점을 설명에 명시해야 합니다.

## 2.3 `tool_choice` 매개변수

`tool_choice`는 모델이 tool을 어떻게 사용할지 제어하는 옵션입니다.

| 값 | 동작 | 사용 시점 |
|---|---|---|
| `{"type": "auto"}` | 모델이 tool을 호출할지, 텍스트로 답할지 직접 결정 | 대부분의 경우 기본값 |
| `{"type": "any"}` | 모델이 **반드시** 어떤 tool이든 호출해야 함 | structured output이 꼭 필요할 때 |
| `{"type": "tool", "name": "extract_metadata"}` | 모델이 **반드시** 지정된 tool을 호출해야 함 | 첫 단계나 실행 순서를 강제해야 할 때 |

**중요 시나리오:**
- `tool_choice: "any"` + 여러 extraction tool → 모델이 가장 적합한 tool을 선택하지만, 여전히 structured output을 얻을 수 있음
- 강제 선택 → 특정 첫 동작을 보장해야 할 때(예: 보강 전에 `extract_metadata` 실행)
- `{"type": "none"}` → tool은 정의된 채로 남지만 모델은 텍스트로 답함

> **참고(최신 문서):** 시험은 위와 같이 `auto`, `any`, 강제 선택을 다룹니다. 최신 모델(Claude Opus 5.6/5.5, Sonnet 5.6/5.5, Fable 5.2/5.1)에서는 API가 `any`와 강제 `tool`을 400 오류로 거부하며, 이 모델들에서 structured output을 보장하려면 `strict: true` tool이나 `output_config.format`을 사용합니다.

## 2.4 structured output을 위한 JSON schema

JSON schema와 함께 `tool_use`를 사용하는 것이 Claude에서 structured output을 얻는 **가장 신뢰할 수 있는** 방법입니다. tool에 `strict: true`를 지정하면(또는 `output_config.format`으로 JSON output을 사용하면) 이 방식은 다음과 같습니다.
- 문법적으로 유효한 JSON을 보장함(누락된 중괄호나 trailing comma가 없음)
- 필요한 구조를 강제함(필수 필드가 반드시 포함됨)
- 의미적 정확성은 **보장하지 않음**(값은 여전히 틀릴 수 있음)

**schema 설계 — 핵심 원칙:**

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

**schema 설계 규칙:**
1. **필수 vs 선택:** 정보가 항상 존재할 때만 필수 필드로 지정합니다. 원본에 없는 정보를 필수로 만들면 모델이 값을 억지로 채울 수 있습니다.
2. **Nullable 필드:** 없을 수 있는 정보에는 `"type": ["string", "null"]`을 사용합니다. 이렇게 하면 모델이 환각으로 값을 만들기보다 `null`을 반환할 수 있습니다.
3. **`"other"`가 있는 enum:** 미리 정의한 범주에 맞지 않는 데이터를 버리지 않도록 `"other"`와 세부 설명 필드를 함께 둡니다.
4. **Enum `"unclear"`:** 모델이 확실히 분류할 수 없는 경우를 위해 `"unclear"`를 둡니다. 틀린 범주를 자신 있게 고르는 것보다 정직하게 불확실성을 표시하는 편이 낫습니다.

## 2.5 구문 오류 vs 의미 오류

| 오류 유형 | 예 | 완화 방법 |
|---|---|---|
| **구문** | 유효하지 않은 JSON, 잘못된 필드 타입 | JSON schema를 사용한 `tool_use`(제거 가능) |
| **의미** | 합계가 맞지 않음, 값이 잘못된 필드에 있음, 환각 | validation 검사, 피드백을 포함한 retry, 자기 교정 |

---

# 3장: Claude Agent SDK — Agentic 시스템 구축

> 문서: [Agent SDK](https://code.claude.com/docs/en/agent-sdk/overview) | [Hooks](https://code.claude.com/docs/en/agent-sdk/hooks) | [Subagents](https://code.claude.com/docs/en/agent-sdk/subagents) | [Sessions](https://code.claude.com/docs/en/agent-sdk/sessions)

## 3.1 Agentic 루프란 무엇인가

Agentic 루프는 모델이 답변만 생성하는 대신, 필요한 tool을 호출하면서 작업을 진행하게 만드는 기본 패턴입니다.

```
1. tool과 함께 Claude에 요청 전송
2. 응답 수신
3. stop_reason 확인:
   - "tool_use" -> tool 실행, 결과를 기록에 추가, 1단계로 돌아감
   - "end_turn" -> 작업 완료, 결과를 사용자에게 표시
4. 완료될 때까지 반복
```

**모델 주도 방식입니다:** Claude는 현재 context와 이전 tool 결과를 보고 다음에 어떤 tool을 호출할지 결정합니다. 미리 정해 둔 순서대로만 움직이는 하드코딩된 의사결정 트리와는 다릅니다.

**안티패턴(피해야 함):**
- 완료 여부를 감지하기 위해 assistant 텍스트를 parsing함("Task completed")
- 임의의 반복 한도(예: `max_iterations=5`)를 기본 중지 조건으로 사용함
- assistant가 텍스트 콘텐츠를 생성했는지를 완료 신호로 확인함

**올바른 접근:** 유일하게 신뢰할 수 있는 완료 신호는 `stop_reason == "end_turn"`입니다.

## 3.2 `AgentDefinition` 구성

`AgentDefinition`은 Claude Agent SDK의 Agent 구성 객체입니다.

```python
customer_support_agent = AgentDefinition(
    description="Handles customer requests for returns and order issues",
    prompt="You are a customer support agent...",
    tools=["mcp__support__get_customer", "mcp__support__lookup_order",
           "mcp__support__process_refund", "mcp__support__escalate_to_human"],
)
options = ClaudeAgentOptions(agents={"customer_support": customer_support_agent})
```

**핵심 매개변수:**
- `description` — Agent의 식별자와 설명
- `prompt` — 지시사항을 담은 system prompt
- `tools` — 허용된 tool 목록(최소 권한 원칙)

## 3.3 허브 앤 스포크: Coordinator와 subagent

multi-agent architecture는 보통 허브 앤 스포크 구조로 설계합니다.

```
         Coordinator
        /     |      \
   Subagent1  Subagent2  Subagent3
    (search)   (analysis)   (synthesis)
```

**Coordinator의 책임:**
- 작업을 하위 작업으로 분해
- 필요한 subagent 결정(동적 선택)
- subagent에게 작업 위임
- 결과 집계와 validation
- 오류와 retry 처리
- 사용자에게 결과 전달

**핵심 원칙: subagent의 context는 격리됩니다.**
- subagent는 Coordinator의 대화 기록을 자동으로 상속하지 않음
- 필요한 모든 context는 subagent prompt에 **명시적으로 전달**해야 함
- subagent는 호출 간에 memory를 공유하지 않음
- 관찰 가능성과 오류 제어를 위해 모든 통신은 Coordinator를 통해 흐르게 함

## 3.4 subagent 생성을 위한 `Task` tool

subagent는 `Task` tool을 통해 생성됩니다.

> **참고(최신 문서):** Claude Code v2.1.63에서 이 tool의 이름이 `Agent`로 바뀌었고, Agent SDK도 `Agent`를 사용합니다. 시험 가이드는 여전히 `Task`라고 부르므로 시험에서는 이 이름이 나온다고 생각하세요.

```python
# The coordinator's allowedTools must include "Agent" ("Task" in the exam guide and before Claude Code v2.1.63)
options = ClaudeAgentOptions(
    allowed_tools=["Agent", "mcp__support__get_customer"],
    agents={"customer_support": customer_support_agent},
)
```

**명시적 context 전달은 필수입니다:**

```
# Bad: the subagent has no context
Task: "Analyze the document"

# Good: full context in the prompt
Task: "Analyze the following document.
Document: [full document text]
Prior search results: [web search results]
Output format requirements: [schema]"
```

**병렬 생성:** Coordinator는 한 번의 응답에서 여러 `Task`를 호출할 수 있습니다. 이 경우 subagent들은 병렬로 실행됩니다.

```
# One coordinator response contains:
Task 1: "Search for articles about X"
Task 2: "Analyze document Y"
Task 3: "Search for articles about Z"
# All three run concurrently
```

## 3.5 Agent SDK의 hook

hook은 Agent 수명 주기의 특정 지점에서 호출을 가로채거나 결과를 변환하는 데 사용됩니다.

**PostToolUse**는 tool 결과가 모델에 제공되기 전에 이를 가로챕니다.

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

**발신 호출 가로채기 hook**은 정책을 위반하는 동작을 차단합니다.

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

**핵심 차이: hook vs prompt 지시사항**

| 속성 | hook | prompt 지시사항 |
|---|---|---|
| 보장 | **결정적**(100%) | **확률적**(>90%, 100%는 아님) |
| 사용 시점 | 중요한 비즈니스 규칙, 금융 작업, compliance | 일반 선호사항, 권장사항, 형식 지정 |
| 예 | 500달러 초과 환불 차단 | "escalation 전에 해결을 시도하라" |

**규칙:** 실패가 금융, 법률, 안전상 결과를 초래한다면 prompt가 아니라 hook을 사용하세요.

# 4장: Model Context Protocol(MCP)

> 문서: [MCP](https://modelcontextprotocol.io/) | [Tools](https://modelcontextprotocol.io/specification/2026-07-28/server/tools) | [Resources](https://modelcontextprotocol.io/specification/2026-07-28/server/resources) | [Servers](https://modelcontextprotocol.io/docs/learn/server-concepts)

## 4.1 MCP란 무엇인가

Model Context Protocol(MCP)은 Claude가 외부 시스템과 연결될 수 있도록 만든 개방형 프로토콜입니다. MCP에서 다루는 기본 resource 유형은 세 가지입니다.

1. **tool** — Agent가 동작을 수행하기 위해 호출할 수 있는 함수(CRUD 작업, API 호출, 명령 실행)
2. **resource** — Agent가 context를 위해 읽을 수 있는 데이터(문서, 데이터베이스 schema, 콘텐츠 카탈로그)
3. **prompt** — 일반 작업을 위한 사전 정의 prompt template

## 4.2 MCP 서버

MCP 서버는 MCP 프로토콜을 구현하고 tool/resource를 제공하는 프로세스입니다. 서버를 연결하면 Claude는 다음과 같이 동작할 수 있습니다.
- 모든 tool이 자동으로 발견됨
- 연결된 모든 서버의 tool을 한 번에 사용할 수 있음
- tool 설명이 모델의 사용 방식을 결정함

## 4.3 MCP 서버 구성

**프로젝트 구성(`.mcp.json`)** — 팀 사용 목적:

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

**핵심 사항:**
- `.mcp.json`은 프로젝트 루트에 저장되고 버전 관리됨
- 환경 변수(`${GITHUB_TOKEN}`)를 비밀값에 사용하며 token 자체는 커밋하지 않음
- Atlassian 서버(Jira, Confluence)는 파일에 token이 필요 없음: 각자 `/mcp`에서 OAuth로 로그인
- 모든 프로젝트 기여자가 사용할 수 있음

**사용자 구성(`~/.claude.json`)** — 개인/실험용 서버:
- 사용자의 홈 디렉터리에 저장됨
- 버전 관리를 통해 공유되지 않음
- 개인 실험과 테스트에 적합함

**서버 선택:**
- 표준 통합(Jira, GitHub, Slack)에는 기존 커뮤니티 MCP 서버를 선호
- 고유한 팀별 workflow에만 자체 서버 구축

## 4.4 MCP의 `isError` 플래그

MCP tool에서 오류가 발생하면 응답에 `isError: true`를 포함합니다. 이 값은 Agent에게 "이번 tool 호출은 실패했다"는 신호를 줍니다.

**structured error(좋음):**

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

**일반 오류(안티패턴):**

```json
{
  "isError": true,
  "content": [{"type": "text", "text": "Operation failed"}]
}
```

일반 오류만 반환하면 Agent가 다음 행동을 판단하기 어렵습니다. retry해야 하는지, 쿼리를 바꿔야 하는지, 아니면 escalation해야 하는지 알 수 없기 때문입니다.

## 4.5 MCP resource

resource는 Agent가 어떤 동작을 실행하지 않고도 context를 얻기 위해 읽을 수 있는 데이터입니다.

- 콘텐츠 카탈로그(예: 모든 프로젝트 작업 목록, 계층형 내비게이션)
- 데이터베이스 schema(데이터 구조 이해)
- 문서(API 참조, 내부 가이드)
- 이슈/작업 summary

**resource의 장점:** Agent가 어떤 데이터가 있는지 알아내기 위해 불필요한 탐색 tool 호출을 반복하지 않아도 됩니다. resource는 바로 참고할 수 있는 "지도" 역할을 합니다.

---

# 5장: Claude Code — 구성과 workflow

> 문서: [Claude Code](https://code.claude.com/docs/en/overview) | [Memory / CLAUDE.md](https://code.claude.com/docs/en/memory) | [Skills](https://code.claude.com/docs/en/skills) | [MCP](https://code.claude.com/docs/en/mcp) | [Hooks](https://code.claude.com/docs/en/hooks) | [Sub-agents](https://code.claude.com/docs/en/sub-agents) | [GitHub Actions](https://code.claude.com/docs/en/github-actions) | [Headless](https://code.claude.com/docs/en/headless)

## 5.1 CLAUDE.md 계층

CLAUDE.md는 Claude Code가 따라야 할 지시사항을 담는 파일입니다. 지시사항은 세 계층으로 나뉩니다.

```
1. 사용자 수준: ~/.claude/CLAUDE.md
   - 해당 사용자에게만 적용
   - VCS를 통해 공유하지 않음
   - 개인 선호사항과 작업 스타일

2. 프로젝트 수준: .claude/CLAUDE.md 또는 루트 CLAUDE.md
   - 모든 프로젝트 기여자에게 적용
   - VCS로 관리
   - 코딩 표준, 테스트 표준, architecture 결정

3. 디렉터리 수준: 하위 디렉터리의 CLAUDE.md
   - 해당 디렉터리의 파일을 작업할 때 적용
   - 코드베이스의 해당 부분에 특화된 규칙
```

**자주 하는 실수:** 새 팀원이 프로젝트 지시사항을 적용받지 못하는 경우가 있습니다. 보통 지시사항을 프로젝트의 `.claude/CLAUDE.md`가 아니라 개인 홈 디렉터리의 `~/.claude/CLAUDE.md`에 넣었기 때문입니다.

## 5.2 `@path` 문법(파일 가져오기)

CLAUDE.md에서는 `@path`로 다른 파일을 가져올 수 있습니다. 이 기능을 쓰면 하나의 큰 파일 대신 주제별 파일로 지시사항을 나눌 수 있습니다.

```markdown
# Project CLAUDE.md

Coding standards are described in @./standards/coding-style.md
Test requirements are in @./standards/testing-requirements.md
Project overview is in @README.md and dependencies are in @package.json
```

**`@path` 규칙:**
- 파일 경로 바로 앞에 `@`를 사용합니다(공백 없음).
- 상대 경로와 절대 경로를 지원합니다.
- 상대 경로는 import를 포함하는 파일을 기준으로 해석됩니다.
- import된 파일은 다른 파일을 다시 import할 수 있으며, 최대 네 단계(hop)까지 가능합니다.

이렇게 하면 중복을 줄이고, 각 패키지에는 필요한 표준만 포함시킬 수 있습니다.

## 5.3 `.claude/rules/` 디렉터리

`.claude/rules/`는 하나의 CLAUDE.md에 모든 규칙을 넣는 대신, 주제별 규칙 파일로 나누는 방식입니다.

```
.claude/rules/
  testing.md          -- testing conventions
  api-conventions.md  -- API conventions
  deployment.md       -- deployment rules
  react-patterns.md   -- React patterns
```

**핵심 기능: 조건부 로딩을 위한 `paths`가 있는 YAML frontmatter**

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

**작동 방식:**
- Claude가 `paths` 패턴과 일치하는 파일을 읽거나 쓰거나 편집할 때만 해당 규칙이 **로드됨**
- 관련 없는 규칙은 로드하지 않으므로 context와 token을 절약할 수 있음
- Glob 패턴을 쓰면 파일 위치와 관계없이 유형별 규칙을 적용할 수 있음(예: 코드베이스 곳곳에 흩어진 테스트 파일)

**`paths`가 있는 `.claude/rules/`와 디렉터리 수준 CLAUDE.md의 사용 기준:**
- `paths`가 있는 `.claude/rules/` — 규칙이 여러 디렉터리에 흩어진 파일에 적용될 때(테스트, migration)
- 디렉터리 수준 CLAUDE.md — 규칙이 특정 디렉터리에 묶여 있고 다른 곳에는 필요하지 않을 때

## 5.4 사용자 지정 슬래시 명령과 Skill

> **참고:** 현재 Claude Code 버전에서는 사용자 지정 명령(`.claude/commands/`)이 Skill(`.claude/skills/`)과 통합되어 있습니다. 두 형식 모두 `/name` 명령을 만듭니다. 시험 가이드는 `.claude/commands/`를 참조하며, 이 형식은 여전히 지원됩니다.

슬래시 명령은 `/name` 형태로 호출하는 재사용 가능한 prompt template입니다.

**`.claude/commands/` 형식(레거시, 지원됨):**

```
.claude/commands/
  review.md        -- /review -- standard code review
  test-gen.md      -- /test-gen -- test generation
```

**`.claude/skills/` 형식(현재):**

```
.claude/skills/
  review/SKILL.md  -- /review -- with frontmatter configuration
  test-gen/SKILL.md
```

**프로젝트 명령**(`.claude/commands/` 또는 `.claude/skills/`):
- VCS에 저장되며 저장소를 클론한 모든 사람이 사용할 수 있음
- 팀 전체의 일관된 workflow를 보장함

**사용자 명령**(`~/.claude/commands/` 또는 `~/.claude/skills/`):
- VCS로 공유되지 않는 개인 명령
- 개인 workflow용

## 5.5 Skill — `.claude/skills/`

Skill은 `SKILL.md`의 frontmatter로 동작을 설정하는 고급 명령 형식입니다.

```yaml
---
context: fork
allowed-tools: ["Read", "Grep", "Glob"]
argument-hint: "Path to the directory to analyze"
---

Analyze the code structure in the specified directory.
Output a report on dependencies and architectural patterns.
```

**Frontmatter 매개변수:**

| 매개변수 | 설명 |
|---|---|
| `context: fork` | 격리된 subagent에서 Skill을 실행합니다. 상세 출력이 메인 session context를 불필요하게 채우지 않습니다 |
| `allowed-tools` | 사용할 수 있는 tool을 제한합니다(보안. 예: 허용되지 않으면 Skill이 파일을 삭제할 수 없음) |
| `argument-hint` | 매개변수 없이 호출할 때 인수를 요청하는 힌트 |

> **참고(최신 문서):** 현재 Claude Code에서 `allowed-tools`는 나열된 tool을 사전 승인할 뿐이며(Skill이 실행되는 동안 권한 프롬프트가 뜨지 않음) 다른 tool을 제거하지 않습니다. tool을 막으려면 `disallowed-tools`나 설정의 deny 규칙을 사용합니다(5.11). `argument-hint`는 자동 완성에 표시되는 힌트입니다(예: `[directory]`).

**Skill과 CLAUDE.md의 사용 기준:**
- **Skill** — 특정 작업(리뷰, 분석, 생성)을 위한 on-demand 호출
- **CLAUDE.md** — 항상 로드되는 일반 표준과 규칙

**개인 Skill(`~/.claude/skills/`):**
- 팀원에게 영향을 주지 않도록 다른 이름으로 개인 변형을 만듭니다.

## 5.6 계획 모드 vs 직접 실행

**계획 모드:**
- 모델은 조사와 계획만 수행하고 파일은 변경하지 않음
- Read, Grep, Glob으로 코드베이스를 살펴봄
- 사용자가 승인할 수 있는 구현 계획을 작성함
- 부작용 없이 안전하게 탐색할 수 있음

**계획 모드를 사용할 때:**
- 큰 변경(수십 개 파일)
- 여러 접근 방식이 가능한 경우(마이크로서비스: 경계를 어떻게 정의할 것인가?)
- architecture 결정(어떤 프레임워크? 어떤 구조?)
- 낯선 코드베이스(변경 전에 이해해야 함)
- 45개 이상의 파일에 영향을 주는 라이브러리 migration

**직접 실행을 사용할 때:**
- 명확한 스택 트레이스가 있는 단일 파일 수정
- validation 체크 하나 추가
- 잘 이해되고 모호하지 않은 변경

**결합 접근 방식:**
1. 조사와 설계를 위해 계획 모드 사용
2. 사용자가 계획 승인
3. 승인된 계획을 구현하기 위해 직접 실행

**탐색 subagent** — 코드베이스 탐색에 특화된 subagent:
- 상세한 탐색 출력을 메인 context에서 분리
- 메인 Agent에는 summary만 반환
- 다단계 작업에서 context window가 빨리 소진되는 문제를 줄임

## 5.7 `/compact` 명령

`/compact`는 context를 압축하는 내장 명령입니다.
- 이전 기록을 summary해서 context window를 확보함
- 긴 조사 session에서 상세 tool 출력이 context를 많이 차지할 때 사용
- 주의: summary 과정에서 정확한 숫자, 날짜, 세부사항이 손실될 수 있음

## 5.8 `/memory` 명령

`/memory`는 session 간에 유지할 memory를 관리하는 내장 명령입니다.
- 사용자 및 프로젝트 범위의 `CLAUDE.md`, `CLAUDE.local.md`와 기타 memory 파일 목록을 보여 줌. 하나를 선택하면 편집기에서 열림(아직 없는 파일은 새로 생성됨)
- auto memory를 켜거나 끌 수 있고, Claude가 그곳에 저장한 노트를 열 수도 있음
- 이 파일들에 저장한 내용은 매 session 시작 시 자동으로 로드됨
- 프로젝트 규칙, 사용자 선호사항, 자주 쓰는 명령, 현재 작업 context를 기록할 때 유용함
- 매 session마다 같은 지시사항을 반복 설명하지 않아도 됨

## 5.9 CI/CD를 위한 Claude Code CLI

**`-p`(또는 `--print`) 플래그:**

```bash
claude -p "Analyze this pull request for security issues"
```

- 비대화형 모드: prompt를 처리하고 stdout에 출력한 뒤 종료
- 사용자 입력을 기다리지 않음
- CI/CD pipeline에서 Claude를 실행하는 유일하게 올바른 방법

**CI용 structured output:**

```bash
claude -p "Review this PR" --output-format json \
  --json-schema '{"type":"object","properties":{"findings":{"type":"array","items":{"type":"string"}}},"required":["findings"]}'
```

- `--output-format json` — JSON으로 출력
- `--json-schema` — schema에 대해 출력 validation
- 결과를 parsing해 PR 인라인 댓글을 자동 게시할 수 있음
- validation을 통과한 JSON은 결과의 `structured_output` 필드에 들어 있음

**무인 실행을 위한 한도와 프롬프트:**

```bash
claude -p "Review this PR" --max-turns 5 --max-budget-usd 2 \
  --append-system-prompt "Report only security and correctness issues"
```

- `--max-turns` — agentic turn 수의 상한을 정함(print 모드 전용)
- `--max-budget-usd` — 예상 비용이 지정 금액에 도달하면 실행을 멈춤(print 모드 전용)
- `--system-prompt`는 기본 system prompt 전체를 대체하고, `--append-system-prompt`는 기본 prompt에 내용을 덧붙여 Claude Code의 내장 지시를 유지함. CI에서는 보통 이쪽이 더 안전함

**`REVIEW.md`**에는 코드 리뷰 전용 저장소 지시, 즉 무엇을 지적하고 무엇을 건너뛸지를 적습니다. Code Review는 이 파일을 base 브랜치에서 읽으며 pull request 자체의 변경에서는 절대 읽지 않으므로, pull request가 자신의 리뷰 규칙을 다시 쓸 수 없습니다. 일반 규칙은 CLAUDE.md에 둡니다.

**session context 격리:**
코드를 생성한 것과 같은 Claude session에서 다시 리뷰까지 맡기면 리뷰 품질이 떨어질 수 있습니다. 모델이 자신의 이전 추론 context를 그대로 갖고 있어, 스스로 내린 결정을 덜 비판적으로 볼 수 있기 때문입니다. 리뷰에는 별도의 독립 instance를 사용하는 편이 좋습니다.

**중복 댓글 방지:**
새 커밋 이후 재리뷰할 때는 이전 리뷰 결과를 context에 포함하고, Claude에게 새 이슈나 미해결 이슈만 보고하도록 지시합니다.

## 5.10 `fork_session`과 session 관리

**`--resume <session-name>`**은 이름이 지정된 session을 재개합니다.

```bash
claude --resume investigation-auth-bug
```

- 저장된 context로 이전 대화를 계속함
- 여러 session에 걸친 긴 조사에 유용함
- 위험: 이전 session 이후 파일이 변경되었다면 tool 결과가 오래되었을 수 있음

**`fork_session`**은 공유 context에서 독립 브랜치를 만듭니다.

```
Codebase investigation
         |
    fork_session
    /           \
Approach A:      Approach B:
Redux            Context API
```

- 두 포크는 분기점까지의 context를 상속함
- 이후에는 독립적으로 갈라짐
- 접근 방식 비교나 전략 테스트에 유용함
- `fork_session=True`는 Agent SDK 옵션이며, CLI에서는 `claude --resume investigation-auth-bug --fork-session`이 같은 역할을 함

**재개 대신 새 session을 시작할 때:**
- tool 결과가 오래됨(파일 변경)
- 시간이 많이 지나 context가 저하됨
- 오래된 tool 데이터로 재개하기보다 "우리가 발견한 내용의 짧은 summary는 다음과 같습니다: ..."로 다시 시작하는 편이 나음

## 5.11 권한 규칙과 hook

규칙을 어디에 둘지는 그 규칙이 얼마나 엄격하게 지켜져야 하는지에 달려 있습니다.

| 필요한 것 | 두는 곳 | 이유 |
|---|---|---|
| 선호("pnpm 우선", "함수를 작게 유지") | CLAUDE.md | 모델이 따르는 지침일 뿐 강제하는 장치는 없음 |
| 금지("`.env`를 절대 읽지 않음", "`git push` 금지") | 설정의 권한 규칙 | tool 실행 전에 Claude Code가 확인함 |
| 매번 반드시 실행해야 하는 동작(편집할 때마다 포맷) | hook | 모델의 판단과 관계없이 일치하는 모든 이벤트에서 실행됨 |

**권한 규칙**은 `.claude/settings.json`(팀과 공유), `.claude/settings.local.json`(개인용, 커밋하지 않음) 또는 `~/.claude/settings.json`(모든 프로젝트)에 둡니다.

```json
{
  "permissions": {
    "allow": ["Bash(npm run test *)"],
    "ask": ["Bash(git push *)"],
    "deny": ["Read(./.env)", "Bash(curl *)"]
  }
}
```

- 규칙은 deny, ask, allow 순서로 평가되며 처음 일치한 규칙이 적용됨
- 더 좁은 allow 규칙으로 넓은 deny 규칙에 예외를 만들 수 없음
- "allow"로 응답하는 PreToolUse hook도 일치하는 deny 규칙을 우회하지 못함

같은 설정 파일의 **hook**은 lifecycle 이벤트에서 명령을 실행합니다.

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

- 이벤트는 Agent SDK hook(3.5)과 같으며(`PreToolUse`, `PostToolUse` 등), 코드 대신 설정에서 구성함
- `PreToolUse` command hook은 종료 코드 2로 끝내거나(stderr가 Claude에 전달됨) `"permissionDecision": "deny"`가 담긴 JSON을 출력해 호출을 차단함

---

# 6장: Prompt Engineering — 고급 기법

> 문서: [Prompt Engineering](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/overview) | [Anthropic Cookbook](https://github.com/anthropics/anthropic-cookbook)

## 6.1 Few-shot prompting

Few-shot prompting은 prompt에 입력/출력 예시를 몇 개 넣어, 모델이 기대 동작을 따라 하도록 유도하는 방식입니다. 보통 2-4개 정도의 예시를 사용합니다.

**Few-shot이 텍스트 설명보다 효과적인 이유:**
- "더 정확하게 하라" 같은 모호한 지시는 해석이 갈릴 수 있음
- 예시는 원하는 출력 형식과 판단 기준을 구체적으로 보여줌
- 모델은 예시를 그대로 복사하는 것이 아니라, 그 패턴을 새 사례에 적용함

**Few-shot 예시 유형과 사용 시점:**

1. **모호한 시나리오를 위한 예시:**

```
Request: "My order is broken"
Action: Call get_customer -> lookup_order -> check status.
Rationale: “broken” may mean a damaged item; you need order details.

Request: "Get me a manager"
Action: Immediately call escalate_to_human.
Rationale: The customer explicitly requests a human. Do not attempt to solve autonomously.
```

2. **출력 형식을 위한 예시:**

```
Finding example:
{
  "location": "src/auth/login.ts:42",
  "issue": "SQL injection in the username parameter",
  "severity": "critical",
  "suggested_fix": "Use a parameterized query"
}
```

3. **허용 가능한 코드와 문제 코드를 구분하는 예시:**

```
// Acceptable (do not flag):
const items = data.filter(x => x.active);

// Problem (flag):
const items = data.filter(x => x.active == true); // Use strict equality ===
```

4. **서로 다른 문서 형식에서 extraction하는 예시:**

```
Document with inline citations:
"As shown in the study (Smith, 2023), the rate is 42%."
-> {"value": "42%", "source": "Smith, 2023", "type": "inline_citation"}

Document with bibliography references:
"The rate is 42%. [1]"
-> {"value": "42%", "source": "reference_1", "type": "bibliography"}
```

5. **비공식 측정값을 위한 예시:**

```
Text: "about two handfuls of rice"
-> {"amount": "~100g", "original_text": "two handfuls", "precision": "approximate"}

Text: "a pinch of salt"
-> {"amount": "~1g", "original_text": "a pinch", "precision": "approximate"}
```

비공식적이거나 표준화되지 않은 측정 단위를 extraction해야 할 때는 Few-shot이 특히 효과적입니다. 이런 경우에는 규칙만 나열하는 것보다 예시로 판단 방식을 보여주는 편이 더 안정적입니다.

**prompt의 형식 normalization 규칙:**
structured output에 엄격한 JSON schema를 사용할 때는 prompt에 normalization 규칙을 추가하세요.

```
Normalization:
- Dates: always ISO 8601 (YYYY-MM-DD); "yesterday" -> compute an absolute date
- Currency: numeric amount + currency code; "five bucks" -> {"amount": 5, "currency": "USD"}
- Percentages: decimal fraction; "half" -> 0.5
```

이 규칙은 JSON 문법은 맞지만 값 형식이 제각각인 의미 오류를 줄여 줍니다.

## 6.2 명시적 기준 vs 모호한 지시사항

**나쁨(모호함):**

```
Check code comments for accuracy.
Be conservative—report only high-confidence findings.
```

**좋음(명시적 기준):**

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

**예시와 함께 severity 기준 정의:**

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

## 6.3 prompt chaining

prompt chaining은 복잡한 작업을 작고 집중된 단계로 나누어 순서대로 처리하는 방식입니다.

```
Step 1: Analyze auth.ts (local issues only)
       -> Output: list of issues in auth.ts

Step 2: Analyze database.ts (local issues only)
       -> Output: list of issues in database.ts

Step 3: Integration pass (cross-file dependencies)
       -> Output: issues at module boundaries
```

**중요한 이유:**
- **주의 분산**을 줄일 수 있음. 파일을 너무 많이 한 번에 주면 모델이 일부 파일은 깊게 보고, 다른 파일은 얕게 볼 수 있음
- 파일별 분석 품질을 더 일정하게 유지할 수 있음
- 파일 간 상호작용은 별도 단계에서 따로 검토할 수 있음

**prompt chaining과 동적 분해의 사용 기준:**
- **prompt chaining** — 예측 가능하고 반복 가능한 작업(코드 리뷰, 파일 migration)
- **동적 분해** — 실행 중에야 하위 작업이 명확해지는 개방형 조사

## 6.4 "인터뷰" 패턴

구현에 들어가기 전에 Claude가 먼저 clarification 질문을 던지는 패턴입니다.

```
Claude: "Before implementing caching for the API, a few questions:
1. Which cache invalidation strategy do you prefer—TTL or event-based?
2. Is stale data acceptable when the cache is unavailable?
3. Should caching be per-user or global?
4. What is the expected data volume to cache?"
```

**유용한 경우:**
- 핀테크, 헬스케어, 법률 시스템처럼 도메인 지식이 중요한 작업
- cache 전략이나 실패 모드처럼 요구사항의 함의가 명확하지 않은 작업
- 가능한 접근이 여러 개이고, 최선의 선택이 context에 따라 달라지는 작업

## 6.5 validation과 피드백 기반 retry

extraction한 데이터가 validation에 실패하면 다음 흐름으로 다시 시도합니다.

```
Step 1: Extract data from the document
Step 2: Validate (Pydantic, JSON Schema, business rules)
Step 3: If there's an error—retry with context:
  - The original document
  - The previous (incorrect) extraction
  - The specific error: "Field 'total' = 150, but sum(line_items) = 145. Re-check values."
```

**retry가 효과적인 경우:**
- 날짜 형식처럼 고칠 수 있는 형식 오류
- 필드가 잘못된 위치에 들어간 구조 오류
- 합계가 맞지 않는 산술 불일치처럼 모델이 다시 확인할 수 있는 오류

**retry가 도움이 되지 않는 경우:**
- 정보가 원본 문서에 없음
- 필요한 context가 외부에 있음(제공되지 않은 다른 문서에 데이터가 있음)

**validation tool로서의 Pydantic:**
Pydantic은 schema 기반 데이터 validation을 위한 Python 라이브러리입니다. 시험에서 핵심 사항은 다음과 같습니다.
- **구조 validation:** Claude로부터 JSON을 받은 뒤 코드에서 타입, 필수 여부, enum 제약을 확인
- **의미 validation:** 사용자 지정 validator로 비즈니스 로직 강제(항목 합계가 총액과 같음, start_date < end_date)
- **validation-retry 루프:** Pydantic validation 실패 시 오류 메시지를 구성하고 오류 context와 함께 Claude에 다시 prompt
- **JSON Schema 생성:** Pydantic 모델은 `tool_use`용 JSON Schema를 생성할 수 있어 단일 진실 공급원을 제공

## 6.6 자기 교정

내부 모순을 감지하는 패턴:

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

모델은 문서에 적힌 값과 직접 계산한 값을 모두 extraction합니다. 두 값이 다르면 `conflict_detected`로 불일치를 표시하고 후속 처리에서 다룰 수 있습니다.

---

# 7장: Message Batches API

> 문서: [Message Batches](https://platform.claude.com/docs/en/build-with-claude/batch-processing)

## 7.1 개요

Message Batches API를 사용하면 여러 요청을 batch로 제출해 비동기로 처리할 수 있습니다.

| 속성 | 값 |
|---|---|
| 비용 절감 | 동기 호출 대비 **50%** |
| 처리 window | 최대 **24시간**(지연 시간 SLA 보장 없음) |
| batch 크기 한도 | batch당 요청 **100,000**개 또는 **256 MB** 중 먼저 도달하는 쪽 |
| 멀티턴 tool 호출 | **지원하지 않음**(요청 1개 = 응답 1개) |
| 상관관계 | 요청과 응답을 연결하는 `custom_id` 필드 |

batch 크기 한도를 넘는 작업은 여러 batch로 나누어야 합니다.

## 7.2 Batch API와 동기 API 사용 기준

| 작업 | API | 이유 |
|---|---|---|
| 병합 전 PR 검사 | **동기** | 개발자가 기다리고 있으며 24시간은 허용 불가 |
| 야간 기술 부채 보고서 | **Batch** | 아침까지 결과가 필요하며 50% 비용 절감 |
| 주간 보안 감사 | **Batch** | 긴급하지 않으며 50% 비용 절감 |
| 대화형 코드 리뷰 | **동기** | 즉각 응답 필요 |
| 문서 10,000개 처리 | **Batch** | 대량 처리이며 절감 효과가 큼 |

## 7.3 `custom_id` 사용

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

`custom_id`를 사용하면 다음이 가능합니다.
- 결과를 원본 문서와 연결
- 실패 시 실패한 문서만 다시 제출
- 성공한 문서의 재처리 방지

## 7.4 batch 실패 처리

1. 문서 100개의 batch를 제출
2. 95개 성공, 5개 실패(context 한도 초과)
3. `custom_id`로 실패 식별
4. 전략 수정(예: 긴 문서를 청크로 분할)
5. 실패한 5개 문서만 다시 제출

## 7.5 SLA 계획

30시간 안에 결과가 필요하고 Batch API 처리에 최대 24시간이 걸릴 수 있다면:
- 제출 window는 30 - 24 = **6시간**
- 즉, 마감 최소 24시간 전에는 batch를 제출해야 함
- 자주 제출한다면 4시간 window 단위로 나누는 방식이 안전함

---

# 8장: 작업 분해 전략

## 8.1 고정 pipeline(prompt chaining)

단계가 미리 정해져 있는 방식입니다.

```
Document -> Metadata extraction -> Data extraction -> Validation -> Enrichment -> Final output
```

**사용 시점:**
- 작업 구조가 예측 가능함(리뷰가 항상 같은 template을 따름)
- 모든 단계가 사전에 알려져 있음
- 안정성과 재현성이 필요함

## 8.2 동적 적응형 분해

실행 중에 나온 중간 결과를 보고 다음 하위 작업을 정합니다.

```
1. "Add tests for a legacy codebase"
2. -> First: map the structure (Glob, Grep)
3. -> Found: 3 modules with no tests, 2 with partial coverage
4. -> Prioritize: start with the payments module (high risk)
5. -> During work: discovered a dependency on an external API
6. -> Adapt: add a mock for the external API before writing tests
```

**사용 시점:**
- 개방형 조사 작업
- 전체 범위를 사전에 알 수 없음
- 각 단계가 이전 단계의 결과에 의존함

## 8.3 다중 패스 코드 리뷰

10개 이상의 파일이 있는 풀 리퀘스트의 경우:

```
Pass 1 (per-file): Analyze auth.ts -> list local issues
Pass 1 (per-file): Analyze database.ts -> list local issues
Pass 1 (per-file): Analyze routes.ts -> list local issues
...
Pass 2 (integration): Analyze relationships between files
  -> Cross-file issues: inconsistent types, circular dependencies
```

**14개 파일을 한 번에 단일 패스로 보는 것이 좋지 않은 이유:**
- 주의가 분산되어 일부 파일은 깊게 보고 다른 파일은 얕게 볼 수 있음
- 같은 패턴을 어떤 파일에서는 문제로 보고, 다른 파일에서는 놓치는 식의 불일치가 생김
- 인지 부하가 커져 명백한 버그도 건너뛸 수 있음

---

# 9장: escalation과 Human-in-the-Loop

## 9.1 사람에게 escalation해야 할 때

**escalation 트리거(명확한 규칙):**

| 상황 | 조치 |
|---|---|
| 고객이 명시적으로 "관리자를 연결해 달라"고 요청 | 즉시 escalation, 해결 시도하지 않음 |
| 정책이 요청을 다루지 않음 | escalation(예: 정책이 경쟁사 가격 매칭을 언급하지 않는 경우) |
| Agent가 진행하지 못함 | 합리적인 시도 횟수 후 escalation |
| 임계값을 초과하는 금융 작업 | escalation(prompt가 아니라 hook으로 강제하는 것이 바람직) |
| 고객 검색 시 여러 일치 항목 | 추가 식별자를 요청하고 추측하지 않음 |

**신뢰할 수 없는 트리거:**

| 신뢰할 수 없는 방법 | 실패 이유 |
|---|---|
| 감정 분석 | 고객의 기분은 케이스 복잡도와 상관관계가 없음 |
| 모델의 자체 confidence 평가(1-10) | 모델은 확신 있게 틀릴 수 있으며 calibration이 좋지 않음 |
| 자동 classifier | 과도한 엔지니어링이며 보유하지 않은 학습 데이터가 필요할 수 있음 |

## 9.2 escalation 패턴

**즉시 escalation:**

```
Customer: "I want to speak to a manager"
Agent: [immediately calls escalate_to_human]
NOT: "I can help with your issue, let me..."
```

**해결 시도 후 escalation:**

```
Customer: "My refrigerator broke two days after purchase"
Agent: [checks the order, offers a warranty replacement]
If the customer is not satisfied -> escalate
```

**미묘한 escalation(인정 -> 해결 -> 반복 요청 시 escalation):**

```
Customer: "This is outrageous, I'm very unhappy with the quality!"
Agent: [acknowledges frustration] "I understand your frustration."
       [offers resolution] "I can offer a replacement or a refund."
Customer: "No, I want to talk to someone!"
Agent: [customer insists again -> immediate escalation]
```

핵심 원칙은 먼저 고객의 감정을 인정하고, 그다음 구체적인 해결책을 제안하는 것입니다. 고객이 사람과 이야기하고 싶다는 의사를 반복해서 밝힐 때 escalation합니다. 불만을 한 번 표현했다는 이유만으로 바로 escalation하지는 않습니다. 그것은 관리자 연결 요청과 다릅니다.

**정책 공백에 대한 escalation:**

```
Customer: "Competitor X has this item 30% cheaper—give me a discount"
Policy: covers price adjustments only on your own site
Agent: [escalates — policy does not cover competitor price matching]
```

## 9.3 구조화된 handoff 프로토콜

escalation 시 Agent는 사람에게 구조화된 summary를 전달해야 합니다.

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

사람 운영자는 전체 대화를 보지 못하고 이 summary만 볼 수 있습니다. 따라서 summary만 읽어도 상황을 이해하고 바로 이어받을 수 있어야 합니다.

## 9.4 confidence calibration과 사람의 감독

데이터 extraction 시스템의 경우:

1. **필드별 confidence 점수:** 모델이 extraction 필드별 confidence 점수를 출력
2. **calibration:** 라벨링된 validation 세트를 사용해 임계값 조정
3. **routing:**
   - 높은 confidence + 안정적인 accuracy -> 자동 처리
   - 낮은 confidence 또는 모호한 source -> 사람 리뷰

**계층화 무작위 sampling:**
- confidence 높은 extraction이라도 정기적으로 샘플 감사
- 전체 97% accuracy는 특정 문서 유형에서 40% 오류를 숨길 수 있음
- 전체뿐 아니라 문서 유형별, 필드별 accuracy를 분석

---

# 10장: multi-agent 시스템의 오류 처리

## 10.1 오류 범주

| 범주 | 예시 | retry 가능 | Agent 조치 |
|---|---|---|---|
| **일시적** | 타임아웃, 503, 네트워크 실패 | 예 | 지수 백오프로 retry |
| **validation** | 잘못된 입력 형식, 필수 필드 누락 | 아니요(입력 수정) | 요청을 수정하고 retry |
| **비즈니스** | 정책 위반, 임계값 초과 | 아니요 | 사용자에게 설명하고 대안 제안 |
| **권한** | 접근 거부 | 아니요 | escalation |

## 10.2 오류 처리 안티패턴

| 안티패턴 | 문제 | 올바른 접근 |
|---|---|---|
| 일반 상태 "검색 불가" | Coordinator가 복구 방법을 결정할 수 없음 | 오류 유형, 쿼리, 부분 결과, 대안 반환 |
| 조용한 억제(빈 결과 = 성공) | Coordinator는 일치 항목이 없다고 생각하지만 실제로는 실패임 | "결과 없음"과 "검색 실패"를 구분 |
| 한 실패로 전체 workflow 중단 | 모든 부분 결과를 잃음 | 부분 결과로 계속 진행하고 공백을 주석 처리 |
| subagent 내부 무한 retry | 지연과 resource 낭비 | 로컬 복구(1-2회 retry) 후 Coordinator로 전파 |

## 10.3 구조화된 subagent 오류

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

이 구조는 Coordinator가 다음 결정을 내리는 데 필요한 정보를 줍니다.
- 수정된 쿼리로 retry할 것인가?
- 부분 결과를 사용할 것인가?
- 다른 subagent에게 위임할 것인가?
- 이 섹션 없이 계속하고 공백을 주석 처리할 것인가?

## 10.4 최종 종합의 커버리지 주석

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

# 11장: 프로덕션 시스템의 context 관리

## 11.1 사실을 별도 블록으로 extraction

대화 기록은 summary 과정에서 손상될 수 있으므로, 중요한 사실은 별도의 structured 블록으로 extraction해 둡니다.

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

기록이 어떻게 summary되든 이 블록을 모든 prompt에 포함하세요.

## 11.2 tool 결과 다듬기

`lookup_order`가 40개 이상의 필드를 반환하지만 현재 작업에 필요한 것은 5개뿐이라면:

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

이렇게 하면 context 사용량을 줄이고, 모델이 볼 필요 없는 노이즈도 줄일 수 있습니다.

## 11.3 위치 인식 입력

중간 손실 효과를 줄이려면 중요한 정보를 눈에 잘 띄는 위치에 모아 둡니다.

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

## 11.4 스크래치패드 파일

긴 조사에서 Agent는 핵심 발견 사항을 스크래치패드 파일에 쓸 수 있습니다.

```
# investigation-scratchpad.md
## Key findings
- PaymentProcessor in src/payments/processor.ts inherits from BaseProcessor
- refund() is called from 3 places: OrderController, AdminPanel, CronJob
- External PaymentGateway API has a rate limit of 100 req/min
- Migration #47 added refund_reason (NOT NULL) — 2024-12-01
```

context가 약해졌거나 새 session을 시작한 경우에도, Agent는 탐색을 처음부터 다시 하지 않고 스크래치패드를 참고할 수 있습니다.

## 11.5 context 보호를 위한 subagent 위임

```
Main agent: "Investigate dependencies of the payments module"
  -> Subagent (Explore): reads 15 files, traces imports
  -> Returns: "Payments depends on AuthService, OrderModel, and the external PaymentGateway API"

Main agent: keeps one line in context instead of 15 files
```

**분리된 context 계층:**
multi-agent 시스템에서는 각 subagent가 제한된 context 예산 안에서 동작합니다. 따라서 자신의 작업에 필요한 정보만 받아야 합니다. Coordinator는 별도의 context 계층처럼 동작하면서 subagent 출력 집계, 전역 상태 저장, context 배분을 담당합니다. 이렇게 설계하면 한 Agent가 다른 Agent와 무관한 정보로 context window를 낭비하는 "context 누수"를 줄일 수 있습니다.

**subagent를 위한 제한된 context 예산:**
- 최소 context 전송: 구체적 작업 + 필요한 데이터
- subagent가 원시 데이터 덤프가 아니라 structured result를 반환하도록 지시
- subagent의 `AgentDefinition`에 있는 `tools` 목록(또는 `disallowedTools`)으로 tool 집합 제한. tool이 적을수록 산만함과 context 비용이 줄어듦

## 11.6 구조화된 상태 지속성(크래시 복구용)

각 Agent는 자신의 상태를 정해진 위치에 기록합니다.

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

Coordinator는 재개 시 manifest를 로드합니다.

```jsonc
// agent-state/manifest.json
{
  "web-search": "completed",
  "doc-analysis": "in_progress",
  "synthesis": "not_started"
}
```

---

# 12장: source 보존

## 12.1 attribution 손실 문제

여러 source의 결과를 summary할 때 "주장 -> source" 연결이 손실될 수 있습니다.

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

## 12.2 충돌하는 데이터 처리

두 source가 서로 다른 값을 제공할 때:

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

임의로 하나의 값만 고르지 마세요. 두 값을 모두 source와 함께 보존한 뒤, Coordinator가 조정하도록 해야 합니다.

## 12.3 올바른 해석을 위해 날짜 포함

날짜가 없으면 시간적 차이가 모순으로 잘못 해석될 수 있습니다.

```
Bad: "Source A says 10%, source B says 15%. Contradiction."
Good: "Source A (2023) says 10%, source B (2024) says 15%. Likely +5% growth over a year."
```

## 12.4 콘텐츠 유형별 렌더링

모든 것을 하나의 형식에 억지로 넣지 마세요.
- 금융 데이터 -> 표
- 뉴스와 분석 -> 산문
- 기술 발견 사항 -> structured 목록
- 시계열 -> 시간순 정렬

---

# 13장: Claude Code built-in tool

## 13.1 tool 선택 참조

| 작업 | tool | 예 |
|---|---|---|
| 이름/패턴으로 파일 찾기 | **Glob** | `**/*.test.tsx`, `src/components/**/*.ts` |
| 파일 안에서 검색 | **Grep** | 함수 이름, 오류 메시지, import |
| 파일 전체 읽기 | **Read** | 분석을 위해 파일 로드 |
| 새 파일 쓰기 | **Write** | 처음부터 파일 생성 |
| 기존 파일을 정확히 편집 | **Edit** | 고유 텍스트 일치로 특정 스니펫 교체 |
| 셸 명령 실행 | **Bash** | git, npm, 테스트 실행, 빌드 |

## 13.2 점진적 조사 전략

모든 파일을 한 번에 읽지 마세요. 이해를 점진적으로 구축합니다.

```
1. Grep: find entry points (function definition, export)
2. Read: read the found files
3. Grep: find usages (import, calls)
4. Read: read consumer files
5. Repeat until you have a complete picture
```

## 13.3 대안: Edit 대신 Read + Write

Edit이 고유하지 않은 텍스트 일치 때문에 실패할 때:
1. Read — 전체 파일 내용 로드
2. 내용을 프로그래밍 방식으로 수정
3. Write — 업데이트된 버전 쓰기

---

# PART II: 시험 도메인 노트

---

# 도메인 1: Agent architecture와 orchestration(27%)

## 1.1 자율 작업 실행을 위한 Agentic 루프 설계

### 핵심 지식:
- Agent 루프 수명 주기: Claude 요청 전송, `stop_reason` 확인(`"tool_use"` vs `"end_turn"`), tool 실행, 다음 반복을 위해 결과 반환
- tool 결과는 대화 기록에 추가되어 모델이 다음 동작을 결정할 수 있음
- 모델 주도 의사결정(Claude가 다음 tool 선택) vs 하드코딩된 의사결정 트리

### 핵심 기술:
- 흐름 제어: `stop_reason = "tool_use"`이면 루프를 계속하고 `"end_turn"`이면 중지
- 반복 사이에 tool 결과를 context에 추가
- 피해야 할 안티패턴: 완료 판단을 위해 assistant 텍스트 parsing, 임의 반복 한도를 기본 중지 메커니즘으로 사용

## 1.2 multi-agent 시스템 orchestration(Coordinator-subagent)

### 핵심 지식:
- 허브 앤 스포크 architecture: Coordinator가 모든 Agent 간 통신, 오류 처리, routing을 소유
- subagent는 격리된 context로 동작하며 Coordinator의 기록을 자동 상속하지 않음
- Coordinator 책임: 작업 분해, 위임, 결과 집계, subagent 동적 선택
- Coordinator가 지나치게 좁게 분해할 위험

### 핵심 기술:
- 중복을 최소화하도록 research 범위를 subagent 간에 분할
- 반복적 개선 루프 구현(Coordinator가 종합 결과를 평가하고 작업을 재routing)
- 관찰 가능성을 위해 모든 통신을 Coordinator를 통해 routing

## 1.3 subagent 호출, context 전달, 생성 구성

### 핵심 지식:
- `Task` tool이 subagent를 생성하며, Coordinator의 `allowedTools`에는 `"Task"`(현재 Claude Code와 Agent SDK에서는 `"Agent"`)가 포함되어야 함
- subagent context는 prompt에 명시적으로 포함되어야 하며, subagent는 부모 context를 상속하지 않음
- `AgentDefinition` 구성: 설명, system prompt, tool 제약
- 대안 탐색을 위한 `fork_session` 기반 session 관리

### 핵심 기술:
- 이전 Agent의 전체 출력을 subagent prompt에 포함
- context 전달 시 데이터를 metadata와 분리하기 위해 structured 형식 사용
- 단일 Coordinator 턴에서 여러 `Task` 호출로 병렬 subagent 생성
- Coordinator prompt를 단계별 지시가 아니라 목표와 품질 기준 중심으로 작성

## 1.4 강제와 handoff 패턴을 갖춘 다단계 workflow 구현

### 핵심 지식:
- workflow 순서를 위한 **프로그래밍적 강제**(hook, 사전조건)와 **prompt 안내**의 차이
- 결정적 보장이 필요할 때(예: 금융 작업 전 신원 확인) prompt만으로는 부족함
- escalation 중 구조화된 handoff 프로토콜(고객 ID, 사유, 권장 조치)

### 핵심 기술:
- 이전 단계가 완료될 때까지 downstream 호출을 차단하는 코드 수준의 사전조건(예: `get_customer`가 validated ID를 반환할 때까지 `process_refund` 차단)
- 여러 측면을 가진 고객 요청을 별도 항목으로 분해
- 사람에게 escalation할 때 structured summary 작성

## 1.5 tool 호출 가로채기와 데이터 normalization을 위한 Agent SDK hook

### 핵심 지식:
- 모델이 tool 결과를 소비하기 전에 가로채는 hook 패턴(예: `PostToolUse`)
- compliance 규칙을 강제하기 위해 발신 호출을 가로채는 hook(예: 임계값 초과 환불 차단)
- hook은 **결정적 보장**을 제공하고, prompt 지시사항은 **확률적 준수**를 제공

### 핵심 기술:
- 데이터 형식 normalization을 위한 `PostToolUse` hook(Unix timestamp, ISO 8601, 숫자 상태 코드)
- 정책 위반 동작을 차단하고 escalation으로 리디렉션하는 가로채기 hook
- 비즈니스 규칙에 보장된 준수가 필요하면 prompt보다 hook 선택

## 1.6 복잡한 workflow를 위한 작업 분해 전략

### 핵심 지식:
- 중간 결과 기반 **고정 pipeline**(prompt chaining) vs **동적 적응형 분해**
- prompt chaining: 순차 단계(각 파일을 따로 분석한 뒤 통합 패스 실행)
- 발견 내용을 기반으로 하위 작업을 생성하는 적응형 조사 계획

### 핵심 기술:
- 예측 가능한 다면 리뷰에는 prompt chaining 사용, 개방형 조사에는 동적 분해 사용
- 큰 코드 리뷰를 파일별 분석과 별도 파일 간 통합 패스로 분할
- 개방형 작업 분해: 먼저 구조를 매핑한 뒤 우선순위 계획 수립

## 1.7 session 상태, 재개, 포킹

### 핵심 지식:
- 이름이 지정된 session을 계속하기 위한 `--resume <session-name>`
- 공유 context에서 독립 조사 브랜치를 만들기 위한 `fork_session`
- session 재개 시 파일 변경 사항을 Agent에 알리는 것의 중요성
- 오래된 결과로 재개하는 것보다 structured summary로 새 session을 시작하는 편이 더 신뢰할 수 있음

### 핵심 기술:
- 이름이 지정된 조사 session을 계속하기 위해 `--resume` 사용
- 접근 방식을 병렬로 비교하기 위해 `fork_session` 사용
- 재개(context가 여전히 최신)와 새 session 시작(결과가 오래됨) 중 선택

---

# 도메인 2: tool 설계와 MCP 통합(18%)

## 2.1 명확한 설명을 갖춘 tool interface 설계

### 핵심 지식:
- tool 설명은 LLM이 tool을 선택하는 데 사용하는 **기본 메커니즘**이며, 최소한의 설명은 불안정한 선택으로 이어짐
- 입력 형식, 예시 쿼리, 엣지 케이스, 적용 경계를 포함하는 것의 중요성
- 모호하거나 겹치는 설명은 잘못된 routing을 유발함
- system prompt 문구가 tool과 의도치 않은 연관을 만들 수 있음

### 핵심 기술:
- 각 tool을 유사한 대안과 명확히 구분하는 설명 작성
- 기능 겹침을 제거하기 위해 tool 이름 변경(예: `analyze_content` -> `extract_web_results`)
- 범용 tool을 명확한 입력/출력 계약을 가진 전문 tool로 분할

## 2.2 MCP tool의 structured error 응답 구현

### 핵심 지식:
- MCP tool 응답의 `isError` 플래그
- **일시적 오류**(타임아웃), **validation 오류**(잘못된 입력), **비즈니스 오류**(정책 위반), **접근/권한 오류**의 차이
- 일반 오류("Operation failed")는 올바른 복구 결정을 방해함
- retry 가능한 오류와 불가능한 오류의 차이

### 핵심 기술:
- `errorCategory`(transient/validation/permission), `isRetryable`, 사람이 읽을 수 있는 메시지 등 structured metadata 반환
- 비즈니스 규칙 위반에는 명확한 사용자 대상 설명과 함께 `retryable: false` 사용
- 일시적 실패는 subagent 내부에서 로컬 복구하고, 해결할 수 없는 오류만 전파
- 접근 실패(retry 결정 필요)와 유효한 빈 결과(일치 없음)를 구분

## 2.3 Agent 간 tool 할당과 `tool_choice` 구성

### 핵심 지식:
- Agent당 tool이 너무 많으면(예: 4-5개가 아니라 18개) tool 선택 신뢰성이 **낮아짐**
- 전문 범위 밖의 tool을 가진 Agent는 이를 오용하는 경향이 있음
- 범위 지정 tool 접근: 역할 관련 tool과 제한된 교차 역할 유틸리티만 허용
- `tool_choice`: `"auto"`, `"any"`, 강제 tool 선택(`{"type": "tool", "name": "..."}`)

### 핵심 기술:
- 각 subagent의 tool 집합을 역할과 관련된 것으로 제한
- 일반 tool을 제약된 대안으로 교체(예: `fetch_url` -> `load_document`)
- 텍스트 답변 대신 tool 호출을 보장하기 위해 `tool_choice: "any"` 사용
- 실행 순서를 보장하기 위해 특정 tool 강제

## 2.4 Claude Code와 Agent workflow에 MCP 서버 통합

### 핵심 지식:
- MCP 서버 범위: 팀용 프로젝트(`.mcp.json`) vs 실험용 사용자(`~/.claude.json`)
- 비밀값 관리를 위한 `.mcp.json`의 환경 변수 치환(예: `${GITHUB_TOKEN}`)
- 연결된 모든 MCP 서버의 tool은 연결 시 발견되며 동시에 사용 가능
- 탐색적 tool 호출을 줄이는 "콘텐츠 카탈로그"로서의 MCP resource(작업 summary, 데이터베이스 schema)

### 핵심 기술:
- env-var 기반 token으로 프로젝트 `.mcp.json`에 공유 MCP 서버 구성
- 개인/실험용 서버는 `~/.claude.json`에 유지
- 표준 통합에는 사용자 지정 서버보다 커뮤니티 MCP 서버 선호

## 2.5 built-in tool(Read, Write, Edit, Bash, Grep, Glob) 선택과 적용

### 핵심 지식:
- **Grep**: 파일 내용 안에서 검색(함수 이름, 오류 메시지, import)
- **Glob**: 이름/확장자 패턴으로 파일 찾기
- **Read/Write**: 전체 파일 작업, **Edit**: 고유 텍스트 일치를 통한 정확한 변경
- Edit이 고유하지 않은 일치 때문에 실패하면 Read + Write로 대체

### 핵심 기술:
- 내용 검색에는 Grep, 패턴 기반 파일 발견에는 Glob 사용
- 이해를 점진적으로 구축: 진입점을 Grep한 뒤 Read로 흐름 추적
- 래퍼 module을 통해 함수 사용처 추적

---

# 도메인 3: Claude Code 구성과 workflow(20%)

## 3.1 계층, 범위, module식 구성을 갖춘 CLAUDE.md 구성

### 핵심 지식:
- CLAUDE.md 계층: 사용자(`~/.claude/CLAUDE.md`), 프로젝트(`.claude/CLAUDE.md` 또는 루트 `CLAUDE.md`), 디렉터리 수준(하위 디렉터리의 CLAUDE.md)
- 사용자 수준 설정은 한 사용자에게만 적용되며 VCS를 통해 공유되지 않음
- CLAUDE.md를 module화하기 위한 외부 파일 참조용 `@path` 문법(예: `@./standards/coding-style.md`)
- 단일 CLAUDE.md 대신 주제 중심 규칙 파일을 위한 `.claude/rules/` 디렉터리
- 설정 파일의 권한 규칙(`permissions.allow` / `ask` / `deny`, deny → ask → allow 순서로 평가)과 Claude Code hook(`PreToolUse`, `PostToolUse`)은 CLAUDE.md가 요청만 할 수 있는 것을 강제함

### 핵심 기술:
- 계층 문제 진단(새 팀원이 지시사항을 놓치는 이유가 프로젝트 수준이 아니라 사용자 수준에 있기 때문임)
- 각 패키지의 CLAUDE.md에 표준을 선택적으로 포함하기 위해 `@path`(예: `@./standards/testing.md`) 사용
- 큰 CLAUDE.md를 여러 `.claude/rules/` 파일(testing.md, api-conventions.md, deployment.md)로 분할
- CLAUDE.md(선호), 권한 규칙(금지), hook(매번 반드시 실행해야 하는 동작) 중에서 선택

## 3.2 사용자 지정 슬래시 명령과 Skill 생성 및 구성

### 핵심 지식:
- `.claude/commands/`의 **프로젝트 명령**(VCS로 공유) vs `~/.claude/commands/`의 **사용자 명령**
- `.claude/skills/`의 Skill과 `SKILL.md` frontmatter: `context: fork`, `allowed-tools`, `argument-hint`
- `context: fork`는 Skill을 격리된 subagent context에서 실행해 메인 session context를 불필요하게 채우지 않음
- 개인 Skill 변형은 `~/.claude/skills/` 아래 다른 이름으로 둘 수 있음

### 핵심 기술:
- 팀 전체가 사용할 수 있도록 프로젝트 슬래시 명령을 `.claude/commands/`에 저장
- 상세 출력이 많은 Skill을 격리하기 위해 `context: fork` 사용
- Skill이 사용할 수 있는 tool을 제한하기 위해 `allowed-tools` 사용
- 개발자에게 필수 매개변수를 요청하기 위해 `argument-hint` 사용

## 3.3 조건부 규칙 로딩을 위한 경로별 규칙 사용

### 핵심 지식:
- `.claude/rules/` 파일은 glob 패턴을 기반으로 규칙을 활성화하기 위해 YAML frontmatter `paths`를 포함할 수 있음
- 경로 범위 규칙은 일치하는 파일을 편집할 때만 **로드**되어 context와 token을 절약함
- 규칙이 여러 디렉터리에 적용될 때(예: 테스트) glob 기반 경로 규칙이 디렉터리 수준 CLAUDE.md보다 나을 수 있음

### 핵심 기술:
- 일치하는 파일 작업 시에만 로드되도록 `paths: ["terraform/**/*"]`가 있는 `.claude/rules/` 파일 생성
- 위치와 관계없이 파일 유형별 규칙을 적용하기 위해 glob 패턴(`**/*.test.tsx`) 사용
- 규칙이 코드베이스 전반에 걸쳐 있을 때 디렉터리 수준 CLAUDE.md보다 경로별 규칙 선호

## 3.4 계획 모드와 직접 실행 사용 시점 결정

### 핵심 지식:
- **계획 모드**: 큰 변경, 여러 가능한 접근, architecture 결정이 있는 복잡한 작업용
- **직접 실행**: 단일 validation 추가처럼 단순하고 잘 이해된 변경용
- 계획 모드는 변경 전에 코드베이스를 안전하게 탐색할 수 있음
- Explore subagent는 상세 탐색 출력을 격리함

### 핵심 기술:
- architecture 결과가 있는 작업(마이크로서비스, 45개 이상 파일을 건드리는 migration)에 계획 모드 사용
- 명확한 스택 트레이스와 단일 파일이 있는 수정에는 직접 실행 사용
- 다단계 작업에서 context window 고갈을 막기 위해 Explore subagent 사용
- 접근 방식 결합: 발견에는 계획, 구현에는 실행

## 3.5 점진적 개선을 위한 반복적 정제

### 핵심 지식:
- 구체적인 입력/출력 예시는 기대사항을 전달하는 가장 효과적인 방법
- **테스트 주도 반복:** 먼저 테스트를 작성하고 실패를 기반으로 반복
- "인터뷰" 패턴: Claude가 질문을 통해 명확하지 않은 설계 고려사항을 드러냄
- 모든 이슈를 한 메시지에 제공할 때(상호 의존)와 순차적으로 제공할 때(독립)의 구분

### 핵심 기술:
- 변환 요구사항을 명확히 하기 위해 구체적 입력/출력 예시 2-3개 제공
- 구현 전에 기대 동작, 엣지 케이스, 성능 요구사항이 있는 테스트 세트 구축
- 인터뷰 패턴으로 설계 측면(cache 무효화, 실패 모드) 드러내기
- 엣지 케이스에 대한 샘플 입력과 기대 출력이 있는 구체적 테스트 케이스 제공

## 3.6 Claude Code를 CI/CD pipeline에 통합

### 핵심 지식:
- 자동화 pipeline의 비대화형 모드를 위한 `-p`(또는 `--print`) 플래그
- CI의 structured output을 위한 `--output-format json`과 `--json-schema`
- CLAUDE.md는 CI에서 트리거된 Claude Code에 프로젝트 context(테스트 표준, 리뷰 기준)를 제공
- **session context 격리:** 코드를 생성한 동일 session은 독립 instance보다 그 코드를 리뷰하는 데 효과가 떨어짐
- `--max-turns`와 `--max-budget-usd`는 무인 실행의 범위를 제한하며, `--system-prompt`는 기본 prompt를 대체하고 `--append-system-prompt`는 기본 prompt에 덧붙임
- `REVIEW.md`: 코드 리뷰 전용 저장소 지시로, base 브랜치에서 읽힘

### 핵심 기술:
- 대화형 입력에서 멈추지 않도록 CI에서 `-p`로 Claude Code 실행
- structured result(예: 인라인 PR 댓글)를 위해 `--output-format json` + `--json-schema` 사용
- 새 커밋 이후 다시 실행할 때 이전 리뷰 결과 포함(새 이슈/미수정 이슈만 보고)
- 테스트 생성 품질을 높이기 위해 CLAUDE.md에 테스트 표준과 사용 가능한 fixture 문서화
- 중복을 피하고 스타일을 일관되게 유지하기 위해 새 테스트 생성 시 기존 테스트 파일을 context에 포함
- `--max-turns`와 `--max-budget-usd`로 CI 실행에 상한 설정
- 리뷰 전용 규칙은 `REVIEW.md`에 두고 일반 규칙은 CLAUDE.md에 유지

---

# 도메인 4: Prompt Engineering과 structured output(20%)

## 4.1 accuracy 향상을 위한 명시적 기준 prompt 설계

### 핵심 지식:
- 명시적 기준은 모호한 지시보다 효과적임(예: "코드와 모순될 때만 댓글 표시" vs "댓글 정확성 확인")
- "더 보수적으로 하라" 같은 일반 지침은 구체적인 범주형 기준보다 효과가 낮음
- false positive가 개발자 신뢰에 미치는 영향: 일부 범주의 높은 false positive 비율은 정확한 범주에 대한 confidence 약화시킴

### 핵심 기술:
- 리뷰 기준 정의: 보고할 것(버그, 보안) vs 무시할 것(사소한 스타일)
- false positive 비율이 높은 범주를 일시적으로 비활성화
- 각 수준별 코드 예시와 함께 명시적 severity 기준 정의

## 4.2 출력 일관성 향상을 위한 Few-shot prompting 사용

### 핵심 지식:
- Few-shot 예시는 일관된 형식의 실행 가능한 출력을 생성하는 가장 효과적인 방법
- Few-shot은 모호한 사례(tool 선택, 테스트 커버리지 공백) 처리를 보여줄 수 있음
- Few-shot은 모델이 기본값을 단순 반복하는 대신 새 패턴으로 일반화하도록 도움
- Few-shot은 extraction 작업에서 환각을 줄일 수 있음

### 핵심 기술:
- 근거와 함께 모호한 시나리오를 위한 목표 예시 2-4개 제공
- 출력 형식(위치, 이슈, severity, 제안 수정)을 보여주는 few-shot 예시 포함
- 허용 가능한 코드 패턴과 실제 이슈를 구분하는 예시 제공
- 서로 다른 구조의 문서에서 올바르게 extraction하는 예시 제공

## 4.3 `tool_use`와 JSON schema로 structured output 강제

### 핵심 지식:
- JSON Schema와 함께 `tool_use`를 사용하는 것은 schema 준수 출력을 보장하고 JSON 구문 오류를 제거하는 가장 신뢰할 수 있는 방법
- `tool_choice: "auto"`에서는 모델이 텍스트를 반환할 수 있고, `"any"`에서는 반드시 tool을 호출해야 하며, 강제 선택은 특정 tool을 선택함
- 엄격한 JSON Schema는 구문 오류를 제거하지만 의미 오류(합계 불일치, 값이 잘못된 필드에 있음)는 막지 못함
- schema 설계: 필수 vs 선택 필드, 확장성을 위한 "other" enum과 세부 문자열

### 핵심 기술:
- JSON Schema가 있는 extraction tool을 정의하고 `tool_use` 결과에서 데이터 parsing
- 여러 schema가 있을 때 structured output을 보장하기 위해 `tool_choice: "any"` 사용
- 특정 tool 호출 강제: `tool_choice: {"type": "tool", "name": "extract_metadata"}`
- 원본에 정보가 없을 수 있으면 값을 지어내지 않도록 필드를 선택/nullable로 설정
- 확장 가능한 범주화를 위해 `"unclear"`와 `"other"` 같은 enum 값과 세부 필드 사용

## 4.4 extraction 품질을 위한 validation, retry, 피드백 루프 구현

### 핵심 지식:
- 오류 피드백 기반 retry: retry prompt에 구체적 validation 오류를 포함해 수정을 유도
- 정보가 원본에 단순히 없을 때 retry는 효과가 없음
- 피드백 루프 설계: 발견을 트리거한 패턴(`detected_pattern`) 추적
- 의미 오류(합계가 맞지 않음) vs 구문 오류(`tool_use`로 처리)

### 핵심 기술:
- 원본 문서, 잘못된 extraction, 구체적 validation 오류를 포함한 후속 prompt
- retry가 효과 없는 시점 식별(필수 정보가 외부 문서에만 있음)
- false positive 분석을 위해 발견 사항에 `detected_pattern` 필드 포함
- 불일치 감지를 위해 `calculated_total`과 `stated_total`을 모두 extraction하는 자기 교정 설계

## 4.5 효율적인 batch 처리 전략 설계

### 핵심 지식:
- Message Batches API: 50% 비용 절감, 최대 24시간 처리 window, 지연 시간 SLA 보장 없음
- batch 처리는 비차단 작업(야간 보고서, 감사)에 적합하고 차단 작업(병합 전 검사)에는 부적합함
- Batch API는 단일 요청 내 멀티턴 tool 호출을 지원하지 않음
- `custom_id` 필드는 batch 내 요청/응답을 연결함

### 핵심 기술:
- 차단 검사는 동기 API 사용, 야간/주간 워크로드는 Batch API 사용
- SLA 요구에 따라 batch 제출 주기 계획(예: 24시간 처리로 30시간 보장을 위해 4시간 window)
- `custom_id`로 식별된 실패 문서만 다시 제출하여 실패 처리
- 대규모 처리 전에 샘플로 prompt 반복 개선

## 4.6 멀티 instance와 다중 패스 리뷰 architecture 설계

### 핵심 지식:
- 자기 리뷰의 한계: 모델은 자신의 추론 context를 유지해 스스로의 결정을 덜 비판할 가능성이 큼
- 생성 context가 없는 독립 리뷰 instance가 미묘한 이슈를 더 잘 찾음
- 다중 패스 리뷰: 주의 분산을 피하기 위해 파일별 로컬 분석과 파일 간 통합 패스 수행

### 핵심 기술:
- 생성 context 없이 변경 사항을 리뷰하도록 두 번째 독립 Claude instance 사용
- 다중 파일 리뷰를 파일별 패스와 파일 간 데이터 흐름 분석용 통합 패스로 분할
- calibration된 방식으로 리뷰를 routing하기 위해 자체 평가 confidence가 있는 validation 패스 사용

---

# 도메인 5: context 관리와 안정성(15%)

## 5.1 중요한 정보를 보존하기 위한 대화 context 관리

### 핵심 지식:
- 점진적 summary의 위험: 숫자 값, 백분율, 날짜가 모호한 summary로 압축됨
- 중간 손실 효과: 모델은 긴 입력의 시작과 끝은 안정적으로 처리하지만 중간의 발견 사항을 놓칠 수 있음
- tool 출력이 관련성에 비해 과도하게 context에 누적될 수 있음(필요한 것은 5개인데 40개 이상의 필드)
- 후속 API 요청에서 전체 대화 기록을 보내는 것의 중요성
- 대화 기록과 검색 결과에 대한 sliding window: 최신 turn은 그대로 유지하고 오래된 것은 summary하거나 제거
- tool 정의도 context를 차지함: 모든 tool의 이름, 설명, schema가 요청마다 전송됨

### 핵심 기술:
- 거래 관련 사실을 summary된 기록 밖의 지속적 "case facts" 블록으로 extraction
- 상세한 tool 출력을 관련 필드로 축소
- 명시적 섹션 제목과 함께 집계 데이터의 시작 부분에 핵심 발견 batch
- subagent가 structured output에 metadata(날짜, source)를 포함하도록 요구
- context를 절약하고 tool 선택을 개선하기 위해 Agent에는 작업에 필요한 tool만 제공

## 5.2 효과적인 escalation 패턴과 모호성 해결 설계

### 핵심 지식:
- 적절한 escalation 트리거: 사람에 대한 명시적 요청, 정책 공백/예외, 진행 불가
- 즉시 escalation(명시적 요청) vs 해결 시도(Agent 범위 내)
- 감정 분석과 모델 confidence 자체 평가는 케이스 복잡도에 대한 신뢰할 수 없는 대리 지표임
- 여러 고객 일치 항목은 heuristic 추측이 아니라 추가 식별자 요청이 필요함

### 핵심 기술:
- system prompt에 few-shot 예시와 함께 명시적 escalation 기준 작성
- 사람에 대한 명시적 요청은 추가 조사 없이 즉시 실행
- 특정 요청에 대해 정책이 모호하거나 침묵할 때 escalation
- tool 결과에 여러 일치 항목이 있으면 추가 식별자 요청

## 5.3 multi-agent 시스템의 오류 전파 전략 구현

### 핵심 지식:
- structured error context(실패 유형, 쿼리, 부분 결과, 대안)는 Coordinator가 더 나은 복구 결정을 내리는 데 필요함
- 접근 실패(타임아웃은 retry 결정 필요)와 유효한 빈 결과(일치 없음)를 구분
- 일반 오류 상태("search unavailable")는 Coordinator로부터 유용한 context를 숨김
- 조용한 억제나 단일 실패로 전체 workflow 중단은 모두 안티패턴

### 핵심 기술:
- structured error context 반환: 실패 유형, 시도한 내용, 부분 결과, 가능한 대안
- 접근 실패와 유효한 빈 결과 구분
- 일시적 실패는 subagent에서 로컬 복구하고, 복구 불가능한 오류만 부분 결과와 함께 전파
- 종합 결과에 커버리지 주석 추가: 근거가 충분한 부분과 공백이 남은 부분

## 5.4 큰 코드베이스 조사 시 효율적인 context 관리

### 핵심 지식:
- 긴 session의 context 저하: 모델이 특정 클래스 대신 "일반적 패턴"을 언급하며 불안정한 답을 내기 시작함
- 스크래치패드 파일은 context 경계 전반에서 핵심 발견을 보존함
- subagent에게 위임하면 상세 탐색 출력을 격리할 수 있음
- 구조화된 상태를 지속하면 크래시 후 복구할 수 있음

### 핵심 기술:
- 메인 Agent는 고수준 조정을 맡기고 구체적 질문에는 subagent 생성
- 핵심 발견을 저장하고 나중에 참조하기 위해 스크래치패드 파일 사용
- 다음 단계 subagent를 만들기 전에 핵심 발견 summary를 작성
- 긴 조사 중 context 사용량을 줄이기 위해 `/compact` 사용

## 5.5 사람의 감독과 confidence calibration을 갖춘 workflow 설계

### 핵심 지식:
- 전체 지표(예: 전체 accuracy 97%)는 특정 문서 유형이나 필드의 낮은 성능을 가릴 수 있음
- 계층화 무작위 sampling은 높은 confidence extraction의 오류율을 측정함
- 라벨링된 validation 세트를 사용한 필드 수준 confidence calibration
- 자동화 전에 문서 유형과 필드 세그먼트별 accuracy validation

### 핵심 기술:
- 새로운 오류 패턴 감지를 위해 계층화 무작위 sampling 구현
- 성능을 안정적으로 validation을 위해 문서 유형별, 필드별 accuracy 분석
- 필드별 confidence 점수를 출력하고 라벨링 데이터로 리뷰 임계값 calibration
- 낮은 confidence 또는 모호한 source의 extraction은 사람 리뷰로 routing

## 5.6 다중 source 종합에서 source 보존과 불확실성 처리

### 핵심 지식:
- "주장 -> source" 매핑을 보존하지 않으면 summary 중 attribution이 손실됨
- structured 매핑은 집계 중에도 보존되어야 함
- 충돌하는 통계는 임의로 한 값을 선택하지 말고 source와 함께 충돌을 주석 처리
- 시간적 차이를 모순으로 잘못 읽지 않도록 발행/수집 날짜 포함

### 핵심 기술:
- subagent가 "주장 -> source" 매핑(URL, 문서명, citation)을 출력하도록 요구
- 안정적인 발견과 논쟁적 발견을 분리하도록 보고서를 structured 형식으로 구성
- 충돌하는 값을 주석과 함께 보존하고 조정을 위해 Coordinator에 전달
- 올바른 시간적 해석을 위해 발행 날짜 포함
- 콘텐츠 유형별 렌더링: 금융 데이터는 표, 뉴스는 산문, 기술 발견은 structured 목록

---

# 실습 과제

## 과제 1: escalation 로직을 갖춘 멀티 tool Agent

**목표:** tool 통합, structured error 처리, escalation을 포함한 Agent 루프를 설계합니다.

**단계:**
1. 상세 설명이 있는 MCP tool 3-4개 정의(tool 선택 테스트를 위해 유사한 tool 2개 포함)
2. `stop_reason`(`"tool_use"` / `"end_turn"`)을 확인하는 Agent 루프 구현
3. structured error 응답 추가: `errorCategory`, `isRetryable`, description
4. 임계값을 초과하는 작업을 차단하고 escalation으로 routing하는 interceptor hook 구현
5. 다면적 요청으로 테스트

**도메인:** 1(Agent architecture), 2(tool과 MCP), 5(context와 안정성)

---

## 과제 2: 팀 개발을 위한 Claude Code 구성

**목표:** CLAUDE.md, 사용자 지정 명령, 경로별 규칙, MCP 서버를 구성합니다.

**단계:**
1. 범용 표준을 포함한 프로젝트 수준 CLAUDE.md 생성
2. 서로 다른 코드 영역을 위한 YAML frontmatter가 있는 `.claude/rules/` 파일 생성(`paths: ["src/api/**/*"]`, `paths: ["**/*.test.*"]`)
3. `context: fork`와 `allowed-tools`가 있는 프로젝트 Skill을 `.claude/skills/` 아래 생성
4. 환경 변수를 사용하는 MCP 서버를 `.mcp.json`에 구성하고 `~/.claude.json`에 개인 override 추가
5. 서로 다른 복잡도의 작업에서 계획 모드와 직접 실행 테스트

**도메인:** 3(Claude Code 구성), 2(tool과 MCP)

---

## 과제 3: structured data extraction pipeline

**목표:** JSON schema, structured output을 위한 `tool_use`, validation/retry 루프, batch 처리.

**단계:**
1. JSON schema가 있는 extraction tool 정의(필수/선택 필드, "other"가 있는 enum, nullable 필드)
2. validation 루프 구축: 오류 시 문서, 잘못된 extraction, 구체적 validation 오류와 함께 retry
3. 서로 다른 구조의 문서를 위한 few-shot 예시 추가
4. Message Batches API를 통한 batch 처리 사용: 문서 100개, `custom_id`로 실패 처리
5. 사람 리뷰로 routing: 필드별 confidence 점수, 문서 유형별 분석

**도메인:** 4(Prompt Engineering), 5(context와 안정성)

---

## 과제 4: multi-agent research pipeline 설계와 디버깅

**목표:** subagent orchestration, context 전달, 오류 전파, source 추적이 포함된 종합.

**단계:**
1. 2개 이상의 subagent를 가진 Coordinator(`allowedTools`에 `"Agent"`(시험 가이드에서는 `"Task"`) 포함, context는 prompt에 명시적으로 전달)
2. 단일 응답에서 여러 `Task` 호출로 subagent를 병렬 실행
3. 구조화된 subagent 출력 요구: claim, quote, source URL, publication date
4. subagent 타임아웃 시뮬레이션: structured error context를 Coordinator에게 반환하고 부분 결과로 계속 진행
5. 충돌 데이터로 테스트: 두 값을 모두 source와 함께 보존하고, 확인된 발견과 논쟁적 발견을 분리

**도메인:** 1(Agent architecture), 2(tool과 MCP), 5(context와 안정성)

---

# 부록: 기술과 개념

| 기술 | 핵심 측면 |
|---|---|
| **Claude Agent SDK** | AgentDefinition, Agent 루프, `stop_reason`, hook(PostToolUse), Task(현재는 Agent tool)를 통한 subagent 생성, `allowedTools` |
| **Model Context Protocol(MCP)** | MCP 서버, tool, resource, `isError`, tool 설명, `.mcp.json`, 환경 변수 |
| **Claude Code** | CLAUDE.md 계층, glob 패턴이 있는 `.claude/rules/`, `.claude/commands/`, SKILL.md가 있는 `.claude/skills/`, 계획 모드, `/compact`, `--resume`, `fork_session`, 권한 규칙, 설정의 hook, `REVIEW.md` |
| **Claude Code CLI** | 비대화형 모드를 위한 `-p` / `--print`, `--output-format json`, `--json-schema`, `--max-turns`, `--max-budget-usd`, `--system-prompt`, `--append-system-prompt`, `--fork-session` |
| **Claude API** | JSON schema를 사용한 `tool_use`, `tool_choice`("auto"/"any"/forced/"none"), `stop_reason`, `max_tokens`, system prompt |
| **Message Batches API** | 50% 비용 절감, 최대 24시간 window, `custom_id`, 멀티턴 tool 호출 없음 |
| **JSON Schema** | 필수 vs 선택, nullable 필드, enum 타입, "other" + detail, strict mode |
| **Pydantic** | schema validation, 의미 오류, validation/retry 루프 |
| **built-in tool** | Read, Write, Edit, Bash, Grep, Glob — 목적과 선택 기준 |
| **Few-shot prompting** | 모호한 상황을 위한 목표 예시, 새 패턴으로 일반화 |
| **prompt chaining** | 집중된 패스로 순차 분해 |
| **context window** | token 예산, 점진적 summary, "lost in the middle", 스크래치패드 파일, sliding window, tool 정의 크기 |
| **session 관리** | Resume, `fork_session`, 이름 있는 session, context 격리 |
| **confidence calibration** | 필드 수준 점수, 라벨링 세트 기반 calibration, 계층화 sampling |

---

# 범위 제외 주제

다음 인접 주제는 시험에 **출제되지 않습니다**.

- Claude 모델 fine-tuning 또는 사용자 지정 모델 학습
- Claude API 인증, billing, 계정 관리
- 특정 프로그래밍 언어나 프레임워크의 상세 구현(tool/schema 구성에 필요한 범위를 넘어서는 내용)
- MCP 서버 배포 또는 호스팅(인프라, 네트워킹, 컨테이너 orchestration)
- Claude의 내부 architecture, 학습 과정, 모델 가중치
- Constitutional AI, RLHF, 안전 학습 방법론
- Embedding 모델 또는 vector database 구현 세부사항
- Computer use(브라우저 자동화, 데스크톱 상호작용)
- 이미지 분석 기능(Vision)
- Streaming API 또는 server-sent events
- Rate limiting, quota, 상세 API 비용 계산
- OAuth, API 키 rotation, 인증 프로토콜 세부사항
- Cloud provider별 구성(AWS, GCP, Azure)
- 성능 benchmark 또는 모델 비교 지표
- Prompt caching 구현 세부사항(존재를 아는 것 이상)
- token 카운팅 알고리즘 또는 토크나이제이션 세부사항

---

# 준비 권장사항

1. **Claude Agent SDK로 Agent를 구축하세요** — tool 호출, 오류 처리, session 관리를 포함한 전체 Agent 루프를 구현합니다. subagent와 명시적 context 전달을 연습하세요.

2. **실제 프로젝트에 Claude Code를 구성하세요** — CLAUDE.md 계층, `.claude/rules/`의 경로별 규칙, `context: fork`와 `allowed-tools`가 있는 Skill, MCP 서버 통합을 사용합니다.

3. **MCP tool을 설계하고 테스트하세요** — 유사 tool을 구분하는 설명을 작성하고, 범주와 retry 플래그가 있는 structured error를 반환하며, 모호한 사용자 요청에 대해 테스트합니다.

4. **데이터 extraction pipeline을 구축하세요** — JSON schema가 있는 `tool_use`, validation/retry 루프, 선택/nullable 필드, Message Batches API를 통한 batch 처리를 사용합니다.

5. **Prompt Engineering을 연습하세요** — 모호한 시나리오를 위한 few-shot 예시, 명시적 리뷰 기준, 큰 코드 리뷰를 위한 다중 패스 architecture를 추가합니다.

6. **context 관리 패턴을 학습하세요** — 상세 출력에서 사실을 extraction하고, 스크래치패드 파일을 사용하며, context 한도를 처리하기 위해 발견 작업을 subagent에게 위임합니다.

7. **escalation과 human-in-the-loop를 이해하세요** — 언제 escalation할지(정책 공백, 명시적 사용자 요청, 진행 불가)와 confidence 기반 routing workflow를 익힙니다.

8. **실제 시험 전에 연습 시험을 보세요.** 같은 시나리오와 형식을 사용합니다.

---

<!-- claude-guides-cta -->
> **온라인으로 연습하기:** Claude 인증 시험 5종 모두를 위한 무료 연습 문제와 시간 제한 모의고사: [claude-guides.com](https://claude-guides.com/ko/?utm_source=github&utm_medium=study_guide&utm_campaign=guide_ko)
