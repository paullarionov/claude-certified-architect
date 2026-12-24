# Chứng chỉ Claude Certified Architect — Foundations

## Hướng dẫn ôn tập (Dựa trên Hướng dẫn thi chính thức)

<!-- claude-guides-cta -->
> **Luyện tập trực tuyến:** câu hỏi luyện tập miễn phí và bài thi tính giờ cho cả năm kỳ thi chứng chỉ Claude tại [claude-guides.com](https://claude-guides.com/vi/?utm_source=github&utm_medium=study_guide&utm_campaign=guide_vi)

---

## Giới thiệu

Chứng chỉ **Claude Certified Architect — Foundations** xác nhận rằng một chuyên gia có thể đưa ra các quyết định trade-off hợp lý khi triển khai các giải pháp dựa trên Claude trong thực tế. Bài thi đánh giá kiến thức nền tảng về Claude Code, Claude Agent SDK, Claude API, và Model Context Protocol (MCP)—những công nghệ cốt lõi để xây dựng các ứng dụng production với Claude.

Các câu hỏi trong bài thi dựa trên những kịch bản thực tế của ngành: xây dựng các hệ thống agentic cho hỗ trợ khách hàng, thiết kế các pipeline nghiên cứu multi-agent, tích hợp Claude Code vào CI/CD, tạo các công cụ nâng cao năng suất cho lập trình viên, và trích xuất dữ liệu có cấu trúc từ các tài liệu phi cấu trúc.

---

## Đối tượng ứng viên

Ứng viên lý tưởng là một **solution architect** thiết kế và phát hành các ứng dụng production với Claude. Bạn nên có ít nhất 6 tháng kinh nghiệm thực hành với:

- **Claude Agent SDK** — điều phối multi-agent, ủy thác cho subagent, tích hợp tool, lifecycle hook
- **Claude Code** — CLAUDE.md, MCP server, Agent Skills, planning mode
- **Model Context Protocol (MCP)** — tool và resource để tích hợp backend
- **Prompt engineering** — JSON schema, ví dụ few-shot, template trích xuất dữ liệu
- **Context window** — làm việc với tài liệu dài, truyền context giữa nhiều agent
- **CI/CD pipeline** — review code tự động, tạo test
- **Escalation và độ tin cậy** — xử lý lỗi, human-in-the-loop

---

## Định dạng bài thi

| Tham số | Giá trị |
|---|---|
| Loại câu hỏi | Trắc nghiệm (1 đáp án đúng trong 4) |
| Cách chấm điểm | Thang 100–1000, điểm đạt **720** |
| Phạt khi đoán | Không (hãy trả lời mọi câu hỏi!) |
| Số kịch bản | 4 trong số 6 kịch bản có thể (chọn ngẫu nhiên) |

---

## Nội dung bài thi: 5 Lĩnh vực

| Lĩnh vực | Trọng số |
|---|---|
| 1. Kiến trúc agent và điều phối | **27%** |
| 2. Thiết kế tool và tích hợp MCP | **18%** |
| 3. Cấu hình và quy trình làm việc Claude Code | **20%** |
| 4. Prompt engineering và structured output | **20%** |
| 5. Quản lý context và độ tin cậy | **15%** |

---

## Các kịch bản bài thi

### Kịch bản 1: Agent Hỗ trợ Khách hàng
Bạn xây dựng một agent để xử lý trả hàng, tranh chấp thanh toán, và các vấn đề tài khoản bằng Claude Agent SDK. Agent sử dụng các MCP tool (`get_customer`, `lookup_order`, `process_refund`, `escalate_to_human`). Mục tiêu là đạt 80%+ tỷ lệ giải quyết ngay lần liên hệ đầu tiên với escalation phù hợp.

### Kịch bản 2: Sinh mã với Claude Code
Bạn dùng Claude Code để tăng tốc phát triển: sinh mã, refactor, debug, viết tài liệu. Bạn cần tích hợp nó với các custom slash command và cấu hình CLAUDE.md, đồng thời hiểu khi nào nên dùng planning mode.

### Kịch bản 3: Hệ thống Nghiên cứu Multi-Agent
Một coordinator agent ủy thác các tác vụ cho những subagent chuyên biệt: nghiên cứu web, phân tích tài liệu, tổng hợp, và tạo báo cáo. Hệ thống phải tạo ra các báo cáo hoàn chỉnh kèm trích dẫn.

### Kịch bản 4: Công cụ Nâng cao Năng suất Lập trình viên
Agent giúp các kỹ sư khám phá những codebase chưa quen thuộc, sinh boilerplate code, và tự động hóa các tác vụ thường nhật. Các tool dựng sẵn (Read, Write, Bash, Grep, Glob) và MCP server được sử dụng.

### Kịch bản 5: Claude Code cho Continuous Integration
Tích hợp Claude Code vào một CI/CD pipeline để review code tự động, tạo test, và phản hồi trên pull request. Prompt phải được thiết kế để giảm thiểu false positive.

### Kịch bản 6: Trích xuất Dữ liệu Có cấu trúc
Hệ thống trích xuất thông tin từ các tài liệu phi cấu trúc, validate output bằng JSON schema, và duy trì độ chính xác cao. Nó phải xử lý đúng các edge case.

---

# Tài liệu chính thức

| Tài nguyên | URL |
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

# PHẦN I: NỀN TẢNG LÝ THUYẾT

Phần này bao gồm toàn bộ lý thuyết bạn cần để vượt qua bài thi thành công. Tài liệu được tổ chức theo công nghệ và khái niệm thay vì theo các lĩnh vực thi—điều này giúp bạn xây dựng hiểu biết sâu hơn về từng chủ đề.

---

# Chương 1: Claude API — Nền tảng Tương tác với Mô hình

> Tài liệu: [Messages API](https://platform.claude.com/docs/en/api/messages) | [Prompt Engineering](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/overview)

## 1.1 Cấu trúc Yêu cầu API

Claude API tuân theo mô hình request–response. Mỗi request đến Claude Messages API bao gồm:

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

**Các trường chính:**
- `model` — lựa chọn mô hình (`claude-opus-5-6`, `claude-sonnet-5-6`, `claude-haiku-5-5`)
- `max_tokens` — số lượng token tối đa trong phản hồi
- `system` — system prompt (định nghĩa hành vi của mô hình)
- `messages` — lịch sử hội thoại (**bạn phải gửi toàn bộ lịch sử** để duy trì tính nhất quán)
- `tools` — định nghĩa của các tool khả dụng
- `tool_choice` — chiến lược lựa chọn tool

## 1.2 Vai trò của Message

Mảng `messages` sử dụng hai vai trò hội thoại cộng với một vai trò chỉ dẫn:
- `user` — tin nhắn của người dùng, bao gồm cả kết quả tool (được gửi dưới dạng content block `tool_result` bên trong một message có vai trò `user`, không phải một vai trò `tool` riêng)
- `assistant` — phản hồi của mô hình (được đưa vào khi gửi lịch sử), bao gồm cả các yêu cầu sử dụng tool (content block `tool_use`)
- `system` — có thể được đặt qua trường `system` cấp cao nhất (áp dụng từ lượt đầu tiên) hoặc chèn trực tiếp trong `messages` dưới dạng `{"role": "system", ...}` (áp dụng từ điểm đó trở đi, tuân theo các quy tắc vị trí — xem bên dưới)

Kết quả tool không được gửi dưới dạng message có vai trò `"tool"`. Chúng được gửi dưới dạng message có vai trò `user` mà nội dung bao gồm một content block `tool_result`:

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

`system` cũng có thể xuất hiện trực tiếp như một vai trò trong mảng `messages`, không chỉ qua tham số `system` cấp cao nhất. Điều này nhằm thêm hướng dẫn giữa cuộc hội thoại mà không làm mất hiệu lực của tiền tố (prefix) đã được cache từ trường `system` cấp cao nhất. Nó có các quy tắc vị trí cụ thể:
- Phải theo ngay sau một lượt `user` (kể cả lượt có chứa block `tool_result`) hoặc một lượt `assistant` kết thúc bằng việc sử dụng server tool.
- Phải đứng trước một lượt `assistant` hoặc là phần tử cuối cùng của mảng.
- Không thể nằm giữa một block `tool_use` và `tool_result` tương ứng của nó — làm vậy sẽ trả về lỗi 400.
- Các message `system` xuất hiện sau (kể cả những message chèn giữa cuộc hội thoại) sẽ được ưu tiên hơn các message trước đó và hơn trường `system` cấp cao nhất đối với các lượt tiếp theo.

**Cực kỳ quan trọng:** với mỗi API request bạn phải gửi **toàn bộ lịch sử hội thoại**. Mô hình không lưu trữ trạng thái giữa các request—mỗi lần gọi là độc lập.

## 1.3 Trường `stop_reason` trong Phản hồi

Phản hồi của Claude API bao gồm `stop_reason`, cho biết lý do mô hình dừng sinh nội dung:

| Giá trị | Mô tả | Hành động |
|---|---|---|
| `"end_turn"` | Mô hình đã hoàn tất phản hồi | Hiển thị kết quả cho người dùng |
| `"tool_use"` | Mô hình muốn gọi một tool | Thực thi tool và trả về kết quả |
| `"max_tokens"` | Đã đạt giới hạn token | Phản hồi bị cắt cụt; bạn có thể cần tăng giới hạn |
| `"stop_sequence"` | Gặp một stop sequence | Xử lý dựa trên logic ứng dụng của bạn |
| `"pause_turn"` | Một server tool chạy lâu đã tạm dừng lượt | Gửi lại phản hồi nguyên trạng để Claude tiếp tục |
| `"refusal"` | Các bộ phân loại an toàn đã từ chối yêu cầu | Không thử lại cùng đầu vào; kiểm tra `stop_details` |
| `"model_context_window_exceeded"` | Context window đã đầy | Cắt gọn hoặc tóm tắt context, rồi tiếp tục |

Đối với các hệ thống agentic, `"tool_use"` và `"end_turn"` là quan trọng nhất—chúng điều khiển vòng lặp của agent.

## 1.4 System Prompt

System prompt là một chỉ dẫn đặc biệt định nghĩa context và các quy tắc hành vi. Nó:
- Không thuộc mảng `messages`; nó được truyền riêng trong trường `system`
- Có ưu tiên cao hơn các tin nhắn của người dùng
- Được nạp một lần và áp dụng xuyên suốt cuộc hội thoại
- Được dùng để định nghĩa vai trò, ràng buộc, và định dạng output

**Quan trọng cho bài thi:** cách diễn đạt của system prompt có thể tạo ra các liên kết tool ngoài ý muốn. Ví dụ, một chỉ dẫn như "luôn xác minh khách hàng" có thể khiến mô hình lạm dụng `get_customer`, ngay cả khi điều đó không cần thiết.

## 1.5 Context Window

Context window là tổng lượng văn bản (tính bằng token) mà mô hình có thể xử lý cùng một lúc. Nó bao gồm:
- System prompt
- Toàn bộ lịch sử message
- Định nghĩa tool
- Kết quả tool

**Các vấn đề chính của context window:**

1. **Hiệu ứng lost-in-the-middle:** các mô hình xử lý đáng tin cậy thông tin ở đầu và cuối của một đầu vào dài nhưng có thể bỏ sót các chi tiết ở giữa. Cách giảm thiểu: đặt thông tin quan trọng gần đầu hoặc cuối.

2. **Tích lũy kết quả tool:** mỗi lần gọi tool đều thêm output vào context. Nếu một tool trả về 40+ trường nhưng chỉ 5 trường có ý nghĩa, thì phần lớn context bị lãng phí.

3. **Tóm tắt lũy tiến:** khi nén lịch sử, các giá trị số, phần trăm, và ngày tháng thường bị mất và trở nên mơ hồ ("khoảng", "tầm", "một vài").

---

# Chương 2: Tools và `tool_use`

> Tài liệu: [Tool Use](https://platform.claude.com/docs/en/agents-and-tools/tool-use/overview)

## 2.1 `tool_use` là gì

`tool_use` là cơ chế cho phép Claude gọi các hàm bên ngoài. Model không tự chạy code—nó sinh ra một yêu cầu gọi tool có cấu trúc; code của bạn thực thi yêu cầu đó và trả về kết quả.

## 2.2 Định nghĩa Tool

Mỗi tool được định nghĩa bằng một JSON schema:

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

**Những khía cạnh cực kỳ quan trọng của phần mô tả tool:**

1. **Phần mô tả là cơ chế lựa chọn chính.** Một LLM chọn tool dựa trên phần mô tả của chúng. Mô tả tối giản (“Truy xuất thông tin khách hàng”) dẫn đến nhầm lẫn khi các tool chồng lấn nhau.

2. **Trong phần mô tả nên bao gồm:**
   - Tool làm gì và trả về gì
   - Định dạng đầu vào và giá trị ví dụ
   - Các edge case và ràng buộc
   - Khi nào nên dùng tool này so với các phương án tương tự

3. **Tránh** các phần mô tả giống hệt hoặc chồng lấn giữa các tool. Nếu `analyze_content` và `analyze_document` có phần mô tả gần như giống hệt nhau, model sẽ nhầm lẫn chúng.

4. **Built-in tool so với MCP tool:** các agent có thể ưu tiên built-in tool (Read, Grep) hơn các MCP tool có chức năng tương tự. Để ngăn điều này, hãy tăng cường phần mô tả của MCP tool—nhấn mạnh những ưu thế cụ thể, dữ liệu độc nhất, hoặc context mà built-in tool không thể cung cấp.

## 2.3 Tham số `tool_choice`

`tool_choice` kiểm soát cách model lựa chọn tool:

| Giá trị | Hành vi | Khi nào dùng |
|---|---|---|
| `{"type": "auto"}` | Model tự quyết định có gọi tool hay trả lời bằng văn bản | Mặc định cho hầu hết các trường hợp |
| `{"type": "any"}` | Model **phải** gọi một tool nào đó | Khi bạn cần đảm bảo có structured output |
| `{"type": "tool", "name": "extract_metadata"}` | Model **phải** gọi một tool cụ thể | Khi bạn cần ép một bước đầu tiên / thứ tự thực thi |

**Các kịch bản quan trọng:**
- `tool_choice: "any"` + nhiều tool trích xuất → model chọn tool tốt nhất, nhưng bạn vẫn nhận được structured output
- Lựa chọn bị ép buộc → khi bạn phải đảm bảo một hành động đầu tiên cụ thể (ví dụ, `extract_metadata` trước khi làm giàu dữ liệu)
- `{"type": "none"}` → các tool vẫn được định nghĩa nhưng model trả lời bằng văn bản

> **Lưu ý (tài liệu hiện hành):** kỳ thi kiểm tra `auto`, `any` và lựa chọn bị ép buộc như mô tả ở trên. Trên các model mới nhất (Claude Opus 5.6/5.5, Sonnet 5.6/5.5, Fable 5.2/5.1), API từ chối `any` và `tool` bị ép buộc với lỗi 400; ở đó bạn có được structured output được đảm bảo nhờ các tool `strict: true` hoặc `output_config.format`.

## 2.4 JSON Schema cho Structured Output

Dùng `tool_use` kèm JSON schema là cách **đáng tin cậy nhất** để thu được structured output từ Claude. Với `strict: true` trên tool (hoặc JSON outputs qua `output_config.format`), nó:
- Đảm bảo JSON hợp lệ về cú pháp (không thiếu dấu ngoặc, không có dấu phẩy dư)
- Bắt buộc đúng cấu trúc yêu cầu (các trường bắt buộc đều có mặt)
- **Không** đảm bảo tính đúng đắn về ngữ nghĩa (giá trị vẫn có thể sai)

**Thiết kế schema — các nguyên tắc then chốt:**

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

**Các quy tắc thiết kế schema:**
1. **Bắt buộc so với tùy chọn:** chỉ đánh dấu một trường là bắt buộc nếu thông tin đó luôn có sẵn. Các trường bắt buộc sẽ thúc đẩy model bịa ra giá trị khi thiếu dữ liệu.
2. **Trường nullable:** dùng `"type": ["string", "null"]` cho thông tin có thể vắng mặt. Model có thể trả về `null` thay vì hallucinate.
3. **Enum có `"other"`:** thêm `"other"` + một chuỗi chi tiết để tránh mất dữ liệu nằm ngoài các danh mục đã định trước.
4. **Enum `"unclear"`:** cho các trường hợp model không thể tự tin chọn được một danh mục—một câu trả lời `"unclear"` trung thực vẫn tốt hơn một danh mục sai.

## 2.5 Lỗi Cú pháp so với Lỗi Ngữ nghĩa

| Loại lỗi | Ví dụ | Cách giảm thiểu |
|---|---|---|
| **Cú pháp** | JSON không hợp lệ, sai kiểu trường | `tool_use` kèm JSON schema (loại bỏ hẳn) |
| **Ngữ nghĩa** | Tổng cộng không khớp, giá trị nằm sai trường, hallucination | Kiểm tra validation, retry kèm phản hồi, tự sửa lỗi |

---

# Chương 3: Claude Agent SDK — Xây dựng Hệ thống Agentic

> Tài liệu: [Agent SDK](https://code.claude.com/docs/en/agent-sdk/overview) | [Hooks](https://code.claude.com/docs/en/agent-sdk/hooks) | [Subagents](https://code.claude.com/docs/en/agent-sdk/subagents) | [Sessions](https://code.claude.com/docs/en/agent-sdk/sessions)

## 3.1 Agentic Loop là gì

Agentic loop là pattern cốt lõi để thực thi tác vụ một cách tự chủ. Model không chỉ trả lời—nó thực hiện một chuỗi hành động:

```
1. Send a request to Claude with tools
2. Receive a response
3. Check stop_reason:
   - "tool_use" -> execute the tool, append the result to history, go back to step 1
   - "end_turn" -> the task is complete, show the result to the user
4. Repeat until completion
```

**Đây là một cách tiếp cận do model điều khiển:** Claude quyết định gọi tool nào tiếp theo dựa trên context và các kết quả tool trước đó. Điều này khác với cây quyết định được hard-code, nơi chuỗi hành động là cố định.

**Anti-pattern (cần tránh):**
- Phân tích văn bản của assistant để phát hiện hoàn thành (“Task completed”)
- Dùng một giới hạn số vòng lặp tùy ý (ví dụ, `max_iterations=5`) làm điều kiện dừng chính
- Kiểm tra xem assistant có sinh ra nội dung văn bản hay không như một tín hiệu hoàn thành

**Cách tiếp cận đúng:** tín hiệu hoàn thành đáng tin cậy duy nhất là `stop_reason == "end_turn"`.

## 3.2 Cấu hình `AgentDefinition`

`AgentDefinition` là đối tượng cấu hình agent trong Claude Agent SDK:

```python
customer_support_agent = AgentDefinition(
    description="Handles customer requests for returns and order issues",
    prompt="You are a customer support agent...",
    tools=["mcp__support__get_customer", "mcp__support__lookup_order",
           "mcp__support__process_refund", "mcp__support__escalate_to_human"],
)
options = ClaudeAgentOptions(agents={"customer_support": customer_support_agent})
```

**Các tham số then chốt:**
- `description` — định danh và mô tả của agent
- `prompt` — system prompt kèm chỉ dẫn
- `tools` — danh sách các tool được phép (nguyên tắc least privilege)

## 3.3 Hub-and-Spoke: Coordinator và Subagent

Kiến trúc multi-agent thường được xây dựng theo topology hub-and-spoke:

```
         Coordinator
        /     |      \
   Subagent1  Subagent2  Subagent3
    (search)   (analysis)   (synthesis)
```

**Coordinator chịu trách nhiệm:**
- Phân rã tác vụ thành các tác vụ con
- Quyết định cần những subagent nào (lựa chọn động)
- Ủy thác công việc cho các subagent
- Tổng hợp và kiểm tra validation kết quả
- Xử lý lỗi và retry
- Truyền đạt kết quả tới người dùng

**Nguyên tắc cốt lõi: các subagent có context tách biệt.**
- Các subagent **không** tự động kế thừa lịch sử hội thoại của coordinator
- Mọi context cần thiết phải được **truyền vào một cách tường minh** trong prompt của subagent
- Các subagent không chia sẻ bộ nhớ giữa các lần gọi
- Mọi giao tiếp đều đi qua coordinator (để có observability và kiểm soát lỗi)

## 3.4 Tool `Task` để Sinh ra Subagent

Các subagent được sinh ra thông qua tool `Task`:

> **Lưu ý (tài liệu hiện hành):** Claude Code v2.1.63 đã đổi tên tool này thành `Agent`, và Agent SDK cũng dùng `Agent`. Hướng dẫn thi vẫn gọi nó là `Task`, nên hãy dự kiến gặp tên đó trong bài thi.

```python
# allowedTools của coordinator phải bao gồm "Agent" ("Task" in the exam guide and before Claude Code v2.1.63)
options = ClaudeAgentOptions(
    allowed_tools=["Agent", "mcp__support__get_customer"],
    agents={"customer_support": customer_support_agent},
)
```

**Truyền context tường minh là bắt buộc:**

```
# Tệ: subagent không có context
Task: "Analyze the document"

# Tốt: đầy đủ context trong prompt
Task: "Analyze the following document.
Document: [full document text]
Prior search results: [web search results]
Output format requirements: [schema]"
```

**Sinh song song:** một coordinator có thể gọi nhiều `Task` trong một response—các subagent chạy song song:

```
# Một response của coordinator chứa:
Task 1: "Search for articles about X"
Task 2: "Analyze document Y"
Task 3: "Search for articles about Z"
# Cả ba chạy đồng thời
```

## 3.5 Hooks trong Agent SDK

Hook cho phép chặn và biến đổi tại các điểm cụ thể trong vòng đời của agent.

**PostToolUse** chặn một kết quả tool trước khi nó được cung cấp cho model:

```python
# Ví dụ: chuẩn hóa định dạng ngày tháng từ các MCP tool khác nhau
async def normalize_dates(input_data, tool_use_id, context):
    # Chuyển Unix timestamp -> ISO 8601
    # Chuyển "Mar 5, 2025" -> "2025-03-05"
    normalized = normalize(input_data["tool_response"])
    return {"hookSpecificOutput": {"hookEventName": "PostToolUse",
                                   "updatedToolOutput": normalized}}

options = ClaudeAgentOptions(hooks={"PostToolUse": [
    HookMatcher(matcher="^mcp__", hooks=[normalize_dates])]})
```

**Hook chặn cuộc gọi đi ra** chặn các hành động vi phạm chính sách:

```python
# Ví dụ: chặn hoàn tiền trên $500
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

**Khác biệt then chốt: hook so với chỉ dẫn trong prompt**

| Thuộc tính | Hooks | Chỉ dẫn trong prompt |
|---|---|---|
| Đảm bảo | **Deterministic** (100%) | **Xác suất** (>90%, không phải 100%) |
| Khi nào dùng | Quy tắc nghiệp vụ then chốt, nghiệp vụ tài chính, tuân thủ | Tùy chọn chung, khuyến nghị, định dạng |
| Ví dụ | Chặn hoàn tiền > $500 | “Cố gắng giải quyết trước khi escalation” |

**Quy tắc:** khi thất bại gây hậu quả về tài chính, pháp lý, hoặc an toàn—hãy dùng hook, không dùng prompt.

# Chương 4: Model Context Protocol (MCP)

> Tài liệu: [MCP](https://modelcontextprotocol.io/) | [Tools](https://modelcontextprotocol.io/specification/2026-07-28/server/tools) | [Resources](https://modelcontextprotocol.io/specification/2026-07-28/server/resources) | [Servers](https://modelcontextprotocol.io/docs/learn/server-concepts)

## 4.1 MCP là gì

Model Context Protocol (MCP) là một giao thức mở để kết nối các hệ thống bên ngoài với Claude. MCP định nghĩa ba loại tài nguyên chính:

1. **Tools** — các hàm mà agent có thể gọi để thực hiện hành động (thao tác CRUD, gọi API, thực thi lệnh)
2. **Resources** — dữ liệu mà agent có thể đọc để lấy context (tài liệu, schema cơ sở dữ liệu, danh mục nội dung)
3. **Prompts** — các mẫu prompt định sẵn cho những tác vụ thường gặp

## 4.2 MCP Server

MCP server là một tiến trình triển khai giao thức MCP và cung cấp tools/resources. Khi bạn kết nối tới một MCP server:
- Tất cả các tool được khám phá tự động
- Các tool từ mọi server đã kết nối đều sẵn dùng cùng lúc
- Mô tả của tool quyết định cách model sẽ sử dụng chúng

## 4.3 Cấu hình MCP Server

**Cấu hình theo dự án (`.mcp.json`)** — dùng cho cả nhóm:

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

**Điểm chính:**
- `.mcp.json` được lưu ở thư mục gốc của dự án và quản lý trong version control
- Biến môi trường (`${GITHUB_TOKEN}`) được dùng cho thông tin bí mật—bản thân các token không được commit
- Máy chủ Atlassian (Jira, Confluence) không cần token trong file—mỗi người đăng nhập bằng OAuth qua `/mcp`
- Sẵn dùng cho mọi người đóng góp vào dự án

**Cấu hình theo người dùng (`~/.claude.json`)** — dùng cho các server cá nhân/thử nghiệm:
- Lưu trong thư mục home của người dùng
- Không được chia sẻ qua version control
- Phù hợp cho các thử nghiệm và kiểm thử cá nhân

**Chọn server:**
- Với các tích hợp tiêu chuẩn (Jira, GitHub, Slack), nên ưu tiên các MCP server cộng đồng sẵn có
- Chỉ tự xây dựng server cho những workflow đặc thù, riêng của nhóm

## 4.4 Cờ `isError` trong MCP

Khi một MCP tool gặp lỗi, nó dùng `isError: true` trong phản hồi. Điều này báo cho agent biết lệnh gọi đã thất bại.

**Lỗi có cấu trúc (tốt):**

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

**Lỗi chung chung (anti-pattern):**

```json
{
  "isError": true,
  "content": [{"type": "text", "text": "Operation failed"}]
}
```

Một lỗi chung chung không cung cấp cho agent thông tin nào để ra quyết định—nên retry, đổi truy vấn, hay escalation?

## 4.5 MCP Resources

Resources là dữ liệu mà agent có thể yêu cầu để lấy context mà không cần thực hiện hành động:

- Danh mục nội dung (ví dụ: danh sách toàn bộ tác vụ của dự án, điều hướng phân cấp)
- Schema cơ sở dữ liệu (hiểu cấu trúc dữ liệu)
- Tài liệu (tham chiếu API, hướng dẫn nội bộ)
- Tóm tắt issue/tác vụ

**Lợi thế của resource:** agent không cần các lệnh gọi tool thăm dò để hiểu dữ liệu nào đang tồn tại. Một resource cung cấp ngay một “tấm bản đồ.”

---

# Chương 5: Claude Code — Cấu hình và Workflow

> Tài liệu: [Claude Code](https://code.claude.com/docs/en/overview) | [Memory / CLAUDE.md](https://code.claude.com/docs/en/memory) | [Skills](https://code.claude.com/docs/en/skills) | [MCP](https://code.claude.com/docs/en/mcp) | [Hooks](https://code.claude.com/docs/en/hooks) | [Sub-agents](https://code.claude.com/docs/en/sub-agents) | [GitHub Actions](https://code.claude.com/docs/en/github-actions) | [Headless](https://code.claude.com/docs/en/headless)

## 5.1 Phân cấp CLAUDE.md

CLAUDE.md là (các) tệp chỉ dẫn cho Claude Code. Có một hệ phân cấp ba mức:

```
1. Mức người dùng (User-level): ~/.claude/CLAUDE.md
   - Chỉ áp dụng cho người dùng đó
   - KHÔNG được chia sẻ qua VCS
   - Sở thích cá nhân và phong cách làm việc

2. Mức dự án (Project-level): .claude/CLAUDE.md hoặc một CLAUDE.md ở thư mục gốc
   - Áp dụng cho mọi người đóng góp vào dự án
   - Được quản lý qua VCS
   - Chuẩn viết code, chuẩn kiểm thử, các quyết định kiến trúc

3. Mức thư mục (Directory-level): CLAUDE.md trong các thư mục con
   - Áp dụng khi làm việc với các tệp trong thư mục đó
   - Quy ước riêng cho phần đó của codebase
```

**Lỗi thường gặp:** một thành viên mới của nhóm không nhận được các chỉ dẫn của dự án vì chúng được đặt trong `~/.claude/CLAUDE.md` (mức người dùng) thay vì `.claude/CLAUDE.md` (mức dự án).

## 5.2 Cú pháp `@path` (Import tệp)

CLAUDE.md có thể tham chiếu các tệp bên ngoài bằng `@path`, giúp cấu hình có tính module:

```markdown
# Project CLAUDE.md

Coding standards are described in @./standards/coding-style.md
Test requirements are in @./standards/testing-requirements.md
Project overview is in @README.md and dependencies are in @package.json
```

**Quy tắc cho `@path`:**
- Dùng `@` ngay trước đường dẫn tệp (không có dấu cách)
- Hỗ trợ cả đường dẫn tương đối và tuyệt đối
- Đường dẫn tương đối được phân giải tương đối với tệp chứa import đó
- Tệp được import có thể tiếp tục import các tệp khác, sâu tối đa bốn cấp

Cách này tránh trùng lặp và cho phép mỗi package chỉ bao gồm các chuẩn liên quan.

## 5.3 Thư mục `.claude/rules/`

`.claude/rules/` là một giải pháp thay thế cho một CLAUDE.md nguyên khối, dùng để tổ chức các quy tắc theo chủ đề:

```
.claude/rules/
  testing.md          -- testing conventions
  api-conventions.md  -- API conventions
  deployment.md       -- deployment rules
  react-patterns.md   -- React patterns
```

**Tính năng then chốt: YAML frontmatter với `paths` để nạp có điều kiện:**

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

**Cách hoạt động:**
- Một quy tắc **chỉ** được nạp khi Claude đọc, ghi hoặc chỉnh sửa một tệp khớp với mẫu `paths`
- Điều này tiết kiệm context và token—các quy tắc không liên quan sẽ không được nạp
- Mẫu glob cho phép bạn áp dụng quy ước theo loại tệp bất kể vị trí (lý tưởng cho các test nằm rải rác khắp codebase)

**Khi nào dùng `.claude/rules/` với `paths` so với CLAUDE.md mức thư mục:**
- `.claude/rules/` với `paths` — khi các quy ước áp dụng cho những tệp nằm rải rác qua nhiều thư mục (test, migration)
- CLAUDE.md mức thư mục — khi các quy ước gắn với một thư mục cụ thể và không cần ở nơi khác

## 5.4 Slash Command tùy chỉnh và Skill

> **Lưu ý:** ở phiên bản Claude Code hiện tại, các lệnh tùy chỉnh (`.claude/commands/`) được hợp nhất với skill (`.claude/skills/`). Cả hai định dạng đều tạo ra các lệnh `/name`. Hướng dẫn thi tham chiếu tới `.claude/commands/`—định dạng đó vẫn được hỗ trợ.

Slash command là các mẫu prompt tái sử dụng, được gọi qua `/name`:

**Định dạng `.claude/commands/` (cũ, vẫn được hỗ trợ):**

```
.claude/commands/
  review.md        -- /review -- standard code review
  test-gen.md      -- /test-gen -- test generation
```

**Định dạng `.claude/skills/` (hiện tại):**

```
.claude/skills/
  review/SKILL.md  -- /review -- with frontmatter configuration
  test-gen/SKILL.md
```

**Lệnh của dự án** (`.claude/commands/` hoặc `.claude/skills/`):
- Được lưu trong VCS và sẵn dùng cho mọi người khi clone repo
- Đảm bảo các workflow nhất quán trong toàn nhóm

**Lệnh của người dùng** (`~/.claude/commands/` hoặc `~/.claude/skills/`):
- Lệnh cá nhân không được chia sẻ qua VCS
- Dùng cho workflow của từng cá nhân

## 5.5 Skill — `.claude/skills/`

Skill là các lệnh nâng cao được cấu hình qua frontmatter của SKILL.md:

```yaml
---
context: fork
allowed-tools: ["Read", "Grep", "Glob"]
argument-hint: "Path to the directory to analyze"
---

Analyze the code structure in the specified directory.
Output a report on dependencies and architectural patterns.
```

**Các tham số frontmatter:**

| Tham số | Mô tả |
|---|---|
| `context: fork` | Chạy skill trong một subagent tách biệt. Đầu ra dài dòng không làm nhiễu session chính |
| `allowed-tools` | Giới hạn những tool nào được sẵn dùng (bảo mật—ví dụ: skill không thể xóa tệp nếu không được cho phép) |
| `argument-hint` | Gợi ý yêu cầu một đối số khi được gọi mà không có tham số |

> **Lưu ý (tài liệu hiện hành):** trong Claude Code hiện nay, `allowed-tools` phê duyệt trước các tool được liệt kê (không có lời nhắc xin quyền khi skill đang chạy) và không loại bỏ các tool khác; để chặn tool, hãy dùng `disallowed-tools` hoặc một quy tắc deny trong settings (5.11). `argument-hint` là gợi ý hiển thị trong phần tự động hoàn thành, ví dụ `[directory]`.

**Khi nào dùng skill so với CLAUDE.md:**
- **Skill** — gọi theo nhu cầu cho một tác vụ cụ thể (review, phân tích, sinh code)
- **CLAUDE.md** — các chuẩn và quy ước chung luôn được nạp

**Skill cá nhân (`~/.claude/skills/`):**
- Tạo các biến thể cá nhân dưới những tên khác để bạn không ảnh hưởng tới đồng đội

## 5.6 Planning Mode so với Thực thi trực tiếp

**Planning mode:**
- Model chỉ điều tra và lập kế hoạch; không thực hiện thay đổi
- Dùng Read, Grep, Glob để khám phá codebase
- Tạo ra một kế hoạch triển khai để người dùng phê duyệt
- Khám phá an toàn, không có tác dụng phụ

**Khi nào dùng planning mode:**
- Thay đổi lớn (hàng chục tệp)
- Nhiều cách tiếp cận hợp lý (microservices: định nghĩa ranh giới thế nào?)
- Các quyết định kiến trúc (framework nào? cấu trúc ra sao?)
- Codebase chưa quen thuộc (bạn phải hiểu trước khi thay đổi)
- Migration thư viện ảnh hưởng tới 45+ tệp

**Khi nào dùng thực thi trực tiếp:**
- Sửa lỗi trong một tệp với stack trace rõ ràng
- Thêm một bước validation
- Các thay đổi đã hiểu rõ, không mơ hồ

**Cách tiếp cận kết hợp:**
1. Planning mode để điều tra và thiết kế
2. Người dùng phê duyệt kế hoạch
3. Thực thi trực tiếp để triển khai kế hoạch đã được duyệt

**Subagent Explore** — một subagent chuyên dụng để khám phá codebase:
- Tách đầu ra dài dòng khỏi context chính
- Chỉ trả về một bản tóm tắt
- Ngăn cạn kiệt context window trong các tác vụ nhiều giai đoạn

## 5.7 Lệnh `/compact`

`/compact` là một lệnh tích hợp sẵn để nén context:
- Tóm tắt lịch sử trước đó để giải phóng context window
- Dùng trong các session điều tra dài khi context bị lấp đầy bởi đầu ra tool dài dòng
- Rủi ro: các giá trị số chính xác, ngày tháng và chi tiết cụ thể có thể bị mất trong quá trình tóm tắt

## 5.8 Lệnh `/memory`

`/memory` là một lệnh tích hợp sẵn để quản lý bộ nhớ giữa các session:
- Liệt kê `CLAUDE.md`, `CLAUDE.local.md` và các tệp bộ nhớ khác của bạn ở phạm vi người dùng và dự án; chọn một tệp để mở nó trong trình soạn thảo (tệp chưa tồn tại sẽ được tạo mới)
- Cũng dùng để bật hoặc tắt auto memory và mở các ghi chú mà Claude đã lưu ở đó
- Những gì bạn lưu trong các tệp này được tự động nạp khi bắt đầu mỗi session
- Hữu ích để lưu trữ quy ước dự án, sở thích người dùng, các lệnh thường dùng và context công việc hiện tại
- Một giải pháp thay thế cho việc giải thích lại cùng các chỉ dẫn trong mỗi session

## 5.9 Claude Code CLI cho CI/CD

**Cờ `-p` (hoặc `--print`):**

```bash
claude -p "Analyze this pull request for security issues"
```

- Chế độ không tương tác: xử lý prompt, in ra stdout, rồi thoát
- Không chờ người dùng nhập liệu
- Cách đúng duy nhất để chạy Claude trong các pipeline CI/CD

**Structured output cho CI:**

```bash
claude -p "Review this PR" --output-format json \
  --json-schema '{"type":"object","properties":{"findings":{"type":"array","items":{"type":"string"}}},"required":["findings"]}'
```

- `--output-format json` — đầu ra ở dạng JSON
- `--json-schema` — validation đầu ra so với một schema
- Kết quả có thể được phân tích cú pháp để tự động đăng các bình luận inline trên PR
- JSON đã được validation nằm trong trường `structured_output` của kết quả

**Giới hạn và prompt cho các lần chạy không giám sát:**

```bash
claude -p "Review this PR" --max-turns 5 --max-budget-usd 2 \
  --append-system-prompt "Report only security and correctness issues"
```

- `--max-turns` — giới hạn số lượt agentic (chỉ ở print mode)
- `--max-budget-usd` — dừng lần chạy khi chi phí ước tính đạt tới số tiền đó (chỉ ở print mode)
- `--system-prompt` thay thế toàn bộ system prompt mặc định; `--append-system-prompt` bổ sung vào đó và giữ lại các hướng dẫn tích hợp sẵn của Claude Code, thường là lựa chọn an toàn hơn trong CI

**`REVIEW.md`** chứa các hướng dẫn của repository chỉ dành cho code review: cần gắn cờ gì và bỏ qua gì. Code Review đọc tệp này từ nhánh gốc (base branch), không bao giờ từ chính các thay đổi của pull request, nên một pull request không thể tự viết lại quy tắc review của mình. Các quy ước chung vẫn nằm trong CLAUDE.md.

**Tách biệt context của session:**
Cùng một session Claude đã tạo ra code thường kém hiệu quả hơn khi review nó (model giữ lại context lập luận của mình và ít có khả năng phản biện chính các quyết định của nó). Hãy dùng một instance độc lập để review.

**Ngăn các bình luận trùng lặp:**
Khi review lại sau các commit mới, hãy đưa kết quả review trước đó vào context và chỉ dẫn Claude chỉ báo cáo các vấn đề mới hoặc chưa được giải quyết.

## 5.10 `fork_session` và Quản lý Session

**`--resume <session-name>`** tiếp tục một session đã đặt tên:

```bash
claude --resume investigation-auth-bug
```

- Tiếp tục một cuộc hội thoại trước đó với context đã lưu
- Hữu ích cho các cuộc điều tra dài trải qua nhiều session
- Rủi ro: nếu các tệp đã thay đổi kể từ session trước, kết quả của tool có thể bị lỗi thời

**`fork_session`** tạo một nhánh độc lập từ context dùng chung:

```
Codebase investigation
         |
    fork_session
    /           \
Approach A:      Approach B:
Redux            Context API
```

- Cả hai fork đều kế thừa context cho tới điểm phân nhánh
- Sau đó, chúng phân kỳ độc lập với nhau
- Hữu ích để so sánh các cách tiếp cận hoặc thử nghiệm các chiến lược
- `fork_session=True` là tùy chọn của Agent SDK; trong CLI, điều tương tự là `claude --resume investigation-auth-bug --fork-session`

**Khi nào nên bắt đầu một session mới thay vì tiếp tục (resume):**
- Kết quả của tool đã lỗi thời (các tệp đã thay đổi)
- Đã trôi qua nhiều thời gian và context đã suy giảm
- Tốt hơn nên khởi động lại với "Đây là bản tóm tắt ngắn về những gì chúng ta đã tìm thấy: ..." thay vì tiếp tục với dữ liệu tool cũ

## 5.11 Quy tắc Quyền và Hook

Một quy tắc nên đặt ở đâu tùy thuộc vào mức độ nghiêm ngặt mà nó phải được tuân thủ:

| Bạn cần gì | Đặt ở đâu | Vì sao |
|---|---|---|
| Một ưu tiên ("ưu tiên pnpm", "giữ các hàm nhỏ gọn") | CLAUDE.md | Hướng dẫn mà model làm theo; không có gì cưỡng chế nó |
| Một lệnh cấm ("không bao giờ đọc `.env`", "không `git push`") | Một quy tắc quyền trong settings | Claude Code kiểm tra nó trước khi tool chạy |
| Một hành động phải chạy mỗi lần (định dạng sau mỗi lần chỉnh sửa) | Một hook | Chạy ở mọi sự kiện khớp, bất kể model quyết định gì |

**Quy tắc quyền** nằm trong `.claude/settings.json` (chia sẻ với nhóm), `.claude/settings.local.json` (cá nhân, không commit) hoặc `~/.claude/settings.json` (tất cả dự án của bạn):

```json
{
  "permissions": {
    "allow": ["Bash(npm run test *)"],
    "ask": ["Bash(git push *)"],
    "deny": ["Read(./.env)", "Bash(curl *)"]
  }
}
```

- Các quy tắc được đánh giá theo thứ tự deny, rồi ask, rồi allow; quy tắc khớp đầu tiên thắng
- Một quy tắc allow hẹp hơn không thể tạo ngoại lệ cho một quy tắc deny rộng
- Một hook PreToolUse trả lời "allow" không vượt qua được một quy tắc deny khớp

**Hook** trong cùng các tệp settings đó chạy một lệnh tại một sự kiện vòng đời:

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

- Các sự kiện giống với hook của Agent SDK (3.5): `PreToolUse`, `PostToolUse` và các sự kiện khác, được cấu hình trong settings thay vì trong code
- Một command hook `PreToolUse` chặn một lời gọi bằng cách thoát với mã 2 (stderr của nó được gửi tới Claude) hoặc bằng cách in ra JSON với `"permissionDecision": "deny"`

---

# Chương 6: Prompt Engineering — Các kỹ thuật nâng cao

> Tài liệu: [Prompt Engineering](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/overview) | [Anthropic Cookbook](https://github.com/anthropics/anthropic-cookbook)

## 6.1 Few-shot Prompting

Few-shot prompting là việc đưa vào prompt 2–4 ví dụ input/output để minh họa hành vi mong đợi.

**Vì sao few-shot hiệu quả hơn so với mô tả bằng văn bản:**
- Một chỉ dẫn mơ hồ như “hãy chính xác hơn” có thể được hiểu theo nhiều cách
- Một ví dụ cho thấy rõ ràng, không nhập nhằng định dạng và logic ra quyết định mong đợi
- Mô hình khái quát hóa mẫu (pattern) cho các trường hợp mới (nó không chỉ lặp lại các ví dụ)

**Các loại ví dụ few-shot và khi nào dùng chúng:**

1. **Ví dụ cho các kịch bản nhập nhằng:**

```
Request: "My order is broken"
Action: Call get_customer -> lookup_order -> check status.
Rationale: “broken” may mean a damaged item; you need order details.

Request: "Get me a manager"
Action: Immediately call escalate_to_human.
Rationale: The customer explicitly requests a human. Do not attempt to solve autonomously.
```

2. **Ví dụ cho việc định dạng output:**

```
Finding example:
{
  "location": "src/auth/login.ts:42",
  "issue": "SQL injection in the username parameter",
  "severity": "critical",
  "suggested_fix": "Use a parameterized query"
}
```

3. **Ví dụ để phân biệt code chấp nhận được với code có vấn đề:**

```
// Chấp nhận được (không gắn cờ):
const items = data.filter(x => x.active);

// Có vấn đề (gắn cờ):
const items = data.filter(x => x.active == true); // Dùng so sánh nghiêm ngặt ===
```

4. **Ví dụ cho việc trích xuất từ các định dạng tài liệu khác nhau:**

```
Document with inline citations:
"As shown in the study (Smith, 2023), the rate is 42%."
-> {"value": "42%", "source": "Smith, 2023", "type": "inline_citation"}

Document with bibliography references:
"The rate is 42%. [1]"
-> {"value": "42%", "source": "reference_1", "type": "bibliography"}
```

5. **Ví dụ cho các phép đo không chính thức:**

```
Text: "about two handfuls of rice"
-> {"amount": "~100g", "original_text": "two handfuls", "precision": "approximate"}

Text: "a pinch of salt"
-> {"amount": "~1g", "original_text": "a pinch", "precision": "approximate"}
```

Few-shot đặc biệt hiệu quả khi trích xuất các đơn vị đo lường không chính thức và phi tiêu chuẩn vốn quá đa dạng để chỉ dựa vào các chỉ dẫn theo quy tắc thuần túy.

**Các quy tắc chuẩn hóa định dạng trong prompt:**
Khi sử dụng JSON schema nghiêm ngặt cho structured output, hãy thêm các quy tắc chuẩn hóa vào prompt:

```
Normalization:
- Dates: always ISO 8601 (YYYY-MM-DD); "yesterday" -> compute an absolute date
- Currency: numeric amount + currency code; "five bucks" -> {"amount": 5, "currency": "USD"}
- Percentages: decimal fraction; "half" -> 0.5
```

Điều này ngăn ngừa các lỗi ngữ nghĩa khi JSON hợp lệ về mặt cú pháp nhưng các giá trị lại không nhất quán.

## 6.2 Tiêu chí rõ ràng so với chỉ dẫn mơ hồ

**Tệ (mơ hồ):**

```
Check code comments for accuracy.
Be conservative—report only high-confidence findings.
```

**Tốt (tiêu chí rõ ràng):**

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

**Định nghĩa tiêu chí mức độ nghiêm trọng kèm ví dụ:**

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

## 6.3 Prompt Chaining

Prompt chaining chia một tác vụ phức tạp thành một chuỗi các bước tập trung:

```
Step 1: Analyze auth.ts (local issues only)
       -> Output: list of issues in auth.ts

Step 2: Analyze database.ts (local issues only)
       -> Output: list of issues in database.ts

Step 3: Integration pass (cross-file dependencies)
       -> Output: issues at module boundaries
```

**Vì sao điều này quan trọng:**
- Tránh **sự pha loãng chú ý (attention dilution)**—khi mô hình nhận quá nhiều file cùng lúc, nó có thể bỏ sót lỗi trong một số file đồng thời chỉ đưa ra nhận xét hời hợt cho những file khác
- Đảm bảo chất lượng phân tích nhất quán cho mỗi file
- Cho phép phân tích riêng các tương tác giữa các file (cross-file)

**Khi nào dùng prompt chaining so với phân rã động (dynamic decomposition):**
- **Prompt chaining** — các tác vụ có thể dự đoán, lặp lại được (code review, migration file)
- **Dynamic decomposition** — các cuộc điều tra mở (open-ended) nơi các tác vụ con chỉ trở nên rõ ràng trong quá trình thực thi

## 6.4 Mẫu “Phỏng vấn” (Interview)

Trước khi triển khai một giải pháp, Claude đặt các câu hỏi làm rõ:

```
Claude: "Before implementing caching for the API, a few questions:
1. Which cache invalidation strategy do you prefer—TTL or event-based?
2. Is stale data acceptable when the cache is unavailable?
3. Should caching be per-user or global?
4. What is the expected data volume to cache?"
```

**Khi nào điều này hữu ích:**
- Lĩnh vực không quen thuộc (fintech, y tế, hệ thống pháp lý)
- Các tác vụ có hệ quả không hiển nhiên (chiến lược cache, các chế độ lỗi)
- Có nhiều cách tiếp cận khả thi mà lựa chọn tốt nhất phụ thuộc vào ngữ cảnh

## 6.5 Validation và Retry-with-Feedback

Khi dữ liệu trích xuất không vượt qua validation:

```
Step 1: Extract data from the document
Step 2: Validate (Pydantic, JSON Schema, business rules)
Step 3: If there's an error—retry with context:
  - The original document
  - The previous (incorrect) extraction
  - The specific error: "Field 'total' = 150, but sum(line_items) = 145. Re-check values."
```

**Khi nào retry sẽ hiệu quả:**
- Lỗi định dạng (ngày sai định dạng)
- Lỗi cấu trúc (một trường được đặt sai vị trí)
- Sự không nhất quán về số học (mô hình có thể kiểm tra lại)

**Khi nào retry sẽ KHÔNG giúp ích:**
- Thông tin không có trong tài liệu nguồn
- Ngữ cảnh cần thiết nằm bên ngoài (dữ liệu nằm trong một tài liệu khác không được cung cấp)

**Pydantic như một công cụ validation:**
Pydantic là một thư viện Python để validation dữ liệu dựa trên schema. Đối với kỳ thi, các điểm then chốt là:
- **Validation cấu trúc:** kiểu dữ liệu, tính bắt buộc, ràng buộc enum được kiểm tra trong code sau khi nhận JSON từ Claude
- **Validation ngữ nghĩa:** các validator tùy chỉnh thực thi logic nghiệp vụ (tổng các mục bằng tổng cuối; start_date < end_date)
- **Vòng lặp validate–retry:** khi validation của Pydantic thất bại, dựng một thông báo lỗi và prompt lại Claude với ngữ cảnh lỗi
- **Sinh JSON Schema:** các model Pydantic có thể sinh JSON Schema cho `tool_use`, cung cấp một nguồn chân lý duy nhất (single source of truth)

## 6.6 Tự sửa lỗi (Self-correction)

Một mẫu để phát hiện mâu thuẫn nội tại:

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

Mô hình trích xuất cả giá trị được nêu ra và một giá trị được tính toán—nếu chúng khác nhau, `conflict_detected` cho phép bạn xử lý sự chênh lệch.

---

# Chương 7: Message Batches API

> Tài liệu: [Message Batches](https://platform.claude.com/docs/en/build-with-claude/batch-processing)

## 7.1 Tổng quan

Message Batches API cho phép bạn gửi các batch yêu cầu để xử lý bất đồng bộ:

| Thuộc tính | Giá trị |
|---|---|
| Tiết kiệm | **50%** so với các lệnh gọi đồng bộ |
| Cửa sổ xử lý | Lên đến **24 giờ** (không có cam kết SLA về latency) |
| Giới hạn kích thước batch | **100.000** yêu cầu hoặc **256 MB** mỗi batch, tùy giới hạn nào đạt trước |
| Tool calling nhiều lượt | **Không được hỗ trợ** (một yêu cầu = một phản hồi) |
| Tương quan | Trường `custom_id` để liên kết yêu cầu và phản hồi |

Các tác vụ vượt quá giới hạn kích thước batch phải được chia thành nhiều batch.

## 7.2 Khi nào dùng Batch API so với Synchronous API

| Tác vụ | API | Vì sao |
|---|---|---|
| Kiểm tra PR trước khi merge | **Synchronous** | Lập trình viên đang chờ; 24 giờ là không chấp nhận được |
| Báo cáo nợ kỹ thuật qua đêm | **Batch** | Kết quả cần có vào sáng hôm sau; tiết kiệm 50% |
| Kiểm toán bảo mật hằng tuần | **Batch** | Không khẩn cấp; tiết kiệm 50% |
| Code review tương tác | **Synchronous** | Yêu cầu phản hồi tức thì |
| Xử lý 10.000 tài liệu | **Batch** | Xử lý khối lượng lớn; tiết kiệm là đáng kể |

## 7.3 Sử dụng `custom_id`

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

`custom_id` cho phép bạn:
- Liên kết kết quả với tài liệu gốc
- Khi thất bại, gửi lại chỉ những tài liệu bị lỗi
- Tránh xử lý lại những tài liệu đã thành công

## 7.4 Xử lý các thất bại trong Batch

1. Gửi một batch gồm 100 tài liệu
2. 95 tài liệu thành công; 5 tài liệu thất bại (vượt giới hạn context)
3. Xác định các tài liệu lỗi bằng `custom_id`
4. Điều chỉnh chiến lược (ví dụ, chia các tài liệu dài thành các đoạn nhỏ)
5. Gửi lại chỉ 5 tài liệu bị lỗi

## 7.5 Lập kế hoạch SLA

Nếu bạn cần kết quả trong 30 giờ và Batch API có thể mất đến 24 giờ:
- Cửa sổ gửi: 30 - 24 = **6 giờ**
- Các batch phải được gửi không muộn hơn 24 giờ trước hạn chót
- Đối với việc gửi thường xuyên, hãy chia thành các cửa sổ 4 giờ

---

# Chương 8: Các chiến lược phân rã tác vụ

## 8.1 Pipeline cố định (Prompt Chaining)

Mỗi bước được định nghĩa trước:

```
Document -> Metadata extraction -> Data extraction -> Validation -> Enrichment -> Final output
```

**Khi nào dùng:**
- Cấu trúc tác vụ có thể dự đoán (các bản review luôn theo cùng một template)
- Tất cả các bước đều được biết trước
- Bạn cần sự ổn định và khả năng tái lập

## 8.2 Phân rã thích ứng động (Dynamic Adaptive Decomposition)

Các tác vụ con được sinh ra dựa trên các kết quả trung gian:

```
1. "Add tests for a legacy codebase"
2. -> First: map the structure (Glob, Grep)
3. -> Found: 3 modules with no tests, 2 with partial coverage
4. -> Prioritize: start with the payments module (high risk)
5. -> During work: discovered a dependency on an external API
6. -> Adapt: add a mock for the external API before writing tests
```

**Khi nào dùng:**
- Các tác vụ điều tra mở (open-ended)
- Khi không biết trước toàn bộ phạm vi
- Khi mỗi bước phụ thuộc vào kết quả của bước trước

## 8.3 Code Review nhiều lượt (Multi-pass)

Đối với các pull request có 10+ file:

```
Pass 1 (per-file): Analyze auth.ts -> list local issues
Pass 1 (per-file): Analyze database.ts -> list local issues
Pass 1 (per-file): Analyze routes.ts -> list local issues
...
Pass 2 (integration): Analyze relationships between files
  -> Cross-file issues: inconsistent types, circular dependencies
```

**Vì sao một lượt duy nhất qua 14 file là tệ:**
- Sự pha loãng chú ý (attention dilution): phân tích sâu cho một số file, hời hợt cho những file khác
- Nhận xét không nhất quán: một mẫu bị gắn cờ ở file này nhưng được chấp nhận ở file khác
- Bỏ sót lỗi: các lỗi hiển nhiên bị bỏ qua do quá tải nhận thức

---

# Chương 9: Escalation và Human-in-the-Loop

## 9.1 Khi nào escalation lên cho con người

**Các tác nhân kích hoạt escalation (quy tắc rõ ràng):**

| Tình huống | Hành động |
|---|---|
| Khách hàng yêu cầu rõ ràng “get me a manager” | Escalation ngay lập tức; không cố tự giải quyết |
| Chính sách không bao quát yêu cầu | Escalation (ví dụ, so giá với đối thủ cạnh tranh khi chính sách không đề cập) |
| Agent không thể tiến triển | Escalation sau một số lần thử hợp lý |
| Thao tác tài chính vượt ngưỡng | Escalation (tốt nhất nên thực thi qua một hook, không phải bằng prompt) |
| Nhiều kết quả khớp khi tìm kiếm khách hàng | Yêu cầu thêm định danh; không phỏng đoán |

**Điều gì KHÔNG phải là tác nhân kích hoạt đáng tin cậy:**

| Phương pháp không đáng tin cậy | Vì sao nó thất bại |
|---|---|
| Phân tích cảm xúc (sentiment analysis) | Tâm trạng khách hàng không tương quan với độ phức tạp của vụ việc |
| Mức độ tự tin do mô hình tự đánh giá (1–10) | Mô hình có thể sai một cách tự tin; hiệu chỉnh (calibration) kém |
| Một bộ phân loại tự động | Overengineering; có thể đòi hỏi dữ liệu huấn luyện mà bạn không có |

## 9.2 Các mẫu Escalation

**Escalation ngay lập tức:**

```
Customer: "I want to speak to a manager"
Agent: [immediately calls escalate_to_human]
NOT: "I can help with your issue, let me..."
```

**Escalation sau khi cố gắng giải quyết:**

```
Customer: "My refrigerator broke two days after purchase"
Agent: [checks the order, offers a warranty replacement]
If the customer is not satisfied -> escalate
```

**Escalation tinh tế (ghi nhận → giải quyết → escalation khi khách hàng nhắc lại):**

```
Customer: "This is outrageous, I'm very unhappy with the quality!"
Agent: [acknowledges frustration] "I understand your frustration."
       [offers resolution] "I can offer a replacement or a refund."
Customer: "No, I want to talk to someone!"
Agent: [customer insists again -> immediate escalation]
```

Nguyên tắc then chốt: ghi nhận cảm xúc trước, sau đó đề xuất một giải pháp cụ thể, và chỉ escalation nếu khách hàng nhắc lại mong muốn gặp người thật. Đừng escalation ngay lần đầu khách hàng bày tỏ sự không hài lòng (điều đó không giống với việc yêu cầu gặp quản lý).

**Escalation cho một lỗ hổng chính sách:**

```
Customer: "Competitor X has this item 30% cheaper—give me a discount"
Policy: covers price adjustments only on your own site
Agent: [escalates — policy does not cover competitor price matching]
```

## 9.3 Các giao thức bàn giao có cấu trúc (Structured Handoff)

Khi escalation, agent nên chuyển một bản tóm tắt có cấu trúc cho con người:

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

Người vận hành là con người không có quyền truy cập toàn bộ bản ghi hội thoại—họ chỉ thấy bản tóm tắt này. Do đó nó phải đầy đủ và tự chứa (self-contained).

## 9.4 Hiệu chỉnh độ tin cậy và giám sát của con người

Đối với các hệ thống trích xuất dữ liệu:

1. **Điểm tin cậy ở cấp độ trường:** mô hình xuất ra một điểm tin cậy cho mỗi trường được trích xuất
2. **Hiệu chỉnh (Calibration):** dùng các tập validation đã gắn nhãn để tinh chỉnh các ngưỡng
3. **Định tuyến (Routing):**
   - Độ tin cậy cao + độ chính xác ổn định -> xử lý tự động
   - Độ tin cậy thấp hoặc nguồn nhập nhằng -> con người review

**Lấy mẫu ngẫu nhiên phân tầng (Stratified random sampling):**
- Ngay cả với các lần trích xuất có độ tin cậy cao, hãy thường xuyên kiểm toán một mẫu
- Độ chính xác tổng hợp 97% có thể che giấu 40% lỗi đối với một loại tài liệu cụ thể
- Phân tích độ chính xác theo loại tài liệu và theo trường, không chỉ tổng thể

---

# Chương 10: Xử lý lỗi trong các hệ thống đa agent

## 10.1 Các nhóm lỗi

| Nhóm | Ví dụ | Có thể retry | Hành động của agent |
|---|---|---|---|
| **Tạm thời (Transient)** | Timeout, 503, lỗi mạng | Có | Retry với exponential backoff |
| **Validation** | Định dạng input không hợp lệ, thiếu trường bắt buộc | Không (sửa input) | Điều chỉnh yêu cầu và retry |
| **Nghiệp vụ (Business)** | Vi phạm chính sách, vượt ngưỡng | Không | Giải thích cho người dùng; đề xuất phương án thay thế |
| **Quyền (Permission)** | Bị từ chối truy cập | Không | Escalation |

## 10.2 Các anti-pattern trong xử lý lỗi

| Anti-pattern | Vấn đề | Cách tiếp cận đúng |
|---|---|---|
| Trạng thái chung chung “search unavailable” | Coordinator không thể quyết định cách khôi phục | Trả về loại lỗi, query, kết quả một phần, phương án thay thế |
| Ém lỗi âm thầm (kết quả rỗng = thành công) | Coordinator tưởng rằng không có kết quả khớp, nhưng thực ra đó là một thất bại | Phân biệt “không có kết quả” với “tìm kiếm thất bại” |
| Hủy toàn bộ workflow khi một lần thất bại | Bạn mất tất cả các kết quả một phần | Tiếp tục với kết quả một phần; chú thích các lỗ hổng |
| Retry vô hạn bên trong một subagent | Latency và lãng phí tài nguyên | Khôi phục cục bộ (1–2 lần retry), sau đó lan truyền lên coordinator |

## 10.3 Một lỗi subagent có cấu trúc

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

Điều này cung cấp cho coordinator thông tin cần thiết để quyết định:
- Retry với một query đã chỉnh sửa?
- Dùng kết quả một phần?
- Ủy thác cho một subagent khác?
- Tiếp tục mà không có phần này và chú thích lỗ hổng?

## 10.4 Chú thích độ bao phủ trong bản tổng hợp cuối cùng

```markdown
## Báo cáo: Tác động của AI lên các ngành sáng tạo

### Visual Art (BAO PHỦ ĐẦY ĐỦ)
[research results]

### Music (BAO PHỦ MỘT PHẦN — search agent timeout)
[partial results]
⚠️ Note: coverage for this section is limited due to a timeout in the search agent.

### Literature (BAO PHỦ ĐẦY ĐỦ)
[research results]
```

---

# Chương 11: Quản lý Context trong Hệ thống Production

## 11.1 Trích xuất các Sự kiện ra một Block Riêng

Thay vì dựa vào lịch sử hội thoại (vốn bị suy giảm trong quá trình tóm tắt), hãy trích xuất các sự kiện quan trọng vào một block có cấu trúc:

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

Đưa block này vào mọi prompt, bất kể lịch sử được tóm tắt như thế nào.

## 11.2 Cắt gọn Kết quả Tool

Nếu `lookup_order` trả về hơn 40 trường nhưng bạn chỉ cần 5 trường cho tác vụ hiện tại:

```python
# PostToolUse hook: chỉ giữ lại các trường liên quan
async def trim_order_fields(input_data, tool_use_id, context):
    result = json.loads(input_data["tool_response"])
    keep = ("order_id", "status", "total", "items", "return_eligible")
    trimmed = {k: result[k] for k in keep}
    return {"hookSpecificOutput": {"hookEventName": "PostToolUse",
                                   "updatedToolOutput": json.dumps(trimmed)}}

options = ClaudeAgentOptions(hooks={"PostToolUse": [
    HookMatcher(matcher="mcp__orders__lookup_order", hooks=[trim_order_fields])]})
```

Cách này tiết kiệm context và giảm nhiễu.

## 11.3 Đầu vào Nhận biết Vị trí

Đặt thông tin then chốt với lưu ý về hiệu ứng lost-in-the-middle:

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

## 11.4 Tệp Scratchpad

Trong các cuộc điều tra dài, agent có thể ghi các phát hiện quan trọng vào một tệp scratchpad:

```
# investigation-scratchpad.md
## Key findings
- PaymentProcessor in src/payments/processor.ts inherits from BaseProcessor
- refund() is called from 3 places: OrderController, AdminPanel, CronJob
- External PaymentGateway API has a rate limit of 100 req/min
- Migration #47 added refund_reason (NOT NULL) — 2024-12-01
```

Khi context bị suy giảm (hoặc trong một session mới), agent có thể tham khảo scratchpad thay vì chạy lại quá trình khám phá.

## 11.5 Ủy quyền cho Subagent để Bảo vệ Context

```
Main agent: "Investigate dependencies of the payments module"
  -> Subagent (Explore): reads 15 files, traces imports
  -> Returns: "Payments depends on AuthService, OrderModel, and the external PaymentGateway API"

Main agent: keeps one line in context instead of 15 files
```

**Lớp context riêng biệt:**
Trong các hệ thống multi-agent, mỗi subagent hoạt động trong một ngân sách context giới hạn—nó chỉ nhận thông tin cần thiết cho tác vụ của mình. Coordinator đóng vai trò như một lớp context riêng biệt: nó tổng hợp các đầu ra của subagent, lưu trữ trạng thái toàn cục, và phân bổ context. Điều này ngăn chặn “rò rỉ context”, khi một agent chiếm dụng cửa sổ context bằng thông tin không liên quan đến các agent khác.

**Ngân sách context bị ràng buộc cho subagent:**
- Gửi context tối thiểu: một tác vụ cụ thể + dữ liệu cần thiết
- Hướng dẫn subagent trả về kết quả có cấu trúc, không phải các bãi dữ liệu thô
- Dùng danh sách `tools` trong `AgentDefinition` của subagent (hoặc `disallowedTools`) để giới hạn bộ tool của nó—ít tool hơn nghĩa là ít phân tâm hơn và chi phí context thấp hơn

## 11.6 Lưu trữ Trạng thái có Cấu trúc (để phục hồi sau sự cố)

Mỗi agent xuất trạng thái của nó ra một vị trí đã biết:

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

Coordinator nạp một manifest khi tiếp tục:

```jsonc
// agent-state/manifest.json
{
  "web-search": "completed",
  "doc-analysis": "in_progress",
  "synthesis": "not_started"
}
```

---

# Chương 12: Bảo toàn Provenance

## 12.1 Vấn đề Mất Quy kết Nguồn

Khi tóm tắt kết quả từ nhiều nguồn, liên kết “tuyên bố → nguồn” có thể bị mất:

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

## 12.2 Xử lý Dữ liệu Xung đột

Khi hai nguồn cung cấp các giá trị khác nhau:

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

Đừng tùy tiện chọn một giá trị. Hãy giữ lại cả hai kèm theo quy kết nguồn và để coordinator quyết định.

## 12.3 Bao gồm Ngày tháng để Diễn giải Đúng

Nếu không có ngày tháng, các khác biệt theo thời gian có thể bị hiểu nhầm thành mâu thuẫn:

```
Bad: "Source A says 10%, source B says 15%. Contradiction."
Good: "Source A (2023) says 10%, source B (2024) says 15%. Likely +5% growth over a year."
```

## 12.4 Trình bày theo Loại Nội dung

Đừng ép mọi thứ vào một định dạng duy nhất:
- Dữ liệu tài chính -> bảng
- Tin tức và phân tích -> văn xuôi
- Phát hiện kỹ thuật -> danh sách có cấu trúc
- Chuỗi thời gian -> sắp xếp theo trình tự thời gian

---

# Chương 13: Các Tool Tích hợp sẵn của Claude Code

## 13.1 Tham chiếu Lựa chọn Tool

| Tác vụ | Tool | Ví dụ |
|---|---|---|
| Tìm tệp theo tên/mẫu | **Glob** | `**/*.test.tsx`, `src/components/**/*.ts` |
| Tìm kiếm bên trong tệp | **Grep** | Tên hàm, thông báo lỗi, import |
| Đọc toàn bộ một tệp | **Read** | Nạp một tệp để phân tích |
| Ghi một tệp mới | **Write** | Tạo một tệp từ đầu |
| Chỉnh sửa chính xác một tệp có sẵn | **Edit** | Thay thế một đoạn cụ thể qua khớp văn bản duy nhất |
| Chạy một lệnh shell | **Bash** | git, npm, chạy test, build |

## 13.2 Chiến lược Điều tra Tăng dần

Đừng đọc tất cả các tệp cùng lúc. Hãy xây dựng hiểu biết một cách tăng dần:

```
1. Grep: find entry points (function definition, export)
2. Read: read the found files
3. Grep: find usages (import, calls)
4. Read: read consumer files
5. Repeat until you have a complete picture
```

## 13.3 Phương án Dự phòng: Read + Write thay vì Edit

Khi Edit thất bại do khớp văn bản không duy nhất:
1. Read — nạp toàn bộ nội dung tệp
2. Sửa đổi nội dung bằng chương trình
3. Write — ghi phiên bản đã cập nhật

---

# PHẦN II: GHI CHÚ THEO LĨNH VỰC THI

---

# Lĩnh vực 1: Kiến trúc và Điều phối Agent (27%)

## 1.1 Thiết kế Agentic Loop để Thực thi Tác vụ Tự chủ

### Kiến thức trọng tâm:
- Vòng đời của agent loop: gửi một yêu cầu Claude, kiểm tra `stop_reason` (`"tool_use"` so với `"end_turn"`), thực thi tool, trả kết quả về cho vòng lặp kế tiếp
- Kết quả của tool được nối thêm vào lịch sử hội thoại để mô hình có thể quyết định hành động tiếp theo
- Ra quyết định do mô hình điều khiển (Claude chọn tool kế tiếp) so với cây quyết định cứng (hard-coded)

### Kỹ năng trọng tâm:
- Điều khiển luồng: tiếp tục vòng lặp khi `stop_reason = "tool_use"` và dừng khi gặp `"end_turn"`
- Nối kết quả của tool vào context giữa các vòng lặp
- Các anti-pattern cần tránh: phân tích văn bản của assistant để xác định hoàn thành, dùng giới hạn số vòng lặp tùy ý làm cơ chế dừng chính

## 1.2 Điều phối Hệ thống Multi-agent (Coordinator–Subagent)

### Kiến thức trọng tâm:
- Kiến trúc hub-and-spoke: coordinator nắm toàn bộ giao tiếp giữa các agent, xử lý lỗi và định tuyến
- Các subagent hoạt động với context tách biệt—chúng không tự động kế thừa lịch sử của coordinator
- Trách nhiệm của coordinator: phân rã tác vụ, ủy thác, tổng hợp kết quả, lựa chọn subagent một cách động
- Rủi ro coordinator phân rã quá hẹp

### Kỹ năng trọng tâm:
- Chia phạm vi nghiên cứu giữa các subagent để giảm thiểu trùng lặp
- Triển khai vòng lặp tinh chỉnh lặp lại (coordinator đánh giá phần tổng hợp và định tuyến lại tác vụ)
- Định tuyến toàn bộ giao tiếp qua coordinator để có khả năng quan sát

## 1.3 Cấu hình các Lời gọi Subagent, Truyền Context và Spawning

### Kiến thức trọng tâm:
- Tool `Task` spawn các subagent; `allowedTools` của coordinator phải bao gồm `"Task"` (`"Agent"` trong Claude Code hiện tại và Agent SDK)
- Context của subagent phải được đưa vào prompt một cách tường minh; subagent không kế thừa context của agent cha
- Cấu hình `AgentDefinition`: mô tả, system prompt, ràng buộc tool
- Quản lý session qua `fork_session` để khám phá các phương án thay thế

### Kỹ năng trọng tâm:
- Đưa toàn bộ đầu ra từ các agent trước vào prompt của subagent
- Dùng định dạng có cấu trúc để tách dữ liệu khỏi metadata khi truyền context
- Spawn các subagent song song qua nhiều lời gọi `Task` trong một lượt duy nhất của coordinator
- Viết prompt cho coordinator theo hướng mục tiêu và tiêu chí chất lượng thay vì hướng dẫn từng bước

## 1.4 Triển khai Workflow Nhiều bước với các Mẫu Thực thi và Bàn giao

### Kiến thức trọng tâm:
- Sự khác biệt giữa **thực thi theo lập trình** (hook, điều kiện tiên quyết) và **hướng dẫn bằng prompt** để sắp xếp thứ tự một workflow
- Khi bạn cần các đảm bảo deterministic (ví dụ, xác minh danh tính trước các thao tác tài chính), chỉ dùng prompt là không đủ
- Giao thức bàn giao có cấu trúc trong quá trình escalation (ID khách hàng, lý do, hành động được khuyến nghị)

### Kỹ năng trọng tâm:
- Điều kiện tiên quyết theo lập trình để chặn các lời gọi phía sau cho đến khi các bước trước hoàn tất (ví dụ, chặn `process_refund` cho đến khi `get_customer` trả về một ID đã được xác minh)
- Phân rã các yêu cầu khách hàng nhiều khía cạnh thành các mục riêng biệt
- Tạo các bản tóm tắt có cấu trúc khi escalation cho con người

## 1.5 Agent SDK Hook để Chặn Lời gọi Tool và Chuẩn hóa Dữ liệu

### Kiến thức trọng tâm:
- Các mẫu hook (ví dụ, `PostToolUse`) để chặn kết quả của tool trước khi mô hình tiêu thụ chúng
- Các hook chặn lời gọi đi ra để thực thi quy tắc tuân thủ (ví dụ, chặn hoàn tiền vượt ngưỡng)
- Hook cung cấp **đảm bảo deterministic** so với hướng dẫn bằng prompt vốn chỉ cung cấp **mức tuân thủ xác suất**

### Kỹ năng trọng tâm:
- Các hook `PostToolUse` để chuẩn hóa định dạng dữ liệu (Unix timestamp, ISO 8601, mã trạng thái dạng số)
- Các hook chặn để ngăn các hành động vi phạm chính sách kèm chuyển hướng sang escalation
- Chọn hook thay vì prompt khi quy tắc nghiệp vụ đòi hỏi sự tuân thủ được đảm bảo

## 1.6 Chiến lược Phân rã Tác vụ cho Workflow Phức tạp

### Kiến thức trọng tâm:
- **Pipeline cố định** (prompt chaining) so với **phân rã thích ứng động** dựa trên kết quả trung gian
- Prompt chaining: các bước tuần tự (phân tích từng file riêng biệt, sau đó chạy một lượt tích hợp)
- Kế hoạch điều tra thích ứng sinh ra các tác vụ con dựa trên những gì đã được phát hiện

### Kỹ năng trọng tâm:
- Dùng prompt chaining cho các đánh giá nhiều khía cạnh có thể dự đoán được; dùng phân rã động cho các điều tra mở
- Chia các đợt review code lớn thành phân tích từng file cộng thêm một lượt tích hợp xuyên file riêng biệt
- Phân rã các tác vụ mở: lập bản đồ cấu trúc trước, sau đó xây dựng một kế hoạch được ưu tiên hóa

## 1.7 Trạng thái Session, Resuming và Forking

### Kiến thức trọng tâm:
- `--resume <session-name>` để tiếp tục các session có tên
- `fork_session` để tạo các nhánh điều tra độc lập từ context dùng chung
- Tầm quan trọng của việc thông báo cho agent về các thay đổi file khi resume session
- Một session mới với bản tóm tắt có cấu trúc có thể đáng tin cậy hơn so với việc resume với kết quả đã lỗi thời

### Kỹ năng trọng tâm:
- Dùng `--resume` để tiếp tục các session điều tra có tên
- Dùng `fork_session` để so sánh các phương án song song
- Chọn giữa resume (context vẫn còn hiện hành) so với khởi tạo một session mới (kết quả đã lỗi thời)

---

# Lĩnh vực 2: Thiết kế Tool và Tích hợp MCP (18%)

## 2.1 Thiết kế Giao diện Tool với Mô tả Rõ ràng

### Kiến thức trọng tâm:
- Mô tả tool là **cơ chế chính** mà một LLM dùng để chọn tool; mô tả tối thiểu dẫn đến việc lựa chọn không đáng tin cậy
- Tầm quan trọng của việc đưa vào định dạng đầu vào, các truy vấn ví dụ, các edge case và ranh giới khả dụng
- Mô tả mơ hồ hoặc chồng lấp gây ra định tuyến sai
- Cách diễn đạt trong system prompt có thể tạo ra những liên tưởng ngoài ý muốn với các tool

### Kỹ năng trọng tâm:
- Viết mô tả phân biệt rõ ràng mỗi tool với các phương án tương tự
- Đổi tên tool để loại bỏ sự chồng lấp về chức năng (ví dụ, `analyze_content` -> `extract_web_results`)
- Chia các tool đa năng thành các tool chuyên biệt với hợp đồng đầu vào/đầu ra rõ ràng

## 2.2 Triển khai Phản hồi Lỗi có Cấu trúc cho Tool MCP

### Kiến thức trọng tâm:
- Cờ `isError` trong phản hồi tool MCP
- Sự khác biệt giữa **lỗi tạm thời** (timeout), **lỗi validation** (đầu vào sai), **lỗi nghiệp vụ** (vi phạm chính sách), và **lỗi truy cập/quyền hạn**
- Lỗi chung chung ("Operation failed") ngăn cản các quyết định phục hồi đúng đắn
- Sự khác biệt giữa lỗi có thể retry và không thể retry

### Kỹ năng trọng tâm:
- Trả về metadata có cấu trúc như `errorCategory` (transient/validation/permission), `isRetryable`, và một thông điệp mà con người đọc được
- Dùng `retryable: false` cho các vi phạm quy tắc nghiệp vụ kèm giải thích rõ ràng hướng đến người dùng
- Thực hiện phục hồi cục bộ bên trong subagent đối với các lỗi tạm thời; chỉ lan truyền những lỗi mà chúng không thể giải quyết
- Phân biệt lỗi truy cập (quyết định retry) với kết quả rỗng hợp lệ (không có kết quả khớp)

## 2.3 Phân bổ Tool Giữa các Agent và Cấu hình `tool_choice`

### Kiến thức trọng tâm:
- Quá nhiều tool cho mỗi agent (ví dụ, 18 thay vì 4–5) **làm giảm** độ tin cậy của việc lựa chọn tool
- Các agent có tool ngoài chuyên môn của mình có xu hướng sử dụng chúng sai cách
- Truy cập tool có phạm vi: chỉ những tool liên quan đến vai trò cộng thêm một tập hạn chế các tiện ích liên vai trò
- `tool_choice`: `"auto"`, `"any"`, và lựa chọn tool bắt buộc (`{"type": "tool", "name": "..."}`)

### Kỹ năng trọng tâm:
- Giới hạn bộ tool của mỗi subagent vào những gì liên quan đến vai trò của nó
- Thay thế các tool tổng quát bằng các phương án bị ràng buộc (ví dụ, `fetch_url` -> `load_document`)
- Dùng `tool_choice: "any"` để đảm bảo có một lời gọi tool thay vì một câu trả lời văn bản
- Bắt buộc một tool cụ thể để đảm bảo thứ tự thực thi

## 2.4 Tích hợp MCP Server vào Claude Code và Workflow của Agent

### Kiến thức trọng tâm:
- Phạm vi MCP server: dự án (`.mcp.json`) cho các nhóm so với người dùng (`~/.claude.json`) cho thử nghiệm
- Thay thế biến môi trường trong `.mcp.json` (ví dụ, `${GITHUB_TOKEN}`) để quản lý secret
- Tool từ tất cả MCP server đã kết nối được khám phá khi kết nối và khả dụng đồng thời
- MCP resource như “danh mục nội dung” (bản tóm tắt tác vụ, schema cơ sở dữ liệu) để giảm các lời gọi tool mang tính khám phá

### Kỹ năng trọng tâm:
- Cấu hình các MCP server dùng chung trong `.mcp.json` của dự án với token dựa trên biến môi trường
- Giữ các server cá nhân/thử nghiệm trong `~/.claude.json`
- Ưu tiên các MCP server cộng đồng hơn các server tùy chỉnh cho các tích hợp tiêu chuẩn

## 2.5 Lựa chọn và Áp dụng các Tool Tích hợp sẵn (Read, Write, Edit, Bash, Grep, Glob)

### Kiến thức trọng tâm:
- **Grep**: tìm kiếm trong nội dung file (tên hàm, thông điệp lỗi, import)
- **Glob**: tìm file theo mẫu tên/phần mở rộng
- **Read/Write**: thao tác toàn bộ file; **Edit**: thay đổi chính xác qua các khớp văn bản duy nhất
- Nếu Edit thất bại do các khớp không duy nhất, hãy chuyển sang dùng Read + Write

### Kỹ năng trọng tâm:
- Dùng Grep để tìm kiếm nội dung và Glob để khám phá file theo mẫu
- Xây dựng sự hiểu biết một cách tăng dần: Grep các điểm vào, sau đó Read để truy vết các luồng
- Truy vết việc sử dụng hàm qua các module bao bọc (wrapper)

---

# Lĩnh vực 3: Cấu hình Claude Code và Workflow (20%)

## 3.1 Cấu hình CLAUDE.md với Phân cấp, Phạm vi và Tổ chức Mô-đun hóa

### Kiến thức trọng tâm:
- Phân cấp CLAUDE.md: người dùng (`~/.claude/CLAUDE.md`), dự án (`.claude/CLAUDE.md` hoặc `CLAUDE.md` ở thư mục gốc), và cấp thư mục (CLAUDE.md trong các thư mục con)
- Cài đặt cấp người dùng chỉ áp dụng cho một người dùng và không được chia sẻ qua VCS
- Cú pháp `@path` để tham chiếu các file bên ngoài (ví dụ, `@./standards/coding-style.md`) nhằm mô-đun hóa CLAUDE.md
- Thư mục `.claude/rules/` chứa các file quy tắc tập trung theo chủ đề thay cho một CLAUDE.md đơn khối
- Các quy tắc quyền trong file settings (`permissions.allow` / `ask` / `deny`, được đánh giá theo thứ tự deny → ask → allow) và các hook của Claude Code (`PreToolUse`, `PostToolUse`) cưỡng chế những gì CLAUDE.md chỉ có thể yêu cầu

### Kỹ năng trọng tâm:
- Chẩn đoán các vấn đề phân cấp (một thành viên mới của nhóm bỏ lỡ hướng dẫn vì chúng ở cấp người dùng thay vì cấp dự án)
- Dùng `@path` (ví dụ, `@./standards/testing.md`) để đưa các tiêu chuẩn vào một cách chọn lọc trong CLAUDE.md của từng package
- Chia một CLAUDE.md lớn thành nhiều file `.claude/rules/` (testing.md, api-conventions.md, deployment.md)
- Chọn giữa CLAUDE.md (một ưu tiên), một quy tắc quyền (một lệnh cấm) và một hook (một hành động phải chạy mỗi lần)

## 3.2 Tạo và Cấu hình các Slash Command và Skill Tùy chỉnh

### Kiến thức trọng tâm:
- **Command của dự án** trong `.claude/commands/` (chia sẻ qua VCS) so với **command của người dùng** trong `~/.claude/commands/`
- Skill trong `.claude/skills/` với frontmatter `SKILL.md`: `context: fork`, `allowed-tools`, `argument-hint`
- `context: fork` chạy skill trong một context subagent tách biệt để nó không làm ô nhiễm session chính
- Các biến thể skill cá nhân có thể nằm trong `~/.claude/skills/` dưới các tên khác nhau

### Kỹ năng trọng tâm:
- Lưu các slash command của dự án trong `.claude/commands/` để cả nhóm đều có chúng
- Dùng `context: fork` để cô lập các skill có đầu ra dài dòng
- Dùng `allowed-tools` để hạn chế những tool mà một skill có thể sử dụng
- Dùng `argument-hint` để nhắc nhở lập trình viên về các tham số bắt buộc

## 3.3 Sử dụng Quy tắc Theo đường dẫn để Tải Quy ước có Điều kiện

### Kiến thức trọng tâm:
- Các file `.claude/rules/` có thể bao gồm frontmatter YAML `paths` để kích hoạt quy tắc dựa trên các mẫu glob
- Các quy tắc theo phạm vi đường dẫn **chỉ** tải khi chỉnh sửa các file khớp, giúp tiết kiệm context và token
- Các quy tắc đường dẫn dựa trên glob có thể được ưu tiên hơn CLAUDE.md cấp thư mục khi các quy ước áp dụng xuyên nhiều thư mục (ví dụ, các bài test)

### Kỹ năng trọng tâm:
- Tạo các file `.claude/rules/` với `paths: ["terraform/**/*"]` để chỉ tải khi làm việc trên các file khớp
- Dùng các mẫu glob (`**/*.test.tsx`) để áp dụng quy ước theo loại file bất kể vị trí
- Ưu tiên các quy tắc theo đường dẫn hơn CLAUDE.md cấp thư mục khi các quy ước trải rộng khắp codebase

## 3.4 Quyết định Khi nào Dùng Planning Mode so với Thực thi Trực tiếp

### Kiến thức trọng tâm:
- **Planning mode**: cho các tác vụ phức tạp với thay đổi lớn, nhiều phương án khả thi và các quyết định kiến trúc
- **Thực thi trực tiếp**: cho các thay đổi đơn giản, đã được hiểu rõ (ví dụ, thêm một validation duy nhất)
- Planning mode cho phép khám phá codebase một cách an toàn trước khi thực hiện thay đổi
- Subagent Explore cô lập đầu ra khám phá dài dòng

### Kỹ năng trọng tâm:
- Dùng planning mode cho các tác vụ có hệ quả về kiến trúc (microservice, các migration chạm tới hơn 45 file)
- Dùng thực thi trực tiếp cho các đợt sửa lỗi có stack trace rõ ràng và một file duy nhất
- Dùng subagent Explore để ngăn việc cạn kiệt context window trong các tác vụ nhiều giai đoạn
- Kết hợp các cách tiếp cận: lập kế hoạch để khám phá, sau đó thực thi để triển khai

## 3.5 Tinh chỉnh Lặp lại để Cải thiện Tiệm tiến

### Kiến thức trọng tâm:
- Các ví dụ đầu vào/đầu ra cụ thể là cách hiệu quả nhất để truyền đạt kỳ vọng
- **Lặp lại theo hướng test**: viết test trước, sau đó lặp lại dựa trên các thất bại
- Mẫu “phỏng vấn”: Claude đặt câu hỏi để làm lộ ra các cân nhắc thiết kế không hiển nhiên
- Khi nào nên cung cấp tất cả vấn đề trong một thông điệp (phụ thuộc lẫn nhau) so với cung cấp tuần tự (độc lập)

### Kỹ năng trọng tâm:
- Cung cấp 2–3 ví dụ đầu vào/đầu ra cụ thể để làm rõ các yêu cầu biến đổi
- Xây dựng các bộ test với hành vi kỳ vọng, các edge case và các yêu cầu hiệu năng trước khi triển khai
- Dùng mẫu phỏng vấn để làm lộ ra các khía cạnh thiết kế (vô hiệu hóa cache, các chế độ lỗi)
- Cung cấp các test case cụ thể với đầu vào mẫu và đầu ra kỳ vọng cho các edge case

## 3.6 Tích hợp Claude Code vào Pipeline CI/CD

### Kiến thức trọng tâm:
- Cờ `-p` (hoặc `--print`) cho chế độ non-interactive trong các pipeline tự động hóa
- `--output-format json` và `--json-schema` cho structured output trong CI
- CLAUDE.md cung cấp context của dự án (tiêu chuẩn test, tiêu chí review) cho Claude Code được kích hoạt bởi CI
- **Cô lập context của session**: chính session đã sinh ra code thì kém hiệu quả hơn trong việc review nó so với một instance độc lập
- `--max-turns` và `--max-budget-usd` giới hạn các lần chạy không giám sát; `--system-prompt` thay thế prompt mặc định, `--append-system-prompt` bổ sung vào đó
- `REVIEW.md`: các hướng dẫn của repository chỉ dành cho code review, được đọc từ nhánh gốc

### Kỹ năng trọng tâm:
- Chạy Claude Code trong CI với `-p` để tránh bị treo khi chờ đầu vào tương tác
- Dùng `--output-format json` + `--json-schema` cho các kết quả có cấu trúc (ví dụ, các comment inline trên pull request)
- Đưa kết quả review trước đó vào khi chạy lại sau các commit mới (chỉ báo cáo các vấn đề mới/chưa được sửa)
- Tài liệu hóa tiêu chuẩn test và các fixture sẵn có trong CLAUDE.md để cải thiện chất lượng sinh test
- Đưa các file test hiện có vào context khi sinh test mới nhằm tránh trùng lặp và giữ phong cách nhất quán
- Giới hạn các lần chạy CI bằng `--max-turns` và `--max-budget-usd`
- Đặt các quy tắc chỉ dành cho review vào `REVIEW.md` và giữ các quy ước chung trong CLAUDE.md

---

# Lĩnh vực 4: Prompt Engineering và Structured Output (20%)

## 4.1 Thiết kế Prompt với Tiêu chí Tường minh để Cải thiện Độ chính xác

### Kiến thức trọng tâm:
- Tiêu chí tường minh hiệu quả hơn các hướng dẫn mơ hồ (ví dụ, “chỉ gắn cờ comment khi chúng mâu thuẫn với code” so với “kiểm tra độ chính xác của comment”)
- Hướng dẫn chung chung kiểu “hãy thận trọng hơn” hoạt động kém hơn so với các tiêu chí phân loại cụ thể
- Tác động của false positive lên niềm tin của lập trình viên: tỷ lệ false-positive cao ở một số hạng mục làm xói mòn niềm tin vào các hạng mục chính xác

### Kỹ năng trọng tâm:
- Định nghĩa tiêu chí review: cái gì cần báo cáo (bug, bảo mật) so với cái gì cần bỏ qua (lỗi style nhỏ)
- Tạm thời vô hiệu hóa các hạng mục có tỷ lệ false-positive cao
- Định nghĩa tiêu chí mức độ nghiêm trọng tường minh với ví dụ code cho mỗi cấp độ

## 4.2 Sử dụng Few-shot Prompting để Cải thiện Tính Nhất quán của Đầu ra

### Kiến thức trọng tâm:
- Các ví dụ few-shot là phương pháp hiệu quả nhất để tạo ra đầu ra được định dạng nhất quán và có tính hành động
- Few-shot có thể minh họa cách xử lý các trường hợp mơ hồ (lựa chọn tool, các lỗ hổng trong độ phủ test)
- Few-shot giúp mô hình tổng quát hóa sang các mẫu mới thay vì chỉ lặp lại các giá trị mặc định
- Few-shot có thể giảm hiện tượng ảo giác (hallucination) trong các tác vụ trích xuất

### Kỹ năng trọng tâm:
- Cung cấp 2–4 ví dụ có mục tiêu cho các kịch bản mơ hồ kèm lý do
- Đưa vào các ví dụ few-shot minh họa định dạng đầu ra (vị trí, vấn đề, mức độ nghiêm trọng, đề xuất sửa)
- Cung cấp các ví dụ phân biệt các mẫu code chấp nhận được với các vấn đề thực sự
- Cung cấp các ví dụ về việc trích xuất đúng từ các tài liệu có cấu trúc khác nhau

## 4.3 Thực thi Structured Output với `tool_use` và JSON Schema

### Kiến thức trọng tâm:
- `tool_use` với JSON Schema là cách đáng tin cậy nhất để đảm bảo đầu ra tuân thủ schema và loại bỏ các lỗi cú pháp JSON
- Với `tool_choice: "auto"` mô hình có thể trả về văn bản; với `"any"` nó phải gọi một tool; lựa chọn bắt buộc thì chọn một tool cụ thể
- JSON Schema nghiêm ngặt loại bỏ các lỗi cú pháp nhưng không ngăn được các lỗi ngữ nghĩa (tổng không khớp; giá trị nằm sai trường)
- Thiết kế schema: trường bắt buộc so với tùy chọn; enum với “other” cộng một chuỗi chi tiết để có khả năng mở rộng

### Kỹ năng trọng tâm:
- Định nghĩa các tool trích xuất với JSON Schema và parse dữ liệu từ kết quả `tool_use`
- Dùng `tool_choice: "any"` để đảm bảo structured output khi tồn tại nhiều schema
- Bắt buộc một lời gọi tool cụ thể: `tool_choice: {"type": "tool", "name": "extract_metadata"}`
- Để các trường ở dạng tùy chọn/nullable khi nguồn có thể không chứa thông tin nhằm tránh bịa ra giá trị
- Dùng các giá trị enum như `"unclear"` và `"other"` cộng các trường chi tiết để phân loại có khả năng mở rộng

## 4.4 Triển khai Validation, Retry và Vòng lặp Phản hồi cho Chất lượng Trích xuất

### Kiến thức trọng tâm:
- Retry kèm phản hồi lỗi: đưa các lỗi validation cụ thể vào prompt retry để hướng dẫn sửa lỗi
- Retry không hiệu quả khi thông tin đơn giản là không có trong nguồn
- Thiết kế vòng lặp phản hồi: theo dõi mẫu đã kích hoạt một phát hiện (`detected_pattern`)
- Lỗi ngữ nghĩa (tổng không khớp) so với lỗi cú pháp (được xử lý bởi `tool_use`)

### Kỹ năng trọng tâm:
- Các prompt tiếp nối với tài liệu gốc, một bản trích xuất sai, và các lỗi validation cụ thể
- Nhận diện khi nào retry sẽ không hiệu quả (thông tin cần thiết chỉ nằm trong một tài liệu bên ngoài)
- Đưa các trường `detected_pattern` vào các phát hiện để phân tích false positive
- Thiết kế tự sửa lỗi bằng cách trích xuất cả `calculated_total` lẫn `stated_total` để phát hiện sai lệch

## 4.5 Thiết kế Chiến lược Batch Processing Hiệu quả

### Kiến thức trọng tâm:
- Message Batches API: tiết kiệm 50%, cửa sổ xử lý lên đến 24 giờ, không có đảm bảo SLA về độ trễ
- Batch processing phù hợp cho các tác vụ không chặn (báo cáo qua đêm, audit) và không phù hợp cho các tác vụ chặn (kiểm tra trước khi merge)
- Batch API không hỗ trợ gọi tool nhiều lượt trong một yêu cầu duy nhất
- Các trường `custom_id` để tương quan request/response trong các batch

### Kỹ năng trọng tâm:
- Dùng API đồng bộ cho các kiểm tra chặn; dùng Batch API cho các khối lượng công việc qua đêm/hàng tuần
- Lập kế hoạch nhịp độ gửi batch dựa trên nhu cầu SLA (ví dụ, cửa sổ 4 giờ cho một đảm bảo 30 giờ với 24 giờ xử lý)
- Xử lý các thất bại bằng cách gửi lại chỉ những tài liệu thất bại (được nhận diện bởi `custom_id`)
- Lặp lại trên prompt bằng một mẫu trước khi chạy xử lý quy mô lớn

## 4.6 Thiết kế Kiến trúc Review Đa instance và Đa lượt

### Kiến thức trọng tâm:
- Hạn chế của tự review: mô hình giữ lại context suy luận của nó và ít có khả năng thách thức các quyết định của chính mình
- Các instance review độc lập (không có context sinh ra) tốt hơn trong việc tìm các vấn đề tinh tế
- Review đa lượt: phân tích cục bộ theo từng file cộng thêm một lượt tích hợp xuyên file để tránh sự pha loãng chú ý

### Kỹ năng trọng tâm:
- Dùng một instance Claude thứ hai độc lập để review các thay đổi mà không có context sinh ra
- Chia các đợt review nhiều file thành các lượt theo từng file cộng thêm các lượt tích hợp để phân tích luồng dữ liệu xuyên file
- Dùng các lượt xác minh với độ tự tin tự đánh giá để định tuyến các đợt review một cách được hiệu chỉnh

---

# Lĩnh vực 5: Quản lý Context và Độ tin cậy (15%)

## 5.1 Quản lý Context Hội thoại để Bảo toàn Thông tin Quan trọng

### Kiến thức trọng tâm:
- Rủi ro của việc tóm tắt tiệm tiến: các giá trị số, phần trăm và ngày tháng bị cô đọng thành các bản tóm tắt mơ hồ
- Hiệu ứng lost-in-the-middle: các mô hình xử lý đáng tin cậy phần đầu và phần cuối của các đầu vào dài, nhưng có thể bỏ sót các phát hiện ở phần giữa
- Đầu ra của tool có thể tích lũy trong context không tương xứng với mức độ liên quan (hơn 40 trường trong khi chỉ cần 5)
- Tầm quan trọng của việc gửi toàn bộ lịch sử hội thoại trong các yêu cầu API tiếp theo
- Cửa sổ trượt (sliding window) trên lịch sử hội thoại và các kết quả truy xuất: giữ nguyên đầy đủ các lượt gần nhất, tóm tắt hoặc loại bỏ các lượt cũ hơn
- Định nghĩa tool cũng chiếm context: tên, mô tả và schema của mọi tool đều được gửi kèm mỗi yêu cầu

### Kỹ năng trọng tâm:
- Trích xuất các sự kiện giao dịch vào một khối “case facts” bền vững nằm ngoài lịch sử đã được tóm tắt
- Cắt gọn các đầu ra tool dài dòng xuống còn các trường liên quan
- Đặt các phát hiện then chốt ở đầu của dữ liệu tổng hợp với các tiêu đề mục tường minh
- Yêu cầu các subagent đưa metadata (ngày tháng, nguồn) vào các đầu ra có cấu trúc
- Chỉ cấp cho agent những tool mà tác vụ của nó cần, để tiết kiệm context và cải thiện việc chọn tool

## 5.2 Thiết kế các Mẫu Escalation Hiệu quả và Giải quyết Sự Mơ hồ

### Kiến thức trọng tâm:
- Các tác nhân kích hoạt escalation phù hợp: yêu cầu rõ ràng cần con người, lỗ hổng/ngoại lệ chính sách, không có khả năng tiến triển
- Escalation tức thì (yêu cầu rõ ràng) so với cố gắng giải quyết (trong phạm vi của agent)
- Phân tích cảm xúc và việc mô hình tự đánh giá độ tự tin là các đại lượng thay thế không đáng tin cậy cho độ phức tạp của vụ việc
- Nhiều khách hàng trùng khớp đòi hỏi phải hỏi thêm định danh, không phải đoán theo heuristic

### Kỹ năng trọng tâm:
- Tiêu chí escalation tường minh với các ví dụ few-shot trong system prompt
- Thực thi ngay các yêu cầu rõ ràng cần con người mà không cần điều tra thêm
- Escalation khi chính sách mơ hồ hoặc im lặng đối với một yêu cầu cụ thể
- Hỏi thêm định danh khi kết quả tool chứa nhiều khớp

## 5.3 Triển khai Chiến lược Lan truyền Lỗi trong Hệ thống Multi-agent

### Kiến thức trọng tâm:
- Context lỗi có cấu trúc (loại thất bại, truy vấn, kết quả một phần, các phương án thay thế) cho phép coordinator phục hồi thông minh hơn
- Phân biệt lỗi truy cập (timeout đòi hỏi một quyết định retry) với kết quả rỗng hợp lệ (không có khớp)
- Trạng thái lỗi chung chung (“search unavailable”) che giấu context có giá trị khỏi coordinator
- Cả việc lặng lẽ chặn lỗi lẫn việc hủy bỏ toàn bộ workflow chỉ vì một thất bại đều là anti-pattern

### Kỹ năng trọng tâm:
- Trả về context lỗi có cấu trúc: loại thất bại, những gì đã được thử, kết quả một phần, các phương án thay thế khả dĩ
- Phân biệt lỗi truy cập với kết quả rỗng hợp lệ
- Thực hiện phục hồi cục bộ trong các subagent đối với các lỗi tạm thời; chỉ lan truyền các lỗi không thể phục hồi kèm kết quả một phần
- Chú thích độ phủ trong phần tổng hợp: cái gì được hỗ trợ tốt so với chỗ nào còn lỗ hổng

## 5.4 Quản lý Context Hiệu quả khi Điều tra các Codebase Lớn

### Kiến thức trọng tâm:
- Suy giảm context trong các session dài: mô hình bắt đầu tạo ra các câu trả lời không ổn định và dẫn chiếu đến “các mẫu điển hình” thay vì các lớp cụ thể
- Các file scratchpad bảo toàn các phát hiện then chốt qua các ranh giới context
- Ủy thác cho các subagent cô lập đầu ra khám phá dài dòng
- Lưu trữ trạng thái có cấu trúc cho phép phục hồi sau khi sự cố (crash recovery)

### Kỹ năng trọng tâm:
- Spawn các subagent cho các câu hỏi cụ thể trong khi giữ việc điều phối cấp cao trong agent chính
- Dùng các file scratchpad để lưu các phát hiện then chốt và dẫn chiếu chúng sau này
- Tóm tắt các phát hiện then chốt trước khi spawn các subagent của giai đoạn kế tiếp
- Dùng `/compact` để giảm mức sử dụng context trong các đợt điều tra dài

## 5.5 Thiết kế Workflow với Giám sát của Con người và Hiệu chỉnh Độ tự tin

### Kiến thức trọng tâm:
- Các chỉ số tổng hợp (ví dụ, độ chính xác tổng thể 97%) có thể che giấu hiệu năng kém trên các loại tài liệu hoặc trường cụ thể
- Lấy mẫu ngẫu nhiên phân tầng đo lường tỷ lệ lỗi trong các đợt trích xuất có độ tự tin cao
- Hiệu chỉnh độ tự tin ở cấp trường bằng cách dùng các tập validation đã gán nhãn
- Xác nhận độ chính xác theo loại tài liệu và phân đoạn trường trước khi tự động hóa

### Kỹ năng trọng tâm:
- Triển khai lấy mẫu ngẫu nhiên phân tầng để phát hiện các mẫu lỗi mới
- Phân tích độ chính xác theo loại tài liệu và trường để xác nhận hiệu năng ổn định
- Xuất ra các điểm độ tự tin ở cấp trường và hiệu chỉnh ngưỡng review bằng dữ liệu đã gán nhãn
- Định tuyến các đợt trích xuất có độ tự tin thấp hoặc nguồn mơ hồ sang con người để review

## 5.6 Bảo toàn Provenance và Xử lý Tính Bất định trong Tổng hợp Đa nguồn

### Kiến thức trọng tâm:
- Quy gán bị mất trong quá trình tóm tắt nếu không bảo toàn các ánh xạ “claim → source”
- Các ánh xạ có cấu trúc phải được bảo toàn trong quá trình tổng hợp
- Xử lý các thống kê mâu thuẫn bằng cách chú thích các xung đột kèm quy gán thay vì tùy tiện chọn một giá trị
- Đưa vào ngày xuất bản/thu thập để tránh việc đọc nhầm các khác biệt theo thời gian thành mâu thuẫn

### Kỹ năng trọng tâm:
- Yêu cầu các subagent xuất ra các ánh xạ “claim → source” (URL, tên tài liệu, trích dẫn)
- Cấu trúc các báo cáo để tách các phát hiện ổn định khỏi các phát hiện đang tranh chấp
- Bảo toàn các giá trị mâu thuẫn kèm chú thích và chuyển chúng cho coordinator để đối soát
- Đưa vào ngày xuất bản để diễn giải theo thời gian đúng đắn
- Render nội dung theo loại: dữ liệu tài chính dạng bảng, tin tức dạng văn xuôi, các phát hiện kỹ thuật dạng danh sách có cấu trúc

---

# Bài tập thực hành

## Bài tập 1: Agent đa công cụ với logic escalation

**Mục tiêu:** Thiết kế một agent loop với tích hợp tool, xử lý lỗi có cấu trúc và escalation.

**Các bước:**
1. Định nghĩa 3–4 MCP tool kèm mô tả chi tiết (bao gồm hai tool tương tự nhau để kiểm tra việc lựa chọn tool)
2. Triển khai một agent loop kiểm tra `stop_reason` (`"tool_use"` / `"end_turn"`)
3. Bổ sung các phản hồi lỗi có cấu trúc: `errorCategory`, `isRetryable`, mô tả
4. Triển khai một interceptor hook chặn các thao tác vượt ngưỡng và định tuyến tới escalation
5. Kiểm thử với các yêu cầu đa khía cạnh

**Lĩnh vực:** 1 (Kiến trúc agent), 2 (Tools và MCP), 5 (Context và độ tin cậy)

---

## Bài tập 2: Cấu hình Claude Code cho phát triển theo nhóm

**Mục tiêu:** Cấu hình CLAUDE.md, custom command, quy tắc theo đường dẫn và MCP server.

**Các bước:**
1. Tạo một CLAUDE.md ở cấp dự án với các tiêu chuẩn áp dụng chung
2. Tạo các file `.claude/rules/` với YAML frontmatter cho những vùng code khác nhau (`paths: ["src/api/**/*"]`, `paths: ["**/*.test.*"]`)
3. Tạo một project skill trong `.claude/skills/` với `context: fork` và `allowed-tools`
4. Cấu hình một MCP server trong `.mcp.json` với biến môi trường + một override cá nhân trong `~/.claude.json`
5. Kiểm thử planning mode so với thực thi trực tiếp trên các tác vụ có độ phức tạp khác nhau

**Lĩnh vực:** 3 (Cấu hình Claude Code), 2 (Tools và MCP)

---

## Bài tập 3: Pipeline trích xuất dữ liệu có cấu trúc

**Mục tiêu:** JSON schema, `tool_use` cho structured output, các vòng lặp validation/retry, batch processing.

**Các bước:**
1. Định nghĩa một extraction tool với một JSON schema (trường bắt buộc/tùy chọn, enum kèm "other", trường nullable)
2. Xây dựng một vòng lặp validation: khi gặp lỗi, retry với tài liệu, kết quả trích xuất sai và lỗi validation cụ thể
3. Bổ sung các ví dụ few-shot cho những tài liệu có cấu trúc khác nhau
4. Sử dụng batch processing thông qua Message Batches API: 100 tài liệu, xử lý các lần thất bại qua `custom_id`
5. Định tuyến tới con người: điểm độ tin cậy ở cấp trường, phân tích loại tài liệu

**Lĩnh vực:** 4 (Prompt engineering), 5 (Context và độ tin cậy)

---

## Bài tập 4: Thiết kế và debug một pipeline nghiên cứu đa agent

**Mục tiêu:** Điều phối subagent, truyền context, lan truyền lỗi, tổng hợp kèm theo dõi nguồn.

**Các bước:**
1. Một coordinator với 2+ subagent (`allowedTools` bao gồm `"Agent"`, trong hướng dẫn thi gọi là `"Task"`; context được truyền tường minh trong prompt)
2. Chạy các subagent song song qua nhiều lời gọi `Task` trong một response duy nhất
3. Yêu cầu subagent xuất kết quả có cấu trúc: nhận định, trích dẫn, source URL, ngày xuất bản
4. Mô phỏng một subagent timeout: trả về context lỗi có cấu trúc cho coordinator và tiếp tục với kết quả từng phần
5. Kiểm thử với dữ liệu mâu thuẫn: giữ lại cả hai giá trị kèm ghi nguồn; tách biệt các phát hiện đã xác nhận và đang tranh cãi

**Lĩnh vực:** 1 (Kiến trúc agent), 2 (Tools và MCP), 5 (Context và độ tin cậy)

---

# Phụ lục: Công nghệ và khái niệm

| Công nghệ | Khía cạnh chính |
|---|---|
| **Claude Agent SDK** | AgentDefinition, agent loop, `stop_reason`, hook (PostToolUse), tạo subagent qua Task (nay là tool Agent), `allowedTools` |
| **Model Context Protocol (MCP)** | MCP server, tool, resource, `isError`, mô tả tool, `.mcp.json`, biến môi trường |
| **Claude Code** | Phân cấp CLAUDE.md, `.claude/rules/` với mẫu glob, `.claude/commands/`, `.claude/skills/` với SKILL.md, planning mode, `/compact`, `--resume`, `fork_session`, quy tắc quyền, hook trong settings, `REVIEW.md` |
| **Claude Code CLI** | `-p` / `--print` cho chế độ non-interactive, `--output-format json`, `--json-schema`, `--max-turns`, `--max-budget-usd`, `--system-prompt`, `--append-system-prompt`, `--fork-session` |
| **Claude API** | `tool_use` với JSON schema, `tool_choice` ("auto"/"any"/forced/"none"), `stop_reason`, `max_tokens`, system prompt |
| **Message Batches API** | tiết kiệm 50%, cửa sổ tối đa 24 giờ, `custom_id`, không hỗ trợ gọi tool nhiều lượt |
| **JSON Schema** | Bắt buộc so với tùy chọn, trường nullable, kiểu enum, "other" + chi tiết, strict mode |
| **Pydantic** | Validation schema, lỗi ngữ nghĩa, vòng lặp validation/retry |
| **Built-in tool** | Read, Write, Edit, Bash, Grep, Glob — mục đích và tiêu chí lựa chọn |
| **Few-shot prompting** | Ví dụ có chủ đích cho các tình huống mơ hồ, khái quát hóa sang mẫu mới |
| **Prompt chaining** | Phân rã tuần tự thành các lượt tập trung |
| **Context window** | Ngân sách token, tóm tắt lũy tiến, "lost in the middle", file scratchpad, cửa sổ trượt, kích thước định nghĩa tool |
| **Quản lý session** | Resume, `fork_session`, session đặt tên, cô lập context |
| **Hiệu chỉnh độ tin cậy** | Chấm điểm cấp trường, hiệu chỉnh trên tập có nhãn, lấy mẫu phân tầng |

---

# Các chủ đề ngoài phạm vi

Các chủ đề liên quan sau đây sẽ **KHÔNG** xuất hiện trong bài thi:

- Fine-tuning các model Claude hoặc huấn luyện model tùy chỉnh
- Xác thực Claude API, thanh toán hoặc quản lý tài khoản
- Triển khai chi tiết bằng các ngôn ngữ lập trình hoặc framework cụ thể (vượt ngoài những gì cần thiết để cấu hình tool/schema)
- Triển khai hoặc hosting MCP server (hạ tầng, mạng, điều phối container)
- Kiến trúc nội bộ của Claude, quá trình huấn luyện hoặc model weight
- Constitutional AI, RLHF hoặc các phương pháp huấn luyện an toàn
- Embedding model hoặc chi tiết triển khai vector database
- Computer use (tự động hóa trình duyệt, tương tác desktop)
- Khả năng phân tích hình ảnh (Vision)
- Streaming API hoặc server-sent event
- Rate limiting, hạn ngạch, hoặc tính toán chi tiết chi phí API
- OAuth, xoay vòng API key, hoặc chi tiết giao thức xác thực
- Các cấu hình riêng theo nhà cung cấp cloud (AWS, GCP, Azure)
- Benchmark hiệu năng hoặc chỉ số so sánh model
- Chi tiết triển khai prompt caching (vượt ngoài việc biết nó tồn tại)
- Thuật toán đếm token hoặc các chi tiết tokenization

---

# Khuyến nghị ôn tập

1. **Xây dựng một agent với Claude Agent SDK** — triển khai một agent loop hoàn chỉnh với gọi tool, xử lý lỗi và quản lý session. Thực hành với subagent và truyền context tường minh.

2. **Cấu hình Claude Code cho một dự án thực tế** — sử dụng phân cấp CLAUDE.md, quy tắc theo đường dẫn trong `.claude/rules/`, skill với `context: fork` và `allowed-tools`, và tích hợp MCP server.

3. **Thiết kế và kiểm thử các MCP tool** — viết mô tả phân biệt các tool tương tự nhau, trả về lỗi có cấu trúc kèm phân loại và cờ retry, và kiểm thử với các yêu cầu mơ hồ của người dùng.

4. **Xây dựng một pipeline trích xuất dữ liệu** — sử dụng `tool_use` với JSON schema, vòng lặp validation/retry, trường tùy chọn/nullable, và batch processing qua Message Batches API.

5. **Thực hành prompt engineering** — bổ sung ví dụ few-shot cho các kịch bản mơ hồ, tiêu chí đánh giá tường minh, và kiến trúc nhiều lượt cho việc review code lớn.

6. **Nghiên cứu các mẫu quản lý context** — trích xuất dữ kiện từ output dài dòng, dùng file scratchpad, và ủy thác việc khám phá cho subagent để xử lý giới hạn context.

7. **Hiểu về escalation và human-in-the-loop** — khi nào nên escalate (lỗ hổng chính sách, yêu cầu tường minh từ người dùng, không thể tiến triển) và các quy trình định tuyến dựa trên độ tin cậy.

8. **Làm một bài thi thử** trước khi thi thật. Nó dùng cùng các kịch bản và định dạng.

---

<!-- claude-guides-cta -->
> **Luyện tập trực tuyến:** câu hỏi luyện tập miễn phí và bài thi tính giờ cho cả năm kỳ thi chứng chỉ Claude tại [claude-guides.com](https://claude-guides.com/vi/?utm_source=github&utm_medium=study_guide&utm_campaign=guide_vi)
