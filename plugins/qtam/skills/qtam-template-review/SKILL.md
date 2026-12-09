---
name: qtam-template-review
description: Read-only review of a filled or partly filled QTAM Architecture Work Template (AsciiDoc or rendered). Use when the user asks to review, audit, check, or lint their Template before showing it to stakeholders, or asks whether it is consistent, complete, or traceable (traceability). Checks the provenance of each element and any leftover "AI, unverified" marker, the identifiers (C-, BA-, IS-, TA-, WP-, GR-, PH-), the chain concern to gap to work package to phase in both directions, figures and boxes that only people may fill (effort, likelihood, impact, weights, self-assessment), retained alternatives with their validator, risk owners, and the checkpoint lines of the Change Log. Reports findings with their location; never edits the Template, never fills a figure, never ticks a box. Not for writing the content of an action (qtam-vision, qtam-business, qtam-information-systems, qtam-technology, qtam-work-packages, qtam-course-of-action) nor for choosing the next step (qtam).
license: CC-BY-NC-4.0
metadata:
  qtam-method-revision: "0.3"
  qtam-template-revision: "0.4"
---

# QTAM Template review (read-only)

Reviews the user's Architecture Work Template and reports. It never rewrites it: no edit, no new row, no ticked box, no figure. If the user asks for a fix, say which action skill to use and what to change; the user decides.

First read [references/conventions.md](references/conventions.md), then run the checks of [references/review-checklist.md](references/review-checklist.md). The blank structure is in [references/template.adoc](references/template.adoc).

## Steps

1. Ask for the path of the Template if it is not given. Read it whole. Do not send it anywhere.
2. Build the inventory of identifiers per table: concerns, gaps, work packages, groups, phases.
3. Run the checklist in order. For each finding, give: the severity (blocking before presenting to stakeholders, to fix, or remark), the location (section and table, identifier or row), what is wrong, and the question to ask or the person who must act. Do not propose a value for a figure, an owner, a validator, or a date.
4. Report the traceability both ways: concerns with no gap and no note, gaps with no concern, gaps with no work package, work packages with no gap or no phase, phases with no work package.
5. Conclude with three counts (blocking, to fix, remarks) and the checkpoints still missing from the Change Log. Say plainly that the review is a proposal: the practitioner verifies it.

## Never

- Mark anything as validated or approved, or tick a self-assessment box.
- Treat a missing figure as a defect to fill: an empty Effort, Likelihood, Impact, or Weight is a question for a person.
- Judge whether an architecture choice is right: only whether it is traced, sourced, and decided by someone named.

## References

- [references/conventions.md](references/conventions.md): rules shared by all QTAM skills.
- [references/review-checklist.md](references/review-checklist.md): the checks, in order.
- [references/template.adoc](references/template.adoc): the blank Architecture Work Template, revision 0.4.

Template by Thibault Morin, licensed under CC BY-NC 4.0 (https://creativecommons.org/licenses/by-nc/4.0/).
