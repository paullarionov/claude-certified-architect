# Claude certification exams

Anthropic's Claude certification program has five exams on three tracks. Each exam below has its own page with the official format, the domain weights, a map from every exam objective to practice questions, and links to free Claude Academy courses.

| Exam | Track and level | Who it is for | Fee | Practice |
|---|---|---|---:|---:|
| [CCAO-F](ccao-f/README.md) · Associate – Foundations | Associate · Foundations | Knowledge workers using Claude in day-to-day work | $99 | [Practice 50 online](https://claude-guides.com/practice/#/ccao-f) · [read](ccao-f/practice.en.md) |
| [CCDV-F](ccdv-f/README.md) · Developer – Foundations | Developer · Foundations | Developers building on the Claude API, Agent SDK and Claude Code | $125 | [Practice 50 online](https://claude-guides.com/practice/#/ccdv-f) · [read](ccdv-f/practice.en.md) |
| [CCDV-P](ccdv-p/README.md) · Developer – Professional | Developer · Professional | Engineers running Claude systems in production | $175 | [Practice 50 online](https://claude-guides.com/practice/#/ccdv-p) · [read](ccdv-p/practice.en.md) |
| [CCAR-F](ccar-f/README.md) · Architect – Foundations | Architect · Foundations | Solution architects designing Claude applications | $125 | [Practice 60 online](https://claude-guides.com/practice/#/ccar-f) · [read](ccar-f/practice.en.md) |
| [CCAR-P](ccar-p/README.md) · Architect – Professional | Architect · Professional | Technical leads who own Claude solutions end to end | $175 | [Practice 50 online](https://claude-guides.com/practice/#/ccar-p) · [read](ccar-p/practice.en.md) |

**Practice in your browser:** [claude-guides.com/practice](https://claude-guides.com/practice/) keeps your progress, brings missed questions back and runs timed exams at the real pace. It is free and needs no sign-up.

All five are proctored, last 120 minutes, pass at a scaled 720 out of 1,000 and stay valid for 12 months. Fees and formats come from the official exam guides as of December 2026; check the guide linked on each exam page before booking.

## Which exam to take

- **You use Claude for writing, analysis, planning or operations, not code:** start with CCAO-F.
- **You write code that calls Claude:** CCDV-F. Move on to CCDV-P once you run Claude systems for real users or supervise coding agents.
- **You design systems around Claude for a team or a client:** CCAR-F. Move on to CCAR-P once you own a Claude solution from design through governance.

No exam requires another. The Professional guides recommend the matching Foundations exam as preparation.

Other names you may see: CCAR-F was formerly called CCA-F, CCA-P is community shorthand for CCAR-P, and some course vendors label CCAO-F as CCAS-F.

Before you book, read [what a certificate gives you, and what it does not](career.md).

The [study guide](../README.md#study-guide) at the root of this repository was written for CCAR-F and is available in 18 languages. The other exams have practice questions only so far.

## About the practice questions

You can [practice in the browser](https://claude-guides.com/practice/): pick an exam and domains, or take a timed run and review your mistakes.

- One best answer per question. Each option has an explanation, and each question links the documentation section it is based on.
- Questions per domain follow the blueprint weights, rounded to whole questions. Each correct letter (A–D) is used about equally.
- Status `ai-checked` means AI review only; a human review is still to come. Questions marked `volatile` depend on prices, limits or model support that change, so check their sources.
- The CCDV-P guide (version 1.0) is dated November 2026 only, so its `version` field uses `2026-11-01`. The CCAR-F guide (version 1.2) is dated December 2026 only; its `version` field uses `2026-12-09`, the date of the PDF. The other three guides (version 1.1) are dated December 7, 2026.
- All five guides were re-issued at new addresses in December 2026. Checked on December 25, 2026: the only change in each is the accommodations address, so no question changed.

## Files

```
exams/
  questions.schema.json        format of every question bank
  <exam>/README.md             exam overview and objective map
  <exam>/questions.en.json     the question bank (source of truth)
  <exam>/practice.en.md        readable version, generated from the JSON
```

After editing a bank, run:

```bash
python3 utils/validate_questions.py          # format, sources, balance (add --urls to open every source and check its section)
python3 utils/build_exam_pages.py            # regenerate practice.<lang>.md
```

CI runs both on every pull request and fails if a practice page is out of date.
