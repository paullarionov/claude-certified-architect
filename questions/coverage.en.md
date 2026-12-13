# Claude certification practice · English coverage report

Checked on 2026-12-13. These 260 original questions cover 139 published objectives across five exams. Every item has one best answer, four explanations and section-level documentation links. Each letter is correct 65 times.

The sample links below open the official guide at its illustrative questions. They informed the format only. The practice sets use one answer per question, including where the official exam also supports multiple responses.

Each of the 83 distinct documentation URLs returned HTTP 200 on retrieval and recheck. The banks use the official Markdown editions where available. The status `ai-checked` records AI review. A human review is still separate. The volatility flag highlights dependencies on prices, limits, model support or changing product behavior. Quoted measurements and cost indices in scenarios are hypothetical unless the question explicitly tests documented pricing.

CCAR-F and CCDV-P state only November 2026. Their required ISO date field uses `2026-11-01` to represent the month. The other three guides specify December 7, 2026. Each domain receives its guide weight rounded to a whole number of questions, with half-question ties allocated to meet the requested total.

## Overview

| Bank | Official samples | Questions by domain, in guide order | Total | Objectives | Correct A / B / C / D |
|---|---|---|---:|---:|---|
| [CCAO-F](ccao-f.en.json) | [Guide p. 9](https://cc.sj-cdn.net/instructor/6nizmqk8tpzpfjvt6qmmav7rh/public/1794946609/Claude_Certified_Associate_-_Foundations_Exam_Guide_Updated_Dec_7.pdf#page=9) | 8 / 10 / 7 / 9 / 7 / 9 | 50 | 21/21 | 13 / 13 / 12 / 12 |
| [CCDV-F](ccdv-f.en.json) | [Guide p. 9](https://cc.sj-cdn.net/instructor/6nizmqk8tpzpfjvt6qmmav7rh/public/1794946771/Claude_Certified_Developer_-_Foundations_Exam_Guide_Updated_Dec_7.pdf#page=9) | 9 / 10 / 4 / 5 / 6 / 7 / 4 / 5 | 50 | 24/24 | 12 / 12 / 13 / 13 |
| [CCDV-P](ccdv-p.en.json) | [Guide p. 9](https://cc.sj-cdn.net/instructor/6nizmqk8tpzpfjvt6qmmav7rh/public/1794947325/Claude_Certified_Developer-Professional_Exam_Guide.pdf#page=9) | 9 / 10 / 6 / 5 / 6 / 4 / 5 / 5 | 50 | 25/25 | 13 / 12 / 13 / 12 |
| [CCAR-F](ccar-f.en.json) | [Guide p. 28](https://cc.sj-cdn.net/instructor/6nizmqk8tpzpfjvt6qmmav7rh/public/1794946250/Claude_Certified_Architect_-_Foundations_Exam_Guide.pdf#page=28) | 16 / 11 / 12 / 12 / 9 | 60 | 30/30 | 15 / 15 / 15 / 15 |
| [CCAR-P](ccar-p.en.json) | [Guide p. 11](https://cc.sj-cdn.net/instructor/6nizmqk8tpzpfjvt6qmmav7rh/public/1794946420/Claude_Certified_Architect_-_Professional_Exam_Guide_Updated_Dec_7.pdf#page=11) | 9 / 6 / 11 / 9 / 8 / 3 / 4 | 50 | 39/39 | 12 / 13 / 12 / 13 |

## How to read the mapping

The last three digits identify a question in the linked bank. CCAR-F uses the official task numbers. The other guides list named skills, numbered here in their published order within each domain. Each ID appears under one objective. The Academy links are suggested free courses by topic. The JSON contains the specific evidence for each answer.

Official implementation examples include the [Claude Cookbooks](https://github.com/anthropics/claude-cookbooks#table-of-recipes), [Agent SDK hooks](https://github.com/anthropics/claude-agent-sdk-python#hooks) and [MCP Python SDK](https://github.com/modelcontextprotocol/python-sdk#documentation).

## CCAO-F · Claude Certified Associate – Foundations

[Question bank](ccao-f.en.json) · [Official guide](https://cc.sj-cdn.net/instructor/6nizmqk8tpzpfjvt6qmmav7rh/public/1794946609/Claude_Certified_Associate_-_Foundations_Exam_Guide_Updated_Dec_7.pdf) · [Sample format](https://cc.sj-cdn.net/instructor/6nizmqk8tpzpfjvt6qmmav7rh/public/1794946609/Claude_Certified_Associate_-_Foundations_Exam_Guide_Updated_Dec_7.pdf#page=9)

### 1. Task Definition and Prompting · 15% · 8 questions

[AI Fluency: Framework & Foundations](https://anthropic.skilljar.com/ai-fluency-framework-foundations)

| Objective | Question IDs |
|---|---|
| 1.1 Prompt Construction | 001, 002, 003 |
| 1.2 Task Decomposition and Sequencing | 004, 005 |
| 1.3 Prompt Diagnosis and Iteration | 006, 007, 008 |

### 2. Output Evaluation and Quality Control · 20% · 10 questions

[AI Fluency: Framework & Foundations](https://anthropic.skilljar.com/ai-fluency-framework-foundations) · [AI Capabilities and Limitations](https://anthropic.skilljar.com/ai-capabilities-and-limitations)

| Objective | Question IDs |
|---|---|
| 2.1 Output Evaluation and Fitness for Purpose | 009, 010, 011 |
| 2.2 Hallucination Detection and Verification | 012, 013, 014 |
| 2.3 Review Depth and Escalation | 015, 016 |
| 2.4 Output Adaptation and Format Selection | 017, 018 |

### 3. Capability, Model, and Context Selection · 15% · 7 questions

[Claude 101](https://anthropic.skilljar.com/claude-101) · [AI Capabilities and Limitations](https://anthropic.skilljar.com/ai-capabilities-and-limitations)

| Objective | Question IDs |
|---|---|
| 3.1 Capability Selection | 019, 020 |
| 3.2 Model and Effort Selection | 021, 022 |
| 3.3 Context and Memory Management | 023, 024, 025 |

### 4. Workflow Design and Integration · 18% · 9 questions

[AI Fluency: Framework & Foundations](https://anthropic.skilljar.com/ai-fluency-framework-foundations) · [Introduction to Claude Cowork](https://anthropic.skilljar.com/introduction-to-claude-cowork)

| Objective | Question IDs |
|---|---|
| 4.1 End-to-End Deliverable Workflows | 026, 027, 028 |
| 4.2 Delegation and Workflow Redesign | 029, 030 |
| 4.3 Repeatable Workflow Design | 031, 032 |
| 4.4 Capability Communication | 033, 034 |

### 5. Configuration and Knowledge Management · 15% · 7 questions

[Claude 101](https://anthropic.skilljar.com/claude-101) · [Introduction to agent skills](https://anthropic.skilljar.com/introduction-to-agent-skills)

| Objective | Question IDs |
|---|---|
| 5.1 Project Configuration | 035, 036 |
| 5.2 Connector and Knowledge Management | 037, 038 |
| 5.3 Persistent-Instruction Design | 039 |
| 5.4 Configuration Lifecycle and Degradation | 040, 041 |

### 6. Responsible Use, Data Protection, and Governance · 17% · 9 questions

[Deploying Claude Enterprise with Confidence](https://anthropic.skilljar.com/deploying-claude-enterprise-with-confidence) · [Introduction to Claude Cowork](https://anthropic.skilljar.com/introduction-to-claude-cowork)

| Objective | Question IDs |
|---|---|
| 6.1 Use-Case Appropriateness | 042, 043, 044 |
| 6.2 Data Protection in Practice | 045, 046, 047 |
| 6.3 Policy, Ethics, and Diligence | 048, 049, 050 |


## CCDV-F · Claude Certified Developer – Foundations

[Question bank](ccdv-f.en.json) · [Official guide](https://cc.sj-cdn.net/instructor/6nizmqk8tpzpfjvt6qmmav7rh/public/1794946771/Claude_Certified_Developer_-_Foundations_Exam_Guide_Updated_Dec_7.pdf) · [Sample format](https://cc.sj-cdn.net/instructor/6nizmqk8tpzpfjvt6qmmav7rh/public/1794946771/Claude_Certified_Developer_-_Foundations_Exam_Guide_Updated_Dec_7.pdf#page=9)

### 1. Agents and Workflows · 17% · 9 questions

[Building with the Claude API](https://anthropic.skilljar.com/claude-with-the-anthropic-api) · [Introduction to subagents](https://anthropic.skilljar.com/introduction-to-subagents)

| Objective | Question IDs |
|---|---|
| 1.1 Architecture and Runtime Selection | 001, 002, 003 |
| 1.2 Agent SDK Construction and Hooks | 004, 005, 006 |
| 1.3 Agent Pattern Diagnosis | 007, 008, 009 |

### 2. Applications and Integration · 20% · 10 questions

[Claude Platform 101](https://anthropic.skilljar.com/claude-platform-101) · [Building with the Claude API](https://anthropic.skilljar.com/claude-with-the-anthropic-api)

| Objective | Question IDs |
|---|---|
| 2.1 Messages API Mechanics | 010, 011, 012, 013 |
| 2.2 Application Boundary and Surface Behavior | 014, 015 |
| 2.3 Configuration and SDLC Integration | 016, 017 |
| 2.4 Integration Resilience | 018, 019 |

### 3. Claude Code · 8% · 4 questions

[Claude Code 101](https://anthropic.skilljar.com/claude-code-101) · [Claude Code in Action](https://anthropic.skilljar.com/claude-code-in-action)

| Objective | Question IDs |
|---|---|
| 3.1 Claude Code Operation | 020, 021 |
| 3.2 Claude Code Customization and Extension | 022, 023 |

### 4. Eval, Testing, and Debugging · 10% · 5 questions

[Building with the Claude API](https://anthropic.skilljar.com/claude-with-the-anthropic-api) · [AI Fluency for Builders](https://anthropic.skilljar.com/ai-fluency-for-builders)

| Objective | Question IDs |
|---|---|
| 4.1 Evaluation Design | 024, 025, 026 |
| 4.2 Failure-Mode Diagnosis | 027, 028 |

### 5. Model Selection and Optimization · 12% · 6 questions

[Claude Platform 101](https://anthropic.skilljar.com/claude-platform-101) · [Building with the Claude API](https://anthropic.skilljar.com/claude-with-the-anthropic-api)

| Objective | Question IDs |
|---|---|
| 5.1 Generation Mechanics and Model Options | 029, 030 |
| 5.2 Model Tier Selection and Release Planning | 031, 032 |
| 5.3 Cost Diagnosis and Optimization | 033, 034 |

### 6. Prompt and Context Engineering · 15% · 7 questions

[Building with the Claude API](https://anthropic.skilljar.com/claude-with-the-anthropic-api)

| Objective | Question IDs |
|---|---|
| 6.1 Context Management for Long-Running Sessions | 035, 036 |
| 6.2 Prompt Revision | 037, 038 |
| 6.3 Structured Output and Defensive Parsing | 039, 040 |
| 6.4 Grounding and Source Citation | 041 |

### 7. Security and Safety · 8% · 4 questions

[Building with the Claude API](https://anthropic.skilljar.com/claude-with-the-anthropic-api) · [Deploying Claude Enterprise with Confidence](https://anthropic.skilljar.com/deploying-claude-enterprise-with-confidence)

| Objective | Question IDs |
|---|---|
| 7.1 Prompt Injection and Jailbreak Defense | 042 |
| 7.2 Deterministic Guardrails and Least Privilege | 043 |
| 7.3 API Key and Credential Handling | 044, 045 |

### 8. Tools and MCP · 10% · 5 questions

[Introduction to Model Context Protocol](https://anthropic.skilljar.com/introduction-to-model-context-protocol) · [Model Context Protocol: Advanced Topics](https://anthropic.skilljar.com/model-context-protocol-advanced-topics)

| Objective | Question IDs |
|---|---|
| 8.1 Tool Design and Response Shaping | 046, 047 |
| 8.2 MCP Server Development and Integration | 048, 049 |
| 8.3 Capability Mechanism Selection | 050 |


## CCDV-P · Claude Certified Developer – Professional

[Question bank](ccdv-p.en.json) · [Official guide](https://cc.sj-cdn.net/instructor/6nizmqk8tpzpfjvt6qmmav7rh/public/1794947325/Claude_Certified_Developer-Professional_Exam_Guide.pdf) · [Sample format](https://cc.sj-cdn.net/instructor/6nizmqk8tpzpfjvt6qmmav7rh/public/1794947325/Claude_Certified_Developer-Professional_Exam_Guide.pdf#page=9)

### 1. Advanced Agent Architecture and Orchestration · 17% · 9 questions

[Building with the Claude API](https://anthropic.skilljar.com/claude-with-the-anthropic-api) · [Introduction to subagents](https://anthropic.skilljar.com/introduction-to-subagents)

| Objective | Question IDs |
|---|---|
| 1.1 Multi-Agent Orchestration | 001, 002, 003 |
| 1.2 Durable Execution and State Management | 004, 005 |
| 1.3 Architecture Selection at Scale | 006, 007 |
| 1.4 Context and Memory Architecture | 008, 009 |

### 2. Production Integration, Reliability, and Knowledge Grounding · 20% · 10 questions

[Building with the Claude API](https://anthropic.skilljar.com/claude-with-the-anthropic-api) · [Model Context Protocol: Advanced Topics](https://anthropic.skilljar.com/model-context-protocol-advanced-topics)

| Objective | Question IDs |
|---|---|
| 2.1 Reliability Engineering for Claude Services | 010, 011, 012 |
| 2.2 Scale and Throughput Management | 013, 014 |
| 2.3 Production MCP and Change Management | 015, 016 |
| 2.4 Retrieval and Knowledge Grounding at Scale | 017, 018, 019 |

### 3. Observability and Production Monitoring · 12% · 6 questions

[Claude Platform 101](https://anthropic.skilljar.com/claude-platform-101) · [Building with the Claude API](https://anthropic.skilljar.com/claude-with-the-anthropic-api)

| Objective | Question IDs |
|---|---|
| 3.1 Telemetry and Instrumentation | 020, 021 |
| 3.2 Production Monitoring and Alerting | 022, 023 |
| 3.3 Trace Analysis at Scale | 024, 025 |

### 4. Advanced Debugging and Incident Response · 10% · 5 questions

[Claude Code in Action](https://anthropic.skilljar.com/claude-code-in-action) · [Building with the Claude API](https://anthropic.skilljar.com/claude-with-the-anthropic-api)

| Objective | Question IDs |
|---|---|
| 4.1 Complex Failure Diagnosis | 026, 027, 028 |
| 4.2 Incident Response and Learning Loops | 029, 030 |

### 5. Evaluation Engineering and Quality Assurance · 12% · 6 questions

[Building with the Claude API](https://anthropic.skilljar.com/claude-with-the-anthropic-api) · [AI Fluency for Builders](https://anthropic.skilljar.com/ai-fluency-for-builders)

| Objective | Question IDs |
|---|---|
| 5.1 Evaluation System Design | 031, 032 |
| 5.2 LLM-as-Judge Engineering | 033, 034 |
| 5.3 Online Quality Measurement | 035, 036 |

### 6. Cost and Latency Optimization at Scale · 8% · 4 questions

[Building with the Claude API](https://anthropic.skilljar.com/claude-with-the-anthropic-api)

| Objective | Question IDs |
|---|---|
| 6.1 Cost Architecture at Scale | 037, 038 |
| 6.2 Latency Engineering | 039, 040 |

### 7. Runtime Guardrails and Production Security · 11% · 5 questions

[Model Context Protocol: Advanced Topics](https://anthropic.skilljar.com/model-context-protocol-advanced-topics) · [Deploying Claude Enterprise with Confidence](https://anthropic.skilljar.com/deploying-claude-enterprise-with-confidence)

| Objective | Question IDs |
|---|---|
| 7.1 Runtime Guardrail Systems | 041, 042 |
| 7.2 Threat Defense and Adversarial Testing for Agentic Systems | 043, 044 |
| 7.3 Identity, Secrets, and Audit at Scale | 045 |

### 8. Agent Fleet Operations for Software Delivery · 10% · 5 questions

[Claude Code in Action](https://anthropic.skilljar.com/claude-code-in-action) · [Introduction to subagents](https://anthropic.skilljar.com/introduction-to-subagents)

| Objective | Question IDs |
|---|---|
| 8.1 Parallel Agent Orchestration for Engineering Work | 046, 047 |
| 8.2 Verification and AI Code Review Operations | 048 |
| 8.3 Unattended and Event-Driven Agent Operations | 049 |
| 8.4 Organization-Wide Coding Agent Configuration | 050 |


## CCAR-F · Claude Certified Architect – Foundations

[Question bank](ccar-f.en.json) · [Official guide](https://cc.sj-cdn.net/instructor/6nizmqk8tpzpfjvt6qmmav7rh/public/1794946250/Claude_Certified_Architect_-_Foundations_Exam_Guide.pdf) · [Sample format](https://cc.sj-cdn.net/instructor/6nizmqk8tpzpfjvt6qmmav7rh/public/1794946250/Claude_Certified_Architect_-_Foundations_Exam_Guide.pdf#page=28)

### 1. Agentic Architecture & Orchestration · 27% · 16 questions

[Building with the Claude API](https://anthropic.skilljar.com/claude-with-the-anthropic-api) · [Introduction to subagents](https://anthropic.skilljar.com/introduction-to-subagents)

| Objective | Question IDs |
|---|---|
| 1.1 Design and implement agentic loops for autonomous task execution | 001, 002, 003 |
| 1.2 Orchestrate multi-agent systems with coordinator-subagent patterns | 004, 005 |
| 1.3 Configure subagent invocation, context passing, and spawning | 006, 007 |
| 1.4 Implement multi-step workflows with enforcement and handoff patterns | 008, 009 |
| 1.5 Apply Agent SDK hooks for tool call interception and data normalization | 010, 011 |
| 1.6 Design task decomposition strategies for complex workflows | 012, 013 |
| 1.7 Manage session state, resumption, and forking | 014, 015, 016 |

### 2. Tool Design & MCP Integration · 18% · 11 questions

[Introduction to Model Context Protocol](https://anthropic.skilljar.com/introduction-to-model-context-protocol) · [Model Context Protocol: Advanced Topics](https://anthropic.skilljar.com/model-context-protocol-advanced-topics)

| Objective | Question IDs |
|---|---|
| 2.1 Design effective tool interfaces with clear descriptions and boundaries | 017, 018 |
| 2.2 Implement structured error responses for MCP tools | 019, 020 |
| 2.3 Distribute tools appropriately across agents and configure tool choice | 021, 022 |
| 2.4 Integrate MCP servers into Claude Code and agent workflows | 023, 024, 025 |
| 2.5 Select and apply built-in tools (Read, Write, Edit, Bash, Grep, Glob) effectively | 026, 027 |

### 3. Claude Code Configuration & Workflows · 20% · 12 questions

[Claude Code in Action](https://anthropic.skilljar.com/claude-code-in-action) · [Introduction to agent skills](https://anthropic.skilljar.com/introduction-to-agent-skills)

| Objective | Question IDs |
|---|---|
| 3.1 Configure CLAUDE.md files with appropriate hierarchy, scoping, and modular organization | 028, 029 |
| 3.2 Create and configure custom slash commands and skills | 030, 031 |
| 3.3 Apply path-specific rules for conditional convention loading | 032, 033 |
| 3.4 Determine when to use plan mode vs direct execution | 034, 035 |
| 3.5 Apply iterative refinement techniques for progressive improvement | 036, 037 |
| 3.6 Integrate Claude Code into CI/CD pipelines | 038, 039 |

### 4. Prompt Engineering & Structured Output · 20% · 12 questions

[Building with the Claude API](https://anthropic.skilljar.com/claude-with-the-anthropic-api)

| Objective | Question IDs |
|---|---|
| 4.1 Design prompts with explicit criteria to improve precision and reduce false positives | 040, 041 |
| 4.2 Apply few-shot prompting to improve output consistency and quality | 042, 043 |
| 4.3 Enforce structured output using tool use and JSON schemas | 044, 045 |
| 4.4 Implement validation, retry, and feedback loops for extraction quality | 046, 047 |
| 4.5 Design efficient batch processing strategies | 048, 049 |
| 4.6 Design multi-instance and multi-pass review architectures | 050, 051 |

### 5. Context Management & Reliability · 15% · 9 questions

[Claude Code in Action](https://anthropic.skilljar.com/claude-code-in-action) · [Introduction to subagents](https://anthropic.skilljar.com/introduction-to-subagents)

| Objective | Question IDs |
|---|---|
| 5.1 Manage conversation context to preserve critical information across long interactions | 052 |
| 5.2 Design effective escalation and ambiguity resolution patterns | 053, 054 |
| 5.3 Implement error propagation strategies across multi-agent systems | 055 |
| 5.4 Manage context effectively in large codebase exploration | 056, 057 |
| 5.5 Design human review workflows and confidence calibration | 058 |
| 5.6 Preserve information provenance and handle uncertainty in multi-source synthesis | 059, 060 |


## CCAR-P · Claude Certified Architect – Professional

[Question bank](ccar-p.en.json) · [Official guide](https://cc.sj-cdn.net/instructor/6nizmqk8tpzpfjvt6qmmav7rh/public/1794946420/Claude_Certified_Architect_-_Professional_Exam_Guide_Updated_Dec_7.pdf) · [Sample format](https://cc.sj-cdn.net/instructor/6nizmqk8tpzpfjvt6qmmav7rh/public/1794946420/Claude_Certified_Architect_-_Professional_Exam_Guide_Updated_Dec_7.pdf#page=11)

### 1. Solution Design and Architecture · 18% · 9 questions

[Building with the Claude API](https://anthropic.skilljar.com/claude-with-the-anthropic-api) · [Introduction to subagents](https://anthropic.skilljar.com/introduction-to-subagents)

| Objective | Question IDs |
|---|---|
| 1.1 Task Delegation Between Claude and Humans | 001 |
| 1.2 End-to-End Architecture Evaluation | 002, 003 |
| 1.3 Architectural Pattern Selection | 004, 005 |
| 1.4 Orchestrator and Subagent Decomposition | 006, 007 |
| 1.5 Value-Based Architectural Decisions | 008 |
| 1.6 Deployment Surface and Agent Runtime Selection | 009 |

### 2. Claude Models, Prompting, and Context Engineering · 13% · 6 questions

[Building with the Claude API](https://anthropic.skilljar.com/claude-with-the-anthropic-api)

| Objective | Question IDs |
|---|---|
| 2.1 Model Tier Selection | 010 |
| 2.2 System Prompt Diagnosis and Revision | 011 |
| 2.3 Prompting Technique Selection | 012 |
| 2.4 Context Composition and Token Economics | 013 |
| 2.5 Cache Breakpoints and Reusable Packaging | 014 |
| 2.6 Reasoning Effort and Context Lifecycle | 015 |

### 3. Integration · 21% · 11 questions

[Introduction to Model Context Protocol](https://anthropic.skilljar.com/introduction-to-model-context-protocol) · [Model Context Protocol: Advanced Topics](https://anthropic.skilljar.com/model-context-protocol-advanced-topics)

| Objective | Question IDs |
|---|---|
| 3.1 Least-Privilege Tool Configuration | 016, 017 |
| 3.2 Authentication and Authorization Posture | 018, 019 |
| 3.3 Relieving the Binding Performance Constraint | 020 |
| 3.4 Instrumentation and Monitoring Gaps | 021 |
| 3.5 Retrieval Architecture Selection | 022, 023 |
| 3.6 Connection Mechanism Selection | 024 |
| 3.7 Progressive Discovery vs. Monolithic Context Loading | 025 |
| 3.8 Production Reliability Controls | 026 |

### 4. Evaluation, Testing, and Optimization · 17% · 9 questions

[Building with the Claude API](https://anthropic.skilljar.com/claude-with-the-anthropic-api) · [AI Fluency for Builders](https://anthropic.skilljar.com/ai-fluency-for-builders)

| Objective | Question IDs |
|---|---|
| 4.1 Evaluation Coverage Gaps | 027, 028 |
| 4.2 Deriving Evaluations from Business Processes | 029 |
| 4.3 LLM-as-Judge Design and Bias | 030 |
| 4.4 Experimental Design for Configuration Comparison | 031, 032 |
| 4.5 Root-Cause Isolation from Logs and Traces | 033 |
| 4.6 Cost and Latency Optimization | 034 |
| 4.7 Model Version Migration | 035 |

### 5. Governance, Safety, and Risk Management · 16% · 8 questions

[Model Context Protocol: Advanced Topics](https://anthropic.skilljar.com/model-context-protocol-advanced-topics) · [Deploying Claude Enterprise with Confidence](https://anthropic.skilljar.com/deploying-claude-enterprise-with-confidence)

| Objective | Question IDs |
|---|---|
| 5.1 Guardrail Placement | 036, 037 |
| 5.2 Prompt Injection Surface and Controls | 038, 039 |
| 5.3 Risk Assessment and Ranking | 040 |
| 5.4 Human-in-the-Loop Checkpoints | 041 |
| 5.5 Architectural Controls for Compliance Obligations | 042 |
| 5.6 Bias Source Identification and Mitigation | 043 |

### 6. Stakeholder Communication and Lifecycle Management · 7% · 3 questions

[Deploying Claude Enterprise with Confidence](https://anthropic.skilljar.com/deploying-claude-enterprise-with-confidence) · [AI Fluency for Builders](https://anthropic.skilljar.com/ai-fluency-for-builders)

| Objective | Question IDs |
|---|---|
| 6.1 Unsupportable Commitments in Requirements and SLAs | 044 |
| 6.2 Architecture Decision Records | 045 |
| 6.3 Operational Handoff Completeness | 046 |

### 7. Developer Productivity and Operational Enablement · 8% · 4 questions

[Claude Code in Action](https://anthropic.skilljar.com/claude-code-in-action) · [Introduction to agent skills](https://anthropic.skilljar.com/introduction-to-agent-skills)

| Objective | Question IDs |
|---|---|
| 7.1 Packaging and Distributing Claude Code Workflows | 047 |
| 7.2 Agent SDK and Claude Code Configuration | 048, 049 |
| 7.3 Accountability for AI-Generated Code | 050 |
