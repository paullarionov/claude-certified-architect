# Contributing

## Translations

Add or fix a translation in the `guide_<lang>.md` files. PDF and EPUB versions are rebuilt automatically after the pull request is merged.

## Practice questions

The question banks are `exams/<exam>/questions.<lang>.json`; the format is described in [`exams/questions.schema.json`](exams/questions.schema.json) and in [`exams/README.md`](exams/README.md).

**Never submit a question from a real exam.** That covers anything you remember from an exam, from an official practice test or sample, or from a "dump". Every question here is written from public official documentation. Exam content is confidential under Anthropic's certification policies, and pull requests that look like recalled exam content are closed.

Checklist for a new or changed question:

- [ ] You wrote it from the linked page, and every claim in the answer and in each explanation is stated on that page.
- [ ] It is a scenario with a decision, not a definition to recite.
- [ ] The three wrong options are mistakes people really make, and each has its own explanation.
- [ ] `sources[].url` is an official page and `sources[].section` is the exact heading of the section you used. On the documentation sites, link the markdown version of the page (the address ending in `.md`). CI opens the page every week and fails when that heading is gone, which is how a changed page gets noticed. Pages on `anthropic.com` are only checked for being reachable.
- [ ] `verified_on` is the day you last read the source. Set `volatile` to `true` when the answer depends on a model name, a price or a limit.
- [ ] The text is your own wording, not sentences copied from the documentation.

Then run:

```bash
python3 utils/validate_questions.py --urls
```

```bash
python3 utils/build_exam_pages.py
```

## Wrong answer?

Open an issue with the "Wrong answer" template. Include the question id and the page that contradicts it.

## License of contributions

This repository is licensed under [CC BY-NC 4.0](LICENSE). By opening a pull request you agree that your contribution is published under the same license, and you also allow the maintainer to use it in Claude Guides (claude-guides.com), including in its paid features, without the non-commercial restriction.
