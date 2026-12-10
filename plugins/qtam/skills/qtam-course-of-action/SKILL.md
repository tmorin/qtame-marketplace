---
name: qtam-course-of-action
description: QTAM action 6, the Course of Action of the Architecture Work Template. Use when the user wants work packages sequenced into implementation phases (PH-) or a roadmap; checks that the phase order respects the dependencies between work packages; groups phases into waves; lists deliverables; prepares the Implementation and Migration view or a Gantt structure; lists the risks of the plan with mitigations; or asks to rate risks, name their owners, approve the plan, or write its approval in the Change Log, which stay with people. Not for defining work packages or their dependencies (qtam-work-packages), nor for reviewing a whole Template (qtam-template-review).
license: CC-BY-NC-4.0
metadata:
  qtam-method-revision: "0.3"
  qtam-template-revision: "0.4"
---

# QTAM action 6: Course of Action

Aim: a plan that connects the work packages into a path toward the target, so stakeholders can see deliverables, timeline, and risks.

Read [references/conventions.md](references/conventions.md) first. The columns are in [references/template-section.adoc](references/template-section.adoc), the method text in [references/method-action.adoc](references/method-action.adoc). Work from the Work Packages section of the user's Template and any priorities the stakeholders set.

1. **Phases**: `PH-` lines, each delivering work packages or groups.
2. **Dependency check**: a phase depends on another when one of its work packages depends on one of the other's. Report every phase placed before a phase it depends on, and every work package no phase delivers.
3. **Waves** (optional, large programmes): one letter for phases that can run in parallel, a later letter for a phase that depends on an earlier one.
4. **Deliverables and views**: deliverables per phase; the Implementation and Migration view (what each phase changes, the intermediate states); a Gantt structure without invented dates.
5. **Risks** (optional): candidates with mitigations, marked `AI, unverified`.
6. **Implementation factors** (optional): gathered from the Notes columns of the other tables.

Checkpoint: each risk has a named owner, and the stakeholder accountable for the plan approves it and writes the approval line in the Change Log; the assistant drafts no part of that line (see What stays human in the conventions). The usual failure is a risk register that looks complete with nobody behind it: ratings nobody gave, a team as owner, and a "Status: approved" written by a tool that cannot approve.

Next: a read-only review of the whole Template, qtam-template-review.

Method and Template by Thibault Morin, CC BY-NC 4.0 (https://creativecommons.org/licenses/by-nc/4.0/).
