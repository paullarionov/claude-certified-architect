# Claude Certified Associate – Foundations (CCAO-F)

## Study Guide (Based on the Official Exam Guide)

<!-- claude-guides-cta -->
> **Practice online:** free practice questions for CCAO-F on [claude-guides.com](https://claude-guides.com/practice/?utm_source=github&utm_medium=study_guide&utm_campaign=guide_ccao-f#/ccao-f)

---

## Introduction

CCAO-F is the certification for people who use Claude at work without writing software: operations, marketing, project management, HR, education, finance and similar roles. It checks whether you can turn a business goal into a well-specified task, judge whether the output is good enough to use, pick the right Claude feature and model, build workflows your team can repeat, and handle data responsibly.

Every question is a short workplace scenario. You are not asked to recall prices, context-window sizes or rate limits. You are asked what a careful professional would do next: which prompt change fixes the problem, which layer of a Project is causing a bad draft, which step of a workflow must stay with a human, which data must not be uploaded.

This guide follows the six domains of the official exam guide (version 1.1, effective December 7, 2026). Each chapter explains what the domain tests, the concepts behind it, example prompts, and lists of key knowledge and skills. Product details come from the Claude Help Center; links are given in each chapter.

---

## Target Candidate

The exam is written for a knowledge worker who uses Claude regularly in a professional role. You should be comfortable with:

- Claude.ai chats, Projects (instructions, knowledge, project memory) and artifacts
- Choosing a model and effort level, and knowing when research or web search is the right tool
- Skills (Anthropic, organization-provided and custom) and connectors such as Google Drive and Gmail
- Memory, incognito chats and your organization's data rules
- Checking output: citations, figures, names, quotes and tone

No programming is required. Code execution appears in the exam only as a capability you choose (for exact calculations or file creation), not as code you write.

---

## Exam Format

| Parameter | Value |
|---|---|
| Items | 70 (60 scored, 10 unscored and not identified) |
| Question type | Scenario-based multiple choice; each item says how many answers to select |
| Time | 120 minutes |
| Delivery | Proctored |
| Passing score | 720 on a 100–1,000 scale |
| Price | $99 |
| Validity | 12 months |
| Prerequisites | None |

Unanswered items count as wrong, so answer everything.

---

## Exam Content: 6 Domains

| Domain | Weight | Objectives |
|---|---|---|
| 1. Task Definition and Prompting | 15% | 1.1 Prompt construction, 1.2 Task decomposition and sequencing, 1.3 Prompt diagnosis and iteration |
| 2. Output Evaluation and Quality Control | 20% | 2.1 Fitness for purpose, 2.2 Hallucination detection and verification, 2.3 Review depth and escalation, 2.4 Output adaptation and format |
| 3. Capability, Model, and Context Selection | 15% | 3.1 Capability selection, 3.2 Model and effort selection, 3.3 Context and memory management |
| 4. Workflow Design and Integration | 18% | 4.1 End-to-end deliverable workflows, 4.2 Delegation and workflow redesign, 4.3 Repeatable workflow design, 4.4 Capability communication |
| 5. Configuration and Knowledge Management | 15% | 5.1 Project configuration, 5.2 Connector and knowledge management, 5.3 Persistent-instruction design, 5.4 Configuration lifecycle and degradation |
| 6. Responsible Use, Data Protection, and Governance | 17% | 6.1 Use-case appropriateness, 6.2 Data protection in practice, 6.3 Policy, ethics, and diligence |

Domain 2 carries the most weight. If you have little time, spend it on verification and review depth.

---

## Official Documentation and Courses

| Resource | URL |
|---|---|
| Official exam guide (PDF) | [Claude Certified Associate – Foundations Exam Guide](https://cc.sj-cdn.net/instructor/6nizmqk8tpzpfjvt6qmmav7rh/public/1794946609/Claude_Certified_Associate_-_Foundations_Exam_Guide_Updated_Dec_7.pdf) |
| Projects | https://support.claude.com/en/articles/9517075-what-are-projects |
| RAG for Projects | https://support.claude.com/en/articles/11473015-retrieval-augmented-generation-rag-for-projects |
| Personalization (profile instructions) | https://support.claude.com/en/articles/10185728-use-claude-s-personalization-features |
| Chat search and memory | https://support.claude.com/en/articles/11817273-use-claude-s-chat-search-and-memory-to-build-on-previous-context |
| Incognito chats | https://support.claude.com/en/articles/12260368-use-incognito-chats |
| Model, effort and thinking settings | https://support.claude.com/en/articles/8664678-change-the-model-effort-and-thinking-settings |
| Web search, extended thinking or research | https://support.claude.com/en/articles/11095361-when-should-i-use-web-search-extended-thinking-and-research |
| Research | https://support.claude.com/en/articles/11088861-use-research-on-claude |
| Artifacts | https://support.claude.com/en/articles/17153992-what-are-artifacts-and-how-do-i-use-them |
| Creating and editing files | https://support.claude.com/en/articles/12111783-create-and-edit-files-with-claude |
| What Skills are | https://support.claude.com/en/articles/12512176-what-are-skills |
| Using Skills | https://support.claude.com/en/articles/12512180-use-skills-in-claude |
| Creating custom Skills | https://support.claude.com/en/articles/12512198-how-to-create-custom-skills |
| Connectors | https://support.claude.com/en/articles/11176164-use-connectors-to-extend-claude-s-capabilities |
| Google Workspace connectors | https://support.claude.com/en/articles/10166901-use-google-workspace-connectors |
| Using Cowork safely | https://support.claude.com/en/articles/13364135-use-claude-cowork-safely |
| Anthropic Usage Policy | https://www.anthropic.com/legal/aup |

Free courses at Anthropic Academy that map to the domains:

| Course | Most relevant domains |
|---|---|
| [AI Fluency: Framework & Foundations](https://academy.claude.com/courses/ai-fluency-framework-foundations) | 1, 2, 4, 6 |
| [AI Capabilities and Limitations](https://academy.claude.com/courses/ai-capabilities-and-limitations) | 2, 3 |
| [Claude 101](https://academy.claude.com/courses/claude-101) | 1, 3, 5 |
| [Introduction to Claude Cowork](https://academy.claude.com/courses/introduction-to-claude-cowork) | 4, 6 |
| [Introduction to agent skills](https://academy.claude.com/courses/introduction-to-agent-skills) | 4, 5 |
| [Deploying Claude Enterprise with Confidence](https://academy.claude.com/courses/deploying-claude-enterprise-with-confidence) | 5, 6 |

---

## A Frame for the Whole Exam: the 4D Framework

The AI Fluency course organizes good AI use into four competencies. The exam guide uses the same vocabulary, and many questions are easier once you see which "D" is missing.

| Competency | Question it answers | Where it shows up in the exam |
|---|---|---|
| **Delegation** | Should this work go to Claude at all, and which parts? | Domains 3, 4 and 6 |
| **Description** | Have I told Claude what it needs: the product I want, the process to follow, the way it should behave? | Domains 1 and 5 |
| **Discernment** | Is the output accurate, complete and fit for its audience? | Domain 2 |
| **Diligence** | Am I taking responsibility: being open about AI use, checking before I share, following policy? | Domains 2 and 6 |

The course also describes three modes of working with AI: automation (Claude does a defined task), augmentation (you and Claude think together) and agency (Claude acts on your behalf with some independence). The more agency you give, the more the delegation and diligence questions matter.

---

# PART I: DOMAINS

---

## Domain 1: Task Definition and Prompting (15%)

### What the exam tests

Whether you can write a prompt that gives Claude everything it cannot know on its own, break larger work into steps, and work out why a prompt failed before you rewrite it.

### 1.1 Prompt construction

Claude knows nothing about your company, your audience, your past decisions or what "good" looks like to your manager unless you say so. A useful prompt usually covers:

- **Role or perspective**: who Claude should act as, or who the reader is
- **Context**: background, constraints, what has already been decided, source material
- **Task**: the specific thing to produce, with the decision or action it supports
- **Output format**: length, structure, tone, file type
- **Criteria**: what would make the result acceptable

Weak prompt:

```text
Write an email about the office move.
```

Stronger prompt:

```text
I'm the operations manager at a 60-person company. We are moving from
Floor 3 to Floor 7 of the same building on March 14. Staff must pack
their desks by March 12; IT will move computers over the weekend.
Write an email to all staff that explains the dates, what they need
to do, and who to ask (facilities@example.com). Keep it under 200
words, friendly but direct, with the three deadlines as a bulleted list.
```

The second prompt supplies facts Claude could not guess, names the audience, sets a length and says what must stand out.

### 1.2 Task decomposition and sequencing

A large deliverable done in one prompt tends to be shallow and hard to check. Split it into stages and check each stage before moving on:

1. Gather or summarize the inputs ("List the five main complaints in these survey comments, with counts.")
2. Check the intermediate result yourself (are the counts right? is anything missing?)
3. Build on it ("For the top three complaints, propose two fixes each, with rough cost and effort.")
4. Produce the final format ("Turn the approved fixes into a one-page memo for the leadership team.")

Validation checkpoints matter most where a later step depends on an earlier one. An error in step 1 carries through every following step.

Match the strategy to the task. Brainstorming benefits from open prompts and several options. Extraction benefits from a strict format. Analysis of numbers belongs in code execution (Domain 2.4). Recurring work belongs in a Project or Skill (Domain 4.3).

### 1.3 Prompt diagnosis and iteration

When output is wrong, name the cause before you change the prompt. The exam guide lists four common ones:

| Symptom | Likely cause | Fix |
|---|---|---|
| Generic content that ignores your situation | Missing context | Add the facts, documents or audience details |
| Claude did something reasonable, but not what you meant | Ambiguous instruction | Say exactly what you want; give an example |
| Too long, wrong tone, includes forbidden content | Absent constraint | State the limit or rule explicitly |
| Repeated failure despite clear instructions | Wrong strategy | Change approach: split the task, use a different capability, provide examples |

Decide whether to continue, restart or change approach:

- **Iterate in the same chat** when the output is close and the conversation context is useful.
- **Start a new chat** when the conversation has drifted, is full of rejected drafts, or carries wrong assumptions. Put the corrected facts into a fresh prompt.
- **Change approach** when a capability is wrong for the job, for example asking chat to count rows in a large spreadsheet instead of using code execution.

### Key knowledge:
- The parts of an effective prompt and what Claude lacks by default
- How staged prompts and checkpoints reduce compounding errors
- The four failure causes: missing context, ambiguity, missing constraint, wrong strategy

### Key skills:
- Rewriting a vague request into a complete prompt
- Breaking a deliverable into checked stages
- Diagnosing a bad output and choosing iterate, restart or change approach

---

## Domain 2: Output Evaluation and Quality Control (20%)

### What the exam tests

Whether you can decide if output is ready, spot fabricated or unsupported content, set review depth by consequences, and choose a format that fits the use.

### 2.1 Fitness for purpose

Classify each output into one of three states:

- **Ready to use**: accurate, complete, fits the audience
- **Needs revision**: right direction, but Claude can fix it with a better prompt (tone, length, missing section)
- **Needs human correction**: contains facts, judgments or commitments only a person can verify or make

The question is always "fit for what?". A rough summary for your own notes can be ready to use; the same summary going to a client is not.

### 2.2 Hallucination detection and verification

Claude can produce text that sounds authoritative and is wrong. Warning signs:

- Citations, studies or URLs you did not provide and cannot find
- Precise figures (percentages, dates, amounts) without a source
- Quotes attributed to named people
- Internal inconsistencies (a total that does not match its parts, a date that changes between sections)
- One-sided framing or stereotyped assumptions about groups

How to verify:

- Check each claim against the source document or an authoritative source you trust.
- Open cited sources. Research results come with citations; read the cited passage, not only the link title.
- Confirm independently. Asking Claude "are you sure?" is not independent confirmation. Claude can re-check against a document you supply, but the check that counts is against a source outside the conversation.
- Flag what cannot be confirmed instead of quietly keeping it.

**Official sample question (Domain 2, paraphrased).** A manager asks Claude for a competitive brief from analyst PDFs. The draft includes market-share percentages and a quote from a competitor's CEO. The manager has not opened the PDFs. The correct response is to check each figure and the quote against the PDFs or another authoritative source, and flag anything that cannot be confirmed before sharing. Asking Claude to confirm its own work does not count.

Prompts that make verification easier:

```text
For every figure in the brief, add the file name and page where it
appears. If a figure is not in the documents, write "not in sources"
instead of estimating.
```

```text
Quote the exact sentences from the contract that support each point
in your summary. If no sentence supports a point, remove the point.
```

### 2.3 Review depth and escalation

Review effort should rise with the cost of an error:

| Situation | Review depth |
|---|---|
| Internal brainstorm, your own notes | Quick read |
| Internal draft shared with your team | Check facts and figures that others will rely on |
| External delivery (clients, public, regulators) | Full review of every claim; a second reviewer for high stakes |
| Decisions about people (hiring, performance, benefits), legal, medical, financial | Qualified human makes the decision; Claude only assists |

Escalate when the content goes beyond your expertise, when an error would be hard to reverse, or when policy requires a specific reviewer.

### 2.4 Output adaptation and format selection

| Need | Format |
|---|---|
| A quick answer or short text | Inline in the chat |
| A document, page, diagram or tool you will iterate on or share | Artifact |
| Data to paste into another system | Structured output (table, CSV, JSON) |
| Exact computation over data (sums, averages, filters, charts) | Code execution on the uploaded file |
| A Word, Excel, PowerPoint or PDF file in your company's standard layout | File creation, ideally driven by a Skill that encodes the layout |

Artifacts are for significant, self-contained content you will reuse or edit. Claude can create and edit real files (spreadsheets, documents, slide decks, PDFs) when code execution and file creation are on. For numbers, prefer code-executed results: language models estimate arithmetic, while code computes it.

### Key knowledge:
- The three readiness states and how audience changes them
- The signs of fabricated or unsupported content
- Why self-confirmation by Claude is not verification
- When to use inline text, artifacts, structured data, code execution or files

### Key skills:
- Tracing each claim in an output to a source
- Setting review depth by stakes and audience
- Choosing the output format that the next step needs

---

## Domain 3: Capability, Model, and Context Selection (15%)

### What the exam tests

Whether you pick the right Claude feature for a task, the right model and effort level, and the right way to manage context over time.

### 3.1 Capability selection

| Capability | Use it when |
|---|---|
| Chat | One-off questions, drafting, thinking through a problem |
| Projects | Ongoing work that needs the same instructions and documents each time |
| Artifacts | Content you will iterate on, view or share as a unit |
| Web search | One or two quick lookups of current information |
| Extended thinking | Hard reasoning over material you already have, no web needed |
| Research | Multi-source investigation; it runs many searches over several minutes and returns a cited report |
| Code execution and file creation | Exact analysis of data files, charts, generated documents |
| Skills | Repeatable procedures and house formats (a brand style, a report template) |
| Connectors | Live access to tools like Google Drive, Gmail or Calendar |
| Memory | Carrying preferences and context across chats |

Research needs web search turned on. It can also draw on connected sources such as Google Workspace.

### 3.2 Model and effort selection

The model menu lets you pick a model and an effort level (low, medium, high, xhigh, max). Higher effort gives more thorough reasoning at the cost of speed and usage. Thinking is always on for the newest models.

Guidelines:

- Simple, low-stakes work (reformatting, short summaries, routine emails) does not need the most capable model or maximum effort. A faster option is often the right answer.
- Complex reasoning, long documents, or high-stakes analysis justify a more capable model or higher effort.
- A model or effort change does not fix a grounding problem. If Claude is citing the wrong document, change the documents, not the model.

### 3.3 Context and memory management

Long conversations accumulate drafts, corrections and old assumptions. Options:

| Situation | Action |
|---|---|
| Conversation drifted or full of rejected drafts | Start a new chat with a clean, complete prompt |
| Valuable decisions in a long chat you need later | Ask Claude to summarize the decisions, then start fresh with the summary |
| Work you return to every week | Put instructions and documents in a Project |
| Personal preferences used everywhere | Rely on memory or profile instructions |
| A sensitive one-off question you do not want remembered | Incognito chat |

Memory facts to know:

- Claude saves memory as topics. Each Project has its own memory, separate from your account memory.
- You can view, edit and delete individual memories in Settings.
- **Pause** keeps existing memory but stops using and adding to it. **Reset** permanently deletes all memories, including project memories.
- You can turn memory off for a single chat before the first message.
- Sensitive topics are excluded by default, and some data (government IDs, financial account numbers and similar) is never saved.
- Deleting a conversation does not remove memory entries created from it. Delete the memory itself.
- Text from memory that was used in a chat stays in that chat even after you delete the memory.

Incognito chats are not saved to history or memory and are not used for training. They are still retained for a limited period (30 days by default, or your organization's policy) and can be included in Team or Enterprise exports. Incognito is not available inside Projects. It controls what is remembered, not what you disclose.

### Key knowledge:
- What each capability is for, and the web search vs extended thinking vs research distinction
- Model and effort as a speed, cost and quality trade-off
- How memory, project memory, profile instructions and incognito differ

### Key skills:
- Picking the least complex capability that does the job well
- Recognizing when a cheaper, faster option is correct
- Deciding when to restart, summarize, move work into a Project, or delete memory

---

## Domain 4: Workflow Design and Integration (18%)

### What the exam tests

Whether you can design a multi-step workflow from requirements to deliverable, decide which steps Claude does and which stay with people, make the workflow repeatable for others, and describe what Claude can do without overselling it.

### 4.1 End-to-end deliverable workflows

A typical workflow for a decision memo:

1. **Requirements**: agree with the stakeholder on the question, audience, deadline and format.
2. **Research**: use research or connected documents; keep the citations.
3. **Analysis**: run numbers with code execution on the data files.
4. **Synthesis**: draft the memo with recommendations tied to evidence.
5. **Review**: verify sources and figures; adjust for the audience.
6. **Delivery**: produce the final file in the house format.

Each stage has an output you can inspect. If the research stage has no citations, the synthesis cannot be checked.

### 4.2 Delegation and workflow redesign

For each step, decide whether it is:

- **AI-executed**: Claude does it, with spot checks (formatting, first drafts, summarizing)
- **Human-reviewed**: Claude drafts, a person approves before it moves on (client emails, reports)
- **Human-retained**: a person does it (final decisions, sensitive conversations, commitments)

Factors from the exam guide: reversibility, stakes, the need for human judgment or empathy, and accountability. A step is a poor candidate for delegation if mistakes are hard to undo, if a person must answer for the decision, or if the recipient expects a human (delivering bad news, a performance conversation).

Over-delegation looks like: sending Claude's output to customers without review, letting Claude decide on hiring or eligibility, or giving an agent write access when read access would do.

When you redesign an existing process, do not only automate the current steps. Ask which steps exist only because of manual limits, and which checks you must add because Claude is now involved.

### 4.3 Repeatable workflow design

A workflow is repeatable when another person can run it and get consistent results. Building blocks:

- A **Project** with instructions and the reference documents
- A **Skill** that encodes the procedure and output format
- **Connectors** so the inputs come from the live source instead of stale uploads
- **Code steps** for calculations, so numbers are computed the same way every time

Handoff test: if a colleague takes over tomorrow, do they know which Project to use, which inputs to supply, which checks to run, and who owns the result? Write that down in the Project instructions or a short guide in the Project knowledge.

### 4.4 Capability communication

When you explain a Claude-based workflow to stakeholders, be accurate in both directions:

- Do not overstate: "Claude drafts the weekly report from the sales data; Maria checks the figures before it goes out" is accurate. "Claude handles reporting" hides the review step.
- Do not understate: if a step is automated and reliable, say so, so people do not duplicate it.
- Say what Claude does not do, and where a human is accountable.

### Cowork in workflows

Claude Cowork runs longer tasks on your computer with access to the files and tools you allow. The Help Center's safety advice is useful for delegation questions:

- Prompt injection needs two things: untrusted input and the ability to act. Limit one or both.
- Give Cowork a dedicated working folder instead of your whole drive.
- Read tools are lower risk than write tools (sending email, editing or deleting files).
- Monitor tasks, be careful with scheduled tasks, and require manual approval for sensitive work.
- Be careful with browser use, computer use and third-party plugins.

### Key knowledge:
- The stages of an end-to-end deliverable workflow
- The factors that decide delegation: reversibility, stakes, judgment or empathy, accountability
- Building blocks of a repeatable workflow and what a clean handoff needs

### Key skills:
- Marking each step AI-executed, human-reviewed or human-retained
- Spotting over-delegation in a proposed process
- Describing a workflow to stakeholders without overstating or understating it

---

## Domain 5: Configuration and Knowledge Management (15%)

### What the exam tests

Whether you can set up a Project correctly, choose between instructions, knowledge, Skills and connectors, keep knowledge current, and find the layer at fault when output gets worse over time.

### 5.1 Project configuration

A Project has:

- **Instructions**: how Claude should behave in every chat in the Project
- **Knowledge**: documents Claude uses as reference
- **Project memory**: context Claude builds up from chats inside that Project
- Access to **Skills** and **connectors** enabled for your account

On paid plans, when the knowledge grows close to the context limit, Projects switch to retrieval (RAG) automatically, which raises capacity by up to about ten times. Retrieval finds the relevant parts, so well-named, focused documents work better than one huge file.

On Team and Enterprise plans you can share a Project with "Can view" or "Can edit" permission.

What goes where:

| Content | Put it in |
|---|---|
| Rules for every response ("British spelling, cite the policy section") | Project instructions |
| Reference facts (price list, policy, product specs) | Project knowledge |
| A repeatable procedure or file format used across Projects | Skill |
| Data that changes often and lives in Drive or Gmail | Connector |
| Your personal style for all chats | Profile instructions |

Keep separate work streams in separate Projects. A Project for Client A should not contain Client B's contract, and its memory should not carry Client B's details.

### 5.2 Connector and knowledge management

Connectors give Claude live access to services like Google Drive, Gmail and Calendar. Key facts:

- A connector acts with the permissions of the person who connected it. Claude cannot see files you cannot see.
- On Team and Enterprise plans an owner enables a connector for the organization, then each user authenticates.
- Owners can set actions to always allow, always ask, or block.
- Custom connectors connect remote MCP servers.

Upload or connect?

| Upload a file | Connect the source |
|---|---|
| The content is stable (a signed contract, last year's report) | The content changes (a live tracker, the current price sheet) |
| You need a fixed snapshot for an audit trail | You want the latest version each time |
| The source is not available as a connector | The source is in Drive, Gmail or another connected tool |

Uploaded knowledge goes stale. Give documents dates in their names, remove old versions instead of adding new ones next to them, and review Project knowledge when a policy or price changes.

### 5.3 Persistent-instruction design

Persistent instructions (Project or profile) apply to every request; per-request prompts apply once. Put stable rules in persistent instructions and task details in the prompt.

Example Project instructions for a customer-communications Project:

```text
You draft customer emails for Acme Support.
- Use the tone guide in "Acme voice 2026.pdf".
- Never promise refunds or dates; write "[CONFIRM WITH TEAM LEAD]".
- Cite the help-center article ID for any troubleshooting step.
- Keep emails under 150 words unless asked otherwise.
```

A per-request prompt then only needs the case: "Customer says the export fails on files over 50 MB. Draft a reply."

Avoid putting changing facts (this quarter's price, this month's promotion) in instructions. Those belong in knowledge or a connected source, where they are easy to replace.

### 5.4 Configuration lifecycle and degradation

A Project that worked well can get worse. The layers that can degrade:

| Layer | How it degrades | Fix |
|---|---|---|
| Instructions | Edited by several people, contradictions creep in | Review and consolidate |
| Knowledge | Old documents left alongside new ones | Replace or remove stale files |
| Skill versions | A Skill was updated or a different version is in use | Check which version runs; test it |
| Accumulated memory | Project memory holds outdated or cross-client details | Review and delete specific memories |

To diagnose, ask what changed. If the instructions and Skill are unchanged, they cannot explain a new problem.

**Official sample question (Domain 5, paraphrased).** A client Project starts producing drafts with a retired price schedule and terms from a different client. The instructions and the Skill have not changed. The right fix is to replace the outdated knowledge document and delete the memories that carry the other client's details. Switching models or raising effort does not fix what the Project is grounded in.

### Key knowledge:
- The parts of a Project and when RAG takes over
- Instructions vs knowledge vs Skill vs connector vs profile instructions
- Connector permissions and admin controls
- The four layers that degrade over time

### Key skills:
- Configuring a Project for one isolated work stream
- Choosing upload or connector for a given source
- Finding the layer responsible for a quality drop and fixing that layer only

---

## Domain 6: Responsible Use, Data Protection, and Governance (17%)

### What the exam tests

Whether you can judge if a use case is appropriate, protect personal and confidential data in practice, and recognize policy, ethics and diligence failures.

### 6.1 Use-case appropriateness

Classify a proposed use as:

- **Appropriate**: low risk, normal review (drafting an internal newsletter)
- **Appropriate with safeguards**: acceptable if a qualified person reviews, data is minimized, and AI use is disclosed (drafting responses to benefit enquiries for a caseworker to approve)
- **Inappropriate**: prohibited by policy or law, or the risk cannot be controlled (using Claude alone to decide who gets a loan)

The Anthropic Usage Policy defines high-risk areas where a recommendation affects a specific person: legal, medical, finance, credit, insurance, housing, employment, education and credentials, healthcare access, public benefits and services, and legal status. In these areas the policy requires two controls:

- **A qualified human in the loop**: a person with the training to evaluate the output reviews it, with authority to change it, before it is delivered as advice or used for a decision.
- **Disclosure**: the person who receives the advice or is the subject of the decision is told that AI was used.

The policy excludes work that supports but does not deliver the final recommendation, such as internal drafting, research, summarization or analysis, and general educational content. So "Claude summarizes 200 CVs for the recruiter, who decides" is appropriate with safeguards; "Claude rejects candidates automatically" is not. Read the [Usage Policy](https://www.anthropic.com/legal/aup) for the exact rules.

Trust in Skills and connectors: a Skill can contain instructions and code. A malicious Skill can try prompt injection or send data somewhere it should not go. Install Skills only from trusted sources and review their files first. Treat third-party connectors the same way: check who built them and which actions they can take.

### 6.2 Data protection in practice

Before uploading, ask:

1. What is the classification of this data under company policy (public, internal, confidential, restricted)?
2. Does the task need personal identifiers at all?
3. Can I remove or replace them first?

De-identification steps for a spreadsheet:

- Remove names, addresses, emails and phone numbers
- Replace employee or customer IDs with neutral codes, and keep the key outside Claude
- Screen free-text columns (comments often contain names and health details)
- Remove columns the analysis does not need

**Official sample question (Domain 6, paraphrased).** An HR analyst wants Claude to analyze an attrition spreadsheet containing personal data, and company policy allows only de-identified HR data in AI tools. The correct approach is to de-identify before upload (drop names and addresses, code the IDs, screen the comments) and set memory controls for the work. Using incognito alone is wrong: it affects retention and memory, not what you disclosed.

Prompt you can use after de-identifying:

```text
The attached file has one row per former employee. IDs are codes;
no names are included. Using code execution, calculate attrition
rate by department and tenure band, and chart it. Do not try to
infer the identity of any individual.
```

Memory and incognito controls:

- Turn memory off for a sensitive chat before the first message, or use incognito outside Projects.
- Review saved memories after sensitive work and delete anything that should not persist.
- Remember that your organization's retention and export rules still apply to incognito chats.

### 6.3 Policy, ethics, and diligence

Problems the exam expects you to spot:

- **Compliance gaps**: a workflow sends restricted data into a tool or Project where it is not allowed.
- **Bias**: a screening rubric or summary systematically disadvantages a group; outputs about people repeat stereotypes.
- **Transparency failures**: AI-written content presented as fully human-written where disclosure is expected or required.
- **Diligence lapses**: publishing without checking, skipping the review step "just this once", not owning the result.

When something goes wrong, decide whether the cause is a **policy gap** (no rule covers this case, so the policy must change) or a **training gap** (a rule exists and people do not know or follow it, so people need guidance). The fix differs: write or update the policy, or train and remind.

### Key knowledge:
- The three appropriateness categories and the Usage Policy's high-risk areas
- Risks of third-party Skills and connectors
- De-identification techniques and what incognito does and does not do
- The difference between a policy gap and a training gap

### Key skills:
- Classifying a use case and naming the needed safeguards
- Preparing data for upload under a data policy
- Identifying compliance, bias, transparency and diligence failures in a scenario

---

# PART II: PRACTICE

---

## Practical Exercises

The exam guide recommends hands-on preparation. These exercises cover it:

1. **Configure a Project.** Create a Project for a real recurring task. Write instructions, add two or three knowledge documents, and enable a relevant Skill. Run three different requests and check that the output follows the instructions.
2. **Connect a workplace source.** Connect Google Drive (or another source your workplace uses). Ask a question that requires a live document. Then change the document and ask again to see that the answer updates.
3. **Manage memory.** Open your memory settings. Review, edit and delete an entry. Start a chat with memory turned off. Try an incognito chat and note what is and is not saved.
4. **Verify a research report.** Run research on a topic you know well. Check five citations by opening them. Note any claim the source does not support.
5. **Use code execution for numbers.** Upload a spreadsheet and ask for totals and a chart. Check one total by hand.
6. **Map a workflow.** Take a process from your job and mark each step AI-executed, human-reviewed or human-retained. Justify each mark with reversibility, stakes, judgment or accountability.
7. **Diagnose a degraded Project.** Add an outdated version of a knowledge document to a test Project and see how the output changes. Fix it by removing the stale file.

---

## Common Traps in Answer Options

- "Ask Claude to double-check its answer" offered as verification. It is not independent.
- "Switch to a more capable model" offered as the fix for wrong documents or stale knowledge.
- "Use incognito" offered as the fix for uploading personal data. It controls memory and history, not disclosure.
- "Add another instruction" when the instructions did not change and the knowledge did.
- "Automate the whole process" when one step needs human accountability.
- "Upload a copy" when the source changes daily and a connector exists.
- Any option that removes the human reviewer from a high-risk decision about a person.

---

## Out-of-Scope

The exam guide does not include a formal in-scope or out-of-scope list. Its exam description says items do not require recall of published figures such as pricing, context-window sizes or rate limits. Programming, the Claude API and developer tools are covered by the developer and architect certifications, not this one.

---

## Final Checklist

Before the exam, make sure you can:

- [ ] Rewrite a vague request into a prompt with role, context, task, format and criteria
- [ ] Split a deliverable into stages with checkpoints
- [ ] Name the cause of a bad output (missing context, ambiguity, missing constraint, wrong strategy)
- [ ] Classify output as ready, needs revision, or needs human correction
- [ ] List the signs of hallucination and explain how to verify independently
- [ ] Set review depth for internal drafts vs external delivery vs high-risk decisions
- [ ] Pick inline, artifact, structured data, code execution or a Skill-produced file
- [ ] Choose between chat, Project, web search, extended thinking, research, Skills and connectors
- [ ] Explain when a faster model or lower effort is the right choice
- [ ] Explain pause vs reset memory, per-chat memory off, and what incognito does
- [ ] Mark workflow steps as AI-executed, human-reviewed or human-retained
- [ ] Build a repeatable workflow from a Project, Skill, connector and code step, and hand it off
- [ ] Decide what goes in instructions, knowledge, a Skill or a connector
- [ ] Choose upload or connector for a given source
- [ ] Find the degraded layer: instructions, knowledge, Skill version or memory
- [ ] Classify a use case as appropriate, appropriate with safeguards, or inappropriate
- [ ] De-identify a dataset before upload
- [ ] Tell a policy gap from a training gap

---

<!-- claude-guides-cta -->
> **Practice online:** free practice questions for CCAO-F on [claude-guides.com](https://claude-guides.com/practice/?utm_source=github&utm_medium=study_guide&utm_campaign=guide_ccao-f#/ccao-f)
