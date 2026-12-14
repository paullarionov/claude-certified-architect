#!/usr/bin/env python3
"""Self-check for the section check in validate_questions.py. Run: python3 utils/test_validate_questions.py"""
from validate_questions import markdown_url, missing_sections

MD = """# Tools

## Error handling

  ### Indented step
## [Messages API](https://example.com/messages)
## Streaming {#streaming}
## Обработка ошибок

<Card title="Moved away" href="/other-page">x</Card>

```bash
# Only a comment
```
"""
present = {"Error Handling!", "Indented step", "Messages API", "Streaming", "Обработка ошибок"}
assert missing_sections(MD, present) == []
# A card that links to another page and a comment in a code block are not sections of this page.
assert missing_sections(MD, {"Tools", "Moved away", "Only a comment", "Ошибки"}) == ["Moved away", "Only a comment", "Ошибки"]

assert markdown_url("https://platform.claude.com/docs/en/x.md") == "https://platform.claude.com/docs/en/x.md"
assert markdown_url("https://support.claude.com/en/articles/1-x") == "https://support.claude.com/en/articles/1-x.md"
assert markdown_url("https://www.anthropic.com/engineering/x") is None
print("ok")
