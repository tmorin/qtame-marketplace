---
name: qtam-course-of-action
description: QTAM action 6, the Course of Action section of the Architecture Work Template. Use when the user wants to sequence work packages into implementation phases (PH-1...), check that the order of the phases respects the dependencies between work packages, group phases into optional waves, list deliverables and milestones, prepare the Implementation and Migration view or a Gantt chart, or list candidate risks with mitigations for the Risks table, and implementation factors. Never fills likelihood or impact, never names a risk owner the user did not give, never prioritizes, accepts a risk, or marks the plan approved. Not for defining work packages, their gaps, or their dependencies (qtam-work-packages), nor for reviewing a whole filled Template (qtam-template-review).
license: CC-BY-NC-4.0
metadata:
  qtam-method-revision: "0.3"
  qtam-template-revision: "0.4"
---

# QTAM action 6: Course of Action

Goal of the action: a rationalized plan that connects the work packages into a path toward the target, so stakeholders can plan, assess impact, and see deliverables, timeline, and risks.

First read [references/conventions.md](references/conventions.md). The rule: the assistant proposes, the practitioner verifies, the stakeholder decides.

## Inputs to ask for

- The user's Template with the Work Packages section (Gap Consolidation, optional Grouping, Action List with dependencies).
- The priorities, if the stakeholders have set them.

## Steps

1. **Propose phases**: each phase delivers one or more work packages or groups, listed in its references. Identifiers `PH-1` onwards. Leave the Effort column of the phases to the people who estimated the work packages.
2. **Dependency check**: a phase depends on another when one of its work packages depends on a work package of the other. Report every phase placed before a phase it depends on, and every work package delivered by no phase.
3. **Waves** (optional, large programmes): a letter groups phases that can run in parallel; a later letter marks a phase that depends on an earlier one.
4. **Deliverables and views**: list the deliverables per phase; propose the content of the Implementation and Migration view (each phase, what it changes, the intermediate states) and, if asked, a Gantt chart structure without invented dates.
5. **Risks** (optional): list candidate risks with possible mitigations, each marked `AI, unverified`. Leave Likelihood, Impact, and Owner as placeholders unless the user gives them. A team is not an owner: an owner is a named person.
6. **Implementation factors** (optional): consolidate them from the Notes columns of the other tables.

## Checkpoint (human)

- Each risk has a named owner.
- The stakeholder accountable for the plan approves it; the approval is a line of the Change Log, never written by the assistant.

## Typical mistake to catch

A risk register that looks complete with nobody behind it: ratings nobody gave, "project team" as owner, and a "Status: approved" written by a tool that has no right to approve.

## Next

A read-only review of the whole Template: qtam-template-review.

## References

- [references/conventions.md](references/conventions.md): rules shared by all QTAM skills.
- [references/method-action.adoc](references/method-action.adoc): the method text for this action and the AI Assistance rules.
- [references/template-section.adoc](references/template-section.adoc): the Template conventions and the Course of Action section.

Method and Template by Thibault Morin, licensed under CC BY-NC 4.0 (https://creativecommons.org/licenses/by-nc/4.0/).
