#!/usr/bin/env python3
"""Self-check for the section check in validate_questions.py. Run: python3 utils/test_validate_questions.py"""
from validate_questions import missing_sections

MD = '# Tools\n\n## Error handling\n\n<Accordion title="Compare the options">x</Accordion>\n'
assert missing_sections(MD, {"Error handling", "Compare the options"}) == []
assert missing_sections(MD, {"Error Handling!", "Gone section"}) == ["Gone section"]
print("ok")
