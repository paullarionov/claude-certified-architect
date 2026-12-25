# CCAR-F · Claude Certified Architect – Foundations

Solution architects who design and ship production applications with Claude: agentic systems on the Claude Agent SDK, Claude Code in team and CI/CD workflows, MCP integrations, structured extraction and the trade-offs between them.

**[▶ Practice CCAR-F online](https://claude-guides.com/practice/#/ccar-f)** · [Exam page and study plan](https://claude-guides.com/exams/ccar-f/) · [Practice questions on GitHub](practice.en.md) (60) · [Question bank (JSON)](questions.en.json) · [Official exam guide (PDF)](https://cc.sj-cdn.net/instructor/34hhd92iyp94a0gtbr15cy5jk/public/1798161298/Claude_Certified_Architect_-_Foundations_Exam_Guide_v1.2.pdf) · [Official sample questions](https://cc.sj-cdn.net/instructor/34hhd92iyp94a0gtbr15cy5jk/public/1798161298/Claude_Certified_Architect_-_Foundations_Exam_Guide_v1.2.pdf#page=28) · [All exams](../README.md)

The repository's [study guide](../../guide_en.md) covers this exam in 18 languages (see the [main page](../../README.md#study-guide)).

## Exam format

From the official exam guide (version 1.2, effective December 2026). Check the guide before booking: Anthropic may change these details.

| | |
|---|---|
| Level | Architect · Foundations |
| Items | 60 |
| Item format | Scenario-based multiple choice; 4 scenarios drawn from a bank of 6 |
| Time limit | 120 minutes |
| Delivery | Proctored, online or at a test center |
| Passing score | 720 on a 100–1,000 scale |
| Fee | $125 USD |
| Validity | 12 months |
| Prerequisites | None. |

## What changed in this guide

Checked on December 25, 2026: Anthropic re-issued version 1.2 as a new PDF at a new address. Compared with the version 1.2 file linked here before, the only change is the printed accommodations address, which now spells out [Pearson VUE's accommodations page for Anthropic exams](https://www.pearsonvue.com/us/en/test-takers/accommodations/pearson_approve.anthropic.html), the page the link already pointed to. The format, domains, weights, scenarios, task statements and sample questions are the same, so the practice questions did not change. The changes from version 1.1 to 1.2 are listed in the next section.

## What changed in exam guide 1.2

- All items are now scenario-based multiple choice. Version 1.1 also listed multiple-response items, where each item said how many answers to pick.
- Item count, time limit, passing score, fee, domain weights and the six scenarios are the same as in 1.1.
- The 30 task statements keep their numbers and titles. The 12 official sample questions did not change.
- 3.1 now covers permission rules in Claude Code settings files and Claude Code hooks, and choosing between a CLAUDE.md instruction (a preference), a permission rule (a prohibition) and a hook (an action that must run every time).
- 3.6 now covers `--max-turns` and `--max-budget-usd` to cap turns and spend in non-interactive runs, `--system-prompt` and `--append-system-prompt`, and `REVIEW.md` as review-only repository instructions.
- 5.1 now covers sliding windows over conversation history and retrieved results, and the context that tool definitions take up.
- The in-scope topic list gained a line for these Claude Code controls and CI/CD limits.
- Not yet covered here: no question in this bank tests the points added to 3.1, 3.6 and 5.1. Questions 028, 029, 038, 039 and 052 test the points that were already in 1.1.

## Domains

| # | Domain | Weight | Practice questions |
|---:|---|---:|---:|
| 1 | [Agentic Architecture & Orchestration](practice.en.md#domain-1) | 27% | 16 |
| 2 | [Tool Design & MCP Integration](practice.en.md#domain-2) | 18% | 11 |
| 3 | [Claude Code Configuration & Workflows](practice.en.md#domain-3) | 20% | 12 |
| 4 | [Prompt Engineering & Structured Output](practice.en.md#domain-4) | 20% | 12 |
| 5 | [Context Management & Reliability](practice.en.md#domain-5) | 15% | 9 |

Questions per domain follow the blueprint weights, rounded to whole questions.

## Objectives and questions

Objective numbers are the official task numbers. Each question is listed under one objective. Under each domain heading are free Claude Academy courses on the topic.

### 1. Agentic Architecture & Orchestration · 27% · 16 questions

[Building with the Claude API](https://academy.claude.com/courses/building-with-the-claude-api) · [Introduction to subagents](https://academy.claude.com/courses/introduction-to-subagents)

| Objective | Question IDs |
|---|---|
| 1.1 Design and implement agentic loops for autonomous task execution | [001](practice.en.md#ccar-f-001), [002](practice.en.md#ccar-f-002), [003](practice.en.md#ccar-f-003) |
| 1.2 Orchestrate multi-agent systems with coordinator-subagent patterns | [004](practice.en.md#ccar-f-004), [005](practice.en.md#ccar-f-005) |
| 1.3 Configure subagent invocation, context passing, and spawning | [006](practice.en.md#ccar-f-006), [007](practice.en.md#ccar-f-007) |
| 1.4 Implement multi-step workflows with enforcement and handoff patterns | [008](practice.en.md#ccar-f-008), [009](practice.en.md#ccar-f-009) |
| 1.5 Apply Agent SDK hooks for tool call interception and data normalization | [010](practice.en.md#ccar-f-010), [011](practice.en.md#ccar-f-011) |
| 1.6 Design task decomposition strategies for complex workflows | [012](practice.en.md#ccar-f-012), [013](practice.en.md#ccar-f-013) |
| 1.7 Manage session state, resumption, and forking | [014](practice.en.md#ccar-f-014), [015](practice.en.md#ccar-f-015), [016](practice.en.md#ccar-f-016) |

### 2. Tool Design & MCP Integration · 18% · 11 questions

[Introduction to Model Context Protocol](https://academy.claude.com/courses/introduction-to-model-context-protocol) · [Model Context Protocol: Advanced Topics](https://academy.claude.com/courses/model-context-protocol-advanced-topics)

| Objective | Question IDs |
|---|---|
| 2.1 Design effective tool interfaces with clear descriptions and boundaries | [017](practice.en.md#ccar-f-017), [018](practice.en.md#ccar-f-018) |
| 2.2 Implement structured error responses for MCP tools | [019](practice.en.md#ccar-f-019), [020](practice.en.md#ccar-f-020) |
| 2.3 Distribute tools appropriately across agents and configure tool choice | [021](practice.en.md#ccar-f-021), [022](practice.en.md#ccar-f-022) |
| 2.4 Integrate MCP servers into Claude Code and agent workflows | [023](practice.en.md#ccar-f-023), [024](practice.en.md#ccar-f-024), [025](practice.en.md#ccar-f-025) |
| 2.5 Select and apply built-in tools (Read, Write, Edit, Bash, Grep, Glob) effectively | [026](practice.en.md#ccar-f-026), [027](practice.en.md#ccar-f-027) |

### 3. Claude Code Configuration & Workflows · 20% · 12 questions

[Claude Code in Action](https://academy.claude.com/courses/claude-code-in-action) · [Introduction to agent skills](https://academy.claude.com/courses/introduction-to-agent-skills)

| Objective | Question IDs |
|---|---|
| 3.1 Configure CLAUDE.md files with appropriate hierarchy, scoping, and modular organization | [028](practice.en.md#ccar-f-028), [029](practice.en.md#ccar-f-029) |
| 3.2 Create and configure custom slash commands and skills | [030](practice.en.md#ccar-f-030), [031](practice.en.md#ccar-f-031) |
| 3.3 Apply path-specific rules for conditional convention loading | [032](practice.en.md#ccar-f-032), [033](practice.en.md#ccar-f-033) |
| 3.4 Determine when to use plan mode vs direct execution | [034](practice.en.md#ccar-f-034), [035](practice.en.md#ccar-f-035) |
| 3.5 Apply iterative refinement techniques for progressive improvement | [036](practice.en.md#ccar-f-036), [037](practice.en.md#ccar-f-037) |
| 3.6 Integrate Claude Code into CI/CD pipelines | [038](practice.en.md#ccar-f-038), [039](practice.en.md#ccar-f-039) |

### 4. Prompt Engineering & Structured Output · 20% · 12 questions

[Building with the Claude API](https://academy.claude.com/courses/building-with-the-claude-api)

| Objective | Question IDs |
|---|---|
| 4.1 Design prompts with explicit criteria to improve precision and reduce false positives | [040](practice.en.md#ccar-f-040), [041](practice.en.md#ccar-f-041) |
| 4.2 Apply few-shot prompting to improve output consistency and quality | [042](practice.en.md#ccar-f-042), [043](practice.en.md#ccar-f-043) |
| 4.3 Enforce structured output using tool use and JSON schemas | [044](practice.en.md#ccar-f-044), [045](practice.en.md#ccar-f-045) |
| 4.4 Implement validation, retry, and feedback loops for extraction quality | [046](practice.en.md#ccar-f-046), [047](practice.en.md#ccar-f-047) |
| 4.5 Design efficient batch processing strategies | [048](practice.en.md#ccar-f-048), [049](practice.en.md#ccar-f-049) |
| 4.6 Design multi-instance and multi-pass review architectures | [050](practice.en.md#ccar-f-050), [051](practice.en.md#ccar-f-051) |

### 5. Context Management & Reliability · 15% · 9 questions

[Claude Code in Action](https://academy.claude.com/courses/claude-code-in-action) · [Introduction to subagents](https://academy.claude.com/courses/introduction-to-subagents)

| Objective | Question IDs |
|---|---|
| 5.1 Manage conversation context to preserve critical information across long interactions | [052](practice.en.md#ccar-f-052) |
| 5.2 Design effective escalation and ambiguity resolution patterns | [053](practice.en.md#ccar-f-053), [054](practice.en.md#ccar-f-054) |
| 5.3 Implement error propagation strategies across multi-agent systems | [055](practice.en.md#ccar-f-055) |
| 5.4 Manage context effectively in large codebase exploration | [056](practice.en.md#ccar-f-056), [057](practice.en.md#ccar-f-057) |
| 5.5 Design human review workflows and confidence calibration | [058](practice.en.md#ccar-f-058) |
| 5.6 Preserve information provenance and handle uncertainty in multi-source synthesis | [059](practice.en.md#ccar-f-059), [060](practice.en.md#ccar-f-060) |

## About these questions

- Each has one best answer, like the multiple-choice items on the real exam.
- Every option has an explanation, and every question links the documentation section it is based on.
- Status `ai-checked`: reviewed by AI, not yet by a human. 5 questions are marked volatile because they depend on prices, limits or model support that change.
- Found a mistake? Open an issue or a pull request against `questions.en.json`; `python3 utils/validate_questions.py` checks the format.
