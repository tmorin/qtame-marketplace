---
name: qtam-template-review
description: Read-only review of a filled or partly filled QTAM Architecture Work Template. Use when the user asks to review, audit, lint, or sanity-check it, whether it is ready to show to stakeholders, whether it still holds elements marked AI, unverified, or whether it is consistent and traceable from concerns to gaps, work packages, and phases. Reports findings with their location and never edits the file. Not for writing the content of an action (the action skills), nor for choosing the next step (qtam).
license: CC-BY-NC-4.0
metadata:
  qtam-method-revision: "0.3"
  qtam-template-revision: "0.4"
---

# QTAM Template review (read-only)

Report, do not rewrite: a review that edits what it checks can no longer be trusted. If the user wants a fix, name the action skill and what to change.

Read [references/conventions.md](references/conventions.md), then run [references/review-checklist.md](references/review-checklist.md) in order. To tell a mandatory section from an `#optional#` one or a leftover placeholder, search the blank [references/template.adoc](references/template.adoc) by heading or table title rather than reading it whole.

1. Ask for the path of the Template if it is not given, and read it whole.
2. Inventory the identifiers per table, then run the checklist.
3. For each finding give the severity, the location (section, table, identifier or row), the problem, and the question to ask or the person who must act. A missing figure, owner, validator, or date is a question for a person, not a value to propose.
4. Report traceability both ways, as the checklist describes.
5. End with the counts (blocking, to fix, remarks) and the missing checkpoints, and say that the review is itself a proposal for the practitioner to verify.

Judge only whether the work is traced, sourced, and decided by someone named, not whether the architecture choices are right.

Template by Thibault Morin, CC BY-NC 4.0 (https://creativecommons.org/licenses/by-nc/4.0/).
