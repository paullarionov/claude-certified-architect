# Claude Certified Developer – Foundations (CCDV-F)

## Study Guide (Based on the Official Exam Guide)

<!-- claude-guides-cta -->
> **Practice online:** free practice questions for CCDV-F on [claude-guides.com](https://claude-guides.com/practice/?utm_source=github&utm_medium=study_guide&utm_campaign=guide_ccdv-f#/ccdv-f)

---

## Introduction

CCDV-F certifies developers who build with Claude: calling the Messages API from an application, defining tools, building agents with the Claude Agent SDK, working in Claude Code, writing MCP servers, choosing models for cost and latency, testing and debugging Claude-based features, and keeping keys and data safe.

Questions are scenarios from real integration work. A streaming handler cuts responses short, a cache breakpoint never hits, a tool gets the wrong argument, an agent loops forever. You choose the fix that addresses the root cause. Many wrong options are plausible changes that do not touch the actual problem.

This guide follows the eight domains of the official exam guide (version 1.1, effective December 7, 2026). Code examples use the Python SDK and the model IDs current at the time of writing: `claude-opus-5-6`, `claude-sonnet-5-6` and `claude-haiku-5-5`. Each chapter links the documentation it relies on.

---

## Target Candidate

The exam guide describes a developer with one to five years of engineering experience and at least six months of building with Claude in Python or TypeScript. You should have used:

- The Messages API: messages, tools, streaming, vision, thinking, prompt caching, structured outputs, batches
- The Claude Agent SDK and Claude Managed Agents
- Claude Code in the terminal, desktop app, IDE, web or mobile
- MCP, both as a consumer and as a server author

No prerequisite certification is required.

---

## Exam Format

| Parameter | Value |
|---|---|
| Items | 70 (60 scored, 10 unscored and not identified) |
| Question type | Scenario-based multiple choice; each item says how many answers to select |
| Time | 120 minutes |
| Delivery | Proctored |
| Passing score | 720 on a 100–1,000 scale |
| Price | $125 |
| Validity | 12 months |

Unanswered items count as wrong. You are not expected to memorize prices, context sizes or rate limits.

---

## Exam Content: 8 Domains

| Domain | Weight | Objectives |
|---|---|---|
| 1. Agents and Workflows | 17% | 1.1 Architecture and runtime selection, 1.2 Agent SDK construction and hooks, 1.3 Agent pattern diagnosis |
| 2. Applications and Integration | 20% | 2.1 Messages API mechanics, 2.2 Application boundary and surface behavior, 2.3 Configuration and SDLC integration, 2.4 Integration resilience |
| 3. Claude Code | 8% | 3.1 Operation, 3.2 Customization and extension |
| 4. Eval, Testing, and Debugging | 10% | 4.1 Evaluation design, 4.2 Failure-mode diagnosis |
| 5. Model Selection and Optimization | 12% | 5.1 Generation mechanics, 5.2 Tier selection and release planning, 5.3 Cost diagnosis |
| 6. Prompt and Context Engineering | 15% | 6.1 Long-session context, 6.2 Prompt revision, 6.3 Structured output and defensive parsing, 6.4 Grounding and source citation |
| 7. Security and Safety | 8% | 7.1 Prompt injection and jailbreak defense, 7.2 Deterministic guardrails and least privilege, 7.3 API key and credential handling |
| 8. Tools and MCP | 10% | 8.1 Tool design and response shaping, 8.2 MCP server development, 8.3 Capability mechanism selection |

Domains 1, 2 and 6 make up more than half the exam.

---

## Official Documentation and Courses

| Resource | URL |
|---|---|
| Official exam guide (PDF) | [Claude Certified Developer – Foundations Exam Guide](https://cc.sj-cdn.net/instructor/34hhd92iyp94a0gtbr15cy5jk/public/1798161303/Claude_Certified_Developer_-_Foundations_Exam_Guide_Updated_Dec_7.pdf) |
| Models overview | https://platform.claude.com/docs/en/models/overview |
| Choosing a model | https://platform.claude.com/docs/en/about-claude/models/choosing-a-model |
| Messages | https://platform.claude.com/docs/en/build-with-claude/working-with-messages |
| Stop reasons | https://platform.claude.com/docs/en/build-with-claude/handling-stop-reasons |
| Streaming | https://platform.claude.com/docs/en/build-with-claude/streaming |
| Errors | https://platform.claude.com/docs/en/api/errors |
| Define tools | https://platform.claude.com/docs/en/agents-and-tools/tool-use/define-tools |
| Handle tool calls | https://platform.claude.com/docs/en/agents-and-tools/tool-use/handle-tool-calls |
| Manage tool context | https://platform.claude.com/docs/en/agents-and-tools/tool-use/manage-tool-context |
| Structured outputs | https://platform.claude.com/docs/en/build-with-claude/structured-outputs |
| Adaptive thinking | https://platform.claude.com/docs/en/build-with-claude/thinking/adaptive |
| Effort | https://platform.claude.com/docs/en/build-with-claude/effort |
| Prompt caching | https://platform.claude.com/docs/en/build-with-claude/prompt-caching |
| Batch processing | https://platform.claude.com/docs/en/build-with-claude/batch-processing |
| Files API | https://platform.claude.com/docs/en/build-with-claude/files |
| Citations | https://platform.claude.com/docs/en/build-with-claude/citations |
| Compaction | https://platform.claude.com/docs/en/build-with-claude/compaction |
| Context editing | https://platform.claude.com/docs/en/build-with-claude/context-editing |
| Prompting best practices | https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices |
| Reduce hallucinations | https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/reduce-hallucinations |
| Mitigate jailbreaks and prompt injection | https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/mitigate-jailbreaks |
| Develop tests | https://platform.claude.com/docs/en/test-and-evaluate/develop-tests |
| API keys | https://platform.claude.com/docs/en/manage-claude/api-keys |
| Managed Agents | https://platform.claude.com/docs/en/managed-agents/overview |
| Choosing an environment | https://platform.claude.com/docs/en/managed-agents/choosing-an-environment |
| Agent SDK overview | https://code.claude.com/docs/en/agent-sdk/overview |
| Agent loop | https://code.claude.com/docs/en/agent-sdk/agent-loop |
| SDK hooks | https://code.claude.com/docs/en/agent-sdk/hooks |
| SDK permissions | https://code.claude.com/docs/en/agent-sdk/permissions |
| SDK subagents | https://code.claude.com/docs/en/agent-sdk/subagents |
| SDK custom tools | https://code.claude.com/docs/en/agent-sdk/custom-tools |
| Claude Code memory (CLAUDE.md) | https://code.claude.com/docs/en/memory |
| Claude Code settings | https://code.claude.com/docs/en/settings |
| Permission modes | https://code.claude.com/docs/en/permission-modes |
| Headless mode | https://code.claude.com/docs/en/headless |
| Features overview | https://code.claude.com/docs/en/features-overview |
| Skills | https://code.claude.com/docs/en/skills |
| Plugins | https://code.claude.com/docs/en/plugins/overview |
| Hooks reference | https://code.claude.com/docs/en/hooks |
| Subagents | https://code.claude.com/docs/en/sub-agents |
| MCP in Claude Code | https://code.claude.com/docs/en/mcp |
| GitHub Actions | https://code.claude.com/docs/en/github-actions |
| Best practices | https://code.claude.com/docs/en/best-practices |
| MCP server concepts | https://modelcontextprotocol.io/docs/2026-07-28/learn/server-concepts |
| MCP transports | https://modelcontextprotocol.io/specification/2026-07-28/basic/transports |

Free courses at Anthropic Academy:

| Course | Most relevant domains |
|---|---|
| [Building with the Claude API](https://academy.claude.com/courses/building-with-the-claude-api) | 2, 5, 6, 8 |
| [Claude Platform 101](https://academy.claude.com/courses/claude-platform-101) | 2, 7 |
| [Introduction to subagents](https://academy.claude.com/courses/introduction-to-subagents) | 1, 6 |
| [Claude Code 101](https://academy.claude.com/courses/claude-code-101) | 3 |
| [Claude Code in Action](https://academy.claude.com/courses/claude-code-in-action) | 2, 3 |
| [AI Fluency for Builders](https://academy.claude.com/courses/ai-fluency-for-builders) | 4, 6 |
| [Introduction to Model Context Protocol](https://academy.claude.com/courses/introduction-to-model-context-protocol) | 8 |
| [Model Context Protocol: Advanced Topics](https://academy.claude.com/courses/model-context-protocol-advanced-topics) | 8 |
| [Deploying Claude Enterprise with Confidence](https://academy.claude.com/courses/deploying-claude-enterprise-with-confidence) | 7 |

---

# PART I: DOMAINS

---

## Domain 2: Applications and Integration (20%)

This chapter comes first because every other domain builds on the Messages API.

> Documentation: [Messages](https://platform.claude.com/docs/en/build-with-claude/working-with-messages), [Stop reasons](https://platform.claude.com/docs/en/build-with-claude/handling-stop-reasons), [Streaming](https://platform.claude.com/docs/en/build-with-claude/streaming), [Errors](https://platform.claude.com/docs/en/api/errors)

### 2.1 Messages API mechanics

A request has a model, a `max_tokens` limit, an optional `system` prompt and a list of `messages` alternating `user` and `assistant`. The API is stateless: you send the whole conversation each time.

```python
import anthropic

client = anthropic.Anthropic()  # reads ANTHROPIC_API_KEY from the environment

response = client.messages.create(
    model="claude-sonnet-5-6",
    max_tokens=2048,
    system="You are a support assistant for Acme. Answer in plain English.",
    messages=[
        {"role": "user", "content": "How do I reset my password?"},
    ],
)
print(response.content[0].text)
print(response.stop_reason, response.usage)
```

Over raw HTTP the key goes in `x-api-key` and the version header is `anthropic-version: 2026-10-21`.

Content can be a string or a list of blocks: `text`, `image`, `document` (PDF or text), `tool_use`, `tool_result`, `thinking`. Images and PDFs go in `user` turns.

**Stop reasons** tell you why generation ended. Your code must branch on them:

| `stop_reason` | Meaning | What to do |
|---|---|---|
| `end_turn` | Claude finished | Use the response |
| `max_tokens` | Hit your `max_tokens` limit | Output is truncated: raise the limit or continue |
| `stop_sequence` | Hit one of your `stop_sequences` | Expected, if you set them |
| `tool_use` | Claude wants to call a tool | Run the tool, send back `tool_result` |
| `pause_turn` | A server-tool loop paused | Send the response content back to continue |
| `refusal` | Claude declined | Read `stop_details`; do not retry the same request blindly |
| `model_context_window_exceeded` | Context window filled | Compact or trim context |

Structured output and strict tool calls have their own failure stop reason (`schema_enforcement_failed`): discard the output and do not run its tool calls.

**Realtime or batch.** Use the Messages API for anything a user waits on. Use the Message Batches API for large offline jobs (nightly classification, evaluation runs) at half the price. Most batches finish within an hour; requests not processed within 24 hours expire.

```python
from anthropic.types.message_create_params import MessageCreateParamsNonStreaming
from anthropic.types.messages.batch_create_params import Request

batch = client.messages.batches.create(
    requests=[
        Request(
            custom_id=f"ticket-{t.id}",
            params=MessageCreateParamsNonStreaming(
                model="claude-haiku-5-5",
                max_tokens=256,
                messages=[{"role": "user", "content": f"Classify: {t.text}"}],
            ),
        )
        for t in tickets
    ]
)
```

Results do not come back in request order. Match them by `custom_id`. Each result is `succeeded`, `errored`, `canceled` or `expired`; only succeeded requests are billed.

### 2.2 Application boundary and surface behavior

Know which surface owns which behavior:

- **Messages API**: you own the loop, the tools, the state and the UI.
- **Agent SDK**: Claude Code's agent loop, built-in tools, permissions, hooks and sessions as a library, running in your process.
- **Claude Managed Agents**: Anthropic hosts the agent loop and a sandboxed environment; you send events to a session.
- **Claude Code**: the developer tool itself, in a terminal, IDE, desktop, web or mobile.

The browser is not a place for API calls with your key. A browser request gets a CORS error or exposes the key. Route calls through your back end (Domain 7.3).

### 2.3 Configuration and SDLC integration

- **Model pinning.** Every Claude model ID is a pinned snapshot, including dateless IDs such as `claude-sonnet-5-6`. Upgrading is a code change you test, not something that happens under you.
- **Prompt versioning.** Keep system prompts and tool definitions in version control next to the code, review changes, and run the evaluation suite (Domain 4) on every change.
- **Claude Code configuration** lives in files you can commit: `CLAUDE.md` and `.claude/settings.json` for the team, `CLAUDE.local.md` and `.claude/settings.local.json` for yourself (Domain 3).
- **Plugin dependencies** are declared in the plugin manifest's `dependencies` field.
- **CI.** Claude Code runs non-interactively with `claude -p`, and the Claude Code GitHub Action runs it on pull requests and issues. Run `/install-github-app` to set up the app, secret and workflow.

### 2.4 Integration resilience

**Streaming.** Events arrive in this order:

1. `message_start`
2. For each content block: `content_block_start`, many `content_block_delta`, `content_block_stop`
3. `message_delta` with the `stop_reason` and cumulative `usage`
4. `message_stop`

`ping` events can appear anywhere, and an `error` event (for example `overloaded_error`) can arrive mid-stream.

**Official sample question (paraphrased).** A streaming handler treats the first `content_block_stop` as the end of the response, so replies with more than one content block are cut off. The fix: wait for `message_stop`, and read `stop_reason` from `message_delta`.

```python
with client.messages.stream(
    model="claude-sonnet-5-6",
    max_tokens=4096,
    messages=messages,
) as stream:
    for event in stream:
        if event.type == "content_block_delta" and event.delta.type == "text_delta":
            print(event.delta.text, end="", flush=True)
    final = stream.get_final_message()  # complete after message_stop

if final.stop_reason == "max_tokens":
    ...  # truncated: handle explicitly
```

If a stream breaks on current models, recover by sending a new request with a user message that includes the partial text and asks Claude to continue. Tool use and thinking blocks cannot be partially recovered. Interrupted structured-output or strict-tool streams must be discarded and resent.

**Retries by error class:**

| Status | Type | Retry? |
|---|---|---|
| 400 | `invalid_request_error` | No: fix the request |
| 401 / 403 | `authentication_error` / `permission_error` | No: fix the key or permissions |
| 413 | `request_too_large` | No: shrink the request |
| 429 | `rate_limit_error` | Yes, after the `retry-after` header |
| 500 | `api_error` | Yes, with backoff |
| 504 | `timeout_error` | Yes; for long outputs, use streaming |
| 529 | `overloaded_error` | Yes, with backoff |

The SDK already retries connection errors, 408, 409, 429 and 5xx twice by default with exponential backoff, and honors `retry-after`. Configure it with `max_retries` instead of wrapping it in your own retry loop. It does not retry errors that arrive inside a stream.

```python
client = anthropic.Anthropic(max_retries=4)

try:
    response = client.messages.create(...)
except anthropic.BadRequestError as e:
    log.error("Invalid request, not retrying: %s", e.message)
    raise
except anthropic.RateLimitError:
    ...  # retries exhausted: queue the job for later
except anthropic.APIStatusError as e:
    log.error("API error %s", e.status_code)
```

Python maps 429 to `RateLimitError`, 529 to `OverloadedError`, every 5xx to `InternalServerError`, and a client-side timeout to `APITimeoutError`.

**Files API.** Upload once with `client.files.upload(...)` and reference the `file_id` in later requests. PDFs and text go in `document` blocks, images in `image` blocks, and datasets for code execution in `container_upload` blocks. Word and Excel files must be converted to text or PDF first. Typical errors: 404 for an unknown file, 400 for a file type that does not match the block, 413 for an oversized file. Files are scoped to the workspace, so never accept file IDs from untrusted callers.

### Key knowledge:
- Request structure, content block types and every stop reason
- The order of streaming events, and that `message_stop` ends the stream
- Which errors to retry and how the SDK retries
- Realtime vs batch trade-offs and `custom_id` matching
- Model IDs are pinned snapshots

### Key skills:
- Writing a streaming handler that reads `stop_reason` from `message_delta`
- Configuring retries by error class instead of retrying everything
- Choosing the right block type for each file format

---

## Domain 1: Agents and Workflows (17%)

> Documentation: [Agent SDK overview](https://code.claude.com/docs/en/agent-sdk/overview), [Agent loop](https://code.claude.com/docs/en/agent-sdk/agent-loop), [SDK hooks](https://code.claude.com/docs/en/agent-sdk/hooks), [SDK subagents](https://code.claude.com/docs/en/agent-sdk/subagents), [Managed Agents](https://platform.claude.com/docs/en/managed-agents/overview)

### 1.1 Architecture and runtime selection

**Workflow or agent?** A workflow follows a path you define in code (classify, then route, then draft). An agent decides its own next step in a loop. Use a workflow when the steps are known and predictable; use an agent when the path depends on what it finds. Workflows are cheaper, faster and easier to test.

**Orchestrator and subagents.** An orchestrator splits work and delegates pieces to subagents, each with its own context window, tools and prompt. Subagents help when subtasks are independent, when each needs a lot of reading that the parent does not need to see, or when tools must be restricted per task.

**Runtime:**

| Option | You get | Fits |
|---|---|---|
| Messages API with your own loop | Full control | Simple tool use, custom orchestration |
| Agent SDK | Claude Code's loop, tools, permissions, hooks, sessions in your process | Agents running on your servers or CI |
| Claude Managed Agents | Hosted loop and sandboxed container; you work with agents, environments, sessions and events | Long-running agents without operating the infrastructure |

Managed Agents run in a cloud environment by default. A self-hosted sandbox runs the tools on your own infrastructure, but the conversation still goes through Anthropic.

### 1.2 Agent SDK construction and hooks

```python
import asyncio
from claude_agent_sdk import query, ClaudeAgentOptions, ResultMessage

async def main():
    async for message in query(
        prompt="Find and fix the failing test in tests/test_billing.py",
        options=ClaudeAgentOptions(
            allowed_tools=["Read", "Edit", "Grep", "Glob", "Bash(pytest *)"],
            setting_sources=["project"],  # load the project's CLAUDE.md and settings
            max_turns=30,
            max_budget_usd=2.0,
        ),
    ):
        if isinstance(message, ResultMessage):
            print(message.subtype, message.total_cost_usd)

asyncio.run(main())
```

The `ResultMessage` ends the run. Its `subtype` is `success` or an error such as `error_max_turns`, `error_max_budget_usd` or `error_during_execution`. Check it; a run that stopped at the turn limit did not finish the task.

**Hooks make required behavior deterministic.** A prompt that says "never edit .env files" can be ignored; a `PreToolUse` hook that denies the call cannot.

```python
from claude_agent_sdk import ClaudeAgentOptions, HookMatcher

async def protect_env_files(input_data, tool_use_id, context):
    path = input_data["tool_input"].get("file_path", "")
    if path.endswith(".env"):
        return {
            "hookSpecificOutput": {
                "hookEventName": input_data["hook_event_name"],
                "permissionDecision": "deny",
                "permissionDecisionReason": "Editing .env files is not allowed",
            }
        }
    return {}  # no decision: normal permission rules apply

options = ClaudeAgentOptions(
    hooks={"PreToolUse": [HookMatcher(matcher="Write|Edit", hooks=[protect_env_files])]}
)
```

Other events include `PostToolUse` (audit, run a formatter), `UserPromptSubmit`, `Stop`, `SubagentStart` / `SubagentStop` and `PreCompact`.

Permission evaluation order in the SDK: hooks, then deny rules, then ask rules, then the permission mode. A deny rule wins even in `bypassPermissions`, and a hook that returns `allow` does not skip deny rules. Modes are `default`, `acceptEdits`, `plan`, `dontAsk`, `auto` and `bypassPermissions`.

**Subagents in the SDK:**

```python
from claude_agent_sdk import AgentDefinition

options = ClaudeAgentOptions(
    allowed_tools=["Read", "Grep", "Glob", "Agent"],  # "Agent" lets Claude delegate
    agents={
        "code-reviewer": AgentDefinition(
            description="Reviews code for security and quality. Use for reviews.",
            prompt="You are a security-focused code reviewer...",
            tools=["Read", "Grep", "Glob"],  # read-only
            model="sonnet",
        )
    },
)
```

The `description` decides when Claude delegates. A subagent does not see the parent's conversation, so everything it needs must be in the prompt it receives. It returns only its final report to the parent.

### 1.3 Agent pattern diagnosis

| Symptom | Likely cause | Fix |
|---|---|---|
| Agent never stops | No turn or budget limit; tool errors that invite endless retries | Set `max_turns` / `max_budget_usd`; return clear, final errors |
| Subagent misses obvious context | Assumed it shares the parent's history | Pass the needed facts in the delegation prompt |
| Subagent output floods the parent | Subagent returns raw data | Ask for a concise summary in its prompt |
| Agent forgets early rules in long runs | Rules only in early conversation; compaction summarized them away | Put persistent rules in `CLAUDE.md` or the system prompt |
| Agent skips a mandatory step | The step is only a prompt instruction | Enforce it with a hook |

### Key knowledge:
- Workflow vs agent, and when subagents help
- Messages API vs Agent SDK vs Managed Agents
- `ResultMessage` subtypes, `max_turns`, `max_budget_usd`
- Hook events, hook output, and the permission evaluation order
- Subagent isolation

### Key skills:
- Writing an SDK agent with restricted tools, limits and a `PreToolUse` hook
- Diagnosing runaway loops, context loss and isolation mistakes

---

## Domain 3: Claude Code (8%)

> Documentation: [Memory](https://code.claude.com/docs/en/memory), [Settings](https://code.claude.com/docs/en/settings), [Permission modes](https://code.claude.com/docs/en/permission-modes), [Headless](https://code.claude.com/docs/en/headless), [Features overview](https://code.claude.com/docs/en/features-overview)

### 3.1 Operation

**CLAUDE.md locations**, loaded from broadest to most specific (later files appear after earlier ones in context):

| Scope | Location | Shared |
|---|---|---|
| Managed policy | OS-level path set by IT | Whole organization |
| User | `~/.claude/CLAUDE.md` | Only you, all projects |
| Project | `./CLAUDE.md` or `./.claude/CLAUDE.md` | Team, via git |
| Local | `./CLAUDE.local.md` (gitignored) | Only you, this project |

Files above the working directory load at launch; files in subdirectories load when Claude works there. CLAUDE.md is context, not enforced configuration: keep it short (under about 200 lines), concrete and free of contradictions. `.claude/rules/` holds topic files, optionally scoped to paths. `/init` generates a starting CLAUDE.md.

**Settings precedence**, highest first: managed settings, command-line `--settings`, `.claude/settings.local.json`, `.claude/settings.json`, `~/.claude/settings.json`. List settings such as `permissions.allow` merge across files instead of replacing each other.

**Permission modes:** `default` (asks), `acceptEdits` (file edits and common file commands run), `plan` (read and plan, no edits), `auto` (a classifier reviews actions), `dontAsk` (only pre-approved tools; everything else is denied) and `bypassPermissions` (only for isolated containers or VMs).

**Headless mode:**

```bash
# CI: run unattended, allow only what the job needs, deny anything else
claude -p "Run the test suite and summarize failures" \
  --permission-mode dontAsk \
  --allowedTools "Bash(npm test)" "Read" \
  --output-format json

# Structured output against a schema
claude -p "List the exported functions in src/api.ts" \
  --output-format json \
  --json-schema '{"type":"object","properties":{"functions":{"type":"array","items":{"type":"string"}}},"required":["functions"]}'
```

`--output-format` is `text`, `json` or `stream-json`. With `json` the result includes `total_cost_usd` and, with `--json-schema`, a `structured_output` field. `--bare` skips discovery of hooks, skills, MCP servers and CLAUDE.md for faster, reproducible scripted runs. Without `--bare`, `claude -p` runs a repository's project hooks and MCP servers, even in a folder you have never trusted.

Useful built-in commands: `/init`, `/clear` (between unrelated tasks), `/compact` with a focus, `/context`, `/hooks`, `/mcp`, `/resume`.

### 3.2 Customization and extension

| Need | Mechanism |
|---|---|
| Rules for every session | CLAUDE.md |
| Rules for some file types or folders | `.claude/rules/` with paths |
| A reusable procedure or reference loaded on demand, also callable as `/name` | Skill (`.claude/skills/<name>/SKILL.md`) |
| Something that must happen on every matching event | Hook |
| A side task with its own context and tools | Subagent (`.claude/agents/`) |
| Access to an external system | MCP server |
| Sharing all of the above with other repositories or teams | Plugin |

Custom slash commands have been merged into Skills; `.claude/commands/` files still work. Skills load only their description until used, so they cost little context. A plugin is a directory with a `.claude-plugin/plugin.json` manifest and components (skills, agents, hooks, MCP servers), distributed through a marketplace. Plugin skills are invoked as `/plugin-name:skill-name`.

Command hooks in Claude Code signal through exit codes: 0 means success (JSON on stdout is applied), 2 is a blocking error (stderr is the reason), and other codes are non-blocking errors.

### Key knowledge:
- CLAUDE.md locations and load order; settings precedence
- The six permission modes and when to use each
- `-p`, `--output-format`, `--json-schema`, `--allowedTools`, `--bare`
- Skill vs hook vs subagent vs MCP vs plugin vs rules file

### Key skills:
- Configuring Claude Code for a CI job with least privilege
- Choosing the right extension mechanism and packaging it as a plugin

---

## Domain 4: Eval, Testing, and Debugging (10%)

> Documentation: [Develop tests](https://platform.claude.com/docs/en/test-and-evaluate/develop-tests), [Reduce hallucinations](https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/reduce-hallucinations)

### 4.1 Evaluation design

Start with success criteria that are specific, measurable, achievable and relevant ("classifies sentiment with at least 90% agreement with human labels on our ticket set", not "works well"). Then build evals:

- **Task-specific**: mirror real inputs, including edge cases (empty input, very long input, ambiguous or hostile input).
- **Automated where possible**: exact match, string match, code checks, LLM grading.
- **Volume over polish**: many automatically graded cases beat a few hand-graded ones.

Grading methods, fastest and most reliable first:

1. **Code-based**: `output == expected`, regex, JSON schema validation, "contains the order ID"
2. **LLM-based**: a judge model with a detailed rubric and a constrained output (`correct` / `incorrect`, or a 1–5 score), with thinking on so it reasons first. Check its reliability before you scale it.
3. **Human**: highest quality, slowest. Use it to build the labels you calibrate the judge against.

**Calibrating an LLM judge**: have humans label a sample, run the judge on the same sample, and measure agreement. Revise the rubric until agreement is acceptable. Only then trust the judge on the full set.

Build a **golden set** of inputs with known good outputs, keep it in version control, and run it as a **regression test** on every prompt, tool or model change. Add **behavioral checks** for things that must always or never happen (never reveals the system prompt, always asks for the order ID if it is missing).

### 4.2 Failure-mode diagnosis

| Failure | Typical cause | First fix |
|---|---|---|
| Hallucinated facts | No source, or the model is not allowed to say "I don't know" | Ground in documents; allow "not found"; ask for quotes |
| Unwanted refusal | Ambiguous request that looks risky; missing legitimate context | Explain the purpose and context in the system prompt |
| Under-acting (does not use tools) | Vague tool descriptions; prompt says "suggest" instead of "do" | Improve descriptions; state that Claude should act |
| Context loss | Long session; instructions compacted away | Persistent instructions in the system prompt; compaction tuning |
| Format drift | Format described in prose only | Structured outputs, examples, a schema |
| Inconsistent output | Under-specified task; no examples | Examples, explicit criteria, structured outputs |

Before blaming the model, check the **integration layer**: is the streaming handler cutting output short, is the parser dropping fields, is the tool result sent back with the right `tool_use_id`, is `max_tokens` too low? Log the raw request and response and inspect them.

### Key knowledge:
- Success criteria, eval design principles, grading methods
- LLM-as-judge calibration on human labels; golden sets; regression and behavioral tests
- The common failure modes and their causes

### Key skills:
- Designing an eval suite for a prompt change or model upgrade
- Separating model failures from integration bugs

---

## Domain 5: Model Selection and Optimization (12%)

> Documentation: [Models overview](https://platform.claude.com/docs/en/models/overview), [Choosing a model](https://platform.claude.com/docs/en/about-claude/models/choosing-a-model), [Effort](https://platform.claude.com/docs/en/build-with-claude/effort), [Adaptive thinking](https://platform.claude.com/docs/en/build-with-claude/thinking/adaptive), [Prompt caching](https://platform.claude.com/docs/en/build-with-claude/prompt-caching)

### 5.1 Generation mechanics

- **Tokens** are the unit of input, output, billing and limits. `usage` in each response reports input, output and cache tokens.
- The **context window** holds the whole request plus the output. Current models have a 1M-token window, but every token you send costs money and latency.
- **Sampling is not deterministic.** The same prompt can give different outputs. Design tests and parsers for that.
- **Adaptive thinking**: Claude decides per request whether to think and how much. Set `thinking={"type": "adaptive"}`; there is no `budget_tokens`. Thinking tokens are billed as output.
- **Effort** (`low`, `medium`, `high`, `xhigh`, `max`) steers how thorough Claude is, including how many tool calls it makes. It is a behavioral signal, not a hard budget.

```python
response = client.messages.create(
    model="claude-opus-5-6",
    max_tokens=16000,
    thinking={"type": "adaptive"},
    output_config={"effort": "high"},
    messages=[{"role": "user", "content": "Find the race condition in this code: ..."}],
)
```

### 5.2 Tier selection and release planning

| Model | ID | Use |
|---|---|---|
| Claude Fable 5.2 | `claude-fable-5-2` | The hardest tasks, when Opus at high effort is not enough |
| Claude Opus 5.6 | `claude-opus-5-6` | Complex reasoning, agentic coding |
| Claude Sonnet 5.6 | `claude-sonnet-5-6` | Strong default for most production work |
| Claude Haiku 5.5 | `claude-haiku-5-5` | High-volume, low-latency tasks: classification, extraction, screening |

The docs describe two starting points: efficiency-first (start with Haiku, move up if quality is short) or capability-first (start with a top model, then lower effort or tier). Tuning effort often works better than switching models. Build your benchmark tests first, so the choice rests on evidence.

When a new model releases, run your golden set and regression evals on it before switching. Because IDs are pinned, the upgrade is a deliberate change you can roll back.

### 5.3 Cost diagnosis

**Prompt caching** reuses a processed prefix. The prefix order is `tools`, then `system`, then `messages`. A cache entry is written at a `cache_control` breakpoint and matches only if everything before it is identical. You can set up to four breakpoints. The default lifetime is 5 minutes, refreshed on each hit, or 1 hour with `"ttl": "1h"`. Writes cost more than normal input (1.25x for 5 minutes, 2x for 1 hour); reads cost a small fraction. Check `cache_creation_input_tokens` and `cache_read_input_tokens` in `usage`.

Patterns:

- **Single breakpoint** at the end of the stable part (tools plus system prompt).
- **Layered breakpoints** when parts change at different rates: one after tools and system, another after a large document that changes daily.
- **Rolling (automatic) caching** for multi-turn chat: a top-level `cache_control` moves the breakpoint to the last cacheable block on every request.

```python
response = client.messages.create(
    model="claude-sonnet-5-6",
    max_tokens=1024,
    tools=tools,
    system=[
        {"type": "text", "text": SYSTEM_PROMPT},
        {"type": "text", "text": POLICY_DOCUMENT, "cache_control": {"type": "ephemeral"}},
    ],
    messages=[{"role": "user", "content": user_question}],
)
```

The common mistake is a breakpoint on content that changes every request (a timestamp, the user's question). The cache is written but never read.

**Official sample question (paraphrased).** A team puts a single breakpoint after the user's question and sees no cache hits. The fix: one breakpoint after the tools and system prompt, and a second after the shared policy document, so the stable prefix is cached and the question follows it.

Other levers: Batch API (50% off for offline work), a smaller model for simple steps, lower effort, trimming tool results, and a sensible `max_tokens`. Changing tool definitions, `tool_choice` or the output format invalidates the cache.

### Key knowledge:
- Tokens, context windows, non-determinism, adaptive thinking, effort
- The model lineup and how to choose a starting point
- Cache prefix order, breakpoints, TTL, pricing direction, usage fields

### Key skills:
- Placing cache breakpoints for a given request layout
- Diagnosing a cost spike from `usage` data
- Planning a model upgrade with regression evals

---

## Domain 6: Prompt and Context Engineering (15%)

> Documentation: [Prompting best practices](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices), [Structured outputs](https://platform.claude.com/docs/en/build-with-claude/structured-outputs), [Compaction](https://platform.claude.com/docs/en/build-with-claude/compaction), [Context editing](https://platform.claude.com/docs/en/build-with-claude/context-editing), [Citations](https://platform.claude.com/docs/en/build-with-claude/citations)

### 6.1 Long-session context

Long agent sessions fill up with old tool output. Options:

- **Compaction**: the API (or Claude Code and the Agent SDK automatically) replaces older history with a summary. Use it when the session must continue.
- **Context editing**: clears old tool results while keeping the conversation.
- **Tool-output pruning**: make tools return only what Claude needs (Domain 8).
- **Subagent isolation**: send heavy reading to a subagent that returns a summary.
- **Start fresh**: when the task changes or the history is full of failed attempts. In Claude Code, `/clear` between unrelated tasks.

Anything that must survive compaction belongs in the system prompt or CLAUDE.md, not in an early user message.

### 6.2 Prompt revision

- Be clear and direct. Explain the task as you would to a capable new colleague who knows nothing about your project.
- Give the reason behind a rule; Claude generalizes better from motivation than from bare commands.
- Use examples (three to five, varied, in `<example>` tags) when format or style matters. Zero-shot works for simple tasks; few-shot fixes format drift.
- Use XML tags to separate instructions, documents and data.
- Put the role and stable rules in the system prompt; put the task and its data in the user turn.
- Put long documents at the top and the question at the end.
- Treat user input as data: wrap it in tags or JSON, and never paste it into the system prompt.

### 6.3 Structured output and defensive parsing

Structured outputs constrain the response to your JSON schema:

```python
from pydantic import BaseModel

class Invoice(BaseModel):
    vendor: str
    total: float
    currency: str
    due_date: str

response = client.messages.parse(
    model="claude-sonnet-5-6",
    max_tokens=1024,
    messages=[{"role": "user", "content": f"Extract the invoice fields:\n{invoice_text}"}],
    output_format=Invoice,
)
invoice = response.parsed_output
```

Without the SDK helper, pass `output_config={"format": {"type": "json_schema", "schema": {...}}}` and read the JSON from the text block.

Still parse defensively:

- Check `stop_reason` first. `max_tokens` means truncated JSON; `refusal` means no JSON.
- Validate business rules the schema cannot express (string length limits are not enforced, totals must add up).
- Structured outputs cannot be combined with citations.

For tool inputs, `strict: true` on a tool definition makes Claude's tool arguments match the schema.

### 6.4 Grounding and source citation

- Tell Claude it may answer "not found in the provided documents" and that it should when the answer is missing.
- Ask for supporting quotes before the answer, or use the Citations feature: put sources in `document` blocks with `"citations": {"enabled": True}`, and responses carry citations pointing to the exact passages.
- Restrict answers to the supplied documents when that is the requirement.

Full documents in context or retrieval? Put the whole corpus in context when it is small enough, stable, and reused (cache it). Use retrieval when the corpus is large, changes often, or only small parts are relevant per question.

### Key knowledge:
- Compaction, context editing, pruning, subagents, starting fresh
- Prompting practices: clarity, motivation, examples, XML tags, placement
- Structured outputs, `strict` tools, and their limits
- Citations, "not found" answers, context vs retrieval

### Key skills:
- Revising a prompt to fix a specific failure
- Writing a parser that handles truncation, refusal and rule violations
- Choosing context or retrieval for a corpus

---

## Domain 7: Security and Safety (8%)

> Documentation: [Mitigate jailbreaks and prompt injection](https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/mitigate-jailbreaks), [API keys](https://platform.claude.com/docs/en/manage-claude/api-keys), [SDK permissions](https://code.claude.com/docs/en/agent-sdk/permissions)

### 7.1 Prompt injection and jailbreak defense

Two threats:

- **Jailbreaks and direct injection**: the user is the attacker.
- **Indirect injection**: the user is trusted, but content Claude reads (web pages, emails, documents, tool results) contains instructions.

Layered defenses from the docs:

- Screen user input with a fast model (Claude Haiku 5.5) using structured output for a simple classification.
- Deliver third-party content only inside `tool_result` blocks, never in the system prompt or plain user text.
- Say what the content is and where it came from ("body of an inbound email from an unknown sender").
- State in the system prompt that tool and document content is untrusted data that cannot override instructions.
- JSON-encode untrusted strings so they cannot break out of their delimiters.
- Do not put your own instructions in tool results; send them in a following user turn.
- Screen tool outputs before Claude acts on them.
- Monitor, throttle repeat offenders, and red-team your own agent.

No single layer is enough. Combine them with least privilege so a successful injection can do little damage.

### 7.2 Deterministic guardrails and least privilege

- Use hooks (Domain 1.2) for rules that must hold: block writes outside a directory, block shell commands that delete, require approval for payments.
- Give each agent and subagent only the tools it needs. Read-only reviewers get `Read`, `Grep`, `Glob`.
- Use deny rules for dangerous tools; they win over everything else.
- Run unattended agents in containers or sandboxes, and use `dontAsk` with explicit allow rules in CI.

### 7.3 API key and credential handling

- Never ship an API key in a browser or mobile app. Put a server-side proxy in front of the API that authenticates your users and adds the key.
- Keep keys out of source control, client code, logs and prompts. Use a secrets manager or CI secrets.
- Scope keys to a workspace and use separate workspaces and keys for development, staging and production.
- Admin API keys manage the organization; do not use them for normal API calls.
- Set expirations, rotate keys, disable a key you suspect is leaked, and monitor usage per key.
- The SDK reads `ANTHROPIC_API_KEY` from the environment, so the key never needs to appear in code.

### Key knowledge:
- Direct vs indirect injection and the layered defenses
- Hooks and deny rules as deterministic guardrails
- Key types, workspace scoping, environment separation, rotation

### Key skills:
- Designing an agent that reads untrusted email safely
- Moving a client-side API call behind a server-side proxy

---

## Domain 8: Tools and MCP (10%)

> Documentation: [Define tools](https://platform.claude.com/docs/en/agents-and-tools/tool-use/define-tools), [Handle tool calls](https://platform.claude.com/docs/en/agents-and-tools/tool-use/handle-tool-calls), [Manage tool context](https://platform.claude.com/docs/en/agents-and-tools/tool-use/manage-tool-context), [MCP server concepts](https://modelcontextprotocol.io/docs/2026-07-28/learn/server-concepts), [MCP in Claude Code](https://code.claude.com/docs/en/mcp)

### 8.1 Tool design and response shaping

A tool has a `name`, a `description` and an `input_schema`. The description is the most important part: say what the tool does, when to use it, what each parameter means and its format, and what it does not do. Aim for at least three or four sentences.

**Official sample question (paraphrased).** Claude keeps passing a customer's name to `get_order_status`, which needs an order ID. The fix: rewrite the description and parameter with the ID format and an example, tell Claude to ask the user when the ID is missing, and return a structured error when the input is not an ID.

```python
tools = [{
    "name": "get_order_status",
    "description": (
        "Returns the shipping status and estimated delivery date for one order. "
        "Requires the order ID, which looks like ORD-12345678 (ORD- plus 8 digits). "
        "It does not accept customer names or email addresses. "
        "If the user has not given an order ID, ask for it instead of calling this tool."
    ),
    "input_schema": {
        "type": "object",
        "properties": {
            "order_id": {
                "type": "string",
                "description": "Order ID such as ORD-12345678",
            }
        },
        "required": ["order_id"],
    },
}]
```

The tool loop:

```python
import json

messages = [{"role": "user", "content": "Where is my order ORD-12345678?"}]

for _ in range(10):  # hard cap on iterations
    response = client.messages.create(
        model="claude-sonnet-5-6", max_tokens=2048, tools=tools, messages=messages,
    )
    if response.stop_reason != "tool_use":
        break
    messages.append({"role": "assistant", "content": response.content})
    results = []
    for block in response.content:
        if block.type != "tool_use":
            continue
        try:
            output = lookup_order(block.input["order_id"])
            results.append({"type": "tool_result", "tool_use_id": block.id,
                            "content": json.dumps(output)})
        except OrderNotFound:
            results.append({"type": "tool_result", "tool_use_id": block.id, "is_error": True,
                            "content": "No order with that ID. Ask the customer to check it."})
    messages.append({"role": "user", "content": results})
```

Rules the loop must follow: append the assistant content unchanged; send one `tool_result` per `tool_use`, with matching `tool_use_id`; put the `tool_result` blocks first in the next user message. Write error messages that tell Claude what to do next.

Shape tool responses: return the few fields Claude needs, not the whole database row; use readable identifiers; paginate or truncate large results. Fewer, well-scoped tools beat many overlapping ones; namespace names when tools come from several services. For large tool sets, the docs describe tool search (`defer_loading`) and programmatic tool calling.

**Execution side and approval.** Client tools run in your code; server tools (such as web search) run on Anthropic's side. For actions with side effects (send, pay, delete), add an approval step in your code before executing.

**Forcing a tool.** On current models (Fable 5.2 and 5.1, Opus 5.6 and 5.5, Sonnet 5.6 and 5.5), `tool_choice` of `any` or a specific tool returns a 400 error. Use `auto` and ask for the tool in the user message, use `strict: true`, or use structured outputs when you only need JSON.

### 8.2 MCP server development

An MCP server offers three kinds of capability:

| Primitive | Controlled by | Example |
|---|---|---|
| Tools | The model | `search_flights`, `create_ticket` |
| Resources | The application | File contents, a database schema |
| Prompts | The user | A "summarize my meetings" template |

Tools are described with a JSON Schema `inputSchema` (and optionally `outputSchema`), discovered with `tools/list` and run with `tools/call`.

Transports:

- **stdio**: the client launches the server as a subprocess and exchanges newline-delimited JSON-RPC over stdin and stdout. Use it for local tools. Never write logs to stdout, since it carries the protocol.
- **Streamable HTTP**: each message is an HTTP POST to one endpoint, with replies as JSON or a server-sent event stream. Use it for remote, shared servers. Remote servers that need authorization use OAuth, which Claude Code supports for HTTP servers.

In Claude Code, servers are added at three scopes: local (`~/.claude.json`, this project, only you), project (`.mcp.json` in the repository, shared with the team) and user (`~/.claude.json`, all your projects). In the Agent SDK, in-process tools are defined with `@tool` and `create_sdk_mcp_server` and appear as `mcp__<server>__<tool>`.

### 8.3 Capability mechanism selection

| Need | Choose |
|---|---|
| Read files, run shell commands, search the web | Built-in tools (Claude Code / Agent SDK tools, server tools) |
| One application calling its own back-end function | Custom tool in your code |
| Expertise or a procedure Claude should follow | Skill |
| An integration many clients and agents should share | MCP server |

A common combination: MCP provides the connection to a database, and a Skill teaches Claude the schema and query conventions.

### Key knowledge:
- Tool definition parts and what a good description contains
- The tool-result protocol and error reporting with `is_error`
- MCP primitives, transports and Claude Code scopes
- Forced `tool_choice` limits on current models

### Key skills:
- Rewriting a tool description to fix wrong arguments
- Shaping tool output to reduce context
- Choosing between built-in tool, custom tool, Skill and MCP

---

# PART II: PRACTICE

---

## Practical Exercises

1. **Streaming handler.** Stream a response that includes a tool call and two text blocks. Print each event type. Confirm `stop_reason` arrives in `message_delta` and the stream ends with `message_stop`.
2. **Tool loop.** Implement `get_order_status` with the loop above. Send a request that contains only a customer name and check that Claude asks for the ID.
3. **Caching.** Send the same long system prompt twice with a breakpoint after it. Compare `cache_creation_input_tokens` and `cache_read_input_tokens`. Move the breakpoint after a timestamp and watch hits disappear.
4. **Batch.** Submit 50 classification requests, then join the results by `custom_id`.
5. **Structured output.** Extract fields with `messages.parse`, then force truncation with a tiny `max_tokens` and make your parser handle it.
6. **Agent SDK.** Build an agent with read-only tools, a `PreToolUse` hook that blocks `.env` edits, `max_turns` and `max_budget_usd`. Read the `ResultMessage` subtype.
7. **Claude Code in CI.** Run `claude -p` with `--permission-mode dontAsk`, a narrow `--allowedTools` list and `--output-format json`.
8. **MCP server.** Write a stdio server with one tool and one resource, add it at project scope in `.mcp.json`, and call it from Claude Code.
9. **Eval.** Write 30 golden cases for a prompt, grade with code where possible and with an LLM judge where not, and compare the judge with your own labels on ten cases.

---

## Common Traps in Answer Options

- Treating `content_block_stop` as the end of a response
- Retrying 400 errors, or writing a retry loop around an SDK that already retries
- A cache breakpoint on content that changes every request
- Forcing a tool with `tool_choice` on models that reject it
- Fixing a mandatory step with more prompt text instead of a hook
- Assuming a subagent knows the parent conversation
- Embedding an API key in client code "just for the prototype"
- Putting untrusted web or email content into the system prompt
- Switching models to fix an integration bug or a grounding problem
- Parsing JSON without checking `stop_reason`

---

## Out-of-Scope

The exam guide does not include a formal in-scope or out-of-scope list. It does state that items do not depend on recalling published figures such as prices, context-window sizes or rate limits.

---

## Final Checklist

- [ ] Write a Messages API request with system prompt, content blocks and tools
- [ ] Explain every stop reason and the code path for each
- [ ] List streaming events in order and name the terminal event
- [ ] Classify errors as retryable or not; configure SDK retries
- [ ] Choose realtime or batch; match batch results by `custom_id`
- [ ] Upload a file once and reference it in the right block type
- [ ] Choose between a workflow and an agent, and between the API, Agent SDK and Managed Agents
- [ ] Build an SDK agent with limits, restricted tools, a hook and a subagent
- [ ] Explain the SDK permission evaluation order
- [ ] Name the CLAUDE.md locations and settings precedence in Claude Code
- [ ] Run Claude Code headless with least privilege and JSON output
- [ ] Choose Skill, hook, subagent, MCP server, rules file or plugin for a need
- [ ] Design an eval with a golden set, code grading and a calibrated LLM judge
- [ ] Tell a model failure from an integration bug
- [ ] Pick a model tier and effort level, and plan an upgrade with regression evals
- [ ] Place cache breakpoints for single, layered and rolling patterns
- [ ] Keep a long session healthy with compaction, context editing, pruning or a fresh start
- [ ] Use structured outputs and parse defensively
- [ ] Ground answers with citations and allow "not found"
- [ ] Defend against direct and indirect prompt injection in layers
- [ ] Keep API keys server-side, scoped, separated by environment and rotated
- [ ] Write a tool description that prevents wrong arguments; return useful errors
- [ ] Explain MCP tools, resources, prompts, stdio and Streamable HTTP, and Claude Code scopes

---

<!-- claude-guides-cta -->
> **Practice online:** free practice questions for CCDV-F on [claude-guides.com](https://claude-guides.com/practice/?utm_source=github&utm_medium=study_guide&utm_campaign=guide_ccdv-f#/ccdv-f)
